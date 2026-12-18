# Liens entrants Pays basque 25 décembre / 1er janvier (18/12/2026, 7 h 47).
import sys; sys.path.insert(0,'/tmp/g')
from liens_util import add
N='\xa0'
tf='Vous êtes au Pays basque pendant les fêtes'+N+'? Voir <a href="{u}">ce qui est ouvert le 25'+N+'décembre et le 1er'+N+'janvier</a> (Biarritz, Bayonne, Sare…).'
te='In the Basque Country over the holidays? See <a href="{u}">what is open on Christmas Day and New Year’s Day</a> (Biarritz, Bayonne, Sare…).'
sf='pays-basque-25-decembre-1er-janvier'; se='basque-country-christmas-day-new-years-day'
A=['biarritz','bayonne','saint-jean-de-luz','sare','espelette']
add({'fr':('idees/'+sf,'Pays basque le 25 décembre','Ce qui reste ouvert à Noël et au 1er janvier.','biarritz'),'en':('ideas/'+se,'Basque Country on Christmas Day','What stays open on 25 December and 1 January.','biarritz')},
 {'fr':[('pays-basque/'+a,'../../idees/'+sf+'/',tf) for a in A]+[('idees/'+x,'../'+sf+'/',tf) for x in ('que-faire-a-biarritz-quand-il-pleut','que-faire-a-bayonne-quand-il-pleut','vacances-de-noel-2026')],
  'en':[('basque-country/'+a,'../../ideas/'+se+'/',te) for a in A]+[('ideas/'+x,'../'+se+'/',te) for x in ('biarritz-rainy-day','bayonne-rainy-day','christmas-holidays-2026')]},'2026-12-18')
