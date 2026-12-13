import json
import os
import requests

from bs4 import BeautifulSoup
from datetime import datetime, timedelta, date, time
from pathlib import Path
from zoneinfo import ZoneInfo


URL = "https://zenit.games/priston/bellatra.php?id=4"
CLA_NOME = "Hydra"
SERVIDOR = "Awell"

ARQUIVO_HISTORICO = Path("historico.json")
FUSO_HORARIO = ZoneInfo("America/Sao_Paulo")
ALERTA_ESTAGNACAO_HORAS = 3

# Sexta-feira, a partir deste horário, as consultas observam a virada.
# Elas não alteram o resultado oficial da semana que está terminando.
INICIO_OBSERVACAO_VIRADA = time(23, 45)
MAX_OBSERVACOES_VIRADA = 50


def formatar_pontos(valor):
    return f"{valor:,}".replace(",", ".")


def enviar_telegram(mensagem):
    token = os.environ["TELEGRAM_BOT_TOKEN"]
    chat_id = os.environ["TELEGRAM_CHAT_ID"]
    url = f"https://api.telegram.org/bot{token}/sendMessage"

    resposta = requests.post(
        url,
        json={"chat_id": chat_id, "text": mensagem},
        timeout=30
    )
    resposta.raise_for_status()

    resultado = resposta.json()
    if not resultado.get("ok"):
        raise RuntimeError("O Telegram não confirmou o envio da mensagem.")

    print("Mensagem enviada ao Telegram com sucesso.")


def consultar_ranking():
    print("Consultando ranking Bellatra...")

    resposta = requests.get(
        URL,
        timeout=30,
        headers={"User-Agent": "Mozilla/5.0"}
    )

    print(f"Status HTTP: {resposta.status_code}")
    resposta.raise_for_status()

    sopa = BeautifulSoup(resposta.text, "html.parser")
    tabelas = sopa.find_all("table")

    if not tabelas:
        raise ValueError(
            "Nenhuma tabela encontrada no site. "
            "A estrutura da página pode ter mudado."
        )

    ranking = []

    for tabela in tabelas:
        for linha in tabela.find_all("tr"):
            colunas = linha.find_all(["th", "td"])
            valores = [
                coluna.get_text(" ", strip=True)
                for coluna in colunas
            ]

            if len(valores) < 4:
                continue

            try:
                posicao = int(valores[0])
                nome = valores[1]
                servidor = valores[2]
                pontuacao = int(
                    valores[3].replace(".", "").replace(",", "")
                )

                if servidor.lower() == SERVIDOR.lower():
                    ranking.append({
                        "posicao": posicao,
                        "cla": nome,
                        "servidor": servidor,
                        "pontuacao": pontuacao
                    })

            except (ValueError, IndexError):
                continue

    ranking.sort(key=lambda cla: cla["posicao"])

    if not ranking:
        print(
            "A página foi acessada e contém tabelas, mas ainda não "
            "foram encontrados clãs com pontuação para Awell."
        )

    return ranking


def identificar_semana(agora):
    # A semana do Bellatra começa no sábado.
    dias_desde_sabado = (agora.weekday() - 5) % 7
    inicio_semana = agora.date() - timedelta(days=dias_desde_sabado)
    return inicio_semana.isoformat()


def carregar_historico():
    if not ARQUIVO_HISTORICO.exists():
        return {
            "projeto": "HYDRA MONITOR",
            "servidor": SERVIDOR,
            "cla": CLA_NOME,
            "ultima_atualizacao": None,
            "historico": [],
            "eventos": [],
            "fechamentos_semanais": [],
