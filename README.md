# HYDRA MONITOR

Repositório com ferramentas de monitoramento e análise para o Priston Tale Brasil, servidor **Awell**.

Atualmente, o repositório reúne dois projetos independentes em funcionamento e reserva espaço para um terceiro projeto futuro.

## Projetos

### 1. HYDRA MONITOR

Painel e sistema de monitoramento do ranking de clãs do Bellatra no servidor Awell.

**Objetivos principais**
- Consultar periodicamente o ranking oficial do Bellatra.
- Acompanhar a posição e a pontuação do CLÃ HYDRA.
- Comparar o desempenho do CLÃ HYDRA com os clãs concorrentes.
- Registrar o histórico das consultas e das semanas.
- Identificar mudanças de liderança e enviar alertas pelo Telegram.
- Exibir os dados em um painel web.

**Página:** `index.html`

### 2. SOD CHARACTER ANALYTICS

Painel de coleta e análise individual dos personagens identificados durante o SOD no servidor Awell.

**Objetivos principais**
- Registrar nome do personagem, clã, classe e pontuação observada.
- Manter um histórico das observações ao longo das coletas.
- Acompanhar a maior pontuação observada por personagem e semana.
- Comparar personagens e clãs identificados.
- Exibir a evolução da pontuação identificada por clã durante a semana.
- Comparar o desempenho identificado dos clãs entre semanas, mostrando diferença de pontos e variação percentual quando houver dados suficientes.

**Página:** `sod.html`

**Importante sobre os dados:** a soma dos melhores registros individuais identificados por clã é uma estimativa baseada nos personagens encontrados pelo coletor. Ela **não representa a pontuação oficial do ranking de clãs** e pode não incluir todos os participantes.

### 3. HYDRA SOD ANALYTICS — projeto futuro

Projeto planejado para análises mais aprofundadas do desempenho no SOD, como desempenho por rodada, monstros, grupos e outros indicadores que venham a ser definidos.

Este projeto ainda não está em desenvolvimento. Seus arquivos e funcionalidades serão documentados aqui quando o trabalho começar.

---

## Arquivos do repositório

| Arquivo ou pasta | Projeto | Finalidade |
|---|---|---|
| `index.html` | HYDRA MONITOR | Página principal do painel de monitoramento do ranking Bellatra. |
| `monitor.py` | HYDRA MONITOR | Coleta e processa informações do ranking Bellatra, atualiza o histórico e executa a lógica de monitoramento e alertas. |
| `historico.json` | HYDRA MONITOR | Armazena o histórico de consultas, pontuações, eventos e registros semanais do Bellatra. |
| `diagnostico.py` | HYDRA MONITOR | Ferramenta auxiliar para diagnosticar a consulta e a leitura do ranking. |
| `sod.html` | SOD CHARACTER ANALYTICS | Página principal do painel de análise de personagens e clãs do SOD. Inclui visão geral, ranking de personagens, comparativo entre clãs, evolução por clã, comparação semanal e histórico. |
| `teste_personagens.py` | SOD CHARACTER ANALYTICS | Coleta informações dos personagens identificados no SOD, incluindo clã, classe e pontuação, e registra as observações históricas. |
| `historico_personagens.json` | SOD CHARACTER ANALYTICS | Armazena as observações históricas dos personagens coletados, com data da coleta, semana, clã, classe e pontuação. |
| `requirements.txt` | Compartilhado | Lista as bibliotecas Python necessárias aos scripts de coleta e monitoramento. |
| `.github/workflows/` | Automação | Contém os fluxos do GitHub Actions que executam tarefas agendadas dos projetos. |
| `README.md` | Repositório | Documentação geral, com a visão dos projetos e a descrição dos arquivos. |

> A pasta `.github/workflows/` pode conter mais de um fluxo de automação. Cada workflow deve ser identificado pelo nome e pela finalidade descrita em seu próprio arquivo.

---

## Como os projetos se relacionam

Os projetos compartilham o mesmo repositório GitHub, mas têm objetivos e dados separados:

- O **HYDRA MONITOR** acompanha o ranking de clãs do Bellatra.
- O **SOD CHARACTER ANALYTICS** acompanha personagens identificados no SOD e analisa seus registros individuais.
- O **HYDRA SOD ANALYTICS** será desenvolvido futuramente para análises específicas e aprofundadas do SOD.

Os arquivos de histórico também são separados. `historico.json` pertence ao HYDRA MONITOR; `historico_personagens.json` pertence ao SOD CHARACTER ANALYTICS.

Uma alteração em um projeto não deve modificar arquivos do outro sem uma necessidade explícita de integração.

## Execução e publicação

### Painéis web

As páginas HTML são publicadas pelo GitHub Pages na raiz do repositório:

- HYDRA MONITOR: `https://difyca.github.io/hydra-monitor/`
- SOD CHARACTER ANALYTICS: `https://difyca.github.io/hydra-monitor/sod.html`

Os painéis leem seus respectivos arquivos JSON de histórico para apresentar os dados. Para que as atualizações apareçam no site, os arquivos correspondentes precisam estar publicados no repositório.

### Automações

Os scripts podem ser executados automaticamente pelo GitHub Actions por meio dos arquivos de workflow em `.github/workflows/`.

O agendamento e as configurações de cada automação devem ser consultados diretamente no respectivo arquivo de workflow.

### Telegram

O HYDRA MONITOR utiliza um bot do Telegram para enviar alertas. As credenciais e identificadores necessários são configurados como secrets do GitHub Actions, e não devem ser escritos diretamente nos arquivos do repositório.

Nomes dos secrets utilizados:
- `TELEGRAM_BOT_TOKEN`
- `TELEGRAM_CHAT_ID`

**Segurança:** nunca publique tokens, senhas ou outras credenciais no código, no README ou em commits.

---

## Convenções de manutenção

Para manter o repositório organizado:

1. Ao criar um arquivo, adicionar sua descrição nesta documentação.
2. Ao alterar a responsabilidade de um arquivo ou adicionar uma funcionalidade importante, atualizar a descrição correspondente.
3. Ao iniciar o terceiro projeto, criar sua seção e documentar seus arquivos e automações.
4. Manter separados os históricos e os arquivos específicos de cada projeto.
5. Usar mensagens de commit curtas e claras, descrevendo a alteração realizada.
6. Antes de substituir um arquivo, conferir se ele pertence ao projeto correto e trabalhar sempre com a versão mais recente.

## Observação

Este README descreve a organização e as responsabilidades conhecidas dos arquivos do repositório. Quando workflows, scripts ou funcionalidades forem criados ou modificados, esta documentação deverá ser revisada para continuar refletindo o conteúdo real do projeto.
