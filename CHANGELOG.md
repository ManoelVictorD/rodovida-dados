# Changelog

Formato baseado em Keep a Changelog e versionamento SemVer. Mudança sem registro aqui é defeito.

## [Não lançado]

### Adicionado

- Performance de campo e quadros longos, fronteira de erro acessível, runbook com alerta por taxa de queima, documentação nos quatro modos, canal de release com verificação de atestação e conferência de links no CI.

## 1.0.0: 2026-12-20

- Nascimento do projeto (lote de 20/12/2026, Análise de Dados).
- Snapshot versionado do agregado publicado pela PRF em
  11/12/2026: Operação Rodovida 2026/2027 de 11/12/2026 a
  14/02/2027, dezembro como mês com mais sinistros em 2024 e 2025
  e velocidade liderando as infrações com mais de 2 milhões na
  temporada passada, com fonte e data por linha.
- Recortes declarados com status: o que o comunicado não abre por
  UF, rodovia ou mês entra como aguardando microdado, nunca como
  zero inventado.
- Pipeline DuckDB e Polars com cross-check, série de demonstração
  sintética rotulada com semente fixa e ingestão do microdado
  aberto da PRF pronta e testada.
- Página no GitHub Pages (placa de rodovia sobre asfalto),
  relatório sem JavaScript, notebook executado e exportações CSV
  e Parquet com origem declarada.
- Testes de cálculo, validação, pipeline, ingestão, página e fuzz;
  coverage com threshold, mutação com break, axe, regressão visual,
  budget de performance e frescor com gate.
