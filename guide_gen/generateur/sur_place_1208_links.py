# Liens entrants « Paris le dimanche » et « Aéroport de Bâle-Mulhouse » (08/12/2026, 1 h 47).
import sys; sys.path.insert(0,'/tmp/g')
from liens_util import add
N=' '
F='../../idees/que-faire-a-paris-le-dimanche/'; E='../../ideas/paris-on-a-sunday/'
tf='Vous êtes à Paris un dimanche'+N+'? Voir <a href="{u}">que faire à Paris le dimanche</a> (marchés du matin, musées gratuits le premier dimanche, Marais).'
te='In Paris on a Sunday? See <a href="{u}">things to do in Paris on a Sunday</a> (morning markets, free museums on the first Sunday, the Marais).'
PF=['le-marais','bastille','musee-d-orsay','musee-picasso','musee-rodin','galeries-lafayette']
add({'fr':('idees/que-faire-a-paris-le-dimanche','Paris le dimanche','Marchés, musées et Marais ouverts.','le-marais'),
     'en':('ideas/paris-on-a-sunday','Paris on a Sunday','Markets, museums and the Marais.','le-marais')},
    {'fr':[('paris/'+x,F,tf) for x in PF]+[('idees/que-faire-a-paris-quand-il-pleut','../que-faire-a-paris-le-dimanche/',tf)],
     'en':[('paris/'+x,E,te) for x in PF]+[('ideas/paris-rainy-day','../paris-on-a-sunday/',te)]},'2026-12-08')
F='../../idees/aeroport-de-bale-mulhouse-colmar/'; E='../../ideas/basel-mulhouse-airport-to-colmar/'
tf='Vous atterrissez à Bâle-Mulhouse'+N+'? Voir <a href="{u}">comment aller de l’EuroAirport à Colmar, Mulhouse ou Strasbourg</a> (bus 11 puis train, horaires et prix).'
te='Landing at Basel-Mulhouse? See <a href="{u}">how to get from EuroAirport to Colmar, Mulhouse or Strasbourg</a> (bus 11 then train, times and fares).'
add({'fr':('idees/aeroport-de-bale-mulhouse-colmar','De l’aéroport de Bâle-Mulhouse à Colmar','Bus 11 et train : durée et prix.','colmar'),
     'en':('ideas/basel-mulhouse-airport-to-colmar','Basel-Mulhouse airport to Colmar','Bus 11 and train: times and fares.','colmar')},
    {'fr':[('alsace/colmar',F,tf),('alsace/mulhouse',F,tf),('idees/marches-de-noel-colmar-horaires','../aeroport-de-bale-mulhouse-colmar/',tf),('idees/marches-de-noel-alsace','../aeroport-de-bale-mulhouse-colmar/',tf),('idees/aeroport-de-strasbourg-centre-ville','../aeroport-de-bale-mulhouse-colmar/',tf)],
     'en':[('alsace/colmar',E,te),('alsace/mulhouse',E,te),('ideas/colmar-christmas-market-hours','../basel-mulhouse-airport-to-colmar/',te),('ideas/alsace-christmas-markets','../basel-mulhouse-airport-to-colmar/',te),('ideas/strasbourg-airport-to-city-centre','../basel-mulhouse-airport-to-colmar/',te)]},'2026-12-08')
