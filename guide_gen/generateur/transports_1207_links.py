# Liens entrants des pages « Nice → Monaco » et « aéroport de Bordeaux → centre » + correction tram A → tram F sur aquitaine/bordeaux (07/12/2026, 7 h 47).
import sys; sys.path.insert(0,'/tmp/g')
from liens_util import add, R
N=' '
NM={'fr':'idees/nice-monaco-train-bus','en':'ideas/nice-to-monaco-train-bus'}
BX={'fr':'idees/aeroport-de-bordeaux-centre-ville','en':'ideas/bordeaux-airport-to-city-centre'}
# correction : le tram A ne dessert plus l'aéroport depuis le 6/12/2025 (bordeaux.aeroport.fr, bordeaux.fr)
for l,old,new in (('fr','<p>L’aéroport de Bordeaux-Mérignac est relié au centre par le tram A.</p>','<p>L’aéroport de Bordeaux-Mérignac est relié au centre par la ligne F du tram depuis le 6'+N+'décembre 2025'+N+': environ 35 minutes jusqu’à l’arrêt Hôtel de Ville, 1,90'+N+'€ le voyage (voir <a href="../../idees/aeroport-de-bordeaux-centre-ville/">de l’aéroport au centre-ville</a>).</p>'),
                  ('en','<p>Bordeaux-Mérignac airport is linked to the centre by tram A.</p>','<p>Bordeaux-Mérignac airport has been linked to the centre by tram line F since 6 December 2025: about 35 minutes to the Hôtel de Ville stop, €1.90 per journey (see <a href="../../ideas/bordeaux-airport-to-city-centre/">from the airport to the city centre</a>).</p>')):
    f=R[l]+'aquitaine/bordeaux/index.html'; s=open(f).read()
    if old in s: s=s.replace(old,new); open(f,'w').write(s); print('tram F',l)
TF='Vous venez de Nice'+N+'? Voir <a href="{u}">comment aller de Nice à Monaco en train ou en bus</a> (durée, prix, dernier train, bus 600 et 602).'
TE='Coming from Nice? See <a href="{u}">how to get from Nice to Monaco by train or bus</a> (journey time, fares, last train, buses 600 and 602).'
PF=['cote-d-azur/monaco','cote-d-azur/monte-carlo','cote-d-azur/port-hercule','cote-d-azur/eze','cote-d-azur/nice','idees/que-faire-a-monaco-quand-il-pleut','idees/aeroport-de-nice-monaco-antibes-cannes']
PE=['french-riviera/monaco','french-riviera/monte-carlo','french-riviera/port-hercule','french-riviera/eze','french-riviera/nice','ideas/monaco-rainy-day','ideas/nice-airport-to-monaco-antibes-cannes']
add({'fr':(NM['fr'],'De Nice à Monaco','Train, bus 600 et 602 : durée et prix.','monaco'),'en':(NM['en'],'Nice to Monaco','Train, buses 600 and 602: times and fares.','monaco')},
    {'fr':[(p,'../../'+NM['fr']+'/',TF) for p in PF],'en':[(p,'../../'+NM['en']+'/',TE) for p in PE]},'2026-12-07')
TF='Vous arrivez en avion'+N+'? Voir <a href="{u}">comment aller de l’aéroport de Bordeaux au centre-ville</a> (tram F, navette pour la gare, prix et horaires).'
TE='Flying in? See <a href="{u}">how to get from Bordeaux airport to the city centre</a> (tram F, station shuttle, fares and hours).'
PF=['aquitaine/bordeaux','aquitaine/saint-emilion','aquitaine/dune-du-pilat','idees/que-faire-a-bordeaux-quand-il-pleut']
PE=['aquitaine/bordeaux','aquitaine/saint-emilion','aquitaine/dune-du-pilat','ideas/bordeaux-rainy-day']
add({'fr':(BX['fr'],'De l’aéroport de Bordeaux au centre','Tram F et navette : durée et prix.','bordeaux'),'en':(BX['en'],'Bordeaux airport to the centre','Tram F and shuttle: times and fares.','bordeaux')},
    {'fr':[(p,'../../'+BX['fr']+'/',TF) for p in PF],'en':[(p,'../../'+BX['en']+'/',TE) for p in PE]},'2026-12-07')
