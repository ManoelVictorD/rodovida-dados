"""Validação: snapshot bom passa, dado ruim reprova com motivo."""
import copy

import pytest

from rodovida_dados.build import PARAMETROS, RECORTES, ler_csv
from rodovida_dados.validate import validar_parametros, validar_recortes


def _parametros():
    return ler_csv(PARAMETROS)


def _recortes():
    return ler_csv(RECORTES)


def test_snapshot_real_valido():
    p = validar_parametros(_parametros())
    assert p["velocidade_infracoes_temporada_passada_piso"] == 2000000
    r = validar_recortes(_recortes())
    assert r["total_recortes"] == 7
    assert r["recortes_aguardando_microdado"] == 3
    assert r["recortes_publicados"] == 4


def test_duplicata_reprova():
    linhas = _parametros()
    linhas.append(copy.deepcopy(linhas[0]))
    with pytest.raises(ValueError, match="duplicado"):
        validar_parametros(linhas)


def test_sem_fonte_ou_data_invalida_reprova():
    linhas = _parametros()
    linhas[0]["fonte"] = ""
    with pytest.raises(ValueError, match="fonte vazia"):
        validar_parametros(linhas)
    linhas = _parametros()
    linhas[0]["data_fonte"] = "11/12/2026"
    with pytest.raises(ValueError, match="data da fonte"):
        validar_parametros(linhas)


def test_obrigatorio_ausente_e_valor_ruim_reprovam():
    linhas = [l for l in _parametros() if l["chave"] != "demo_seed"]
    with pytest.raises(ValueError, match="ausentes"):
        validar_parametros(linhas)
    linhas = _parametros()
    linhas[0]["valor"] = "abc"
    with pytest.raises(ValueError, match="não inteiro"):
        validar_parametros(linhas)
    linhas = _parametros()
    linhas[0]["valor"] = "0"
    with pytest.raises(ValueError, match="positivo"):
        validar_parametros(linhas)


def test_janela_invertida_e_posicao_errada_reprovam():
    linhas = _parametros()
    for linha in linhas:
        if linha["chave"] == "operacao_fim_aaaammdd":
            linha["valor"] = "20261201"
    with pytest.raises(ValueError, match="janela"):
        validar_parametros(linhas)
    linhas = _parametros()
    for linha in linhas:
        if linha["chave"] == "velocidade_posicao_infracoes":
            linha["valor"] = "2"
    with pytest.raises(ValueError, match="posição"):
        validar_parametros(linhas)


def test_recorte_status_desconhecido_e_nota_curta_reprovam():
    linhas = _recortes()
    linhas[0]["status"] = "inventado"
    with pytest.raises(ValueError, match="status desconhecido"):
        validar_recortes(linhas)
    linhas = _recortes()
    linhas[0]["nota"] = "curta"
    with pytest.raises(ValueError, match="nota curta"):
        validar_recortes(linhas)
    with pytest.raises(ValueError, match="vazio"):
        validar_recortes([])
    with pytest.raises(ValueError, match="vazio"):
        validar_parametros([])
