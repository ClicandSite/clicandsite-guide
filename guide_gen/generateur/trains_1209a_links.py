# Liens entrants « Marseille → Cassis » et « Cannes → Grasse » (09/12/2026, 13 h 47).
import sys; sys.path.insert(0,'/tmp/g')
from liens_util import add
N=' '
F='../../idees/marseille-cassis-train/'; E='../../ideas/marseille-to-cassis-train/'
tf='Depuis Marseille'+N+': voir <a href="{u}">comment aller de Marseille à Cassis en train ou en car</a> (TER en 17 minutes dès 8'+N+'€, gare à 3'+N+'km du port, bus 371, car 78).'
te='From Marseille: see <a href="{u}">how to get from Marseille to Cassis by train or coach</a> (17-minute TER from €8, station 3 km from the harbour, bus 371, coach 78).'
add({'fr':('idees/marseille-cassis-train','De Marseille à Cassis','TER en 17 minutes dès 8 €, bus jusqu’au port et bateaux des calanques.','calanques'),
     'en':('ideas/marseille-to-cassis-train','Marseille to Cassis','17-minute TER from €8, bus to the harbour and Calanques boats.','calanques')},
    {'fr':[('provence/calanques',F,tf),('provence/marseille',F,tf),('idees/que-faire-a-marseille-quand-il-pleut','../marseille-cassis-train/',tf),('idees/aeroport-de-marseille-centre-ville','../marseille-cassis-train/',tf)],
     'en':[('provence/calanques',E,te),('provence/marseille',E,te),('ideas/marseille-rainy-day','../marseille-to-cassis-train/',te),('ideas/marseille-airport-to-city-centre','../marseille-to-cassis-train/',te)]},'2026-12-09')
F='../../idees/cannes-grasse-train/'; E='../../ideas/cannes-to-grasse-train/'
tf='Depuis Cannes'+N+': voir <a href="{u}">comment aller de Cannes à Grasse en train</a> (25 TER par jour, une vingtaine de minutes, dernier retour à 22'+N+'h'+N+'08, usine Fragonard gratuite).'
te='From Cannes: see <a href="{u}">how to get from Cannes to Grasse by train</a> (25 TER trains a day, about twenty minutes, last train back at 10.08 pm, free Fragonard factory tour).'
add({'fr':('idees/cannes-grasse-train','De Cannes à Grasse','TER en une vingtaine de minutes, dernier retour à 22 h 08.','grasse'),
     'en':('ideas/cannes-to-grasse-train','Cannes to Grasse','About twenty minutes by TER, last train back at 10.08 pm.','grasse')},
    {'fr':[('cote-d-azur/grasse',F,tf),('cote-d-azur/cannes',F,tf),('idees/que-faire-a-cannes-le-dimanche','../cannes-grasse-train/',tf),('idees/que-faire-a-cannes-quand-il-pleut','../cannes-grasse-train/',tf),('idees/nice-cannes-train','../cannes-grasse-train/',tf)],
     'en':[('french-riviera/grasse',E,te),('french-riviera/cannes',E,te),('ideas/cannes-on-a-sunday','../cannes-to-grasse-train/',te),('ideas/cannes-rainy-day','../cannes-to-grasse-train/',te),('ideas/nice-to-cannes-train','../cannes-to-grasse-train/',te)]},'2026-12-09')
