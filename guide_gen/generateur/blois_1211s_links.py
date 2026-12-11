# Liens entrants de idees/paris-blois-train (11/12/2026, 19 h 47) + FAQ hiver sur la page Blois.
import sys; sys.path.insert(0,'/tmp/g')
from liens_util import add
import retitle
N='\xa0'
F='../../idees/paris-blois-train/'; E='../../ideas/paris-to-blois-train/'
tf='Depuis Paris sans voiture'+N+': voir <a href="{u}">comment aller de Paris à Blois en train</a> (10 directs depuis Austerlitz, 1'+N+'h'+N+'23 au plus vite, château à 10 minutes à pied de la gare).'
te='From Paris without a car: see <a href="{u}">how to get from Paris to Blois by train</a> (10 direct trains from Austerlitz, 1 h 23 at the fastest, château a 10-minute walk from the station).'
add({'fr':('idees/paris-blois-train','De Paris à Blois en train','10 directs depuis Austerlitz, château à pied.','blois'),
     'en':('ideas/paris-to-blois-train','Paris to Blois by train','10 direct trains from Austerlitz, château on foot.','blois')},
    {'fr':[('chateaux-de-la-loire/blois',F,tf),('chateaux-de-la-loire/chambord',F,tf),('chateaux-de-la-loire/cheverny',F,tf),('chateaux-de-la-loire/chaumont-sur-loire',F,tf),('idees/paris-amboise-train','../paris-blois-train/',tf)],
     'en':[('loire-valley/blois',E,te),('loire-valley/chambord',E,te),('loire-valley/cheverny',E,te),('loire-valley/chaumont-sur-loire',E,te),('ideas/paris-to-amboise-train','../paris-to-blois-train/',te)]},'2026-12-11')
retitle.add_faq('/home/claude/clicandsite-guide','chateaux-de-la-loire/blois','Le château de Blois est-il ouvert en décembre'+N+'?',
 'Oui, tous les jours sauf le 25 décembre : de 10 h à 17 h jusqu’au 18 décembre 2026, puis de 10 h à 18 h du 19 décembre au 3 janvier 2027 (fermé le 1er janvier). Entrée 16 €, 8 € de 6 à 17 ans (relevé en décembre 2026).','fr')
retitle.add_faq('/home/claude/clicandsite-guide-en','loire-valley/blois','Is the Château de Blois open in December?',
 'Yes, every day except 25 December: 10 am-5 pm until 18 December 2026, then 10 am-6 pm from 19 December to 3 January 2027 (closed on 1 January). Admission €16, €8 for ages 6 to 17 (checked in December 2026).','en')
