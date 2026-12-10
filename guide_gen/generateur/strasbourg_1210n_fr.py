# 10/12/2026 : marché de Noël de Strasbourg 2026 = 27/11 → jeudi 24/12 (fermeture 18 h), aucun chalet le 25/12.
# Sources : strasbourg.eu/web/noel (« Du 27 novembre au 24 décembre 2026 ») + noel.strasbourg.eu/en ; jds.fr (màj 12/11/2026 : 11 h 30-21 h, 24/12 11 h 30-18 h) ; thewomtravel (15/11/2026 : « Aucun chalet ne restera ouvert le 25 décembre »).
import re,glob,sys
N='\xa0'
def rx(old): return re.compile(''.join('[ \xa0 ]' if c==' ' else re.escape(c) for c in old))
R=[
("Dès le 27 novembre, jusqu’au 27 décembre</td>", f"Du 27{N}novembre au 24{N}décembre</td>"),
("En 2026, le marché de Noël ouvre le vendredi 27 novembre et se tient jusqu’au dimanche 27 décembre, en accès libre. Les chalets sont généralement ouverts de 11 h 30 à 21 h, avec une ouverture l’après-midi le premier jour et une fermeture à 18 h les 24 et 25 décembre (certains chalets restent fermés le 25).",
 f"En 2026, le marché de Noël ouvre le vendredi 27{N}novembre et se tient jusqu’au jeudi 24{N}décembre, en accès libre. Les chalets sont généralement ouverts de 11{N}h{N}30 à 21{N}h, avec une ouverture l’après-midi le premier jour et une fermeture à 18{N}h le 24{N}décembre{N}; aucun chalet n’ouvre le 25{N}décembre (dates de la Ville de Strasbourg, relevées le 10{N}décembre 2026)."),
("Le vendredi 27 novembre 2026, jusqu’au dimanche 27 décembre.", f"Le vendredi 27{N}novembre 2026, jusqu’au jeudi 24{N}décembre (fermeture à 18{N}h). Il est fermé le 25{N}décembre."),
("En général de 11 h 30 à 21 h ; de 14 h à 21 h le jour de l’ouverture de 11 h 30 à 18 h les 24 et 25 décembre.", f"En général de 11{N}h{N}30 à 21{N}h{N}; de 14{N}h à 21{N}h le jour de l’ouverture, et de 11{N}h{N}30 à 18{N}h le 24{N}décembre, dernier jour."),
("le marché de Noël de la place Broglie, est ouvert jusqu’au 27 décembre", f"le marché de Noël de la place Broglie, est ouvert jusqu’au 24{N}décembre (18{N}h)"),
("Le Christkindelsmärik de la place Broglie, jusqu’au 27 décembre, de 11 h 30 à 21 h environ.", f"Le Christkindelsmärik de la place Broglie, jusqu’au 24{N}décembre, de 11{N}h{N}30 à 21{N}h environ (18{N}h le 24)."),
("Celui de Strasbourg, le Christkindelsmärik, qui existe depuis 1570. En 2026, il est ouvert du 27 novembre au 27 décembre, place Broglie.", f"Celui de Strasbourg, le Christkindelsmärik, qui existe depuis 1570. En 2026, il est ouvert du 27{N}novembre au 24{N}décembre, place Broglie."),
("Le Christkindelsmärik de la place Broglie, le plus ancien de France, jusqu’au 27 décembre 2026.", f"Le Christkindelsmärik de la place Broglie, le plus ancien de France, jusqu’au 24{N}décembre 2026 (18{N}h)."),
("est ouvert jusqu’au dimanche 27 décembre, en général de 11 h 30 à 21 h ; fermeture à 18 h les 24 et 25 décembre.", f"est ouvert jusqu’au jeudi 24{N}décembre, en général de 11{N}h{N}30 à 21{N}h{N}; fermeture à 18{N}h le 24, et rien n’ouvre le 25."),
("Colmar jusqu’au 29 décembre et Strasbourg jusqu’au 27 décembre.", f"Colmar jusqu’au 29{N}décembre{N}; celui de Strasbourg ferme dès le 24{N}décembre."),
("Le marché de Noël est ouvert jusqu’au 27 décembre ; les chalets ferment à 18 h les 24 et 25 décembre.", f"Le marché de Noël est ouvert jusqu’au 24{N}décembre, avec une fermeture à 18{N}h ce jour-là{N}; aucun chalet n’ouvre le 25."),
('<span class="ag__d">27 déc.</span><div class="ag__b"><strong><a href="../../alsace/strasbourg/">Dernier jour du marché de Strasbourg</a></strong><p>Le Christkindelsmärik de la place Broglie ferme à 21 h, après deux journées courtes (11 h 30–18 h) les 24 et 25 décembre.</p>',
 f'<span class="ag__d">24{N}déc.</span><div class="ag__b"><strong><a href="../../alsace/strasbourg/">Dernier jour du marché de Strasbourg</a></strong><p>Le Christkindelsmärik de la place Broglie ferme à 18{N}h{N}; aucun chalet n’ouvre le 25{N}décembre.</p>'),
]
root=sys.argv[1]; tot={}
for f in glob.glob(root+'/**/index.html',recursive=True):
    if 'node_modules' in f: continue
    s=open(f).read(); o=s
    for a,b in R:
        s,n=rx(a).subn(lambda m:b,s)
        if n: tot[a[:40]]=tot.get(a[:40],0)+n
    if s!=o: open(f,'w').write(s)
for a,b in R: print(tot.get(a[:40],0), a[:70])
