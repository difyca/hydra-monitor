
import requests
from bs4 import BeautifulSoup

URL = "https://zenit.games/priston/bellatra.php?id=4"

print("Acessando o ranking Bellatra...")

try:
    resposta = requests.get(
        URL,
        timeout=30,
        headers={"User-Agent": "Mozilla/5.0"}
    )

    print(f"Status HTTP: {resposta.status_code}")
    resposta.raise_for_status()

    sopa = BeautifulSoup(resposta.text, "html.parser")

    tabelas = sopa.find_all("table")

    print(f"\nQuantidade de tabelas: {len(tabelas)}")

    for numero, tabela in enumerate(tabelas, start=1):
        print(f"\n--- TABELA {numero} ---")

        linhas = tabela.find_all("tr")

        for linha in linhas:
            colunas = linha.find_all(["th", "td"])

            valores = [
                coluna.get_text(" ", strip=True)
                for coluna in colunas
            ]

            if valores:
                print(" | ".join(valores))

except Exception as erro:
    print(f"\nERRO NO DIAGNÓSTICO: {erro}")
    raise
