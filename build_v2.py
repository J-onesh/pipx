#!/usr/bin/env python3
# Byg deploy-naboer-v2: sammenslutning af pkg(51) + base629(58) + rige + israel + dec2
# Grundlag: logbogen (REVISION->BACKUP->DEPLOY, kun aendrede filer, intet slettes,
# article-head/body/hero, sprog: titel/manchet/kicker paa 4 sprog).
import json, pathlib, re, shutil, subprocess, xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

ROOT = pathlib.Path('/home/user/pipx')
OUT = ROOT/'deploy-naboer-v2'
if OUT.exists(): shutil.rmtree(OUT)
(OUT/'articles').mkdir(parents=True)
(OUT/'assets/js').mkdir(parents=True)
(OUT/'assets/img').mkdir(parents=True)

def J(p): return json.loads(pathlib.Path(p).read_text(encoding='utf-8'))
def by_url(lst, key='url'): return {x[key]: x for x in lst}

pkg_meta=list(by_url(J('/tmp/pkg-meta.json')).values()); base_meta=J('/tmp/base-meta.json')
rige_meta=J('/tmp/rige-meta.json'); israel_meta=J('/tmp/israel-meta.json')
order_src=[pkg_meta, rige_meta, base_meta, israel_meta]  # prioritet pr. url
meta={}
for src in order_src:
    for x in src: meta.setdefault(x['url'], x)
# Rige: logbogen siger udgivet 22:00 + delekort (rige-grenens post vinder)
for x in rige_meta:
    if 'rige-mennesker' in x['url']: meta[x['url']]=x
meta_list=sorted(meta.values(), key=lambda x:(x.get('dato',''), x.get('tid','00:00')), reverse=True)
print('meta union:', len(meta_list))
assert len(meta_list)==62, len(meta_list)
order=[x['url'] for x in meta_list]

def union_index(pkgf, rigef, basef, altf, key='url'):
    out={}
    for srcp in [pkgf, rigef, altf, basef]:
        try: lst=J(srcp)
        except Exception: continue
        for x in lst: out.setdefault(x[key], x)
    lst=[out[u] for u in order if u in out]
    extra=[x for u,x in out.items() if u not in order]
    print(key, 'union:', len(lst)+len(extra), 'mangler i orden:', len(order)-len(lst))
    return lst+extra

edition=union_index('/tmp/pkg-ed.json','/tmp/rige-ed.json','/tmp/base-ed.json','/tmp/israel-ed.json','url')
index=union_index('/tmp/pkg-idx.json','/tmp/rige-idx.json','/tmp/base-idx.json','/tmp/dec2-idx.json','url')
# cannabis-ed fra dec2 hvis den mangler
have={x['url'] for x in edition}
for x in J('/tmp/dec2-ed.json'):
    if x['url'] not in have: edition.append(x)
edition.sort(key=lambda x: order.index(x['url']) if x['url'] in order else 999)

def header(path):
    t=pathlib.Path(path).read_text(encoding='utf-8')
    m=re.match(r'/\*.*?\*/', t, re.S)
    return (m.group(0)+'\n') if m else ''
B='/tmp/base629/nordlysco-deploy'
(OUT/'assets/js/meta-artikler.js').write_text(header(f'{B}/assets/js/meta-artikler.js')+'window.NORDLYS_META = '+json.dumps(meta_list,ensure_ascii=False,indent=2)+';\n',encoding='utf-8')
(OUT/'assets/js/edition-data.js').write_text(header(f'{B}/assets/js/edition-data.js')+'window.NORDLYS_EDITION = '+json.dumps(edition,ensure_ascii=False,indent=2)+';\n',encoding='utf-8')
(OUT/'assets/js/articles-index.js').write_text(header(f'{B}/assets/js/articles-index.js')+'window.NORDLYS_INDEX = '+json.dumps(index,ensure_ascii=False,indent=2)+';\n',encoding='utf-8')

# --- emner.js: base sektioner (inkl. kultur) + stof-union ---
pkgE=J('/tmp/pkg-emner.json'); baseE=J('/tmp/base-emner.json')
stof={}
for slug in {**baseE['NORDLYS_EMNE_STOF'], **pkgE['NORDLYS_EMNE_STOF']}:
    d={}
    for src in (baseE['NORDLYS_EMNE_STOF'].get(slug,[]), pkgE['NORDLYS_EMNE_STOF'].get(slug,[])):
        for x in src: d.setdefault(x['url'], x)
    stof[slug]=sorted(d.values(), key=lambda x:(x.get('dato',''),), reverse=True)
for slug,v in stof.items(): print('stof',slug,len(v))
emner_txt=header(f'{B}/assets/js/emner.js')+'window.NORDLYS_EMNER = '+json.dumps(baseE['NORDLYS_EMNER'],ensure_ascii=False,indent=2)+';\nwindow.NORDLYS_EMNE_STOF = '+json.dumps(stof,ensure_ascii=False,indent=2)+';\n'
(OUT/'assets/js/emner.js').write_text(emner_txt,encoding='utf-8')
shutil.copy('deploy-naboer/assets/js/seneste-historier.js', OUT/'assets/js/seneste-historier.js')

# --- sprog-mirakler: rige-version (nyest, 518k) + nabo ARTIKLER-post (+ evt. base629-nøgler der mangler) ---
def smlug_entries(txt):
    keys=re.findall(r"'([a-z0-9\-]+)':\s*\{\s*da:", txt); return keys
def extract_entry(txt, key):
    i=txt.find("'"+key+"'")
    if i<0: return None
    j=txt.find('{', i); depth=0; instr=False; esc=False
    for k in range(j, len(txt)):
        c=txt[k]
        if instr:
            if esc: esc=False
            elif c=='\\': esc=True
            elif c=="'": instr=False
        else:
            if c=="'": instr=True
            elif c=='{': depth+=1
            elif c=='}':
                depth-=1
                if depth==0: return txt[i:k+1]
    return None
sm=pathlib.Path('/tmp/sm-rige.js').read_text(encoding='utf-8')
smbase=pathlib.Path(f'{B}/assets/js/sprog-mirakler-2026.js').read_text(encoding='utf-8')
rk=set(smlug_entries(sm)); bk=set(smlug_entries(smbase))
missing=[k for k in bk if k not in rk]
print('sprog-mirakler: rige noegler',len(rk),'base-only mangler:',missing)
nabo_entry="""'vi-er-ikke-bange-for-de-nye-naboer-2026': {
      da: { t: 'Vi er ikke bange for de nye naboer. Vi er bange for naboer som sådan.', d: 'Tilliden til fremmede er højere end nogensinde målt, mens vi taler mindre sammen og dårligt nok hilser på naboen. Måske er problemet hverken race eller befolkningsudskiftning — men at vi har glemt, hvordan man er nabo.', k: 'Samfund & Retsstat · Kronik' },
      sv: { t: 'Vi är inte rädda för de nya grannarna. Vi är rädda för grannar som sådana.', d: 'Tilliten till främlingar är högre än någonsin uppmätt, medan vi talar mindre med varandra och knappt hälsar på grannen. Kanske är problemet varken ras eller befolkningsutbyte — utan att vi har glömt hur man är en granne.', k: 'Samhälle & Rättsstat · Krönika' },
      en: { t: 'We are not afraid of the new neighbours. We are afraid of neighbours as such.', d: 'Trust in strangers is higher than ever measured, while we talk less together and barely greet the neighbour. Maybe the problem is neither race nor population replacement — but that we have forgotten how to be a neighbour.', k: 'Society & Rule of Law · Commentary' },
      no: { t: 'Vi er ikke redde for de nye naboene. Vi er redde for naboer som sådan.', d: 'Tilliten til fremmede er høyere enn noensinne målt, mens vi snakker mindre sammen og knapt hilser på naboen. Kanskje er problemet verken rase eller befolkningsutskifting — men at vi har glemt hvordan man er nabo.', k: 'Samfunn & Rettssikkerhet · Kronikk' }
    }"""
daly=extract_entry(sm,'john-daly-portraet-2026'); assert daly
inserts=[nabo_entry]+[extract_entry(smbase,k) for k in missing if extract_entry(smbase,k)]
sm=sm.replace(daly, daly+',\n    '+' ,\n    '.join(inserts).replace(' ,',','),1) if False else sm.replace(daly, daly+',\n    '+',\n    '.join(inserts),1)
(OUT/'assets/js/sprog-mirakler-2026.js').write_text(sm,encoding='utf-8')

# --- RSS: union af items ---
def rss_items(path):
    t=pathlib.Path(path).read_text(encoding='utf-8')
    d={}
    for m in re.finditer(r'<item>.*?</item>', t, re.S):
        blk=m.group(0); lm=re.search(r'<link>([^<]+)</link>', blk)
        if lm: d[lm.group(1)]=blk
    return d
rss={}
for p in [f'{B}/rss.xml','/tmp/src_rige/nordlysco-deploy/rss.xml','/tmp/src_dec2/nordlysco-deploy/rss.xml','deploy-naboer/rss.xml']:
    try: rss.update(rss_items(p))  # senere vinder: pkg til sidst
    except FileNotFoundError: print('rss mangler',p)
def pubdate(blk):
    m=re.search(r'<pubDate>([^<]+)</pubDate>', blk)
    try: return parsedate_to_datetime(m.group(1)) if m else None
    except Exception: return None
items=sorted(rss.values(), key=lambda b: pubdate(b) or parsedate_to_datetime('Thu, 01 Jan 1970 00:00:00 +0000'), reverse=True)
print('rss items:',len(items))
base_rss=pathlib.Path(f'{B}/rss.xml').read_text(encoding='utf-8')
head=base_rss[:base_rss.index('<item>')]
head=re.sub(r'<lastBuildDate>[^<]*</lastBuildDate>','<lastBuildDate>Fri, 25 Dec 2026 23:30:00 +0100</lastBuildDate>',head)
(OUT/'rss.xml').write_text(head+'\n'.join(items)+'\n</channel>\n</rss>\n',encoding='utf-8')

# --- sitemap + news-sitemap: union ---
def url_blocks(path):
    t=pathlib.Path(path).read_text(encoding='utf-8'); d={}; order=[]
    for m in re.finditer(r'<url>.*?</url>', t, re.S):
        blk=m.group(0); lm=re.search(r'<loc>([^<]+)</loc>',blk)
        if lm and lm.group(1) not in d: d[lm.group(1)]=blk; order.append(lm.group(1))
    return d,order
sm_base,so=url_blocks(f'{B}/sitemap.xml'); sm_pkg,_=url_blocks('deploy-naboer/sitemap.xml')
merged=dict(sm_base); merged.update({k:v for k,v in sm_pkg.items()})
newfirst=[k for k in merged if k not in sm_base]
locs=newfirst+[k for k in so if k in merged]+[k for k in merged if k not in so and k not in newfirst]
sit_head=pathlib.Path(f'{B}/sitemap.xml').read_text(encoding='utf-8').split('<url>')[0]
(OUT/'sitemap.xml').write_text(sit_head+'\n'.join(merged[k] for k in locs)+'\n</urlset>\n',encoding='utf-8')
print('sitemap urls:',len(merged),'nye:',len(newfirst))
nm_base,no=url_blocks(f'{B}/news-sitemap.xml')
tmpl=nm_base[no[0]]
def news_block(entry):
    dt=entry['dato']+'T'+entry.get('tid','12:00')+':00+01:00'
    b=re.sub(r'<loc>[^<]*</loc>', f"<loc>https://nordlysco.dk/{entry['url']}</loc>", tmpl)
    b=re.sub(r'<news:publication_date>[^<]*</news:publication_date>', f'<news:publication_date>{dt}</news:publication_date>', b)
    b=re.sub(r'<news:title>[^<]*</news:title>', f"<news:title>{entry['titel'].replace('&','&amp;')}</news:title>", b)
    b=re.sub(r'<image:loc>[^<]*</image:loc>', f"<image:loc>https://nordlysco.dk/assets/img/{entry.get('billede','')}</image:loc>", b) if entry.get('billede') else b
    return b
new4=[by_url(meta_list)[u] for u in order if u in by_url(meta_list) and f"https://nordlysco.dk/{u}" not in nm_base]
nm=dict(nm_base)
for e in new4: nm[f"https://nordlysco.dk/{e['url']}"]=news_block(e)
nlocs=[f"https://nordlysco.dk/{e['url']}" for e in new4]+no
nhead=pathlib.Path(f'{B}/news-sitemap.xml').read_text(encoding='utf-8').split('<url>')[0]
(OUT/'news-sitemap.xml').write_text(nhead+'\n'.join(nm[k] for k in nlocs)+'\n</urlset>\n',encoding='utf-8')
print('news-sitemap:',len(nlocs),'nye:',[e['url'] for e in new4])

# --- RSS/sitemap XML-validering ---
for f in ['rss.xml','sitemap.xml','news-sitemap.xml']:
    ET.parse(OUT/f); print('XML OK',f)

# --- Artiklen: Hormuz-skabelon + pkg-krop ---
nabo=by_url(meta_list)['articles/vi-er-ikke-bange-for-de-nye-naboer-2026.html']
hormuz=by_url(base_meta)['articles/hormuz-olie-ruter-2026.html']
def esc_attr(s): return s.replace('&','&amp;').replace('"','&quot;').replace('<','&lt;').replace('>','&gt;')
def article_inner(t):
    i=t.index('<article'); j=t.index('>',i); k=t.rindex('</article>')
    return t[j+1:k]
skel=pathlib.Path(f'{B}/articles/hormuz-olie-ruter-2026.html').read_text(encoding='utf-8')
pkgart=pathlib.Path('deploy-naboer/articles/vi-er-ikke-bange-for-de-nye-naboer-2026.html').read_text(encoding='utf-8')
inner=article_inner(pkgart)
assert 'article-head' in inner and 'article-body' in inner
imgs=re.findall(r'src="([^"]+)"', inner)
print('artikel-img src:',sorted(set(imgs))[:5])
out=skel[:skel.index('<article')]+'<article lang="da">'+inner+'</article>'+skel[skel.rindex('</article>')+len('</article>'):]
# Kun head-rettelser
hi=out.index('</head>'); head,rest=out[:hi],out[hi:]
head=head.replace(hormuz['titel'].replace('&','&amp;'), nabo['titel'])
head=head.replace(esc_attr(hormuz.get('manchet','')), esc_attr(nabo['manchet']))
head=head.replace('hormuz-olie-ruter-2026.html','vi-er-ikke-bange-for-de-nye-naboer-2026.html')
head=re.sub(r'assets/img/[^"\']*hormuz[^"\']*', 'assets/img/naboer-2026/img01-hero.jpg', head, flags=re.I)
head=head.replace('2026-12-17T15:00:00+01:00','2026-12-25T23:30:00+01:00')
head=re.sub(r'"articleSection": "[^"]*"', '"articleSection": "'+nabo['kategori']+'"', head)
head=re.sub(r'"keywords": "[^"]*"', '"keywords": "naboer, naboskab, tillid, demografi, indvandring, befolkningsudskiftning"', head)
head=re.sub(r'<meta name="keywords"[^>]*>', '<meta name="keywords" content="naboer, naboskab, tillid, demografi, indvandring, befolkningsudskiftning">', head)
OGIMG='https://nordlysco.dk/assets/img/naboer-2026/img01-hero.jpg'
head=head.replace('<meta name="twitter:card" content="summary">','<meta name="twitter:card" content="summary_large_image">')
murl=re.search(r'<meta property="og:url"[^>]*>', head)
if murl and 'og:image' not in head:
    head=head.replace(murl.group(0), murl.group(0)+'\n<meta property="og:image" content="'+OGIMG+'">\n<meta name="twitter:image" content="'+OGIMG+'">',1)
head=head.replace('"inLanguage": "da-DK",','"inLanguage": "da-DK", "image": "'+OGIMG+'",',1)
assert 'hormuz' not in head.lower(), [l for l in head.split('\n') if 'hormuz' in l.lower()][:3]
out=head+rest
for a,b in [('articles-index.js?v=20261217a','articles-index.js?v=20261226a'),('edition-data.js?v=20261217a','edition-data.js?v=20261226a'),('sprog-mirakler-2026.js?v=20261215b','sprog-mirakler-2026.js?v=20261226a')]:
    out=out.replace(a,b)
# Ticker: nabo øverst
tick='<a href="../articles/vi-er-ikke-bange-for-de-nye-naboer-2026.html">'+esc_attr(nabo['titel'])+' — Jonas Håkansson</a>'
assert 'id="ticker-track">' in out
out=out.replace('id="ticker-track">','id="ticker-track">\n    '+tick,1)
(OUT/'articles/vi-er-ikke-bange-for-de-nye-naboer-2026.html').write_text(out,encoding='utf-8')
# Strukturvalidering som workflowets 2b
assert re.search(r'class="[^"]*\barticle-head\b[^"]*"',out) and re.search(r'class="[^"]*\barticle-body\b[^"]*"',out) and re.search(r'class="[^"]*\barticle-hero\b[^"]*"',out)
assert 'class="hero"' not in out
print('artikel OK', len(out))

# --- Forside: pkg-forside (nabo top-story) + kultur-sektion fra base629 ---
idx=pathlib.Path('deploy-naboer/index.html').read_text(encoding='utf-8')
bidx=pathlib.Path(f'{B}/index.html').read_text(encoding='utf-8')
cs=bidx.index('<div class="section-header" id="kultur">')
ce=bidx.index('<div class="section-header"', cs+10)
kultur=bidx[cs:ce]
assert 'id="samfund"' in idx
si=idx.index('id="samfund"'); sstart=idx.rfind('<div class="section-header"',0,si)
idx=idx[:sstart]+kultur+idx[sstart:]
if 'emne-kultur.html' not in idx.split('</header>')[0]:
    idx=idx.replace('<a href="emne-samfund.html">','<a href="emne-samfund.html">Samfund</a> <a href="emne-kultur.html">',1) if '<a href="emne-samfund.html">Samfund</a>' in idx else idx
idx=re.sub(r'((?:meta-artikler|articles-index|edition-data|emner|seneste-historier|sprog-mirakler-2026)\.js)\?v=[^"]*', r'\1?v=20261226a', idx)
if 'id="ticker-track">' in idx and 'vi-er-ikke-bange-for-de-nye-naboer' not in idx[idx.index('id="ticker-track">'):idx.index('id="ticker-track">')+600]:
    idx=idx.replace('id="ticker-track">','id="ticker-track">\n    <a href="articles/vi-er-ikke-bange-for-de-nye-naboer-2026.html">'+esc_attr(nabo['titel'])+' — Jonas Håkansson</a>',1)
(OUT/'index.html').write_text(idx,encoding='utf-8')
print('index OK',len(idx),'kultur i index:','id="kultur"' in idx)

# --- Emne-sider: kort-union ---
def cards(path):
    t=pathlib.Path(path).read_text(encoding='utf-8'); d={}
    for m in re.finditer(r'<article class="card">.*?</article>',t,re.S):
        blk=m.group(0); hm=re.search(r'href="([^"]+)"',blk)
        if hm: d[hm.group(1).replace('../','')]=blk
    return d
meta_by=by_url(meta_list)
def rebuild(srcpage, sources, keyslug, dest):
    page=pathlib.Path(srcpage).read_text(encoding='utf-8'); pool={}
    for s in sources: pool.update(cards(s))
    chosen=[u for u in pool if u in meta_by and keyslug in (meta_by[u].get('emner') or [])]
    # behold også kort uden meta-match (gamle sider) sidst
    rest=[u for u in pool if u not in chosen]
    chosen.sort(key=lambda u: order.index(u) if u in order else 999)
    allc=chosen+rest
    print(dest,'kort:',len(allc),allc[:3])
    start=page.index('<div class="emne-liste">')+len('<div class="emne-liste">')
    last=page.rindex('</article>')+len('</article>')
    page=page[:start]+'\n'+'\n'.join(pool[u] for u in allc)+'\n'+page[last:]
    page=re.sub(r'<p class="emne-tal">\d+ artikler', f'<p class="emne-tal">{len(allc)} artikler', page)
    page=re.sub(r'((?:meta-artikler|articles-index|edition-data|emner|seneste-historier|sprog-mirakler-2026)\.js)\?v=[^"]*', r'\1?v=20261226a', page)
    if 'id="ticker-track">' in page and 'naboer-2026' not in page[page.index('id="ticker-track">'):page.index('id="ticker-track">')+600]:
        page=page.replace('id="ticker-track">','id="ticker-track">\n    <a href="articles/vi-er-ikke-bange-for-de-nye-naboer-2026.html">'+esc_attr(nabo['titel'])+' — Jonas Håkansson</a>',1)
    (OUT/dest).write_text(page,encoding='utf-8')
rebuild('/tmp/src_dec2/nordlysco-deploy/emne-samfund.html',
        ['/tmp/src_dec2/nordlysco-deploy/emne-samfund.html','deploy-naboer/emne-samfund.html','/tmp/src_rige/nordlysco-deploy/emne-kronik-debat.html'],
        'samfund','emne-samfund.html')
rebuild('/tmp/src_rige/nordlysco-deploy/emne-kronik-debat.html',
        ['/tmp/src_rige/nordlysco-deploy/emne-kronik-debat.html','deploy-naboer/emne-kronik-debat.html'],
        'kronik-debat','emne-kronik-debat.html')

# --- Billeder ---
imgdir=ROOT/'deploy-naboer/assets/img/naboer-2026'
dest=OUT/'assets/img/naboer-2026'; dest.mkdir(parents=True,exist_ok=True)
n=0
for f in imgdir.iterdir():
    if f.is_file(): shutil.copy(f,dest/f.name); n+=1
print('nabo-billeder:',n)
logo=ROOT/'deploy-naboer/assets/img/nordlys-logo-2026.png'
if logo.exists(): shutil.copy(logo, OUT/'assets/img/nordlys-logo-2026.png'); print('logo kopieret')

# --- JS-validering ---
for f in sorted((OUT/'assets/js').glob('*.js')):
    r=subprocess.run(['node','--check',str(f)],capture_output=True,text=True)
    print('node --check',f.name,'OK' if r.returncode==0 else 'FEJL '+r.stderr[:300])
    assert r.returncode==0
print('VA2 BYGGET:', sum(1 for _ in OUT.rglob('*') if _.is_file()), 'filer')
for f in sorted(p for p in OUT.rglob('*') if p.is_file()):
    print(f.relative_to(OUT), f.stat().st_size)
