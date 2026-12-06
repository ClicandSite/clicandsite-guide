# Liens entrants des pages « quand il pleut » Avignon, Aix-en-Provence, Marseille (06/12/2026, 19 h 47).
import sys; sys.path.insert(0,'/tmp/g')
from liens_util import add
N=' '
def go(fr,en,nfr,nen,tfr,ten,ph,txf,txe,pages):
    F='../../'+fr+'/'; E='../../'+en+'/'
    IN={'fr':[('provence/'+p,F,tfr) for p in pages],'en':[('provence/'+p,E,ten) for p in pages]}
    add({'fr':(fr,nfr,txf,ph),'en':(en,nen,txe,ph)},IN,'2026-12-06')
go('idees/que-faire-a-avignon-quand-il-pleut','ideas/avignon-rainy-day','Avignon quand il pleut','Avignon on a rainy day',
   'Un jour de pluie à Avignon'+N+'? Voir <a href="{u}">que faire à Avignon quand il pleut</a> (palais des Papes, musées gratuits, horaires et jours de fermeture).',
   'A rainy day in Avignon? See <a href="{u}">things to do in Avignon when it rains</a> (Palais des Papes, free museums, hours and closing days).',
   'avignon','Palais des Papes et musées gratuits.','Palais des Papes and free museums.',
   ['avignon','isle-sur-la-sorgue','fontaine-de-vaucluse','arles'])
go('idees/que-faire-a-aix-en-provence-quand-il-pleut','ideas/aix-en-provence-rainy-day','Aix quand il pleut','Aix on a rainy day',
   'Un jour de pluie à Aix'+N+'? Voir <a href="{u}">que faire à Aix-en-Provence quand il pleut</a> (Caumont, Fondation Vasarely, musée Granet, horaires).',
   'A rainy day in Aix? See <a href="{u}">things to do in Aix-en-Provence when it rains</a> (Caumont, Fondation Vasarely, Musée Granet, hours).',
   'aix-en-provence','Caumont, Vasarely et Granet.','Caumont, Vasarely and Granet.',
   ['aix-en-provence','marseille','baux-de-provence'])
go('idees/que-faire-a-marseille-quand-il-pleut','ideas/marseille-rainy-day','Marseille quand il pleut','Marseille on a rainy day',
   'Un jour de pluie à Marseille'+N+'? Voir <a href="{u}">que faire à Marseille quand il pleut</a> (Cosquer, Mucem, musées gratuits, jours de fermeture).',
   'A rainy day in Marseille? See <a href="{u}">things to do in Marseille when it rains</a> (Cosquer, Mucem, free museums, closing days).',
   'marseille','Cosquer, Mucem et musées gratuits.','Cosquer, Mucem and free museums.',
   ['marseille','calanques','aix-en-provence'])
