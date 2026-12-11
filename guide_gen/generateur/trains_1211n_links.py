# Liens entrants des 3 pages du 11/12/2026 (1 h 47) + correction de la page Amboise (prix 17,30 €, gare à ~10 min, chateau-amboise.com relevé le 11/12/2026).
import sys,re; sys.path.insert(0,'/tmp/g')
from liens_util import add
N='\xa0'
# Avignon → Arles
F='../../idees/avignon-arles-train/'; E='../../ideas/avignon-to-arles-train/'
tf='Sans voiture'+N+': voir <a href="{u}">comment aller d’Avignon à Arles en train</a> (15 minutes au plus vite, dernier retour à 23'+N+'h'+N+'51, horaires d’hiver des arènes).'
te='Without a car: see <a href="{u}">how to get from Avignon to Arles by train</a> (15 minutes at the fastest, last train back at 11.51 pm, the amphitheatre’s winter hours).'
add({'fr':('idees/avignon-arles-train','D’Avignon à Arles en train','15 minutes, 18 trains par jour, arènes en hiver.','arles'),
     'en':('ideas/avignon-to-arles-train','Avignon to Arles by train','15 minutes, 18 trains a day, the amphitheatre in winter.','arles')},
    {'fr':[('provence/arles',F,tf),('provence/avignon',F,tf),('provence/camargue',F,tf),('provence/baux-de-provence',F,tf),('idees/que-faire-a-avignon-quand-il-pleut','../avignon-arles-train/',tf),('idees/gare-avignon-tgv-centre-ville','../avignon-arles-train/',tf)],
     'en':[('provence/arles',E,te),('provence/avignon',E,te),('provence/camargue',E,te),('provence/baux-de-provence',E,te),('ideas/avignon-rainy-day','../avignon-to-arles-train/',te),('ideas/avignon-tgv-to-city-centre','../avignon-to-arles-train/',te)]},'2026-12-11')
# Paris → Amboise
F='../../idees/paris-amboise-train/'; E='../../ideas/paris-to-amboise-train/'
tf='Depuis Paris sans voiture'+N+': voir <a href="{u}">comment aller de Paris à Amboise en train</a> (7 TER directs depuis Austerlitz, retours du soir, horaires de décembre des châteaux).'
te='From Paris without a car: see <a href="{u}">how to get from Paris to Amboise by train</a> (7 direct TER trains from Austerlitz, evening trains back, December château hours).'
add({'fr':('idees/paris-amboise-train','De Paris à Amboise en train','TER directs depuis Austerlitz, château et Clos Lucé.','amboise'),
     'en':('ideas/paris-to-amboise-train','Paris to Amboise by train','Direct TER from Austerlitz, château and Clos Lucé.','amboise')},
    {'fr':[('chateaux-de-la-loire/amboise',F,tf),('chateaux-de-la-loire/chenonceau',F,tf),('chateaux-de-la-loire/chambord',F,tf),('chateaux-de-la-loire/blois',F,tf),('idees/paris-fontainebleau-train','../paris-amboise-train/',tf)],
     'en':[('loire-valley/amboise',E,te),('loire-valley/chenonceau',E,te),('loire-valley/chambord',E,te),('loire-valley/blois',E,te),('ideas/paris-to-fontainebleau-train','../paris-to-amboise-train/',te)]},'2026-12-11')
# Paris → Deauville
F='../../idees/paris-deauville-train/'; E='../../ideas/paris-to-deauville-train/'
tf='Depuis Paris sans voiture'+N+': voir <a href="{u}">comment aller de Paris à Deauville en train</a> (4 directs par jour depuis Saint-Lazare, 2'+N+'h'+N+'15 au plus vite, dernier retour à 19'+N+'h'+N+'33).'
te='From Paris without a car: see <a href="{u}">how to get from Paris to Deauville by train</a> (4 direct trains a day from Saint-Lazare, 2 h 15 at the fastest, last train back at 7.33 pm).'
add({'fr':('idees/paris-deauville-train','De Paris à Deauville en train','4 directs par jour, une journée à Deauville et Trouville.','deauville'),
     'en':('ideas/paris-to-deauville-train','Paris to Deauville by train','4 direct trains a day, a day in Deauville and Trouville.','deauville')},
    {'fr':[('normandie/deauville',F,tf),('normandie/trouville',F,tf),('normandie/honfleur',F,tf),('idees/paris-rouen-train','../paris-deauville-train/',tf),('idees/paris-bayeux-train','../paris-deauville-train/',tf)],
     'en':[('normandy/deauville',E,te),('normandy/trouville',E,te),('normandy/honfleur',E,te),('ideas/paris-to-rouen-train','../paris-to-deauville-train/',te),('ideas/paris-to-bayeux-train','../paris-to-deauville-train/',te)]},'2026-12-11')
