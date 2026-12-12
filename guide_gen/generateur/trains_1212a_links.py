# Liens entrants de idees/bordeaux-arcachon-train et idees/marseille-avignon-train (12/12/2026, 13 h 47) + correction gratuité palais des Papes (-10 ans).
import sys,re; sys.path.insert(0,'/tmp/g')
from liens_util import add
N='\xa0'
F='../../idees/bordeaux-arcachon-train/'; E='../../ideas/bordeaux-to-arcachon-train/'
tf='Sans voiture'+N+': voir <a href="{u}">comment aller de Bordeaux à Arcachon en train</a> (20 trains directs par jour, 51'+N+'min en moyenne, et le bus jusqu’à la dune du Pilat).'
te='Without a car: see <a href="{u}">how to get from Bordeaux to Arcachon by train</a> (20 direct trains a day, 51 min on average, and the bus to the Dune du Pilat).'
add({'fr':('idees/bordeaux-arcachon-train','De Bordeaux à Arcachon en train','20 directs par jour, bus pour la dune du Pilat.','dune-du-pilat'),
     'en':('ideas/bordeaux-to-arcachon-train','Bordeaux to Arcachon by train','20 direct trains a day, bus to the Dune du Pilat.','dune-du-pilat')},
    {'fr':[('aquitaine/dune-du-pilat',F,tf),('aquitaine/bordeaux',F,tf),('idees/bordeaux-saint-emilion-train','../bordeaux-arcachon-train/',tf),('idees/aeroport-de-bordeaux-centre-ville','../bordeaux-arcachon-train/',tf),('idees/que-faire-a-bordeaux-le-dimanche','../bordeaux-arcachon-train/',tf),('idees/que-faire-a-bordeaux-quand-il-pleut','../bordeaux-arcachon-train/',tf)],
     'en':[('aquitaine/dune-du-pilat',E,te),('aquitaine/bordeaux',E,te),('ideas/bordeaux-to-saint-emilion-train','../bordeaux-to-arcachon-train/',te),('ideas/bordeaux-airport-to-city-centre','../bordeaux-to-arcachon-train/',te),('ideas/bordeaux-on-a-sunday','../bordeaux-to-arcachon-train/',te),('ideas/bordeaux-rainy-day','../bordeaux-to-arcachon-train/',te)]},'2026-12-12')
F='../../idees/marseille-avignon-train/'; E='../../ideas/marseille-to-avignon-train/'
tf='Depuis Marseille sans voiture'+N+': voir <a href="{u}">comment aller de Marseille à Avignon en train</a> (23 TER directs par jour jusqu’à Avignon Centre, derniers retours et horaires d’hiver du palais des Papes).'
te='From Marseille without a car: see <a href="{u}">how to get from Marseille to Avignon by train</a> (23 direct TER trains a day to Avignon Centre, the last trains back and the Palais des Papes’ winter hours).'
add({'fr':('idees/marseille-avignon-train','De Marseille à Avignon en train','23 TER directs, palais des Papes en hiver.','avignon'),
     'en':('ideas/marseille-to-avignon-train','Marseille to Avignon by train','23 direct TER trains, the Palais des Papes in winter.','avignon')},
    {'fr':[('provence/avignon',F,tf),('provence/marseille',F,tf),('idees/que-faire-a-avignon-quand-il-pleut','../marseille-avignon-train/',tf),('idees/gare-avignon-tgv-centre-ville','../marseille-avignon-train/',tf),('idees/avignon-arles-train','../marseille-avignon-train/',tf),('idees/marseille-aix-en-provence-train','../marseille-avignon-train/',tf)],
     'en':[('provence/avignon',E,te),('provence/marseille',E,te),('ideas/avignon-rainy-day','../marseille-to-avignon-train/',te),('ideas/avignon-tgv-to-city-centre','../marseille-to-avignon-train/',te),('ideas/avignon-to-arles-train','../marseille-to-avignon-train/',te),('ideas/marseille-to-aix-en-provence-train','../marseille-to-avignon-train/',te)]},'2026-12-12')
for f,a,b in [('/home/claude/clicandsite-guide/provence/avignon/index.html','gratuit pour les moins de 8 ans','gratuit pour les moins de 10 ans'),
              ('/home/claude/clicandsite-guide-en/provence/avignon/index.html','free for under-8s','free for under-10s')]:
    t=open(f).read(); print(t.count(a),a); open(f,'w').write(t.replace(a,b))
