# Site da Kuchen bakery (prévia)

- **Gerar:** `python3 assets-src/build.py` (dentro de `site/`). Imagem do link: `python3 assets-src/make_og.py`. Fotos: `python3 assets-src/fotos.py`. Logo em vetor: `python3 assets-src/logo_tracar.py` (gera `logo_parts.json`).
- **WhatsApp:** `var WHATSAPP_NUMBER = ""` no fim de `assets-src/index.src.html`. Na prévia fica vazio (o WhatsApp pede o contato e aparece o aviso de prévia). Para ligar: `"5541996153628"` (número de pedidos que a Kuchen divulga), depois de autorizado.
- **Prévia:** `PREVIEW = True` em `build.py` (noindex).
- **Dados:** tortas, cestas, opções do "monte o seu bolo" e sabores de festa estão nos arrays `TORTAS`, `CESTAS`, `MASSAS/REC_T/REC_E/REDS/FRUTAS`, `CONF` e `FESTA` do JS, copiados dos cardápios Canva do Linktree da Kuchen (`../docs/fontes/`).
- **Fotos:** Instagram @okuchenbakery (posts e capas de reels) e fotos dos cardápios Canva deles, só para a prévia. Nenhuma foto com criança.
- **Fontes:** Libre Bodoni + Rethink Sans (Google Fonts).
