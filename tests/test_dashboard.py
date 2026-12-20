"""Página, relatório e notebook saem das mesmas métricas."""
import json
import re
from pathlib import Path

from rodovida_dados.build import construir
from rodovida_dados.report import render_dashboard, render_report

RAIZ = Path(__file__).resolve().parents[1]


def test_data_js_igual_metricas():
    construir()
    render_dashboard()
    texto = (RAIZ / "docs/data.js").read_text("utf-8")
    assert texto.startswith("window.RODOVIDA_DADOS = ")
    dados = json.loads(
        texto.removeprefix("window.RODOVIDA_DADOS = ").rstrip(";\n"))
    assert dados["operacao"]["dias_inclusivos"] == 66
    assert dados["fatos_publicados"][
        "velocidade_infracoes_piso_formatado"] == "2.000.000"


def test_relatorio_sem_js_com_premissas():
    construir()
    render_report()
    html = (RAIZ / "report/index.html").read_text("utf-8")
    assert "Operação Rodovida 2026/2027" in html
    assert "Premissas explícitas" in html
    assert "não é dado da PRF" in html
    assert "<script" not in html


def test_pagina_manchete_e_secoes():
    html = (RAIZ / "docs/index.html").read_text("utf-8")
    for trecho in ("66 dias", "mais de 2 milhões",
                   'id="lista-recortes"', 'id="grafico-meses"',
                   'id="dimensao-select"', 'id="grafico-explorador"',
                   'id="lista-premissas"', "não é dado da PRF"):
        assert trecho in html, trecho


def test_sem_residuo_do_modelo():
    proibidos = ["minimo", "salário", "inss", "benefíc", "caderno"]
    for caminho in list((RAIZ / "docs").glob("*.html")) + \
            list((RAIZ / "docs").glob("*.js")):
        if caminho.name == "data.js":
            continue
        texto = caminho.read_text("utf-8").lower()
        for palavra in proibidos:
            assert palavra not in texto, (caminho.name, palavra)


def test_sem_travessao_nas_paginas():
    for caminho in (RAIZ / "docs").glob("*.html"):
        assert "—" not in caminho.read_text("utf-8"), caminho.name


def test_csp_sem_unsafe_nas_paginas():
    for caminho in (RAIZ / "docs").glob("*.html"):
        html = caminho.read_text("utf-8")
        assert "Content-Security-Policy" in html
        assert "unsafe-inline" not in html
        assert "unsafe-eval" not in html


def test_notebook_executado_com_saida():
    caminho = RAIZ / "notebooks/rodovida-dados.ipynb"
    nb = json.loads(caminho.read_text("utf-8"))
    saidas = "".join(
        "".join(saida.get("text", []))
        for celula in nb["cells"]
        for saida in celula.get("outputs", [])
    )
    assert "operacao 11/12/2026 a 14/02/2027 66 dias" in saidas
    assert "aguardando_microdado_prf" in saidas


def test_exportacoes_na_pagina():
    js = (RAIZ / "docs/app.js").read_text("utf-8")
    for trecho in ("exportar-csv", "exportar-json", "exportar-texto",
                   "RODOVIDA_DADOS"):
        assert trecho in js
    assert not re.search(r"\.innerHTML", js)
