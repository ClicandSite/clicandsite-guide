import re
R={'fr':'/home/claude/clicandsite-guide/','en':'/home/claude/clicandsite-guide-en/'}; NB=' '
card={'fr':('idees/que-faire-a-paris-quand-il-pleut','Paris quand il pleut','Le bon musée selon le jour.','louvre'),'en':('ideas/paris-rainy-day','Paris on a rainy day','The right museum for each day.','louvre')}
for l,root in R.items():
    p,name,txt,ph=card[l]; idx=root+p.split('/')[0]+'/index.html'; s=open(idx).read(); slug=p.split('/')[1]
    if f'href="{slug}/"' not in s:
        c=f'<li class="card card--encre card--idea">\n  <a href="{slug}/">\n    <div class="card__face"><picture><source type="image/webp" srcset="../assets/photos/{ph}-640.webp"><img class="card__img" src="../assets/photos/{ph}-640.jpg" alt="" loading="lazy" decoding="async"></picture><div class="card__shade" aria-hidden="true"></div><span class="card__name">{name}</span></div>\n    <p class="card__txt">{txt}</p>\n  </a>\n</li>'
        i=s.index('<ul class="cards">')+len('<ul class="cards">'); s=s[:i]+c+s[i:]; open(idx,'w').write(s)
    sm=root+'sitemap.xml'; s=open(sm).read(); dom='https://clicandsite.fr/' if l=='fr' else 'https://clicandsite.com/'
    if p+'/' not in s: s=s.replace('</urlset>',f'  <url><loc>{dom}{p}/</loc><lastmod>2026-12-05</lastmod></url>\n</urlset>'); open(sm,'w').write(s)
IN={'fr':[(x,'../../idees/que-faire-a-paris-quand-il-pleut/','Un jour de pluie'+NB+'? Voir <a href="{u}">quel musée visiter selon le jour</a> quand il pleut à Paris.') for x in ['paris','paris/louvre','paris/musee-d-orsay','paris/musee-grevin','paris/3-jours']]+[('idees/que-faire-a-paris-en-hiver','../que-faire-a-paris-quand-il-pleut/','Pour choisir un musée selon le jour, voir <a href="{u}">que faire à Paris quand il pleut</a>.')],
    'en':[(x,'../../ideas/paris-rainy-day/','A rainy day? See <a href="{u}">which museum to visit on which day</a> when it rains in Paris.') for x in ['paris','paris/louvre','paris/musee-d-orsay','paris/musee-grevin','paris/3-days']]+[('ideas/things-to-do-in-paris-in-winter','../paris-rainy-day/','To pick a museum by day, see <a href="{u}">things to do in Paris when it rains</a>.')]}
for l,lst in IN.items():
    for p,u,t in lst:
        if p=='paris': u=u.replace('../../','../')
        f=R[l]+p+'/index.html'; s=open(f).read()
        if u.rstrip('/').split('/')[-1]+'/' in s: continue
        m=re.search(r'<h2[^>]*>(Questions fréquentes|Frequently asked questions|FAQ)</h2>',s)
        if not m: print('pas de FAQ',p); continue
        s=s[:m.start()]+f'<p>{t.format(u=u)}</p>\n'+s[m.start():]; open(f,'w').write(s); print('lien',l,p)
