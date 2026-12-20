# Política de Segurança

## Reportar vulnerabilidade

Use o canal privado do GitHub:
https://github.com/ManoelVictorD/rodovida-dados/security/advisories/new
(Private Vulnerability Reporting habilitado). Não abra issue pública
com detalhes de exploração antes da correção.

## Escopo

- Página estática no GitHub Pages (HTML/CSS/JS, sem backend, sem
  coleta; exportação acontece no navegador do visitante).
- Pipeline de dados em Python (snapshot do agregado publicado e ingestão local do microdado,
  validação, cálculo com Decimal, DuckDB + Polars).
- Workflows do GitHub Actions.

## Práticas

- Nenhum segredo no repositório; Gitleaks (histórico completo, config
  que estende o padrão) e TruffleHog com verificação de validade no
  CI; secret scanning + push protection habilitados.
- Snapshot versionado com proveniência, fonte e data por linha e
  hash nas métricas; nenhum parâmetro sem fonte entra no cálculo.
- Dependências auditadas (pip-audit bloqueante), Dependabot alerts +
  security updates com cooldown de 7 dias, dependency review em PRs,
  SBOM CycloneDX, Socket Firewall e OSSF Scorecard.
- SAST com CodeQL (security-extended); workflows auditados com
  zizmor; actions fixadas por SHA com `actions.lock`; permissões
  mínimas e `persist-credentials: false`.
- DAST com ZAP baseline (falha em HIGH); CSP via meta sem
  `frame-ancestors` e frame-buster, já que o Pages não permite
  headers; `security.txt` em `/.well-known/security.txt`.
- Texto do snapshot é dado externo em potencial: nunca vira HTML
  (sem `innerHTML`), e a página só recebe métricas do pipeline.
- Resposta a incidentes em `INCIDENT-RESPONSE.md`; matriz de testes
  em `docs/MATRIZ-TESTES.md`.
