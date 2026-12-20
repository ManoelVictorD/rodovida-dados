# Especialistas por disciplina: ESP-01 a ESP-21 (nascimento 20/12/2026)

Veredito por superfície amarrado ao HEAD do nascimento; referência, decisão e evidência em `docs/ARSENAL-2026-12-20.md`.

| Especialista | Veredito | Evidência |
|---|---|---|
| ESP-01 Produto | PASSA | dor real e pergunta respondida na primeira tela |
| ESP-02 Arquitetura | PASSA | snapshot, validação, métricas, página e exportações em camadas pequenas |
| ESP-03 UX/UI | PASSA | placa de rodovia sobre asfalto, hierarquia clara, QA em 3 viewports olhado |
| ESP-04 Front-end | PASSA | sem innerHTML nem console, estados completos, arquivos de UI abaixo de 500 linhas |
| ESP-05 Back-end/API | N/A superfície | sem backend; pipeline offline sobre snapshot versionado |
| ESP-06 Dados/BI | PASSA | DuckDB e Polars com cross-check, dicionário, qualidade e frescor com gate |
| ESP-07 Mobile | PASSA | página responsiva provada em 390x844; app nativo e PWA instalável N/A por superfície inexistente, ver `docs/MOBILE.md` |
| ESP-08 Desktop | N/A superfície | sem app desktop |
| ESP-09 IoT/embarcados | N/A superfície | sem hardware |
| ESP-10 Cloud/DevOps/SRE | PASSA | Pages por workflow, uptime, frescor agendado, ZAP |
| ESP-11 Segurança ofensiva | PASSA | texto do snapshot como vetor tratado; fuzz no validador |
| ESP-12 Segurança defensiva/AppSec | PASSA | CodeQL, Gitleaks, TruffleHog, pip-audit, Trivy, zizmor, SBOM, Scorecard |
| ESP-13 LGPD/governança | PASSA | sem dado pessoal; só agregado público e demonstração rotulada |
| ESP-14 QA/testes | PASSA | matriz com ferramenta real por camada; mutação break 100 |
| ESP-15 Performance | PASSA | budget de bytes medido que reprova |
| ESP-16 Acessibilidade | PASSA | axe sem critical/serious, contraste AA, foco visível, rótulo além da cor |
| ESP-17 Código limpo | PASSA | mypy, ruff, módulos pequenos, nomes em pt-BR |
| ESP-18 Docs/DX | PASSA | README reproduz do zero; metodologia, fontes e dicionário publicados |
| ESP-19 Release/supply chain | PASSA | actions por SHA com lock, Dependabot com cooldown, branch protection |
| ESP-20 Observabilidade | PASSA | uptime com alerta e frescor agendado |
| ESP-21 ML/IA | N/A superfície | cálculo determinístico auditável, sem ML, decisão registrada |

## Onda G5: classes novas (2026-12-19)

Correção das classes `wf-codeql-linguagens` da auditoria intermediária de 2026-12-19, incorporada no nascimento: CodeQL em matriz com todas as linguagens presentes (`javascript-typescript`, `python`), `queries: security-extended` e `category: "/language:${{ matrix.language }}"` por linguagem, para nenhuma linguagem com código ficar sem SAST e nenhum alerta ficar sem fechamento por falta de análise. Scripts `format-check`/`lint-real` sem TOCTOU onde presentes: travessia por `Dirent`, symlink não seguido e leitura pelo descritor (`openSync` + `readFileSync(fd)`), sem `statSync` antes de ler (CodeQL `js/file-system-race`).

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-06 Back-end/segurança | PASSA | Matriz CodeQL cobre `javascript-typescript`, `python` com security-extended e categoria própria; race de sistema de arquivos removida sem supressão |
| AUD-08 Arsenal aplicado | PASSA | Regras incorporadas: toda linguagem presente entra na matriz CodeQL; workflow desativado é falha a corrigir na mesma passada, nunca estado aceito |
| AUD-09 Cético | PASSA | Diff conferido arquivo a arquivo contra o HEAD sincronizado; nenhum gate enfraquecido; CI@HEAD e alertas relidos ao vivo após o push |

AUD PASSA: Onda G5, 2026-12-19.
