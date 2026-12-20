"""Identidade placa de rodovia sobre asfalto, nunca paleta Armadaine."""
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def test_identidade_placa_sem_armadaine():
    css = (RAIZ / "docs/styles.css").read_text("utf-8")
    for token in ("--asfalto:#23272e", "--placa:#14532d",
                  "--faixa:#e8a812", "--pare:#b3231b",
                  "dashed var(--faixa)"):
        assert token in css
    for proibido in ("#0a1628", "#00d4b8", "#ffb020"):
        assert proibido not in css.lower()
    design = (RAIZ / "docs/DESIGN.md").read_text("utf-8")
    assert "placa de rodovia" in design


def test_rotulo_grafico_fora_da_barra():
    css = (RAIZ / "docs/styles.css").read_text("utf-8")
    assert ".barra-rotulo" in css
    js = (RAIZ / "docs/app.js").read_text("utf-8")
    assert "barra-rotulo" in js and "barra-nota" in js
