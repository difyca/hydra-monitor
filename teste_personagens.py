import json
import re
import requests

from bs4 import BeautifulSoup
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo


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

# Limite de segurança para evitar loop caso o site repita páginas.
MAX_PAGINAS_RANKING = 100

ARQUIVO_RESULTADO = Path("teste_personagens_resultado.json")

ARQUIVO_HISTORICO = Path("historico_personagens.json")
FUSO_HORARIO = ZoneInfo("America/Sao_Paulo")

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
    """
    Consulta todas as páginas disponíveis do ranking de clãs.

    A paginação é encerrada quando a página não contém linhas,
    repete os identificadores de uma página já consultada ou atinge
    o limite de segurança.
    """
    clans = []
    identificadores_encontrados = set()
    assinaturas_paginas = set()

    for pagina in range(1, MAX_PAGINAS_RANKING + 1):
        parametros = {
            "id": ID_RANKING,
            "s": SERVIDOR_ID,
            "p": pagina,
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
            if pagina == 1:
                raise RuntimeError(
                    "Não encontrei linhas com a classe 'toolTip' no ranking. "
                    "A estrutura da página pode ter mudado."
                )
            print(f"Página {pagina} sem linhas de ranking; encerrando a leitura.")
            break

        assinatura = tuple(
            linha.get("rel") or obter_texto(linha)
            for linha in linhas
        )

        if assinatura in assinaturas_paginas:
            print(
                f"Página {pagina} repetiu os identificadores de uma página "
                "anterior; encerrando a leitura para evitar duplicação."
            )
            break

        assinaturas_paginas.add(assinatura)
        novos_clas_nesta_pagina = 0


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

            chave_cla = (str(identificador_t), str(identificador_c))
            if chave_cla in identificadores_encontrados:
                continue

            identificadores_encontrados.add(chave_cla)
            novos_clas_nesta_pagina += 1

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

        print(
            f"Página {pagina}: {len(linhas)} linha(s) de ranking, "
            f"{novos_clas_nesta_pagina} clã(s) Awell novo(s)."
        )

        if novos_clas_nesta_pagina == 0:
            print("Nenhum clã novo encontrado; encerrando a leitura.")
            break
    else:
        print(
            f"Aviso: limite de {MAX_PAGINAS_RANKING} páginas atingido. "
            "A coleta foi interrompida por segurança."
        )

    if not clans:
        raise RuntimeError(
            f"Nenhum clã do servidor {SERVIDOR_NOME} foi encontrado "
            "nas páginas consultadas."
        )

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



def identificar_semana(agora):
    """
    Considera a semana do Bellatra de sábado a sexta-feira,
    usando o horário de Brasília.
    """
    data_local = agora.astimezone(FUSO_HORARIO).date()
    dias_desde_sabado = (data_local.weekday() + 2) % 7
    inicio = data_local - timedelta(days=dias_desde_sabado)
    fim = inicio + timedelta(days=6)
    return inicio.isoformat(), fim.isoformat()


def carregar_historico():
    """Carrega o histórico existente sem sobrescrever dados inválidos."""
    if not ARQUIVO_HISTORICO.exists():
        return {
            "versao": 1,
            "fuso_horario": "America/Sao_Paulo",
            "regra_semana": "sábado a sexta-feira",
            "observacoes": [],
            "resumo_personagens": {},
            "melhores_por_cla_semana": {},
        }

    try:
        with ARQUIVO_HISTORICO.open("r", encoding="utf-8") as arquivo:
            historico = json.load(arquivo)
    except (json.JSONDecodeError, OSError) as erro:
        raise RuntimeError(
            "Não foi possível ler historico_personagens.json. "
            "O arquivo não será sobrescrito para proteger os registros."
        ) from erro

    if not isinstance(historico, dict):
        raise RuntimeError(
            "O histórico existente não possui o formato esperado. "
            "Ele não será sobrescrito."
        )

    historico.setdefault("versao", 1)
    historico.setdefault("fuso_horario", "America/Sao_Paulo")
    historico.setdefault("regra_semana", "sábado a sexta-feira")
    historico.setdefault("observacoes", [])
    historico.setdefault("resumo_personagens", {})
    historico.setdefault("melhores_por_cla_semana", {})
    return historico


def atualizar_historico(historico, resultado):
    """Acrescenta a coleta atual e atualiza os melhores resultados."""
    agora = datetime.now(FUSO_HORARIO)
    inicio_semana, fim_semana = identificar_semana(agora)
    consultado_em = agora.isoformat()

    historico["ultima_atualizacao"] = consultado_em
    historico["servidor"] = resultado["servidor"]
    historico["servidor_id"] = resultado["servidor_id"]

    quantidade_novas_observacoes = 0

    for cla in resultado["clans"]:
        nome_cla = cla["cla"]
        servidor = resultado["servidor"]

        for personagem in cla["personagens"]:
            nome = personagem["personagem"].strip()
            if not nome:
                continue

            pontuacao = int(personagem.get("pontuacao") or 0)
            chave_personagem = f"{servidor.casefold()}|{nome.casefold()}"
            chave_cla_semana = (
                f"{servidor.casefold()}|{inicio_semana}|"
                f"{nome_cla.casefold()}|{nome.casefold()}"
            )

            observacao = {
                "consultado_em": consultado_em,
                "semana_inicio": inicio_semana,
                "semana_fim": fim_semana,
                "servidor": servidor,
                "servidor_id": resultado["servidor_id"],
                "cla": nome_cla,
                "personagem": nome,
                "pontuacao": pontuacao,
                "pontuacao_texto": personagem.get("pontuacao_texto"),
                "data_registro_site": personagem.get("data_registro"),
                "icone_classe": personagem.get("icone_classe"),
                "classe_pt": personagem.get("classe_pt"),
                "classe_en": personagem.get("classe_en"),
                "sigla_en": personagem.get("sigla_en"),
                "sigla_pt": personagem.get("sigla_pt"),
            }

            # Cada execução é uma observação histórica. Não somamos passadas.
            historico["observacoes"].append(observacao)
            quantidade_novas_observacoes += 1

            # Melhor resultado do personagem dentro de cada clã e semana.
            melhor_cla = historico["melhores_por_cla_semana"].get(
                chave_cla_semana
            )
            if melhor_cla is None:
                historico["melhores_por_cla_semana"][chave_cla_semana] = {
                    "servidor": servidor,
                    "semana_inicio": inicio_semana,
                    "semana_fim": fim_semana,
                    "cla": nome_cla,
                    "personagem": nome,
                    "melhor_pontuacao": pontuacao,
                    "data_melhor_pontuacao": consultado_em,
                    "classe_pt": personagem.get("classe_pt"),
                    "classe_en": personagem.get("classe_en"),
                    "icone_classe": personagem.get("icone_classe"),
                }
            else:
                melhor_cla["ultima_observacao"] = consultado_em
                if pontuacao > int(melhor_cla.get("melhor_pontuacao", 0)):
                    melhor_cla["melhor_pontuacao"] = pontuacao
                    melhor_cla["data_melhor_pontuacao"] = consultado_em
                    melhor_cla["classe_pt"] = personagem.get("classe_pt")
                    melhor_cla["classe_en"] = personagem.get("classe_en")
                    melhor_cla["icone_classe"] = personagem.get("icone_classe")

            # Resumo do personagem por servidor, independente de mudança de clã.
            resumo = historico["resumo_personagens"].get(chave_personagem)
            if resumo is None:
                resumo = {
                    "servidor": servidor,
                    "personagem": nome,
                    "classe_pt": personagem.get("classe_pt"),
                    "classe_en": personagem.get("classe_en"),
                    "sigla_en": personagem.get("sigla_en"),
                    "sigla_pt": personagem.get("sigla_pt"),
                    "icone_classe": personagem.get("icone_classe"),
                    "recorde_historico": pontuacao,
                    "data_recorde_historico": consultado_em,
                    "semanas": {},
                    "clans_observados": [],
                }
                historico["resumo_personagens"][chave_personagem] = resumo

            resumo["ultima_observacao"] = consultado_em
            resumo["classe_pt"] = personagem.get("classe_pt")
            resumo["classe_en"] = personagem.get("classe_en")
            resumo["sigla_en"] = personagem.get("sigla_en")
            resumo["sigla_pt"] = personagem.get("sigla_pt")
            resumo["icone_classe"] = personagem.get("icone_classe")

            if nome_cla not in resumo["clans_observados"]:
                resumo["clans_observados"].append(nome_cla)

            semana = resumo["semanas"].get(inicio_semana)
            if semana is None:
                resumo["semanas"][inicio_semana] = {
                    "semana_fim": fim_semana,
                    "melhor_pontuacao": pontuacao,
                    "data_melhor_pontuacao": consultado_em,
                    "cla_na_melhor_pontuacao": nome_cla,
                    "quantidade_observacoes": 1,
                }
            else:
                semana["quantidade_observacoes"] += 1
                if pontuacao > int(semana.get("melhor_pontuacao", 0)):
                    semana["melhor_pontuacao"] = pontuacao
                    semana["data_melhor_pontuacao"] = consultado_em
                    semana["cla_na_melhor_pontuacao"] = nome_cla

            if pontuacao > int(resumo.get("recorde_historico", 0)):
                resumo["recorde_historico"] = pontuacao
                resumo["data_recorde_historico"] = consultado_em

    historico["total_observacoes"] = len(historico["observacoes"])
    historico["total_personagens"] = len(historico["resumo_personagens"])
    historico["total_melhores_por_cla_semana"] = len(
        historico["melhores_por_cla_semana"]
    )

    return quantidade_novas_observacoes


def salvar_historico(historico):
    """Grava o histórico em JSON, preservando todos os registros anteriores."""
    temporario = ARQUIVO_HISTORICO.with_suffix(".json.tmp")

    with temporario.open("w", encoding="utf-8") as arquivo:
        json.dump(
            historico,
            arquivo,
            ensure_ascii=False,
            indent=4,
        )

    temporario.replace(ARQUIVO_HISTORICO)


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

        historico = carregar_historico()
        novas_observacoes = atualizar_historico(historico, resultado)
        salvar_historico(historico)

        total_personagens = sum(
            cla["quantidade_personagens"]
            for cla in resultado["clans"]
        )

        print("\n" + "=" * 65)
        print("COLETA CONCLUÍDA")
        print(f"Clãs processados: {len(resultado['clans'])}")
        print(f"Personagens coletados: {total_personagens}")
        print(f"Novas observações históricas: {novas_observacoes}")
        print(f"Total de observações acumuladas: {historico['total_observacoes']}")
        print(f"Personagens no histórico: {historico['total_personagens']}")
        print(f"Arquivo de resultado: {ARQUIVO_RESULTADO}")
        print(f"Histórico permanente: {ARQUIVO_HISTORICO}")
        print("O monitor.py não foi alterado.")
        print("=" * 65)

    except requests.RequestException as erro:
        print(f"\nERRO DE CONEXÃO COM O SITE: {erro}")
    except Exception as erro:
        print(f"\nERRO: {erro}")


if __name__ == "__main__":
    executar()
