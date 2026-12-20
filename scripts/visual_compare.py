#!/usr/bin/env python3
"""Compara PNGs (stdlib): decodifica 8-bit RGB/RGBA nao-interlacado e
reprova se a fracao de pixels diferentes passar do teto."""
import struct, sys, zlib
def ler_png(caminho):
    dados = open(caminho, "rb").read()
    assert dados[:8] == b"\x89PNG\r\n\x1a\n", "nao e PNG"
    pos, idat, w, h, bit, cor = 8, b"", 0, 0, 0, 0
    while pos < len(dados):
        tam = struct.unpack(">I", dados[pos:pos+4])[0]
        tipo = dados[pos+4:pos+8]; corpo = dados[pos+8:pos+8+tam]
        if tipo == b"IHDR":
            w, h, bit, cor = struct.unpack(">IIBB", corpo[:10])
        elif tipo == b"IDAT":
            idat += corpo
        pos += 12 + tam
    assert bit == 8 and cor in (2, 6), f"PNG nao suportado bit={bit} cor={cor}"
    canais = 3 if cor == 2 else 4
    bruto = zlib.decompress(idat)
    stride = w * canais
    pixels = bytearray(w * h * canais)
    anterior = bytearray(stride)
    p = 0
    for y in range(h):
        filtro = bruto[p]; p += 1
        linha = bytearray(bruto[p:p+stride]); p += stride
        for x in range(stride):
            a = linha[x-canais] if x >= canais else 0
            b = anterior[x]
            c = anterior[x-canais] if x >= canais else 0
            if filtro == 1: linha[x] = (linha[x] + a) & 255
            elif filtro == 2: linha[x] = (linha[x] + b) & 255
            elif filtro == 3: linha[x] = (linha[x] + (a + b) // 2) & 255
            elif filtro == 4:
                pa, pb, pc = abs(b-c), abs(a-c), abs(a+b-2*c)
                pred = a if (pa <= pb and pa <= pc) else (b if pb <= pc else c)
                linha[x] = (linha[x] + pred) & 255
        pixels[y*stride:(y+1)*stride] = linha
        anterior = linha
    return w, h, canais, pixels
def main():
    teto = float(sys.argv[3]) if len(sys.argv) > 3 else 0.02
    w1, h1, c1, p1 = ler_png(sys.argv[1])
    w2, h2, c2, p2 = ler_png(sys.argv[2])
    if (w1, h1) != (w2, h2):
        print(f"dimensoes diferem {w1}x{h1} != {w2}x{h2}"); return 1
    dif = 0
    for i in range(w1 * h1):
        a = p1[i*c1:i*c1+3]; b = p2[i*c2:i*c2+3]
        if max(abs(a[j]-b[j]) for j in range(3)) > 24:
            dif += 1
    ratio = dif / (w1 * h1)
    print(f"diff {ratio*100:.3f}% (teto {teto*100:.1f}%) {w1}x{h1}")
    return 1 if ratio > teto else 0
if __name__ == "__main__":
    sys.exit(main())
