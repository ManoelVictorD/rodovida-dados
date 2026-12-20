"""Estados da UI (A95): carregando, vazio e erro desenhados."""
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def test_carregando_skeleton_e_remocao():
    html = (RAIZ / "docs/index.html").read_text("utf-8")
    assert "Carregando os recortes" in html
    assert 'class="carregando-faixa-skeleton"' in html
    assert 'role="status"' in html
    js = (RAIZ / "docs/app.js").read_text("utf-8")
    assert "alvo.textContent = ''" in js
    css = (RAIZ / "docs/styles.css").read_text("utf-8")
    assert "prefers-reduced-motion" in css


def test_vazio_e_erro_desenhados():
    js = (RAIZ / "docs/app.js").read_text("utf-8")
    assert "Nenhum registro nesta série" in js
    assert "Não foi possível carregar as métricas" in js
    assert "Selecione uma dimensão do recorte" in js
