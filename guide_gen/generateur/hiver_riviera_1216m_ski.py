# Suite de hiver_riviera_1216m.py (à lancer après) : pages de stations, FR + EN. Sources : n-py.com (15/12), skipass.com (15/12), tourisme-haute-savoie.com (11/12), lignesdazur.com.
src=open('/tmp/g/hiver_riviera_1216m.py').read(); exec(src[:src.index('# ---------- 1.')])
A='french-alps/auron'; I='french-alps/isola-2000'
faq(EN,A,'When does Auron open in 2026?','Auron has been open since 5 December 2026, until mid-April 2027. The number of open runs depends on snow.','en')
faq(EN,A,'Can you get to Auron by bus from Nice?','Yes. The 100% Neige bus runs every day between Nice Vauban and Auron, from 5 December 2026 to 11 April 2027: €10 one way, €14 return, with compulsory online booking by noon the day before. Regular line 91 also goes up to the resort.','en')
rep(EN,A,'In season, a bus links Nice to Auron.','In season, the 100% Neige bus leaves Nice Vauban every day (€14 return, booked by noon the day before).')
retitle.apply(EN,A,'Auron 2026-2027: Now Open, Lift Pass, Bus from Nice','Auron has been open since 5 December 2026, until mid-April 2027. Lift pass €44 a day, 135 km of runs, bus from Nice for €14 return.','en')
rep(EN,I,'the tourist office announces the ski area opening on Saturday 5 December 2026 (free opening party with a DJ on 5 and 6 December)','the ski area has been open since Saturday 5 December 2026')
faq(EN,I,'When does Isola 2000 open in 2026?','Isola 2000 has been open since Saturday 5 December 2026, until 19 April 2027, depending on snow.','en')
faq(EN,I,'Can you get to Isola 2000 by bus from Nice?','Yes. The 100% Neige bus runs every day between Nice Vauban and Isola 2000, from 5 December 2026 to 18 April 2027: €10 one way, €14 return, with compulsory online booking by noon the day before. Regular line 92 also goes up to the resort.','en')
rep(EN,I,'Regular buses link Nice to the resorts in season.','The 100% Neige bus leaves Nice Vauban every day (€14 return, booked by noon the day before).')
retitle.apply(EN,I,'Isola 2000: Now Open, Lift Pass, Ski Bus from Nice','Isola 2000 has been open since 5 December 2026, until 19 April 2027. Lift pass €44 a day, bus from Nice for €14 return, and how to get there.','en')
# Peyragudes : fiche restée au 12 décembre
rep(FR,'pyrenees/peyragudes','<dd>12 décembre 2026 (après report)</dd>','<dd>19 décembre 2026 (après deux reports)</dd>'); rep(EN,'pyrenees/peyragudes','<dd>12 December 2026 (after a delay)</dd>','<dd>19 December 2026 (postponed twice)</dd>')
rep(FR,'pyrenees/peyragudes','(relevé le 12 décembre 2026)','(date confirmée sur le site de N’PY le 15 décembre)'); rep(EN,'pyrenees/peyragudes','(checked 12 December 2026)','(date confirmed on the N’PY website on 15 December)')
# Cauterets
P='pyrenees/cauterets'
rep(FR,P,'au 9 décembre 2026, la station n’annonce pas de nouvelle date (relevé sur le site de N’PY).',typo('au 15 décembre 2026, aucune nouvelle date n’est annoncée (relevé sur le site de N’PY). Le secteur du Pont d’Espagne doit ouvrir le 19 décembre.'))
rep(FR,P,'(pas de nouvelle date au 9 décembre 2026), fermeture prévue le 18 avril 2027.','(pas de nouvelle date au 15 décembre 2026), fermeture prévue le 18 avril 2027. Pont d’Espagne : du 19 décembre 2026 au 21 mars 2027.'.replace(' :',N+':'))
rep(FR,P,'(pas de date au 9 décembre)','(pas de date au 15 décembre)')
faq(FR,P,'Quand ouvre Cauterets en 2026 ?','L’ouverture du Cirque du Lys est reportée faute de neige ; au 15 décembre 2026, aucune nouvelle date n’est annoncée. Le Pont d’Espagne doit ouvrir le 19 décembre. Fermeture prévue le 18 avril 2027 au Cirque du Lys.','fr')
rep(EN,P,'as of 9 December 2026, no new date has been announced (checked on the N’PY website).','as of 15 December 2026, no new date has been announced (checked on the N’PY website). The Pont d’Espagne area is due to open on 19 December.')
rep(EN,P,'(no new date as of 9 December 2026), closing planned for 18 April 2027.','(no new date as of 15 December 2026), closing planned for 18 April 2027. Pont d’Espagne: 19 December 2026 to 21 March 2027.')
rep(EN,P,'(no date as of 9 December)','(no date as of 15 December)')
faq(EN,P,'When does Cauterets open in 2026?','The opening of the Cirque du Lys has been postponed for lack of snow; as of 15 December 2026, no new date has been announced. The Pont d’Espagne is due to open on 19 December. Closing is planned for 18 April 2027 at the Cirque du Lys.','en')
# La Clusaz
P='alpes/la-clusaz'
rep(FR,P,'La Clusaz ouvre du 12 décembre 2026 au 25 avril 2027, avec une préouverture les 5 et 6 décembre, sous réserve d’enneigement.',typo('La Clusaz est ouverte tous les jours depuis le 12 décembre 2026, jusqu’au 25 avril 2027. Le 15 décembre, 23 pistes étaient annoncées ouvertes, sur les massifs de Balme, de l’Aiguille et de Beauregard ; le secteur de l’Étale doit suivre le 19.'))
faq(FR,P,'Quand ouvre La Clusaz en 2026 ?','La Clusaz est ouverte tous les jours depuis le 12 décembre 2026, jusqu’au 25 avril 2027. Le secteur de l’Étale doit ouvrir le 19 décembre.','fr')
s=rd(EN,'french-alps/la-clusaz'); print(re.findall(r'For 2026-2027, La Clusaz[^<]*',s),re.findall(r'<summary>(When[^<]*)',s))
P='french-alps/la-clusaz'
s,k=re.subn(r'For 2026-2027, La Clusaz is open from[^<]*','For 2026-2027, La Clusaz has been open every day since 12 December 2026, until 25 April 2027. On 15 December, 23 runs were listed as open, in the Balme, Aiguille and Beauregard areas; the Étale area is due to follow on the 19th.',s); assert k==1; wr(EN,P,s)
faq(EN,P,re.findall(r'<summary>(When[^<]*)',s)[0],'La Clusaz has been open every day since 12 December 2026, until 25 April 2027. The Étale area is due to open on 19 December.','en')
# Phrases au présent → passé
for p,a,b in [('alpes/avoriaz','Avoriaz ouvre le 11 décembre 2026 jusqu’au','Avoriaz est ouverte depuis le 11 décembre 2026, jusqu’au'),('alpes/la-plagne','La Plagne ouvre le 12 décembre 2026 et ferme','La Plagne est ouverte depuis le 12 décembre 2026 et ferme'),
('alpes/les-arcs','Les Arcs ouvre du 12 décembre 2026 au','la station des Arcs est ouverte du 12 décembre 2026 au'),('alpes/les-menuires','Les Menuires ouvre du 5 décembre 2026 au','la station des Menuires est ouverte du 5 décembre 2026 au'),('alpes/serre-chevalier','Serre Chevalier ouvre en continu du','Serre Chevalier est ouverte en continu du')]: rep(FR,p,a,b)
rep(EN,'french-alps/la-plagne','La Plagne opens on 12 December 2026 and closes','La Plagne has been open since 12 December 2026 and closes')
for p,q,a in [('alpes/avoriaz','Quand ouvre Avoriaz en 2026 ?','Avoriaz est ouverte depuis le 11 décembre 2026, jusqu’au 18 avril 2027, selon l’enneigement.'),('alpes/la-plagne','Quand ouvre La Plagne en 2026 ?','La Plagne est ouverte depuis le 12 décembre 2026, jusqu’à fin avril 2027, selon l’enneigement.'),
('alpes/les-arcs','Quand ouvre Les Arcs en 2026 ?','La station est ouverte depuis le 12 décembre 2026, jusqu’au 24 avril 2027, selon l’enneigement.'),('alpes/les-menuires','Quand ouvre Les Menuires en 2026 ?','La station est ouverte depuis le 5 décembre 2026, jusqu’au 18 avril 2027, selon l’enneigement.')]: faq(FR,p,q,a,'fr')
# Calendrier
P='idees/stations-de-ski-ouvertes'
rep(FR,P,'Gourette et Piau-Engaly avaient reporté leur ouverture sans nouvelle date confirmée au 11 décembre.',typo('Piau-Engaly vise elle aussi le 19 décembre, à titre provisoire. Gourette avait annoncé un accès pour les piétons les 12 et 13 décembre ; pour le ski, regardez son bulletin du jour.'))
rep(FR,P,'Relevé le 15 décembre 2026 :','Relevé le 16 décembre 2026 :'.replace(' :',N+':')); rep(FR,P,'sans nouvelle date au 12 décembre','sans nouvelle date au 15 décembre pour le Cirque du Lys',0)
rep(FR,P,'Valloire, Les Orres et Villard-de-Lans ;',typo('Valloire, <a href="../../alpes/la-clusaz/">La Clusaz</a>, Le Grand-Bornand, Les Orres et Villard-de-Lans ;'))
rep(FR,P,'Au 14 décembre 2026, Val Thorens','Au 15 décembre 2026, Val Thorens',2); rep(FR,P,'La Rosière et Les Orres le 12.','La Clusaz, La Rosière et Les Orres le 12.',2)
P='ideas/ski-resort-opening-dates'
rep(EN,P,'Gourette and Piau-Engaly had postponed with no confirmed new date as of 11 December.','Piau-Engaly is provisionally aiming for the 19th too. Gourette had announced access for walkers on 12 and 13 December; for skiing, check its daily report.')
rep(EN,P,'Checked 15 December 2026:','Checked 16 December 2026:'); rep(EN,P,'with no new date as of 12 December','with no new date as of 15 December for the Cirque du Lys',0)
s=rd(EN,P); print(re.findall(r'<li>Since Saturday 12 December[^/]*?;',s),re.findall(r'As of 14 December|La Rosière and Les Orres on the 12th',s))
rep(EN,P,'La Rosière and Les Orres on the 12th','La Clusaz, La Rosière and Les Orres on the 12th',0); rep(EN,P,'14 December 2026','15 December 2026',0)
