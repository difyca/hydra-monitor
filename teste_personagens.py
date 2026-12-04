import json
import os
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


def formatar_pontos(valor):
    return f"{int(valor or 0):,}".replace(",", ".")


def enviar_telegram(mensagem):
    """Envia uma mensagem usando os secrets do GitHub Actions."""
    token = os.environ.get("TELEGRAM_BOT_TOKEN")
    chat_id = os.environ.get("TELEGRAM_CHAT_ID")

    if not token or not chat_id:
        raise RuntimeError(
            "TELEGRAM_BOT_TOKEN ou TELEGRAM_CHAT_ID não foi configurado."
        )

    url = f"https://api.telegram.org/bot{token}/sendMessage"
    resposta = requests.post(
        url,
        json={"chat_id": chat_id, "text": mensagem},
        timeout=30,
    )
    resposta.raise_for_status()

    resultado = resposta.json()
    if not resultado.get("ok"):
        raise RuntimeError("O Telegram não confirmou o envio da mensagem.")


def dividir_mensagem_telegram(mensagem, limite=3500):
    """Divide relatórios grandes em partes dentro do limite do Telegram."""
    partes = []
    atual = ""

    for linha in mensagem.splitlines():
        candidata = linha if not atual else atual + "\n" + linha
        if len(candidata) <= limite:
            atual = candidata
            continue

        if atual:
            partes.append(atual)
            atual = ""

        while len(linha) > limite:
            partes.append(linha[:limite])
            linha = linha[limite:]

        atual = linha

    if atual:
        partes.append(atual)

    return partes or [mensagem]


def construir_snapshot_personagens(resultado):
    """Cria um registro atual por personagem a partir da coleta recém-feita."""
    snapshot = {}

    for cla in resultado.get("clans", []):
        nome_cla = str(cla.get("cla") or "").strip()
        if not nome_cla:
            continue

        for personagem in cla.get("personagens", []):
            nome = str(personagem.get("personagem") or "").strip()
            if not nome:
                continue

            chave = f"{SERVIDOR_NOME.casefold()}|{nome.casefold()}"
            snapshot[chave] = {
                "servidor": SERVIDOR_NOME,
                "personagem": nome,
                "cla": nome_cla,
                "pontuacao": int(personagem.get("pontuacao") or 0),
                "data_registro_site": str(
                    personagem.get("data_registro") or ""
                ).strip(),
                "classe_pt": str(personagem.get("classe_pt") or "").strip(),
                "icone_classe": str(personagem.get("icone_classe") or "").strip(),
            }

    return snapshot


def montar_relatorio_movimentacao(
    resultado,
    consultado_em,
    snapshot,
    clans_afetados,
    movimentacoes=None,
    primeira_coleta=False
):
    """Inclui ranking completo e o elenco atual dos clãs afetados."""
    linhas = [
        "🔔 HYDRA MONITOR — MOVIMENTAÇÃO DE PERSONAGENS",
        f"Coleta: {datetime.fromisoformat(consultado_em):%d/%m/%Y às %H:%M}",
        "Horário de pontuação: horário do tooltip do site",
        "",
        "RANKING DE CLÃS — AWELL (NESTA COLETA)",
    ]

    ranking = sorted(
        resultado.get("ranking_clas", []),
        key=lambda item: int(item.get("posicao", 999999))
    )
    for cla in ranking:
        linhas.append(
            f"{cla.get('posicao', '?')}º {cla.get('cla', 'Clã')}: "
            f"{formatar_pontos(cla.get('pontuacao'))} pontos"
        )

    falhas = resultado.get("clans_com_falha", [])
    if falhas:
        linhas.extend([
            "",
            "⚠ Coleta parcial de detalhes. Não foi possível consultar: "
            + ", ".join(str(nome) for nome in falhas)
        ])

    if primeira_coleta:
        linhas.extend([
            "",
            "FOTOGRAFIA INICIAL",
            "Esta é a primeira relação registrada; ainda não há coleta anterior para comparar."
        ])
    elif movimentacoes:
        linhas.extend(["", "PERSONAGENS COM MOVIMENTAÇÃO OBSERVADA"])
        for movimento in movimentacoes:
            linhas.append(f"• {movimento}")

    linhas.extend(["", "RELAÇÃO COMPLETA DOS CLÃS AFETADOS"])

    afetados_por_chave = {
        str(nome).casefold(): str(nome)
        for nome in clans_afetados
        if str(nome).strip()
    }
    personagens_por_cla = {}

    for personagem in snapshot.values():
        chave_cla = str(personagem.get("cla") or "").casefold()
        if chave_cla in afetados_por_chave:
            personagens_por_cla.setdefault(chave_cla, []).append(personagem)

    for chave_cla in sorted(afetados_por_chave):
        nome_cla = afetados_por_chave[chave_cla]
        pontuacao_cla = next(
            (
                int(item.get("pontuacao") or 0)
                for item in ranking
                if str(item.get("cla") or "").casefold() == chave_cla
            ),
            None
        )

        linhas.append("")
        if pontuacao_cla is None:
            linhas.append(f"CLÃ: {nome_cla}")
        else:
            linhas.append(
                f"CLÃ: {nome_cla} — {formatar_pontos(pontuacao_cla)} pontos"
            )

        roster = sorted(
            personagens_por_cla.get(chave_cla, []),
            key=lambda item: int(item.get("pontuacao") or 0),
            reverse=True
        )

        if not roster:
            linhas.append("• Nenhum personagem consta na coleta deste clã.")
            continue

        for personagem in roster:
            classe = (
                f" · {personagem['classe_pt']}"
                if personagem.get("classe_pt") else ""
            )
            horario = (
                personagem.get("data_registro_site")
                or "horário não informado"
            )
            linhas.append(
                f"• {personagem['personagem']}{classe} — "
                f"{formatar_pontos(personagem['pontuacao'])} pontos"
                f" | Última pontuação: {horario}"
            )

    return "\n".join(linhas)


def enviar_relatorio_movimentacao_personagens(
    historico,
    resultado,
    consultado_em
):
    """
    Envia o relatório logo após a coleta, no workflow horário.

    A primeira execução envia a fotografia inicial. Depois, só envia
    quando pontuação, horário do tooltip, personagem ou clã mudarem.
    Cada clã afetado aparece com seu roster completo da coleta atual.
    """
    estado = historico.setdefault("telegram_personagens", {})
    snapshot_anterior = estado.get("snapshot")
    primeira_coleta = not isinstance(snapshot_anterior, dict)

    snapshot_atual = construir_snapshot_personagens(resultado)
    clans_coletados = {
        str(cla.get("cla") or "").casefold()
        for cla in resultado.get("clans", [])
        if cla.get("cla")
    }

    if isinstance(snapshot_anterior, dict):
        # Mantém a última informação de clãs cujos detalhes falharam.
        for chave, anterior in snapshot_anterior.items():
            cla_anterior = str(anterior.get("cla") or "").casefold()
            if chave not in snapshot_atual and cla_anterior not in clans_coletados:
                snapshot_atual[chave] = anterior

    clans_afetados = set()

    if primeira_coleta:
        # Primeira mensagem: apresenta todos os clãs do ranking.
        clans_afetados = {
            str(item.get("cla") or "").strip()
            for item in resultado.get("ranking_clas", [])
            if item.get("cla")
        }
        if not clans_afetados:
            clans_afetados = {
                item["cla"] for item in snapshot_atual.values()
            }
    else:
        for chave, atual in snapshot_atual.items():
            anterior = snapshot_anterior.get(chave)

            if anterior is None:
                clans_afetados.add(atual["cla"])
                continue

            pontuacao_mudou = (
                int(atual.get("pontuacao") or 0)
                != int(anterior.get("pontuacao") or 0)
            )
            horario_mudou = (
                atual.get("data_registro_site")
                != anterior.get("data_registro_site")
            )
            cla_mudou = (
                str(atual.get("cla") or "").casefold()
                != str(anterior.get("cla") or "").casefold()
            )

            if pontuacao_mudou or horario_mudou or cla_mudou:
                clans_afetados.add(atual["cla"])
                if cla_mudou:
                    clans_afetados.add(anterior.get("cla", ""))

        # Se um personagem deixou de aparecer em um clã que foi
        # consultado com sucesso, atualiza a lista desse clã.
        for chave, anterior in snapshot_anterior.items():
            if (
                chave not in snapshot_atual
                and str(anterior.get("cla") or "").casefold()
                in clans_coletados
            ):
                clans_afetados.add(anterior.get("cla", ""))

    clans_afetados.discard("")
    movimentacoes = []

    if not primeira_coleta:
        for chave, atual in snapshot_atual.items():
            anterior = snapshot_anterior.get(chave)
            if anterior is None:
                movimentacoes.append(
                    f"{atual['personagem']} ({atual['cla']}): "
                    f"novo na relação — {formatar_pontos(atual['pontuacao'])} pontos; "
                    f"tooltip: {atual.get('data_registro_site') or 'horário não informado'}"
                )
                continue

            diferenca = (
                int(atual.get("pontuacao") or 0)
                - int(anterior.get("pontuacao") or 0)
            )
            horario_mudou = (
                atual.get("data_registro_site")
                != anterior.get("data_registro_site")
            )
            cla_mudou = (
                str(atual.get("cla") or "").casefold()
                != str(anterior.get("cla") or "").casefold()
            )

            if diferenca:
                sinal = "+" if diferenca > 0 else "−"
                movimentacoes.append(
                    f"{atual['personagem']} ({atual['cla']}): "
                    f"{sinal}{formatar_pontos(abs(diferenca))} pontos; "
                    f"total {formatar_pontos(atual['pontuacao'])}; "
                    f"tooltip: {atual.get('data_registro_site') or 'horário não informado'}"
                )
            elif horario_mudou:
                movimentacoes.append(
                    f"{atual['personagem']} ({atual['cla']}): "
                    f"horário do tooltip atualizado para "
                    f"{atual.get('data_registro_site') or 'não informado'}"
                )

            if cla_mudou:
                movimentacoes.append(
                    f"{atual['personagem']}: mudou de clã "
                    f"{anterior.get('cla')} → {atual.get('cla')}"
                )

        for chave, anterior in snapshot_anterior.items():
            if (
                chave not in snapshot_atual
                and str(anterior.get("cla") or "").casefold()
                in clans_coletados
            ):
                movimentacoes.append(
                    f"{anterior['personagem']} ({anterior.get('cla')}): "
                    "não aparece mais na relação desta coleta."
                )

    if not clans_afetados:
        estado["ultima_coleta_processada"] = consultado_em
        estado["snapshot"] = snapshot_atual
        print(
            "Coleta de personagens sem mudanças de pontuação/horário; "
            "nenhuma mensagem Telegram necessária."
        )
        return

    mensagem = montar_relatorio_movimentacao(
        resultado,
        consultado_em,
        snapshot_atual,
        clans_afetados,
        movimentacoes=movimentacoes,
        primeira_coleta=primeira_coleta
    )
    partes = dividir_mensagem_telegram(mensagem)

    try:
        for indice, parte in enumerate(partes, start=1):
            if len(partes) > 1:
                enviar_telegram(
                    f"Parte {indice}/{len(partes)}\n\n{parte}"
                )
            else:
                enviar_telegram(parte)
    except Exception as erro:
        # A coleta continua; a próxima execução compara com o último
        # snapshot notificado e tenta novamente caso ainda haja mudança.
        print(f"Falha no relatório Telegram de personagens: {erro}")
        return

    estado["ultima_coleta_processada"] = consultado_em
    estado["ultima_coleta_notificada"] = consultado_em
    estado["snapshot"] = snapshot_atual
    estado["ultimo_relatorio_enviado"] = consultado_em
    estado["clans_incluidos_ultimo_relatorio"] = sorted(clans_afetados)

    print(
        "Relatório de movimentação enviado ao Telegram. Clãs: "
        + ", ".join(sorted(clans_afetados))
    )


def atualizar_historico(historico, resultado, consultado_em=None):
    """Acrescenta a coleta atual e atualiza os melhores resultados."""
    agora = datetime.now(FUSO_HORARIO)
    consultado_em = consultado_em or agora.isoformat()
    inicio_semana, fim_semana = identificar_semana(agora)

    historico["ultima_atualizacao"] = consultado_em
    historico["servidor"] = resultado["servidor"]
    historico["servidor_id"] = resultado["servidor_id"]

    historico["ultima_coleta_clas"] = {
        "consultado_em": consultado_em,
        "servidor": resultado["servidor"],
        "servidor_id": resultado["servidor_id"],
        "ranking": resultado.get("ranking_clas", []),
        "clans_coletados": [
            cla.get("cla") for cla in resultado.get("clans", [])
            if cla.get("cla")
        ],
        "clans_com_falha": resultado.get("clans_com_falha", []),
        "total_personagens": sum(
            int(cla.get("quantidade_personagens") or 0)
            for cla in resultado.get("clans", [])
        ),
    }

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
            "ranking_clas": [
                {
                    "posicao": cla.get("posicao"),
                    "cla": cla.get("cla"),
                    "pontuacao": int(cla.get("pontuacao_cla") or 0),
                    "pontuacao_texto": cla.get("pontuacao_cla_texto"),
                }
                for cla in clans
            ],
            "clans": [],
            "clans_com_falha": [],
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
                resultado["clans_com_falha"].append(cla["cla"])
            except Exception as erro:
                print(f"Erro ao processar {cla['cla']}: {erro}")
                resultado["clans_com_falha"].append(cla["cla"])

        with ARQUIVO_RESULTADO.open("w", encoding="utf-8") as arquivo:
            json.dump(
                resultado,
                arquivo,
                ensure_ascii=False,
                indent=4,
            )

        historico = carregar_historico()
        consultado_em = datetime.now(FUSO_HORARIO).isoformat()

        enviar_relatorio_movimentacao_personagens(
            historico,
            resultado,
            consultado_em
        )

        novas_observacoes = atualizar_historico(
            historico,
            resultado,
            consultado_em
        )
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
