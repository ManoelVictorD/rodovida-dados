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

## Práticas itemizadas ESP-08 a ESP-14 (baseline A127/A128, 2026-12-20)

Veredito prática a prática, aplicável onde a superfície existe e N/A
só por superfície inexistente, conferido ao vivo nesta passada.

- ESP-08 Desktop: N/A, sem aplicativo desktop empacotado: superfície inexistente.
- ESP-09 IoT/embarcado: N/A, sem firmware nem hardware: superfície inexistente.

- ESP-10 Cloud/DevOps/SRE: sem servidor próprio nem nuvem paga; IaC,
  multi-AZ, IAM, cofre de segredo de nuvem, drift e FinOps são N/A por
  superfície inexistente (custo zero, GitHub Pages e Actions). SLO e
  orçamento de erro em `docs/SLO.md`, rollback em `docs/ROLLBACK.md`,
  entrega progressiva com canary de tráfego é N/A sem tráfego próprio:
  a promoção é o merge com CI verde e o rollback é a release anterior.
  Game day de resiliência é N/A sem serviço operado; a resiliência
  provada é a recuperação pela release anterior.
- ESP-11 Segurança ofensiva: superfície mapeada e ameaças em
  `THREAT-MODEL.md` (leitura STRIDE por ativo e fronteira), classes
  IDOR, corrida e exfiltração tratadas conforme a superfície abaixo,
  red team do próprio produto registrado em `docs/TESTE-ADVERSARIO.md`
  quando existe e purple team como validação de detecção pelo canário
  A49 e pelos scanners bloqueantes do CI.
- ESP-12 AppSec: OWASP SAMM como referência de maturidade; SCA com
  ferramenta e gate nomeados no CI (Dependabot com cooldown, Socket,
  Trivy e auditoria do ecossistema), DAST ZAP com `fail_action: true` e
  `.zap/rules.tsv` só com header impossível no GitHub Pages, lockfile
  íntegro conferido na instalação do CI, assinatura de artefato pela
  atestação do workflow de release com SBOM. VEX é N/A sem advisory não
  aplicável aberto; havendo um, o VEX nasce com ele. Análise de
  alcançabilidade: CodeQL e Semgrep no código próprio; govulncheck é
  N/A sem Go. Revisão obrigatória de pull request é N/A sem time: o
  gate é o CI bloqueante com CODEOWNERS.
- ESP-14 QA: pirâmide declarada em `docs/MATRIZ-TESTES.md` (muita
  unidade, integração e adversarial no meio, E2E e visual no topo),
  flaky zero: quarentena só com dono e prazo escritos na matriz, nunca
  teste desligado em silêncio; dados de teste isolados, sintéticos e
  limpos após a rodada; teste exploratório por sessão com charter
  registrado na matriz quando a superfície de UI muda.
- ESP-11 (superfície deste repositório): sem conta nem servidor, IDOR é N/A; corrida N/A no pipeline offline determinístico; exfiltração N/A sem dado pessoal, snapshot só com agregado público e texto tratado como vetor no validador com fuzz.
- ESP-13 Privacidade/LGPD/governança de IA Aplicada: sem dado pessoal, só agregado público e demonstração rotulada, base legal e retenção em `PRIVACY.md`, zero telemetria de terceiros, sem IA própria nem decisão automatizada sobre pessoa, Shadow AI N/A.

## Práticas itemizadas ESP-15 a ESP-21 (baseline A129/A130, 2026-12-20)

Veredito prática a prática, aplicável onde a superfície existe e N/A
só por superfície inexistente, conferido ao vivo nesta passada.

- ESP-15 Performance: aplicado. Orçamento medido no CI e
  `lighthouserc.json` com LCP até 2,5 s, CLS até 0,1, bloqueio até
  200 ms e teto de JavaScript e CSS do resumo de recursos.
  Core Web Vitals de campo medidos no aparelho por
  `observabilidade-ui.js`, com diagnóstico de INP por Long Animation
  Frames: quadro acima de 50 ms com bloqueio e script causador.
  RAIL, CSS crítico, preload, cache e perfil antes de otimizar
  declarados em `docs/PERFORMANCE.md`; teste de carga HTTP é superfície inexistente sem serviço em rede para carregar; o orçamento medido de tamanho e tempo é a trava. HTTP/2 ou superior é o
  do GitHub Pages onde a demonstração mora, sem servidor próprio
  para declarar; índice de banco e N+1 são N/A sem banco próprio.
- ESP-16 Acessibilidade: aplicado e verificado. Skip link com âncora
  real, landmarks, rótulos e regiões vivas nomeados, foco visível,
  alvo de toque de 44 por 44 px e linguagem simples. Critérios novos
  da WCAG 2.2 conferidos um a um: foco não obscurecido (2.4.11) sem
  elemento fixo cobrindo o foco e com margem de rolagem nos alvos,
  arrastar com alternativa de toque simples (2.5.7) sem gesto de
  arrastar obrigatório, alvo mínimo (2.5.8) acima do piso interno de
  44, ajuda consistente (3.2.6) no mesmo lugar em toda tela, entrada
  redundante evitada (3.3.7) sem pedir de novo o que já foi dado e
  autenticação acessível (3.3.8) sem teste de memória onde houver
  entrada. Axe executável e teclado conferidos no CI.
- ESP-17 Código limpo: aplicado. `.editorconfig` e `.gitattributes`
  presentes, lint, formato e typecheck reais reprovando no CI,
  cache e artefato gerado fora do versionamento, conventional
  commits declarados no `CONTRIBUTING.md`, refatoração protegida por
  teste de caracterização antes de mexer no comportamento. Knip é superfície inexistente sem `package.json` de produto; código morto em Python é cobrado por ruff (regras F) no CI e os scripts avulsos são entradas nomeadas do CI.
- ESP-18 Documentação e DX: aplicado. README com o que é, por que,
  como usar e captura da interface; `CONTRIBUTING.md`,
  `CODE_OF_CONDUCT.md`, templates de issue e de pull request,
  `CHANGELOG.md` no formato Keep a Changelog e `SUPPORT.md`.
  Documentação nos quatro modos do Diátaxis declarada em
  `docs/DOCUMENTACAO.md`, exemplo executável como está escrito,
  link relativo quebrado zero conferido por ferramenta no CI e
  onboarding pelo caminho do README em minutos. Documentação
  versionada separada é N/A sem versão pública paralela: o documento
  acompanha a release.
- ESP-19 Release e supply chain: aplicado. Tag SemVer com release e
  notas por versão, SBOM anexado e atestação de proveniência do
  workflow de release. Canal estável e de prévia declarados em
  `docs/RELEASE.md`, com verificação da atestação por quem consome
  em `scripts/verificar-atestacao.sh`, identidade do assinante
  conferida e caminho offline com bundle registrado.
- ESP-20 Observabilidade: aplicado. Fronteira de erro acessível na
  interface por `observabilidade-ui.js`, sem vazar dado pessoal.
  Runbook em `docs/RUNBOOK.md` com sinais, recuperação, postmortem
  sem culpa, painel de operação e custo de observabilidade zero
  declarado. Alerta de uptime que fecha só na recuperação e alerta
  por taxa de queima do orçamento de erro em janelas múltiplas no
  runbook e em `docs/SLO.md`, com calculadora executável. Métricas
  RED em serviço e USE em recurso declaradas por superfície no
  runbook; tracing distribuído é N/A sem serviço próprio em rede e
  log estruturado vale onde há serviço, sem dado pessoal.
- ESP-21 Dados, ML e IA Aplicada: aplicado: cartão do conjunto de dados em `docs/DATASET-CARD.md` com origem, cobertura e viés declarado, precisão medida por teste e deriva por frescor; sem modelo de ML, cartão de modelo é N/A por superfície inexistente. Avaliação humana amostral com rubrica e avaliador independente declarada no cartão.

- ESP-20 Observabilidade e incidente, 2026-12-23: PASSA com runbook próprio da janela da Operação Rodovida, incluindo encerramento de temporada e separação entre dado de demonstração e oficial; substitui o texto quase idêntico ao de outros repos.

## Operação Rodovida em dados, A200 de 31/12/2026

Base 280319792f834b1589810ff756f71df9d1572744. A análise usa microdado aberto e agregado da PRF, com recorte declarado quando a fonte ainda não entregou tudo.

ESP-08 N/A: página de resultados e notebooks, nenhuma janela desktop com dado sensível, Electron e Tauri ausentes. ESP-09 N/A: radar de velocidade da rodovia é fonte estatística, não aparelho deste projeto conversando em rede. ESP-10 PASSA: sintoma externo é a página não abrir ou mostrar número sem recorte; sinal interno é manifesto da fonte, frescor e métricas processadas em docs/SLO.md. ESP-11 N/A: sem conta, cadastro ou rota sobre pessoa. ESP-12 PASSA: padrão Python e JavaScript em docs/CODIFICACAO-SEGURA.md com ruff configurado no pyproject.toml; dependência ws das ferramentas de teste elevada de 8.23.3 para 8.23.4 no lockfile. ESP-13 N/A: agregado aberto sem titular identificado e sem operador. ESP-14 PASSA: MC/DC em tests/test_a200_especialistas.py provando que série de 12 meses e valores não negativos decidem a comparação de dezembro.

## ESP-15 a ESP-21 (2027-01-01)

| Disciplina | Veredito |
|---|---|
| ESP-15 performance | N/A |
| ESP-16 acessibilidade | PASSA |
| ESP-17 código limpo | PASSA |
| ESP-18 documentação e DX | PASSA |
| ESP-19 release e supply chain | PASSA |
| ESP-20 observabilidade | PASSA |
| ESP-21 dados, ML e IA | N/A |

Performance, ESP-15, N/A: índice, metodologia, fontes e relatório são texto, tabela e gráfico desenhado; busca sem imagem de conteúdo nas páginas, restando baseline visual fora delas.

Acessibilidade, ESP-16, PASSA conferida: cada página tem título descritivo e único, índice do risco de dezembro, metodologia, fontes e relatório nomeados separadamente, sem dado pessoal em título algum.

Código limpo, ESP-17, PASSA aplicada: check-links declara o arquivo ilegível pulado; o frame-buster já justificava a captura no lugar e foi a única outra captura silenciosa da varredura, incluindo scripts e páginas.

Documentação, ESP-18, PASSA aplicada: .env.example novo registra que nenhuma variável de produto é lida, só CI do Actions e PYTHONPATH interno do script de mutação; proteção de .env acrescentada ao .gitignore, que só tinha ambiente virtual.

Supply chain, ESP-19, PASSA conferida: dependency review em pull request com fail-on-severity high e action fixada pelo SHA completo 2031cfc080254a8a887f58cffee85186f0e49e48.

Observabilidade, ESP-20, PASSA aplicada: critério de chamado próprio do dado de sinistro no SLO, afirmação sem sustentação com providência imediata e manchete errada juntos; microdado aguardado fica em registro.

Dados e IA, ESP-21, N/A nomeado: o notebook é estatística descritiva reproduzível sobre o agregado aberto da PRF, com validação de parâmetros e recortes, sem treino, inferência, embedding ou biblioteca de modelo; sem modelo, sem esquema de treino ou serviço.
