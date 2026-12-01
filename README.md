<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="theme-color" content="#0b1220">
<title>SOD CHARACTER ANALYTICS | Awell</title>
<style>
:root{--bg:#0b1220;--panel:#151f30;--panel2:#18263a;--line:#26364d;--text:#edf4ff;--muted:#8fa6c3;--blue:#62a5ff;--green:#29d6a0;--gold:#ffc65c;--red:#ff687d;--purple:#b89aff}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--text);font:14px/1.5 Inter,Segoe UI,Arial,sans-serif}
.wrap{max-width:1240px;margin:auto;padding:28px 22px 50px}.top{display:flex;justify-content:space-between;align-items:center;gap:18px;margin-bottom:24px}
.brand{display:flex;align-items:center;gap:14px}.logo{width:48px;height:48px;border-radius:14px;background:#213552;display:grid;place-items:center;font-size:25px}.brand h1{font-size:23px;letter-spacing:1.5px;margin:0}.brand p{margin:2px 0 0;color:var(--muted);font-size:11px;letter-spacing:1.4px}
.status{text-align:right;color:var(--green);font-size:12px;font-weight:700}.status small{display:block;color:var(--muted);font-weight:400;margin-top:4px}
.tabs{display:flex;gap:7px;flex-wrap:wrap;border-bottom:1px solid var(--line);margin-bottom:20px;padding-bottom:12px}
.tab{border:1px solid var(--line);background:transparent;color:var(--muted);padding:10px 16px;border-radius:9px;cursor:pointer;font-weight:650}
.tab.active{background:#233a58;border-color:#41658e;color:#fff}.view{display:none}.view.active{display:block}
.grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}.card,.panel{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:18px}
.metric-label,.eyebrow{color:var(--muted);font-size:10px;text-transform:uppercase;letter-spacing:1px}.metric{font-size:27px;font-weight:800;margin-top:8px;overflow-wrap:anywhere}.blue{color:var(--blue)}.green{color:var(--green)}.gold{color:var(--gold)}.purple{color:var(--purple)}
.panel{margin-top:16px}.panel h2{font-size:16px;margin:0 0 5px}.sub{color:var(--muted);font-size:12px;margin:0 0 16px}
.filters{display:flex;gap:10px;flex-wrap:wrap;margin:14px 0}.filters input,.filters select{background:#0e1929;border:1px solid var(--line);border-radius:8px;color:var(--text);padding:10px 12px;min-width:180px}
.table-wrap{overflow:auto}table{width:100%;border-collapse:collapse;min-width:620px}th,td{text-align:left;padding:12px 10px;border-bottom:1px solid var(--line);white-space:nowrap}th{font-size:10px;color:var(--muted);text-transform:uppercase;letter-spacing:.7px}td{font-size:12px}
.pill{display:inline-block;padding:4px 8px;border-radius:30px;background:#233650;color:#cfe3ff;font-size:11px}.clan-title{font-size:15px;font-weight:750;margin-bottom:10px}.clan-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.bar-row{display:grid;grid-template-columns:120px 1fr 90px;gap:10px;align-items:center;margin:12px 0;font-size:12px}.bar{height:9px;background:#0d1726;border-radius:20px;overflow:hidden}.bar span{display:block;height:100%;background:var(--blue);border-radius:20px}
.chart{width:100%;height:260px;display:block}.empty{padding:28px;text-align:center;color:var(--muted)}.note{color:var(--muted);font-size:11px;margin-top:12px}
.evolution-wrap{width:100%;overflow-x:auto}.evolution-svg{display:block;width:100%;min-width:620px;height:auto}.evolution-legend{display:flex;flex-wrap:wrap;gap:12px 18px;margin:10px 0 0}.legend-item{display:flex;align-items:center;gap:7px;color:#c5d3e5;font-size:11px}.legend-dot{width:9px;height:9px;border-radius:50%;display:inline-block}.evolution-note{color:var(--muted);font-size:11px;margin:10px 0 0}
.weekly-comparison{margin:0 0 16px;background:var(--panel2)}
.comparison-status{padding:13px 15px;border:1px dashed var(--line);border-radius:10px;color:var(--muted);font-size:12px;line-height:1.6}
.comparison-positive{color:var(--green);font-weight:750}
.comparison-negative{color:var(--red);font-weight:750}
.comparison-neutral{color:var(--muted)}
.comparison-table{min-width:720px}
.history-card{display:flex;justify-content:space-between;gap:12px;padding:12px 0;border-bottom:1px solid var(--line)}.history-card:last-child{border:0}
@media(max-width:850px){.grid{grid-template-columns:repeat(2,minmax(0,1fr))}.clan-grid{grid-template-columns:1fr 1fr}}
@media(max-width:560px){.wrap{padding:18px 12px 35px}.top{align-items:flex-start;flex-direction:column}.status{text-align:left}.brand h1{font-size:18px}.grid{grid-template-columns:1fr 1fr}.metric{font-size:21px}.clan-grid{grid-template-columns:1fr}.tab{padding:9px 11px;font-size:12px}.bar-row{grid-template-columns:90px 1fr 76px}}

/* Janela "Sobre este projeto" */
.about-trigger{display:inline-flex;align-items:center;gap:6px;margin-top:9px;padding:6px 10px;border:1px solid var(--line);border-radius:8px;background:transparent;color:var(--muted);font-size:11px;font-weight:650;cursor:pointer;transition:.2s}
.about-trigger:hover,.about-trigger:focus-visible{border-color:var(--blue);color:var(--text);background:#1b2b42;outline:none}
.about-dialog{width:min(620px,calc(100% - 28px));max-height:min(82vh,760px);padding:0;border:1px solid var(--line);border-radius:16px;background:var(--panel);color:var(--text);box-shadow:0 24px 80px #0009}
.about-dialog::backdrop{background:rgba(3,8,16,.78);backdrop-filter:blur(3px)}
.about-content{padding:24px}
.about-header{display:flex;align-items:flex-start;justify-content:space-between;gap:16px;margin-bottom:18px}
.about-header h2{margin:0;font-size:19px;letter-spacing:.3px}
.about-kicker{margin:4px 0 0;color:var(--muted);font-size:11px;letter-spacing:1px;text-transform:uppercase}
.about-close{flex:0 0 auto;width:34px;height:34px;border:1px solid var(--line);border-radius:9px;background:#0e1929;color:var(--text);font-size:20px;cursor:pointer}
.about-section{padding:13px 0;border-top:1px solid var(--line)}
.about-section h3{margin:0 0 6px;color:var(--blue);font-size:13px}
.about-section p{margin:0;color:#c5d3e5;font-size:13px;line-height:1.65}
.about-section ul{margin:7px 0 0;padding-left:19px;color:#c5d3e5;font-size:13px;line-height:1.75}
@media(max-width:560px){.about-content{padding:19px}.about-header h2{font-size:16px}}


/* Destaques da semana */
.highlights-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;margin:14px 0}
.highlight-metric{background:var(--panel2);border:1px solid var(--line);border-radius:11px;padding:13px}
.highlight-metric .metric-label{font-size:9px}
.highlight-metric strong{display:block;font-size:20px;margin-top:6px;overflow-wrap:anywhere}
.highlight-columns{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:14px}
.highlight-box{background:#101b2b;border:1px solid var(--line);border-radius:11px;padding:14px;min-width:0}
.highlight-box h3{font-size:13px;margin:0 0 10px;color:var(--blue)}
.highlight-list{margin:0;padding:0;list-style:none}
.highlight-list li{display:flex;justify-content:space-between;gap:12px;padding:9px 0;border-bottom:1px solid var(--line);font-size:12px}
.highlight-list li:last-child{border:0}
.highlight-list small{display:block;color:var(--muted);font-size:10px}
.highlight-value{font-weight:750;text-align:right;white-space:nowrap}
.highlight-caveat{color:var(--muted);font-size:11px;line-height:1.6;margin:12px 0 0}
@media(max-width:850px){.highlights-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:560px){.highlight-columns{grid-template-columns:1fr}.highlight-metric strong{font-size:18px}}


/* Evolução individual */
.person-evolution-controls{display:flex;gap:10px;flex-wrap:wrap;margin:14px 0}
.person-evolution-controls select{background:#0e1929;border:1px solid var(--line);border-radius:8px;color:var(--text);padding:10px 12px;min-width:210px}
.person-chart-wrap{width:100%;overflow-x:auto}
.person-chart{display:block;width:100%;min-width:580px;height:auto}
.person-chart-legend{display:flex;gap:18px;flex-wrap:wrap;color:var(--muted);font-size:11px;margin-top:8px}
.person-chart-summary{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:12px 0}
.person-chart-summary>div{background:var(--panel2);border:1px solid var(--line);border-radius:9px;padding:11px}
.person-chart-summary strong{display:block;font-size:17px;margin-top:4px}
@media(max-width:560px){.person-chart-summary{grid-template-columns:1fr}}

</style>
</head>
<body>
<div class="wrap">
<header class="top">
  <div class="brand"><div class="logo">⚔️</div><div><h1>SOD CHARACTER ANALYTICS</h1><p>PRISTON TALE BRASIL · AWELL</p><button class="about-trigger" id="about-open" type="button" aria-haspopup="dialog" aria-controls="about-dialog">ⓘ Sobre este projeto</button></div></div>
  <div class="status" id="status">● CARREGANDO DADOS<small id="updated">Aguardando histórico</small></div>
</header>

<nav class="tabs" aria-label="Seções do painel">
  <button class="tab active" data-tab="overview">Visão geral</button>
  <button class="tab" data-tab="characters">Personagens</button>
  <button class="tab" data-tab="clans">Clãs</button>
  <button class="tab" data-tab="history">Histórico</button>
</nav>

<section class="view active" id="overview">
  <div class="grid">
    <div class="card"><div class="metric-label">Personagens identificados</div><div class="metric blue" id="m-characters">—</div></div>
    <div class="card"><div class="metric-label">Clãs identificados</div><div class="metric gold" id="m-clans">—</div></div>
    <div class="card"><div class="metric-label">Observações registradas</div><div class="metric green" id="m-observations">—</div></div>
    <div class="card"><div class="metric-label">Melhores registros por clã/semana</div><div class="metric purple" id="m-best">—</div></div>
  </div>
  <div class="panel"><h2>Personagens com maior pontuação observada</h2><p class="sub">Maior pontuação registrada para cada personagem nesta semana, conforme as observações armazenadas.</p><div id="top-characters"></div></div>

  <div class="panel" id="weekly-highlights">
    <h2>Destaques da Semana</h2>
    <p class="sub">Resumo da evolução dos personagens e da atividade identificada dos clãs na semana mais recente.</p>
    <div id="weekly-highlights-content"></div>
  </div>
  <div class="panel"><h2>Distribuição por clã</h2><p class="sub">Quantidade de personagens distintos identificados em cada clã.</p><div id="clan-bars"></div></div>
  <p class="note" id="data-note"></p>
</section>

<section class="view" id="characters">
  <div class="panel"><h2>Ranking de personagens</h2><p class="sub">Uma linha por personagem, usando sua maior pontuação observada na semana selecionada.</p>
    <div class="filters"><input id="character-search" type="search" placeholder="Buscar personagem..."><select id="character-clan"><option value="">Todos os clãs</option></select><select id="character-class"><option value="">Todas as classes</option></select><select id="character-week"><option value="">Todas as semanas</option></select></div>
    <div class="table-wrap"><table><thead><tr><th>Personagem</th><th>Clã</th><th>Classe</th><th>Melhor pontuação observada</th><th>Último registro</th></tr></thead><tbody id="characters-body"></tbody></table></div>
  </div>
  <div class="panel">
    <h2>Evolução individual dos personagens</h2>
    <p class="sub">Acompanhe como a pontuação observada de um personagem mudou ao longo das coletas da semana selecionada.</p>
    <div class="person-evolution-controls">
      <select id="character-evolution-person"><option value="">Selecione um personagem</option></select>
    </div>
    <div id="character-evolution-chart"><div class="empty">Selecione um personagem para visualizar sua evolução.</div></div>
    <p class="note">O gráfico utiliza os horários das consultas do coletor. Eles indicam quando a pontuação foi observada, não necessariamente quando os pontos foram obtidos.</p>
  </div>
</section>

<section class="view" id="clans">
  <div class="panel"><h2>Comparativo entre clãs</h2><p class="sub">Soma dos melhores registros individuais identificados por clã na semana selecionada. Não representa a pontuação oficial do ranking de clãs.</p><div class="filters"><select id="clan-week"><option value="">Semana mais recente</option></select></div><div class="panel" style="margin:0 0 16px;background:var(--panel2)"><h2>Evolução da pontuação identificada por clã</h2><p class="sub">Soma das pontuações mais recentes observadas para cada personagem identificado, ao longo das coletas da semana selecionada.</p><div id="clan-evolution"></div><p class="evolution-note">A escala vertical é ajustada para destacar as variações. Os valores representam apenas personagens identificados pelo coletor, não a pontuação oficial do clã.</p></div><div class="panel weekly-comparison"><h2>Comparativo de desempenho entre semanas</h2><p class="sub">Compara a soma dos melhores registros individuais identificados de cada clã na semana selecionada com a semana anterior disponível.</p><div id="clan-weekly-comparison"></div></div><div id="clan-cards" class="clan-grid"></div></div>
</section>

<section class="view" id="history">
  <div class="panel"><h2>Histórico de coletas</h2><p class="sub">Exibe a primeira pontuação observada e somente os horários em que ela mudou.</p><div class="filters"><select id="history-week"><option value="">Todas as semanas</option></select><select id="history-clan"><option value="">Todos os clãs</option></select></div><div id="history-list"></div></div>
  <div class="panel"><h2>Últimas observações</h2><div class="table-wrap"><table><thead><tr><th>Data da coleta</th><th>Personagem</th><th>Clã</th><th>Classe</th><th>Pontuação observada</th><th>Variação de pontos</th></tr></thead><tbody id="history-body"></tbody></table></div></div>
</section>
</div>

<script>
const DADOS_INICIAIS = {"versao":1,"fuso_horario":"America/Sao_Paulo","regra_semana":"sábado a sexta-feira","observacoes":[{"consultado_em":"2026-11-29T14:21:25.270779-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"Krares","pontuacao":46627932,"pontuacao_texto":"46.627.932","data_registro_site":"28/11/2026 02:19","icone_classe":"icone_ranking_07.gif","classe_pt":"Mago","classe_en":"Magician","sigla_en":"MG","sigla_pt":null},{"consultado_em":"2026-11-29T14:21:25.270779-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"Inspicial","pontuacao":38299233,"pontuacao_texto":"38.299.233","data_registro_site":"28/11/2026 02:38","icone_classe":"icone_ranking_08.gif","classe_pt":"Sacerdotisa","classe_en":"Priestess","sigla_en":"PRS","sigla_pt":"SC"},{"consultado_em":"2026-11-29T14:21:25.270779-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"OlhouSorriu","pontuacao":7091568,"pontuacao_texto":"7.091.568","data_registro_site":"28/11/2026 02:19","icone_classe":"icone_ranking_10.gif","classe_pt":"Xamã","classe_en":"Shaman","sigla_en":"SS","sigla_pt":"XM"},{"consultado_em":"2026-11-29T14:21:25.270779-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"zTh4nOs","pontuacao":6433449,"pontuacao_texto":"6.433.449","data_registro_site":"28/11/2026 02:19","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-29T14:21:25.270779-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"PANICO","personagem":"AnabolicoXD","pontuacao":40141122,"pontuacao_texto":"40.141.122","data_registro_site":"28/11/2026 23:08","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-29T14:21:25.270779-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"PANICO","personagem":"CostelaGold","pontuacao":29974674,"pontuacao_texto":"29.974.674","data_registro_site":"28/11/2026 23:08","icone_classe":"icone_ranking_03.gif","classe_pt":"Arqueira","classe_en":"Archer","sigla_en":"AS","sigla_pt":null},{"consultado_em":"2026-11-29T14:21:25.270779-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"PANICO","personagem":"SENYX","pontuacao":22431570,"pontuacao_texto":"22.431.570","data_registro_site":"28/11/2026 23:08","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-29T14:21:25.270779-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"lBones","pontuacao":24582708,"pontuacao_texto":"24.582.708","data_registro_site":"28/11/2026 21:51","icone_classe":"icone_ranking_10.gif","classe_pt":"Xamã","classe_en":"Shaman","sigla_en":"SS","sigla_pt":"XM"},{"consultado_em":"2026-11-29T14:21:25.270779-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"ArautodaGuerra","pontuacao":19769991,"pontuacao_texto":"19.769.991","data_registro_site":"28/11/2026 21:32","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-29T14:21:25.270779-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"HunterSouls","pontuacao":17262816,"pontuacao_texto":"17.262.816","data_registro_site":"28/11/2026 21:51","icone_classe":"icone_ranking_07.gif","classe_pt":"Mago","classe_en":"Magician","sigla_en":"MG","sigla_pt":null},{"consultado_em":"2026-11-29T14:23:56.415062-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"Krares","pontuacao":46627932,"pontuacao_texto":"46.627.932","data_registro_site":"28/11/2026 02:19","icone_classe":"icone_ranking_07.gif","classe_pt":"Mago","classe_en":"Magician","sigla_en":"MG","sigla_pt":null},{"consultado_em":"2026-11-29T14:23:56.415062-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"Inspicial","pontuacao":38299233,"pontuacao_texto":"38.299.233","data_registro_site":"28/11/2026 02:38","icone_classe":"icone_ranking_08.gif","classe_pt":"Sacerdotisa","classe_en":"Priestess","sigla_en":"PRS","sigla_pt":"SC"},{"consultado_em":"2026-11-29T14:23:56.415062-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"OlhouSorriu","pontuacao":7091568,"pontuacao_texto":"7.091.568","data_registro_site":"28/11/2026 02:19","icone_classe":"icone_ranking_10.gif","classe_pt":"Xamã","classe_en":"Shaman","sigla_en":"SS","sigla_pt":"XM"},{"consultado_em":"2026-11-29T14:23:56.415062-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"zTh4nOs","pontuacao":6433449,"pontuacao_texto":"6.433.449","data_registro_site":"28/11/2026 02:19","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-29T14:23:56.415062-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"PANICO","personagem":"AnabolicoXD","pontuacao":40141122,"pontuacao_texto":"40.141.122","data_registro_site":"28/11/2026 23:08","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-29T14:23:56.415062-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"PANICO","personagem":"CostelaGold","pontuacao":29974674,"pontuacao_texto":"29.974.674","data_registro_site":"28/11/2026 23:08","icone_classe":"icone_ranking_03.gif","classe_pt":"Arqueira","classe_en":"Archer","sigla_en":"AS","sigla_pt":null},{"consultado_em":"2026-11-29T14:23:56.415062-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"PANICO","personagem":"SENYX","pontuacao":22431570,"pontuacao_texto":"22.431.570","data_registro_site":"28/11/2026 23:08","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-29T14:23:56.415062-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"lBones","pontuacao":24582708,"pontuacao_texto":"24.582.708","data_registro_site":"28/11/2026 21:51","icone_classe":"icone_ranking_10.gif","classe_pt":"Xamã","classe_en":"Shaman","sigla_en":"SS","sigla_pt":"XM"},{"consultado_em":"2026-11-29T14:23:56.415062-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"ArautodaGuerra","pontuacao":19769991,"pontuacao_texto":"19.769.991","data_registro_site":"28/11/2026 21:32","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-29T14:23:56.415062-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"HunterSouls","pontuacao":17262816,"pontuacao_texto":"17.262.816","data_registro_site":"28/11/2026 21:51","icone_classe":"icone_ranking_07.gif","classe_pt":"Mago","classe_en":"Magician","sigla_en":"MG","sigla_pt":null},{"consultado_em":"2026-11-29T14:25:36.146673-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"Krares","pontuacao":46627932,"pontuacao_texto":"46.627.932","data_registro_site":"28/11/2026 02:19","icone_classe":"icone_ranking_07.gif","classe_pt":"Mago","classe_en":"Magician","sigla_en":"MG","sigla_pt":null},{"consultado_em":"2026-11-29T14:25:36.146673-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"Inspicial","pontuacao":38299233,"pontuacao_texto":"38.299.233","data_registro_site":"28/11/2026 02:38","icone_classe":"icone_ranking_08.gif","classe_pt":"Sacerdotisa","classe_en":"Priestess","sigla_en":"PRS","sigla_pt":"SC"},{"consultado_em":"2026-11-29T14:25:36.146673-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"OlhouSorriu","pontuacao":7091568,"pontuacao_texto":"7.091.568","data_registro_site":"28/11/2026 02:19","icone_classe":"icone_ranking_10.gif","classe_pt":"Xamã","classe_en":"Shaman","sigla_en":"SS","sigla_pt":"XM"},{"consultado_em":"2026-11-29T14:25:36.146673-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"zTh4nOs","pontuacao":6433449,"pontuacao_texto":"6.433.449","data_registro_site":"28/11/2026 02:19","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-29T14:25:36.146673-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"PANICO","personagem":"AnabolicoXD","pontuacao":40141122,"pontuacao_texto":"40.141.122","data_registro_site":"28/11/2026 23:08","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-29T14:25:36.146673-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"PANICO","personagem":"CostelaGold","pontuacao":29974674,"pontuacao_texto":"29.974.674","data_registro_site":"28/11/2026 23:08","icone_classe":"icone_ranking_03.gif","classe_pt":"Arqueira","classe_en":"Archer","sigla_en":"AS","sigla_pt":null},{"consultado_em":"2026-11-29T14:25:36.146673-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"PANICO","personagem":"SENYX","pontuacao":22431570,"pontuacao_texto":"22.431.570","data_registro_site":"28/11/2026 23:08","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-29T14:25:36.146673-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"lBones","pontuacao":24582708,"pontuacao_texto":"24.582.708","data_registro_site":"28/11/2026 21:51","icone_classe":"icone_ranking_10.gif","classe_pt":"Xamã","classe_en":"Shaman","sigla_en":"SS","sigla_pt":"XM"},{"consultado_em":"2026-11-29T14:25:36.146673-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"ArautodaGuerra","pontuacao":19769991,"pontuacao_texto":"19.769.991","data_registro_site":"28/11/2026 21:32","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-29T14:25:36.146673-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"HunterSouls","pontuacao":17262816,"pontuacao_texto":"17.262.816","data_registro_site":"28/11/2026 21:51","icone_classe":"icone_ranking_07.gif","classe_pt":"Mago","classe_en":"Magician","sigla_en":"MG","sigla_pt":null},{"consultado_em":"2026-11-29T14:35:55.387746-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"Krares","pontuacao":46627932,"pontuacao_texto":"46.627.932","data_registro_site":"28/11/2026 02:19","icone_classe":"icone_ranking_07.gif","classe_pt":"Mago","classe_en":"Magician","sigla_en":"MG","sigla_pt":null},{"consultado_em":"2026-11-29T14:35:55.387746-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"Inspicial","pontuacao":38299233,"pontuacao_texto":"38.299.233","data_registro_site":"28/11/2026 02:38","icone_classe":"icone_ranking_08.gif","classe_pt":"Sacerdotisa","classe_en":"Priestess","sigla_en":"PRS","sigla_pt":"SC"},{"consultado_em":"2026-11-29T14:35:55.387746-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"OlhouSorriu","pontuacao":7091568,"pontuacao_texto":"7.091.568","data_registro_site":"28/11/2026 02:19","icone_classe":"icone_ranking_10.gif","classe_pt":"Xamã","classe_en":"Shaman","sigla_en":"SS","sigla_pt":"XM"},{"consultado_em":"2026-11-29T14:35:55.387746-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"zTh4nOs","pontuacao":6433449,"pontuacao_texto":"6.433.449","data_registro_site":"28/11/2026 02:19","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-29T14:35:55.387746-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"PANICO","personagem":"AnabolicoXD","pontuacao":40141122,"pontuacao_texto":"40.141.122","data_registro_site":"28/11/2026 23:08","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-29T14:35:55.387746-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"PANICO","personagem":"CostelaGold","pontuacao":29974674,"pontuacao_texto":"29.974.674","data_registro_site":"28/11/2026 23:08","icone_classe":"icone_ranking_03.gif","classe_pt":"Arqueira","classe_en":"Archer","sigla_en":"AS","sigla_pt":null},{"consultado_em":"2026-11-29T14:35:55.387746-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"PANICO","personagem":"SENYX","pontuacao":22431570,"pontuacao_texto":"22.431.570","data_registro_site":"28/11/2026 23:08","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-29T14:35:55.387746-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"lBones","pontuacao":24582708,"pontuacao_texto":"24.582.708","data_registro_site":"28/11/2026 21:51","icone_classe":"icone_ranking_10.gif","classe_pt":"Xamã","classe_en":"Shaman","sigla_en":"SS","sigla_pt":"XM"},{"consultado_em":"2026-11-29T14:35:55.387746-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"ArautodaGuerra","pontuacao":19769991,"pontuacao_texto":"19.769.991","data_registro_site":"28/11/2026 21:32","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-29T14:35:55.387746-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"HunterSouls","pontuacao":17262816,"pontuacao_texto":"17.262.816","data_registro_site":"28/11/2026 21:51","icone_classe":"icone_ranking_07.gif","classe_pt":"Mago","classe_en":"Magician","sigla_en":"MG","sigla_pt":null},{"consultado_em":"2026-11-29T15:31:11.957492-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"Krares","pontuacao":46627932,"pontuacao_texto":"46.627.932","data_registro_site":"28/11/2026 02:19","icone_classe":"icone_ranking_07.gif","classe_pt":"Mago","classe_en":"Magician","sigla_en":"MG","sigla_pt":null},{"consultado_em":"2026-11-29T15:31:11.957492-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"Inspicial","pontuacao":38299233,"pontuacao_texto":"38.299.233","data_registro_site":"28/11/2026 02:38","icone_classe":"icone_ranking_08.gif","classe_pt":"Sacerdotisa","classe_en":"Priestess","sigla_en":"PRS","sigla_pt":"SC"},{"consultado_em":"2026-11-29T15:31:11.957492-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"OlhouSorriu","pontuacao":7091568,"pontuacao_texto":"7.091.568","data_registro_site":"28/11/2026 02:19","icone_classe":"icone_ranking_10.gif","classe_pt":"Xamã","classe_en":"Shaman","sigla_en":"SS","sigla_pt":"XM"},{"consultado_em":"2026-11-29T15:31:11.957492-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"zTh4nOs","pontuacao":6433449,"pontuacao_texto":"6.433.449","data_registro_site":"28/11/2026 02:19","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-29T15:31:11.957492-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"PANICO","personagem":"AnabolicoXD","pontuacao":40141122,"pontuacao_texto":"40.141.122","data_registro_site":"28/11/2026 23:08","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-29T15:31:11.957492-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"PANICO","personagem":"CostelaGold","pontuacao":29974674,"pontuacao_texto":"29.974.674","data_registro_site":"28/11/2026 23:08","icone_classe":"icone_ranking_03.gif","classe_pt":"Arqueira","classe_en":"Archer","sigla_en":"AS","sigla_pt":null},{"consultado_em":"2026-11-29T15:31:11.957492-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"PANICO","personagem":"SENYX","pontuacao":22431570,"pontuacao_texto":"22.431.570","data_registro_site":"28/11/2026 23:08","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-29T15:31:11.957492-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"lBones","pontuacao":24582708,"pontuacao_texto":"24.582.708","data_registro_site":"28/11/2026 21:51","icone_classe":"icone_ranking_10.gif","classe_pt":"Xamã","classe_en":"Shaman","sigla_en":"SS","sigla_pt":"XM"},{"consultado_em":"2026-11-29T15:31:11.957492-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"ArautodaGuerra","pontuacao":19769991,"pontuacao_texto":"19.769.991","data_registro_site":"28/11/2026 21:32","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-29T15:31:11.957492-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"HunterSouls","pontuacao":17262816,"pontuacao_texto":"17.262.816","data_registro_site":"28/11/2026 21:51","icone_classe":"icone_ranking_07.gif","classe_pt":"Mago","classe_en":"Magician","sigla_en":"MG","sigla_pt":null},{"consultado_em":"2026-11-29T20:27:35.053531-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"Krares","pontuacao":46627932,"pontuacao_texto":"46.627.932","data_registro_site":"28/11/2026 02:19","icone_classe":"icone_ranking_07.gif","classe_pt":"Mago","classe_en":"Magician","sigla_en":"MG","sigla_pt":null},{"consultado_em":"2026-11-29T20:27:35.053531-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"Inspicial","pontuacao":38299233,"pontuacao_texto":"38.299.233","data_registro_site":"28/11/2026 02:38","icone_classe":"icone_ranking_08.gif","classe_pt":"Sacerdotisa","classe_en":"Priestess","sigla_en":"PRS","sigla_pt":"SC"},{"consultado_em":"2026-11-29T20:27:35.053531-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"OlhouSorriu","pontuacao":7091568,"pontuacao_texto":"7.091.568","data_registro_site":"28/11/2026 02:19","icone_classe":"icone_ranking_10.gif","classe_pt":"Xamã","classe_en":"Shaman","sigla_en":"SS","sigla_pt":"XM"},{"consultado_em":"2026-11-29T20:27:35.053531-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"zTh4nOs","pontuacao":6433449,"pontuacao_texto":"6.433.449","data_registro_site":"28/11/2026 02:19","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-29T20:27:35.053531-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"PANICO","personagem":"AnabolicoXD","pontuacao":40141122,"pontuacao_texto":"40.141.122","data_registro_site":"28/11/2026 23:08","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-29T20:27:35.053531-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"PANICO","personagem":"CostelaGold","pontuacao":29974674,"pontuacao_texto":"29.974.674","data_registro_site":"28/11/2026 23:08","icone_classe":"icone_ranking_03.gif","classe_pt":"Arqueira","classe_en":"Archer","sigla_en":"AS","sigla_pt":null},{"consultado_em":"2026-11-29T20:27:35.053531-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"PANICO","personagem":"SENYX","pontuacao":22431570,"pontuacao_texto":"22.431.570","data_registro_site":"28/11/2026 23:08","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-29T20:27:35.053531-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"lBones","pontuacao":24582708,"pontuacao_texto":"24.582.708","data_registro_site":"28/11/2026 21:51","icone_classe":"icone_ranking_10.gif","classe_pt":"Xamã","classe_en":"Shaman","sigla_en":"SS","sigla_pt":"XM"},{"consultado_em":"2026-11-29T20:27:35.053531-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"HunterSouls","pontuacao":21561672,"pontuacao_texto":"21.561.672","data_registro_site":"29/11/2026 17:22","icone_classe":"icone_ranking_07.gif","classe_pt":"Mago","classe_en":"Magician","sigla_en":"MG","sigla_pt":null},{"consultado_em":"2026-11-29T20:27:35.053531-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"ArautodaGuerra","pontuacao":20052783,"pontuacao_texto":"20.052.783","data_registro_site":"29/11/2026 17:22","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-30T00:06:56.165020-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"Krares","pontuacao":50905833,"pontuacao_texto":"50.905.833","data_registro_site":"29/11/2026 22:49","icone_classe":"icone_ranking_07.gif","classe_pt":"Mago","classe_en":"Magician","sigla_en":"MG","sigla_pt":null},{"consultado_em":"2026-11-30T00:06:56.165020-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"Inspicial","pontuacao":46730307,"pontuacao_texto":"46.730.307","data_registro_site":"29/11/2026 23:08","icone_classe":"icone_ranking_08.gif","classe_pt":"Sacerdotisa","classe_en":"Priestess","sigla_en":"PRS","sigla_pt":"SC"},{"consultado_em":"2026-11-30T00:06:56.165020-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"OlhouSorriu","pontuacao":7091568,"pontuacao_texto":"7.091.568","data_registro_site":"28/11/2026 02:19","icone_classe":"icone_ranking_10.gif","classe_pt":"Xamã","classe_en":"Shaman","sigla_en":"SS","sigla_pt":"XM"},{"consultado_em":"2026-11-30T00:06:56.165020-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"zFatiou","pontuacao":6733671,"pontuacao_texto":"6.733.671","data_registro_site":"29/11/2026 22:49","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-30T00:06:56.165020-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"zTh4nOs","pontuacao":6433449,"pontuacao_texto":"6.433.449","data_registro_site":"28/11/2026 02:19","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-30T00:06:56.165020-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"lBones","pontuacao":24582708,"pontuacao_texto":"24.582.708","data_registro_site":"28/11/2026 21:51","icone_classe":"icone_ranking_10.gif","classe_pt":"Xamã","classe_en":"Shaman","sigla_en":"SS","sigla_pt":"XM"},{"consultado_em":"2026-11-30T00:06:56.165020-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"[C]ris™","pontuacao":23166255,"pontuacao_texto":"23.166.255","data_registro_site":"29/11/2026 23:06","icone_classe":"icone_ranking_08.gif","classe_pt":"Sacerdotisa","classe_en":"Priestess","sigla_en":"PRS","sigla_pt":"SC"},{"consultado_em":"2026-11-30T00:06:56.165020-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"ArautodaGuerra","pontuacao":23074113,"pontuacao_texto":"23.074.113","data_registro_site":"29/11/2026 23:06","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-30T00:06:56.165020-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"HunterSouls","pontuacao":21561672,"pontuacao_texto":"21.561.672","data_registro_site":"29/11/2026 17:22","icone_classe":"icone_ranking_07.gif","classe_pt":"Mago","classe_en":"Magician","sigla_en":"MG","sigla_pt":null},{"consultado_em":"2026-11-30T00:06:56.165020-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"bonny¹","pontuacao":17107905,"pontuacao_texto":"17.107.905","data_registro_site":"29/11/2026 23:06","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-30T00:06:56.165020-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"PANICO","personagem":"AnabolicoXD","pontuacao":40141122,"pontuacao_texto":"40.141.122","data_registro_site":"28/11/2026 23:08","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-30T00:06:56.165020-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"PANICO","personagem":"CostelaGold","pontuacao":29974674,"pontuacao_texto":"29.974.674","data_registro_site":"28/11/2026 23:08","icone_classe":"icone_ranking_03.gif","classe_pt":"Arqueira","classe_en":"Archer","sigla_en":"AS","sigla_pt":null},{"consultado_em":"2026-11-30T00:06:56.165020-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"PANICO","personagem":"SENYX","pontuacao":22431570,"pontuacao_texto":"22.431.570","data_registro_site":"28/11/2026 23:08","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-30T00:21:58.089616-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"Krares","pontuacao":50905833,"pontuacao_texto":"50.905.833","data_registro_site":"29/11/2026 22:49","icone_classe":"icone_ranking_07.gif","classe_pt":"Mago","classe_en":"Magician","sigla_en":"MG","sigla_pt":null},{"consultado_em":"2026-11-30T00:21:58.089616-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"Inspicial","pontuacao":46730307,"pontuacao_texto":"46.730.307","data_registro_site":"29/11/2026 23:08","icone_classe":"icone_ranking_08.gif","classe_pt":"Sacerdotisa","classe_en":"Priestess","sigla_en":"PRS","sigla_pt":"SC"},{"consultado_em":"2026-11-30T00:21:58.089616-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"OlhouSorriu","pontuacao":7091568,"pontuacao_texto":"7.091.568","data_registro_site":"28/11/2026 02:19","icone_classe":"icone_ranking_10.gif","classe_pt":"Xamã","classe_en":"Shaman","sigla_en":"SS","sigla_pt":"XM"},{"consultado_em":"2026-11-30T00:21:58.089616-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"zFatiou","pontuacao":6733671,"pontuacao_texto":"6.733.671","data_registro_site":"29/11/2026 22:49","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-30T00:21:58.089616-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"zTh4nOs","pontuacao":6433449,"pontuacao_texto":"6.433.449","data_registro_site":"28/11/2026 02:19","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-30T00:21:58.089616-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"lBones","pontuacao":24582708,"pontuacao_texto":"24.582.708","data_registro_site":"28/11/2026 21:51","icone_classe":"icone_ranking_10.gif","classe_pt":"Xamã","classe_en":"Shaman","sigla_en":"SS","sigla_pt":"XM"},{"consultado_em":"2026-11-30T00:21:58.089616-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"[C]ris™","pontuacao":23166255,"pontuacao_texto":"23.166.255","data_registro_site":"29/11/2026 23:06","icone_classe":"icone_ranking_08.gif","classe_pt":"Sacerdotisa","classe_en":"Priestess","sigla_en":"PRS","sigla_pt":"SC"},{"consultado_em":"2026-11-30T00:21:58.089616-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"ArautodaGuerra","pontuacao":23074113,"pontuacao_texto":"23.074.113","data_registro_site":"29/11/2026 23:06","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-30T00:21:58.089616-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"HunterSouls","pontuacao":21561672,"pontuacao_texto":"21.561.672","data_registro_site":"29/11/2026 17:22","icone_classe":"icone_ranking_07.gif","classe_pt":"Mago","classe_en":"Magician","sigla_en":"MG","sigla_pt":null},{"consultado_em":"2026-11-30T00:21:58.089616-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"bonny¹","pontuacao":17107905,"pontuacao_texto":"17.107.905","data_registro_site":"29/11/2026 23:06","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-30T00:21:58.089616-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"PANICO","personagem":"AnabolicoXD","pontuacao":40141122,"pontuacao_texto":"40.141.122","data_registro_site":"28/11/2026 23:08","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-30T00:21:58.089616-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"PANICO","personagem":"CostelaGold","pontuacao":29974674,"pontuacao_texto":"29.974.674","data_registro_site":"28/11/2026 23:08","icone_classe":"icone_ranking_03.gif","classe_pt":"Arqueira","classe_en":"Archer","sigla_en":"AS","sigla_pt":null},{"consultado_em":"2026-11-30T00:21:58.089616-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"PANICO","personagem":"SENYX","pontuacao":22431570,"pontuacao_texto":"22.431.570","data_registro_site":"28/11/2026 23:08","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-30T01:56:11.294955-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"Krares","pontuacao":50905833,"pontuacao_texto":"50.905.833","data_registro_site":"29/11/2026 22:49","icone_classe":"icone_ranking_07.gif","classe_pt":"Mago","classe_en":"Magician","sigla_en":"MG","sigla_pt":null},{"consultado_em":"2026-11-30T01:56:11.294955-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"Inspicial","pontuacao":46730307,"pontuacao_texto":"46.730.307","data_registro_site":"29/11/2026 23:08","icone_classe":"icone_ranking_08.gif","classe_pt":"Sacerdotisa","classe_en":"Priestess","sigla_en":"PRS","sigla_pt":"SC"},{"consultado_em":"2026-11-30T01:56:11.294955-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"OlhouSorriu","pontuacao":45659247,"pontuacao_texto":"45.659.247","data_registro_site":"30/11/2026 01:42","icone_classe":"icone_ranking_10.gif","classe_pt":"Xamã","classe_en":"Shaman","sigla_en":"SS","sigla_pt":"XM"},{"consultado_em":"2026-11-30T01:56:11.294955-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"TheEnD²","pontuacao":43953087,"pontuacao_texto":"43.953.087","data_registro_site":"30/11/2026 01:22","icone_classe":"icone_ranking_07.gif","classe_pt":"Mago","classe_en":"Magician","sigla_en":"MG","sigla_pt":null},{"consultado_em":"2026-11-30T01:56:11.294955-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"zFatiou","pontuacao":7559706,"pontuacao_texto":"7.559.706","data_registro_site":"30/11/2026 01:22","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-30T01:56:11.294955-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"zTh4nOs","pontuacao":6433449,"pontuacao_texto":"6.433.449","data_registro_site":"28/11/2026 02:19","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-30T01:56:11.294955-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"lBones","pontuacao":24582708,"pontuacao_texto":"24.582.708","data_registro_site":"28/11/2026 21:51","icone_classe":"icone_ranking_10.gif","classe_pt":"Xamã","classe_en":"Shaman","sigla_en":"SS","sigla_pt":"XM"},{"consultado_em":"2026-11-30T01:56:11.294955-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"[C]ris™","pontuacao":23166255,"pontuacao_texto":"23.166.255","data_registro_site":"29/11/2026 23:06","icone_classe":"icone_ranking_08.gif","classe_pt":"Sacerdotisa","classe_en":"Priestess","sigla_en":"PRS","sigla_pt":"SC"},{"consultado_em":"2026-11-30T01:56:11.294955-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"ArautodaGuerra","pontuacao":23074113,"pontuacao_texto":"23.074.113","data_registro_site":"29/11/2026 23:06","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-30T01:56:11.294955-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"HunterSouls","pontuacao":21561672,"pontuacao_texto":"21.561.672","data_registro_site":"29/11/2026 17:22","icone_classe":"icone_ranking_07.gif","classe_pt":"Mago","classe_en":"Magician","sigla_en":"MG","sigla_pt":null},{"consultado_em":"2026-11-30T01:56:11.294955-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"bonny¹","pontuacao":17107905,"pontuacao_texto":"17.107.905","data_registro_site":"29/11/2026 23:06","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-30T01:56:11.294955-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"PANICO","personagem":"AnabolicoXD","pontuacao":40141122,"pontuacao_texto":"40.141.122","data_registro_site":"28/11/2026 23:08","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-30T01:56:11.294955-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"PANICO","personagem":"CostelaGold","pontuacao":29974674,"pontuacao_texto":"29.974.674","data_registro_site":"28/11/2026 23:08","icone_classe":"icone_ranking_03.gif","classe_pt":"Arqueira","classe_en":"Archer","sigla_en":"AS","sigla_pt":null},{"consultado_em":"2026-11-30T01:56:11.294955-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"PANICO","personagem":"SENYX","pontuacao":22431570,"pontuacao_texto":"22.431.570","data_registro_site":"28/11/2026 23:08","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-30T13:26:40.605927-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"Krares","pontuacao":50905833,"pontuacao_texto":"50.905.833","data_registro_site":"29/11/2026 22:49","icone_classe":"icone_ranking_07.gif","classe_pt":"Mago","classe_en":"Magician","sigla_en":"MG","sigla_pt":null},{"consultado_em":"2026-11-30T13:26:40.605927-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"Inspicial","pontuacao":46730307,"pontuacao_texto":"46.730.307","data_registro_site":"29/11/2026 23:08","icone_classe":"icone_ranking_08.gif","classe_pt":"Sacerdotisa","classe_en":"Priestess","sigla_en":"PRS","sigla_pt":"SC"},{"consultado_em":"2026-11-30T13:26:40.605927-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"OlhouSorriu","pontuacao":45659247,"pontuacao_texto":"45.659.247","data_registro_site":"30/11/2026 01:42","icone_classe":"icone_ranking_10.gif","classe_pt":"Xamã","classe_en":"Shaman","sigla_en":"SS","sigla_pt":"XM"},{"consultado_em":"2026-11-30T13:26:40.605927-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"TheEnD²","pontuacao":43953087,"pontuacao_texto":"43.953.087","data_registro_site":"30/11/2026 01:22","icone_classe":"icone_ranking_07.gif","classe_pt":"Mago","classe_en":"Magician","sigla_en":"MG","sigla_pt":null},{"consultado_em":"2026-11-30T13:26:40.605927-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"zFatiou","pontuacao":7559706,"pontuacao_texto":"7.559.706","data_registro_site":"30/11/2026 01:22","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-30T13:26:40.605927-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"zTh4nOs","pontuacao":6433449,"pontuacao_texto":"6.433.449","data_registro_site":"28/11/2026 02:19","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-30T13:26:40.605927-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"lBones","pontuacao":24582708,"pontuacao_texto":"24.582.708","data_registro_site":"28/11/2026 21:51","icone_classe":"icone_ranking_10.gif","classe_pt":"Xamã","classe_en":"Shaman","sigla_en":"SS","sigla_pt":"XM"},{"consultado_em":"2026-11-30T13:26:40.605927-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"[C]ris™","pontuacao":23166255,"pontuacao_texto":"23.166.255","data_registro_site":"29/11/2026 23:06","icone_classe":"icone_ranking_08.gif","classe_pt":"Sacerdotisa","classe_en":"Priestess","sigla_en":"PRS","sigla_pt":"SC"},{"consultado_em":"2026-11-30T13:26:40.605927-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"ArautodaGuerra","pontuacao":23074113,"pontuacao_texto":"23.074.113","data_registro_site":"29/11/2026 23:06","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-30T13:26:40.605927-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"HunterSouls","pontuacao":21561672,"pontuacao_texto":"21.561.672","data_registro_site":"29/11/2026 17:22","icone_classe":"icone_ranking_07.gif","classe_pt":"Mago","classe_en":"Magician","sigla_en":"MG","sigla_pt":null},{"consultado_em":"2026-11-30T13:26:40.605927-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"bonny¹","pontuacao":17107905,"pontuacao_texto":"17.107.905","data_registro_site":"29/11/2026 23:06","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-30T13:26:40.605927-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"PANICO","personagem":"AnabolicoXD","pontuacao":40141122,"pontuacao_texto":"40.141.122","data_registro_site":"28/11/2026 23:08","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-30T13:26:40.605927-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"PANICO","personagem":"CostelaGold","pontuacao":29974674,"pontuacao_texto":"29.974.674","data_registro_site":"28/11/2026 23:08","icone_classe":"icone_ranking_03.gif","classe_pt":"Arqueira","classe_en":"Archer","sigla_en":"AS","sigla_pt":null},{"consultado_em":"2026-11-30T13:26:40.605927-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"PANICO","personagem":"SENYX","pontuacao":22431570,"pontuacao_texto":"22.431.570","data_registro_site":"28/11/2026 23:08","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-30T23:18:29.391210-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"zFatiou","pontuacao":70385457,"pontuacao_texto":"70.385.457","data_registro_site":"30/11/2026 19:54","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-30T23:18:29.391210-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"zTh4nOs","pontuacao":63411150,"pontuacao_texto":"63.411.150","data_registro_site":"30/11/2026 20:14","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-30T23:18:29.391210-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"[Fs]Hiosaki[Br]","pontuacao":60451167,"pontuacao_texto":"60.451.167","data_registro_site":"30/11/2026 20:33","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-30T23:18:29.391210-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"zThorfinn","pontuacao":59810325,"pontuacao_texto":"59.810.325","data_registro_site":"30/11/2026 19:35","icone_classe":"icone_ranking_06.gif","classe_pt":"Cavaleiro","classe_en":"Knight","sigla_en":"KS","sigla_pt":null},{"consultado_em":"2026-11-30T23:18:29.391210-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"Krares","pontuacao":50905833,"pontuacao_texto":"50.905.833","data_registro_site":"29/11/2026 22:49","icone_classe":"icone_ranking_07.gif","classe_pt":"Mago","classe_en":"Magician","sigla_en":"MG","sigla_pt":null},{"consultado_em":"2026-11-30T23:18:29.391210-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"Inspicial","pontuacao":46730307,"pontuacao_texto":"46.730.307","data_registro_site":"29/11/2026 23:08","icone_classe":"icone_ranking_08.gif","classe_pt":"Sacerdotisa","classe_en":"Priestess","sigla_en":"PRS","sigla_pt":"SC"},{"consultado_em":"2026-11-30T23:18:29.391210-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"OlhouSorriu","pontuacao":45659247,"pontuacao_texto":"45.659.247","data_registro_site":"30/11/2026 01:42","icone_classe":"icone_ranking_10.gif","classe_pt":"Xamã","classe_en":"Shaman","sigla_en":"SS","sigla_pt":"XM"},{"consultado_em":"2026-11-30T23:18:29.391210-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"TheEnD²","pontuacao":43953087,"pontuacao_texto":"43.953.087","data_registro_site":"30/11/2026 01:22","icone_classe":"icone_ranking_07.gif","classe_pt":"Mago","classe_en":"Magician","sigla_en":"MG","sigla_pt":null},{"consultado_em":"2026-11-30T23:18:29.391210-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"Resilientes","personagem":"Justiceiro06","pontuacao":9232596,"pontuacao_texto":"9.232.596","data_registro_site":"30/11/2026 19:54","icone_classe":"icone_ranking_03.gif","classe_pt":"Arqueira","classe_en":"Archer","sigla_en":"AS","sigla_pt":null},{"consultado_em":"2026-11-30T23:18:29.391210-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"lBones","pontuacao":24582708,"pontuacao_texto":"24.582.708","data_registro_site":"28/11/2026 21:51","icone_classe":"icone_ranking_10.gif","classe_pt":"Xamã","classe_en":"Shaman","sigla_en":"SS","sigla_pt":"XM"},{"consultado_em":"2026-11-30T23:18:29.391210-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"[C]ris™","pontuacao":23166255,"pontuacao_texto":"23.166.255","data_registro_site":"29/11/2026 23:06","icone_classe":"icone_ranking_08.gif","classe_pt":"Sacerdotisa","classe_en":"Priestess","sigla_en":"PRS","sigla_pt":"SC"},{"consultado_em":"2026-11-30T23:18:29.391210-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"ArautodaGuerra","pontuacao":23074113,"pontuacao_texto":"23.074.113","data_registro_site":"29/11/2026 23:06","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-30T23:18:29.391210-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"HunterSouls","pontuacao":21561672,"pontuacao_texto":"21.561.672","data_registro_site":"29/11/2026 17:22","icone_classe":"icone_ranking_07.gif","classe_pt":"Mago","classe_en":"Magician","sigla_en":"MG","sigla_pt":null},{"consultado_em":"2026-11-30T23:18:29.391210-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"HunterS","personagem":"bonny¹","pontuacao":17107905,"pontuacao_texto":"17.107.905","data_registro_site":"29/11/2026 23:06","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-30T23:18:29.391210-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"PANICO","personagem":"AnabolicoXD","pontuacao":40141122,"pontuacao_texto":"40.141.122","data_registro_site":"28/11/2026 23:08","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null},{"consultado_em":"2026-11-30T23:18:29.391210-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"PANICO","personagem":"CostelaGold","pontuacao":29974674,"pontuacao_texto":"29.974.674","data_registro_site":"28/11/2026 23:08","icone_classe":"icone_ranking_03.gif","classe_pt":"Arqueira","classe_en":"Archer","sigla_en":"AS","sigla_pt":null},{"consultado_em":"2026-11-30T23:18:29.391210-03:00","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","servidor":"Awell","servidor_id":1,"cla":"PANICO","personagem":"SENYX","pontuacao":22431570,"pontuacao_texto":"22.431.570","data_registro_site":"28/11/2026 23:08","icone_classe":"icone_ranking_01.gif","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null}],"resumo_personagens":{"awell|krares":{"servidor":"Awell","personagem":"Krares","classe_pt":"Mago","classe_en":"Magician","sigla_en":"MG","sigla_pt":null,"icone_classe":"icone_ranking_07.gif","recorde_historico":50905833,"data_recorde_historico":"2026-11-30T00:06:56.165020-03:00","semanas":{"2026-11-28":{"semana_fim":"2026-12-04","melhor_pontuacao":50905833,"data_melhor_pontuacao":"2026-11-30T00:06:56.165020-03:00","cla_na_melhor_pontuacao":"Resilientes","quantidade_observacoes":11}},"clans_observados":["Resilientes"],"ultima_observacao":"2026-11-30T23:18:29.391210-03:00"},"awell|inspicial":{"servidor":"Awell","personagem":"Inspicial","classe_pt":"Sacerdotisa","classe_en":"Priestess","sigla_en":"PRS","sigla_pt":"SC","icone_classe":"icone_ranking_08.gif","recorde_historico":46730307,"data_recorde_historico":"2026-11-30T00:06:56.165020-03:00","semanas":{"2026-11-28":{"semana_fim":"2026-12-04","melhor_pontuacao":46730307,"data_melhor_pontuacao":"2026-11-30T00:06:56.165020-03:00","cla_na_melhor_pontuacao":"Resilientes","quantidade_observacoes":11}},"clans_observados":["Resilientes"],"ultima_observacao":"2026-11-30T23:18:29.391210-03:00"},"awell|olhousorriu":{"servidor":"Awell","personagem":"OlhouSorriu","classe_pt":"Xamã","classe_en":"Shaman","sigla_en":"SS","sigla_pt":"XM","icone_classe":"icone_ranking_10.gif","recorde_historico":45659247,"data_recorde_historico":"2026-11-30T01:56:11.294955-03:00","semanas":{"2026-11-28":{"semana_fim":"2026-12-04","melhor_pontuacao":45659247,"data_melhor_pontuacao":"2026-11-30T01:56:11.294955-03:00","cla_na_melhor_pontuacao":"Resilientes","quantidade_observacoes":11}},"clans_observados":["Resilientes"],"ultima_observacao":"2026-11-30T23:18:29.391210-03:00"},"awell|zth4nos":{"servidor":"Awell","personagem":"zTh4nOs","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null,"icone_classe":"icone_ranking_01.gif","recorde_historico":63411150,"data_recorde_historico":"2026-11-30T23:18:29.391210-03:00","semanas":{"2026-11-28":{"semana_fim":"2026-12-04","melhor_pontuacao":63411150,"data_melhor_pontuacao":"2026-11-30T23:18:29.391210-03:00","cla_na_melhor_pontuacao":"Resilientes","quantidade_observacoes":11}},"clans_observados":["Resilientes"],"ultima_observacao":"2026-11-30T23:18:29.391210-03:00"},"awell|anabolicoxd":{"servidor":"Awell","personagem":"AnabolicoXD","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null,"icone_classe":"icone_ranking_01.gif","recorde_historico":40141122,"data_recorde_historico":"2026-11-29T14:21:25.270779-03:00","semanas":{"2026-11-28":{"semana_fim":"2026-12-04","melhor_pontuacao":40141122,"data_melhor_pontuacao":"2026-11-29T14:21:25.270779-03:00","cla_na_melhor_pontuacao":"PANICO","quantidade_observacoes":11}},"clans_observados":["PANICO"],"ultima_observacao":"2026-11-30T23:18:29.391210-03:00"},"awell|costelagold":{"servidor":"Awell","personagem":"CostelaGold","classe_pt":"Arqueira","classe_en":"Archer","sigla_en":"AS","sigla_pt":null,"icone_classe":"icone_ranking_03.gif","recorde_historico":29974674,"data_recorde_historico":"2026-11-29T14:21:25.270779-03:00","semanas":{"2026-11-28":{"semana_fim":"2026-12-04","melhor_pontuacao":29974674,"data_melhor_pontuacao":"2026-11-29T14:21:25.270779-03:00","cla_na_melhor_pontuacao":"PANICO","quantidade_observacoes":11}},"clans_observados":["PANICO"],"ultima_observacao":"2026-11-30T23:18:29.391210-03:00"},"awell|senyx":{"servidor":"Awell","personagem":"SENYX","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null,"icone_classe":"icone_ranking_01.gif","recorde_historico":22431570,"data_recorde_historico":"2026-11-29T14:21:25.270779-03:00","semanas":{"2026-11-28":{"semana_fim":"2026-12-04","melhor_pontuacao":22431570,"data_melhor_pontuacao":"2026-11-29T14:21:25.270779-03:00","cla_na_melhor_pontuacao":"PANICO","quantidade_observacoes":11}},"clans_observados":["PANICO"],"ultima_observacao":"2026-11-30T23:18:29.391210-03:00"},"awell|lbones":{"servidor":"Awell","personagem":"lBones","classe_pt":"Xamã","classe_en":"Shaman","sigla_en":"SS","sigla_pt":"XM","icone_classe":"icone_ranking_10.gif","recorde_historico":24582708,"data_recorde_historico":"2026-11-29T14:21:25.270779-03:00","semanas":{"2026-11-28":{"semana_fim":"2026-12-04","melhor_pontuacao":24582708,"data_melhor_pontuacao":"2026-11-29T14:21:25.270779-03:00","cla_na_melhor_pontuacao":"HunterS","quantidade_observacoes":11}},"clans_observados":["HunterS"],"ultima_observacao":"2026-11-30T23:18:29.391210-03:00"},"awell|arautodaguerra":{"servidor":"Awell","personagem":"ArautodaGuerra","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null,"icone_classe":"icone_ranking_01.gif","recorde_historico":23074113,"data_recorde_historico":"2026-11-30T00:06:56.165020-03:00","semanas":{"2026-11-28":{"semana_fim":"2026-12-04","melhor_pontuacao":23074113,"data_melhor_pontuacao":"2026-11-30T00:06:56.165020-03:00","cla_na_melhor_pontuacao":"HunterS","quantidade_observacoes":11}},"clans_observados":["HunterS"],"ultima_observacao":"2026-11-30T23:18:29.391210-03:00"},"awell|huntersouls":{"servidor":"Awell","personagem":"HunterSouls","classe_pt":"Mago","classe_en":"Magician","sigla_en":"MG","sigla_pt":null,"icone_classe":"icone_ranking_07.gif","recorde_historico":21561672,"data_recorde_historico":"2026-11-29T20:27:35.053531-03:00","semanas":{"2026-11-28":{"semana_fim":"2026-12-04","melhor_pontuacao":21561672,"data_melhor_pontuacao":"2026-11-29T20:27:35.053531-03:00","cla_na_melhor_pontuacao":"HunterS","quantidade_observacoes":11}},"clans_observados":["HunterS"],"ultima_observacao":"2026-11-30T23:18:29.391210-03:00"},"awell|zfatiou":{"servidor":"Awell","personagem":"zFatiou","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null,"icone_classe":"icone_ranking_01.gif","recorde_historico":70385457,"data_recorde_historico":"2026-11-30T23:18:29.391210-03:00","semanas":{"2026-11-28":{"semana_fim":"2026-12-04","melhor_pontuacao":70385457,"data_melhor_pontuacao":"2026-11-30T23:18:29.391210-03:00","cla_na_melhor_pontuacao":"Resilientes","quantidade_observacoes":5}},"clans_observados":["Resilientes"],"ultima_observacao":"2026-11-30T23:18:29.391210-03:00"},"awell|[c]ris™":{"servidor":"Awell","personagem":"[C]ris™","classe_pt":"Sacerdotisa","classe_en":"Priestess","sigla_en":"PRS","sigla_pt":"SC","icone_classe":"icone_ranking_08.gif","recorde_historico":23166255,"data_recorde_historico":"2026-11-30T00:06:56.165020-03:00","semanas":{"2026-11-28":{"semana_fim":"2026-12-04","melhor_pontuacao":23166255,"data_melhor_pontuacao":"2026-11-30T00:06:56.165020-03:00","cla_na_melhor_pontuacao":"HunterS","quantidade_observacoes":5}},"clans_observados":["HunterS"],"ultima_observacao":"2026-11-30T23:18:29.391210-03:00"},"awell|bonny¹":{"servidor":"Awell","personagem":"bonny¹","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null,"icone_classe":"icone_ranking_01.gif","recorde_historico":17107905,"data_recorde_historico":"2026-11-30T00:06:56.165020-03:00","semanas":{"2026-11-28":{"semana_fim":"2026-12-04","melhor_pontuacao":17107905,"data_melhor_pontuacao":"2026-11-30T00:06:56.165020-03:00","cla_na_melhor_pontuacao":"HunterS","quantidade_observacoes":5}},"clans_observados":["HunterS"],"ultima_observacao":"2026-11-30T23:18:29.391210-03:00"},"awell|theend²":{"servidor":"Awell","personagem":"TheEnD²","classe_pt":"Mago","classe_en":"Magician","sigla_en":"MG","sigla_pt":null,"icone_classe":"icone_ranking_07.gif","recorde_historico":43953087,"data_recorde_historico":"2026-11-30T01:56:11.294955-03:00","semanas":{"2026-11-28":{"semana_fim":"2026-12-04","melhor_pontuacao":43953087,"data_melhor_pontuacao":"2026-11-30T01:56:11.294955-03:00","cla_na_melhor_pontuacao":"Resilientes","quantidade_observacoes":3}},"clans_observados":["Resilientes"],"ultima_observacao":"2026-11-30T23:18:29.391210-03:00"},"awell|[fs]hiosaki[br]":{"servidor":"Awell","personagem":"[Fs]Hiosaki[Br]","classe_pt":"Lutador","classe_en":"Fighter","sigla_en":"FS","sigla_pt":null,"icone_classe":"icone_ranking_01.gif","recorde_historico":60451167,"data_recorde_historico":"2026-11-30T23:18:29.391210-03:00","semanas":{"2026-11-28":{"semana_fim":"2026-12-04","melhor_pontuacao":60451167,"data_melhor_pontuacao":"2026-11-30T23:18:29.391210-03:00","cla_na_melhor_pontuacao":"Resilientes","quantidade_observacoes":1}},"clans_observados":["Resilientes"],"ultima_observacao":"2026-11-30T23:18:29.391210-03:00"},"awell|zthorfinn":{"servidor":"Awell","personagem":"zThorfinn","classe_pt":"Cavaleiro","classe_en":"Knight","sigla_en":"KS","sigla_pt":null,"icone_classe":"icone_ranking_06.gif","recorde_historico":59810325,"data_recorde_historico":"2026-11-30T23:18:29.391210-03:00","semanas":{"2026-11-28":{"semana_fim":"2026-12-04","melhor_pontuacao":59810325,"data_melhor_pontuacao":"2026-11-30T23:18:29.391210-03:00","cla_na_melhor_pontuacao":"Resilientes","quantidade_observacoes":1}},"clans_observados":["Resilientes"],"ultima_observacao":"2026-11-30T23:18:29.391210-03:00"},"awell|justiceiro06":{"servidor":"Awell","personagem":"Justiceiro06","classe_pt":"Arqueira","classe_en":"Archer","sigla_en":"AS","sigla_pt":null,"icone_classe":"icone_ranking_03.gif","recorde_historico":9232596,"data_recorde_historico":"2026-11-30T23:18:29.391210-03:00","semanas":{"2026-11-28":{"semana_fim":"2026-12-04","melhor_pontuacao":9232596,"data_melhor_pontuacao":"2026-11-30T23:18:29.391210-03:00","cla_na_melhor_pontuacao":"Resilientes","quantidade_observacoes":1}},"clans_observados":["Resilientes"],"ultima_observacao":"2026-11-30T23:18:29.391210-03:00"}},"melhores_por_cla_semana":{"awell|2026-11-28|resilientes|krares":{"servidor":"Awell","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","cla":"Resilientes","personagem":"Krares","melhor_pontuacao":50905833,"data_melhor_pontuacao":"2026-11-30T00:06:56.165020-03:00","classe_pt":"Mago","classe_en":"Magician","icone_classe":"icone_ranking_07.gif","ultima_observacao":"2026-11-30T23:18:29.391210-03:00"},"awell|2026-11-28|resilientes|inspicial":{"servidor":"Awell","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","cla":"Resilientes","personagem":"Inspicial","melhor_pontuacao":46730307,"data_melhor_pontuacao":"2026-11-30T00:06:56.165020-03:00","classe_pt":"Sacerdotisa","classe_en":"Priestess","icone_classe":"icone_ranking_08.gif","ultima_observacao":"2026-11-30T23:18:29.391210-03:00"},"awell|2026-11-28|resilientes|olhousorriu":{"servidor":"Awell","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","cla":"Resilientes","personagem":"OlhouSorriu","melhor_pontuacao":45659247,"data_melhor_pontuacao":"2026-11-30T01:56:11.294955-03:00","classe_pt":"Xamã","classe_en":"Shaman","icone_classe":"icone_ranking_10.gif","ultima_observacao":"2026-11-30T23:18:29.391210-03:00"},"awell|2026-11-28|resilientes|zth4nos":{"servidor":"Awell","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","cla":"Resilientes","personagem":"zTh4nOs","melhor_pontuacao":63411150,"data_melhor_pontuacao":"2026-11-30T23:18:29.391210-03:00","classe_pt":"Lutador","classe_en":"Fighter","icone_classe":"icone_ranking_01.gif","ultima_observacao":"2026-11-30T23:18:29.391210-03:00"},"awell|2026-11-28|panico|anabolicoxd":{"servidor":"Awell","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","cla":"PANICO","personagem":"AnabolicoXD","melhor_pontuacao":40141122,"data_melhor_pontuacao":"2026-11-29T14:21:25.270779-03:00","classe_pt":"Lutador","classe_en":"Fighter","icone_classe":"icone_ranking_01.gif","ultima_observacao":"2026-11-30T23:18:29.391210-03:00"},"awell|2026-11-28|panico|costelagold":{"servidor":"Awell","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","cla":"PANICO","personagem":"CostelaGold","melhor_pontuacao":29974674,"data_melhor_pontuacao":"2026-11-29T14:21:25.270779-03:00","classe_pt":"Arqueira","classe_en":"Archer","icone_classe":"icone_ranking_03.gif","ultima_observacao":"2026-11-30T23:18:29.391210-03:00"},"awell|2026-11-28|panico|senyx":{"servidor":"Awell","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","cla":"PANICO","personagem":"SENYX","melhor_pontuacao":22431570,"data_melhor_pontuacao":"2026-11-29T14:21:25.270779-03:00","classe_pt":"Lutador","classe_en":"Fighter","icone_classe":"icone_ranking_01.gif","ultima_observacao":"2026-11-30T23:18:29.391210-03:00"},"awell|2026-11-28|hunters|lbones":{"servidor":"Awell","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","cla":"HunterS","personagem":"lBones","melhor_pontuacao":24582708,"data_melhor_pontuacao":"2026-11-29T14:21:25.270779-03:00","classe_pt":"Xamã","classe_en":"Shaman","icone_classe":"icone_ranking_10.gif","ultima_observacao":"2026-11-30T23:18:29.391210-03:00"},"awell|2026-11-28|hunters|arautodaguerra":{"servidor":"Awell","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","cla":"HunterS","personagem":"ArautodaGuerra","melhor_pontuacao":23074113,"data_melhor_pontuacao":"2026-11-30T00:06:56.165020-03:00","classe_pt":"Lutador","classe_en":"Fighter","icone_classe":"icone_ranking_01.gif","ultima_observacao":"2026-11-30T23:18:29.391210-03:00"},"awell|2026-11-28|hunters|huntersouls":{"servidor":"Awell","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","cla":"HunterS","personagem":"HunterSouls","melhor_pontuacao":21561672,"data_melhor_pontuacao":"2026-11-29T20:27:35.053531-03:00","classe_pt":"Mago","classe_en":"Magician","icone_classe":"icone_ranking_07.gif","ultima_observacao":"2026-11-30T23:18:29.391210-03:00"},"awell|2026-11-28|resilientes|zfatiou":{"servidor":"Awell","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","cla":"Resilientes","personagem":"zFatiou","melhor_pontuacao":70385457,"data_melhor_pontuacao":"2026-11-30T23:18:29.391210-03:00","classe_pt":"Lutador","classe_en":"Fighter","icone_classe":"icone_ranking_01.gif","ultima_observacao":"2026-11-30T23:18:29.391210-03:00"},"awell|2026-11-28|hunters|[c]ris™":{"servidor":"Awell","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","cla":"HunterS","personagem":"[C]ris™","melhor_pontuacao":23166255,"data_melhor_pontuacao":"2026-11-30T00:06:56.165020-03:00","classe_pt":"Sacerdotisa","classe_en":"Priestess","icone_classe":"icone_ranking_08.gif","ultima_observacao":"2026-11-30T23:18:29.391210-03:00"},"awell|2026-11-28|hunters|bonny¹":{"servidor":"Awell","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","cla":"HunterS","personagem":"bonny¹","melhor_pontuacao":17107905,"data_melhor_pontuacao":"2026-11-30T00:06:56.165020-03:00","classe_pt":"Lutador","classe_en":"Fighter","icone_classe":"icone_ranking_01.gif","ultima_observacao":"2026-11-30T23:18:29.391210-03:00"},"awell|2026-11-28|resilientes|theend²":{"servidor":"Awell","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","cla":"Resilientes","personagem":"TheEnD²","melhor_pontuacao":43953087,"data_melhor_pontuacao":"2026-11-30T01:56:11.294955-03:00","classe_pt":"Mago","classe_en":"Magician","icone_classe":"icone_ranking_07.gif","ultima_observacao":"2026-11-30T23:18:29.391210-03:00"},"awell|2026-11-28|resilientes|[fs]hiosaki[br]":{"servidor":"Awell","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","cla":"Resilientes","personagem":"[Fs]Hiosaki[Br]","melhor_pontuacao":60451167,"data_melhor_pontuacao":"2026-11-30T23:18:29.391210-03:00","classe_pt":"Lutador","classe_en":"Fighter","icone_classe":"icone_ranking_01.gif"},"awell|2026-11-28|resilientes|zthorfinn":{"servidor":"Awell","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","cla":"Resilientes","personagem":"zThorfinn","melhor_pontuacao":59810325,"data_melhor_pontuacao":"2026-11-30T23:18:29.391210-03:00","classe_pt":"Cavaleiro","classe_en":"Knight","icone_classe":"icone_ranking_06.gif"},"awell|2026-11-28|resilientes|justiceiro06":{"servidor":"Awell","semana_inicio":"2026-11-28","semana_fim":"2026-12-04","cla":"Resilientes","personagem":"Justiceiro06","melhor_pontuacao":9232596,"data_melhor_pontuacao":"2026-11-30T23:18:29.391210-03:00","classe_pt":"Arqueira","classe_en":"Archer","icone_classe":"icone_ranking_03.gif"}},"ultima_atualizacao":"2026-11-30T23:18:29.391210-03:00","servidor":"Awell","servidor_id":1,"total_observacoes":131,"total_personagens":17,"total_melhores_por_cla_semana":17};
const fmt = n => Number(n||0).toLocaleString("pt-BR");
const dateBR = s => { if(!s) return "—"; const d=new Date(s); return isNaN(d) ? s : d.toLocaleString("pt-BR",{dateStyle:"short",timeStyle:"short"}); };
const weekBR = s => { if(!s) return "—"; const [y,m,d]=s.split("-"); return `${d}/${m}/${y}`; };
let DATA = DADOS_INICIAIS;
let OBS = [], WEEKS = [], CLANS = [], BEST = [];

function unique(a){return [...new Set(a.filter(Boolean))].sort((x,y)=>String(x).localeCompare(String(y),"pt-BR"));}
function groupBest(observations){
  const map=new Map();
  observations.forEach(o=>{
    const key=[o.semana_inicio,o.cla,(o.personagem||"").toLocaleLowerCase()].join("|");
    const old=map.get(key);
    if(!old || Number(o.pontuacao)>Number(old.pontuacao)) map.set(key,{...o});
    else if(new Date(o.consultado_em)>new Date(old.consultado_em)) old.consultado_em=o.consultado_em;
  });
  return [...map.values()];
}
function fillSelect(id, values, label){
  const el=document.getElementById(id), previous=el.value;
  const first=el.options[0].outerHTML;
  el.innerHTML=first+values.map(v=>`<option value="${esc(v)}">${esc(label?label(v):v)}</option>`).join("");
  if(values.includes(previous)) el.value=previous;
}
function esc(v){return String(v??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));}
function latestByPerson(week=""){
  const rows=BEST.filter(x=>!week||x.semana_inicio===week);
  const map=new Map();
  rows.forEach(x=>{const k=(x.personagem||"").toLowerCase();const old=map.get(k);if(!old||x.pontuacao>old.pontuacao)map.set(k,x);});
  return [...map.values()].sort((a,b)=>b.pontuacao-a.pontuacao);
}

function renderWeeklyHighlights(week){
  const target=document.getElementById("weekly-highlights-content");
  const rows=OBS.filter(x=>x.semana_inicio===week && x.personagem);
  if(!rows.length){
    target.innerHTML='<div class="empty">Ainda não há observações para gerar os destaques desta semana.</div>';
    return;
  }

  const byPerson=new Map();
  rows.slice().sort((a,b)=>new Date(a.consultado_em)-new Date(b.consultado_em)).forEach(x=>{
    const key=(x.personagem||"").trim().toLocaleLowerCase();
    if(!key)return;
    if(!byPerson.has(key))byPerson.set(key,{first:x,last:x,personagem:x.personagem,cla:x.cla||"Sem clã",classe:x.classe_pt||"Não identificada"});
    const p=byPerson.get(key);
    if(new Date(x.consultado_em)<new Date(p.first.consultado_em))p.first=x;
    if(new Date(x.consultado_em)>=new Date(p.last.consultado_em)){p.last=x;p.cla=x.cla||p.cla;p.classe=x.classe_pt||p.classe;}
  });

  const people=[...byPerson.values()].map(p=>({
    ...p,
    ganho:(Number(p.last.pontuacao)||0)-(Number(p.first.pontuacao)||0),
    primeiraData:new Date(p.first.consultado_em)
  }));
  const gains=people.filter(p=>p.ganho>0).sort((a,b)=>b.ganho-a.ganho);
  const newPeople=people.slice().sort((a,b)=>a.primeiraData-b.primeiraData);
  const clanMap=new Map();
  people.forEach(p=>{
    if(!clanMap.has(p.cla))clanMap.set(p.cla,{cla:p.cla,ativos:0,ganhoTotal:0,destaque:null});
    const c=clanMap.get(p.cla);
    if(p.ganho>0){c.ativos++;c.ganhoTotal+=p.ganho;}
    if(!c.destaque||p.ganho>c.destaque.ganho)c.destaque=p;
  });
  const clans=[...clanMap.values()].sort((a,b)=>b.ativos-a.ativos||b.ganhoTotal-a.ganhoTotal);
  const biggest=gains[0]||null;
  const newCount=people.length;

  const gainList=gains.slice(0,5).map((p,i)=>`<li><span><b>${i+1}. ${esc(p.personagem)}</b><small>${esc(p.cla)} · ${esc(p.classe)}</small></span><span class="highlight-value comparison-positive">+${fmt(p.ganho)}</span></li>`).join("");
  const newList=newPeople.slice(0,6).map(p=>`<li><span><b>${esc(p.personagem)}</b><small>${esc(p.cla)} · primeira observação: ${dateBR(p.first.consultado_em)}</small></span><span class="highlight-value">Novo</span></li>`).join("");
  const clanList=clans.map(c=>`<li><span><b>${esc(c.cla)}</b><small>${c.ativos} personagem(ns) com aumento observado</small></span><span class="highlight-value">${c.ativos} ativo(s)</span></li>`).join("");
  const contributionList=clans.filter(c=>c.destaque&&c.destaque.ganho>0).map(c=>`<li><span><b>${esc(c.cla)}</b><small>${esc(c.destaque.personagem)}</small></span><span class="highlight-value comparison-positive">+${fmt(c.destaque.ganho)}</span></li>`).join("");

  target.innerHTML=`
    <div class="highlights-grid">
      <div class="highlight-metric"><div class="metric-label">Personagens identificados</div><strong class="blue">${fmt(newCount)}</strong></div>
      <div class="highlight-metric"><div class="metric-label">Com aumento observado</div><strong class="green">${fmt(gains.length)}</strong></div>
      <div class="highlight-metric"><div class="metric-label">Clãs identificados</div><strong class="gold">${fmt(clans.length)}</strong></div>
      <div class="highlight-metric"><div class="metric-label">Maior aumento individual</div><strong class="purple">${biggest?fmt(biggest.ganho):"—"}</strong><small>${biggest?esc(biggest.personagem):"Sem aumento registrado"}</small></div>
    </div>
    <div class="highlight-columns">
      <div class="highlight-box"><h3>Maiores aumentos observados</h3><ul class="highlight-list">${gainList||'<li class="comparison-neutral">Ainda não há aumentos entre observações.</li>'}</ul></div>
      <div class="highlight-box"><h3>Primeira identificação nesta semana</h3><ul class="highlight-list">${newList||'<li class="comparison-neutral">Nenhum personagem identificado.</li>'}</ul></div>
      <div class="highlight-box"><h3>Clãs mais ativos</h3><ul class="highlight-list">${clanList||'<li class="comparison-neutral">Sem dados de clãs.</li>'}</ul></div>
      <div class="highlight-box"><h3>Maior contribuição observada por clã</h3><ul class="highlight-list">${contributionList||'<li class="comparison-neutral">Ainda não há aumentos para destacar.</li>'}</ul></div>
    </div>
    <p class="highlight-caveat">Os aumentos são calculados pela diferença entre a primeira e a última pontuação coletada para cada personagem nesta semana. A primeira identificação significa a primeira observação disponível no histórico desta semana — não confirma que o personagem começou a participar do SOD nesse momento. Os horários indicam quando o coletor consultou os dados, não necessariamente quando os pontos foram obtidos. Os resultados representam apenas personagens identificados pelo coletor.</p>`;
}

function renderOverview(){
  const currentWeek=WEEKS[0]||"";
  const rows=latestByPerson(currentWeek);
  const clanNames=unique(rows.map(x=>x.cla));
  document.getElementById("m-characters").textContent=unique(rows.map(x=>x.personagem.toLowerCase())).length;
  document.getElementById("m-clans").textContent=clanNames.length;
  document.getElementById("m-observations").textContent=fmt(OBS.length);
  document.getElementById("m-best").textContent=fmt(BEST.length);
  document.getElementById("top-characters").innerHTML=rows.slice(0,8).length?`<div class="table-wrap"><table><thead><tr><th>#</th><th>Personagem</th><th>Clã</th><th>Classe</th><th>Pontuação</th></tr></thead><tbody>${rows.slice(0,8).map((x,i)=>`<tr><td>${i+1}º</td><td><b>${esc(x.personagem)}</b></td><td>${esc(x.cla)}</td><td>${esc(x.classe_pt||"Não identificada")}</td><td class="blue"><b>${fmt(x.pontuacao)}</b></td></tr>`).join("")}</tbody></table></div>`:`<div class="empty">Nenhum personagem registrado nesta semana.</div>`;
  const counts=clanNames.map(c=>({clan:c,n:unique(rows.filter(x=>x.cla===c).map(x=>x.personagem.toLowerCase())).length})).sort((a,b)=>b.n-a.n);
  const max=Math.max(1,...counts.map(x=>x.n));
  document.getElementById("clan-bars").innerHTML=counts.map(x=>`<div class="bar-row"><b>${esc(x.clan)}</b><div class="bar"><span style="width:${x.n/max*100}%"></span></div><span>${x.n} personagem(ns)</span></div>`).join("")||`<div class="empty">Sem dados para exibir.</div>`;
  document.getElementById("data-note").textContent=`Servidor: ${DATA.servidor||"—"} · Semana mais recente: ${weekBR(currentWeek)} · Fuso: ${DATA.fuso_horario||"—"}.`;
  renderWeeklyHighlights(currentWeek);
}
function renderCharacters(){
  const search=document.getElementById("character-search").value.toLowerCase();
  const clan=document.getElementById("character-clan").value;
  const cls=document.getElementById("character-class").value;
  const week=document.getElementById("character-week").value;
  const rows=latestByPerson(week).filter(x=>(!search||x.personagem.toLowerCase().includes(search))&&(!clan||x.cla===clan)&&(!cls||x.classe_pt===cls));
  document.getElementById("characters-body").innerHTML=rows.map(x=>`<tr><td><b>${esc(x.personagem)}</b></td><td>${esc(x.cla)}</td><td><span class="pill">${esc(x.classe_pt||"Não identificada")}</span></td><td class="blue"><b>${fmt(x.pontuacao)}</b></td><td>${dateBR(x.consultado_em)}</td></tr>`).join("")||`<tr><td colspan="5" class="empty">Nenhum personagem encontrado com esses filtros.</td></tr>`;
}

function renderCharacterEvolution(){
  const target=document.getElementById("character-evolution-chart");
  const person=document.getElementById("character-evolution-person").value;
  const week=document.getElementById("character-week").value || WEEKS[0] || "";
  if(!person){
    target.innerHTML='<div class="empty">Selecione um personagem para visualizar sua evolução.</div>';
    return;
  }
  const rows=OBS.filter(x=>x.semana_inicio===week && (x.personagem||"").toLocaleLowerCase()===person.toLocaleLowerCase())
    .slice().sort((a,b)=>new Date(a.consultado_em)-new Date(b.consultado_em));
  if(!rows.length){
    target.innerHTML='<div class="empty">Não há observações deste personagem na semana selecionada.</div>';
    return;
  }
  const points=[];
  rows.forEach(x=>{
    const value=Number(x.pontuacao)||0;
    const prev=points.length?points[points.length-1].value:null;
    if(!points.length || prev!==value){
      points.push({time:x.consultado_em,value,clan:x.cla||"Sem clã"});
    }else{
      points[points.length-1].time=x.consultado_em;
    }
  });
  if(!points.length){
    target.innerHTML='<div class="empty">Não há pontos suficientes para montar o gráfico.</div>';
    return;
  }
  const values=points.map(p=>p.value);
  const min=Math.min(...values), max=Math.max(...values);
  const delta=values[values.length-1]-values[0];
  const width=760,height=270,left=76,right=24,top=24,bottom=48;
  const plotW=width-left-right,plotH=height-top-bottom;
  const range=Math.max(1,max-min);
  const x=i=>points.length===1?left+plotW/2:left+i*plotW/(points.length-1);
  const y=v=>top+(max-v)/range*plotH;
  const path=points.map((p,i)=>`${i?"L":"M"} ${x(i).toFixed(1)} ${y(p.value).toFixed(1)}`).join(" ");
  const grid=[0,1,2,3].map(i=>{
    const val=max-(range*i/3), yy=top+plotH*i/3;
    return `<line x1="${left}" y1="${yy}" x2="${width-right}" y2="${yy}" stroke="#26364d" stroke-dasharray="4 5"/><text x="${left-10}" y="${yy+4}" fill="#8fa6c3" font-size="10" text-anchor="end">${fmt(Math.round(val))}</text>`;
  }).join("");
  const dots=points.map((p,i)=>`<circle cx="${x(i)}" cy="${y(p.value)}" r="5" fill="#62a5ff" stroke="#0b1220" stroke-width="2"><title>${dateBR(p.time)} · ${fmt(p.value)}</title></circle>`).join("");
  const labels=points.length===1
    ? `<text x="${x(0)}" y="${height-14}" fill="#8fa6c3" font-size="10" text-anchor="middle">${dateBR(points[0].time)}</text>`
    : [0,Math.floor((points.length-1)/2),points.length-1].filter((v,i,a)=>a.indexOf(v)===i).map(i=>`<text x="${x(i)}" y="${height-14}" fill="#8fa6c3" font-size="10" text-anchor="middle">${dateBR(points[i].time)}</text>`).join("");
  target.innerHTML=`
    <div class="person-chart-summary">
      <div><span class="metric-label">Primeira pontuação</span><strong>${fmt(points[0].value)}</strong></div>
      <div><span class="metric-label">Última pontuação</span><strong class="blue">${fmt(points[points.length-1].value)}</strong></div>
      <div><span class="metric-label">Variação observada</span><strong class="${delta>0?"green":delta<0?"comparison-negative":"comparison-neutral"}">${delta>0?"+":""}${fmt(delta)}</strong></div>
    </div>
    <div class="person-chart-wrap"><svg class="person-chart" viewBox="0 0 ${width} ${height}" role="img" aria-label="Gráfico de evolução da pontuação de ${esc(person)}">
      ${grid}<path d="${path}" fill="none" stroke="#62a5ff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>${dots}${labels}
    </svg></div>
    <div class="person-chart-legend"><span>Personagem: <b>${esc(person)}</b></span><span>Clã observado: <b>${esc(points[points.length-1].clan)}</b></span><span>${points.length} registro(s) com pontuação distinta</span></div>`;
}

function renderClanEvolution(week){
  const target=document.getElementById("clan-evolution");
  const rows=OBS.filter(x=>!week||x.semana_inicio===week).slice().sort((a,b)=>new Date(a.consultado_em)-new Date(b.consultado_em));
  if(!rows.length){target.innerHTML='<div class="empty">Ainda não há observações suficientes para montar o gráfico.</div>';return;}
  const byTime=new Map();
  rows.forEach(x=>{const t=x.consultado_em;if(!byTime.has(t))byTime.set(t,[]);byTime.get(t).push(x);});
  const times=[...byTime.keys()].sort((a,b)=>new Date(a)-new Date(b));
  const people=new Map(), snapshots=[];
  times.forEach(t=>{
    (byTime.get(t)||[]).forEach(x=>{
      const key=(x.personagem||'').toLocaleLowerCase();
      if(key)people.set(key,{cla:x.cla||'Sem clã',pontuacao:Number(x.pontuacao)||0});
    });
    const totals={};
    people.forEach(p=>{totals[p.cla]=(totals[p.cla]||0)+p.pontuacao;});
    snapshots.push({time:t,totals});
  });
  const clans=unique(snapshots.flatMap(s=>Object.keys(s.totals))).sort((a,b)=>a.localeCompare(b,'pt-BR'));
  if(!clans.length||!snapshots.length){target.innerHTML='<div class="empty">Sem dados para exibir.</div>';return;}
  const palette=['#62a5ff','#29d6a0','#ffc65c','#b89aff','#ff8294','#55d6d0','#f39b59','#a9c56b'];
  const allValues=snapshots.flatMap(s=>clans.map(c=>s.totals[c]||0));
  const rawMin=Math.min(...allValues),rawMax=Math.max(...allValues);
  const spread=Math.max(1,rawMax-rawMin),minY=Math.max(0,rawMin-spread*.15),maxY=rawMax+spread*.15;
  const W=900,H=310,L=78,R=24,T=24,B=58,plotW=W-L-R,plotH=H-T-B;
  const x=i=>L+(snapshots.length===1?plotW/2:i*plotW/(snapshots.length-1));
  const y=v=>T+(maxY-v)/(maxY-minY)*plotH;
  const ticks=4;
  let svg=`<svg class="evolution-svg" viewBox="0 0 ${W} ${H}" role="img" aria-label="Gráfico de evolução da pontuação identificada por clã">`;
  for(let i=0;i<=ticks;i++){
    const value=minY+(maxY-minY)*i/ticks, yy=y(value);
    svg+=`<line x1="${L}" y1="${yy}" x2="${W-R}" y2="${yy}" stroke="#2b3a50" stroke-width="1"/><text x="${L-10}" y="${yy+4}" text-anchor="end" fill="#8fa6c3" font-size="11">${fmt(value/1000000).replace(/,\d+$/,'')} mi</text>`;
  }
  clans.forEach((clan,ci)=>{
    const color=palette[ci%palette.length];
    const pts=snapshots.map((s,i)=>`${x(i)},${y(s.totals[clan]||0)}`).join(' ');
    svg+=`<polyline points="${pts}" fill="none" stroke="${color}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>`;
    snapshots.forEach((s,i)=>{const v=s.totals[clan]||0;svg+=`<circle cx="${x(i)}" cy="${y(v)}" r="3.5" fill="${color}"><title>${esc(clan)} · ${dateBR(s.time)} · ${fmt(v)} pontos</title></circle>`;});
  });
  const labelIndexes=[...new Set([0,Math.floor((snapshots.length-1)/2),snapshots.length-1])];
  labelIndexes.forEach(i=>{const d=new Date(snapshots[i].time);const label=d.toLocaleString('pt-BR',{day:'2-digit',month:'2-digit',hour:'2-digit',minute:'2-digit'});svg+=`<text x="${x(i)}" y="${H-25}" text-anchor="middle" fill="#8fa6c3" font-size="11">${label}</text>`;});
  svg+='</svg>';
  const legend=clans.map((c,i)=>`<span class="legend-item"><i class="legend-dot" style="background:${palette[i%palette.length]}"></i>${esc(c)}</span>`).join('');
  target.innerHTML=`<div class="evolution-wrap">${svg}</div><div class="evolution-legend">${legend}</div>`;
}

function renderClanWeeklyComparison(week){
  const target=document.getElementById("clan-weekly-comparison");
  const selectedWeek=week||WEEKS[0]||"";
  const weekIndex=WEEKS.indexOf(selectedWeek);
  const previousWeek=weekIndex>=0?WEEKS[weekIndex+1]:"";

  if(!selectedWeek){
    target.innerHTML='<div class="comparison-status">Ainda não há semanas registradas para comparar.</div>';
    return;
  }
  if(!previousWeek){
    target.innerHTML='<div class="comparison-status">O histórico ainda contém apenas uma semana registrada. A comparação ficará disponível automaticamente quando houver dados de uma semana anterior. Nenhuma pontuação será estimada ou inventada.</div>';
    return;
  }

  const totalsByWeek=(weekKey)=>{
    const totals=new Map();
    BEST.filter(x=>x.semana_inicio===weekKey).forEach(x=>{
      const clan=x.cla||"Sem clã";
      totals.set(clan,(totals.get(clan)||0)+Number(x.pontuacao||0));
    });
    return totals;
  };
  const currentTotals=totalsByWeek(selectedWeek);
  const previousTotals=totalsByWeek(previousWeek);
  const clans=unique([...currentTotals.keys(),...previousTotals.keys()]);
  const rows=clans.map(clan=>{
    const hasCurrent=currentTotals.has(clan);
    const hasPrevious=previousTotals.has(clan);
    const current=currentTotals.get(clan)||0;
    const previous=previousTotals.get(clan)||0;
    const comparable=hasCurrent&&hasPrevious;
    const delta=comparable?current-previous:null;
    const percent=comparable&&previous!==0?(delta/previous)*100:null;
    return {clan,current,previous,hasCurrent,hasPrevious,comparable,delta,percent};
  }).sort((a,b)=>{
    if(a.comparable!==b.comparable)return a.comparable?-1:1;
    if(a.comparable&&b.comparable)return b.delta-a.delta;
    return b.current-a.current;
  });

  const labelWeek=w=>weekBR(w);
  target.innerHTML=`
    <p class="note" style="margin:0 0 12px">Semana atual: <b>${labelWeek(selectedWeek)}</b> · Semana anterior: <b>${labelWeek(previousWeek)}</b></p>
    <div class="table-wrap"><table class="comparison-table"><thead><tr><th>Clã</th><th>Semana anterior</th><th>Semana atual</th><th>Variação de pontos</th><th>Variação %</th></tr></thead><tbody>
    ${rows.map(x=>{
      const deltaClass=x.delta>0?"comparison-positive":x.delta<0?"comparison-negative":"comparison-neutral";
      const deltaText=!x.comparable?"—":(x.delta>0?"+":"")+fmt(x.delta);
      const percentText=!x.comparable||x.percent===null?"—":`${x.percent>0?"+":""}${x.percent.toLocaleString("pt-BR",{minimumFractionDigits:1,maximumFractionDigits:1})}%`;
      const previousText=x.hasPrevious?fmt(x.previous):"Sem registro";
      const currentText=x.hasCurrent?fmt(x.current):"Sem registro";
      const status=!x.comparable?`<span class="comparison-neutral">${x.hasCurrent?"Sem base anterior":"Sem registro na semana atual"}</span>`:"";
      return `<tr><td><b>${esc(x.clan)}</b>${status?`<div class="note">${status}</div>`:""}</td><td>${previousText}</td><td>${currentText}</td><td class="${deltaClass}">${deltaText}</td><td class="${deltaClass}">${percentText}</td></tr>`;
    }).join("")}
    </tbody></table></div>
    <p class="note">O comparativo usa a soma dos melhores registros individuais de cada personagem identificado em cada semana. Clãs sem registro em uma das semanas aparecem sem variação calculada, para evitar interpretar ausência de coleta como perda ou ganho de pontos.</p>`;
}

function renderClans(){
  const week=document.getElementById("clan-week").value||WEEKS[0]||"";
  const rows=latestByPerson(week);
  const names=unique(rows.map(x=>x.cla));
  const cards=names.map(name=>{
    const members=rows.filter(x=>x.cla===name).sort((a,b)=>b.pontuacao-a.pontuacao);
    const sum=members.reduce((n,x)=>n+Number(x.pontuacao||0),0);
    return `<div class="card"><div class="clan-title">${esc(name)}</div><div class="metric blue">${fmt(members.length)}</div><div class="metric-label">Personagens identificados</div><div style="margin-top:12px" class="metric gold">${fmt(sum)}</div><div class="metric-label">Soma dos melhores registros individuais</div><div class="note">${members.slice(0,5).map(x=>`${esc(x.personagem)} · ${fmt(x.pontuacao)}`).join("<br>")}</div></div>`;
  });
  document.getElementById("clan-cards").innerHTML=cards.join("")||`<div class="empty">Sem dados para esta semana.</div>`;
  renderClanWeeklyComparison(week);
  renderClanEvolution(week);
}
function renderHistory(){
  const week=document.getElementById("history-week").value, clan=document.getElementById("history-clan").value;

  // Mantém somente a primeira pontuação observada e os registros em que
  // a pontuação mudou em relação à observação anterior do mesmo personagem,
  // dentro do mesmo clã e da mesma semana.
  const filtradas=OBS.filter(x=>(!week||x.semana_inicio===week)&&(!clan||x.cla===clan));
  const cronologicas=filtradas.slice().sort((a,b)=>new Date(a.consultado_em)-new Date(b.consultado_em));
  const ultimaPontuacao=new Map();
  const mudancas=[];

  cronologicas.forEach(x=>{
    const chave=[
      x.semana_inicio||"",
      (x.cla||"").toLocaleLowerCase(),
      (x.personagem||"").toLocaleLowerCase()
    ].join("|");
    const pontuacao=Number(x.pontuacao||0);

    if(!ultimaPontuacao.has(chave)){
      // Primeiro registro conhecido: não há pontuação anterior para comparar.
      mudancas.push({...x, variacao_pontos:null});
      ultimaPontuacao.set(chave,pontuacao);
    }else if(ultimaPontuacao.get(chave)!==pontuacao){
      const variacao=pontuacao-ultimaPontuacao.get(chave);
      mudancas.push({...x, variacao_pontos:variacao});
      ultimaPontuacao.set(chave,pontuacao);
    }
  });

  const rows=mudancas.sort((a,b)=>new Date(b.consultado_em)-new Date(a.consultado_em));
  const grouped=new Map();
  rows.forEach(x=>{const k=x.semana_inicio;grouped.set(k,(grouped.get(k)||0)+1);});
  document.getElementById("history-list").innerHTML=[...grouped.entries()].sort((a,b)=>b[0].localeCompare(a[0])).map(([w,n])=>`<div class="history-card"><b>Semana de ${weekBR(w)}</b><span class="pill">${fmt(n)} alterações de pontuação</span></div>`).join("")||`<div class="empty">Nenhuma alteração de pontuação encontrada.</div>`;
  document.getElementById("history-body").innerHTML=rows.slice(0,150).map(x=>{
    const variacao=x.variacao_pontos;
    const variacaoTexto=variacao===null?"—":(variacao>0?"+":"")+fmt(variacao);
    const variacaoClasse=variacao===null?"":(variacao>0?"green":variacao<0?"red":"");
    return `<tr><td>${dateBR(x.consultado_em)}</td><td><b>${esc(x.personagem)}</b></td><td>${esc(x.cla)}</td><td>${esc(x.classe_pt||"—")}</td><td>${fmt(x.pontuacao)}</td><td class="${variacaoClasse}"><b>${variacaoTexto}</b></td></tr>`;
  }).join("")||`<tr><td colspan="6" class="empty">Nenhuma alteração de pontuação encontrada.</td></tr>`;
}
function init(data){
  DATA=data||{}; OBS=Array.isArray(DATA.observacoes)?DATA.observacoes:[];
  WEEKS=unique(OBS.map(x=>x.semana_inicio)).sort((a,b)=>b.localeCompare(a));
  CLANS=unique(OBS.map(x=>x.cla));
  BEST=groupBest(OBS);
  document.getElementById("m-characters").textContent="—";
  fillSelect("character-clan",CLANS);fillSelect("character-class",unique(OBS.map(x=>x.classe_pt)));
  fillSelect("character-week",WEEKS,weekBR);fillSelect("character-evolution-person",unique(OBS.map(x=>x.personagem)).sort((a,b)=>a.localeCompare(b,"pt-BR")));fillSelect("clan-week",WEEKS,weekBR);
  fillSelect("history-week",WEEKS,weekBR);fillSelect("history-clan",CLANS);
  renderOverview();renderCharacters();renderCharacterEvolution();renderClans();renderHistory();
  document.getElementById("status").innerHTML="● DADOS CARREGADOS<small id='updated'>Última coleta: "+dateBR(DATA.ultima_atualizacao)+"</small>";
}
document.querySelectorAll(".tab").forEach(btn=>btn.addEventListener("click",()=>{
  document.querySelectorAll(".tab").forEach(b=>b.classList.toggle("active",b===btn));
  document.querySelectorAll(".view").forEach(v=>v.classList.toggle("active",v.id===btn.dataset.tab));
}));
["character-search","character-clan","character-class","character-week"].forEach(id=>document.getElementById(id).addEventListener(id==="character-search"?"input":"change",()=>{renderCharacters();renderCharacterEvolution();}));
document.getElementById("character-evolution-person").addEventListener("change",renderCharacterEvolution);
["clan-week"].forEach(id=>document.getElementById(id).addEventListener("change",renderClans));
["history-week","history-clan"].forEach(id=>document.getElementById(id).addEventListener("change",renderHistory));

async function loadData(){
  try{
    const response=await fetch("historico_personagens.json?atualizacao="+Date.now(),{cache:"no-store"});
    if(!response.ok)throw new Error("HTTP "+response.status);
    init(await response.json());
  }catch(error){
    init(DADOS_INICIAIS);
    document.getElementById("status").innerHTML="● PRÉVIA COM DADOS INCORPORADOS<small>Para dados ao vivo, publique ao lado de historico_personagens.json.</small>";
  }
}
loadData();
</script>

<dialog class="about-dialog" id="about-dialog" aria-labelledby="about-title">
  <div class="about-content">
    <div class="about-header">
      <div><h2 id="about-title">SOD CHARACTER ANALYTICS</h2><p class="about-kicker">Conheça o projeto</p></div>
      <button class="about-close" id="about-close" type="button" aria-label="Fechar">×</button>
    </div>
    <section class="about-section">
      <h3>O que é?</h3>
      <p>É um sistema de monitoramento e análise individual dos personagens que participam do SOD no Priston Tale, no servidor Awell. Ele coleta informações como nome, clã, classe e pontuação, formando um histórico das observações ao longo das semanas.</p>
    </section>
    <section class="about-section">
      <h3>Para qual finalidade?</h3>
      <p>Transformar os dados coletados em informações que ajudem a entender o desempenho individual dos personagens e o desempenho coletivo dos clãs. O painel organiza essas informações em Visão geral, Personagens, Clãs e Histórico.</p>
    </section>
    <section class="about-section">
      <h3>O que esperamos dele?</h3>
      <ul>
        <li>Identificar personagens com maiores pontuações.</li>
        <li>Acompanhar a evolução individual dos jogadores.</li>
        <li>Observar a atividade e a pontuação identificada por clã.</li>
        <li>Comparar o desempenho entre semanas.</li>
        <li>Construir uma base histórica para análises mais completas do SOD.</li>
      </ul>
    </section>
    <section class="about-section">
      <h3>Onde queremos chegar?</h3>
      <p>Transformar o painel em uma ferramenta capaz de mostrar não apenas quem fez mais pontos, mas também quem está contribuindo, quanto evoluiu, como cada clã está se desenvolvendo e quais personagens se destacam ao longo do tempo.</p>
    </section>
    <section class="about-section">
      <h3>Uma observação importante</h3>
      <p>A soma dos melhores registros individuais identificados não representa a pontuação oficial do clã. O painel analisa os personagens encontrados pelo coletor, e não necessariamente todos os participantes.</p>
    </section>
  </div>
</dialog>

<script>
(() => {
  const dialog = document.getElementById("about-dialog");
  const openButton = document.getElementById("about-open");
  const closeButton = document.getElementById("about-close");
  if (!dialog || !openButton || !closeButton) return;
  openButton.addEventListener("click", () => dialog.showModal());
  closeButton.addEventListener("click", () => dialog.close());
  dialog.addEventListener("click", event => {
    if (event.target === dialog) dialog.close();
  });
})();
</script>

</body>
</html>
