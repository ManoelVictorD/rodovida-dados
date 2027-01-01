# SLO e recuperação: Rodovida em Dados

- **Objetivo:** demonstração/serviço disponível e íntegro; orçamento
  de erro mensal de 1% das verificações de uptime (quando há uptime).
- **Detecção:** workflow de uptime/console do CI; falha abre alerta e
  só fecha com recuperação verificada, nunca por silêncio.
- **Recuperação:** rollback pela release anterior (docs/ROLLBACK.md);
  dado local do usuário não é tocado pela recuperação.
- **Revisão:** SLO e orçamento revistos a cada rotação de especialistas.

## Alerta por taxa de queima

Objetivo de disponibilidade da demonstração: 99% das verificações
horárias no mês, orçamento de erro de 1%. Queima de 6 ou mais em
janela longa de 24 h com janela curta de 1 h é incidente; 3 ou mais
em 72 h com 6 h é correção priorizada; 1 ou mais em 30 dias com 72 h
revisa o orçamento. Cálculo executável em `scripts/taxa_de_queima.py` e regra completa
em `docs/RUNBOOK.md`.

## Caixa-preta e caixa-branca em 31/12/2026

Referência: Google SRE Book, capítulo Monitoring Distributed
Systems. Sintoma caixa-preta deste produto: a página de resultados abrir com dezembro, velocidade e recorte declarado. Sinal
caixa-branca correspondente: o manifesto da fonte, o frescor do conjunto e as métricas processadas versionadas. Chamado imediato só quando o
sintoma atinge quem usa ou quando a causa iminente está nomeada e
bem definida; detalhe interno sem sintoma vai para painel e
registro de investigação, sem chamado por cada variação interna.
Falha escondida por repetição automática conta como causa a
investigar no sinal interno, mesmo com a tela ainda respondendo.

## Quando chamar uma pessoa (ESP-20, 2027-01-01)

Dado de sinistro pede respeito e precisão. Chama-se uma pessoa só
com o trio completo: o recorte publicado passa a afirmar número que
o agregado da PRF não sustenta ou a página cai para quem lê, há
providência imediata (corrigir o recorte, reverter a entrega ou
retirar a afirmação) e o impacto é visível, como manchete errada
sobre dezembro nas rodovias. Microdado ainda aguardado, recorte em
espera e variação de baseline visual ficam em registro e painel.
