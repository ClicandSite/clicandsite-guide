# Outil commun (06/12/2026) : carte en tête de l'index Idées, sitemap, liens entrants avant la FAQ.
# add(card={'fr':(path,nom,texte,photo),'en':...}, IN={'fr':[(page, url_relative, phrase_avec_{u})...],'en':[...]}, date='2026-12-06')
import re
R={'fr':'/home/claude/clicandsite-guide/','en':'/home/claude/clicandsite-guide-en/'}
def add(card, IN, date):
    for l,root in R.items():
        p,name,txt,ph=card[l]; idx=root+p.split('/')[0]+'/index.html'; s=open(idx).read(); slug=p.split('/')[1]
        if f'href="{slug}/"' not in s:
            c=f'<li class="card card--encre card--idea">\n  <a href="{slug}/">\n    <div class="card__face"><picture><source type="image/webp" srcset="../assets/photos/{ph}-640.webp"><img class="card__img" src="../assets/photos/{ph}-640.jpg" alt="" loading="lazy" decoding="async"></picture><div class="card__shade" aria-hidden="true"></div><span class="card__name">{name}</span></div>\n    <p class="card__txt">{txt}</p>\n  </a>\n</li>'
            i=s.index('<ul class="cards">')+len('<ul class="cards">'); s=s[:i]+c+s[i:]; open(idx,'w').write(s)
        sm=root+'sitemap.xml'; s=open(sm).read(); dom='https://clicandsite.fr/' if l=='fr' else 'https://clicandsite.com/'
        if p+'/' not in s: s=s.replace('</urlset>',f'  <url><loc>{dom}{p}/</loc><lastmod>{date}</lastmod></url>\n</urlset>'); open(sm,'w').write(s)
    for l,lst in IN.items():
        for p,u,t in lst:
            f=R[l]+p+'/index.html'; s=open(f).read()
            if 'href="'+u+'"' in s: print('déjà',l,p); continue
            m=re.search(r'<h2[^>]*>(Questions fréquentes|Frequently asked questions|FAQ)</h2>',s)
            if not m: print('PAS DE FAQ',l,p); continue
            s=s[:m.start()]+f'<p>{t.format(u=u)}</p>\n'+s[m.start():]; open(f,'w').write(s); print('lien',l,p)
