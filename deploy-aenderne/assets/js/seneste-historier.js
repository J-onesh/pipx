/* Nordlys & Co.: seneste fem historier. Senere artikler hentes fra søgeindekset. */
(function () {
  'use strict';
  const ticker = document.querySelector('.ticker');
  if (!ticker || !Array.isArray(window.NORDLYS_INDEX)) return;
  const dates = {
    'articles/aenderne-og-verden-2026.html': '2026-12-31',
    'articles/aaret-der-gik-2026.html': '2026-12-31',
    'articles/eu-ai-lov-tre-spoergsmaal-2026.html': '2026-12-30',
    'articles/vi-viser-ting-frem-2026.html': '2026-12-30',
    'articles/tre-artikler-der-ikke-burde-findes-2026.html': '2026-12-30',
    'articles/fn-vikar-generalsekretaer-2026.html': '2026-12-30',
    'articles/russisk-missil-finland-2026.html': '2026-12-30',
    'articles/gemini-kode-stjaalet-julen-2026.html': '2026-12-30',
    'articles/aandedraettet-som-genvej-2026.html': '2026-12-29',
    'articles/jesus-som-allegori-2026.html': '2026-12-29',
    'articles/vi-er-ikke-bange-for-de-nye-naboer-2026.html': '2026-12-25',
    'articles/israel-palaestina-dokumenteret-historie-2026.html': '2026-12-24',
    'articles/hormuz-olie-ruter-2026.html': '2026-12-17',
    'articles/hvorfor-bliver-rige-mennesker-onde-2026.html': '2026-12-15',
    'articles/john-daly-portraet-2026.html': '2026-12-15',
    'articles/joe-kent-havana-syndrom-hustru-2026.html': '2026-12-15',
    'articles/g20-florida-chips-putin-2026.html': '2026-12-14',
    'articles/anthropic-model-7-sikkerhedsstop-2026.html': '2026-12-14',
    'articles/nate-soares-90-pct-udryddelse-2026.html': '2026-12-04',
    'articles/cannabis-fra-borgen-til-gaden-thca-froe-2026.html': '2026-12-04',
    'articles/jesper-hansen-superliga-rekord-2026.html': '2026-12-02',
    'articles/mormonsagen-tro-haab-og-voldtaegt-2026.html': '2026-12-02',
    'articles/alle-fortjener-en-god-jul-horsens-2026.html': '2026-12-02',
    'articles/bill-burr-ai-topchef-solstraale-2026.html': '2026-11-30',
    'articles/bag-pigtraaden-gaza-whistleblowere-2026.html': '2026-11-26',
    'articles/hertil-og-ikke-laengere.html': '2026-11-26',
    'articles/otte-aartier-krig-israel-1948-2026.html': '2026-11-23',
    'articles/fra-christiansborg-til-hollywood-2026.html': '2026-11-21',
    'articles/amoc-atlantisk-stroem-chicago-2026.html': '2026-11-21',
    'articles/peter-thiel-og-palantir.html': '2026-11-18',
    'articles/iran-radioaktiv-bombe-washington-2026.html': '2026-11-17',
    'articles/alles-laegehus-lagemangel-2026.html': '2026-11-16',
    'articles/london-palestine-film-festival-27-2026.html': '2026-11-16',
    'articles/grand-theft-auto-vi-2026.html': '2026-11-16',
    'articles/ai-ude-af-kontrol-2026.html': '2026-11-15',
    'articles/jim-al-khalili-portraet-2026.html': '2026-11-15',
    'articles/dobbeltspalten-nobelpris-2026.html': '2026-11-15',
    'articles/mike-marcum-tidsmaskinen-2026.html': '2026-11-15',
    'articles/frimurerne-lysbyggerne-2026.html': '2026-11-15',
    'articles/simon-squibb-oekonomi-raad-max-amini-2026.html': '2026-11-14',
    'articles/vestbredden-bryllupper-begravelser-razziaer-2026.html': '2026-11-14',
    'articles/gaza-og-vestbredden-i-billeder-2026.html': '2026-11-14',
    'articles/debat-voldsoffer-erstatningssystemet-svigter.html': '2026-11-13',
    'articles/israelsk-luftangreb-nasser-hospital-gaza.html': '2026-11-13',
    'articles/konspirationsteorier-der-viste-sig-at-vaere-sande.html': '2026-11-11',
    'articles/trump-produkter-forretningsimperium.html': '2026-11-11',
    'articles/voldsomme-scener-derby-parken-udebanefans.html': '2026-11-11',
    'articles/crop-circles-409-cirkler.html': '2026-11-10',
    'articles/vandet-under-verden.html': '2026-11-10',
    'articles/de-hundrede-knapper-ai-risiko.html': '2026-11-10',
    'articles/ikke-en-sammensvaergelse-et-system.html': '2026-11-09',
    'articles/paragraf-6-visitationszoner-analyse.html': '2026-11-09',
    'articles/hoejsterets-dom-noegenvisitation.html': '2026-11-09',
    'articles/agentic-ai-danish-back-office.html': '2026-11-09',
    'articles/eu-ai-act-plain-language.html': '2026-11-08',
    'articles/nordic-offshore-wind.html': '2026-11-07',
    'articles/faengsler-kvindebesog-prostitution.html': '2026-11-06',
    'articles/editorial-disclose-machines.html': '2026-11-06',
    'articles/five-things-european-ai-november.html': '2026-11-05',
    'articles/how-danish-one-person-companies-get-paid.html': '2026-11-04',
    'articles/kronik-to-aartier-i-skyggen.html': '2026-09-27'
  };
  const style = document.createElement('style');
  style.textContent = `
  .ticker{background:#f2c53d!important;color:#172337!important;min-height:42px;align-items:center!important;gap:0}
  .ticker .ticker-label{background:#dcae23!important;color:#172337!important;align-self:stretch;letter-spacing:.1em}
  .ticker .ticker-viewport{min-width:0;flex:1;overflow:hidden}
  .ticker .ticker-track{display:block!important;white-space:normal!important;animation:none!important;transform:none!important;padding:.35rem .8rem!important;min-width:0;overflow:hidden;text-overflow:ellipsis}
  .ticker .ticker-track a{display:block;color:#172337!important;font-size:.79rem;font-weight:750;line-height:1.25;text-decoration:none;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;margin:0!important}
  .ticker .ticker-track a:hover{text-decoration:underline;color:#000!important}
  .ticker-controls{display:flex;align-items:center;padding:0 .35rem;gap:.15rem;flex:none}
  .ticker-controls button{cursor:pointer;display:grid;place-items:center;border:0;background:transparent;color:#172337;font-size:1rem;width:30px;height:30px;border-radius:4px}
  .ticker-controls button:hover,.ticker-controls button:focus-visible{background:#dcae23;outline:2px solid #172337;outline-offset:-2px}
  .ticker-count{font:700 .68rem Arial,sans-serif;white-space:nowrap;color:#172337}
  @media(max-width:480px){.ticker .ticker-label{font-size:.6rem;padding:.35rem .5rem}.ticker .ticker-track{padding:.3rem .45rem!important}.ticker-controls button{width:27px}.ticker-count{font-size:.6rem}}
  `;
  document.head.appendChild(style);
  const label=ticker.querySelector('.ticker-label');
  const viewport=ticker.querySelector('.ticker-viewport');
  const track=ticker.querySelector('.ticker-track');
  if (!label || !viewport || !track) return;
  const basePrefix = /\/articles\//.test(location.pathname) ? '../' : '';
  const T = (k, fb) => (window.nordlysT && window.nordlysT(k)) || fb;
  label.textContent=T('latest','Seneste');
  ticker.setAttribute('aria-label',T('ticker-aria','De fem seneste historier'));
  const controls=document.createElement('div');controls.className='ticker-controls';
  const previous=document.createElement('button');previous.type='button';previous.textContent='‹';previous.setAttribute('aria-label',T('ticker-prev','Forrige historie'));
  const count=document.createElement('span');count.className='ticker-count';count.setAttribute('aria-hidden','true');
  const pause=document.createElement('button');pause.type='button';pause.textContent='Ⅱ';pause.setAttribute('aria-label',T('ticker-pause','Sæt karrusellen på pause'));
  const next=document.createElement('button');next.type='button';next.textContent='›';next.setAttribute('aria-label',T('ticker-next','Næste historie'));
  controls.append(previous,count,pause,next);ticker.append(controls);
  let stories=[],current=0,paused=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function render(){
    if (!stories.length) return;
    const s=stories[current], a=document.createElement('a');
    const slug=(String(s.url).replace(/^\/+/,'').match(/articles\/([a-z0-9-]+)\.html/)||[])[1]||'';
    const t=(window.nordlysArtTitel && window.nordlysArtTitel(slug))||s.title;
    a.href=basePrefix+s.url.replace(/^\/+/, '');a.textContent=t;if(s.date)a.title=t+' · '+s.date.split('-').reverse().join('.');
    track.replaceChildren(a); count.textContent=(current+1)+' / '+stories.length;
    pause.textContent=paused?'▶':'Ⅱ';pause.setAttribute('aria-label',paused?T('ticker-play','Start karrusellen'):T('ticker-pause','Sæt karrusellen på pause'));
  }
  function advance(d){if(stories.length){current=(current+d+stories.length)%stories.length;render();}}
  previous.addEventListener('click',()=>advance(-1));next.addEventListener('click',()=>advance(1));
  pause.addEventListener('click',()=>{paused=!paused;render();});
  setInterval(()=>{if(!paused && !ticker.matches(':hover') && !ticker.contains(document.activeElement) && !document.hidden)advance(1);},6000);
  /* ---- Selvopdaterende kilde ----
     Den gule bjælke læser nu rss.xml (nyeste først) og falder tilbage til
     articles-index.js. Nye historier dukker op af sig selv, så snart de er i feedet.
     Maks fem historier. Opdateres hvert 10. minut og når fanen bliver aktiv igen. */
  const MAX = 20; /* loft, ikke et krav */
  const months={jan:1,feb:2,mar:3,apr:4,maj:5,may:5,jun:6,jul:7,aug:8,sep:9,okt:10,oct:10,nov:11,dec:12};
  const norm = u => String(u||'').replace(/^https?:\/\/[^/]+/,'').replace(/^\//,'');
  const slug = u => norm(u).replace(/^articles\//,'').split(/[?#]/)[0];

  function parseRss(text){
    const doc = new DOMParser().parseFromString(text,'application/xml');
    return [...doc.querySelectorAll('item')].map(it=>{
      const link = it.querySelector('link')?.textContent || '';
      const title = it.querySelector('title')?.textContent || '';
      const pub = it.querySelector('pubDate')?.textContent || '';
      const d = pub ? new Date(pub) : null;
      const date = d && !isNaN(d) ? d.toISOString().slice(0,10) : '';
      return { title, url: norm(link), date, pubMs: d && !isNaN(d) ? d.getTime() : 0 };
    }).filter(x=>x.title && x.url.startsWith('articles/'));
  }

  const byDate = (a,b) => (b.date||'').localeCompare(a.date||'') || (b.pubMs||0)-(a.pubMs||0) || (a.i??0)-(b.i??0);
  /* Ingen gentagelser: samme artikel må kun optræde én gang i karrusellen,
     og hovedhistorien på forsiden skal ikke gentages som "seneste". */
  const HOVED = u => String(u||'').replace(/^https?:\/\/[^/]+/,'').replace(/^\//,'');
  let hovedUrl = '';
  const laesHoved = () => { hovedUrl = HOVED((window.NORDLYS_HOVED&&window.NORDLYS_HOVED.url)||''); };

  async function loadStories(){
    let rss = [];
    try {
      const r = await fetch(basePrefix+'rss.xml',{credentials:'same-origin',cache:'no-cache'});
      if (r.ok) rss = parseRss(await r.text());
    } catch(e){}
    // supplement: poster der endnu ikke er i feedet
    const idx = (window.NORDLYS_INDEX||[]).map((x,i)=>({title:x.title,url:norm(x.url),date:dates[norm(x.url)]||'',i}));
    const seen = new Set(rss.map(x=>slug(x.url)));
    const merged = rss.concat(idx.filter(x=>!seen.has(slug(x.url))));
    laesHoved();
    const unik = new Set();
    return merged
      .filter(x=>x.title && typeof x.url==='string' && x.url.startsWith('articles/'))
      .filter(x=>{ const k=slug(x.url); if(unik.has(k)) return false; unik.add(k); return true; })
      .sort(byDate).slice(0,MAX);
  }

  function paint(list){
    const same = list.length===stories.length && list.every((x,i)=>x.url===stories[i].url && x.title===stories[i].title);
    if (same) return;
    stories = list;
    if (current >= stories.length) current = 0;
    render();
  }

  async function refresh(){
    try {
      const list = await loadStories();
      if (list.length) paint(list);
    } catch(e){}
  }

  refresh();
  setInterval(refresh, 10*60*1000);                                  // hvert 10. minut
  document.addEventListener('visibilitychange', ()=>{ if(!document.hidden) refresh(); });
  window.addEventListener('focus', refresh);
  document.addEventListener('nordlys:hoved', refresh);
  /* Sprogskift: genoversæt label, knapper og den viste titel */
  document.addEventListener('nordlys:lang', ()=>{
    label.textContent=T('latest','Seneste');
    ticker.setAttribute('aria-label',T('ticker-aria','De fem seneste historier'));
    previous.setAttribute('aria-label',T('ticker-prev','Forrige historie'));
    next.setAttribute('aria-label',T('ticker-next','Næste historie'));
    render();
  });
})();
