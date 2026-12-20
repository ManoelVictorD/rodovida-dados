#!/usr/bin/env python3
"""Reconstrói métricas e exportações a partir do snapshot."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from rodovida_dados.build import construir
if __name__ == "__main__":
    r = construir()
    print(f"dataset OK: demo_total={r['demonstracao']['total_sinistros_demo']}")
