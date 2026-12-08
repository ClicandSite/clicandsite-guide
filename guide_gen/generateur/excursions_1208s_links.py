# Liens entrants « Paris → Mont-Saint-Michel » et « Bordeaux → Saint-Émilion » (08/12/2026, 19 h 47).
import sys; sys.path.insert(0,'/tmp/g')
from liens_util import add
N=' '
F='../../idees/paris-mont-saint-michel-train/'; E='../../ideas/paris-to-mont-saint-michel-train/'
tf='Sans voiture'+N+': voir <a href="{u}">comment aller de Paris au Mont-Saint-Michel en train</a> (par Rennes et le car direct, ou par Pontorson, prix et horaires d’hiver).'
te='No car? See <a href="{u}">how to get from Paris to Mont-Saint-Michel by train</a> (via Rennes and the direct coach, or via Pontorson, fares and winter times).'
add({'fr':('idees/paris-mont-saint-michel-train','De Paris au Mont-Saint-Michel','Train jusqu’à Rennes, puis car direct à 15 €.','mont-saint-michel'),
     'en':('ideas/paris-to-mont-saint-michel-train','Paris to Mont-Saint-Michel','Train to Rennes, then a €15 direct coach.','mont-saint-michel')},
    {'fr':[('normandie/mont-saint-michel',F,tf),('bretagne/rennes',F,tf),('bretagne/saint-malo',F,tf),('bretagne/cancale',F,tf),('idees/paris-versailles-train','../paris-mont-saint-michel-train/',tf)],
     'en':[('normandy/mont-saint-michel',E,te),('brittany/rennes',E,te),('brittany/saint-malo',E,te),('brittany/cancale',E,te),('ideas/paris-to-versailles-train','../paris-to-mont-saint-michel-train/',te)]},'2026-12-08')
F='../../idees/bordeaux-saint-emilion-train/'; E='../../ideas/bordeaux-to-saint-emilion-train/'
tf='En train depuis Bordeaux'+N+': voir <a href="{u}">comment aller de Bordeaux à Saint-Émilion</a> (TER direct d’environ 30 minutes dès 6 €, accès depuis la gare, horaires d’hiver).'
te='By train from Bordeaux: see <a href="{u}">how to get from Bordeaux to Saint-Émilion</a> (direct TER of about 30 minutes from €6, the walk from the station, winter hours).'
add({'fr':('idees/bordeaux-saint-emilion-train','De Bordeaux à Saint-Émilion','TER direct, environ 30 minutes, dès 6 €.','saint-emilion'),
     'en':('ideas/bordeaux-to-saint-emilion-train','Bordeaux to Saint-Émilion','Direct TER, about 30 minutes, from €6.','saint-emilion')},
    {'fr':[('aquitaine/saint-emilion',F,tf),('aquitaine/bordeaux',F,tf),('idees/que-faire-a-bordeaux-le-dimanche','../bordeaux-saint-emilion-train/',tf),('idees/aeroport-de-bordeaux-centre-ville','../bordeaux-saint-emilion-train/',tf),('idees/que-faire-a-bordeaux-quand-il-pleut','../bordeaux-saint-emilion-train/',tf)],
     'en':[('aquitaine/saint-emilion',E,te),('aquitaine/bordeaux',E,te),('ideas/bordeaux-on-a-sunday','../bordeaux-to-saint-emilion-train/',te),('ideas/bordeaux-airport-to-city-centre','../bordeaux-to-saint-emilion-train/',te),('ideas/bordeaux-rainy-day','../bordeaux-to-saint-emilion-train/',te)]},'2026-12-08')
