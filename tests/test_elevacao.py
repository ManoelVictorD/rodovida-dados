"""Piso de nascimento: visual estrutural, perf, frescor, mutação."""
import json
import re
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def test_visual_regression_estrutura():
    html = (RAIZ / "docs/index.html").read_text(encoding="utf-8")
    snap = json.loads((RAIZ / "tests/visual-regression-snapshots/"
                       "index-estrutura.json").read_text(encoding="utf-8"))
    assert re.findall(r'id="([^"]+)"', html) == snap["ids"]
    assert re.findall(r"<h([1-6])[ >]", html) == snap["titulos"]
    assert len(re.findall(r"<h1[ >]", html)) == snap["h1"]
    assert 'lang="pt-BR"' in html
    # 3 viewports do QA visual registrados no snapshot estrutural
    assert snap["viewports"] == ["1440x900", "768x1024", "390x844"]


def test_performance_budget():
    cfg = json.loads((RAIZ / "scripts/perf-budget.json").read_text("utf-8"))
    total = sum((RAIZ / p).stat().st_size for p in cfg["paths"])
    assert total <= cfg["maxBytes"]


def test_sem_innerhtml_nem_eval():
    for arquivo in (RAIZ / "docs").glob("*.js"):
        if arquivo.name == "data.js":
            continue
        codigo = re.sub(r"/\*[\s\S]*?\*/", "",
                        arquivo.read_text(encoding="utf-8"))
        codigo = re.sub(r"//.*$", "", codigo, flags=re.M)
        assert ".innerHTML" not in codigo, arquivo
        assert "document.write" not in codigo, arquivo
        assert "eval(" not in codigo, arquivo


def test_frescor_manifest():
    dados = json.loads((RAIZ / "data/raw/manifest.json").read_text("utf-8"))
    idade = (date.today() - date.fromisoformat(dados["coletado_em"])).days
    assert 0 <= idade <= dados["validade_revisao_dias"]


def test_coverage_threshold_e_mutacao_break():
    pyproject = (RAIZ / "pyproject.toml").read_text(encoding="utf-8")
    assert "fail_under = 90" in pyproject
    mutacao = (RAIZ / "scripts/mutation_check.py").read_text(encoding="utf-8")
    assert '"break": 100' in mutacao


def test_ui_sem_monolito():
    for rel in ("docs/app.js", "docs/styles.css", "docs/index.html"):
        linhas = len((RAIZ / rel).read_text("utf-8").splitlines())
        assert linhas <= 500, (rel, linhas)


def test_catalogo_a57_a64_no_threat_model():
    texto = (RAIZ / "THREAT-MODEL.md").read_text("utf-8")
    assert "## Cobertura por catálogo (A57–A64)" in texto
    for item in ("A57", "A58", "A59", "A60", "A61", "A62", "A63", "A64"):
        assert f"**{item} " in texto, item
    # N/A só por superfície inexistente, declarado: nunca por omissão
    assert texto.count("superfície inexistente") >= 3
