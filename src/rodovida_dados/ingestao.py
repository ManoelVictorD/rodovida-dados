"""Ingestão do microdado aberto da PRF, pronta e testada.

O arquivo oficial de sinistros da PRF (dados abertos, base
datatran) traz uma linha por sinistro, com colunas como
``data_inversa``, ``uf`` e ``br``. Este módulo lê esse arquivo,
valida o esquema, reprova linha fora do domínio e devolve os
mesmos agregados da demonstração: por UF, por rodovia, por mês e
dezembro contra o resto do ano. Sem o arquivo oficial em mãos, o
projeto publica só o agregado do comunicado e a demonstração
rotulada; com o arquivo, ``scripts/ingerir_prf.py`` troca a fonte
sem mudar o resto do pipeline.
"""

from __future__ import annotations

import csv
from pathlib import Path
from typing import Any

from .calculo import dezembro_contra_resto, ranking
from .demo import UFS

ALIASES = {
    "data": ("data_inversa", "data", "data_sinistro"),
    "uf": ("uf",),
    "br": ("br", "rodovia"),
}
MAX_LINHAS = 5_000_000


def _detectar_delimitador(primeira_linha: str) -> str:
    return ";" if primeira_linha.count(";") >= primeira_linha.count(",") else ","


def _coluna(cabecalho: list[str], campo: str) -> str:
    normalizado = {c.strip().lower(): c for c in cabecalho}
    for alias in ALIASES[campo]:
        if alias in normalizado:
            return normalizado[alias]
    raise ValueError(
        f"microdado sem coluna obrigatória {campo} "
        f"(aliases aceitos: {', '.join(ALIASES[campo])})"
    )


def _mes_da_data(valor: str) -> int:
    texto = (valor or "").strip()
    partes = texto.replace("/", "-").split("-")
    if len(partes) != 3:
        raise ValueError(f"data do microdado inválida: {valor!r}")
    # Formatos aceitos: AAAA-MM-DD e DD/MM/AAAA.
    mes = int(partes[1])
    if not 1 <= mes <= 12:
        raise ValueError(f"mês fora de 1 a 12 no microdado: {valor!r}")
    return mes


def ingerir_sinistros(caminho: Path | str) -> dict[str, Any]:
    """Lê o microdado da PRF e devolve agregados validados."""
    caminho = Path(caminho)
    with caminho.open(encoding="utf-8-sig", newline="") as arquivo:
        primeira = arquivo.readline()
        if not primeira.strip():
            raise ValueError("microdado vazio")
        arquivo.seek(0)
        leitor = csv.DictReader(
            arquivo, delimiter=_detectar_delimitador(primeira)
        )
        if not leitor.fieldnames:
            raise ValueError("microdado sem cabeçalho")
        col_data = _coluna(list(leitor.fieldnames), "data")
        col_uf = _coluna(list(leitor.fieldnames), "uf")
        col_br = _coluna(list(leitor.fieldnames), "br")
        por_mes = [0] * 12
        por_uf: dict[str, int] = {}
        por_rodovia: dict[str, int] = {}
        total = 0
        for linha in leitor:
            total += 1
            if total > MAX_LINHAS:
                raise ValueError("microdado acima do limite de linhas aceito")
            uf = (linha.get(col_uf) or "").strip().upper()
            if uf not in UFS:
                raise ValueError(f"UF fora do domínio no microdado: {uf!r}")
            br = (linha.get(col_br) or "").strip()
            if not br:
                raise ValueError("rodovia vazia no microdado")
            rodovia = br if br.upper().startswith("BR") else f"BR-{br}"
            por_mes[_mes_da_data(linha.get(col_data) or "") - 1] += 1
            por_uf[uf] = por_uf.get(uf, 0) + 1
            por_rodovia[rodovia] = por_rodovia.get(rodovia, 0) + 1
    if total == 0:
        raise ValueError("microdado sem nenhuma linha de sinistro")
    return {
        "fonte": "microdado aberto da PRF ingerido localmente",
        "total_sinistros": total,
        "por_mes": por_mes,
        "dezembro_contra_resto": dezembro_contra_resto(por_mes),
        "por_uf": ranking(
            [{"uf": uf, "sinistros": n} for uf, n in por_uf.items()],
            "sinistros",
        ),
        "por_rodovia": ranking(
            [
                {"rodovia": br, "sinistros": n}
                for br, n in por_rodovia.items()
            ],
            "sinistros",
        ),
    }
