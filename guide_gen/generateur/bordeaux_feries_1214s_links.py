# Liens entrants de la page « Bordeaux le 25 décembre et le 1er janvier » (14/12/2026, 19 h 47).
import sys; sys.path.insert(0,'/tmp/g')
from liens_util import add
N=' '
A={'fr':'idees/bordeaux-25-decembre-1er-janvier','en':'ideas/bordeaux-christmas-day-new-years-day'}
TF='À Bordeaux pendant les fêtes'+N+'? Le marché de Noël est ouvert le 25 décembre, les musées de la Ville sont fermés'+N+': voir <a href="{u}">ce qui est ouvert à Bordeaux du 24 décembre au 1er janvier</a>.'
TE='In Bordeaux over the holidays? The Christmas market is open on 25 December, the city museums are closed: see <a href="{u}">what is open in Bordeaux from 24 December to 1 January</a>.'
PF=['aquitaine/bordeaux','idees/que-faire-a-bordeaux-le-dimanche','idees/que-faire-a-bordeaux-quand-il-pleut','idees/aeroport-de-bordeaux-centre-ville','idees/vacances-de-noel-2026','idees/marches-de-noel-france']
PE=['aquitaine/bordeaux','ideas/bordeaux-on-a-sunday','ideas/bordeaux-rainy-day','ideas/bordeaux-airport-to-city-centre','ideas/christmas-holidays-2026','ideas/christmas-markets-france']
add({'fr':(A['fr'],'Bordeaux le 25 décembre','Ce qui est ouvert, jour par jour.','bordeaux'),'en':(A['en'],'Bordeaux on Christmas Day','What is open, day by day.','bordeaux')},
    {'fr':[(p,'../../'+A['fr']+'/',TF) for p in PF],'en':[(p,'../../'+A['en']+'/',TE) for p in PE]},'2026-12-14')
