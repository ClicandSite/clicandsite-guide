# Liens entrants « aéroport de Biarritz → Bayonne, Saint-Jean-de-Luz » (19/12/2026, 1 h 47).
import sys; sys.path.insert(0,'/tmp/g')
from liens_util import add
N='\xa0'
sf='aeroport-de-biarritz-bayonne-saint-jean-de-luz'; se='biarritz-airport-to-bayonne-saint-jean-de-luz'
tf='Vous arrivez en avion'+N+'? Voir <a href="{u}">comment aller de l’aéroport de Biarritz à Biarritz, Bayonne et Saint-Jean-de-Luz</a> (bus Txik Txak, horaires et prix).'
te='Flying in? See <a href="{u}">how to get from Biarritz airport to Biarritz, Bayonne and Saint-Jean-de-Luz</a> (Txik Txak buses, hours and fares).'
A=['biarritz','bayonne','saint-jean-de-luz','hendaye']
add({'fr':('idees/'+sf,'De l’aéroport de Biarritz en ville','Bus pour Bayonne, Biarritz et Saint-Jean-de-Luz.','biarritz'),'en':('ideas/'+se,'Biarritz airport to town','Buses to Bayonne, Biarritz and Saint-Jean-de-Luz.','biarritz')},
 {'fr':[('pays-basque/'+a,'../../idees/'+sf+'/',tf) for a in A]+[('idees/'+x,'../'+sf+'/',tf) for x in ('que-faire-a-biarritz-quand-il-pleut','pays-basque-25-decembre-1er-janvier')],
  'en':[('basque-country/'+a,'../../ideas/'+se+'/',te) for a in A]+[('ideas/'+x,'../'+se+'/',te) for x in ('biarritz-rainy-day','basque-country-christmas-day-new-years-day')]},'2026-12-19')
