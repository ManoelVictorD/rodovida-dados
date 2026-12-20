"""Validação do snapshot: dado ruim reprova, nunca some.

Regras: parâmetro obrigatório presente uma única vez, valor inteiro
positivo, fonte e data da fonte preenchidas em toda linha, janela
da operação coerente e recorte com status conhecido e nota
auditável. Recorte aguardando microdado é ausência declarada,
nunca zero inventado.
"""

from __future__ import annotations

from datetime import date

from .calculo import data_de_aaaammdd

OBRIGATORIOS = {
    "operacao_inicio_aaaammdd",
    "operacao_fim_aaaammdd",
    "dezembro_anos_mais_sinistros",
    "velocidade_infracoes_temporada_passada_piso",
    "velocidade_posicao_infracoes",
    "demo_seed",
    "demo_fator_dezembro_mil",
}
STATUS_RECORTE = {
    "publicado_agregado",
    "publicado_qualitativo",
    "aguardando_microdado_prf",
}
TIPOS = {"publicado", "premissa"}


def _inteiro(valor: str, campo: str) -> int:
    try:
        return int((valor or "").strip())
    except ValueError as exc:
        raise ValueError(f"{campo}: valor não inteiro {valor!r}") from exc


def validar_parametros(linhas: list[dict[str, str]]) -> dict[str, int]:
    """Valida parâmetros e devolve o mapa chave para inteiro."""
    if not linhas:
        raise ValueError("snapshot de parâmetros vazio")
    valores: dict[str, int] = {}
    for linha in linhas:
        chave = (linha.get("chave") or "").strip()
        if not chave:
            raise ValueError("parâmetro sem chave")
        if chave in valores:
            raise ValueError(f"parâmetro duplicado no snapshot: {chave}")
        valor = _inteiro(linha.get("valor", ""), chave)
        if valor <= 0:
            raise ValueError(f"{chave}: valor precisa ser positivo")
        if not (linha.get("fonte") or "").strip():
            raise ValueError(f"{chave}: fonte vazia, premissa escondida não entra")
        try:
            date.fromisoformat((linha.get("data_fonte") or "").strip())
        except ValueError as exc:
            raise ValueError(f"{chave}: data da fonte inválida") from exc
        if (linha.get("tipo") or "").strip() not in TIPOS:
            raise ValueError(f"{chave}: tipo desconhecido {linha.get('tipo')!r}")
        if len((linha.get("nota") or "").strip()) < 20:
            raise ValueError(f"{chave}: nota curta demais para auditar")
        valores[chave] = valor
    faltando = OBRIGATORIOS - set(valores)
    if faltando:
        raise ValueError(f"parâmetros obrigatórios ausentes: {sorted(faltando)}")
    inicio = data_de_aaaammdd(valores["operacao_inicio_aaaammdd"])
    fim = data_de_aaaammdd(valores["operacao_fim_aaaammdd"])
    if fim <= inicio:
        raise ValueError("janela da operação precisa terminar depois de começar")
    if valores["velocidade_posicao_infracoes"] != 1:
        raise ValueError("velocidade lidera as infrações: posição publicada é 1")
    if valores["demo_fator_dezembro_mil"] <= 1000:
        raise ValueError("fator de dezembro da demonstração precisa passar de 1,000")
    return valores


def validar_recortes(linhas: list[dict[str, str]]) -> dict[str, int]:
    """Valida recortes; aguardando microdado é ausência declarada."""
    if not linhas:
        raise ValueError("snapshot de recortes vazio")
    vistos: set[str] = set()
    aguardando = 0
    publicados = 0
    for linha in linhas:
        recorte = (linha.get("recorte") or "").strip()
        if not recorte:
            raise ValueError("recorte sem nome")
        if recorte in vistos:
            raise ValueError(f"recorte duplicado no snapshot: {recorte}")
        vistos.add(recorte)
        status = (linha.get("status") or "").strip()
        if status not in STATUS_RECORTE:
            raise ValueError(f"{recorte}: status desconhecido {status!r}")
        if status == "aguardando_microdado_prf":
            aguardando += 1
        else:
            publicados += 1
        if not (linha.get("dimensao") or "").strip():
            raise ValueError(f"{recorte}: dimensão vazia")
        if len((linha.get("nota") or "").strip()) < 40:
            raise ValueError(f"{recorte}: nota curta demais para auditar")
    return {
        "total_recortes": len(linhas),
        "recortes_publicados": publicados,
        "recortes_aguardando_microdado": aguardando,
    }
