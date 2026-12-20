"""Pipeline reproduzível: snapshot versionado para métricas publicadas.

DuckDB e Polars calculam o total da demonstração de forma
independente; divergência entre as engines reprova o build
(cross-check). Fato publicado, recorte aguardando microdado e
demonstração sintética nunca se misturam: cada bloco das métricas
carrega o próprio rótulo de origem.
"""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path
from typing import Any, cast

from .calculo import (
    MESES,
    data_de_aaaammdd,
    dezembro_contra_resto,
    dias_inclusivos,
    formatar_inteiro,
    ranking,
)
from .demo import gerar_demo
from .validate import validar_parametros, validar_recortes

RAIZ = Path(__file__).resolve().parents[2]
PARAMETROS = RAIZ / "data" / "raw" / "parametros.csv"
RECORTES = RAIZ / "data" / "raw" / "recortes.csv"
MANIFEST = RAIZ / "data" / "raw" / "manifest.json"
METRICAS = RAIZ / "data" / "processed" / "metricas.json"
DUCKDB_PATH = RAIZ / "data" / "processed" / "rodovida.duckdb"
EXPORT_CSV = RAIZ / "data" / "processed" / "agregados_demo.csv"
EXPORT_PARQUET = RAIZ / "data" / "processed" / "agregados_demo.parquet"


def ler_csv(caminho: Path | str) -> list[dict[str, str]]:
    with Path(caminho).open(encoding="utf-8", newline="") as arquivo:
        return list(csv.DictReader(arquivo, delimiter=";"))


def agregar(
    p: dict[str, int], recortes: list[dict[str, str]]
) -> dict[str, Any]:
    inicio = data_de_aaaammdd(p["operacao_inicio_aaaammdd"])
    fim = data_de_aaaammdd(p["operacao_fim_aaaammdd"])
    demo = gerar_demo(p["demo_seed"], p["demo_fator_dezembro_mil"])
    por_mes = cast(list[int], demo["por_mes_sinistros_demo"])
    dezembro = dezembro_contra_resto(por_mes)
    return {
        "operacao": {
            "nome": "Operação Rodovida 2026/2027",
            "inicio": inicio.isoformat(),
            "inicio_br": inicio.strftime("%d/%m/%Y"),
            "fim": fim.isoformat(),
            "fim_br": fim.strftime("%d/%m/%Y"),
            "dias_inclusivos": dias_inclusivos(inicio, fim),
        },
        "fatos_publicados": {
            "dezembro_mes_com_mais_sinistros_anos": p[
                "dezembro_anos_mais_sinistros"
            ],
            "dezembro_anos": "2024 e 2025",
            "velocidade_infracoes_temporada_passada_piso": p[
                "velocidade_infracoes_temporada_passada_piso"
            ],
            "velocidade_infracoes_piso_formatado": formatar_inteiro(
                p["velocidade_infracoes_temporada_passada_piso"]
            ),
            "velocidade_posicao_infracoes": p["velocidade_posicao_infracoes"],
        },
        "recortes": [
            {
                "recorte": r["recorte"],
                "dimensao": r["dimensao"],
                "status": r["status"],
                "nota": r["nota"],
            }
            for r in recortes
        ],
        "demonstracao": {
            "rotulo": demo["rotulo"],
            "seed": demo["seed"],
            "por_mes": [
                {"mes": MESES[i], "numero": i + 1, "sinistros_demo": n}
                for i, n in enumerate(por_mes)
            ],
            "dezembro_contra_resto": dezembro,
            "por_uf": ranking(
                cast(list[dict[str, object]], demo["por_uf"]),
                "sinistros_demo",
            ),
            "por_rodovia": ranking(
                cast(list[dict[str, object]], demo["por_rodovia"]),
                "sinistros_demo",
            ),
            "por_infracao": ranking(
                cast(list[dict[str, object]], demo["por_infracao"]),
                "infracoes_demo",
            ),
            "total_sinistros_demo": sum(por_mes),
        },
        "premissas": [
            "Fato publicado é só o agregado do comunicado da PRF de "
            "11/12/2026: janela da operação, dezembro como mês com "
            "mais sinistros em 2024 e 2025 e velocidade liderando as "
            "infrações com mais de 2 milhões na temporada passada.",
            "O valor de 2.000.000 é o piso publicado (mais de 2 "
            "milhões), não o total exato da temporada passada.",
            "Recorte que o comunicado não abre por UF, rodovia ou "
            "mês entra como aguardando microdado, nunca como zero.",
            "A série de demonstração é sintética, com semente fixa "
            "declarada, e exercita os recortes sem fingir ser dado "
            "da PRF. O caminho de ingestão do microdado aberto "
            "está pronto e testado em ingestao.py.",
            "Na demonstração, dezembro recebe fator 1,350 sobre a "
            "base mensal, premissa declarada no snapshot.",
        ],
        "conclusao": (
            "Dezembro é o mês do risco nas rodovias federais: foi o "
            "mês com mais sinistros em 2024 e em 2025, e a "
            "Operação Rodovida 2026/2027 cobre de 11/12/2026 a "
            "14/02/2027 justamente essa janela. Na temporada "
            "passada, o excesso de velocidade sozinho passou de 2 "
            "milhões de infrações. O que falta para decidir rota, "
            "horário e fiscalização é a abertura por UF, rodovia e "
            "mês: este projeto deixa o recorte declarado, o "
            "pipeline reproduzível e a ingestão do microdado "
            "aberto da PRF pronta, sem inventar o número que a "
            "fonte ainda não publicou. Fonte: PRF, 11/12/2026."
        ),
    }


def cross_check(demo_por_mes: list[int]) -> dict[str, Any]:
    """DuckDB vezes Polars: o total da demonstração tem que bater."""
    import duckdb
    import polars as pl

    tabela = pl.DataFrame(
        {"mes": list(range(1, 13)), "sinistros_demo": demo_por_mes}
    )
    total_polars = int(tabela.select(pl.col("sinistros_demo").sum())[0, 0])
    con = duckdb.connect(":memory:")
    con.register("demo", tabela.to_arrow())
    linha = con.execute("SELECT SUM(sinistros_demo) FROM demo").fetchone()
    con.close()
    total_duck = int(cast(tuple, linha)[0])
    if total_polars != total_duck:
        raise ValueError("divergência DuckDB x Polars no total da demonstração")
    return {"total_sinistros_demo": total_polars}


def _linhas_exportacao(metricas: dict[str, Any]) -> list[dict[str, Any]]:
    demo = metricas["demonstracao"]
    linhas: list[dict[str, Any]] = []
    for item in demo["por_mes"]:
        linhas.append(
            {"dimensao": "mes", "chave": item["mes"],
             "valor_demo": item["sinistros_demo"]}
        )
    for item in demo["por_uf"]:
        linhas.append(
            {"dimensao": "uf", "chave": item["uf"],
             "valor_demo": item["sinistros_demo"]}
        )
    for item in demo["por_rodovia"]:
        linhas.append(
            {"dimensao": "rodovia", "chave": item["rodovia"],
             "valor_demo": item["sinistros_demo"]}
        )
    for item in demo["por_infracao"]:
        linhas.append(
            {"dimensao": "tipo_infracao", "chave": item["tipo"],
             "valor_demo": item["infracoes_demo"]}
        )
    return linhas


def _exportar(metricas: dict[str, Any]) -> None:
    import polars as pl

    linhas = _linhas_exportacao(metricas)
    tabela = pl.DataFrame(
        {
            "dimensao": [linha["dimensao"] for linha in linhas],
            "chave": [linha["chave"] for linha in linhas],
            "valor_demo": [linha["valor_demo"] for linha in linhas],
            "origem": ["demonstracao_sintetica"] * len(linhas),
        }
    )
    EXPORT_CSV.parent.mkdir(parents=True, exist_ok=True)
    tabela.write_csv(EXPORT_CSV, separator=";")
    tabela.write_parquet(EXPORT_PARQUET)


def _gravar_duckdb(metricas: dict[str, Any]) -> None:
    import duckdb
    import polars as pl

    linhas = _linhas_exportacao(metricas)
    tabela = pl.DataFrame(
        {
            "dimensao": [linha["dimensao"] for linha in linhas],
            "chave": [linha["chave"] for linha in linhas],
            "valor_demo": [linha["valor_demo"] for linha in linhas],
        }
    )
    DUCKDB_PATH.parent.mkdir(parents=True, exist_ok=True)
    if DUCKDB_PATH.exists():
        DUCKDB_PATH.unlink()
    con = duckdb.connect(str(DUCKDB_PATH))
    con.register("origem", tabela.to_arrow())
    con.execute("CREATE TABLE agregados_demo AS SELECT * FROM origem")
    con.close()


def construir() -> dict[str, Any]:
    parametros = ler_csv(PARAMETROS)
    recortes = ler_csv(RECORTES)
    p = validar_parametros(parametros)
    qualidade = validar_recortes(recortes)
    metricas = agregar(p, recortes)
    por_mes = [item["sinistros_demo"] for item in metricas["demonstracao"]["por_mes"]]
    conferido = cross_check(por_mes)
    if conferido["total_sinistros_demo"] != metricas["demonstracao"][
        "total_sinistros_demo"
    ]:
        raise ValueError("cross-check divergiu das métricas")
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    metricas["qualidade"] = {
        **qualidade,
        "parametros": len(parametros),
        "parametros_com_fonte_e_data": len(parametros),
        "premissas_declaradas": sum(
            1 for linha in parametros if linha["tipo"] == "premissa"
        ),
    }
    metricas["fonte"] = {
        "nome": manifest["fonte"],
        "coletado_em": manifest["coletado_em"],
        "consultas": manifest["consultas"],
        "snapshot_sha256": hashlib.sha256(
            PARAMETROS.read_bytes() + RECORTES.read_bytes()
        ).hexdigest(),
    }
    METRICAS.parent.mkdir(parents=True, exist_ok=True)
    METRICAS.write_text(
        json.dumps(metricas, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    _exportar(metricas)
    _gravar_duckdb(metricas)
    return metricas


if __name__ == "__main__":
    resultado = construir()
    print(
        f"operacao={resultado['operacao']['inicio_br']} a "
        f"{resultado['operacao']['fim_br']} "
        f"dias={resultado['operacao']['dias_inclusivos']} "
        f"demo_total={resultado['demonstracao']['total_sinistros_demo']}"
    )
