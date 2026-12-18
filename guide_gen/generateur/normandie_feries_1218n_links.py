# Liens entrants Normandie 25 décembre / 1er janvier (18/12/2026, 1 h 47).
import sys; sys.path.insert(0,'/tmp/g')
from liens_util import add
N='\xa0'
tf='Vous êtes en Normandie pendant les fêtes'+N+'? Voir <a href="{u}">ce qui est ouvert le 25'+N+'décembre et le 1er'+N+'janvier</a> (Mont-Saint-Michel, Honfleur, Caen, Rouen…).'
te='In Normandy over the holidays? See <a href="{u}">what is open on Christmas Day and New Year’s Day</a> (Mont-Saint-Michel, Honfleur, Caen, Rouen…).'
sf='normandie-25-decembre-1er-janvier'; se='normandy-christmas-day-new-years-day'
A=['mont-saint-michel','honfleur','caen','rouen','bayeux','plages-du-debarquement','etretat']
add({'fr':('idees/'+sf,'Normandie le 25 décembre','Ce qui reste ouvert à Noël et au 1er janvier.','mont-saint-michel'),'en':('ideas/'+se,'Normandy on Christmas Day','What stays open on 25 December and 1 January.','mont-saint-michel')},
 {'fr':[('normandie/'+a,'../../idees/'+sf+'/',tf) for a in A]+[('idees/'+x,'../'+sf+'/',tf) for x in ('paris-mont-saint-michel-train','paris-caen-train','vacances-de-noel-2026')],
  'en':[('normandy/'+a,'../../ideas/'+se+'/',te) for a in A]+[('ideas/'+x,'../'+se+'/',te) for x in ('paris-to-mont-saint-michel-train','paris-to-caen-train','christmas-holidays-2026')]},'2026-12-18')
