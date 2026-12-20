#!/usr/bin/env python3
"""Coleta documentada do agregado publicado (transcrição auditável).

Fonte primária: divulgação da Polícia Rodoviária Federal (PRF) de
11/12/2026 sobre a Operação Rodovida 2026/2027 (11/12/2026 a
14/02/2027), dezembro como mês com mais sinistros em 2024 e 2025 e
excesso de velocidade liderando as infrações da temporada passada
com mais de 2 milhões de ocorrências. Este script não raspa página
nenhuma: fato novo entra em data/raw/parametros.csv com fonte, data
e tipo, recorte novo em data/raw/recortes.csv com status declarado,
e o pipeline valida tudo. O microdado aberto da PRF entra por
scripts/ingerir_prf.py. Rodar este script apenas confere o snapshot.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from rodovida_dados.build import PARAMETROS, RECORTES, ler_csv
from rodovida_dados.validate import validar_parametros, validar_recortes
if __name__ == "__main__":
    p = validar_parametros(ler_csv(PARAMETROS))
    r = validar_recortes(ler_csv(RECORTES))
    print(f"snapshot válido: {len(p)} parâmetros, {r['total_recortes']} recortes")
