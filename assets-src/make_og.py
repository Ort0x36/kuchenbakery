"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py
Logo real em vetor, frase do que é, foto real da banoffee (Instagram @okuchenbakery) e selos verdadeiros."""
import json, pathlib
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
L = json.loads((HERE / "logo_parts.json").read_text()); LK = L["lock"]; SC = LK["sw"] / 100
LOCK = (f'<svg viewBox="-2 {LK["sy"]-3:.1f} 306 {L["wordH"]-LK["sy"]+6:.1f}" style="width:430px">'
        f'<path transform="translate({LK["sx"]} {LK["sy"]}) scale({SC:.4f})" fill="#F5A800" d="{L["simb"]}"/>'
        f'<path transform="translate(2.6 2.2)" fill="#0E0F11" d="{L["word"]}"/><path fill="#F5A800" d="{L["word"]}"/><path fill="#F5A800" d="{L["bakery"]}"/></svg>')
SIMB = f'<svg viewBox="0 0 100 {L["simbH"]}" style="width:100%;height:100%"><path fill="#F5A800" d="{L["simb"]}"/></svg>'
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Libre+Bodoni:ital,wght@0,600;1,500&family=Rethink+Sans:wght@500;700&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}} body{{width:1200px;height:630px;overflow:hidden;background:#24262B;color:#F3EADB;font-family:"Rethink Sans",sans-serif;position:relative}}
.tx{{position:absolute;left:70px;top:58px;width:600px;display:grid;gap:22px}}
h1{{font-family:"Libre Bodoni",serif;font-weight:600;font-size:46px;line-height:1.12;color:#FBF4E6}}
h1 em{{color:#F5A800;font-weight:500}}
.selos{{display:flex;gap:12px;flex-wrap:wrap}}
.selos span{{background:#F5A800;color:#1E1F23;font-weight:700;font-size:22px;padding:10px 18px;border-radius:999px}}
.selos span.l{{background:transparent;color:#F3EADB;border:2px solid #F5A800}}
.foto{{position:absolute;right:-10px;top:65px;width:500px;height:500px}}
.anel{{position:absolute;inset:-6%}}
.circ{{position:absolute;inset:11%;border-radius:50%;overflow:hidden}}
.circ img{{width:100%;height:100%;object-fit:cover;object-position:50% 55%}}
</style></head><body>
<div class="tx">{LOCK}<h1>Tortas altas, bolos em camadas e <em>cestas de café da manhã</em> por encomenda.</h1>
<div class="selos"><span>4,8 no Google · 69 avaliações</span><span class="l">Mercês, Curitiba</span></div></div>
<div class="foto"><div class="anel">{SIMB}</div><div class="circ"><img src="{IMG}/banoffee-720.jpg"></div></div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(800)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=84); b.close()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
