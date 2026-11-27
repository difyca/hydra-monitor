
import requests
from bs4 import BeautifulSoup
from datetime import datetime
from zoneinfo import ZoneInfo

URL = "https://zenit.games/priston/bellatra.php?id=4"
CLA_NOME = "Hydra"
SERVIDOR = "Awell"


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


def executar_monitor():
    agora = datetime.now(ZoneInfo("America/Sao_Paulo"))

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

    concorrentes = [
        cla for cla in ranking
        if cla["cla"].lower() != CLA_NOME.lower()
    ]

    if not concorrentes:
        raise ValueError("Não existem outros clãs para comparação.")

    lider = concorrentes[0]

    diferenca = abs(
        hydra["pontuacao"] - lider["pontuacao"]
    )

    if hydra["posicao"] == 1:
        situacao = "HYDRA NA LIDERANÇA"
        descricao = "Vantagem sobre o segundo colocado"
    else:
        situacao = "HYDRA FORA DA LIDERANÇA"
        descricao = "Distância até o primeiro colocado"

    print("\n========== HYDRA MONITOR ==========")
    print(f"Data e horário: {agora:%d/%m/%Y %H:%M:%S}")
    print(f"Clã: {hydra['cla']}")
    print(f"Servidor: {hydra['servidor']}")
    print(f"Posição: {hydra['posicao']}º lugar")
    print(
        f"Pontuação Hydra: "
        f"{hydra['pontuacao']:,}".replace(",", ".")
    )
    print(f"Clã de comparação: {lider['cla']}")
    print(
        f"Pontuação do concorrente: "
        f"{lider['pontuacao']:,}".replace(",", ".")
    )
    print(
        f"{descricao}: {diferenca:,}".replace(",", ".")
    )
    print(f"Situação: {situacao}")
    print("===================================")

    print("\nRANKING COMPLETO:")

    for cla in ranking:
        print(
            f"{cla['posicao']}º | {cla['cla']} | "
            f"{cla['pontuacao']:,}".replace(",", ".")
        )

    return ranking


if __name__ == "__main__":
    executar_monitor()
