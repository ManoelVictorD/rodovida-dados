#!/usr/bin/env python3
"""Comando único: snapshot -> métricas -> página -> relatório."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from rodovida_dados.build import construir
from rodovida_dados.report import render_dashboard, render_report
if __name__ == "__main__":
    r = construir(); render_dashboard(); render_report()
    print(f"OK operacao={r['operacao']['inicio_br']} a {r['operacao']['fim_br']} "
          f"dias={r['operacao']['dias_inclusivos']} "
          f"demo_total={r['demonstracao']['total_sinistros_demo']}")
