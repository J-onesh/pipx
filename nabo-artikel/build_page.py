import html
from pathlib import Path

root = Path(__file__).resolve().parent
text = (root.parent / "article-fremmedgjort-naboer-dansk.txt").read_text(encoding="utf-8")
paras = [p.strip() for p in text.split("\n\n") if p.strip()]
headline, standfirst, body = paras[0], paras[1], paras[2:]

# image inserted AFTER body paragraph index (0-based) -> (file, caption)
placements = {
    1: ("images/img02-hedge.jpg", "En snak over hækken kan være begyndelsen på et naboskab."),
    3: ("images/img03-streetparty.jpg", "Vejfest: Når hele gaden spiser sammen, bliver fremmede til naboer."),
    5: ("images/img04-helping.jpg", "Små tjenester – en pose der bæres op ad trappen – er naboskabets dagligdag."),
    7: ("images/img05-coffee.jpg", "En kop kaffe til naboen koster ingenting og kan ændre en trappeopgang."),
    9: ("images/img06-square.jpg", "Ørepropperne ude af ørerne: Det offentlige rum bliver igen et samtalerum."),
    11: ("images/img07-balcony.jpg", "Maden, der deles over altanrækværket, skaber bånd på tværs af døre."),
    13: ("images/img08-volunteers.jpg", "Fælles arbejde i gården giver fælles historier at tale om."),
    16: ("images/img09-livingroom.jpg", "Hygge på tværs: tillid vokser, når mennesker mødes ansigt til ansigt."),
    20: ("images/img10-borrowing.jpg", "At låne en boremaskine – og få en snak med i købet – er nabohjælp i praksis."),
    25: ("images/img01-hero.jpg", "To døre, få centimeter fra hinanden. Det eneste, der mangler, er et hej."),
}

parts = []
parts.append("""<!DOCTYPE html>
<html lang="da">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Vi er ikke bange for de nye naboer. Vi er bange for naboer som sådan.</title>
<style>
  :root { --paper:#faf6ee; --ink:#26302a; --accent:#b3792f; --muted:#6e756d; }
  * { box-sizing:border-box; }
  body { margin:0; background:var(--paper); color:var(--ink);
         font-family:Georgia, "Noto Serif", "Times New Roman", serif; }
  .hero { width:min(1180px, 100% - 32px); margin:24px auto 0; }
  .hero img { width:100%; height:min(68vh, 640px); object-fit:cover; border-radius:18px; display:block; }
  .credit { font-family:system-ui, sans-serif; font-size:.8rem; color:var(--muted); margin-top:8px; }
  main { width:min(740px, 100% - 40px); margin:0 auto; padding:8px 0 90px; }
  .kicker { font-family:system-ui, sans-serif; letter-spacing:.14em; text-transform:uppercase;
             font-size:.78rem; color:var(--accent); margin:44px 0 10px; font-weight:700; }
  h1 { font-size:clamp(2rem, 5.4vw, 3.4rem); line-height:1.08; margin:0 0 18px; font-weight:700; }
  .standfirst { font-size:1.22rem; line-height:1.55; font-style:italic; color:#434d46; margin:0 0 34px; }
  p { font-size:1.13rem; line-height:1.78; margin:0 0 1.35em; }
  p.lead::first-letter { font-size:3.4em; float:left; line-height:.82; padding:6px 10px 0 0; color:var(--accent); font-weight:700; }
  figure { margin:2.2em 0; }
  figure img { width:100%; border-radius:14px; display:block; aspect-ratio:3/2; object-fit:cover; }
  figcaption { font-family:system-ui, sans-serif; font-size:.85rem; color:var(--muted); margin-top:8px; }
  .closing { font-size:1.45rem; font-weight:700; text-align:center; margin:1.6em 0 0; }
  footer { border-top:1px solid #ddd2bd; padding-top:18px; font-family:system-ui, sans-serif;
           font-size:.85rem; color:var(--muted); line-height:1.6; }
</style>
</head>
<body>
<header class="hero">
  <img src="images/img01-hero.jpg" alt="Glade naboer hilser på hinanden i en københavnsk trappeopgang">
  <p class="credit">Illustration: Naboer i en trappeopgang på Østerbro – et hej, et håndtryk og en pose med grøntsager.</p>
</header>
<main>
  <p class="kicker">Debat · Jul 2026</p>
  <h1>""")
parts.append(html.escape(headline))
parts.append("</h1>\n")
parts.append(f'  <p class="standfirst">{html.escape(standfirst)}</p>\n')

for i, para in enumerate(body):
    cls = "lead" if i == 0 else ("closing" if para == "Bank alligevel på." else "")
    attr = f' class="{cls}"' if cls else ""
    parts.append(f"  <p{attr}>{html.escape(para)}</p>\n")
    if i in placements:
        src, cap = placements[i]
        parts.append(
            f'  <figure><img src="{src}" alt="{html.escape(cap)}" loading="lazy">'
            f"<figcaption>{html.escape(cap)}</figcaption></figure>\n"
        )

parts.append("""  <footer>
    Baseret på bl.a. Valgundersøgelsen 2026, TV 2's og DR's faktatjek af befolkningsfremskrivninger (nov.–dec. 2026),
    Danmarks Statistiks fremskrivninger, Larsen (2013) og European Values Study 2017 om tillid,
    SFI's tidsanvendelsesundersøgelser, Epinions temperaturmåling af naboskabet i Danmark 2025–2026
    og Realdanias livskvalitetsundersøgelse 2025. Kilderne er samlet i den tilhørende tekstfil.
  </footer>
</main>
</body>
</html>
""")

out = root / "index.html"
out.write_text("".join(parts), encoding="utf-8")
print(f"Wrote {out} with {len(body)} body paragraphs and {len(placements)+1} images")
