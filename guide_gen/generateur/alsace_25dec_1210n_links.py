# Liens entrants de la page « Strasbourg et Colmar le 25 décembre » (10/12/2026, 1 h 47).
import sys; sys.path.insert(0,'/tmp/g')
from liens_util import add
N=' '
A={'fr':'idees/strasbourg-colmar-25-decembre','en':'ideas/strasbourg-colmar-christmas-day'}
TF='Le 25 décembre'+N+'? Le marché de Strasbourg est fermé, ceux de Colmar ouvrent de 10'+N+'h à 20'+N+'h'+N+': voir <a href="{u}">ce qui est ouvert à Strasbourg et Colmar du 24 décembre au 1er janvier</a>.'
TE='On 25 December? The Strasbourg market is closed, while Colmar’s open from 10am to 8pm: see <a href="{u}">what is open in Strasbourg and Colmar from 24 December to 1 January</a>.'
PF=['alsace/strasbourg','alsace/colmar','idees/marches-de-noel-alsace','idees/marches-de-noel-colmar-horaires','idees/que-faire-a-strasbourg-quand-il-pleut','idees/vacances-de-noel-2026']
PE=['alsace/strasbourg','alsace/colmar','ideas/alsace-christmas-markets','ideas/colmar-christmas-market-hours','ideas/strasbourg-rainy-day','ideas/christmas-holidays-2026']
add({'fr':(A['fr'],'Strasbourg et Colmar le 25 décembre','Ce qui est ouvert, jour par jour.','colmar'),'en':(A['en'],'Strasbourg and Colmar on Christmas Day','What is open, day by day.','colmar')},
    {'fr':[(p,'../../'+A['fr']+'/',TF) for p in PF],'en':[(p,'../../'+A['en']+'/',TE) for p in PE]},'2026-12-10')
