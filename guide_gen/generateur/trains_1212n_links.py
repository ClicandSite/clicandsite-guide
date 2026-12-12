# Liens entrants de idees/paris-caen-train et idees/bordeaux-sarlat-train (12/12/2026, 1 h 47) + correction durée Bordeaux-Sarlat.
import sys,re; sys.path.insert(0,'/tmp/g')
from liens_util import add
N='\xa0'
F='../../idees/paris-caen-train/'; E='../../ideas/paris-to-caen-train/'
tf='Depuis Paris sans voiture'+N+': voir <a href="{u}">comment aller de Paris à Caen en train</a> (16 directs depuis Saint-Lazare, 1'+N+'h'+N+'54 au plus vite, et les jours de fermeture du Mémorial cet hiver).'
te='From Paris without a car: see <a href="{u}">how to get from Paris to Caen by train</a> (16 direct trains from Saint-Lazare, 1 h 54 at the fastest, and the Mémorial’s closing days this winter).'
add({'fr':('idees/paris-caen-train','De Paris à Caen en train','16 directs depuis Saint-Lazare, Mémorial en hiver.','caen'),
     'en':('ideas/paris-to-caen-train','Paris to Caen by train','16 direct trains from Saint-Lazare, the Mémorial in winter.','caen')},
    {'fr':[('normandie/caen',F,tf),('normandie/plages-du-debarquement',F,tf),('normandie/bayeux',F,tf),('idees/paris-bayeux-train','../paris-caen-train/',tf),('idees/paris-rouen-train','../paris-caen-train/',tf)],
     'en':[('normandy/caen',E,te),('normandy/plages-du-debarquement',E,te),('normandy/bayeux',E,te),('ideas/paris-to-bayeux-train','../paris-to-caen-train/',te),('ideas/paris-to-rouen-train','../paris-to-caen-train/',te)]},'2026-12-12')
F='../../idees/bordeaux-sarlat-train/'; E='../../ideas/bordeaux-to-sarlat-train/'
tf='Sans voiture'+N+': voir <a href="{u}">comment aller de Bordeaux à Sarlat en train</a> (5 TER directs par jour, 2'+N+'h'+N+'23 au plus vite, et le marché de Noël de Sarlat du 2 au 31 décembre).'
te='Without a car: see <a href="{u}">how to get from Bordeaux to Sarlat by train</a> (5 direct TER trains a day, 2 h 23 at the fastest, and the Sarlat Christmas market from 2 to 31 December).'
add({'fr':('idees/bordeaux-sarlat-train','De Bordeaux à Sarlat en train','5 TER directs, marché de Noël de Sarlat.','sarlat-la-caneda'),
     'en':('ideas/bordeaux-to-sarlat-train','Bordeaux to Sarlat by train','5 direct TER trains, Sarlat Christmas market.','sarlat-la-caneda')},
    {'fr':[('aquitaine/sarlat-la-caneda',F,tf),('aquitaine/la-roque-gageac',F,tf),('aquitaine/chateau-de-beynac',F,tf),('aquitaine/bergerac',F,tf),('aquitaine/bordeaux',F,tf),('idees/bordeaux-saint-emilion-train','../bordeaux-sarlat-train/',tf)],
     'en':[('aquitaine/sarlat-la-caneda',E,te),('aquitaine/la-roque-gageac',E,te),('aquitaine/chateau-de-beynac',E,te),('aquitaine/bergerac',E,te),('aquitaine/bordeaux',E,te),('ideas/bordeaux-to-saint-emilion-train','../bordeaux-to-sarlat-train/',te)]},'2026-12-12')
NB='[   \\n]+'
for f,pat,rep in [('/home/claude/clicandsite-guide/aquitaine/sarlat-la-caneda/index.html','via'+NB+'Bergerac,'+NB+'en'+NB+'environ'+NB+'2'+NB+'h'+NB+'40','via Bergerac, en 2'+N+'h'+N+'30 environ (5 TER directs par jour, relevé en décembre 2026)'),
                  ('/home/claude/clicandsite-guide/aquitaine/sarlat-la-caneda/index.html','en'+NB+'environ'+NB+'2'+NB+'h'+NB+'40'+NB+'depuis','en 2'+N+'h'+N+'30 environ depuis')]:
    t=open(f).read(); t,k=re.subn(pat,rep,t); open(f,'w').write(t); print(k,pat[:30])
