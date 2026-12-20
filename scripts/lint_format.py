#!/usr/bin/env python3
"""Lint/format Python (ESP-17): sintaxe (compile), espaco no fim,
quebra final e tab de indentacao em src/scripts/tests. Reprova."""
import pathlib, sys
raiz = pathlib.Path(__file__).resolve().parent.parent
erros = []
for base in ("src", "scripts", "tests"):
    for p in sorted((raiz / base).rglob("*.py")):
        texto = p.read_text(encoding="utf-8")
        try:
            compile(texto, str(p), "exec")
        except SyntaxError as e:
            erros.append(f"sintaxe {p}: {e}")
        for i, linha in enumerate(texto.splitlines(), 1):
            if linha != linha.rstrip():
                erros.append(f"espaco no fim {p}:{i}")
            if linha.startswith("\t"):
                erros.append(f"tab de indentacao {p}:{i}")
        if texto and not texto.endswith("\n"):
            erros.append(f"sem quebra final {p}")
if erros:
    print("\n".join(erros[:50])); sys.exit(1)
print("lint/format Python ok")
