# Liens entrants des 3 pages du 06/12/2026 (7 h 47) + correction marché gourmand de Colmar (Montagne-Verte, pas place Rapp — jds.fr + evous.fr).
import sys; sys.path.insert(0,'/tmp/g')
from liens_util import add
N=' '
# Strasbourg pluie
tf='Un jour de pluie à Strasbourg'+N+'? Voir <a href="{u}">que faire à Strasbourg quand il pleut</a> (musées, horaires et jours de fermeture).'
te='A rainy day in Strasbourg? See <a href="{u}">things to do in Strasbourg when it rains</a> (museums, hours and closing days).'
F='../../idees/que-faire-a-strasbourg-quand-il-pleut/'; E='../../ideas/strasbourg-rainy-day/'
add({'fr':('idees/que-faire-a-strasbourg-quand-il-pleut','Strasbourg quand il pleut','Cathédrale, musées et horaires d’hiver.','strasbourg'),
     'en':('ideas/strasbourg-rainy-day','Strasbourg on a rainy day','Cathedral, museums and winter hours.','strasbourg')},
 {'fr':[('alsace/'+x,F,tf) for x in ['strasbourg','obernai']]+[('alsace','../idees/que-faire-a-strasbourg-quand-il-pleut/',tf)]+[('idees/'+x,'../que-faire-a-strasbourg-quand-il-pleut/',tf) for x in ['marches-de-noel-alsace','marches-de-noel-france','marches-de-noel-colmar-horaires']],
  'en':[('alsace/'+x,E,te) for x in ['strasbourg','obernai']]+[('alsace','../ideas/strasbourg-rainy-day/',te)]+[('ideas/'+x,'../strasbourg-rainy-day/',te) for x in ['alsace-christmas-markets','christmas-markets-france','colmar-christmas-market-hours']]},'2026-12-06')
# Colmar horaires
tf='Sur place à Colmar'+N+'? Voir <a href="{u}">les horaires des marchés de Noël de Colmar</a> et que faire s’il pleut.'
te='In Colmar now? See <a href="{u}">the Colmar Christmas market opening hours</a> and what to do if it rains.'
F='../../idees/marches-de-noel-colmar-horaires/'; E='../../ideas/colmar-christmas-market-hours/'
add({'fr':('idees/marches-de-noel-colmar-horaires','Horaires des marchés de Colmar','Heures du jour et visites s’il pleut.','colmar'),
     'en':('ideas/colmar-christmas-market-hours','Colmar market hours','Today’s hours and rainy-day visits.','colmar')},
 {'fr':[('alsace/'+x,F,tf) for x in ['colmar','riquewihr','kaysersberg','eguisheim','haut-koenigsbourg']]+[('idees/marches-de-noel-alsace','../marches-de-noel-colmar-horaires/',tf)],
  'en':[('alsace/'+x,E,te) for x in ['colmar','riquewihr','kaysersberg','eguisheim','haut-koenigsbourg']]+[('ideas/alsace-christmas-markets','../colmar-christmas-market-hours/',te)]},'2026-12-06')
# Aéroport de Nice
tf='Vous arrivez en avion'+N+'? Voir <a href="{u}">comment aller de l’aéroport de Nice à Nice, Monaco, Antibes ou Cannes</a> (tram, bus, prix).'
te='Flying in? See <a href="{u}">how to get from Nice airport to Nice, Monaco, Antibes or Cannes</a> (tram, buses, fares).'
F='../../idees/aeroport-de-nice-monaco-antibes-cannes/'; E='../../ideas/nice-airport-to-monaco-antibes-cannes/'
add({'fr':('idees/aeroport-de-nice-monaco-antibes-cannes','Depuis l’aéroport de Nice','Tram et bus pour Monaco, Antibes, Cannes.','promenade-des-anglais'),
     'en':('ideas/nice-airport-to-monaco-antibes-cannes','From Nice airport','Tram and buses to Monaco, Antibes, Cannes.','promenade-des-anglais')},
 {'fr':[('cote-d-azur/'+x,F,tf) for x in ['nice','monaco','antibes','cannes','promenade-des-anglais']]+[('idees/que-faire-a-nice-quand-il-pleut','../aeroport-de-nice-monaco-antibes-cannes/',tf)],
  'en':[('french-riviera/'+x,E,te) for x in ['nice','monaco','antibes','cannes']]+[('ideas/nice-rainy-day','../nice-airport-to-monaco-antibes-cannes/',te)]},'2026-12-06')
# Correction Colmar : marché gourmand
for f,a,b in [('/home/claude/clicandsite-guide/alsace/colmar/index.html','plus un marché gourmand avec une grande roue place Rapp','plus un marché gourmand avec une grande roue sur le plateau sportif de la Montagne-Verte'),
              ('/home/claude/clicandsite-guide-en/alsace/colmar/index.html','plus a food market with a Ferris wheel on Place Rapp','plus a food market with a Ferris wheel on the Montagne-Verte sports ground'),
              ('/home/claude/clicandsite-guide-en/alsace/colmar/index.html','<p>On Place Rapp, for Alsatian','<p>On the Montagne-Verte sports ground, for Alsatian')]:
    s=open(f).read(); n=s.count(a); s=s.replace(a,b); open(f,'w').write(s); print('corr',n,f[-40:])
