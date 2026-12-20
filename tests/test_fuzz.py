"""Fuzz e propriedades: cálculo e gerador nunca quebram nem inventam."""
import random
import string

import pytest

from rodovida_dados.calculo import dezembro_contra_resto, formatar_inteiro
from rodovida_dados.demo import gerar_demo
from rodovida_dados.validate import validar_parametros


def test_propriedade_dezembro_limitado():
    rng = random.Random(20261220)
    for _ in range(300):
        serie = [rng.randint(0, 9000) for _ in range(12)]
        if sum(serie) == 0:
            continue
        resultado = dezembro_contra_resto(serie)
        assert resultado["total"] == sum(serie)
        assert 0 <= resultado["participacao_dezembro_pct"] <= 100


def test_propriedade_demo_deterministica():
    primeira = gerar_demo(20261220, 1350)
    segunda = gerar_demo(20261220, 1350)
    assert primeira == segunda
    outra = gerar_demo(42, 1350)
    assert outra["por_mes_sinistros_demo"] != \
        primeira["por_mes_sinistros_demo"]


def test_propriedade_formatar_inteiro_roundtrip():
    rng = random.Random(11)
    for _ in range(200):
        valor = rng.randint(0, 99999999)
        assert int(formatar_inteiro(valor).replace(".", "")) == valor


def test_fuzz_validador_rejeita_lixo():
    rng = random.Random(13)
    for _ in range(100):
        lixo = "".join(rng.choices(string.printable, k=20))
        linhas = [{"chave": lixo, "valor": lixo, "fonte": lixo,
                   "data_fonte": lixo, "tipo": lixo, "nota": lixo}]
        with pytest.raises(ValueError):
            validar_parametros(linhas)
