# Liens entrants de la page Strasbourg → Obernai (11/12/2026, 7 h 47) + infos Noël 2026 sur la page Obernai (tourisme-obernai.fr, relevé le 11/12/2026).
import sys,re; sys.path.insert(0,'/tmp/g')
from liens_util import add
N='\xa0'
F='../../idees/strasbourg-obernai-train/'; E='../../ideas/strasbourg-to-obernai-train/'
tf='Sans voiture'+N+': voir <a href="{u}">comment aller de Strasbourg à Obernai en train</a> (21 TER directs par jour, 28 minutes au plus vite, marché de Noël d’Obernai ouvert jusqu’au 31 décembre).'
te='Without a car: see <a href="{u}">how to get from Strasbourg to Obernai by train</a> (21 direct TER trains a day, 28 minutes at the fastest, Obernai Christmas market open until 31 December).'
add({'fr':('idees/strasbourg-obernai-train','De Strasbourg à Obernai en train','28 minutes en TER, marché de Noël jusqu’au 31 décembre.','obernai'),
     'en':('ideas/strasbourg-to-obernai-train','Strasbourg to Obernai by train','28 minutes by TER, Christmas market until 31 December.','obernai')},
    {'fr':[('alsace/obernai',F,tf),('alsace/strasbourg',F,tf),('idees/marches-de-noel-alsace','../strasbourg-obernai-train/',tf),('idees/strasbourg-colmar-train','../strasbourg-obernai-train/',tf),('idees/aeroport-de-strasbourg-centre-ville','../strasbourg-obernai-train/',tf),('idees/que-faire-a-strasbourg-quand-il-pleut','../strasbourg-obernai-train/',tf)],
     'en':[('alsace/obernai',E,te),('alsace/strasbourg',E,te),('ideas/alsace-christmas-markets','../strasbourg-to-obernai-train/',te),('ideas/strasbourg-to-colmar-train','../strasbourg-to-obernai-train/',te),('ideas/strasbourg-airport-to-city-centre','../strasbourg-to-obernai-train/',te),('ideas/strasbourg-rainy-day','../strasbourg-to-obernai-train/',te)]},'2026-12-11')
