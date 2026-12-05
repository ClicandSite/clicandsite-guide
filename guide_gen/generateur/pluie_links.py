import re
R={'fr':'/home/claude/clicandsite-guide/','en':'/home/claude/clicandsite-guide-en/'}; NB=' '
pages={'fr':[('idees/que-faire-a-cannes-quand-il-pleut','Cannes quand il pleut','Musées, marché couvert et Grasse.','le-suquet'),('idees/que-faire-a-nice-quand-il-pleut','Nice quand il pleut','Chagall, Matisse et Monaco.','musee-chagall')],
       'en':[('ideas/cannes-rainy-day','Cannes on a rainy day','Museums, covered market and Grasse.','le-suquet'),('ideas/nice-rainy-day','Nice on a rainy day','Chagall, Matisse and Monaco.','musee-chagall')]}
for l,root in R.items():
    for p,name,txt,ph in pages[l]:
        idx=root+p.split('/')[0]+'/index.html'; s=open(idx).read(); slug=p.split('/')[1]
        if f'href="{slug}/"' not in s:
            c=f'<li class="card card--encre card--idea">\n  <a href="{slug}/">\n    <div class="card__face"><picture><source type="image/webp" srcset="../assets/photos/{ph}-640.webp"><img class="card__img" src="../assets/photos/{ph}-640.jpg" alt="" loading="lazy" decoding="async"></picture><div class="card__shade" aria-hidden="true"></div><span class="card__name">{name}</span></div>\n    <p class="card__txt">{txt}</p>\n  </a>\n</li>'
            i=s.index('<ul class="cards">')+len('<ul class="cards">'); s=s[:i]+c+s[i:]; open(idx,'w').write(s)
        sm=root+'sitemap.xml'; s=open(sm).read(); dom='https://clicandsite.fr/' if l=='fr' else 'https://clicandsite.com/'
        if p+'/' not in s: s=s.replace('</urlset>',f'  <url><loc>{dom}{p}/</loc><lastmod>2026-12-05</lastmod></url>\n</urlset>'); open(sm,'w').write(s)
IN={'fr':[('cote-d-azur/cannes','../../idees/que-faire-a-cannes-quand-il-pleut/','Un jour de pluie'+NB+'? Voir nos <a href="{u}">idées pour Cannes quand il pleut</a>.'),
          ('cote-d-azur/le-suquet','../../idees/que-faire-a-cannes-quand-il-pleut/','S’il pleut, le musée du Suquet est la première de nos <a href="{u}">idées pour Cannes quand il pleut</a>.'),
          ('cote-d-azur/marche-forville','../../idees/que-faire-a-cannes-quand-il-pleut/','Pour la suite d’une journée de pluie, voir <a href="{u}">que faire à Cannes quand il pleut</a>.'),
          ('cote-d-azur/nice','../../idees/que-faire-a-nice-quand-il-pleut/','Un jour de pluie'+NB+'? Voir nos <a href="{u}">idées pour Nice quand il pleut</a>.'),
          ('cote-d-azur/musee-chagall','../../idees/que-faire-a-nice-quand-il-pleut/','Pour compléter une journée de pluie, voir <a href="{u}">que faire à Nice quand il pleut</a>.'),
          ('cote-d-azur/musee-matisse','../../idees/que-faire-a-nice-quand-il-pleut/','Pour compléter une journée de pluie, voir <a href="{u}">que faire à Nice quand il pleut</a>.')],
    'en':[('french-riviera/cannes','../../ideas/cannes-rainy-day/','A rainy day? See our <a href="{u}">ideas for Cannes when it rains</a>.'),
          ('french-riviera/le-suquet','../../ideas/cannes-rainy-day/','If it rains, the Le Suquet museum tops our <a href="{u}">ideas for Cannes when it rains</a>.'),
          ('french-riviera/marche-forville','../../ideas/cannes-rainy-day/','For the rest of a rainy day, see <a href="{u}">things to do in Cannes when it rains</a>.'),
          ('french-riviera/nice','../../ideas/nice-rainy-day/','A rainy day? See our <a href="{u}">ideas for Nice when it rains</a>.'),
          ('french-riviera/musee-chagall','../../ideas/nice-rainy-day/','To round off a rainy day, see <a href="{u}">things to do in Nice when it rains</a>.'),
          ('french-riviera/musee-matisse','../../ideas/nice-rainy-day/','To round off a rainy day, see <a href="{u}">things to do in Nice when it rains</a>.')]}
for l,lst in IN.items():
    for p,u,t in lst:
        f=R[l]+p+'/index.html'; s=open(f).read()
        if u.split('/')[-2]+'/' in s: continue
        m=re.search(r'<h2[^>]*>(Questions fréquentes|Frequently asked questions|FAQ)</h2>',s)
        if not m: print('pas de FAQ',p); continue
        s=s[:m.start()]+f'<p>{t.format(u=u)}</p>\n'+s[m.start():]; open(f,'w').write(s); print('lien',l,p)
