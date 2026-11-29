import json
import re
import requests

from bs4 import BeautifulSoup
from datetime import datetime
from pathlib import Path


# ============================================================
# COLETOR INDEPENDENTE: PERSONAGENS DO RANKING BELLATRA
# Este programa não altera nem depende do monitor.py.
# ============================================================

URL_RANKING = "https://zenit.games/priston/bellatra.php"
ID_RANKING = 4

# IDs informados:
# Awell=1, Migal=2, Midranda=3, Valento=4,
# Cronus=5, Idhas=6.
SERVIDOR_NOME = "Awell"
SERVIDOR_ID = 1

ARQUIVO_RESULTADO = Path("teste_personagens_resultado.json")

# Correspondência dos ícones informada e conferida com o usuário.
CLASSES_POR_ICONE = {
    "icone_ranking_01.gif": {
        "classe_pt": "Lutador",
        "classe_en": "Fighter",
        "sigla_en": "FS",
        "sigla_pt": None,
    },
    "icone_ranking_02.gif": {
        "classe_pt": "Mecânico",
        "classe_en": "Mechanician",
        "sigla_en": "MS",
        "sigla_pt": None,
    },
    "icone_ranking_03.gif": {
        "classe_pt": "Arqueira",
        "classe_en": "Archer",
        "sigla_en": "AS",
        "sigla_pt": None,
    },
    "icone_ranking_04.gif": {
        "classe_pt": "Pike",
        "classe_en": "Pikeman",
        "sigla_en": "PS",
        "sigla_pt": None,
    },
    "icone_ranking_05.gif": {
        "classe_pt": "Atalanta",
        "classe_en": "Atalanta",
        "sigla_en": "ATS",
        "sigla_pt": None,
    },
    "icone_ranking_06.gif": {
        "classe_pt": "Cavaleiro",
        "classe_en": "Knight",
        "sigla_en": "KS",
        "sigla_pt": None,
    },
    "icone_ranking_07.gif": {
        "classe_pt": "Mago",
        "classe_en": "Magician",
        "sigla_en": "MG",
        "sigla_pt": None,
    },
    "icone_ranking_08.gif": {
        "classe_pt": "Sacerdotisa",
        "classe_en": "Priestess",
        "sigla_en": "PRS",
        "sigla_pt": "SC",
    },
    "icone_ranking_09.gif": {
        "classe_pt": "Assassina",
        "classe_en": "Assassin",
        "sigla_en": "ASS",
        "sigla_pt": None,
    },
    "icone_ranking_10.gif": {
        "classe_pt": "Xamã",
        "classe_en": "Shaman",
        "sigla_en": "SS",
        "sigla_pt": "XM",
    },
    "icone_ranking_11.gif": {
        "classe_pt": "Guerreira",
        "classe_en": "Brawler",
        "sigla_en": "GS",
        "sigla_pt": None,
    },
}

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


def obter_texto(elemento):
    if elemento is None:
        return ""
    return elemento.get_text(" ", strip=True)


def converter_pontuacao(valor):
    """Converte '46.627.932' em inteiro 46627932."""
    numeros = re.sub(r"\D", "", valor or "")
    return int(numeros) if numeros else 0


def consultar_ranking(session):
    parametros = {
        "id": ID_RANKING,
        "s": SERVIDOR_ID,
        "p": 1,
    }

    resposta = session.get(
        URL_RANKING,
        params=parametros,
        headers=HEADERS,
        timeout=30,
    )
    resposta.raise_for_status()

    soup = BeautifulSoup(resposta.text, "html.parser")
    linhas = soup.select("tr.toolTip")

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

        servidor = obter_texto(celulas[2])
        if servidor.casefold() != SERVIDOR_NOME.casefold():
            continue

        identificador_t = linha.get("rel")
        identificador_c = celulas[2].get("rel")

        if not identificador_t or not identificador_c:
            print(
                "Aviso: linha ignorada porque não possui os "
                "identificadores t e/ou c."
            )
            continue

        clans.append({
            "posicao": obter_texto(celulas[0]),
            "cla": obter_texto(celulas[1]),
            "servidor": servidor,
            "pontuacao_cla_texto": obter_texto(celulas[3]),
            "pontuacao_cla": converter_pontuacao(
                obter_texto(celulas[3])
            ),
            "identificadores": {
                "t": str(identificador_t),
                "s": servidor,
                "c": str(identificador_c),
            },
        })

    return clans


def extrair_personagens(html):
    """Transforma a tabela HTML do tooltip em registros estruturados."""
    soup = BeautifulSoup(html, "html.parser")
    personagens = []

    for linha in soup.find_all("tr"):
        celulas = linha.find_all(["td", "th"], recursive=False)

        if len(celulas) < 3:
            continue

        celula_nome = celulas[0]
        celula_pontuacao = celulas[1]
        celula_data = celulas[2]

        nome = obter_texto(celula_nome)
        pontuacao_texto = obter_texto(celula_pontuacao)
        data_registro = obter_texto(celula_data)

        if not nome or not pontuacao_texto:
            continue

        imagem_classe = celula_nome.find("img")
        icone_classe = None

        if imagem_classe and imagem_classe.get("src"):
            icone_classe = imagem_classe["src"].split("/")[-1]

        classe = CLASSES_POR_ICONE.get(icone_classe, {})

        personagens.append({
            "personagem": nome,
            "pontuacao": converter_pontuacao(pontuacao_texto),
            "pontuacao_texto": pontuacao_texto,
            "data_registro": data_registro,
            "icone_classe": icone_classe,
            "classe_pt": classe.get("classe_pt"),
            "classe_en": classe.get("classe_en"),
            "sigla_en": classe.get("sigla_en"),
            "sigla_pt": classe.get("sigla_pt"),
        })

    return personagens


def consultar_personagens(session, cla):
    identificadores = cla["identificadores"]

    resposta = session.post(
        URL_RANKING,
        params={
            "t": identificadores["t"],
            "s": identificadores["s"],
            "c": identificadores["c"],
        },
        data={"carregaDetalhes": "1"},
        headers=HEADERS,
        timeout=30,
    )
    resposta.raise_for_status()

    personagens = extrair_personagens(resposta.text)

    return {
        "status_http": resposta.status_code,
        "url_consultada": resposta.url,
        "quantidade_personagens": len(personagens),
        "personagens": personagens,
        # Mantemos o HTML bruto para auditoria e ajustes futuros.
        "html_resposta": resposta.text,
    }


def executar():
    print("=" * 65)
    print("COLETOR DE PERSONAGENS DO BELLATRA")
    print(f"Servidor: {SERVIDOR_NOME} (ID {SERVIDOR_ID})")
    print("=" * 65)

    session = requests.Session()

    try:
        print("\nConsultando ranking...")
        clans = consultar_ranking(session)
        print(f"Clãs encontrados: {len(clans)}")

        resultado = {
            "data_consulta": datetime.now().astimezone().isoformat(),
            "ranking_id": ID_RANKING,
            "servidor": SERVIDOR_NOME,
            "servidor_id": SERVIDOR_ID,
            "clans": [],
        }

        for indice, cla in enumerate(clans, start=1):
            print("\n" + "-" * 65)
            print(
                f"{indice}. {cla['posicao']} lugar — {cla['cla']} "
                f"| Pontuação: {cla['pontuacao_cla_texto']}"
            )

            try:
                detalhes = consultar_personagens(session, cla)

                print(
                    f"HTTP {detalhes['status_http']} — "
                    f"{detalhes['quantidade_personagens']} personagem(ns)"
                )

                for personagem in detalhes["personagens"]:
                    print(
                        f"  {personagem['personagem']}: "
                        f"{personagem['pontuacao_texto']} "
                        f"| {personagem['data_registro']} "
                        f"| ícone: {personagem['icone_classe'] or 'não informado'}"
                    )

                resultado["clans"].append({
                    "posicao": cla["posicao"],
                    "cla": cla["cla"],
                    "pontuacao_cla": cla["pontuacao_cla"],
                    "pontuacao_cla_texto": cla["pontuacao_cla_texto"],
                    "identificadores": cla["identificadores"],
                    "status_http": detalhes["status_http"],
                    "quantidade_personagens": detalhes[
                        "quantidade_personagens"
                    ],
                    "personagens": detalhes["personagens"],
                    "html_resposta": detalhes["html_resposta"],
                })

            except requests.RequestException as erro:
                print(f"Falha na consulta de {cla['cla']}: {erro}")
            except Exception as erro:
                print(f"Erro ao processar {cla['cla']}: {erro}")

        with ARQUIVO_RESULTADO.open("w", encoding="utf-8") as arquivo:
            json.dump(
                resultado,
                arquivo,
                ensure_ascii=False,
                indent=4,
            )

        total_personagens = sum(
            cla["quantidade_personagens"]
            for cla in resultado["clans"]
        )

        print("\n" + "=" * 65)
        print("COLETA CONCLUÍDA")
        print(f"Clãs processados: {len(resultado['clans'])}")
        print(f"Personagens coletados: {total_personagens}")
        print(f"Arquivo criado: {ARQUIVO_RESULTADO}")
        print("O monitor.py não foi alterado.")
        print("=" * 65)

    except requests.RequestException as erro:
        print(f"\nERRO DE CONEXÃO COM O SITE: {erro}")
    except Exception as erro:
        print(f"\nERRO: {erro}")


if __name__ == "__main__":
    executar()
