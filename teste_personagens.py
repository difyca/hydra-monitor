import json
import requests

from bs4 import BeautifulSoup
from datetime import datetime
from pathlib import Path


# ============================================================
# TESTE INDEPENDENTE: COLETA DOS PERSONAGENS DO BELLATRA
# Este arquivo NÃO altera o monitor.py.
# ============================================================

URL_RANKING = "https://zenit.games/priston/bellatra.php"
ID_RANKING = 4

# IDs informados para os servidores:
# Awell=1, Migal=2, Midranda=3, Valento=4,
# Cronus=5, Idhas=6.
SERVIDOR_NOME = "Awell"
SERVIDOR_ID = 1

ARQUIVO_RESULTADO = Path("teste_personagens_resultado.json")

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:130.0) "
        "Gecko/20100101 Firefox/130.0"
    ),
    "Referer": (
        f"{URL_RANKING}?id={ID_RANKING}"
        f"&s={SERVIDOR_ID}&p=1"
    ),
}


def texto(elemento):
    """Retorna o texto de um elemento HTML, sem espaços extras."""
    if elemento is None:
        return ""
    return elemento.get_text(" ", strip=True)


def consultar_ranking(session):
    """Obtém os clãs do servidor e os identificadores usados no tooltip."""
    parametros = {
        "id": ID_RANKING,
        "s": SERVIDOR_ID,
        "p": 1,
    }

    url = f"{URL_RANKING}"
    resposta = session.get(
        url,
        params=parametros,
        headers=HEADERS,
        timeout=30,
    )
    resposta.raise_for_status()

    soup = BeautifulSoup(resposta.text, "html.parser")
    linhas = soup.select("table.bellatra_tabela_ranking tr.toolTip")

    if not linhas:
        raise RuntimeError(
            "Não encontrei linhas com a classe 'toolTip' no ranking. "
            "A estrutura da página pode ter mudado."
        )

    clans = []

    for linha in linhas:
        celulas = linha.find_all("td", recursive=False)

        if len(celulas) < 4:
            continue

        identificador_tooltip = linha.get("rel")
        celula_servidor = celulas[2]

        servidor = texto(celula_servidor)
        identificador_servidor = celula_servidor.get("rel")

        # Ignora linhas que não correspondem ao servidor escolhido.
        if servidor.casefold() != SERVIDOR_NOME.casefold():
            continue

        if not identificador_tooltip or not identificador_servidor:
            print(
                "Aviso: uma linha foi ignorada porque não possui "
                "os identificadores esperados."
            )
            continue

        clans.append({
            "posicao": texto(celulas[0]),
            "cla": texto(celulas[1]),
            "servidor": servidor,
            "pontuacao_cla": texto(celulas[3]),
            "t": str(identificador_tooltip),
            "c": str(identificador_servidor),
        })

    return clans


def consultar_personagens(session, cla):
    """Consulta o mesmo endpoint POST utilizado pelo tooltip do site."""
    parametros = {
        "t": cla["t"],
        "s": cla["servidor"],
        "c": cla["c"],
    }

    dados_formulario = {
        "carregaDetalhes": "1",
    }

    resposta = session.post(
        URL_RANKING,
        params=parametros,
        data=dados_formulario,
        headers=HEADERS,
        timeout=30,
    )
    resposta.raise_for_status()

    soup = BeautifulSoup(resposta.text, "html.parser")

    # A estrutura interna do HTML do tooltip ainda está sendo investigada.
    # Por isso, nesta primeira versão, guardamos as linhas encontradas
    # e também o texto integral retornado pelo site.
    linhas_personagens = []

    for linha in soup.find_all("tr"):
        celulas = linha.find_all(["td", "th"], recursive=False)
        valores = [texto(celula) for celula in celulas]
        valores = [valor for valor in valores if valor]

        if valores:
            linhas_personagens.append(valores)

    texto_resposta = soup.get_text(" | ", strip=True)

    return {
        "status_http": resposta.status_code,
        "url_consultada": resposta.url,
        "linhas_html": linhas_personagens,
        "texto_resposta": texto_resposta,
        "html_resposta": resposta.text,
    }


def executar():
    print("=" * 65)
    print("TESTE DE COLETA DOS PERSONAGENS DO BELLATRA")
    print(f"Servidor: {SERVIDOR_NOME} (ID {SERVIDOR_ID})")
    print("=" * 65)

    session = requests.Session()

    try:
        print("\n1. Consultando o ranking...")
        clans = consultar_ranking(session)

        if not clans:
            print(
                f"Nenhum clã do servidor {SERVIDOR_NOME} foi encontrado."
            )
            return

        print(f"Clãs encontrados: {len(clans)}")

        resultados = {
            "data_consulta": datetime.now().astimezone().isoformat(),
            "servidor": SERVIDOR_NOME,
            "servidor_id": SERVIDOR_ID,
            "clans": [],
        }

        for indice, cla in enumerate(clans, start=1):
            print("\n" + "-" * 65)
            print(
                f"{indice}. {cla['posicao']} lugar — {cla['cla']} "
                f"| Pontuação do clã: {cla['pontuacao_cla']}"
            )
            print(
                f"Identificadores encontrados: "
                f"t={cla['t']} | s={cla['servidor']} | c={cla['c']}"
            )

            try:
                detalhes = consultar_personagens(session, cla)

                print(f"Resposta HTTP: {detalhes['status_http']}")
                print("\nConteúdo retornado pelo tooltip:")

                if detalhes["linhas_html"]:
                    for linha in detalhes["linhas_html"]:
                        print(" | ".join(linha))
                elif detalhes["texto_resposta"]:
                    print(detalhes["texto_resposta"])
                else:
                    print(
                        "A resposta não apresentou texto ou linhas "
                        "HTML reconhecíveis."
                    )

                resultados["clans"].append({
                    "posicao": cla["posicao"],
                    "cla": cla["cla"],
                    "pontuacao_cla": cla["pontuacao_cla"],
                    "identificadores": {
                        "t": cla["t"],
                        "s": cla["servidor"],
                        "c": cla["c"],
                    },
                    "status_http": detalhes["status_http"],
                    "linhas_personagens": detalhes["linhas_html"],
                    "texto_resposta": detalhes["texto_resposta"],
                    # Guardamos o HTML bruto para ajustar o parser depois,
                    # caso a estrutura seja diferente entre respostas.
                    "html_resposta": detalhes["html_resposta"],
                })

            except requests.RequestException as erro:
                print(f"Falha ao consultar detalhes de {cla['cla']}: {erro}")
            except Exception as erro:
                print(f"Erro ao processar {cla['cla']}: {erro}")

        with ARQUIVO_RESULTADO.open("w", encoding="utf-8") as arquivo:
            json.dump(
                resultados,
                arquivo,
                ensure_ascii=False,
                indent=4,
            )

        print("\n" + "=" * 65)
        print("TESTE CONCLUÍDO")
        print(f"Resultado salvo em: {ARQUIVO_RESULTADO.resolve()}")
        print("O monitor.py não foi alterado.")
        print("=" * 65)

    except requests.RequestException as erro:
        print(f"\nERRO DE CONEXÃO COM O SITE: {erro}")
    except Exception as erro:
        print(f"\nERRO: {erro}")


if __name__ == "__main__":
    executar()
