# Liens entrants « Rennes → Saint-Malo », « Paris → Saint-Malo », « Paris → Bayeux » (10/12/2026, 13 h 47).
import sys; sys.path.insert(0,'/tmp/g')
from liens_util import add
N='\xa0'
F='../../idees/rennes-saint-malo-train/'; E='../../ideas/rennes-to-saint-malo-train/'
tf='Depuis Rennes'+N+': voir <a href="{u}">comment aller de Rennes à Saint-Malo en train</a> (21 trains par jour, 55 minutes en moyenne, dernier retour à 20'+N+'h'+N+'31).'
te='From Rennes: see <a href="{u}">how to get from Rennes to Saint-Malo by train</a> (21 trains a day, 55 minutes on average, last train back 8.31 pm).'
add({'fr':('idees/rennes-saint-malo-train','De Rennes à Saint-Malo','21 trains par jour, 55 minutes, 42 en TGV direct.','saint-malo'),
     'en':('ideas/rennes-to-saint-malo-train','Rennes to Saint-Malo','21 trains a day, 55 minutes, 42 by direct TGV.','saint-malo')},
    {'fr':[('bretagne/saint-malo',F,tf),('bretagne/rennes',F,tf),('bretagne/cancale',F,tf),('bretagne/dinan',F,tf),('idees/paris-mont-saint-michel-train','../rennes-saint-malo-train/',tf)],
     'en':[('brittany/saint-malo',E,te),('brittany/rennes',E,te),('brittany/cancale',E,te),('brittany/dinan',E,te),('ideas/paris-to-mont-saint-michel-train','../rennes-to-saint-malo-train/',te)]},'2026-12-10')
F='../../idees/paris-saint-malo-train/'; E='../../ideas/paris-to-saint-malo-train/'
tf='Depuis Paris'+N+': voir <a href="{u}">comment aller de Paris à Saint-Malo en train</a> (TGV directs depuis Montparnasse ou correspondance à Rennes, environ 2'+N+'h'+N+'30).'
te='From Paris: see <a href="{u}">how to get from Paris to Saint-Malo by train</a> (direct TGVs from Montparnasse or a change in Rennes, about 2.5 hours).'
add({'fr':('idees/paris-saint-malo-train','De Paris à Saint-Malo','TGV direct ou via Rennes, environ 2 h 30.','saint-malo'),
     'en':('ideas/paris-to-saint-malo-train','Paris to Saint-Malo','Direct TGV or via Rennes, about 2.5 hours.','saint-malo')},
    {'fr':[('bretagne/saint-malo',F,tf),('bretagne/index'.replace('/index',''),'../idees/paris-saint-malo-train/',tf),('bretagne/dinan',F,tf),('bretagne/cancale',F,tf),('idees/paris-mont-saint-michel-train','../paris-saint-malo-train/',tf)],
     'en':[('brittany/saint-malo',E,te),('brittany','../ideas/paris-to-saint-malo-train/',te),('brittany/dinan',E,te),('brittany/cancale',E,te),('ideas/paris-to-mont-saint-michel-train','../paris-to-saint-malo-train/',te)]},'2026-12-10')
F='../../idees/paris-bayeux-train/'; E='../../ideas/paris-to-bayeux-train/'
tf='Sans voiture'+N+': voir <a href="{u}">comment aller de Paris à Bayeux en train</a> (14 trains par jour dont 11 directs, 2'+N+'h'+N+'23, et les plages du Débarquement en minibus).'
te='Without a car: see <a href="{u}">how to get from Paris to Bayeux by train</a> (14 trains a day, 11 direct, 2 h 23, and the D-Day beaches by minibus).'
add({'fr':('idees/paris-bayeux-train','De Paris à Bayeux','11 trains directs par jour depuis Saint-Lazare, puis les plages.','bayeux'),
     'en':('ideas/paris-to-bayeux-train','Paris to Bayeux','11 direct trains a day from Saint-Lazare, then the beaches.','bayeux')},
    {'fr':[('normandie/bayeux',F,tf),('normandie/plages-du-debarquement',F,tf),('normandie/caen',F,tf),('normandie','../idees/paris-bayeux-train/',tf),('idees/paris-rouen-train','../paris-bayeux-train/',tf)],
     'en':[('normandy/bayeux',E,te),('normandy/plages-du-debarquement',E,te),('normandy/caen',E,te),('normandy','../ideas/paris-to-bayeux-train/',te),('ideas/paris-to-rouen-train','../paris-to-bayeux-train/',te)]},'2026-12-10')
