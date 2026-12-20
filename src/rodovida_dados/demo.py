"""Gerador determinístico de DEMONSTRAÇÃO do pipeline.

Isto não é dado da PRF. É uma série sintética, com semente fixa
declarada no snapshot, que exercita os mesmos recortes que o
microdado aberto da PRF vai alimentar: sinistros por UF, por
rodovia e por mês, infrações por tipo e dezembro contra o resto
do ano. Toda saída carrega o rótulo de demonstração. Quando o
microdado real for ingerido por ``ingestao.py``, este gerador sai
de cena e os mesmos agregados passam a vir do arquivo oficial.
"""

from __future__ import annotations

import hashlib
import random

ROTULO_DEMO = (
    "Demonstração do pipeline com série sintética de semente fixa. "
    "Não é dado da PRF."
)

UFS = [
    "AC", "AL", "AP", "AM", "BA", "CE", "DF", "ES", "GO", "MA",
    "MT", "MS", "MG", "PA", "PB", "PR", "PE", "PI", "RJ", "RN",
    "RS", "RO", "RR", "SC", "SP", "SE", "TO",
]
RODOVIAS = [
    "BR-101", "BR-116", "BR-153", "BR-163", "BR-230",
    "BR-262", "BR-364", "BR-381", "BR-470", "BR-040",
]
TIPOS_INFRACAO = [
    "Excesso de velocidade",
    "Ultrapassagem proibida",
    "Falta de cinto de segurança",
    "Uso de celular ao volante",
    "Dirigir sob efeito de álcool",
    "Farol apagado em rodovia",
]
# Fatores mensais da demonstração (milésimos), premissa declarada:
# dezembro usa o fator do snapshot, os demais ficam perto de 1.
FATORES_MES_MIL = [
    1080, 1020, 990, 960, 970, 950, 1040, 980, 960, 990, 1010, None,
]


def _base(seed: int, chave: str, minimo: int, maximo: int) -> int:
    """Base determinística por chave, derivada da semente declarada."""
    digest = hashlib.sha256(f"{seed}:{chave}".encode()).hexdigest()
    return minimo + int(digest[:8], 16) % (maximo - minimo + 1)


def gerar_demo(seed: int, fator_dezembro_mil: int) -> dict[str, object]:
    """Gera os agregados de demonstração, sempre com o mesmo resultado."""
    if seed <= 0:
        raise ValueError("semente da demonstração precisa ser positiva")
    rng = random.Random(seed)
    fatores = [
        fator_dezembro_mil if fator is None else fator
        for fator in FATORES_MES_MIL
    ]
    por_mes_sinistros: list[int] = []
    for mes, fator in enumerate(fatores, start=1):
        base = _base(seed, f"mes-{mes}", 4200, 4600)
        por_mes_sinistros.append(round(base * fator / 1000))
    por_uf = [
        {"uf": uf, "sinistros_demo": _base(seed, f"uf-{uf}", 180, 5200)}
        for uf in UFS
    ]
    por_rodovia = [
        {
            "rodovia": rodovia,
            "sinistros_demo": _base(seed, f"rodovia-{rodovia}", 900, 6800),
        }
        for rodovia in RODOVIAS
    ]
    # Velocidade lidera também na demonstração, espelhando o fato
    # publicado, sem fingir que o número sintético é o da PRF.
    por_infracao = []
    for indice, tipo in enumerate(TIPOS_INFRACAO):
        teto = 2_400_000 if indice == 0 else 420_000
        piso = 2_050_000 if indice == 0 else 60_000
        por_infracao.append(
            {
                "tipo": tipo,
                "infracoes_demo": _base(seed, f"infracao-{tipo}", piso, teto),
            }
        )
    # Ruído determinístico pequeno para a série não ser uma reta.
    por_mes_sinistros = [
        max(0, valor + rng.randint(-60, 60))
        for valor in por_mes_sinistros
    ]
    return {
        "rotulo": ROTULO_DEMO,
        "seed": seed,
        "por_mes_sinistros_demo": por_mes_sinistros,
        "por_uf": por_uf,
        "por_rodovia": por_rodovia,
        "por_infracao": por_infracao,
    }
