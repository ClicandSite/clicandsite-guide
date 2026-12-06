# Liens entrants des pages « quand il pleut » Bordeaux, Biarritz, Bayonne (06/12/2026, 13 h 47).
import sys; sys.path.insert(0,'/tmp/g')
from liens_util import add
N=' '
def go(fr,en,nfr,nen,tfr,ten,ph,txf,txe,frp,enp,hubfr,huben,ideasfr,ideasen):
    F='../../'+fr+'/'; E='../../'+en+'/'
    IN={'fr':[(p,F,tfr) for p in frp]+[(hubfr,'../'+fr+'/',tfr)]+[('idees/'+x,'../'+fr.split('/')[1]+'/',tfr) for x in ideasfr],
        'en':[(p,E,ten) for p in enp]+[(huben,'../'+en+'/',ten)]+[('ideas/'+x,'../'+en.split('/')[1]+'/',ten) for x in ideasen]}
    add({'fr':(fr,nfr,txf,ph),'en':(en,nen,txe,ph)},IN,'2026-12-06')
go('idees/que-faire-a-bordeaux-quand-il-pleut','ideas/bordeaux-rainy-day','Bordeaux quand il pleut','Bordeaux on a rainy day',
   'Un jour de pluie à Bordeaux'+N+'? Voir <a href="{u}">que faire à Bordeaux quand il pleut</a> (Cité du Vin, musées, horaires et jours de fermeture).',
   'A rainy day in Bordeaux? See <a href="{u}">things to do in Bordeaux when it rains</a> (Cité du Vin, museums, hours and closing days).',
   'bordeaux','Cité du Vin, musées et jours de fermeture.','Cité du Vin, museums and closing days.',
   ['aquitaine/bordeaux','aquitaine/saint-emilion','aquitaine/dune-du-pilat'],['aquitaine/bordeaux','aquitaine/saint-emilion','aquitaine/dune-du-pilat'],'aquitaine','aquitaine',[],[])
go('idees/que-faire-a-biarritz-quand-il-pleut','ideas/biarritz-rainy-day','Biarritz quand il pleut','Biarritz on a rainy day',
   'Un jour de pluie à Biarritz'+N+'? Voir <a href="{u}">que faire à Biarritz quand il pleut</a> (Aquarium, Cité de l’Océan, horaires et prix).',
   'A rainy day in Biarritz? See <a href="{u}">things to do in Biarritz when it rains</a> (Aquarium, Cité de l’Océan, hours and prices).',
   'biarritz','Aquarium, Cité de l’Océan, horaires d’hiver.','Aquarium, Cité de l’Océan, winter hours.',
   ['pays-basque/biarritz','pays-basque/saint-jean-de-luz','pays-basque/hendaye'],['basque-country/biarritz','basque-country/saint-jean-de-luz','basque-country/hendaye'],'pays-basque','basque-country',[],[])
go('idees/que-faire-a-bayonne-quand-il-pleut','ideas/bayonne-rainy-day','Bayonne quand il pleut','Bayonne on a rainy day',
   'Un jour de pluie à Bayonne'+N+'? Voir <a href="{u}">que faire à Bayonne quand il pleut</a> (Musée basque, musée Bonnat-Helleu, horaires).',
   'A rainy day in Bayonne? See <a href="{u}">things to do in Bayonne when it rains</a> (Basque Museum, Bonnat-Helleu Museum, hours).',
   'bayonne','Musées, cathédrale et chocolat.','Museums, cathedral and chocolate.',
   ['pays-basque/bayonne','pays-basque/espelette','pays-basque/ainhoa'],['basque-country/bayonne','basque-country/espelette','basque-country/ainhoa'],'pays-basque','basque-country',[],[])
