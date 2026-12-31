# Padrão de codificação segura de rodovida-dados

Versão 1, registrada em 31/12/2026 sobre o HEAD base 280319792f834b1589810ff756f71df9d1572744.
Produto: análise reproduzível da Operação Rodovida com dados abertos da PRF. Linguagens próprias: Python da análise e JavaScript da página de resultados.
Referência: NIST SP 800-218, prática PW.5, tarefa PW.5.1.

## Regras por linguagem e ambiente

1. Entrada externa é validada na borda, com tipo, faixa e tamanho
   conferidos antes de qualquer cálculo ou gravação neste produto.
2. Saída para tela, arquivo ou resposta usa codificação do contexto
   e nunca monta marcação com texto de quem usa sem escape.
3. Função insegura conhecida da linguagem fica fora: sem avaliação
   dinâmica de código, sem comando de sistema montado com entrada e
   sem comparação de segredo que vaze por prefixo onde há segredo.
4. Erro devolve mensagem nomeada e curta para quem usa, sem caminho
   interno, sem pilha e sem dado de outra pessoa ou de outro tenant.
5. Registro e rastreio guardam evento e resultado, nunca senha,
   token, credencial ou dado pessoal desnecessário ao diagnóstico.
6. Vulnerabilidade comum da linguagem é conferida na revisão do
   próprio código e nas varreduras já ligadas no CI deste repositório.

## Cobrança automática no repositório

Analisador e formatador configurados: ruff configurado no pyproject.toml e scripts de conferência do repositório. A entrega
reprova quando o analisador ou a conferência de formato apontam
violação, e o teste tests/test_a200_especialistas.py confere a presença deste padrão e da
configuração. Revisão de quem escreveu complementa a ferramenta e
não a substitui. O microdado é aberto e agregado, sem titular identificado na análise publicada.
