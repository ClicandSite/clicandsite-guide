# Liens entrants « Que faire à Colmar quand il pleut » (13/12/2026, 19 h 47).
import sys; sys.path.insert(0,'/tmp/g')
from liens_util import add
N='\xa0'
F='../../idees/que-faire-a-colmar-quand-il-pleut/'; E='../../ideas/colmar-rainy-day/'
tf='Un jour de pluie à Colmar'+N+'? Voir <a href="{u}">que faire à Colmar quand il pleut</a> (musées, horaires et jours de fermeture).'
te='A rainy day in Colmar? See <a href="{u}">things to do in Colmar when it rains</a> (museums, opening hours and closing days).'
add({'fr':('idees/que-faire-a-colmar-quand-il-pleut','Colmar quand il pleut','Musées, horaires et jours de fermeture.','colmar'),
     'en':('ideas/colmar-rainy-day','Colmar on a rainy day','Museums, opening hours and closing days.','colmar')},
    {'fr':[('alsace/colmar',F,tf),('idees/marches-de-noel-colmar-horaires','../que-faire-a-colmar-quand-il-pleut/',tf),('idees/que-faire-a-strasbourg-quand-il-pleut','../que-faire-a-colmar-quand-il-pleut/',tf),('idees/strasbourg-colmar-train','../que-faire-a-colmar-quand-il-pleut/',tf),('idees/strasbourg-colmar-25-decembre','../que-faire-a-colmar-quand-il-pleut/',tf),('idees/paris-colmar-train','../que-faire-a-colmar-quand-il-pleut/',tf)],
     'en':[('alsace/colmar',E,te),('ideas/colmar-christmas-market-hours','../colmar-rainy-day/',te),('ideas/strasbourg-rainy-day','../colmar-rainy-day/',te),('ideas/strasbourg-to-colmar-train','../colmar-rainy-day/',te),('ideas/strasbourg-colmar-christmas-day','../colmar-rainy-day/',te),('ideas/paris-to-colmar-train','../colmar-rainy-day/',te)]},'2026-12-13')
