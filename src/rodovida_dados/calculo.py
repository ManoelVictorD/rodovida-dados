"""Cálculos da análise: participação, ranking e dezembro contra o resto.

Nenhum número publicado nasce de constante escondida: os fatos vêm
do snapshot versionado e a demonstração vem do gerador com semente
declarada. Percentual sempre em Decimal com duas casas.
"""

from __future__ import annotations

from datetime import date
from decimal import ROUND_HALF_UP, Decimal

MESES = [
    "janeiro", "fevereiro", "março", "abril", "maio", "junho",
    "julho", "agosto", "setembro", "outubro", "novembro", "dezembro",
]


def formatar_inteiro(valor: int) -> str:
    """Formata inteiro em pt-BR: 2000000 vira 2.000.000."""
    sinal = "-" if valor < 0 else ""
    return sinal + f"{abs(valor):,}".replace(",", ".")


def participacao_pct(parte: int, total: int) -> float:
    """Participação percentual com duas casas, calculada em Decimal."""
    if total <= 0:
        raise ValueError("total precisa ser positivo")
    if parte < 0:
        raise ValueError("parte não pode ser negativa")
    pct = (Decimal(parte) * Decimal(100) / Decimal(total)).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )
    return float(pct)


def dias_inclusivos(inicio: date, fim: date) -> int:
    """Dias da janela contando o primeiro e o último dia."""
    if fim < inicio:
        raise ValueError("fim da janela antes do início")
    return (fim - inicio).days + 1


def data_de_aaaammdd(valor: int) -> date:
    """Converte 20261211 para date(2026, 12, 11), validando a data."""
    texto = str(valor)
    if len(texto) != 8 or not texto.isdigit():
        raise ValueError(f"data AAAAMMDD inválida: {valor!r}")
    return date(int(texto[0:4]), int(texto[4:6]), int(texto[6:8]))


def dezembro_contra_resto(por_mes: list[int]) -> dict[str, object]:
    """Compara dezembro com a média dos outros 11 meses da série.

    Recebe a série mensal de 12 valores (janeiro a dezembro) e
    devolve dezembro, a média do resto, a razão e a participação
    de dezembro no total. Série incompleta reprova.
    """
    if len(por_mes) != 12:
        raise ValueError("série mensal precisa ter 12 meses")
    if any(v < 0 for v in por_mes):
        raise ValueError("série mensal não aceita valor negativo")
    dezembro = por_mes[11]
    resto = por_mes[:11]
    total = sum(por_mes)
    media_resto = (Decimal(sum(resto)) / Decimal(11)).quantize(
        Decimal("0.1"), rounding=ROUND_HALF_UP
    )
    razao = (
        (Decimal(dezembro) / media_resto).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )
        if media_resto > 0
        else Decimal("0")
    )
    return {
        "dezembro": dezembro,
        "media_resto": float(media_resto),
        "razao_dezembro_media_resto": float(razao),
        "participacao_dezembro_pct": participacao_pct(dezembro, total)
        if total > 0
        else 0.0,
        "total": total,
        "dezembro_eh_o_maior": dezembro == max(por_mes),
    }


def ranking(itens: list[dict[str, object]], chave_valor: str) -> list[dict[str, object]]:
    """Ordena do maior para o menor e anota posição e participação."""
    total = sum(int(str(item[chave_valor])) for item in itens)
    ordenados = sorted(
        itens, key=lambda item: int(str(item[chave_valor])), reverse=True
    )
    saida: list[dict[str, object]] = []
    for posicao, item in enumerate(ordenados, start=1):
        valor = int(str(item[chave_valor]))
        saida.append(
            {
                **item,
                "posicao": posicao,
                "participacao_pct": participacao_pct(valor, total)
                if total > 0
                else 0.0,
            }
        )
    return saida
