#!/usr/bin/env python3
"""Frescor: snapshot mais velho que a validade do manifest reprova."""
import json, sys
from datetime import date
from pathlib import Path
dados = json.loads(Path("data/raw/manifest.json").read_text(encoding="utf-8"))
idade = (date.today() - date.fromisoformat(dados["coletado_em"])).days
print(f"coletado_em={dados['coletado_em']} idade={idade}d (limite {dados['validade_revisao_dias']}d)")
if not 0 <= idade <= dados["validade_revisao_dias"]:
    print("FRESCOR VENCIDO: rodar scripts/coletar.py e republicar.")
    sys.exit(1)
print("OK: snapshot dentro da validade.")
