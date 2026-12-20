"""Renderiza docs/data.js (página) e report/index.html (sem JS).

Os dois saem das mesmas métricas do pipeline. Página e relatório
nunca divergem porque nenhum número é digitado à mão aqui.
"""

from __future__ import annotations

import base64
import hashlib
import html
import json
from pathlib import Path
from typing import Any

RAIZ = Path(__file__).resolve().parents[2]
METRICAS = RAIZ / "data" / "processed" / "metricas.json"


def _ler() -> dict[str, Any]:
    dados: dict[str, Any] = json.loads(METRICAS.read_text(encoding="utf-8"))
    return dados


def render_dashboard() -> Path:
    dados = _ler()
    destino = RAIZ / "docs" / "data.js"
    destino.write_text(
        "window.RODOVIDA_DADOS = "
        + json.dumps(dados, ensure_ascii=False, sort_keys=True)
        + ";\n",
        encoding="utf-8",
    )
    return destino


def _linhas(itens: list[dict[str, Any]], chaves: list[str]) -> str:
    partes = []
    for item in itens:
        celulas = "".join(
            f"<td>{html.escape(str(item.get(chave, '')))}</td>" for chave in chaves
        )
        partes.append(f"<tr>{celulas}</tr>")
    return "\n".join(partes)


CSS_RELATORIO = (
    "body{font-family:Verdana,Geneva,sans-serif;max-width:60rem;"
    "margin:2rem auto;padding:0 1rem;background:#23272e;color:#f4f1e8;"
    "line-height:1.55}"
    "table{border-collapse:collapse;width:100%}"
    "td,th{border-bottom:1px solid #4a5058;padding:.4rem;text-align:left}"
    "h1,h2{color:#ffffff}"
)


def _hash_csp(css: str) -> str:
    """Hash CSP do style: libera só este CSS exato, sem unsafe-inline."""
    digest = hashlib.sha256(css.encode("utf-8")).digest()
    return "sha256-" + base64.b64encode(digest).decode("ascii")


def render_report() -> Path:
    dados = _ler()
    fonte = dados["fonte"]
    operacao = dados["operacao"]
    fatos = dados["fatos_publicados"]
    demo = dados["demonstracao"]
    premissas = "\n".join(
        f"<li>{html.escape(p)}</li>" for p in dados["premissas"]
    )
    corpo = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src '{_hash_csp(CSS_RELATORIO)}'; img-src 'self' data:; base-uri 'none'; form-action 'none'">
<title>Relatório: Rodovida em Dados</title>
<style>{CSS_RELATORIO}</style>
</head>
<body>
<h1>Rodovida em Dados</h1>
<p>Snapshot coletado em {html.escape(fonte['coletado_em'])} de
{html.escape(fonte['nome'])}. A
<strong>{html.escape(operacao['nome'])}</strong> vai de
<strong>{html.escape(operacao['inicio_br'])}</strong> a
<strong>{html.escape(operacao['fim_br'])}</strong>
({operacao['dias_inclusivos']} dias contando o primeiro e o
último). Dezembro foi o mês com mais sinistros em
{html.escape(fatos['dezembro_anos'])}. O excesso de velocidade
liderou as infrações da temporada passada, com mais de
<strong>{html.escape(fatos['velocidade_infracoes_piso_formatado'])}</strong>
ocorrências (piso publicado, não total exato).</p>
<h2>Recortes declarados</h2>
<table><thead><tr><th>Recorte</th><th>Dimensão</th><th>Status</th></tr></thead>
<tbody>
{_linhas(dados['recortes'], ['recorte', 'dimensao', 'status'])}
</tbody></table>
<h2>Demonstração do pipeline (série sintética, não é dado da PRF)</h2>
<p>{html.escape(demo['rotulo'])}</p>
<table><thead><tr><th>Mês</th><th>Sinistros de demonstração</th></tr></thead>
<tbody>
{_linhas(demo['por_mes'], ['mes', 'sinistros_demo'])}
</tbody></table>
<h2>Premissas explícitas</h2>
<ul>
{premissas}
</ul>
<h2>Conclusão</h2>
<p>{html.escape(dados['conclusao'])}</p>
<p>Reproduza com <code>python scripts/reproduzir.py</code>. Para
ingerir o microdado aberto da PRF quando o arquivo oficial estiver
em mãos: <code>python scripts/ingerir_prf.py caminho.csv</code>.</p>
</body>
</html>
"""
    destino = RAIZ / "report" / "index.html"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(corpo, encoding="utf-8")
    return destino
