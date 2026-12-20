#!/usr/bin/env python3
"""Ingere o microdado aberto da PRF e grava o resumo agregado.

Uso: python scripts/ingerir_prf.py caminho/do/arquivo.csv
Grava data/processed/ingestao_prf.json com os agregados por UF,
rodovia e mês e dezembro contra o resto do ano. O arquivo oficial
não é commitado; só o resumo agregado entra no repositório.
"""
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from rodovida_dados.ingestao import ingerir_sinistros
if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("uso: python scripts/ingerir_prf.py caminho.csv")
        raise SystemExit(2)
    resumo = ingerir_sinistros(sys.argv[1])
    destino = Path(__file__).resolve().parents[1] / "data" / "processed" / "ingestao_prf.json"
    destino.write_text(json.dumps(resumo, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"ingestão OK: {resumo['total_sinistros']} sinistros agregados em {destino}")
