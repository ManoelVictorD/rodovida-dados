#!/usr/bin/env python3
"""Gera notebooks/rodovida-dados.ipynb (executar com nbconvert)."""
import nbformat as nbf

nb = nbf.v4.new_notebook()
nb.cells = [
    nbf.v4.new_markdown_cell(
        "# Rodovida em Dados: notebook reproduzível\n\n"
        "Agregado publicado pela PRF em 11/12/2026 (Operação "
        "Rodovida 2026/2027), snapshot versionado em `data/raw/`. "
        "Fato publicado, recorte aguardando microdado e "
        "demonstração sintética aparecem separados e rotulados."),
    nbf.v4.new_code_cell(
        "import sys\nsys.path.insert(0, '../src')\n"
        "from rodovida_dados.build import PARAMETROS, RECORTES, agregar, ler_csv\n"
        "from rodovida_dados.validate import validar_parametros, validar_recortes\n"
        "parametros = validar_parametros(ler_csv('../data/raw/parametros.csv'))\n"
        "recortes = ler_csv('../data/raw/recortes.csv')\n"
        "validar_recortes(recortes)\n"
        "metricas = agregar(parametros, recortes)\n"
        "print('operacao', metricas['operacao']['inicio_br'], 'a',\n"
        "      metricas['operacao']['fim_br'],\n"
        "      metricas['operacao']['dias_inclusivos'], 'dias')"),
    nbf.v4.new_code_cell(
        "for recorte in metricas['recortes']:\n"
        "    print(recorte['status'], '-', recorte['recorte'])"),
    nbf.v4.new_code_cell(
        "demo = metricas['demonstracao']\n"
        "print(demo['rotulo'])\n"
        "for item in demo['por_mes']:\n"
        "    print(item['mes'], item['sinistros_demo'])\n"
        "print('dezembro contra o resto:', demo['dezembro_contra_resto'])"),
    nbf.v4.new_markdown_cell(
        "## Premissas e limites\n\n"
        "O comunicado da PRF não abre sinistros por UF, rodovia ou "
        "mês: esses recortes aguardam o microdado aberto, com "
        "ingestão pronta e testada em `ingestao.py`. A série de "
        "demonstração é sintética, com semente fixa, e nunca é "
        "dado da PRF. Método completo em `docs/metodologia.html`."),
]
nbf.write(nb, "notebooks/rodovida-dados.ipynb")
print("notebook gerado")
