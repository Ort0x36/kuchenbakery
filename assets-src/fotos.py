"""Prepara as fotos de site/img a partir de docs/ (Instagram @okuchenbakery e cardápios Canva do Linktree).
JPG progressivo, qualidade 84. Uso: python3 assets-src/fotos.py (dentro de site/)"""
import pathlib, numpy as np
from PIL import Image
HERE = pathlib.Path(__file__).resolve().parent; SITE = HERE.parent; D = SITE.parent / "docs"
S = pathlib.Path("/tmp/claude-1000/s/871463164829/scratchpad/kuchen-curitiba/reels")
OUT = SITE / "img"; OUT.mkdir(exist_ok=True)
def moldura(im):  # tira a moldura branca dos cards do Canva
    a = np.asarray(im.convert("L")).astype(int); h, w = a.shape; cy, cx = h//2, w//2
    def run(line, start, step):
        i = start
        while 0 < i < len(line)-1 and line[i] < 235: i += step
        while 0 < i < len(line)-1 and line[i] >= 200: i += step
        return i
    row = a[cy]; col = a[:, cx]
    l = run(row, cx, -1)+4; r = run(row, cx, 1)-4; t = run(col, cy, -1)+4; b = run(col, cy, 1)-4
    return im.crop((l, t, r, b))
def save(src, nome, larguras, box=None, ratio=None, fn=None):
    im = Image.open(src).convert("RGB")
    if fn: im = fn(im)
    if box: w, h = im.size; im = im.crop((int(box[0]*w), int(box[1]*h), int(box[2]*w), int(box[3]*h)))
    if ratio:
        w, h = im.size; tw, th = (w, int(w/ratio)) if w/h < ratio else (int(h*ratio), h)
        if th > h: th = h; tw = int(h*ratio)
        x = (w-tw)//2; y = (h-th)//2; im = im.crop((x, y, x+tw, y+th))
    for lw in larguras:
        k = im.copy(); 
        if k.width > lw: k = k.resize((lw, round(lw*k.height/k.width)), Image.LANCZOS)
        p = OUT / f"{nome}-{lw}.jpg"; k.save(p, "JPEG", quality=84, progressive=True, optimize=True)
        print(p.name, k.size, p.stat().st_size//1024, "KB")
ig = D / "ig"; fo = D / "fontes"
save(ig/"06-hd.jpg", "banoffee", [1200, 720], box=(0, .04, 1, .98))
save(S/"reel-DgYK7TNKgaf.jpg", "trio", [720, 480], box=(0, .14, 1, .80))
save(S/"reel-DgKp6noBox2.jpg", "suflair", [720, 480], box=(0, .08, 1, .78))
save(S/"reel-DgiPliJhkcC.jpg", "banoffee-garfo", [720, 480], box=(0, .18, 1, .82))
save(ig/"08-hd.jpg", "marta-rocha", [1000, 600], box=(0, .25, 1, 1))
save(ig/"09-hd.jpg", "bolo-rolo", [1000, 600], box=(0, .22, 1, .95))
save(ig/"04-hd.jpg", "cuque-uva", [1000, 600], box=(0, .18, 1, .98))
save(ig/"07-hd.jpg", "cesta-laco", [900, 560])
save(ig/"10-hd.jpg", "cesta-azul", [900, 560], box=(.05, .02, .95, .98))
save(ig/"12-hd.jpg", "cesta-xadrez", [900, 560], box=(.02, .03, .98, .97))
save(fo/"cesta-canva.webp", "cesta-coracoes", [640, 480])
save(fo/"cesta-balao.webp", "cesta-balao", [600, 480])
save(fo/"charlotte.webp", "bolo-frutas", [720, 480], box=(84/800, 70/800, 676/800, 662/800))
save(fo/"naked-margaridas.webp", "margaridas", [720, 480], box=(84/800, 70/800, 676/800, 662/800))
save(fo/"bolo-coco.webp", "bolo-coco", [720, 480], box=(84/800, 70/800, 676/800, 662/800))
save(fo/"guirlanda.webp", "guirlanda", [600, 480])
save(fo/"croissants.jpg", "croissants", [1200, 720], box=(0, .1, 1, .9))
save(fo/"vitrine.webp", "vitrine", [900, 560], box=(0, .05, 1, .95))
