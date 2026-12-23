# Rodovida em Dados: operação durante a operação

A Operação Rodovida 2026/2027 da PRF vai de 11/12/2026 a 14/02/2027,
66 dias em que dezembro concentra sinistros e o excesso de velocidade
lidera as infrações. Este painel tem prazo de validade embutido:
depois de fevereiro, ele vira registro histórico e o texto precisa
dizer isso. Operar bem aqui é manter o recorte honesto enquanto a
operação acontece, e fechar o ciclo quando ela termina.

## O que olhar quando algo parece errado

- Número de infrações ou sinistros mudando sem publicação nova da
  PRF: compare `data/metricas.json` com a saída de
  `python3 scripts/reproduzir.py`; DuckDB e Polars conferem o mesmo
  agregado e divergência localiza o erro em `src/calculo.py`.
- Recorte misturando dado de demonstração com dado oficial: os
  arquivos `data/agregados_demo.csv` são demonstração declarada e
  nunca podem alimentar o número principal. Se alimentaram, é
  incidente de dado, não de tela.
- Ingestão do microdado aberto falhando em `scripts/ingerir_prf.py`:
  o painel continua com o último recorte válido e o frescor acusa;
  nunca preencha o buraco com estimativa sem rótulo.
- Página respondendo e gráfico vazio: `docs/data.js` velho em
  relação ao manifesto; regenere com
  `python3 scripts/render_dashboard.py` e leia o diff antes de subir.

## Frescor como sinal de saúde principal

`scripts/check_frescor.py` e o workflow `frescor-dados.yml` reprovam
quando a fonte passa da validade. Durante a operação, dado velho com
site no ar é a falha silenciosa que importa: quem consulta na estrada
precisa saber de quando é o número. Disponibilidade segue o
`uptime.yml` horário, orçamento de erro de 1% ao mês em `docs/SLO.md`,
com alerta por taxa de queima.

## Publicar uma atualização

Atualize a fonte, rode `python -m pytest -q`, regenere o painel e só
então faça o merge que dispara o `pages.yml`. Conferência pós-subida:
abrir a demonstração, ler o período da operação no topo, o mês de
pico e o líder de infrações, e confirmar que cada número traz fonte e
data ao lado. Link de fonte quebrado reprova em
`python3 scripts/verificar_links.py`.

## Encerramento da temporada

Passado 14/02/2027, a tarefa de operação muda: congelar o recorte
final, trocar o tempo verbal do painel para passado e registrar no
CHANGELOG o fechamento. Painel falando "está acontecendo" depois do
fim é defeito de operação, cobrado como qualquer outro.

## Voltar atrás

Página quebrada: republicar o commit da tag boa pelo Pages, conforme
`docs/ROLLBACK.md`. Agregado errado: correção para frente com fonte
nova e registro público, porque número de sinistro errado já pode ter
sido citado. Rollback nunca apaga a retificação.

## Escalação

Responsável pelo repositório: Manoel Victor Duarte. Divergência
contra publicação da PRF entra como issue com link e data da fonte.
Durante o período da operação, frescor vencido escala no mesmo dia;
fora dele, entra na fila normal de manutenção.
