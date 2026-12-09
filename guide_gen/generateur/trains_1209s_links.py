# Liens entrants « Marseille → Aix » et « Nice → Antibes » (09/12/2026, 19 h 47).
import sys; sys.path.insert(0,'/tmp/g')
from liens_util import add
N=' '
F='../../idees/marseille-aix-en-provence-train/'; E='../../ideas/marseille-to-aix-en-provence-train/'
tf='Depuis Marseille'+N+': voir <a href="{u}">comment aller de Marseille à Aix-en-Provence en train ou en car</a> (37 TER par jour, 44 minutes, gare à 5 minutes du cours Mirabeau, car 50).'
te='From Marseille: see <a href="{u}">how to get from Marseille to Aix-en-Provence by train or coach</a> (37 TER trains a day, 44 minutes, station 5 minutes from the Cours Mirabeau, coach 50).'
add({'fr':('idees/marseille-aix-en-provence-train','De Marseille à Aix-en-Provence','TER en 44 minutes jusqu’au centre, dernier retour à 22 h 23, car 50.','aix-en-provence'),
     'en':('ideas/marseille-to-aix-en-provence-train','Marseille to Aix-en-Provence','44-minute TER to the centre, last train back 10.23 pm, coach 50.','aix-en-provence')},
    {'fr':[('provence/aix-en-provence',F,tf),('provence/marseille',F,tf),('idees/que-faire-a-aix-en-provence-quand-il-pleut','../marseille-aix-en-provence-train/',tf),('idees/que-faire-a-marseille-quand-il-pleut','../marseille-aix-en-provence-train/',tf),('idees/marseille-cassis-train','../marseille-aix-en-provence-train/',tf)],
     'en':[('provence/aix-en-provence',E,te),('provence/marseille',E,te),('ideas/aix-en-provence-rainy-day','../marseille-to-aix-en-provence-train/',te),('ideas/marseille-rainy-day','../marseille-to-aix-en-provence-train/',te),('ideas/marseille-to-cassis-train','../marseille-to-aix-en-provence-train/',te)]},'2026-12-09')
F='../../idees/nice-antibes-train/'; E='../../ideas/nice-to-antibes-train/'
tf='Depuis Nice'+N+': voir <a href="{u}">comment aller de Nice à Antibes en train</a> (86 trajets par jour, 26 minutes en moyenne, gare à 10 minutes de la vieille ville).'
te='From Nice: see <a href="{u}">how to get from Nice to Antibes by train</a> (86 journeys a day, 26 minutes on average, station 10 minutes from the old town).'
add({'fr':('idees/nice-antibes-train','De Nice à Antibes','86 trajets par jour, 26 minutes, dernier départ de Nice à 22 h 42.','vieil-antibes'),
     'en':('ideas/nice-to-antibes-train','Nice to Antibes','86 journeys a day, 26 minutes, last train from Nice 10.42 pm.','vieil-antibes')},
    {'fr':[('cote-d-azur/antibes',F,tf),('cote-d-azur/musee-picasso-antibes',F,tf),('cote-d-azur/fort-carre',F,tf),('idees/que-faire-a-antibes-le-dimanche','../nice-antibes-train/',tf),('idees/nice-cannes-train','../nice-antibes-train/',tf),('idees/aeroport-de-nice-monaco-antibes-cannes','../nice-antibes-train/',tf)],
     'en':[('french-riviera/antibes',E,te),('french-riviera/musee-picasso-antibes',E,te),('french-riviera/fort-carre',E,te),('ideas/antibes-on-a-sunday','../nice-to-antibes-train/',te),('ideas/nice-to-cannes-train','../nice-to-antibes-train/',te),('ideas/nice-airport-to-monaco-antibes-cannes','../nice-to-antibes-train/',te)]},'2026-12-09')
