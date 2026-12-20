// Relato de violacao de CSP (ESP-04/12): coleta local, sem rede e
// sem exfiltracao (Pages nao tem endpoint de report-uri; meta CSP
// ignora report-uri). Contagem fica na sessao para diagnostico.
(function () {
  'use strict';
  document.addEventListener('securitypolicyviolation', function (e) {
    try {
      var chave = 'csp-violacoes';
      var atual = JSON.parse(sessionStorage.getItem(chave) || '[]');
      atual.push({ diretiva: e.violatedDirective, bloqueado: String(e.blockedURI || '').slice(0, 120) });
      sessionStorage.setItem(chave, JSON.stringify(atual.slice(-20)));
    } catch (_) { /* sessao indisponivel: nada sai do dispositivo */ }
  });
})();
