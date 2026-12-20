# Matriz de testes (A65): rodovida-dados

Matriz de camadas de teste do item A65 da baseline: cada camada com
ferramenta real e comando executável; menção em documento não conta.
Evidência do nascimento em 20/12/2026, amarrada ao HEAD publicado
deste repositório (CI completo verde no HEAD final): 48 testes,
coverage de 95% com `fail_under = 90`, mutação 4 de 4 mortos com
break 100, axe com 0 violações critical/serious, budget de 22.809
de 26.230 bytes. N/A só por superfície inexistente, com motivo
escrito na própria linha. Nenhum GAP aberto nesta matriz em
20/12/2026: camada sem superfície entra como N/A nomeado, nunca
como conformidade declarada.

| Camada | Ferramenta/comando | Estado |
|---|---|---|
| Unidade (cálculo, validação, agregação) | `pytest -q` | PASSA |
| Números conferidos à mão (janela de 66 dias, dezembro contra o resto) | `tests/test_calculo.py` | PASSA |
| Qualidade de dados (duplicata, fonte vazia, data inválida, status de recorte) | `tests/test_validate.py` | PASSA |
| Ingestão do microdado aberto (esquema, UF, mês, agregados) | `tests/test_ingestao.py`, `scripts/ingerir_prf.py` | PASSA |
| Reprodução determinística e cross-engine | `scripts/reproduzir.py`, `scripts/analyze.py` (DuckDB e Polars) | PASSA |
| Coverage com threshold (ratchet) | `coverage run -m pytest` com `fail_under = 90` em `pyproject.toml` | PASSA |
| Mutação com break | `scripts/mutation_check.py` (break 100, 4 mutantes nomeados) | PASSA |
| Typecheck e lint | `mypy src`, ruff no CI, `scripts/lint_format.py` | PASSA |
| Fuzz e propriedades | `tests/test_fuzz.py` (seed fixa) | PASSA |
| Axe e acessibilidade | `node scripts/axe-check.mjs` (axe-core, 0 critical/serious) | PASSA |
| Regressão visual e QA em 3 viewports | `scripts/visual-baseline.sh`, baselines em `tests/visual-baselines/` e snapshot estrutural; screenshots 1440x900, 768x1024 e 390x844 olhados | PASSA |
| Performance budget | `node scripts/perf-budget.mjs` com `scripts/perf-budget.json` (22.809 de 26.230 bytes medidos) | PASSA |
| Frescor de dados | `scripts/check_frescor.py` e workflow agendado (validade de 45 dias) | PASSA |
| innerHTML seguro | `tests/test_elevacao.py` reprova `innerHTML`, `eval` e `document.write` | PASSA |
| Console silencioso | CI reprova `console.` em `docs/app.js`; CSP sem unsafe | PASSA |
| Estados de UI e extremos | `tests/test_estados_ui.py` (carregando, vazio, erro) | PASSA |
| Identidade e personalidade | `tests/test_design_personalidade.py` (tokens próprios, sem paleta de outro projeto) | PASSA |
| SAST, segredos e dependências | CodeQL, Gitleaks, TruffleHog, pip-audit, Trivy, zizmor, dependency review, SBOM, Scorecard, Socket | PASSA (CI) |
| DAST | ZAP baseline no CI, falha em HIGH | PASSA (CI) |
| Notebook executado | nbconvert sobre `notebooks/rodovida-dados.ipynb` | PASSA |
| E2E de backend ou API própria | sem backend nem API própria | N/A: página estática e pipeline offline |
| Mobile ou desktop nativo, IoT/HIL | sem superfície | N/A: superfície inexistente |
