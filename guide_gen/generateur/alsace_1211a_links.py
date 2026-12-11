# Liens entrants des 3 pages Alsace du 11/12/2026 (13 h 47) + Noël 2026 sur la page Mulhouse (jds.fr/evous.fr, noel-mulhouse.fr, relevé le 11/12/2026).
import sys,re; sys.path.insert(0,'/tmp/g')
from liens_util import add
from retitle import add_faq
N='\xa0'
def L(fp,ep,tf,te,fr_pages,en_pages):
    out={'fr':[],'en':[]}
    for p in fr_pages: out['fr'].append((p,('../'+fp.split('/')[1]+'/') if p.startswith('idees/') else '../../'+fp+'/',tf))
    for p in en_pages: out['en'].append((p,('../'+ep.split('/')[1]+'/') if p.startswith('ideas/') else '../../'+ep+'/',te))
    return out
fp,ep='idees/strasbourg-mulhouse-train','ideas/strasbourg-to-mulhouse-train'
add({'fr':(fp,'De Strasbourg à Mulhouse en train','49 minutes, marché de Noël jusqu’au 27 décembre.','mulhouse'),'en':(ep,'Strasbourg to Mulhouse by train','49 minutes, Christmas market until 27 December.','mulhouse')},
 L(fp,ep,'Sans voiture'+N+': voir <a href="{u}">comment aller de Strasbourg à Mulhouse en train</a> (40 trains directs par jour, 49 minutes au plus vite, marché de Noël de Mulhouse jusqu’au 27 décembre).',
   'Without a car: see <a href="{u}">how to get from Strasbourg to Mulhouse by train</a> (40 direct trains a day, 49 minutes at the fastest, Mulhouse Christmas market until 27 December).',
   ['alsace/mulhouse','alsace/strasbourg','idees/marches-de-noel-alsace','idees/strasbourg-colmar-train','idees/aeroport-de-bale-mulhouse-colmar','idees/que-faire-a-strasbourg-quand-il-pleut'],
   ['alsace/mulhouse','alsace/strasbourg','ideas/alsace-christmas-markets','ideas/strasbourg-to-colmar-train','ideas/basel-mulhouse-airport-to-colmar','ideas/strasbourg-rainy-day']),'2026-12-11')
fp,ep='idees/paris-strasbourg-train','ideas/paris-to-strasbourg-train'
add({'fr':(fp,'De Paris à Strasbourg en train','1 h 45 en TGV depuis la gare de l’Est.','strasbourg'),'en':(ep,'Paris to Strasbourg by train','1 h 45 by TGV from Gare de l’Est.','strasbourg')},
 L(fp,ep,'Depuis Paris'+N+': voir <a href="{u}">comment aller de Paris à Strasbourg en train</a> (27 trains par jour depuis la gare de l’Est, 1 h 45 au plus vite, derniers retours du soir).',
   'From Paris: see <a href="{u}">how to get from Paris to Strasbourg by train</a> (27 trains a day from Gare de l’Est, 1 h 45 at the fastest, last trains back in the evening).',
   ['alsace/strasbourg','idees/marches-de-noel-alsace','idees/strasbourg-colmar-train','idees/strasbourg-obernai-train','idees/que-faire-a-strasbourg-quand-il-pleut','idees/strasbourg-colmar-25-decembre'],
   ['alsace/strasbourg','ideas/alsace-christmas-markets','ideas/strasbourg-to-colmar-train','ideas/strasbourg-to-obernai-train','ideas/strasbourg-rainy-day','ideas/strasbourg-colmar-christmas-day']),'2026-12-11')
fp,ep='idees/paris-colmar-train','ideas/paris-to-colmar-train'
add({'fr':(fp,'De Paris à Colmar en train','4 TGV directs par jour, 2 h 23.','colmar'),'en':(ep,'Paris to Colmar by train','4 direct TGVs a day, 2 h 23.','colmar')},
 L(fp,ep,'Depuis Paris'+N+': voir <a href="{u}">comment aller de Paris à Colmar en train</a> (4 TGV directs par jour en 2 h 23, les autres via Strasbourg ou Mulhouse).',
   'From Paris: see <a href="{u}">how to get from Paris to Colmar by train</a> (4 direct TGVs a day in 2 h 23, the others via Strasbourg or Mulhouse).',
   ['alsace/colmar','idees/marches-de-noel-colmar-horaires','idees/strasbourg-colmar-train','idees/aeroport-de-bale-mulhouse-colmar','alsace/riquewihr','alsace/eguisheim'],
   ['alsace/colmar','ideas/colmar-christmas-market-hours','ideas/strasbourg-to-colmar-train','ideas/basel-mulhouse-airport-to-colmar','alsace/riquewihr','alsace/eguisheim']),'2026-12-11')
# Enrichissement Mulhouse : FAQ marché de Noël 2026
print(add_faq('/home/claude/clicandsite-guide','alsace/mulhouse','Quand a lieu le marché de Noël de Mulhouse en 2026 ?',
 'Du 20 novembre au 27 décembre 2026, autour de la place de la Réunion : de 11 h à 20 h du lundi au jeudi, de 10 h à 21 h du vendredi au dimanche. Il ferme à 18 h le 24 décembre, est fermé le 25 et ouvre à 12 h le 26. L’étoffe de Noël 2026 s’appelle « Jardin d’hiver » (horaires relevés en décembre 2026).','fr'))
print(add_faq('/home/claude/clicandsite-guide-en','alsace/mulhouse','When is the Mulhouse Christmas market in 2026?',
 'From 20 November to 27 December 2026, around Place de la Réunion: 11 am to 8 pm Monday to Thursday, 10 am to 9 pm Friday to Sunday. It closes at 6 pm on 24 December, is closed on the 25th and opens at noon on the 26th. The 2026 Christmas fabric is called “Jardin d’hiver” (hours checked in December 2026).','en'))
