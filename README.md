# HYDRA MONITOR

Repositório com ferramentas de monitoramento e análise para o Priston Tale Brasil, servidor **Awell**.

Atualmente, o repositório reúne dois projetos independentes em funcionamento e reserva espaço para um terceiro projeto futuro.

## Projetos

### 1. HYDRA MONITOR

Painel e sistema de monitoramento do ranking de clãs do Bellatra no servidor Awell.

- Consulta periódica do ranking oficial do Bellatra.
- Acompanhamento da posição e pontuação do CLÃ HYDRA.
- Comparação com clãs concorrentes.
- Histórico de consultas, semanas e eventos.
- Alertas pelo Telegram sobre mudanças de liderança e outros eventos configurados.

**Página:** `index.html`

### 2. SOD CHARACTER ANALYTICS

Painel de coleta e análise individual dos personagens identificados durante o SOD no servidor Awell.

- Registro de personagem, clã, classe e pontuação observada.
- Histórico das observações e alterações de pontuação.
- Ranking de personagens pela melhor pontuação observada na semana.
- Comparativo entre clãs com base nos personagens identificados.
- Gráfico de evolução da pontuação identificada por clã durante a semana.
- Comparativo de desempenho entre semanas, quando houver dados de semanas distintas.
- Seção **Destaques da Semana**, com maiores aumentos observados, primeiras identificações disponíveis na semana, clãs com mais personagens em evolução e maior aumento individual e por clã.
- Gráfico de **Evolução individual dos personagens**, com seleção do personagem sincronizada aos filtros superiores de clã e semana, pontuação inicial e final observada e variação durante a semana.
- **Análise por classe**, com quantidade de personagens identificados, soma dos melhores registros individuais, maior pontuação observada e personagem destaque por classe na semana mais recente.
- Aba **Atividade**, com filtros por semana e clã, para identificar personagens com aumentos repetidos, sequências recentes sem alteração observada e retomadas de aumento após intervalos sem mudança. A análise usa observações consecutivas do mesmo personagem dentro da semana.

**Página:** `sod.html`

**Limitações importantes:** a soma dos melhores registros individuais identificados não representa a pontuação oficial do clã e pode não incluir todos os participantes. Os aumentos individuais são calculados pela diferença entre a primeira e a última pontuação coletada para o personagem na semana. O horário da coleta não comprova o momento exato em que os pontos foram obtidos. A primeira identificação disponível no histórico da semana não confirma que o personagem começou a participar do SOD naquele momento.

### 3. HYDRA SOD ANALYTICS — projeto futuro

Projeto planejado para análises mais aprofundadas do desempenho no SOD, como desempenho por rodada, monstros, grupos e outros indicadores que serão definidos quando o desenvolvimento começar.

---

## Arquivos do repositório

| Arquivo ou pasta | Projeto | Finalidade |
|---|---|---|
| `index.html` | HYDRA MONITOR | Página principal do painel de monitoramento do ranking Bellatra. |
| `monitor.py` | HYDRA MONITOR | Coleta e processa informações do ranking Bellatra, atualiza o histórico e executa a lógica de monitoramento e alertas. |
| `historico.json` | HYDRA MONITOR | Armazena o histórico de consultas, pontuações, eventos e registros semanais do Bellatra. |
| `diagnostico.py` | HYDRA MONITOR | Ferramenta auxiliar para diagnosticar a consulta e a leitura do ranking. |
| `sod.html` | SOD CHARACTER ANALYTICS | Página principal do painel: visão geral, ranking de personagens, evolução individual, análise por classe, atividade dos personagens, análise de clãs, evolução semanal, comparação entre semanas, destaques e histórico. |
| `teste_personagens.py` | SOD CHARACTER ANALYTICS | Coleta informações dos personagens identificados no SOD, incluindo clã, classe e pontuação, e registra observações históricas. |
| `historico_personagens.json` | SOD CHARACTER ANALYTICS | Armazena as observações históricas dos personagens coletados, com data da coleta, semana, clã, classe e pontuação. |
| `requirements.txt` | Compartilhado | Lista as bibliotecas Python necessárias aos scripts de coleta e monitoramento. |
| `.github/workflows/` | Automação | Contém os fluxos do GitHub Actions que executam tarefas agendadas dos projetos. |
| `README.md` | Repositório | Documentação geral dos projetos e arquivos. |

### Nota sobre a análise de atividade

A análise classifica como “sem alteração” apenas a pontuação que permaneceu igual em coletas consecutivas; isso não comprova inatividade no jogo. “Retomada” indica aumento de pontuação após pelo menos dois intervalos consecutivos sem mudança observada. Os resultados dependem da frequência e da cobertura das coletas.

## Relação entre os projetos

Os projetos compartilham o mesmo repositório GitHub, mas têm objetivos e dados separados:

- **HYDRA MONITOR:** acompanha o ranking de clãs do Bellatra.
- **SOD CHARACTER ANALYTICS:** acompanha personagens identificados no SOD e analisa suas pontuações observadas.
- **HYDRA SOD ANALYTICS:** será desenvolvido futuramente para análises específicas e aprofundadas do SOD.

Os históricos são separados: `historico.json` pertence ao HYDRA MONITOR e `historico_personagens.json` pertence ao SOD CHARACTER ANALYTICS. Uma alteração em um projeto não deve modificar arquivos do outro sem necessidade explícita de integração.

## Execução e publicação

### Painéis web

As páginas HTML são publicadas pelo GitHub Pages:

- HYDRA MONITOR: https://difyca.github.io/hydra-monitor/
- SOD CHARACTER ANALYTICS: https://difyca.github.io/hydra-monitor/sod.html

Os painéis utilizam seus respectivos arquivos JSON de histórico. Para exibir dados atualizados, os arquivos correspondentes precisam estar publicados no repositório.

### GitHub Actions

Os scripts podem ser executados automaticamente pelos workflows localizados em `.github/workflows/`. O agendamento e as configurações de cada automação devem ser consultados diretamente no respectivo arquivo.

### Telegram

O HYDRA MONITOR utiliza um bot do Telegram para enviar alertas. As credenciais são configuradas como secrets do GitHub Actions:

- `TELEGRAM_BOT_TOKEN`
- `TELEGRAM_CHAT_ID`

**Segurança:** nunca publique tokens, senhas ou outras credenciais no código, no README ou em commits.

## Convenções de manutenção

1. Ao criar um arquivo, adicionar sua descrição nesta documentação.
2. Ao alterar a responsabilidade de um arquivo ou adicionar uma funcionalidade importante, atualizar a descrição correspondente.
3. Ao iniciar o terceiro projeto, criar sua seção e documentar seus arquivos e automações.
4. Manter separados os históricos e os arquivos específicos de cada projeto.
5. Usar mensagens de commit curtas e claras, descrevendo a alteração realizada.
6. Antes de substituir um arquivo, conferir se ele pertence ao projeto correto e trabalhar sempre com a versão mais recente.

Este README deve ser revisado sempre que a estrutura, os arquivos ou as funcionalidades do repositório forem alterados.
