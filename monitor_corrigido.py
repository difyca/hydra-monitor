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
            "viradas_semanais": {}
        }

    with ARQUIVO_HISTORICO.open("r", encoding="utf-8") as arquivo:
        dados = json.load(arquivo)

    dados.setdefault("historico", [])
    dados.setdefault("eventos", [])
    dados.setdefault("fechamentos_semanais", [])
    dados.setdefault("viradas_semanais", {})
    return dados


def salvar_historico(dados):
    with ARQUIVO_HISTORICO.open("w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, ensure_ascii=False, indent=2)

    print("\nHistórico salvo em historico.json.")


def obter_ultimo_ranking_semana_anterior(dados, semana_nova):
    data_semana_nova = date.fromisoformat(semana_nova)
    semana_anterior = (data_semana_nova - timedelta(days=7)).isoformat()

    registros = [
        item for item in dados["historico"]
        if item.get("semana_bellatra") == semana_anterior
        and item.get("ranking")
    ]

    if not registros:
        return None, semana_anterior

    return registros[-1]["ranking"], semana_anterior


def fechar_semanas_anteriores(dados, semana_atual):
    """
    Fecha semanas anteriores somente depois da confirmação da virada.
    Usa a última consulta válida armazenada em cada semana.
    """

    semanas_ja_fechadas = {
        item.get("semana_bellatra")
        for item in dados["fechamentos_semanais"]
    }

    semanas_existentes = {
        item.get("semana_bellatra")
        for item in dados["historico"]
        if item.get("semana_bellatra")
    }

    for semana in sorted(semanas_existentes):
        if semana >= semana_atual or semana in semanas_ja_fechadas:
            continue

        historico_semana = [
            item for item in dados["historico"]
            if item.get("semana_bellatra") == semana
        ]

        if not historico_semana:
            continue

        # A fotografia feita antes da meia-noite pertence à semana
        # que está terminando. As consultas após a virada pertencem
        # à nova semana e nunca devem substituir esse ranking final.
        semana_seguinte = (
            date.fromisoformat(semana) + timedelta(days=7)
        ).isoformat()
        virada_proxima = dados["viradas_semanais"].get(
            semana_seguinte, {}
        )

        ranking_pre_virada = virada_proxima.get(
            "ranking_final_semana_anterior"
        )
        hydra_pre_virada = next(
            (
                cla for cla in (ranking_pre_virada or [])
                if cla.get("cla", "").strip().casefold()
                == CLA_NOME.casefold()
                and int(cla.get("pontuacao") or 0) > 0
            ),
            None
        )

        if ranking_pre_virada and hydra_pre_virada:
            ranking_base = ranking_pre_virada
            data_ultima_consulta = virada_proxima.get(
                "data_ultima_consulta_semana_anterior"
            )
            origem_ranking_final = "OBSERVACAO_PRE_VIRADA"
            print(
                f"Fechamento da semana {semana}: usando a última "
                "fotografia válida anterior à virada."
            )
        else:
            # Compatibilidade com semanas antigas ou casos em que
            # a consulta pré-virada não foi executada/registrada.
            ultimo = historico_semana[-1]
            ranking_base = ultimo.get("ranking", [])
            data_ultima_consulta = ultimo.get("data_hora")
            origem_ranking_final = "ULTIMA_CONSULTA_HISTORICO"
            print(
                f"Fechamento da semana {semana}: sem fotografia "
                "pré-virada válida; usando o último histórico disponível."
            )

        ranking_final = sorted(
            ranking_base,
            key=lambda cla: int(cla.get("posicao", 999999))
        )

        if not ranking_final:
            print(f"Não foi possível fechar a semana {semana}: ranking vazio.")
            continue

        campeao = ranking_final[0]
        hydra = next(
            (
                cla for cla in ranking_final
                if cla["cla"].lower() == CLA_NOME.lower()
            ),
            None
        )

        if hydra is None:
            print(
                f"Não foi possível fechar a semana {semana}: "
                "Hydra não encontrado no último ranking válido."
            )
            continue

        if campeao["cla"].lower() == CLA_NOME.lower():
            comparacao = next(
                (
                    cla for cla in ranking_final
                    if cla["cla"].lower() != CLA_NOME.lower()
                ),
                None
            )
            diferenca = (
                campeao["pontuacao"] - comparacao["pontuacao"]
                if comparacao else 0
            )
            descricao_diferenca = (
                "Vantagem Hydra sobre o segundo colocado"
            )
        else:
            diferenca = campeao["pontuacao"] - hydra["pontuacao"]
            descricao_diferenca = "Diferença para o clã campeão"

        eventos_semana = [
            evento for evento in dados["eventos"]
            if evento.get("semana_bellatra") == semana
        ]

        total_perdas = sum(
            1 for evento in eventos_semana
            if evento.get("tipo") == "PERDA_DA_LIDERANCA"
        )
        total_recuperacoes = sum(
            1 for evento in eventos_semana
            if evento.get("tipo") == "RECUPERACAO_DA_LIDERANCA"
        )

        fechamento = {
            "semana_bellatra": semana,
            "data_ultima_consulta": data_ultima_consulta,
            "origem_ranking_final": origem_ranking_final,
            "posicao_hydra": hydra["posicao"],
            "pontuacao_hydra": hydra["pontuacao"],
            "cla_campeao": campeao["cla"],
            "pontuacao_campeao": campeao["pontuacao"],
            "diferenca_pontos": diferenca,
            "descricao_diferenca": descricao_diferenca,
            "hydra_campea": (
                campeao["cla"].lower() == CLA_NOME.lower()
            ),
            "total_perdas_lideranca": total_perdas,
            "total_recuperacoes_lideranca": total_recuperacoes,
            "total_consultas": len(historico_semana),
            "ranking_final": ranking_final
        }

        dados["fechamentos_semanais"].append(fechamento)

        print("\n========== FECHAMENTO SEMANAL ==========")
        print(f"Semana: {semana}")
        print(f"Campeão: {campeao['cla']}")
        print(
            f"Pontuação campeão: "
            f"{formatar_pontos(campeao['pontuacao'])}"
        )
        print(f"Posição Hydra: {hydra['posicao']}º")
        print(
            f"Pontuação Hydra: "
            f"{formatar_pontos(hydra['pontuacao'])}"
        )
        print(f"Consultas: {len(historico_semana)}")
        print(f"Perdas da liderança: {total_perdas}")
        print(f"Recuperações da liderança: {total_recuperacoes}")
        print("========================================")
        print(f"Semana {semana} encerrada e registrada.")


def obter_semana_alvo_virada(agora):
    # Sexta-feira às 23h45 ou depois: o alvo é o sábado seguinte.
    if (
        agora.weekday() == 4
        and agora.time() >= INICIO_OBSERVACAO_VIRADA
    ):
        return identificar_semana(agora + timedelta(days=1))

    return identificar_semana(agora)


def confirmar_virada(dados, semana_nova, agora, motivo):
    virada = dados["viradas_semanais"].setdefault(
        semana_nova,
        {
            "semana_bellatra": semana_nova,
            "estado": "AGUARDANDO_ATUALIZACAO",
            "confirmada": False,
            "observacoes": [],
            "verificacoes_vazias_consecutivas": 0,
            "verificacoes_reducao_consecutivas": 0,
            "verificacoes_sem_clas_consecutivas": 0
        }
    )

    if virada.get("confirmada"):
        return

    virada["confirmada"] = True
    virada["estado"] = "VIRADA_CONFIRMADA"
    virada["data_confirmacao"] = agora.isoformat()
    virada["motivo_confirmacao"] = motivo

    print("\n========== VIRADA BELLATRA CONFIRMADA ==========")
    print(f"Nova semana: {semana_nova}")
    print(f"Motivo: {motivo}")
    print("================================================")

    fechar_semanas_anteriores(dados, semana_nova)


def observar_virada(
    dados,
    semana_nova,
    agora,
    ranking,
    antes_da_meia_noite=False
):
    """
    Não mistura as consultas da transição com o histórico de pontuação.

    Confirmação exige:
    - três consultas consecutivas sem clãs pontuados após 00h; OU
    - duas consultas consecutivas com queda de pontuação em todos
      os clãs comparáveis da semana anterior; OU
    - duas consultas consecutivas com clãs diferentes e pontuação
      inferior à menor pontuação da semana anterior.

    As verificações de sexta-feira antes de 00h são apenas observações.
    """

    virada = dados["viradas_semanais"].setdefault(
        semana_nova,
        {
            "semana_bellatra": semana_nova,
            "estado": "AGUARDANDO_ATUALIZACAO",
            "confirmada": False,
            "observacoes": [],
            "verificacoes_vazias_consecutivas": 0,
            "verificacoes_reducao_consecutivas": 0,
            "verificacoes_sem_clas_consecutivas": 0
        }
    )

    # Mantém uma fotografia independente do ranking mais recente.
    # Isso permite exibir a liderança durante a observação pré-virada,
    # sem inserir essa consulta no histórico oficial da semana anterior.
    if ranking:
        virada["ranking_atual"] = ranking
        virada["ultima_consulta_data_hora"] = agora.isoformat()

        # Guarda separadamente a última fotografia da semana que está
        # terminando. Consultas após 00h não podem sobrescrevê-la.
        if antes_da_meia_noite:
            virada["ranking_final_semana_anterior"] = ranking
            virada["data_ultima_consulta_semana_anterior"] = (
                agora.isoformat()
            )

        hydra_atual = next(
            (
                cla for cla in ranking
                if cla["cla"].strip().lower() == CLA_NOME.lower()
            ),
            None
        )
        virada["hydra_com_pontuacao"] = bool(
            hydra_atual and int(hydra_atual.get("pontuacao", 0)) > 0
        )

    if virada.get("confirmada"):
        return True

    ranking_anterior, semana_anterior = (
        obter_ultimo_ranking_semana_anterior(dados, semana_nova)
    )

    observacao = {
        "data_hora": agora.isoformat(),
        "fase": "PRE_VIRADA" if antes_da_meia_noite else "POS_VIRADA",
        "quantidade_clas": len(ranking),
        "hydra_encontrado": any(
            cla["cla"].lower() == CLA_NOME.lower()
            for cla in ranking
        ),
        "classificacao": None
    }

    motivo_confirmacao = None

    if antes_da_meia_noite:
        observacao["classificacao"] = (
            "OBSERVACAO_ANTES_DA_VIRADA"
            if ranking else "RANKING_SEM_DADOS_ANTES_DA_VIRADA"
        )
        virada["estado"] = "AGUARDANDO_MEIA_NOITE"

    elif not ranking:
        observacao["classificacao"] = "RANKING_ZERADO_OU_SEM_PONTUACAO"
        virada["verificacoes_vazias_consecutivas"] = (
            virada.get("verificacoes_vazias_consecutivas", 0) + 1
        )
        virada["verificacoes_reducao_consecutivas"] = 0
        virada["verificacoes_sem_clas_consecutivas"] = 0
        virada["estado"] = "RANKING_ZERADO_AGUARDANDO_CONFIRMACAO"

        # Exige as três verificações: 00h00, 00h05 e 00h10,
        # ou três consultas posteriores se o GitHub atrasar.
        if virada["verificacoes_vazias_consecutivas"] >= 3:
            motivo_confirmacao = (
                "Três verificações consecutivas encontraram o ranking "
                "sem clãs pontuados após a meia-noite."
            )

    else:
        virada["verificacoes_vazias_consecutivas"] = 0

        if ranking_anterior:
            anterior_por_nome = {
                cla["cla"].strip().lower(): int(cla["pontuacao"])
                for cla in ranking_anterior
            }

            pontuacoes_compartilhadas = [
                (
                    cla["cla"].strip().lower(),
                    int(cla["pontuacao"]),
                    anterior_por_nome[cla["cla"].strip().lower()]
                )
                for cla in ranking
                if cla["cla"].strip().lower() in anterior_por_nome
            ]

            if pontuacoes_compartilhadas:
                todas_caíram = all(
                    atual < anterior
                    for _, atual, anterior in pontuacoes_compartilhadas
                )

                if todas_caíram:
                    virada["verificacoes_reducao_consecutivas"] = (
                        virada.get("verificacoes_reducao_consecutivas", 0) + 1
                    )
                    virada["verificacoes_sem_clas_consecutivas"] = 0
                    observacao["classificacao"] = (
                        "PONTUACOES_REDUZIDAS_NOVA_SEMANA_POSSIVEL"
                    )
                    virada["estado"] = "POSSIVEL_NOVA_SEMANA"

                    if virada["verificacoes_reducao_consecutivas"] >= 2:
                        motivo_confirmacao = (
                            "Duas verificações consecutivas mostraram "
                            "pontuações menores que as da semana anterior."
                        )
                else:
                    virada["verificacoes_reducao_consecutivas"] = 0
                    virada["verificacoes_sem_clas_consecutivas"] = 0
                    observacao["classificacao"] = (
                        "RANKING_ANTERIOR_OU_ATUALIZACAO_PARCIAL"
                    )
                    virada["estado"] = "AGUARDANDO_ATUALIZACAO"

            else:
                pontuacoes_anteriores = [
                    int(cla["pontuacao"]) for cla in ranking_anterior
                ]
                menor_pontuacao_anterior = min(pontuacoes_anteriores)
                maior_pontuacao_atual = max(
                    int(cla["pontuacao"]) for cla in ranking
                )

                if maior_pontuacao_atual < menor_pontuacao_anterior:
                    virada["verificacoes_sem_clas_consecutivas"] = (
                        virada.get("verificacoes_sem_clas_consecutivas", 0) + 1
                    )
                    virada["verificacoes_reducao_consecutivas"] = 0
                    observacao["classificacao"] = (
                        "NOVOS_CLAS_COM_PONTUACAO_INFERIOR"
                    )
                    virada["estado"] = "POSSIVEL_NOVA_SEMANA"

                    if virada["verificacoes_sem_clas_consecutivas"] >= 2:
                        motivo_confirmacao = (
                            "Duas verificações consecutivas encontraram "
                            "clãs diferentes com pontuações inferiores "
                            "às pontuações da semana anterior."
                        )
                else:
                    virada["verificacoes_sem_clas_consecutivas"] = 0
                    virada["verificacoes_reducao_consecutivas"] = 0
                    observacao["classificacao"] = (
                        "RANKING_DIFERENTE_SEM_EVIDENCIA_SUFICIENTE"
                    )
                    virada["estado"] = "AGUARDANDO_ATUALIZACAO"

        else:
            observacao["classificacao"] = (
                "SEM_BASE_ANTERIOR_PARA_COMPARACAO"
            )
            virada["estado"] = "AGUARDANDO_ATUALIZACAO"

    virada["ultima_verificacao"] = agora.isoformat()
    virada["ultima_classificacao"] = observacao["classificacao"]
    virada["observacoes"].append(observacao)
    virada["observacoes"] = (
        virada["observacoes"][-MAX_OBSERVACOES_VIRADA:]
    )

    print("\n========== VERIFICAÇÃO DA VIRADA ==========")
    print(f"Semana observada: {semana_nova}")
    print(f"Semana anterior: {semana_anterior}")
    print(f"Horário: {agora:%d/%m/%Y %H:%M:%S}")
    print(f"Clãs encontrados: {len(ranking)}")
    print(f"Resultado: {observacao['classificacao']}")
    print(f"Estado: {virada['estado']}")
    print(
        "Verificações vazias consecutivas: "
        f"{virada.get('verificacoes_vazias_consecutivas', 0)}"
    )
    print("===========================================")

    if motivo_confirmacao:
        confirmar_virada(
            dados,
            semana_nova,
            agora,
            motivo_confirmacao
        )
        return True

    return False



def processar_alertas_inicio_pontuacao(dados, agora, semana, ranking):
    """
    Envia alertas progressivos quando outros clãs começam a pontuar
    enquanto a Hydra continua zerada.

    Cada nível é enviado no máximo uma vez por semana. Se a primeira
    consulta já encontrar um nível mais alto, os níveis inferiores
    são considerados cobertos, evitando mensagens em sequência.
    """

    virada = dados["viradas_semanais"].setdefault(
        semana,
        {
            "semana_bellatra": semana,
            "estado": "MONITORAMENTO_NORMAL",
            "confirmada": True,
            "observacoes": [],
            "verificacoes_vazias_consecutivas": 0,
            "verificacoes_reducao_consecutivas": 0,
            "verificacoes_sem_clas_consecutivas": 0
        }
    )

    alertas = virada.setdefault(
        "alertas_inicio_pontuacao",
        {
            "niveis_enviados": [],
            "niveis_cobertos": [],
            "cancelado": False
        }
    )

    if alertas.get("cancelado"):
        print("Alertas de início de pontuação já foram cancelados nesta semana.")
        return

    hydra = next(
        (
            cla for cla in ranking
            if cla["cla"].strip().lower() == CLA_NOME.lower()
        ),
        None
    )

    pontuacao_hydra = int(hydra["pontuacao"]) if hydra else 0

    if pontuacao_hydra > 0:
        alertas["cancelado"] = True
        alertas["data_cancelamento"] = agora.isoformat()
        alertas["motivo_cancelamento"] = "HYDRA_COMECOU_A_PONTUAR"

        print(
            "\nAlertas progressivos cancelados: "
            "a Hydra já começou a pontuar."
        )
        return

    concorrentes = [
        cla for cla in ranking
        if cla["cla"].strip().lower() != CLA_NOME.lower()
        and int(cla["pontuacao"]) > 0
    ]

    quantidade = len(concorrentes)

    if quantidade == 0:
        print("Nenhum clã concorrente pontuando para gerar alerta inicial.")
        return

    if quantidade >= 3:
        nivel = 3
    elif quantidade == 2:
        nivel = 2
    else:
        nivel = 1

    niveis_enviados = set(alertas.get("niveis_enviados", []))
    niveis_cobertos = set(alertas.get("niveis_cobertos", []))

    if nivel in niveis_enviados or nivel in niveis_cobertos:
        print(f"Alerta progressivo nível {nivel} já tratado nesta semana.")
        return

    titulos = {
        1: "PRIMEIRO CLÃ CONCORRENTE PONTUOU",
        2: "DOIS CLÃS CONCORRENTES JÁ PONTUARAM",
        3: "TRÊS OU MAIS CLÃS JÁ PONTUARAM"
    }

    lista_clas = "\n".join(
        f"• {cla['cla']}: {formatar_pontos(int(cla['pontuacao']))} pontos"
        for cla in concorrentes
    )

    situacao_hydra = (
        "A Hydra aparece no ranking, mas continua com pontuação zero."
        if hydra
        else "A Hydra ainda não aparece no ranking."
    )

    mensagem = (
        f"🟡 HYDRA MONITOR — ALERTA NÍVEL {nivel}\n\n"
        f"{titulos[nivel]}\n\n"
        f"{situacao_hydra}\n\n"
        f"Clãs concorrentes pontuando: {quantidade}\n"
        f"{lista_clas}\n\n"
        f"Semana Bellatra: {semana}\n"
        f"Data: {agora:%d/%m/%Y às %H:%M}\n\n"
        "Aguardando a primeira pontuação da Hydra."
    )

    # Envia antes de alterar o estado. Se o Telegram falhar,
    # a próxima execução poderá tentar novamente.
    enviar_telegram(mensagem)

    # Ao alcançar um nível superior, os níveis inferiores ainda
    # não enviados são cobertos por este alerta, sem mensagens extras.
    for nivel_inferior in range(1, nivel):
        if (
            nivel_inferior not in niveis_enviados
            and nivel_inferior not in niveis_cobertos
        ):
            niveis_cobertos.add(nivel_inferior)

    niveis_enviados.add(nivel)
    alertas["niveis_enviados"] = sorted(niveis_enviados)
    alertas["niveis_cobertos"] = sorted(niveis_cobertos)
    alertas["ultimo_alerta"] = {
        "nivel": nivel,
        "data_hora": agora.isoformat(),
        "quantidade_clas_pontuando": quantidade
    }

    print(f"Alerta progressivo nível {nivel} enviado ao Telegram.")



def registrar_ranking_semana(dados, agora, semana, ranking):
    """
    Guarda a última fotografia do ranking da semana, inclusive quando
    a Hydra ainda não pontuou e, por isso, não gera registro normal.
    """
    virada = dados["viradas_semanais"].setdefault(
        semana,
        {
            "semana_bellatra": semana,
            "estado": "MONITORAMENTO_NORMAL",
            "confirmada": True,
            "observacoes": [],
            "verificacoes_vazias_consecutivas": 0,
            "verificacoes_reducao_consecutivas": 0,
            "verificacoes_sem_clas_consecutivas": 0
        }
    )

    hydra = next(
        (
            cla for cla in ranking
            if cla["cla"].strip().lower() == CLA_NOME.lower()
        ),
        None
    )

    virada["ultima_consulta_data_hora"] = agora.isoformat()
    virada["ranking_atual"] = ranking
    virada["hydra_com_pontuacao"] = bool(
        hydra and int(hydra.get("pontuacao", 0)) > 0
    )

    print(
        f"Fotografia do ranking da semana {semana} salva "
        f"com {len(ranking)} clã(s)."
    )


def processar_ranking_normal(dados, agora, semana, ranking):
    hydra = next(
        (
            cla for cla in ranking
            if cla["cla"].lower() == CLA_NOME.lower()
        ),
        None
    )

    if hydra is None:
        print(
            "\nHydra ainda não aparece no ranking. "
            "Execução concluída sem erro; aguardando pontuação do clã."
        )
        return False

    concorrentes = [
        cla for cla in ranking
        if cla["cla"].lower() != CLA_NOME.lower()
    ]

    if not concorrentes:
        print(
            "\nHydra já aparece, mas ainda não existe outro clã "
            "para comparação. Aguardando novas pontuações."
        )
        return False

    if hydra["posicao"] == 1:
        situacao = "NA_LIDERANCA"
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
        situacao_anterior = historico_semana[-1].get("situacao")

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

            # Envia primeiro. Se falhar, o evento não é salvo,
            # permitindo nova tentativa na próxima execução.
            enviar_telegram(mensagem)

            dados["eventos"].append({
                "tipo": tipo_evento,
                "data_hora": agora.isoformat(),
                "semana_bellatra": semana,
                "posicao_hydra": hydra["posicao"],
                "pontuacao_hydra": hydra["pontuacao"],
                "cla_lider": comparacao["cla"],
                "pontuacao_lider": comparacao["pontuacao"]
            })

            print(f"\nNOVO EVENTO: {tipo_evento}")

    dados["historico"].append(registro)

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
    print(f"{descricao_diferenca}: {formatar_pontos(diferenca)}")
    print(f"Situação: {situacao}")
    print(f"Consultas armazenadas: {len(dados['historico'])}")
    print(f"Eventos registrados: {len(dados['eventos'])}")
    print(
        f"Semanas encerradas: "
        f"{len(dados['fechamentos_semanais'])}"
    )
    print("===================================")

    print("\nRANKING COMPLETO:")
    for cla in ranking:
        print(
            f"{cla['posicao']}º | {cla['cla']} | "
            f"{formatar_pontos(cla['pontuacao'])}"
        )

    return True



def obter_ranking_hydra(ranking):
    """Retorna o registro do clã Hydra no ranking atual, se encontrado."""
    return next(
        (
            cla for cla in ranking
            if cla.get("cla", "").strip().casefold() == CLA_NOME.casefold()
        ),
        None
    )




def obter_ultima_alteracao_pontuacao_hydra(dados, semana, pontuacao_atual, agora):
    """Recupera do histórico quando a pontuação atual começou a permanecer igual."""
    registros = [
        item for item in dados.get("historico", [])
        if item.get("semana_bellatra") == semana
        and item.get("pontuacao_hydra") is not None
    ]

    registros.sort(key=lambda item: item.get("data_hora", ""))

    if not registros:
        return agora

    pontuacao_anterior = None
    data_ultima_alteracao = None

    for item in registros:
        pontuacao = int(item.get("pontuacao_hydra") or 0)
        if pontuacao_anterior is None or pontuacao != pontuacao_anterior:
            data_ultima_alteracao = item.get("data_hora")
        pontuacao_anterior = pontuacao

    if pontuacao_anterior != int(pontuacao_atual):
        return agora

    try:
        return datetime.fromisoformat(data_ultima_alteracao)
    except (TypeError, ValueError):
        return agora


def processar_alerta_estagnacao_hydra(dados, agora, semana, ranking):
    """
    Alerta uma vez após 3h sem aumento observado na pontuação oficial Hydra.
    Quando a pontuação voltar a subir, envia um alerta de retomada.
    """
    hydra = obter_ranking_hydra(ranking)
    if hydra is None:
        print("Hydra não aparece no ranking; alerta de estagnação não avaliado.")
        return

    pontuacao_atual = int(hydra.get("pontuacao") or 0)
    if pontuacao_atual <= 0:
        # O período de pontuação zero é coberto pelos alertas de início.
        return

    estado = dados.get("alerta_estagnacao_hydra", {})
    if estado.get("semana_bellatra") != semana:
        inicio = obter_ultima_alteracao_pontuacao_hydra(
            dados, semana, pontuacao_atual, agora
        )
        estado = {
            "semana_bellatra": semana,
            "pontuacao": pontuacao_atual,
            "ultima_alteracao": inicio.isoformat(),
            "alerta_enviado": False,
        }
        dados["alerta_estagnacao_hydra"] = estado

    pontuacao_anterior = int(estado.get("pontuacao") or pontuacao_atual)
    try:
        ultima_alteracao = datetime.fromisoformat(estado["ultima_alteracao"])
    except (KeyError, TypeError, ValueError):
        ultima_alteracao = agora

    if pontuacao_atual != pontuacao_anterior:
        houve_alerta = bool(estado.get("alerta_enviado"))

        if pontuacao_atual > pontuacao_anterior and houve_alerta:
            mensagem = (
                "🟢 HYDRA MONITOR — HYDRA VOLTOU A PONTUAR!\n\n"
                f"Pontuação anterior: {formatar_pontos(pontuacao_anterior)}\n"
                f"Pontuação atual: {formatar_pontos(pontuacao_atual)}\n"
                f"Aumento observado: "
                f"{formatar_pontos(pontuacao_atual - pontuacao_anterior)} pontos\n\n"
                f"Período sem alteração: "
                f"{ultima_alteracao:%d/%m/%Y %H:%M} até "
                f"{agora:%d/%m/%Y %H:%M}\n"
                f"Posição atual: {hydra.get('posicao', '?')}º\n"
                f"Data: {agora:%d/%m/%Y às %H:%M}"
            )
            try:
                enviar_telegram(mensagem)
            except Exception as erro:
                print(f"Falha ao enviar alerta de retomada Hydra: {erro}")
                return

        estado["pontuacao"] = pontuacao_atual
        estado["ultima_alteracao"] = agora.isoformat()
        estado["alerta_enviado"] = False
        estado["ultima_mudanca_observada"] = agora.isoformat()
        dados["alerta_estagnacao_hydra"] = estado
        print("Pontuação Hydra alterada; cronômetro de estagnação reiniciado.")
        return

    tempo_sem_alteracao = agora - ultima_alteracao
    limite = timedelta(hours=ALERTA_ESTAGNACAO_HORAS)

    if tempo_sem_alteracao >= limite and not estado.get("alerta_enviado"):
        ranking_texto = "\n".join(
            f"• {item.get('posicao', '?')}º {item.get('cla')}: "
            f"{formatar_pontos(int(item.get('pontuacao') or 0))} pontos"
            for item in sorted(
                ranking, key=lambda item: int(item.get("posicao", 999999))
            )
        )
        mensagem = (
            "🟠 HYDRA MONITOR — PONTUAÇÃO SEM ALTERAÇÃO\n\n"
            f"A pontuação oficial do Hydra está sem aumento observado "
            f"há {int(tempo_sem_alteracao.total_seconds() // 3600)} hora(s).\n\n"
            f"Pontuação Hydra: {formatar_pontos(pontuacao_atual)}\n"
            f"Última alteração observada: "
            f"{ultima_alteracao:%d/%m/%Y às %H:%M}\n"
            f"Posição Hydra: {hydra.get('posicao', '?')}º\n\n"
            f"Ranking atual — Awell:\n{ranking_texto}\n\n"
            "O monitor verificará novamente na próxima consulta."
        )
        try:
            enviar_telegram(mensagem)
        except Exception as erro:
            print(f"Falha ao enviar alerta de estagnação Hydra: {erro}")
            return

        estado["alerta_enviado"] = True
        estado["data_alerta"] = agora.isoformat()
        dados["alerta_estagnacao_hydra"] = estado
        print("Alerta de estagnação Hydra enviado ao Telegram.")

def executar_monitor():
    agora = datetime.now(FUSO_HORARIO)
    semana_atual = identificar_semana(agora)
    dados = carregar_historico()

    ranking = consultar_ranking()

    # Sexta-feira às 23h45, 23h50 e 23h59:
    # observa a semana seguinte, sem alterar a classificação atual.
    verificacao_pre_virada = (
        agora.weekday() == 4
        and agora.time() >= INICIO_OBSERVACAO_VIRADA
    )

    if verificacao_pre_virada:
        semana_alvo = obter_semana_alvo_virada(agora)

        observar_virada(
            dados,
            semana_alvo,
            agora,
            ranking,
            antes_da_meia_noite=True
        )

        dados["ultima_atualizacao"] = agora.isoformat()
        salvar_historico(dados)

        print(
            "\nVerificação pré-virada concluída. "
            "O ranking da semana atual foi preservado."
        )
        return ranking

    _, semana_anterior = obter_ultimo_ranking_semana_anterior(
        dados,
        semana_atual
    )

    existe_historico_anterior = any(
        item.get("semana_bellatra") == semana_anterior
        for item in dados["historico"]
    )

    existe_historico_atual = any(
        item.get("semana_bellatra") == semana_atual
        for item in dados["historico"]
    )

    virada = dados["viradas_semanais"].get(semana_atual, {})
    virada_confirmada = virada.get("confirmada", False)

    if existe_historico_anterior and not existe_historico_atual:
        if not virada_confirmada:
            virada_confirmada = observar_virada(
                dados,
                semana_atual,
                agora,
                ranking,
                antes_da_meia_noite=False
            )

        if not virada_confirmada:
            dados["ultima_atualizacao"] = agora.isoformat()
            salvar_historico(dados)

            print(
                "\nA virada ainda não foi confirmada. "
                "Nenhum dado foi atribuído à nova semana."
            )
            return ranking

        fechar_semanas_anteriores(dados, semana_atual)

    elif virada_confirmada:
        fechar_semanas_anteriores(dados, semana_atual)

    if not ranking:
        print(
            "\nRanking sem pontuação disponível. "
            "Nenhum registro de classificação foi criado."
        )
        dados["ultima_atualizacao"] = agora.isoformat()
        salvar_historico(dados)
        return ranking

    # Alertas progressivos: executados somente depois que a lógica
    # de virada semanal permitiu processar o ranking desta semana.
    processar_alertas_inicio_pontuacao(
        dados,
        agora,
        semana_atual,
        ranking
    )

    registrar_ranking_semana(
        dados,
        agora,
        semana_atual,
        ranking
    )

    processar_ranking_normal(
        dados,
        agora,
        semana_atual,
        ranking
    )

    # Alertas de estabilidade da pontuação oficial do clã.
    processar_alerta_estagnacao_hydra(
        dados,
        agora,
        semana_atual,
        ranking
    )

    dados["ultima_atualizacao"] = agora.isoformat()
    salvar_historico(dados)

    return ranking


if __name__ == "__main__":
    executar_monitor()
