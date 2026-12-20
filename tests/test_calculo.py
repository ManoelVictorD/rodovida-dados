"""Cálculo: janela, dezembro contra o resto, ranking e formato."""
from datetime import date

import pytest

from rodovida_dados.calculo import (
    data_de_aaaammdd,
    dezembro_contra_resto,
    dias_inclusivos,
    formatar_inteiro,
    participacao_pct,
    ranking,
)


def test_janela_da_operacao_tem_66_dias():
    inicio = data_de_aaaammdd(20261211)
    fim = data_de_aaaammdd(20270214)
    assert inicio == date(2026, 12, 11)
    assert fim == date(2027, 2, 14)
    assert dias_inclusivos(inicio, fim) == 66


def test_data_invalida_reprova():
    with pytest.raises(ValueError):
        data_de_aaaammdd(20261340)
    with pytest.raises(ValueError):
        data_de_aaaammdd(123)
    with pytest.raises(ValueError):
        dias_inclusivos(date(2027, 2, 14), date(2026, 12, 11))


def test_dezembro_contra_resto():
    serie = [100] * 11 + [220]
    resultado = dezembro_contra_resto(serie)
    assert resultado["dezembro"] == 220
    assert resultado["media_resto"] == 100.0
    assert resultado["razao_dezembro_media_resto"] == 2.2
    assert resultado["total"] == 1320
    assert resultado["dezembro_eh_o_maior"] is True
    assert resultado["participacao_dezembro_pct"] == 16.67


def test_serie_incompleta_ou_negativa_reprova():
    with pytest.raises(ValueError):
        dezembro_contra_resto([100] * 11)
    with pytest.raises(ValueError):
        dezembro_contra_resto([100] * 11 + [-1])


def test_ranking_ordena_e_anota_participacao():
    itens = [{"uf": "SP", "n": 50}, {"uf": "MG", "n": 30},
             {"uf": "RJ", "n": 20}]
    saida = ranking(itens, "n")
    assert [i["uf"] for i in saida] == ["SP", "MG", "RJ"]
    assert saida[0]["posicao"] == 1
    assert saida[0]["participacao_pct"] == 50.0


def test_formatar_inteiro_e_participacao():
    assert formatar_inteiro(2000000) == "2.000.000"
    assert formatar_inteiro(-1234) == "-1.234"
    assert participacao_pct(1, 4) == 25.0
    with pytest.raises(ValueError):
        participacao_pct(1, 0)
