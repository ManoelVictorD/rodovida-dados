"""Ingestão do microdado da PRF: esquema, domínio e agregados."""
import pytest

from rodovida_dados.ingestao import ingerir_sinistros

CABECALHO = "id;data_inversa;uf;br;municipio\n"


def _arquivo(tmp_path, linhas, cabecalho=CABECALHO):
    caminho = tmp_path / "sinistros.csv"
    caminho.write_text(cabecalho + linhas, encoding="utf-8")
    return caminho


def test_ingere_e_agrega(tmp_path):
    linhas = (
        "1;2025-12-05;MG;381;Belo Horizonte\n"
        "2;2025-12-20;MG;381;Betim\n"
        "3;2025-12-31;SP;116;São Paulo\n"
        "4;2025-06-15;SP;101;Santos\n"
    )
    resumo = ingerir_sinistros(_arquivo(tmp_path, linhas))
    assert resumo["total_sinistros"] == 4
    assert resumo["por_mes"][11] == 3
    assert resumo["por_mes"][5] == 1
    assert resumo["dezembro_contra_resto"]["dezembro"] == 3
    assert resumo["por_uf"][0] == {
        "uf": "MG", "sinistros": 2, "posicao": 1,
        "participacao_pct": 50.0}
    rodovias = {r["rodovia"] for r in resumo["por_rodovia"]}
    assert rodovias == {"BR-381", "BR-116", "BR-101"}


def test_formato_brasileiro_e_virgula(tmp_path):
    caminho = tmp_path / "sinistros.csv"
    caminho.write_text(
        "data,uf,rodovia\n05/12/2025,RJ,BR-040\n",
        encoding="utf-8")
    resumo = ingerir_sinistros(caminho)
    assert resumo["por_mes"][11] == 1
    assert resumo["por_rodovia"][0]["rodovia"] == "BR-040"


def test_esquema_e_dominio_reprovam(tmp_path):
    with pytest.raises(ValueError, match="coluna obrigatória"):
        ingerir_sinistros(_arquivo(
            tmp_path, "1;2025-12-05;MG\n",
            cabecalho="id;data_inversa;uf\n"))
    with pytest.raises(ValueError, match="UF fora do domínio"):
        ingerir_sinistros(_arquivo(
            tmp_path, "1;2025-12-05;XX;381;Cidade\n"))
    with pytest.raises(ValueError, match="mês fora"):
        ingerir_sinistros(_arquivo(
            tmp_path, "1;2025-13-05;MG;381;Cidade\n"))
    with pytest.raises(ValueError, match="rodovia vazia"):
        ingerir_sinistros(_arquivo(
            tmp_path, "1;2025-12-05;MG;;Cidade\n"))
    with pytest.raises(ValueError, match="vazio"):
        ingerir_sinistros(_arquivo(tmp_path, "", cabecalho=""))
