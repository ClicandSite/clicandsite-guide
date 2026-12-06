import sys; sys.path.insert(0,'/tmp/g')
from liens_util import add
N=' '
card={'fr':('idees/que-faire-a-antibes-le-dimanche','Antibes le dimanche','Marché, Picasso et Fort Carré ouverts.','vieil-antibes'),
      'en':('ideas/antibes-on-a-sunday','Antibes on a Sunday','Market, Picasso and Fort Carré open.','vieil-antibes')}
F='../../idees/que-faire-a-antibes-le-dimanche/'; E='../../ideas/antibes-on-a-sunday/'
tf='Vous êtes à Antibes un dimanche'+N+'? Voir <a href="{u}">que faire à Antibes le dimanche</a> (et pourquoi éviter le lundi).'
te='In Antibes on a Sunday? See <a href="{u}">things to do in Antibes on a Sunday</a> (and why to avoid Mondays).'
P=['antibes','vieil-antibes','musee-picasso-antibes','fort-carre','port-vauban','cap-d-antibes']
IN={'fr':[('cote-d-azur/'+x,F,tf) for x in P]+[('idees/que-faire-a-cannes-quand-il-pleut','../que-faire-a-antibes-le-dimanche/',tf)],
    'en':[('french-riviera/'+x,E,te) for x in P]+[('ideas/cannes-rainy-day','../antibes-on-a-sunday/',te)]}
add(card,IN,'2026-12-06')
