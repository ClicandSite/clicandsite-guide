# Liens entrants de idees/paris-rennes-train et idees/paris-quimper-train (12/12/2026, 7 h 47) + durée Paris-Quimper corrigée (4 h → 3 h 40 environ).
import sys,re; sys.path.insert(0,'/tmp/g')
from liens_util import add
N='\xa0'
F='../../idees/paris-rennes-train/'; E='../../ideas/paris-to-rennes-train/'
tf='Depuis Paris'+N+': voir <a href="{u}">comment aller de Paris à Rennes en train</a> (24 TGV et OUIGO directs, 1'+N+'h'+N+'25 au plus vite, dernier retour à 22'+N+'h'+N+'35, et les Luminéales du Thabor jusqu’au 3 janvier).'
te='From Paris: see <a href="{u}">how to get from Paris to Rennes by train</a> (24 direct TGV and OUIGO trains, 1 h 25 at the fastest, last train back at 10.35 pm, and the Thabor Luminéales until 3 January).'
add({'fr':('idees/paris-rennes-train','De Paris à Rennes en train','24 directs, 1 h 25 au plus vite, Luminéales.','rennes'),
     'en':('ideas/paris-to-rennes-train','Paris to Rennes by train','24 direct trains, 1 h 25 at the fastest, Luminéales.','rennes')},
    {'fr':[('bretagne/rennes',F,tf),('bretagne/saint-malo',F,tf),('bretagne/dinan',F,tf),('idees/rennes-saint-malo-train','../paris-rennes-train/',tf),('idees/paris-mont-saint-michel-train','../paris-rennes-train/',tf),('idees/paris-saint-malo-train','../paris-rennes-train/',tf)],
     'en':[('brittany/rennes',E,te),('brittany/saint-malo',E,te),('brittany/dinan',E,te),('ideas/rennes-to-saint-malo-train','../paris-to-rennes-train/',te),('ideas/paris-to-mont-saint-michel-train','../paris-to-rennes-train/',te),('ideas/paris-to-saint-malo-train','../paris-to-rennes-train/',te)]},'2026-12-12')
F='../../idees/paris-quimper-train/'; E='../../ideas/paris-to-quimper-train/'
tf='Depuis Paris'+N+': voir <a href="{u}">comment aller de Paris à Quimper en train</a> (TGV directs depuis Montparnasse, 3'+N+'h'+N+'37 au plus vite, dernier retour à 20'+N+'h'+N+'19, et les illuminations de Noël jusqu’au 3 janvier).'
te='From Paris: see <a href="{u}">how to get from Paris to Quimper by train</a> (direct TGVs from Montparnasse, 3 h 37 at the fastest, last train back at 8.19 pm, and the Christmas lights until 3 January).'
add({'fr':('idees/paris-quimper-train','De Paris à Quimper en train','TGV directs, 3 h 37 au plus vite, Noël.','quimper'),
     'en':('ideas/paris-to-quimper-train','Paris to Quimper by train','Direct TGVs, 3 h 37 at the fastest, Christmas.','quimper')},
    {'fr':[('bretagne/quimper',F,tf),('bretagne/concarneau',F,tf),('bretagne/pointe-du-raz',F,tf),('idees/paris-rennes-train','../paris-quimper-train/',tf)],
     'en':[('brittany/quimper',E,te),('brittany/concarneau',E,te),('brittany/pointe-du-raz',E,te),('ideas/paris-to-rennes-train','../paris-to-quimper-train/',te)]},'2026-12-12')
for f,a,b in [('/home/claude/clicandsite-guide/bretagne/quimper/index.html','Montparnasse, en 4 h environ.','Montparnasse, en 3 h 40 environ (relevé en décembre 2026).'),
              ('/home/claude/clicandsite-guide/bretagne/quimper/index.html','Montparnasse en 4 h environ.','Montparnasse en 3 h 40 environ (relevé en décembre 2026).'),
              ('/home/claude/clicandsite-guide/bretagne/quimper/index.html','4 h en TGV','3 h 40 en TGV'),
              ('/home/claude/clicandsite-guide-en/brittany/quimper/index.html','in about 4 hrs.','in about 3 h 40 (checked December 2026).'),
              ('/home/claude/clicandsite-guide-en/brittany/quimper/index.html','4 hrs by TGV','3 h 40 by TGV')]:
    t=open(f).read(); a2=a.replace(' h ',N+'h'+N) if 'guide/' in f else a; k=t.count(a)+ (t.count(a2) if a2!=a else 0)
    t=t.replace(a,b.replace(' h ',N+'h'+N) if 'guide/' in f else b); 
    if a2!=a: t=t.replace(a2,b.replace(' h ',N+'h'+N))
    open(f,'w').write(t); print(k,a)
# + lien Quimper depuis Paris-Saint-Malo (FR + EN), ajouté dans le même passage.
