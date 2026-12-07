# Liens entrants des pages « Nice le dimanche » et « Cannes le dimanche » (07/12/2026, 19 h 47).
import sys; sys.path.insert(0,'/tmp/g')
from liens_util import add
N=' '
card={'fr':('idees/que-faire-a-nice-le-dimanche','Nice le dimanche','Saleya, Chagall et Matisse ouverts.','cours-saleya'),
      'en':('ideas/nice-on-a-sunday','Nice on a Sunday','Saleya, Chagall and Matisse open.','cours-saleya')}
F='../../idees/que-faire-a-nice-le-dimanche/'; E='../../ideas/nice-on-a-sunday/'
tf='Vous êtes à Nice un dimanche'+N+'? Voir <a href="{u}">que faire à Nice le dimanche</a> (marché, musées ouverts, et pourquoi éviter le mardi).'
te='In Nice on a Sunday? See <a href="{u}">things to do in Nice on a Sunday</a> (market, museums open, and why to avoid Tuesdays).'
P=['nice','vieux-nice','cours-saleya','musee-chagall','musee-matisse','colline-du-chateau']
add(card,{'fr':[('cote-d-azur/'+x,F,tf) for x in P]+[('idees/que-faire-a-nice-quand-il-pleut','../que-faire-a-nice-le-dimanche/',tf)],
          'en':[('french-riviera/'+x,E,te) for x in P]+[('ideas/nice-rainy-day','../nice-on-a-sunday/',te)]},'2026-12-07')
card={'fr':('idees/que-faire-a-cannes-le-dimanche','Cannes le dimanche','Forville, Suquet et bateaux d’hiver.','le-suquet'),
      'en':('ideas/cannes-on-a-sunday','Cannes on a Sunday','Forville, Suquet and winter boats.','le-suquet')}
F='../../idees/que-faire-a-cannes-le-dimanche/'; E='../../ideas/cannes-on-a-sunday/'
tf='Vous êtes à Cannes un dimanche'+N+'? Voir <a href="{u}">que faire à Cannes le dimanche</a> (marché Forville, Suquet, et les bateaux pour les îles en hiver).'
te='In Cannes on a Sunday? See <a href="{u}">things to do in Cannes on a Sunday</a> (Forville market, the Suquet, and island boats in winter).'
add(card,{'fr':[('cote-d-azur/'+x,F,tf) for x in ['cannes','le-suquet','marche-forville','iles-de-lerins','la-croisette']]+[('idees/que-faire-a-cannes-quand-il-pleut','../que-faire-a-cannes-le-dimanche/',tf)],
          'en':[('french-riviera/'+x,E,te) for x in ['cannes','le-suquet','marche-forville','lerins-islands','la-croisette']]+[('ideas/cannes-rainy-day','../cannes-on-a-sunday/',te)]},'2026-12-07')
