# Liens entrants des pages « aéroport de Marseille / Beauvais / Strasbourg » (07/12/2026, 13 h 47).
import sys; sys.path.insert(0,'/tmp/g')
from liens_util import add
N=' '
M={'fr':'idees/aeroport-de-marseille-centre-ville','en':'ideas/marseille-airport-to-city-centre'}
B={'fr':'idees/aeroport-de-beauvais-paris','en':'ideas/beauvais-airport-to-paris'}
S={'fr':'idees/aeroport-de-strasbourg-centre-ville','en':'ideas/strasbourg-airport-to-city-centre'}
TF='Vous arrivez en avion'+N+'? Voir <a href="{u}">comment aller de l’aéroport de Marseille au centre-ville</a> (navette A1 pour la gare Saint-Charles, navette A2 pour Aix, prix et horaires).'
TE='Flying in? See <a href="{u}">how to get from Marseille airport to the city centre</a> (A1 shuttle to Saint-Charles station, A2 shuttle to Aix, fares and hours).'
PF=['provence/marseille','provence/calanques','provence/aix-en-provence','idees/que-faire-a-marseille-quand-il-pleut','idees/que-faire-a-aix-en-provence-quand-il-pleut']
PE=['provence/marseille','provence/calanques','provence/aix-en-provence','ideas/marseille-rainy-day','ideas/aix-en-provence-rainy-day']
add({'fr':(M['fr'],'De l’aéroport de Marseille au centre','Navettes A1 et A2 : durée et prix.','marseille'),'en':(M['en'],'Marseille airport to the centre','A1 and A2 shuttles: times and fares.','marseille')},
    {'fr':[(p,'../../'+M['fr']+'/',TF) for p in PF],'en':[(p,'../../'+M['en']+'/',TE) for p in PE]},'2026-12-07')
TF='Vous atterrissez à Beauvais'+N+'? Voir <a href="{u}">comment aller de l’aéroport de Beauvais à Paris</a> (navette Aérobus, prix et horaires).'
TE='Landing at Beauvais? See <a href="{u}">how to get from Beauvais airport to Paris</a> (Aérobus shuttle, fares and hours).'
PF=['paris/arc-de-triomphe','paris/la-villette','paris/champs-elysees','idees/aeroport-cdg-roissy-paris','idees/aeroport-d-orly-paris']
PE=['paris/arc-de-triomphe','paris/la-villette','paris/champs-elysees','ideas/cdg-airport-to-paris','ideas/orly-airport-to-paris']
add({'fr':(B['fr'],'De l’aéroport de Beauvais à Paris','La navette Aérobus : durée et prix.','paris'),'en':(B['en'],'Beauvais airport to Paris','The Aérobus shuttle: times and fares.','paris')},
    {'fr':[(p,'../../'+B['fr']+'/',TF) for p in PF],'en':[(p,'../../'+B['en']+'/',TE) for p in PE]},'2026-12-07')
TF='Vous arrivez en avion'+N+'? Voir <a href="{u}">comment aller de l’aéroport de Strasbourg au centre-ville</a> (train en 8 à 9 minutes, billet combiné train + tram).'
TE='Flying in? See <a href="{u}">how to get from Strasbourg airport to the city centre</a> (train in 8 to 9 minutes, train + tram combined ticket).'
PF=['alsace/strasbourg','alsace/colmar','idees/que-faire-a-strasbourg-quand-il-pleut','idees/marches-de-noel-alsace']
PE=['alsace/strasbourg','alsace/colmar','ideas/strasbourg-rainy-day','ideas/alsace-christmas-markets']
add({'fr':(S['fr'],'De l’aéroport de Strasbourg au centre','Le train en 9 minutes : billets et prix.','strasbourg'),'en':(S['en'],'Strasbourg airport to the centre','The 9-minute train: tickets and fares.','strasbourg')},
    {'fr':[(p,'../../'+S['fr']+'/',TF) for p in PF],'en':[(p,'../../'+S['en']+'/',TE) for p in PE]},'2026-12-07')
