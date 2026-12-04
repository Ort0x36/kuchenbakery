"""Gera ../index.html, favicon.svg, robots.txt e sitemap.xml a partir de index.src.html.
Uso: python3 assets-src/build.py   (rodar dentro de <projeto>/site)
O _ferramentas/publicar.py troca SITE sozinho pelo domínio real da Vercel."""
import json, pathlib
HERE = pathlib.Path(__file__).resolve().parent; SITE_DIR = HERE.parent
SITE = "https://kuchenbakery.vercel.app/"
OG_VER = 1
PREVIEW = True   # noindex enquanto for prévia

# Logo real da Kuchen em vetor: símbolo do trigo e letras "kucheN bakery" traçados com potrace
# a partir do cardápio Canva e do avatar do Linktree deles (assets-src/logo_tracar.py -> logo_parts.json).
L = json.loads((HERE / "logo_parts.json").read_text())
LK = L["lock"]; SC = LK["sw"] / 100.0; SH = L["simbH"]; CUT = L["cut"]
# os <path> ficam uma vez só em <defs> e o resto usa <use> (QUALIDADE: logo repetido incha o HTML)
SPRITE = ('<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>'
          f'<path id="k-simb" d="{L["simb"]}"/>'
          f'<path id="k-word" d="{L["word"]}"/>'
          f'<path id="k-bak" d="{L["bakery"]}"/>'
          '</defs></svg>')
# logo completo (símbolo em cima, kucheN, bakery), com a sombra preta das letras como no original
LOCK = (f'<svg class="lock" viewBox="-2 {LK["sy"]-3:.1f} 306 {L["wordH"]-LK["sy"]+6:.1f}" role="img" aria-label="Kuchen bakery">'
        f'<use href="#k-simb" transform="translate({LK["sx"]} {LK["sy"]}) scale({SC:.4f})" style="fill:var(--lg-simb,var(--ouro))"/>'
        f'<use href="#k-word" transform="translate(2.6 2.2)" style="fill:var(--lg-sombra,#0E0F11)"/>'
        f'<use href="#k-word" style="fill:var(--lg-cor,var(--ouro))"/>'
        f'<use href="#k-bak" style="fill:var(--lg-cor,var(--ouro))"/></svg>')
# versão do topo: símbolo ao lado de kucheN (sem o "bakery", que ficaria ilegível pequeno)
HW = 300 + 8 + 100 * (CUT / SH) * 1.0
HLOCK = (f'<svg class="hlock" viewBox="0 -2 {HW + 4:.1f} {CUT + 4:.1f}" aria-hidden="true">'
         f'<use href="#k-simb" transform="scale({CUT / SH:.4f})" style="fill:var(--ouro)"/>'
         f'<use href="#k-word" transform="translate({100 * CUT / SH + 8:.1f} 0)" style="fill:var(--ouro)"/></svg>')
SIMB = f'<svg class="simb" viewBox="0 0 100 {SH}" aria-hidden="true"><use href="#k-simb"/></svg>'
# favicon: símbolo dourado no círculo carvão
MARCA = (f'<svg viewBox="-12 -12 124 {SH + 24}" aria-hidden="true"><circle cx="50" cy="{SH / 2:.1f}" r="61" fill="#24262B"/>'
         f'<path fill="#F5A800" d="{L["simb"]}"/></svg>')

I = {
 "SPRITE": SPRITE, "LOCK": LOCK, "HLOCK": HLOCK, "SIMB": SIMB,
 "WA": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2zm5.2 14c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.3 0 .5l-.4.6c-.1.1-.3.3-.1.6.7 1.1 1.5 1.8 2.6 2.4.3.1.5.1.6-.1l.8-1c.2-.2.4-.2.6-.1l1.9.9c.3.1.4.2.5.3.1.3.1.8-.1 1.4z"/></svg>',
 "PIN": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>',
 "TEL": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>',
 "IG": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r="1" fill="currentColor" stroke="none"/></svg>',
 "SETA": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 "BOLO": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 20h16M5 20v-5h14v5M6 15v-4h12v4M12 11V7"/><path d="M12 7c-1 0-1.6-.8-1.6-1.6S12 3 12 3s1.6 1.6 1.6 2.4S13 7 12 7z"/></svg>',
 "CROISSANT": '<svg class="in-peca" viewBox="0 0 48 24" aria-hidden="true"><path d="M4 17c2-7 9-12 20-12s18 5 20 12c-3 2-6 2-8 0-2-4-6-6-12-6s-10 2-12 6c-2 2-5 2-8 0z" fill="#F5A800"/><path d="M17 8.5l3 7.5M24 7v8.5M31 8.5l-3 7.5" stroke="#24262B" stroke-width="1.6" stroke-linecap="round"/></svg>',
}
t = (HERE / "index.src.html").read_text(encoding="utf-8")
t = t.replace("{{SITE}}", SITE).replace("{{OG_VER}}", str(OG_VER)).replace("{{ROBOTS}}", '<meta name="robots" content="noindex">' if PREVIEW else "")
for k, v in I.items():
    t = t.replace("{{%s}}" % k, v)
assert "{{" not in t, "marcador sem valor: " + t[t.index("{{"):t.index("{{") + 30]
(SITE_DIR / "index.html").write_text(t, encoding="utf-8")
(SITE_DIR / "favicon.svg").write_text(MARCA.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1).replace(' aria-hidden="true"', ''), encoding="utf-8")
(SITE_DIR / "robots.txt").write_text(("User-agent: *\nDisallow: /\n" if PREVIEW else "User-agent: *\nAllow: /\n") + f"Sitemap: {SITE}sitemap.xml\n", encoding="utf-8")
(SITE_DIR / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{SITE}</loc></url></urlset>\n', encoding="utf-8")
print("index.html", (SITE_DIR / "index.html").stat().st_size // 1024, "KB")
