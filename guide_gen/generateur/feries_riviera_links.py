import sys; sys.path.insert(0,'/tmp/g')
from liens_util import add
N=' '
card={'fr':('idees/cote-d-azur-25-decembre-1er-janvier','Côte d’Azur : 25 décembre et 1er janvier','Ce qui est ouvert à Nice, Cannes, Monaco.','noel-riviera'),
      'en':('ideas/french-riviera-christmas-day-new-years-day','Riviera: Christmas and New Year’s Day','What is open in Nice, Cannes, Monaco.','noel-riviera')}
F='../../idees/cote-d-azur-25-decembre-1er-janvier/'; E='../../ideas/french-riviera-christmas-day-new-years-day/'
tf='Le 25 décembre ou le 1er janvier'+N+'? Voir <a href="{u}">ce qui est ouvert à Nice, Cannes et Monaco pendant les fêtes</a>.'
te='On 25 December or 1 January? See <a href="{u}">what is open in Nice, Cannes and Monaco over the holidays</a>.'
IN={'fr':[(x,F,tf) for x in ['cote-d-azur/noel-cote-d-azur','cote-d-azur/nice','cote-d-azur/cannes','cote-d-azur/musee-chagall','cote-d-azur/musee-matisse','cote-d-azur/musee-oceanographique']]+[('idees/reveillon-cote-d-azur','../cote-d-azur-25-decembre-1er-janvier/',tf)],
    'en':[(x,E,te) for x in ['french-riviera/christmas-french-riviera','french-riviera/nice','french-riviera/cannes','french-riviera/musee-chagall','french-riviera/musee-matisse','french-riviera/musee-oceanographique']]+[('ideas/new-years-eve-french-riviera','../french-riviera-christmas-day-new-years-day/',te)]}
add(card,IN,'2026-12-06')
