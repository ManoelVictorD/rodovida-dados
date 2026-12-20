"""Scripts públicos executam de verdade, não só existem no repo."""
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def _rodar(script):
    return subprocess.run(
        [sys.executable, str(RAIZ / "scripts" / script)],
        capture_output=True, text=True, timeout=120, cwd=RAIZ,
    )


def test_analyze_cross_engine():
    resultado = _rodar("analyze.py")
    assert resultado.returncode == 0, resultado.stderr
    assert "cross-engine OK" in resultado.stdout


def test_coletar_valida_snapshot():
    resultado = _rodar("coletar.py")
    assert resultado.returncode == 0, resultado.stderr
    assert "snapshot válido" in resultado.stdout
