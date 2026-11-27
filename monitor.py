
import json
import os
import requests

from bs4 import BeautifulSoup
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo


URL = "https://zenit.games/priston/bellatra.php?id=4"
CLA_NOME = "Hydra"
SERVIDOR = "Awell"

ARQUIVO_HISTORICO = Path("historico.json")
FUSO_HORARIO = ZoneInfo("America/Sao_Paulo")


def formatar_pontos(valor):
    return f"{valor:,}".replace(",", ".")


def enviar_telegram(mensagem):
    token = os.environ["TELEGRAM_BOT_TOKEN"]
    chat_id = os.environ["TELEGRAM_CHAT_ID"]

    url = f"https://api.telegram.org/bot{token}/sendMessage"

    resposta = requests.post(
        url,
        json={
            "chat_id": chat_id,
            "text": mensagem
        },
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
        raise ValueError("Nenhuma tabela encontrada no ranking.")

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

    if not ranking:
        raise ValueError("Nenhum clã encontrado para Awell.")

    ranking.sort(key=lambda cla: cla["posicao"])

    return ranking


def identificar_semana(agora):
    # A semana do Bellatra começa no sábado.
    dias_desde_sabado = (agora.weekday() - 5) % 7

    inicio_semana = agora.date() - timedelta(
        days=dias_desde_sabado
    )

    return inicio_semana.isoformat()


def carregar_historico():
    if not ARQUIVO_HISTORICO.exists():
        return {
            "projeto": "HYDRA MONITOR",
            "servidor": SERVIDOR,
            "cla": CLA_NOME,
            "ultima_atualizacao": None,
            "historico": [],
            "eventos": []
        }

    with ARQUIVO_HISTORICO.open("r", encoding="utf-8") as arquivo:
        dados = json.load(arquivo)

    dados.setdefault("historico", [])
    dados.setdefault("eventos", [])

    return dados


def salvar_historico(dados):
    with ARQUIVO_HISTORICO.open("w", encoding="utf-8") as arquivo:
        json.dump(
            dados,
            arquivo,
            ensure_ascii=False,
            indent=2
        )

    print("\nHistórico salvo em historico.json.")


def executar_monitor():
    agora = datetime.now(FUSO_HORARIO)
    semana = identificar_semana(agora)

    ranking = consultar_ranking()

    hydra = next(
        (
            cla for cla in ranking
            if cla["cla"].lower() == CLA_NOME.lower()
        ),
        None
    )

    if hydra is None:
        raise ValueError("Hydra não encontrado no ranking.")

    if hydra["posicao"] == 1:
        situacao = "NA_LIDERANCA"

        concorrentes = [
            cla for cla in ranking
            if cla["cla"].lower() != CLA_NOME.lower()
        ]

        if not concorrentes:
            raise ValueError("Não existe outro clã para comparação.")

        comparacao = concorrentes[0]

    else:
        situacao = "FORA_DA_LIDERANCA"
        comparacao = ranking[0]

    diferenca = abs(
        hydra["pontuacao"] - comparacao["pontuacao"]
    )

    if situacao == "NA_LIDERANCA":
        descricao_diferenca = "Vantagem sobre o segundo colocado"
    else:
        descricao_diferenca = "Distância até o primeiro colocado"

    dados = carregar_historico()

    registro = {
        "data_hora": agora.isoformat(),
        "semana_bellatra": semana,
        "posicao_hydra": hydra["posicao"],
        "pontuacao_hydra": hydra["pontuacao"],
        "cla_comparacao": comparacao["cla"],
        "pontuacao_comparacao": comparacao["pontuacao"],
        "diferenca_pontos": diferenca,
        "situacao": situacao,
        "ranking": ranking
    }

    historico_semana = [
        item for item in dados["historico"]
        if item.get("semana_bellatra") == semana
    ]

    if historico_semana:
        registro_anterior = historico_semana[-1]
        situacao_anterior = registro_anterior.get("situacao")

        if situacao_anterior != situacao:

            if situacao == "FORA_DA_LIDERANCA":
                tipo_evento = "PERDA_DA_LIDERANCA"

                mensagem = (
                    "🔴 HYDRA MONITOR — PERDA DA LIDERANÇA\n\n"
                    f"O clã Hydra caiu para a posição {hydra['posicao']}º.\n\n"
                    f"Novo líder: {comparacao['cla']}\n"
                    f"Pontuação do líder: "
                    f"{formatar_pontos(comparacao['pontuacao'])}\n"
                    f"Pontuação Hydra: "
                    f"{formatar_pontos(hydra['pontuacao'])}\n"
                    f"Distância até a liderança: "
                    f"{formatar_pontos(diferenca)} pontos\n\n"
                    f"Data: {agora:%d/%m/%Y às %H:%M}"
                )

            else:
                tipo_evento = "RECUPERACAO_DA_LIDERANCA"

                mensagem = (
                    "🟢 HYDRA MONITOR — LIDERANÇA RECUPERADA!\n\n"
                    "O clã Hydra voltou ao 1º lugar!\n\n"
                    f"Pontuação Hydra: "
                    f"{formatar_pontos(hydra['pontuacao'])}\n"
                    f"Segundo colocado: {comparacao['cla']}\n"
                    f"Pontuação do segundo colocado: "
                    f"{formatar_pontos(comparacao['pontuacao'])}\n"
                    f"Vantagem Hydra: "
                    f"{formatar_pontos(diferenca)} pontos\n\n"
                    f"Data: {agora:%d/%m/%Y às %H:%M}"
                )

            # Envia primeiro. Se falhar, o histórico não registra
            # a mudança, permitindo tentar novamente na próxima consulta.
            enviar_telegram(mensagem)

            evento = {
                "tipo": tipo_evento,
                "data_hora": agora.isoformat(),
                "semana_bellatra": semana,
                "posicao_hydra": hydra["posicao"],
                "pontuacao_hydra": hydra["pontuacao"],
                "cla_lider": comparacao["cla"],
                "pontuacao_lider": comparacao["pontuacao"]
            }

            dados["eventos"].append(evento)

            print(f"\nNOVO EVENTO: {tipo_evento}")

    dados["historico"].append(registro)
    dados["ultima_atualizacao"] = agora.isoformat()

    salvar_historico(dados)

    print("\n========== HYDRA MONITOR ==========")
    print(f"Data e horário: {agora:%d/%m/%Y %H:%M:%S}")
    print(f"Semana Bellatra iniciada em: {semana}")
    print(f"Clã: {hydra['cla']}")
    print(f"Servidor: {hydra['servidor']}")
    print(f"Posição: {hydra['posicao']}º lugar")
    print(f"Pontuação Hydra: {formatar_pontos(hydra['pontuacao'])}")
    print(f"Clã de comparação: {comparacao['cla']}")
    print(
        f"Pontuação do concorrente: "
        f"{formatar_pontos(comparacao['pontuacao'])}"
    )
    print(
        f"{descricao_diferenca}: "
        f"{formatar_pontos(diferenca)}"
    )
    print(f"Situação: {situacao}")
    print(f"Consultas armazenadas: {len(dados['historico'])}")
    print(f"Eventos registrados: {len(dados['eventos'])}")
    print("===================================")

    print("\nRANKING COMPLETO:")

    for cla in ranking:
        print(
            f"{cla['posicao']}º | {cla['cla']} | "
            f"{formatar_pontos(cla['pontuacao'])}"
        )

    return ranking


if __name__ == "__main__":
    executar_monitor()
