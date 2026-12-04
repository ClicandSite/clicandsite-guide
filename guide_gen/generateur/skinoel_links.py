import re
R={'fr':'/home/claude/clicandsite-guide/','en':'/home/claude/clicandsite-guide-en/'}; NB=' '
card={'fr':('idees/ou-skier-a-noel-2026','Où skier à Noël 2026','Les stations où la neige est sûre pour les fêtes.','val-thorens'),
      'en':('ideas/where-to-ski-christmas-2026','Where to ski at Christmas','The snow-sure resorts for the holidays.','val-thorens')}
for l,root in R.items():
    p,name,txt,ph=card[l]; idx=root+p.split('/')[0]+'/index.html'; s=open(idx).read()
    if f'../{p}/' not in s and f'href="{p.split("/")[1]}/"' not in s:
        c=f'<li class="card card--encre card--idea">\n  <a href="{p.split("/")[1]}/">\n    <div class="card__face"><picture><source type="image/webp" srcset="../assets/photos/{ph}-640.webp"><img class="card__img" src="../assets/photos/{ph}-640.jpg" alt="" loading="lazy" decoding="async"></picture><div class="card__shade" aria-hidden="true"></div><span class="card__name">{name}</span></div>\n    <p class="card__txt">{txt}</p>\n  </a>\n</li>'
        i=s.index('<ul class="cards">')+len('<ul class="cards">'); s=s[:i]+c+s[i:]; open(idx,'w').write(s); print('carte',l)
    sm=root+'sitemap.xml'; s=open(sm).read(); dom='https://clicandsite.fr/' if l=='fr' else 'https://clicandsite.com/'
    if p+'/' not in s: s=s.replace('</urlset>',f'  <url><loc>{dom}{p}/</loc><lastmod>2026-12-04</lastmod></url>\n</urlset>'); open(sm,'w').write(s); print('sitemap',l)
IN={'fr':[('idees/stations-de-ski-ouvertes','../ou-skier-a-noel-2026/','Vous partez skier pendant les fêtes'+NB+'? Voir <a href="{u}">où skier à Noël 2026</a>, les stations où la neige est la plus sûre.'),
          ('idees/vacances-de-noel-2026','../ou-skier-a-noel-2026/','Pour le ski, voir notre sélection des <a href="{u}">stations où skier à Noël 2026</a>.'),
          ('idees/prix-forfaits-ski-2026-2027','../ou-skier-a-noel-2026/','Pour choisir une station pendant les fêtes, voir <a href="{u}">où skier à Noël 2026</a>.'),
          ('pyrenees','../idees/ou-skier-a-noel-2026/','Saint-Lary et le Grand Tourmalet attendent la neige'+NB+': voir <a href="{u}">où skier à Noël 2026</a> pour les stations déjà sûres.')],
    'en':[('ideas/ski-resort-opening-dates','../where-to-ski-christmas-2026/','Skiing over the holidays? See <a href="{u}">where to ski at Christmas 2026</a>, the most snow-sure resorts.'),
          ('ideas/christmas-holidays-2026','../where-to-ski-christmas-2026/','For skiing, see our pick of <a href="{u}">where to ski at Christmas 2026</a>.'),
          ('ideas/ski-pass-prices-2026-2027','../where-to-ski-christmas-2026/','To choose a resort for the holidays, see <a href="{u}">where to ski at Christmas 2026</a>.'),
          ('pyrenees','../ideas/where-to-ski-christmas-2026/','Saint-Lary and the Grand Tourmalet are waiting for snow: see <a href="{u}">where to ski at Christmas 2026</a> for the snow-sure resorts.')]}
for l,lst in IN.items():
    for p,u,t in lst:
        f=R[l]+p+'/index.html'; s=open(f).read()
        if 'ou-skier-a-noel-2026' in s or 'where-to-ski-christmas-2026' in s: continue
        t=t.format(u=u)
        m=re.search(r'<h2[^>]*>(Questions fréquentes|Frequently asked questions|FAQ)</h2>',s)
        if not m: m=re.search(r'<section class="wrap"',s.split('</article>')[0]) ; print('pas de FAQ',p); continue
        s=s[:m.start()]+f'<p>{t}</p>\n'+s[m.start():]; open(f,'w').write(s); print('lien',l,p)
