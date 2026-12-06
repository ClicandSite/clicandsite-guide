# Cartes « chauffeur privé » (EPS) sur les pages Paris / Île-de-France, FR + EN (06/12/2026)
# Offre vérifiée sur elite-prestige-services.fr/chauffeur-prive-paris/ : CDG, Orly, Le Bourget, 6 gares, Disneyland, Versailles ; berline ou van ; prix fixe par véhicule affiché avant la demande.
import glob,re
SVG='<svg class="bk__i" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 16l1.5-5.5A2 2 0 0 1 8.4 9h7.2a2 2 0 0 1 1.9 1.5L19 16M4 16h16v3H4zM7 19v1.5M17 19v1.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
N=' '
DEST={'versailles':('au château de Versailles','Aller à Versailles','to the Palace of Versailles','Versailles'),
      'disneyland-paris':('à Disneyland Paris','Aller à Disneyland Paris','to Disneyland Paris','Disneyland Paris'),
      'giverny':('à Giverny','Aller à Giverny','to Giverny','Giverny'),
      'chantilly':('au château de Chantilly','Aller à Chantilly','to Chantilly','Chantilly'),
      'fontainebleau':('au château de Fontainebleau','Aller à Fontainebleau','to Fontainebleau','Fontainebleau'),
      'auvers-sur-oise':('à Auvers-sur-Oise','Aller à Auvers-sur-Oise','to Auvers-sur-Oise','Auvers-sur-Oise'),
      'pierrefonds':('au château de Pierrefonds','Aller à Pierrefonds','to Pierrefonds','Pierrefonds')}
def card(slug,l):
    if l=='fr':
        href='https://www.elite-prestige-services.fr/chauffeur-prive-paris/'
        if slug in DEST:
            a,t,_,_=DEST[slug]; titre=f'{t} avec chauffeur privé'
            d=f'Depuis votre hôtel parisien, l’aéroport CDG ou Orly ou une gare, un chauffeur vous conduit {a} en berline ou van haut de gamme, prix fixe par véhicule affiché avant la réservation.'
        else:
            titre='Transfert à Paris avec chauffeur privé'
            d='Aéroports CDG et Orly, gares, hôtels : un chauffeur vous conduit dans Paris et en Île-de-France en berline ou van haut de gamme, prix fixe par véhicule affiché avant la réservation.'
        btn='Réserver mon chauffeur'
    else:
        href='https://www.elite-prestige-services.fr/en/private-chauffeur-paris/'
        if slug in DEST:
            _,_,a,n=DEST[slug]; titre=f'{n} with a private driver'
            d=f'From your Paris hotel, CDG or Orly airport or a train station, a driver takes you {a} in a premium saloon or van, with a fixed price per vehicle shown before you book.'
        else:
            titre='Paris private transfer'
            d='CDG and Orly airports, train stations, hotels: a private driver takes you around Paris and the Île-de-France region in a premium saloon or van, with a fixed price per vehicle shown before you book.'
        btn='Book my driver'
    return (f'\n      <ul class="acts"><li class="act act--eps">\n  <h3 class="act__t">{titre}</h3><p class="act__d">{d}</p>\n'
            f'  <p class="act__btns"><a class="bk bk--eps" href="{href}" rel="noopener" target="_blank">{SVG}{btn}</a></p>\n</li></ul>')
for root,l in (('/home/claude/clicandsite-guide','fr'),('/home/claude/clicandsite-guide-en','en')):
    n=0; sans=[]
    for f in sorted(glob.glob(root+'/paris/*/index.html'))+[root+'/paris/index.html']:
        t=open(f).read()
        if 'act--eps' in t: continue
        slug=f.split('/')[-2]
        if '<!--acts:end-->' not in t: sans.append(slug); continue
        t=t.replace('<!--acts:end-->','<!--acts:end-->'+card(slug,l),1); open(f,'w').write(t); n+=1
    print(l,n,'pages ; sans bloc activités :',sans)
