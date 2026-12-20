# Auditoria especializada (nascimento 20/12/2026)

Veredito por auditor, cada um com a evidência localizável na mesma
linha. Evidência do nascimento em 20/12/2026, amarrada ao HEAD
publicado deste repositório com CI completo verde. Achado vira
correção na mesma passada e re-verificação, nunca só relato.

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-01 design e personalidade anti-padrão genérico | PASSA | evidência: screenshots baseline em `tests/visual-baselines/` (desktop, tablet, celular), identidade própria placa de rodovia sobre asfalto com tokens em `docs/DESIGN.md` e teste que reprova paleta de outro projeto em `tests/test_design_personalidade.py` |
| AUD-02 layout visual | PASSA | evidência: screenshots 1440x900, 768x1024 e 390x844 olhados no nascimento com rubrica de zero sobreposição, zero corte e zero overflow; regressão visual em `scripts/visual-baseline.sh` e snapshot estrutural em `tests/visual-regression-snapshots/` |
| AUD-03 UX, navegação e responsivo | PASSA | evidência: percurso exercido pela navegação por marcos de km (o fato, recortes, dezembro, explorador) mais metodologia e fontes, explorador de dimensão com select acessível e exportações CSV, JSON e texto no navegador; screenshot celular 390x844 conferido sem quebra, alvo de toque de 44px e foco visível em `docs/DESIGN.md` |
| AUD-04 acessibilidade e performance visual | PASSA | evidência: relatório axe-core com 0 violações critical/serious via `scripts/axe-check.mjs`, contraste AA declarado nos tokens e budget numérico de 22.809 de 26.230 bytes em `scripts/perf-budget.json` |
| AUD-05 front-end, código, estado e console | PASSA | evidência: console silencioso com teste no CI que reprova `console.` em `docs/app.js`, sem `innerHTML` por teste em `tests/test_elevacao.py`, estados carregando, vazio e erro em `tests/test_estados_ui.py` e arquivos de UI abaixo de 500 linhas |
| AUD-06 dados e segurança da superfície | PASSA | evidência: sem backend nem API própria; pipeline offline com validação de fonte, data, duplicata e status de recorte em `tests/test_validate.py`, ingestão de microdado com esquema e domínio em `tests/test_ingestao.py`, fuzz com seed fixa em `tests/test_fuzz.py`, frescor com validade de 45 dias em `scripts/check_frescor.py`, CSP sem unsafe e supply chain com actions por SHA no CI |
| AUD-07 integração ponta a ponta e contratos | PASSA | evidência: fluxo snapshot versionado para pipeline para `data/processed/metricas.json` para `docs/data.js` para página, com CI reconstruindo e comparando com o commitado; teste de reprodução em `tests/test_build.py` e estado de erro de carregamento desenhado na página |
| AUD-08 arsenal e referências aplicadas | PASSA | evidência: cadeia referência, decisão e evidência em `docs/ARSENAL-2026-12-20.md`, com DuckDB e Polars em cross-check, Decimal nos percentuais, snapshot com manifest, recorte declarado e gate de axe, regressão visual e budget aplicados de verdade |
| AUD-09 cético independente | PASSA | evidência: refutação tentada no nascimento: janela de 11/12/2026 a 14/02/2027 recomputada à mão dá 66 dias e confere com o pipeline; o piso de 2.000.000 não é apresentado como total exato; recorte aguardando microdado não carrega valor nenhum, e a série de demonstração carrega o rótulo de sintética em página, relatório, exportação e notebook |

## Conferências de domínio do nascimento

- Produto e dor real: dezembro concentra sinistro e infração nas
  rodovias federais sem leitura reproduzível dos dados da PRF; a
  página responde o fato, o recorte que falta e o caminho para
  fechá-lo.
- Dados e reprodutibilidade: snapshot com fonte e data por linha,
  hash nas métricas, comando único reconstrói página, relatório,
  notebook e exportações.
- Honestidade do recorte: fato publicado, ausência declarada e
  demonstração sintética separados e rotulados; nenhum microdado
  inventado.
- Ingestão real pronta: esquema do arquivo aberto da PRF validado
  e testado com fixture, agregados iguais aos da demonstração.
- Segurança da página: CSP sem unsafe, sem `innerHTML`,
  frame-buster, console silencioso, axe sem critical/serious.
- Supply chain: actions por SHA com lock, permissões mínimas,
  Dependabot com cooldown, Gitleaks, pip-audit, CodeQL, SBOM,
  zizmor, Scorecard.
- Testes e mutação: 48 testes, coverage de 95% com threshold,
  mutação com break 100, fuzz com seed fixa, frescor com gate.

## Onda G5: classes novas (incorporada no nascimento)

CodeQL em matriz com todas as linguagens presentes
(`javascript-typescript`, `python`), `queries: security-extended` e
categoria própria por linguagem, para nenhuma linguagem com código
ficar sem SAST. Scripts `format-check`/`lint-real` sem TOCTOU onde
presentes: travessia por `Dirent`, symlink não seguido e leitura
pelo descritor, sem `statSync` antes de ler.

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-06 Back-end/segurança | PASSA | evidência: matriz CodeQL cobre `javascript-typescript` e `python` com security-extended e categoria própria; race de sistema de arquivos ausente sem supressão |
| AUD-08 Arsenal aplicado | PASSA | evidência: regras incorporadas no nascimento; toda linguagem presente entra na matriz CodeQL e workflow desativado é falha a corrigir na mesma passada |
| AUD-09 Cético | PASSA | evidência: diff conferido arquivo a arquivo contra o modelo do mesmo tipo; nenhum gate enfraquecido; CI no HEAD e alertas relidos ao vivo após o push |
