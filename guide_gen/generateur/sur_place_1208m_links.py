# Liens entrants « Bordeaux le dimanche » et « Nice → Cannes en train » (08/12/2026, 7 h 47).
import sys; sys.path.insert(0,'/tmp/g')
from liens_util import add
N=' '
F='../../idees/que-faire-a-bordeaux-le-dimanche/'; E='../../ideas/bordeaux-on-a-sunday/'
tf='Vous êtes à Bordeaux un dimanche'+N+'? Voir <a href="{u}">que faire à Bordeaux le dimanche</a> (marchés des Chartrons et des Capucins, musées, Cité du Vin).'
te='In Bordeaux on a Sunday? See <a href="{u}">things to do in Bordeaux on a Sunday</a> (Chartrons and Capucins markets, museums, the Cité du Vin).'
add({'fr':('idees/que-faire-a-bordeaux-le-dimanche','Bordeaux le dimanche','Marchés du matin, musées et Cité du Vin.','bordeaux'),
     'en':('ideas/bordeaux-on-a-sunday','Bordeaux on a Sunday','Morning markets, museums, the Cité du Vin.','bordeaux')},
    {'fr':[('aquitaine/bordeaux',F,tf),('aquitaine/saint-emilion',F,tf),('idees/que-faire-a-bordeaux-quand-il-pleut','../que-faire-a-bordeaux-le-dimanche/',tf),('idees/aeroport-de-bordeaux-centre-ville','../que-faire-a-bordeaux-le-dimanche/',tf)],
     'en':[('aquitaine/bordeaux',E,te),('aquitaine/saint-emilion',E,te),('ideas/bordeaux-rainy-day','../bordeaux-on-a-sunday/',te),('ideas/bordeaux-airport-to-city-centre','../bordeaux-on-a-sunday/',te)]},'2026-12-08')
F='../../idees/nice-cannes-train/'; E='../../ideas/nice-to-cannes-train/'
tf='Entre Nice et Cannes'+N+'? Voir <a href="{u}">comment aller de Nice à Cannes en train</a> (86 trajets par jour, durée, prix, dernier train).'
te='Travelling between Nice and Cannes? See <a href="{u}">how to get from Nice to Cannes by train</a> (86 trips a day, journey time, fare, last train).'
PF=['cannes','nice','antibes','juan-les-pins','la-croisette']
add({'fr':('idees/nice-cannes-train','De Nice à Cannes en train','Durée, prix et dernier train.','cannes'),
     'en':('ideas/nice-to-cannes-train','Nice to Cannes by train','Journey time, fare and last train.','cannes')},
    {'fr':[('cote-d-azur/'+x,F,tf) for x in PF]+[('idees/que-faire-a-cannes-le-dimanche','../nice-cannes-train/',tf),('idees/aeroport-de-nice-monaco-antibes-cannes','../nice-cannes-train/',tf)],
     'en':[('french-riviera/'+x,E,te) for x in PF]+[('ideas/cannes-on-a-sunday','../nice-to-cannes-train/',te),('ideas/nice-airport-to-monaco-antibes-cannes','../nice-to-cannes-train/',te)]},'2026-12-08')
