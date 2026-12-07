# Liens entrants des pages « aéroport CDG / Orly → Paris » (07/12/2026, 1 h 47).
import sys; sys.path.insert(0,'/tmp/g')
from liens_util import add
N=' '
C={'fr':'idees/aeroport-cdg-roissy-paris','en':'ideas/cdg-airport-to-paris'}
O={'fr':'idees/aeroport-d-orly-paris','en':'ideas/orly-airport-to-paris'}
TF='Vous arrivez en avion'+N+'? Voir <a href="{u}">comment aller de l’aéroport CDG à Paris</a> et <a href="../../'+O['fr']+'/">depuis l’aéroport d’Orly</a> (RER, métro, bus, taxi et prix).'
TE='Arriving by plane? See <a href="{u}">how to get from CDG airport to Paris</a> and <a href="../../'+O['en']+'/">from Orly airport</a> (train, metro, bus, taxi and fares).'
PF=['paris/chatelet-les-halles','paris/notre-dame','paris/quartier-latin','paris/noel-a-paris','idees/que-faire-a-paris-quand-il-pleut','idees/paris-25-decembre-1er-janvier']
PE=['paris/chatelet-les-halles','paris/notre-dame','paris/latin-quarter','paris/christmas-in-paris','ideas/paris-rainy-day','ideas/paris-christmas-day-new-years-day']
add({'fr':(C['fr'],'De l’aéroport CDG à Paris','RER B, bus 350/351, taxi : prix.','arc-de-triomphe'),'en':(C['en'],'CDG airport to Paris','RER B, buses 350/351, taxi: fares.','arc-de-triomphe')},
    {'fr':[(p,'../../'+C['fr']+'/',TF) for p in PF],'en':[(p,'../../'+C['en']+'/',TE) for p in PE]},'2026-12-07')
add({'fr':(O['fr'],'De l’aéroport d’Orly à Paris','Métro 14, Orlyval, tram, taxi : prix.','chatelet-les-halles'),'en':(O['en'],'Orly airport to Paris','Metro 14, Orlyval, tram, taxi: fares.','chatelet-les-halles')},{'fr':[],'en':[]},'2026-12-07')
