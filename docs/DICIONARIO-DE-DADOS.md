# Dicionário de dados: Rodovida em Dados

## data/raw/parametros.csv

| Campo | Tipo | Significado |
|---|---|---|
| chave | texto | Nome único do parâmetro |
| valor | inteiro | Data AAAAMMDD, contagem, piso publicado ou premissa, conforme a unidade |
| unidade | texto | Unidade do valor |
| fonte | texto | Fonte publicada ou premissa declarada |
| data_fonte | data ISO | Data da fonte |
| tipo | publicado ou premissa | Natureza do parâmetro |
| nota | texto | Contexto auditável da linha |

## data/raw/recortes.csv

| Campo | Tipo | Significado |
|---|---|---|
| recorte | texto | Nome do recorte de análise |
| dimensao | texto | Dimensão do recorte (UF, rodovia, mês, tipo de infração, tempo) |
| status | publicado_agregado, publicado_qualitativo ou aguardando_microdado_prf | O que a fonte publicou; aguardando significa ausência declarada, nunca zero |
| nota | texto | Leitura do recorte e caminho para fechar o buraco |

## data/processed/metricas.json

Saída do pipeline: janela da operação e dias inclusivos, fatos
publicados com o piso de velocidade formatado, recortes com status,
demonstração sintética rotulada (por mês, dezembro contra o resto,
por UF, por rodovia e por tipo de infração, com ranking e
participação), premissas, conclusão, qualidade e fonte com hash
SHA-256 do snapshot.

## data/processed/agregados_demo.csv e .parquet

Exportação dos agregados de demonstração com dimensão, chave, valor
e origem `demonstracao_sintetica` declarada em toda linha, gerada
pelo pipeline para reuso em planilha, DuckDB ou Polars.

## data/processed/ingestao_prf.json

Resumo agregado da ingestão do microdado aberto da PRF, quando o
arquivo oficial é processado por `scripts/ingerir_prf.py`: total,
por mês, dezembro contra o resto, por UF e por rodovia. O arquivo
oficial não é commitado.
