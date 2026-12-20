"""Pipeline: métricas, cross-check, exportações e honestidade."""
import json
from pathlib import Path

from rodovida_dados.build import (
    EXPORT_CSV,
    EXPORT_PARQUET,
    METRICAS,
    PARAMETROS,
    RECORTES,
    agregar,
    construir,
    cross_check,
    ler_csv,
)
from rodovida_dados.validate import validar_parametros

RAIZ = Path(__file__).resolve().parents[1]


def test_agregar_fatos_publicados():
    p = validar_parametros(ler_csv(PARAMETROS))
    m = agregar(p, ler_csv(RECORTES))
    assert m["operacao"]["dias_inclusivos"] == 66
    assert m["operacao"]["inicio_br"] == "11/12/2026"
    assert m["operacao"]["fim_br"] == "14/02/2027"
    fatos = m["fatos_publicados"]
    assert fatos["velocidade_infracoes_piso_formatado"] == "2.000.000"
    assert fatos["dezembro_anos"] == "2024 e 2025"


def test_demonstracao_rotulada_e_dezembro_lidera():
    p = validar_parametros(ler_csv(PARAMETROS))
    m = agregar(p, ler_csv(RECORTES))
    demo = m["demonstracao"]
    assert "Não é dado da PRF" in demo["rotulo"]
    assert demo["dezembro_contra_resto"]["dezembro_eh_o_maior"] is True
    assert demo["por_infracao"][0]["tipo"] == "Excesso de velocidade"
    assert len(demo["por_uf"]) == 27
    assert len(demo["por_mes"]) == 12
    assert demo["total_sinistros_demo"] == sum(
        i["sinistros_demo"] for i in demo["por_mes"])


def test_recortes_aguardando_sem_zero_inventado():
    p = validar_parametros(ler_csv(PARAMETROS))
    m = agregar(p, ler_csv(RECORTES))
    aguardando = [r for r in m["recortes"]
                  if r["status"] == "aguardando_microdado_prf"]
    assert len(aguardando) == 3
    for recorte in aguardando:
        assert "valor" not in recorte


def test_construir_grava_metricas_e_exportacoes():
    m = construir()
    gravado = json.loads(METRICAS.read_text(encoding="utf-8"))
    assert gravado["operacao"] == m["operacao"]
    assert gravado["fonte"]["snapshot_sha256"]
    assert EXPORT_CSV.exists() and EXPORT_PARQUET.exists()
    texto_csv = EXPORT_CSV.read_text(encoding="utf-8")
    assert "demonstracao_sintetica" in texto_csv
    assert "origem" in texto_csv.splitlines()[0]


def test_cross_check_duckdb_polars():
    resultado = cross_check([100] * 12)
    assert resultado["total_sinistros_demo"] == 1200
