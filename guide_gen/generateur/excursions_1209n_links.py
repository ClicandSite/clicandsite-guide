# Liens entrants « Paris → Chantilly » et « Avignon TGV → centre » (09/12/2026, 1 h 47).
import sys; sys.path.insert(0,'/tmp/g')
from liens_util import add
N=' '
F='../../idees/paris-chantilly-train/'; E='../../ideas/paris-to-chantilly-train/'
tf='En train depuis Paris'+N+': voir <a href="{u}">comment aller de Paris à Chantilly</a> (TER depuis la gare du Nord dès 3'+N+'€, accès au château, horaires des fêtes et fermeture de janvier).'
te='By train from Paris: see <a href="{u}">how to get from Paris to Chantilly</a> (TER from Gare du Nord from €3, the walk to the château, holiday hours and the January closure).'
add({'fr':('idees/paris-chantilly-train','De Paris à Chantilly','TER depuis la gare du Nord, moins de 30 minutes, dès 3 €.','chantilly'),
     'en':('ideas/paris-to-chantilly-train','Paris to Chantilly','TER from Gare du Nord, under 30 minutes, from €3.','chantilly')},
    {'fr':[('paris/chantilly',F,tf),('paris/fontainebleau',F,tf),('idees/paris-versailles-train','../paris-chantilly-train/',tf),('idees/paris-fontainebleau-train','../paris-chantilly-train/',tf),('idees/que-faire-a-paris-en-hiver','../paris-chantilly-train/',tf)],
     'en':[('paris/chantilly',E,te),('paris/fontainebleau',E,te),('ideas/paris-to-versailles-train','../paris-to-chantilly-train/',te),('ideas/paris-to-fontainebleau-train','../paris-to-chantilly-train/',te),('ideas/things-to-do-in-paris-in-winter','../paris-to-chantilly-train/',te)]},'2026-12-09')
F='../../idees/gare-avignon-tgv-centre-ville/'; E='../../ideas/avignon-tgv-to-city-centre/'
tf='Vous arrivez en TGV'+N+'? Voir <a href="{u}">comment aller de la gare d’Avignon TGV au centre-ville</a> (navette TER de 5 minutes à 4'+N+'€, horaires, bus et taxi).'
te='Arriving by TGV? See <a href="{u}">how to get from Avignon TGV station to the city centre</a> (5-minute TER shuttle at €4, times, bus and taxi).'
add({'fr':('idees/gare-avignon-tgv-centre-ville','Gare d’Avignon TGV → centre','Navette TER de 5 minutes, 4 €, de 6 h 12 à 21 h 43.','avignon'),
     'en':('ideas/avignon-tgv-to-city-centre','Avignon TGV → city centre','5-minute TER shuttle, €4, 6.12 am to 9.43 pm.','avignon')},
    {'fr':[('provence/avignon',F,tf),('idees/que-faire-a-avignon-quand-il-pleut','../gare-avignon-tgv-centre-ville/',tf),('provence/isle-sur-la-sorgue',F,tf),('provence/fontaine-de-vaucluse',F,tf),('provence/gordes',F,tf)],
     'en':[('provence/avignon',E,te),('ideas/avignon-rainy-day','../avignon-tgv-to-city-centre/',te),('provence/isle-sur-la-sorgue',E,te),('provence/fontaine-de-vaucluse',E,te),('provence/gordes',E,te)]},'2026-12-09')
