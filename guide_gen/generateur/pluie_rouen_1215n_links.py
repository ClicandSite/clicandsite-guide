# Liens entrants « Que faire à Rouen quand il pleut » (15/12/2026, 1 h 47).
import sys; sys.path.insert(0,'/tmp/g')
from liens_util import add
N='\xa0'
tf='Un jour de pluie à Rouen'+N+'? Voir <a href="{u}">que faire à Rouen quand il pleut</a> (musées, horaires et jours de fermeture).'
te='A rainy day in Rouen? See <a href="{u}">things to do in Rouen when it rains</a> (museums, opening hours and closing days).'
add({'fr':('idees/que-faire-a-rouen-quand-il-pleut','Rouen quand il pleut','Musées, horaires et jours de fermeture.','rouen'),
     'en':('ideas/rouen-rainy-day','Rouen on a rainy day','Museums, opening hours and closing days.','rouen')},
    {'fr':[('normandie/rouen','../../idees/que-faire-a-rouen-quand-il-pleut/',tf),('idees/paris-rouen-train','../que-faire-a-rouen-quand-il-pleut/',tf),('normandie/honfleur','../../idees/que-faire-a-rouen-quand-il-pleut/',tf),('normandie/etretat','../../idees/que-faire-a-rouen-quand-il-pleut/',tf),('idees/marches-de-noel-france','../que-faire-a-rouen-quand-il-pleut/',tf)],
     'en':[('normandy/rouen','../../ideas/rouen-rainy-day/',te),('ideas/paris-to-rouen-train','../rouen-rainy-day/',te),('normandy/honfleur','../../ideas/rouen-rainy-day/',te),('normandy/etretat','../../ideas/rouen-rainy-day/',te),('ideas/christmas-markets-france','../rouen-rainy-day/',te)]},'2026-12-15')
