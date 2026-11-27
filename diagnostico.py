import requests
from bs4 import BeautifulSoup

URL = "https://zenit.games/priston/bellatra.php?id=4"

def diagnosticar():
    print("Acessando o ranking Bellatra...")

    try:
        resposta = requests.get(
            URL,
            headers={"User-Agent": "Mozilla/5.0"},
            timeout=20
        )

        resposta.raise_for_status()

        print(f"Status HTTP: {resposta.status_code}")

        soup = BeautifulSoup(resposta.text, "html.parser")

        print(f"Título da página: {soup.title.get_text(strip=True) if soup.title else 'Não encontrado'}")

        tabelas = soup.find_all("table")
        print(f"\nQuantidade de tabelas encontradas: {len(tabelas)}")

        for numero, tabela in enumerate(tabelas, start=1):
            print(f"\n--- TABELA {numero} ---")

            for linha in tabela.find_all("tr"):
                celulas = linha.find_all(["th", "td"])
                dados = [celula.get_text(" ", strip=True) for celula in celulas]

                if dados:
                    texto = " | ".join(dados)

                    if "Hydra" in texto or "Rank" in texto or "Clã" in texto:
                        print(texto)

        if not tabelas:
            print("\nNenhuma tabela HTML encontrada.")
            print("Início do conteúdo recebido:")
            print(soup.get_text(" ", strip=True)[:1000])

    except requests.RequestException as erro:
        print(f"Erro ao acessar o site: {erro}")


if __name__ == "__main__":
    diagnosticar()
