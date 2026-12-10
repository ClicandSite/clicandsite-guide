import sys; sys.path.insert(0,'/tmp/g')
from liens_util import add
N=' '
# Monaco
card={'fr':('idees/que-faire-a-monaco-le-dimanche','Monaco le dimanche','Musées, Jardin exotique et village de Noël.','port-hercule'),
      'en':('ideas/monaco-on-a-sunday','Monaco on a Sunday','Museums, Exotic Garden, Christmas village.','port-hercule')}
F='../../idees/que-faire-a-monaco-le-dimanche/'; E='../../ideas/monaco-on-a-sunday/'
tf='Vous êtes à Monaco un dimanche'+N+'? Voir <a href="{u}">que faire à Monaco le dimanche</a> (horaires d’hiver, musée gratuit, village de Noël).'
te='In Monaco on a Sunday? See <a href="{u}">things to do in Monaco on a Sunday</a> (winter hours, free museum, Christmas village).'
P=['monaco','musee-oceanographique','jardin-exotique-monaco','port-hercule','rocher-de-monaco','monte-carlo']
IN={'fr':[('cote-d-azur/'+x,F,tf) for x in P]+[('idees/que-faire-a-monaco-quand-il-pleut','../que-faire-a-monaco-le-dimanche/',tf)],
    'en':[('french-riviera/'+x,E,te) for x in P]+[('ideas/monaco-rainy-day','../monaco-on-a-sunday/',te)]}
add(card,IN,'2026-12-10')
# Marseille
card={'fr':('idees/que-faire-a-marseille-le-dimanche','Marseille le dimanche','Marché aux poissons, santons, Mucem.','marseille'),
      'en':('ideas/marseille-on-a-sunday','Marseille on a Sunday','Fish market, santons, Mucem.','marseille')}
F='../../idees/que-faire-a-marseille-le-dimanche/'; E='../../ideas/marseille-on-a-sunday/'
tf='Vous êtes à Marseille un dimanche'+N+'? Voir <a href="{u}">que faire à Marseille le dimanche</a> (et pourquoi éviter le lundi).'
te='In Marseille on a Sunday? See <a href="{u}">things to do in Marseille on a Sunday</a> (and why to avoid Mondays).'
IN={'fr':[('provence/marseille',F,tf),('provence/calanques',F,tf)]+[('idees/'+x,'../que-faire-a-marseille-le-dimanche/',tf) for x in ['que-faire-a-marseille-quand-il-pleut','marseille-cassis-train','marseille-aix-en-provence-train','aeroport-de-marseille-centre-ville']],
    'en':[('provence/marseille',E,te),('provence/calanques',E,te)]+[('ideas/'+x,'../marseille-on-a-sunday/',te) for x in ['marseille-rainy-day','marseille-to-cassis-train','marseille-to-aix-en-provence-train','marseille-airport-to-city-centre']]}
add(card,IN,'2026-12-10')
