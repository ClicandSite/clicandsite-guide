# Liens entrants « Nice → Èze en bus ou en train » (12/12/2026, 19 h 47).
import sys; sys.path.insert(0,'/tmp/g')
from liens_util import add
N='\xa0'
F='../../idees/nice-eze-bus-train/'; E='../../ideas/nice-to-eze-bus-train/'
tf='Sans voiture'+N+': voir <a href="{u}">comment aller de Nice à Èze en bus ou en train</a> (bus 82 en 25 minutes à 1,70'+N+'€, train jusqu’à Èze-sur-Mer, sentier Nietzsche).'
te='Without a car: see <a href="{u}">how to get from Nice to Èze by bus or train</a> (bus 82 in 25 minutes for €1.70, train to Èze-sur-Mer, Nietzsche path).'
add({'fr':('idees/nice-eze-bus-train','De Nice à Èze en bus ou en train','Bus 82 en 25 minutes, train et sentier Nietzsche.','eze'),
     'en':('ideas/nice-to-eze-bus-train','Nice to Èze by bus or train','Bus 82 in 25 minutes, train and Nietzsche path.','eze')},
    {'fr':[('cote-d-azur/eze',F,tf),('cote-d-azur/sentier-nietzsche',F,tf),('cote-d-azur/nice',F,tf),('idees/nice-monaco-train-bus','../nice-eze-bus-train/',tf),('idees/nice-villefranche-cap-ferrat','../nice-eze-bus-train/',tf)],
     'en':[('french-riviera/eze',E,te),('french-riviera/sentier-nietzsche',E,te),('french-riviera/nice',E,te),('ideas/nice-to-monaco-train-bus','../nice-to-eze-bus-train/',te),('ideas/nice-to-villefranche-cap-ferrat','../nice-to-eze-bus-train/',te)]},'2026-12-12')
