import re
R={'fr':'/home/claude/clicandsite-guide/','en':'/home/claude/clicandsite-guide-en/'}; NB=' '
card={'fr':('idees/reveillon-cote-d-azur','Réveillon sur la Côte d’Azur','Feux d’artifice du 31 : Cannes, Monaco, Saint-Tropez.'),
      'en':('ideas/new-years-eve-french-riviera','New Year’s Eve on the Riviera','31 December fireworks: Cannes, Monaco, Saint-Tropez.')}
for l,root in R.items():
    p,name,txt=card[l]; idx=root+p.split('/')[0]+'/index.html'; s=open(idx).read()
    if f'../{p}/' not in s:
        t=re.sub(r' ([:?!])',NB+r'\1',txt) if l=='fr' else txt
        c=f'<li class="card card--encre card--idea">\n  <a href="../{p}/">\n    <div class="card__face"><picture><source type="image/webp" srcset="../assets/photos/cannes-640.webp"><img class="card__img" src="../assets/photos/cannes-640.jpg" alt="" loading="lazy" decoding="async"></picture><div class="card__shade" aria-hidden="true"></div><span class="card__name">{name}</span></div>\n    <p class="card__txt">{t}</p>\n  </a>\n</li>'
        i=s.index('<ul class="cards">')+len('<ul class="cards">'); s=s[:i]+c+s[i:]
        # ligne de l'agenda de l'hiver
        if l=='fr': s=s.replace('<td><a href="reveillon-nouvel-an/">Réveillon et feu d’artifice</a></td><td>Champs-Élysées, Seine, Riviera</td>','<td><a href="reveillon-nouvel-an/">Réveillon et feu d’artifice</a></td><td>Champs-Élysées, Seine, <a href="reveillon-cote-d-azur/">Côte d’Azur</a></td>')
        else: s=s.replace('<td><a href="new-years-eve-france/">New Year’s Eve and fireworks</a></td><td>Champs-Élysées, Seine, Riviera</td>','<td><a href="new-years-eve-france/">New Year’s Eve and fireworks</a></td><td>Champs-Élysées, Seine, <a href="new-years-eve-french-riviera/">Riviera</a></td>')
        open(idx,'w').write(s); print('card',l)
    sm=root+'sitemap.xml'; s=open(sm).read(); dom='https://clicandsite.fr/' if l=='fr' else 'https://clicandsite.com/'
    if p not in s: s=s.replace('</urlset>',f'  <url><loc>{dom}{p}/</loc><lastmod>2026-11-28</lastmod></url>\n</urlset>'); open(sm,'w').write(s)
IN={'fr':[('cote-d-azur/noel-cote-d-azur','../../idees/reveillon-cote-d-azur/','Pour le soir du 31 décembre, voir <a href="{u}">où voir les feux d’artifice sur la Côte d’Azur</a> : Cannes, Monaco, Saint-Tropez.'),
          ('idees/reveillon-nouvel-an','../reveillon-cote-d-azur/','Sur la Riviera, tous les horaires des feux d’artifice du 31 décembre 2026 : voir <a href="{u}">le réveillon sur la Côte d’Azur</a>.'),
          ('cote-d-azur/cannes','../../idees/reveillon-cote-d-azur/','Le 31 décembre 2026, feu d’artifice et show de drones dans la baie à minuit : voir <a href="{u}">le réveillon sur la Côte d’Azur</a>.'),
          ('cote-d-azur/monaco','../../idees/reveillon-cote-d-azur/','Le 31 décembre, réveillon gratuit et feu d’artifice sur le port Hercule : voir <a href="{u}">le réveillon sur la Côte d’Azur</a>.'),
          ('cote-d-azur/saint-tropez','../../idees/reveillon-cote-d-azur/','Le 31 décembre 2026, feu d’artifice sur le port dès 19 h 30 : voir <a href="{u}">le réveillon sur la Côte d’Azur</a>.')],
    'en':[('french-riviera/christmas-french-riviera','../../ideas/new-years-eve-french-riviera/','For the night of 31 December, see <a href="{u}">where to watch the fireworks on the Riviera</a>: Cannes, Monaco, Saint-Tropez.'),
          ('ideas/new-years-eve-france','../new-years-eve-french-riviera/','On the Riviera, all the 31 December 2026 fireworks times: see <a href="{u}">New Year’s Eve on the French Riviera</a>.'),
          ('french-riviera/cannes','../../ideas/new-years-eve-french-riviera/','On 31 December 2026, fireworks and a drone show over the bay at midnight: see <a href="{u}">New Year’s Eve on the French Riviera</a>.'),
          ('french-riviera/monaco','../../ideas/new-years-eve-french-riviera/','On 31 December, a free party and fireworks on Port Hercule: see <a href="{u}">New Year’s Eve on the French Riviera</a>.'),
          ('french-riviera/saint-tropez','../../ideas/new-years-eve-french-riviera/','On 31 December 2026, fireworks over the harbour from 7.30 pm: see <a href="{u}">New Year’s Eve on the French Riviera</a>.')]}
for l,lst in IN.items():
    for p,u,t in lst:
        f=R[l]+p+'/index.html'; s=open(f).read()
        if 'reveillon-cote-d-azur/' in s or 'new-years-eve-french-riviera/' in s: continue
        t=t.format(u=u)
        if l=='fr': t=re.sub(r' ([:?!])',NB+r'\1',t)
        m=re.search(r'<h2>(Questions fréquentes|Frequently asked questions|FAQ)</h2>',s)
        s=s[:m.start()]+f'<p>{t}</p>\n'+s[m.start():]; open(f,'w').write(s); print('ok',p)
