"""Traça o logo real da Kuchen em vetor (potrace) e grava logo_parts.json.
Fontes: docs/fontes/simbolo-dourado.png (símbolo do trigo, do cardápio Canva deles)
        docs/logo-linktree.jpg (avatar do Linktree, 1345 px: letras kucheN e bakery).
Uso: python3 assets-src/logo_tracar.py (dentro de site/)"""
import json, pathlib, numpy as np, potrace
from PIL import Image
HERE = pathlib.Path(__file__).resolve().parent; DOCS = HERE.parent.parent / "docs"

def trace(mask, scale, ox=0, oy=0):
    bm = potrace.Bitmap(~mask)  # pypotrace: passar a máscara invertida
    path = bm.trace(turdsize=20, alphamax=1.0, opticurve=True, opttolerance=0.9)
    def f(v): return ("%.1f" % v).rstrip('0').rstrip('.')
    out = []
    for c in path:
        st = c.start_point; s = f"M{f(st.x*scale+ox)} {f(st.y*scale+oy)}"
        for seg in c.segments:
            if seg.is_corner:
                s += f"L{f(seg.c.x*scale+ox)} {f(seg.c.y*scale+oy)}L{f(seg.end_point.x*scale+ox)} {f(seg.end_point.y*scale+oy)}"
            else:
                s += f"C{f(seg.c1.x*scale+ox)} {f(seg.c1.y*scale+oy)} {f(seg.c2.x*scale+ox)} {f(seg.c2.y*scale+oy)} {f(seg.end_point.x*scale+ox)} {f(seg.end_point.y*scale+oy)}"
        out.append(s + "Z")
    return "".join(out)

def gold(a):  # dourado: R alto, B baixo
    r, g, b = a[..., 0].astype(int), a[..., 1].astype(int), a[..., 2].astype(int)
    return (r > 140) & (r - b > 80)

# símbolo: recorte justo, 2x
im = Image.open(DOCS / "fontes/simbolo-dourado.png").convert("RGB")
a = np.array(im); m = gold(a); ys, xs = np.where(m)
box = (xs.min()-4, ys.min()-4, xs.max()+5, ys.max()+5)
im = im.crop(box); im = im.resize((640, round(640*im.height/im.width)), Image.LANCZOS)
m = gold(np.array(im))
W = im.width; k = 100.0 / W
simb = trace(m, k); simbH = im.height * k

# letras: logo do Linktree, só a faixa abaixo do símbolo, 2x
lo = Image.open(DOCS / "logo-linktree.jpg").convert("RGB")
a = np.array(lo); m = gold(a)
simbmask = np.zeros_like(m); simbmask[:680, 455:865] = m[:680, 455:865]
b_ = a.copy(); b_[:680, 455:865] = 0; lo = Image.fromarray(b_)   # tira o símbolo (fica com kucheN + bakery)
m = gold(b_)
ys, xs = np.where(m)
box = (max(0, xs.min()-4), ys.min()-4, min(lo.width, xs.max()+5), ys.max()+5)
lo2 = lo.crop(box); lo2 = lo2.resize((lo2.width*2, lo2.height*2), Image.LANCZOS)
m2 = gold(np.array(lo2))
# separa "bakery" (linhas de baixo) de "kucheN"
rows = m2.any(axis=1); cut = None
yy = np.where(rows)[0]
gaps = [(yy[i], yy[i+1]) for i in range(len(yy)-1) if yy[i+1]-yy[i] > 20]
cut = gaps[-1][0] + (gaps[-1][1]-gaps[-1][0])//2 if gaps else lo2.height
kW = lo2.width; kk = 300.0 / kW
mk = m2.copy(); mk[cut:, :] = False
mb = m2.copy(); mb[:cut, :] = False
word = trace(mk, kk); bak = trace(mb, kk)
H = lo2.height * kk
# posição do símbolo no logo original (para o lockup completo)
sym_box_orig = None
ys, xs = np.where(simbmask)
sx0, sx1, sy0, sy1 = xs.min(), xs.max(), ys.min(), ys.max()
s = 300.0 / (box[2]-box[0])   # escala do original para o sistema do word
lock = {"sx": (sx0-box[0])*s, "sy": (sy0-box[1])*s, "sw": (sx1-sx0)*s, "sh": (sy1-sy0)*s}
json.dump({"simb": simb, "simbH": round(simbH, 1), "word": word, "bakery": bak, "wordH": round(H, 1),
           "cut": round(cut*kk, 1), "lock": {k2: round(v, 1) for k2, v in lock.items()}},
          open(HERE / "logo_parts.json", "w"))
print("simb", len(simb), "word", len(word), "bak", len(bak), "H", round(H, 1), "cut", round(cut*kk, 1), lock)
