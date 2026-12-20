# Design: placa de rodovia sobre asfalto

Identidade própria do projeto: placa verde de orientação de
rodovia federal sobre o asfalto escuro, com faixa amarela de pista
e placa vermelha de pare. Nunca paleta de outro projeto e nunca
modelo genérico.

## Tokens (docs/styles.css, `:root`)

- Fundo asfalto `#23272e`, cartões em asfalto claro `#2e333b`,
  faixa amarela vertical na margem do desktop.
- Placa verde `#14532d` para o cabeçalho e os números principais,
  com borda branca de placa e cantos arredondados.
- Faixa amarela `#e8a812` para destaque de dezembro, foco e
  divisores tracejados de pista.
- Vermelho de pare `#b3231b` para o alerta de velocidade e o
  status aguardando microdado, sempre com rótulo em texto, nunca
  só cor.
- Tipografia Arial Narrow em caixa alta para títulos, como placa
  de rodovia; Verdana para leitura e Courier para números, marcos
  de km e rótulos de gráfico.

## Componentes

- Cabeçalho como placa verde com borda branca; navegação como
  marcos de km em pílulas (km 0 o fato, km 1 recortes, km 2
  dezembro, km 3 explorador).
- Três placas de número com o fato publicado; lista de recortes
  com selo de status por recorte.
- Gráficos de barras próprios com rótulo fora da barra, valor e
  nota de leitura; dezembro em faixa amarela, líder do explorador
  em vermelho de pare; sem biblioteca externa.
- Explorador de dimensões com select acessível e veredito em
  texto, sempre com o rótulo de demonstração.
- Estados carregando (skeleton), vazio e erro desenhados.
- Alvo de toque de pelo menos 44px, foco visível, movimento
  reduzido respeitado e contraste AA.

## QA visual

Screenshots desktop 1440x900, tablet 768x1024 e celular 390x844
olhados no nascimento, sem sobreposição, corte ou overflow.
Regressão estrutural em `tests/visual-regression-snapshots/` e
gate conjunto de axe, console silencioso e budget de bytes.
