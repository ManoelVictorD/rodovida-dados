'use strict';
/* Rodovida em Dados: recortes declarados, dezembro contra o resto
   e explorador da série de demonstração. Sem innerHTML: só
   createElement/textContent (dado externo nunca vira HTML).
   Console silencioso por contrato (A39). */
if (window.top !== window.self) {
  document.documentElement.textContent = '';
}

function el(tag, classe, texto) {
  var node = document.createElement(tag);
  if (classe) node.className = classe;
  if (texto !== undefined) node.textContent = texto;
  return node;
}

function formatarInteiro(valor) {
  return String(valor).replace(/\B(?=(\d{3})+(?!\d))/g, '.');
}

function barras(alvo, itens, rotulo, valor, textoValor, nota, classeBarra) {
  alvo.textContent = '';
  var maximo = 0;
  itens.forEach(function (item) { maximo = Math.max(maximo, valor(item)); });
  if (!itens.length || maximo === 0) {
    alvo.appendChild(el('p', 'nota-faixa', 'Nenhum registro nesta série.'));
    return;
  }
  itens.forEach(function (item) {
    var linha = el('div', 'barra-linha');
    var cabeca = el('div', 'barra-rotulo');
    cabeca.appendChild(el('span', '', rotulo(item)));
    cabeca.appendChild(el('b', '', textoValor(item)));
    linha.appendChild(cabeca);
    var trilho = el('div', 'barra-trilho');
    var barra = el('div', 'barra' + (classeBarra ? ' ' + classeBarra(item) : ''));
    barra.style.width = (100 * valor(item) / maximo).toFixed(1) + '%';
    trilho.appendChild(barra);
    linha.appendChild(trilho);
    if (nota) linha.appendChild(el('p', 'barra-nota', nota(item)));
    alvo.appendChild(linha);
  });
}

function baixar(nome, conteudo, tipo) {
  var blob = new Blob([conteudo], { type: tipo });
  var url = URL.createObjectURL(blob);
  var a = el('a');
  a.href = url;
  a.download = nome;
  document.body.appendChild(a);
  a.click();
  a.remove();
  URL.revokeObjectURL(url);
}

var ROTULOS_STATUS = {
  publicado_agregado: ['Publicado', 'status-publicado'],
  publicado_qualitativo: ['Publicado qualitativo', 'status-qualitativo'],
  aguardando_microdado_prf: ['Aguardando microdado', 'status-aguardando']
};

function iniciar() {
  var dados = window.RODOVIDA_DADOS;
  var erro = document.getElementById('erro-explorador');
  if (!dados || !dados.demonstracao || !dados.recortes) {
    erro.textContent = 'Não foi possível carregar as métricas. ' +
      'Recarregue a página ou reproduza pelo repositório.';
    return;
  }
  var demo = dados.demonstracao;

  var listaRecortes = document.getElementById('lista-recortes');
  listaRecortes.textContent = '';
  dados.recortes.forEach(function (recorte) {
    var rotulo = ROTULOS_STATUS[recorte.status] ||
      [recorte.status, 'status-aguardando'];
    var linha = el('div', 'recorte-linha');
    linha.appendChild(el('b', '', recorte.recorte));
    linha.appendChild(el('span', 'status-recorte ' + rotulo[1], rotulo[0]));
    linha.appendChild(el('p', '', recorte.nota));
    listaRecortes.appendChild(linha);
  });

  barras(document.getElementById('grafico-meses'), demo.por_mes,
    function (m) { return m.mes; },
    function (m) { return m.sinistros_demo; },
    function (m) { return formatarInteiro(m.sinistros_demo); },
    null,
    function (m) { return m.numero === 12 ? 'destaque' : ''; });

  var dezembro = demo.dezembro_contra_resto;
  document.getElementById('veredito-dezembro').textContent =
    'Na série de demonstração, dezembro soma ' +
    formatarInteiro(dezembro.dezembro) + ' contra média de ' +
    String(dezembro.media_resto).replace('.', ',') +
    ' dos outros meses: razão de ' +
    String(dezembro.razao_dezembro_media_resto).replace('.', ',') +
    ' vez e ' +
    String(dezembro.participacao_dezembro_pct).replace('.', ',') +
    '% do total sintético. O fato da PRF, sem número inventado, ' +
    'é que dezembro liderou os sinistros em 2024 e em 2025.';

  var lista = document.getElementById('lista-premissas');
  dados.premissas.forEach(function (premissa) {
    lista.appendChild(el('li', '', premissa));
  });
  document.getElementById('conclusao-faixa').textContent = dados.conclusao;

  var dimensoes = [
    { id: 'uf', nome: 'Sinistros de demonstração por UF',
      itens: demo.por_uf.slice(0, 10),
      rotulo: function (i) { return i.uf; },
      valor: function (i) { return i.sinistros_demo; } },
    { id: 'rodovia', nome: 'Sinistros de demonstração por rodovia',
      itens: demo.por_rodovia,
      rotulo: function (i) { return i.rodovia; },
      valor: function (i) { return i.sinistros_demo; } },
    { id: 'infracao', nome: 'Infrações de demonstração por tipo',
      itens: demo.por_infracao,
      rotulo: function (i) { return i.tipo; },
      valor: function (i) { return i.infracoes_demo; } },
    { id: 'mes', nome: 'Sinistros de demonstração por mês',
      itens: demo.por_mes,
      rotulo: function (i) { return i.mes; },
      valor: function (i) { return i.sinistros_demo; } }
  ];
  var select = document.getElementById('dimensao-select');
  dimensoes.forEach(function (dimensao) {
    var opcao = el('option', '', dimensao.nome);
    opcao.value = dimensao.id;
    select.appendChild(opcao);
  });
  select.value = 'infracao';

  var resultado = document.getElementById('resultado-explorador');
  function mostrarDimensao() {
    var atual = null;
    dimensoes.forEach(function (candidata) {
      if (candidata.id === select.value) atual = candidata;
    });
    resultado.textContent = '';
    if (!atual) {
      erro.textContent = 'Selecione uma dimensão do recorte.';
      return;
    }
    erro.textContent = '';
    var lider = atual.itens[0];
    atual.itens.forEach(function (item) {
      if (atual.valor(item) > atual.valor(lider)) lider = item;
    });
    resultado.appendChild(el('div', 'veredito-faixa',
      atual.nome + ': lidera ' + atual.rotulo(lider) + ' com ' +
      formatarInteiro(atual.valor(lider)) +
      ' na série de demonstração (sintética, não é dado da PRF).'));
    barras(document.getElementById('grafico-explorador'), atual.itens,
      atual.rotulo, atual.valor,
      function (i) { return formatarInteiro(atual.valor(i)); },
      function (i) {
        return i.participacao_pct !== undefined
          ? String(i.participacao_pct).replace('.', ',') + '% do total da dimensão'
          : '';
      },
      function (i) { return i === lider ? 'pare' : ''; });
  }
  select.addEventListener('change', mostrarDimensao);
  mostrarDimensao();

  document.getElementById('exportar-csv').addEventListener('click', function () {
    var linhas = ['dimensao;chave;valor_demo;origem'];
    demo.por_mes.forEach(function (m) {
      linhas.push(['mes', m.mes, m.sinistros_demo,
        'demonstracao_sintetica'].join(';'));
    });
    demo.por_uf.forEach(function (i) {
      linhas.push(['uf', i.uf, i.sinistros_demo,
        'demonstracao_sintetica'].join(';'));
    });
    demo.por_rodovia.forEach(function (i) {
      linhas.push(['rodovia', i.rodovia, i.sinistros_demo,
        'demonstracao_sintetica'].join(';'));
    });
    demo.por_infracao.forEach(function (i) {
      linhas.push(['tipo_infracao', i.tipo, i.infracoes_demo,
        'demonstracao_sintetica'].join(';'));
    });
    baixar('rodovida-agregados-demonstracao.csv', linhas.join('\n'),
      'text/csv;charset=utf-8');
  });
  document.getElementById('exportar-json').addEventListener('click', function () {
    baixar('rodovida-metricas.json', JSON.stringify(dados, null, 2),
      'application/json;charset=utf-8');
  });
  document.getElementById('exportar-texto').addEventListener('click', function () {
    baixar('rodovida-resumo.txt',
      'Rodovida em Dados (snapshot de ' + dados.fonte.coletado_em + ')\n' +
      'Operação Rodovida 2026/2027: ' + dados.operacao.inicio_br +
      ' a ' + dados.operacao.fim_br + ' (' +
      dados.operacao.dias_inclusivos + ' dias)\n' +
      'Dezembro foi o mês com mais sinistros em 2024 e em 2025 (PRF).\n' +
      'Velocidade liderou as infrações da temporada passada, com ' +
      'mais de 2.000.000 de ocorrências (piso publicado).\n' +
      'Recortes por UF, rodovia e mês aguardam o microdado aberto; ' +
      'a série de demonstração é sintética e rotulada.\n',
      'text/plain;charset=utf-8');
  });
}

document.addEventListener('DOMContentLoaded', iniciar);
