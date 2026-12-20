# Arquitetura: Rodovida em Dados

Snapshot versionado em `data/raw/` (parâmetros e recortes com
fonte, data e tipo) passa por validação estrita, cálculo com
Decimal e cross-check DuckDB e Polars. Fato publicado, recorte
aguardando microdado e demonstração sintética rotulada nunca se
misturam. A ingestão do microdado aberto da PRF
(`src/rodovida_dados/ingestao.py`) produz os mesmos agregados da
demonstração a partir do arquivo oficial. As métricas geradas
alimentam página estática, relatório sem JavaScript, notebook e
exportações CSV e Parquet. Sem backend, sem contas e sem segredos:
a superfície é página estática, pipeline offline e workflows do
GitHub Actions com actions fixadas por SHA.
