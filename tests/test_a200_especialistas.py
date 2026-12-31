"""
MC/DC de dezembro_contra_resto: serie com 12 meses E valores nao
negativos. Cada violacao sozinha reprova a comparacao publicada.
"""

from pathlib import Path

import pytest

from rodovida_dados.calculo import dezembro_contra_resto, participacao_pct


def test_mcdc_serie_completa_e_nao_negativa() -> None:
    assert dezembro_contra_resto([10] * 11 + [30])["dezembro"] == 30
    with pytest.raises(ValueError):
        dezembro_contra_resto([10] * 11)
    with pytest.raises(ValueError):
        dezembro_contra_resto([10] * 11 + [-1])
    assert participacao_pct(1, 4) == 25.0
    with pytest.raises(ValueError):
        participacao_pct(1, 0)
    with pytest.raises(ValueError):
        participacao_pct(-1, 4)


def test_padrao_codificacao_e_slo_presentes() -> None:
    raiz = Path(__file__).resolve().parents[1]
    assert "PW.5.1" in (raiz / "docs" / "CODIFICACAO-SEGURA.md").read_text(encoding="utf-8")
    assert "Caixa-preta" in (raiz / "docs" / "SLO.md").read_text(encoding="utf-8")
    assert "[tool.ruff]" in (raiz / "pyproject.toml").read_text(encoding="utf-8")
