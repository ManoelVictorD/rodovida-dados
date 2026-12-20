# Rodovida em Dados

![Tela inicial em desktop, baseline visual versionada](tests/visual-baselines/desktop.png)

A Polícia Rodoviária Federal iniciou em **11/12/2026** a
**Operação Rodovida 2026/2027**, que vai até **14/02/2027** (66
dias contando o primeiro e o último). O motivo está no calendário:
**dezembro foi o mês com mais sinistros** nas rodovias federais em
2024 e em 2025, e o **excesso de velocidade** liderou as infrações
da temporada passada, com **mais de 2 milhões** de ocorrências
(PRF, 11/12/2026). Este projeto junta o que a fonte publicou,
declara o recorte que ainda falta e deixa a ingestão do microdado
aberto da PRF pronta e testada, com DuckDB e Polars conferindo o
mesmo número.

Demonstração: https://manoelvictord.github.io/rodovida-dados/

## Os fatos publicados (PRF, 11/12/2026)

- Operação Rodovida 2026/2027: 11/12/2026 a 14/02/2027, 66 dias.
- Dezembro foi o mês com mais sinistros nas rodovias federais em
  2024 e em 2025.
- Excesso de velocidade liderou as infrações da temporada passada,
  com mais de 2 milhões de ocorrências. O valor entra como piso
  publicado (2.000.000), nunca como total exato.

## O recorte, declarado sem inventar

O comunicado não abre sinistros por UF, por rodovia ou por mês.
Cada recorte entra com status próprio em `data/raw/recortes.csv`:
publicado, publicado só qualitativo ou aguardando o microdado
aberto. Ausência declarada nunca vira zero inventado. A série de
demonstração do pipeline é sintética, com semente fixa declarada no
snapshot, rotulada em toda saída e nunca apresentada como dado da
PRF: ela prova que os recortes calculam, não que a estrada se
comporta daquele jeito.

## Como reproduzir do zero

```bash
pip install -r requirements-dev.txt
python scripts/reproduzir.py
python -m pytest -q
```

O comando único valida o snapshot versionado em `data/raw/`
(parâmetros e recortes com fonte, data e tipo por linha), calcula
as métricas com cross-check DuckDB e Polars, grava
`data/processed/metricas.json`, exporta os agregados de
demonstração em CSV e Parquet (com a origem declarada), atualiza a
página em `docs/` e o relatório sem JavaScript em `report/`. O
notebook em `notebooks/rodovida-dados.ipynb` mostra a mesma
análise executada.

## Ingerir o microdado aberto da PRF

Com o arquivo oficial de sinistros em mãos (uma linha por sinistro,
colunas como `data_inversa`, `uf` e `br`):

```bash
python scripts/ingerir_prf.py caminho/do/arquivo.csv
```

A ingestão valida esquema e domínio, reprova UF fora das 27 e mês
fora de 1 a 12, e grava `data/processed/ingestao_prf.json` com os
agregados por UF, rodovia e mês e dezembro contra o resto do ano.
O arquivo oficial não é commitado; só o resumo agregado entra.

## Conclusão

Dezembro é o mês do risco nas rodovias federais: liderou os
sinistros em 2024 e em 2025, e a operação cobre justamente essa
janela. Na temporada passada, a velocidade sozinha passou de 2
milhões de infrações. O que falta para decidir rota, horário e
fiscalização é a abertura por UF, rodovia e mês: este projeto
deixa o recorte declarado, o pipeline reproduzível e a ingestão
pronta, sem inventar o número que a fonte ainda não publicou.
Fonte: PRF, 11/12/2026.

## Estrutura

- `data/raw/`: snapshot versionado (parâmetros, recortes, manifest).
- `src/rodovida_dados/`: cálculo, validação, demonstração,
  ingestão do microdado, pipeline e relatório.
- `docs/`: página da demonstração, metodologia, fontes e desenho.
- `notebooks/`: notebook reproduzível executado.
- `tests/`: cálculo, validação, pipeline, ingestão, página, fuzz
  e nascimento.
- `scripts/`: reproduzir, coletar, ingerir, frescor, mutação e QA
  da página.

## Segurança

Página estática com CSP, sem `innerHTML`, console silencioso,
workflows com actions por SHA e permissões mínimas, Gitleaks,
pip-audit, CodeQL, SBOM e Dependabot com cooldown. Detalhe em
`SECURITY.md` e `THREAT-MODEL.md`. A matriz de testes (A65), camada
a camada com ferramenta e comando por camada, está em
[docs/MATRIZ-TESTES.md](docs/MATRIZ-TESTES.md); a auditoria
especializada com veredito e evidência por auditor está em
[docs/AUDITORIA-ESPECIALIZADA.md](docs/AUDITORIA-ESPECIALIZADA.md).

Canário de detecção (A49): a URL abaixo alerta o mantenedor se for
acessada e nunca deve ser acessada pela equipe:
https://e44fmxbtlibddczlwxgntisf8.canarytokens.com/

## Como usar

Abra a demonstração, leia o fato publicado, confira o status de
cada recorte, veja dezembro contra o resto do ano na série de
demonstração rotulada e explore os rankings por UF, rodovia, tipo
de infração e mês, com exportação em CSV, JSON e texto. Para
auditar, rode o pipeline e compare com
`data/processed/metricas.json`.

Licença MIT.

## Documentação

[como a documentação se organiza](docs/DOCUMENTACAO.md), [performance e orçamento](docs/PERFORMANCE.md), [runbook de operação](docs/RUNBOOK.md), [release e verificação de atestação](docs/RELEASE.md) e [cartão do conjunto de dados](docs/DATASET-CARD.md).
