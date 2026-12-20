"""Regressões ESP-12 (19/12): Semgrep presente, CSP sem unsafe-inline,
todo checkout com persist-credentials: false (A34)."""
import base64
import hashlib
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
WORKFLOWS = sorted((RAIZ / ".github" / "workflows").glob("*.yml"))


def test_todo_checkout_sem_persistir_credencial():
    total = 0
    for caminho in WORKFLOWS:
        linhas = caminho.read_text("utf-8").splitlines()
        for i, linha in enumerate(linhas):
            if "uses:" in linha and "actions/checkout@" in linha:
                total += 1
                bloco = "\n".join(linhas[i:i + 6])
                assert "persist-credentials: false" in bloco, (
                    caminho.name, i + 1)
    assert total >= 17, total


def test_semgrep_e_codeql_reais_no_ci():
    ci = (RAIZ / ".github" / "workflows" / "ci.yml").read_text("utf-8")
    assert "semgrep scan" in ci and "--severity ERROR" in ci
    assert "pipx install semgrep==" in ci  # versão fixada, nunca flutuante
    assert "codeql-action/init@" in ci and "security-extended" in ci


def test_relatorio_csp_sem_unsafe_inline_e_hash_confere():
    relatorio = (RAIZ / "report" / "index.html").read_text("utf-8")
    assert "unsafe-inline" not in relatorio
    assert "unsafe-eval" not in relatorio
    estilo = re.search(r"<style>(.*?)</style>", relatorio, re.S).group(1)
    esperado = "sha256-" + base64.b64encode(
        hashlib.sha256(estilo.encode("utf-8")).digest()).decode("ascii")
    assert f"style-src '{esperado}'" in relatorio
