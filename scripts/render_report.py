#!/usr/bin/env python3
"""Renderiza report/index.html (sem JavaScript)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from rodovida_dados.report import render_report
if __name__ == "__main__":
    print(render_report())
