# Liens entrants « Que faire à Ajaccio quand il pleut » + correction du prix de la maison Bonaparte (7 € → 10 €, musees-nationaux-malmaison.fr, relevé le 18/12/2026).
import sys,re; sys.path.insert(0,'/tmp/g')
from liens_util import add
N='\xa0'
tf='Un jour de pluie à Ajaccio'+N+'? Voir <a href="{u}">que faire à Ajaccio quand il pleut</a> (palais Fesch, maison Bonaparte, horaires d’hiver).'
te='A rainy day in Ajaccio? See <a href="{u}">things to do in Ajaccio when it rains</a> (Palais Fesch, Maison Bonaparte, winter hours).'
F='../../idees/que-faire-a-ajaccio-quand-il-pleut/'; G='../../ideas/ajaccio-rainy-day/'
add({'fr':('idees/que-faire-a-ajaccio-quand-il-pleut','Ajaccio quand il pleut','Palais Fesch, maison Bonaparte, horaires d’hiver.','ajaccio'),
     'en':('ideas/ajaccio-rainy-day','Ajaccio on a rainy day','Palais Fesch, Maison Bonaparte, winter hours.','ajaccio')},
    {'fr':[('corse/ajaccio',F,tf),('idees/train-corse-bastia-corte-ajaccio','../que-faire-a-ajaccio-quand-il-pleut/',tf),('corse/corte',F,tf),('corse/piana',F,tf),('corse/bonifacio',F,tf)],
     'en':[('corsica/ajaccio',G,te),('ideas/corsica-train-bastia-corte-ajaccio','../ajaccio-rainy-day/',te),('corsica/corte',G,te),('corsica/piana',G,te),('corsica/bonifacio',G,te)]},'2026-12-18')
for f,a,b in (('/home/claude/clicandsite-guide/corse/ajaccio/index.html','7'+N+'€','10'+N+'€'),('/home/claude/clicandsite-guide-en/corsica/ajaccio/index.html','€7 full price','€10 full price')):
    s=open(f).read()
    for x in (a,a.replace(N,' '),a.replace(N,'\u202f')):
        s=s.replace('<strong>Maison Bonaparte</strong> : '+x,'<strong>Maison Bonaparte</strong> : '+b).replace('"text": "'+x,'"text": "'+b).replace('<p>'+x+' en plein tarif','<p>'+b+' en plein tarif')
    s=s.replace('<strong>Maison Bonaparte</strong>: €7 full price','<strong>Maison Bonaparte</strong>: €10 full price').replace('"text": "€7 full price','"text": "€10 full price').replace('<p>€7 full price','<p>€10 full price')
    open(f,'w').write(s)
