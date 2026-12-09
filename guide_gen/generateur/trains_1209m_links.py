# Liens entrants « Strasbourg → Colmar », « Nice → Menton », « Paris → Rouen » (09/12/2026, 7 h 47).
import sys; sys.path.insert(0,'/tmp/g')
from liens_util import add
N=' '
F='../../idees/strasbourg-colmar-train/'; E='../../ideas/strasbourg-to-colmar-train/'
tf='Entre Strasbourg et Colmar'+N+': voir <a href="{u}">le train de Strasbourg à Colmar</a> (31 minutes, 42 trains par jour, dès 6'+N+'€, dernier retour à 23'+N+'h'+N+'59).'
te='Between Strasbourg and Colmar: see <a href="{u}">the Strasbourg to Colmar train</a> (31 minutes, 42 trains a day, from €6, last train back at 11.59 pm).'
add({'fr':('idees/strasbourg-colmar-train','De Strasbourg à Colmar','Train en 31 minutes, dès 6 €, les deux marchés de Noël dans la journée.','colmar'),
     'en':('ideas/strasbourg-to-colmar-train','Strasbourg to Colmar','31-minute train from €6, both Christmas markets in one day.','colmar')},
    {'fr':[('alsace/colmar',F,tf),('alsace/strasbourg',F,tf),('idees/marches-de-noel-colmar-horaires','../strasbourg-colmar-train/',tf),('idees/marches-de-noel-alsace','../strasbourg-colmar-train/',tf),('idees/que-faire-a-strasbourg-quand-il-pleut','../strasbourg-colmar-train/',tf),('idees/aeroport-de-strasbourg-centre-ville','../strasbourg-colmar-train/',tf)],
     'en':[('alsace/colmar',E,te),('alsace/strasbourg',E,te),('ideas/colmar-christmas-market-hours','../strasbourg-to-colmar-train/',te),('ideas/alsace-christmas-markets','../strasbourg-to-colmar-train/',te),('ideas/strasbourg-rainy-day','../strasbourg-to-colmar-train/',te),('ideas/strasbourg-airport-to-city-centre','../strasbourg-to-colmar-train/',te)]},'2026-12-09')
F='../../idees/nice-menton-train/'; E='../../ideas/nice-to-menton-train/'
tf='Depuis Nice'+N+': voir <a href="{u}">comment aller de Nice à Menton en train ou en bus</a> (TER en 39 minutes dès 8'+N+'€, dernier retour à 21'+N+'h'+N+'29, bus 600 à 2,10'+N+'€).'
te='From Nice: see <a href="{u}">how to get from Nice to Menton by train or bus</a> (39-minute TER from €8, last train back at 9.29 pm, bus 600 at €2.10).'
add({'fr':('idees/nice-menton-train','De Nice à Menton','TER en 39 minutes dès 8 €, dernier retour à 21 h 29.','menton'),
     'en':('ideas/nice-to-menton-train','Nice to Menton','39-minute TER from €8, last train back at 9.29 pm.','menton')},
    {'fr':[('cote-d-azur/menton',F,tf),('cote-d-azur/fete-du-citron-menton',F,tf),('cote-d-azur/roquebrune-cap-martin',F,tf),('idees/que-faire-a-menton-le-dimanche','../nice-menton-train/',tf),('idees/nice-monaco-train-bus','../nice-menton-train/',tf)],
     'en':[('french-riviera/menton',E,te),('french-riviera/lemon-festival-menton',E,te),('french-riviera/roquebrune-cap-martin',E,te),('ideas/menton-on-a-sunday','../nice-to-menton-train/',te),('ideas/nice-to-monaco-train-bus','../nice-to-menton-train/',te)]},'2026-12-09')
F='../../idees/paris-rouen-train/'; E='../../ideas/paris-to-rouen-train/'
tf='En train depuis Paris'+N+': voir <a href="{u}">comment aller de Paris à Rouen</a> (1'+N+'h'+N+'29 depuis Saint-Lazare, dès 10'+N+'€, dernier retour à 21'+N+'h'+N+'01).'
te='By train from Paris: see <a href="{u}">how to get from Paris to Rouen</a> (1 h 29 from Saint-Lazare, from €10, last train back at 9.01 pm).'
add({'fr':('idees/paris-rouen-train','De Paris à Rouen','Train depuis Saint-Lazare, 1 h 29, dès 10 €.','rouen'),
     'en':('ideas/paris-to-rouen-train','Paris to Rouen','Train from Saint-Lazare, 1 h 29, from €10.','rouen')},
    {'fr':[('normandie/rouen',F,tf),('idees/que-faire-a-paris-en-hiver','../paris-rouen-train/',tf),('idees/marches-de-noel-france','../paris-rouen-train/',tf),('idees/paris-mont-saint-michel-train','../paris-rouen-train/',tf),('idees/paris-chantilly-train','../paris-rouen-train/',tf)],
     'en':[('normandy/rouen',E,te),('ideas/things-to-do-in-paris-in-winter','../paris-to-rouen-train/',te),('ideas/christmas-markets-france','../paris-to-rouen-train/',te),('ideas/paris-to-mont-saint-michel-train','../paris-to-rouen-train/',te),('ideas/paris-to-chantilly-train','../paris-to-rouen-train/',te)]},'2026-12-09')
