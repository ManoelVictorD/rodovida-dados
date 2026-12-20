# Modelo de ameaças: rodovida-dados

Superfícies: página estática (Pages), pipeline Python offline,
snapshot do agregado publicado, ingestão local de arquivo CSV do
microdado aberto e workflows do GitHub Actions. Sem backend, sem
contas, sem dados de usuário, sem segredos.

| Ameaça | Prevenção | Detecção | Teste/evidência |
|---|---|---|---|
| Texto do snapshot virando HTML/XSS na página | Página recebe só métricas; JS só `createElement`/`textContent`, sem `innerHTML` | Teste reprova `innerHTML`/`eval` | `tests/test_elevacao.py`, axe |
| Número publicado divergindo do snapshot | Métricas geradas pelo pipeline; CI reconstrói e compara com o commitado | Diff no CI reprova divergência | Job build, testes e reprodutibilidade |
| Snapshot adulterado ou premissa escondida | Fonte, data e tipo obrigatórios por linha; hash SHA-256 nas métricas | Validação reprova o build | `tests/test_validate.py` |
| Demonstração sintética lida como dado da PRF | Rótulo de demonstração em toda saída, página, relatório, exportação e notebook; origem declarada no CSV | Teste reprova métrica sem rótulo | `tests/test_build.py`, `tests/test_dashboard.py` |
| Microdado malformado ou fora do domínio na ingestão | Esquema obrigatório, UF nas 27, mês de 1 a 12, limite de linhas | Ingestão reprova com motivo | `tests/test_ingestao.py` |
| Conta errada por arredondamento | Percentual em Decimal com duas casas; cross-check DuckDB e Polars | Divergência entre engines reprova | `tests/test_calculo.py`, `scripts/analyze.py` |
| Segredo vazado no repo ou no histórico | Sem segredo por desenho; pre-commit Gitleaks | Gitleaks histórico completo, TruffleHog, secret scanning e push protection | Workflows CI e secret-scan |
| Dependência vulnerável ou maliciosa | Versões fixas, cooldown Dependabot de 7 dias | pip-audit, dependency review, Socket, Trivy | Jobs do CI |
| Workflow adulterado (supply chain) | Actions por SHA com `actions.lock`, permissões mínimas, `persist-credentials: false`, CODEOWNERS | zizmor, Scorecard, branch protection | Jobs do CI; settings relidos |
| Clickjacking da página | Frame-buster em JS (Pages sem headers); CSP via meta | Teste de CSP nas páginas | `tests/test_dashboard.py` |
| Dado vencido exibido como atual | Validade de 45 dias no manifest; data do comunicado na página | Workflow de frescor reprova vencido | `scripts/check_frescor.py` |
| Leitor superinterpretando o piso publicado | Piso de 2 milhões declarado como piso, recortes aguardando microdado nomeados | Revisão de conteúdo no nascimento | `docs/metodologia.html` |

N/A por superfície inexistente: autenticação de usuários,
pagamentos, upload, banco de dados de usuários e API própria.

## Cobertura por catálogo (A57–A64)

- **A57 catálogo de ameaças:** superfícies reais são página
  estática no Pages, pipeline Python offline, snapshot versionado,
  ingestão local de CSV e workflows. Linhas de servidor próprio,
  API própria, banco de usuários, login e pagamento são N/A por
  superfície inexistente. Cobertura absoluta não é declarada; gap
  nomeado vira correção na mesma passada.
- **A58 ASVS:** L1 aplicável à página estática (CSP via meta, sem
  `innerHTML`/`eval`, frame-buster, sem dado sensível). L2/L3 são
  N/A por superfície inexistente (sem sessão, conta ou transação).
- **A59 LLM/agente/MCP:** sem LLM, sem agente e sem servidor MCP.
  O cálculo é determinístico e auditável. Texto do snapshot e do
  microdado é dado não confiável: nunca vira HTML nem instrução
  executável.
- **A60 KEV e inventário:** inventário são as dependências Python
  com versões fixas; SBOM CycloneDX no CI, pip-audit, Trivy,
  dependency review e Dependabot com cooldown cobrem o cruzamento
  com vulnerabilidade conhecida ou explorada.
- **A61 SLSA/proveniência:** sem release binária pública; página
  via Pages a partir do commit, Actions por SHA com `actions.lock`,
  permissões mínimas, SBOM como artefato do CI e hash do snapshot
  nas métricas. Proveniência de release é N/A sem release.
- **A62 cloud/K8s/IoT/mobile/desktop:** N/A por superfície
  inexistente; só web estática e pipeline offline, notebook local.
- **A63 humano:** risco é ler a demonstração sintética como dado
  da PRF ou o piso de 2 milhões como total exato. Rótulos, premissas
  e limites estão declarados na página e no README. Nenhum pedido
  de senha, token ou dado pessoal em nenhuma superfície.
- **A64 detecção/resposta exercitada:** `INCIDENT-RESPONSE.md`;
  uptime confere a página, frescor reprova snapshot vencido
  (validade de 45 dias), ZAP contra o site ao vivo e canário A49
  plantado, nunca acessado pela equipe. Cenário exercitado número
  1: número publicado divergindo do snapshot, com CI reconstruindo
  e comparando com o commitado.

Canário de detecção (A49): a URL abaixo, plantada também no README,
alerta o mantenedor se for acessada e nunca deve ser acessada pela
equipe: https://e44fmxbtlibddczlwxgntisf8.canarytokens.com/
