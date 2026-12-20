# ADR 0001: Registro de decisões de arquitetura

## Contexto
O comunicado da Operação Rodovida publica o total e a liderança,
sem abrir sinistros por UF, rodovia ou mês. Preencher o buraco com
número inventado destruiria a confiança; ignorar o recorte
deixaria a pergunta sem resposta.

## Decisão
Snapshot versionado com fonte e data por linha, recorte declarado
com status próprio, demonstração sintética rotulada com semente
fixa, ingestão do microdado aberto pronta e testada, cross-check
DuckDB e Polars e página gerada das mesmas métricas do pipeline.

## Consequência
Qualquer pessoa reproduz a análise com um comando e vê exatamente
o que é fato, o que aguarda microdado e o que é demonstração.
Atualizar o estudo é trocar o snapshot, ingerir o arquivo oficial
e rodar o pipeline de novo.
