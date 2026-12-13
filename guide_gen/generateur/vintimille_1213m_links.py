# Liens entrants « Nice / Menton → Vintimille en train » (13/12/2026, 7 h 47).
import sys; sys.path.insert(0,'/tmp/g')
from liens_util import add
N='\xa0'
F='../../idees/nice-menton-vintimille-train/'; E='../../ideas/nice-to-ventimiglia-train/'
tf='Le vendredi, voir <a href="{u}">comment aller au marché de Vintimille en train</a> (TER direct, 11'+N+'min depuis Menton, 56'+N+'min depuis Nice).'
te='On Fridays, see <a href="{u}">how to get to the Ventimiglia market by train</a> (direct TER, 11 min from Menton, 56 min from Nice).'
add({'fr':('idees/nice-menton-vintimille-train','De Nice à Vintimille en train','Le TER direct et le marché du vendredi.','menton'),
     'en':('ideas/nice-to-ventimiglia-train','Nice to Ventimiglia by train','The direct TER and the Friday market.','menton')},
    {'fr':[('cote-d-azur/menton',F,tf),('cote-d-azur/monaco',F,tf),('idees/nice-menton-train','../nice-menton-vintimille-train/',tf),('idees/que-faire-a-menton-le-dimanche','../nice-menton-vintimille-train/',tf),('idees/nice-monaco-train-bus','../nice-menton-vintimille-train/',tf)],
     'en':[('french-riviera/menton',E,te),('french-riviera/monaco',E,te),('ideas/nice-to-menton-train','../nice-to-ventimiglia-train/',te),('ideas/menton-on-a-sunday','../nice-to-ventimiglia-train/',te),('ideas/nice-to-monaco-train-bus','../nice-to-ventimiglia-train/',te)]},'2026-12-13')
