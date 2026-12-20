#!/usr/bin/env python3
"""Análise cross-engine: DuckDB e Polars conferem o mesmo total."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from rodovida_dados.build import PARAMETROS, RECORTES, agregar, cross_check, ler_csv
from rodovida_dados.validate import validar_parametros, validar_recortes
if __name__ == "__main__":
    p = validar_parametros(ler_csv(PARAMETROS))
    recortes = ler_csv(RECORTES)
    validar_recortes(recortes)
    m = agregar(p, recortes)
    por_mes = [i["sinistros_demo"] for i in m["demonstracao"]["por_mes"]]
    c = cross_check(por_mes)
    print(f"cross-engine OK: total demo {c['total_sinistros_demo']}")
