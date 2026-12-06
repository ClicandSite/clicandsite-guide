import sys; sys.path.insert(0,'/tmp/g')
from liens_util import add
N=' '
card={'fr':('idees/que-faire-a-menton-le-dimanche','Menton le dimanche','Marché, musée Cocteau et jardins ouverts.','menton'),
      'en':('ideas/menton-on-a-sunday','Menton on a Sunday','Market, Cocteau museum and gardens open.','menton')}
F='../../idees/que-faire-a-menton-le-dimanche/'; E='../../ideas/menton-on-a-sunday/'
tf='Vous êtes à Menton un dimanche'+N+'? Voir <a href="{u}">que faire à Menton le dimanche</a> (et pourquoi éviter le mardi).'
te='In Menton on a Sunday? See <a href="{u}">things to do in Menton on a Sunday</a> (and why to avoid Tuesdays).'
IN={'fr':[('cote-d-azur/'+x,F,tf) for x in ['menton','fete-du-citron-menton','roquebrune-cap-martin']]+[('idees/que-faire-a-monaco-quand-il-pleut','../que-faire-a-menton-le-dimanche/',tf)],
    'en':[('french-riviera/'+x,E,te) for x in ['menton','lemon-festival-menton','roquebrune-cap-martin']]+[('ideas/monaco-rainy-day','../menton-on-a-sunday/',te)]}
add(card,IN,'2026-12-06')
