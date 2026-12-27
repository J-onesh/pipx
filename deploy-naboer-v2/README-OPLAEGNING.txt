NORDLYS & CO. — OPLÆGNING AF NABO-KRONIKKEN (v2, 26.12.2026)
"Vi er ikke bange for de nye naboer. Vi er bange for naboer som sådan."
Af Jonas Håkansson · 25.12.2026 kl. 23:30 · 11 min · Samfund & Retsstat · Kronik

VIGTIGT: Brug KUN denne v2-pakke (nordlys-deploy-2026-12-26-v2.zip).
Den erstatter zip-filen fra 25.12. (v1 manglede 11 ældre artikler i
indekserne og kultur-sektionen på forsiden.)

RÆKKEFØLGE EFTER LOGBOGEN: REVISION -> BACKUP -> DEPLOY. Intet slettes.

TRIN 0 — BACKUP (først)
Download de eksisterende versioner af de filer, der overskrives, og gem dem
lokalt: index.html, emne-samfund.html, emne-kronik-debat.html, rss.xml,
sitemap.xml, news-sitemap.xml, assets/js/meta-artikler.js,
assets/js/edition-data.js, assets/js/articles-index.js, assets/js/emner.js,
assets/js/seneste-historier.js, assets/js/sprog-mirakler-2026.js

TRIN 1 — BILLEDER
Opret mappen assets/img/naboer-2026/ og upload img01-hero.jpg ...
img12-streetwave.jpg. Upload også assets/img/nordlys-logo-2026.png,
hvis den ikke findes i forvejen.

TRIN 2 — JAVASCRIPT
assets/js/meta-artikler.js (62 artikler), edition-data.js (62),
articles-index.js (62), emner.js (inkl. kultur), seneste-historier.js (MAX 20),
sprog-mirakler-2026.js (rige-versionen + nabo-titel/manchet/kicker på 4 sprog)

TRIN 3 — ARTIKLEN
articles/vi-er-ikke-bange-for-de-nye-naboer-2026.html

TRIN 4 — FEEDS OG SITEMAPS
rss.xml, sitemap.xml, news-sitemap.xml

TRIN 5 — FORSIDE OG EMNESIDER
index.html (nabo top-story, kultur bevaret), emne-samfund.html (28 kort),
emne-kronik-debat.html (9 kort)

TRIN 6 — VERIFICÉR (gerne med ?v=20261226a bag URL'en)
https://nordlysco.dk/articles/vi-er-ikke-bange-for-de-nye-naboer-2026.html
https://nordlysco.dk/ · /emne-samfund.html · /emne-kronik-debat.html · /rss.xml

KENDT UDESTÅENDE: Brødteksten på SV/EN/NO er ikke kurateret endnu (titel,
manchet og kicker er oversat). Dansk version er komplet.
Validering: node --check OK, XML rent, article-head/body/hero OK, 62/62 i alle indekser.
