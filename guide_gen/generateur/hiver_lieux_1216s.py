# 16/12/2026 19 h 47 : enrichissement (aucune nouvelle adresse) Rennes, Cancale, Amboise, Camargue, Gordes, Roussillon + Cauterets le 19/12 (FR + EN).
# Sources relevées le 16/12/2026 :
#  - Rennes : bulletindescommunes.net (d'après le communiqué de Rennes Ville et Métropole du 20/11/2026), jds.fr, labellebretagne.bzh ; visites du Parlement 90 min dès 6,50 €, couplée 2 h dès 7,50 € : tourisme-rennes.com
#  - Cancale : marché aux huîtres 9 h 30-17 h 30, 9 h le week-end, tous les jours (jds.fr, tourismebretagne.com) ; ligne 5 MAT hiver 2026-2027 (PDF reseau-mat.fr), ticket 1,40 € / 2 € à bord (FAQ reseau-mat.fr)
#  - Amboise : amboise-valdeloire.com, valdeloire-france.com (2-3/01 et 4/01-5/02/2027), leprog.com ; Clos Lucé : vinci-closluce.com, jds.fr (Fééries), valdeloire-france.com (tarifs)
#  - Camargue : destination-camargue.fr (Pont de Gau), oazis.app (Noël au parc), frequence-sud.fr (programme des Saintes), camargue.fun (24/12), Envia A50 (PDF « à compter du 1er septembre 2026 »)
#  - Gordes : destinationluberon.com (marché 19-20/12, bories, Sénanque), luberon.fr ; sentier des Ocres : roussillon-en-provence.fr (fermé du 22 au 25/12 pour travaux ; 2-3/01 ; 6-28/02/2027)
#  - Ski : n-py.com, page mise à jour le 16/12/2026 à 9 h 40 (Cauterets, Gourette, Peyragudes, Grand Tourmalet, La Pierre, Luz : 19/12)
import glob,re
src=open('/tmp/g/bretagne_marseille_1216a.py').read(); exec(src[:src.index('# ===== Saint-Malo =====')])
def insert(r,p,mark,h,after=False):
    s=rd(r,p); assert s.count(mark)==1,(p,mark,s.count(mark)); wr(r,p,s.replace(mark,(mark+h) if after else (h+'\n    '+mark)))
T='Nos conseils pour visiter'
# ===== Rennes =====
P,Q='bretagne/rennes','brittany/rennes'
before(FR,P,I,typo('<h2 id="noel-2026">Rennes pendant les fêtes 2026</h2>'+tbl(['Quoi','Où','Quand'],[
('Marché de Noël','mail François-Mitterrand','jusqu’au 31 décembre'),
('Village de Noël, grand sapin et petit train','place du Parlement-de-Bretagne','jusqu’au 3 janvier 2027'),
('Marché des créateurs','place Hoche','jusqu’au 23 décembre'),
('Les Luminéales','parc du Thabor, entrée place Saint-Melaine','de 19 h à minuit jusqu’au 3 janvier, dernière entrée à 22 h 30 ; 15 €, réduit 10 €'),
('Projections sur l’hôtel de ville','place de la Mairie','du 18 décembre au 3 janvier, de 18 h à 21 h 40, toutes les 20 minutes ; gratuit'),
('Cloître du couvent des Jacobins','place Sainte-Anne','du 19 décembre au 3 janvier, entrée libre')])
+'<p>Le samedi 19 décembre, le métro et les bus sont gratuits toute la journée, et la première heure est offerte dans les parkings payants du centre : c’est le meilleur jour pour venir. Les horaires quotidiens des chalets n’étaient pas publiés au moment de notre relevé. Le 25 décembre et le 1er janvier, la plupart des musées et l’office de tourisme sont fermés.</p><h2>S’il pleut ou s’il fait froid</h2>'
+li('<strong>Les Champs Libres</strong>, près de la gare : le musée de Bretagne est gratuit, et l’Espace des sciences présente l’exposition « Fourmis » jusqu’au 7 mars 2027, dès 5 ans.',
'<strong>Le musée des Beaux-Arts</strong> : l’accès aux collections permanentes est gratuit toute l’année.',
'<strong>Le Parlement de Bretagne</strong> : 90 minutes de visite guidée, à l’abri, sous les plafonds dorés.')))
before(EN,Q,I,'<h2 id="christmas-2026">Rennes over the 2026 holidays</h2>'+tbl(['What','Where','When'],[
('Christmas market','Mail François-Mitterrand','until 31 December'),
('Christmas village, big tree and little train','Place du Parlement-de-Bretagne','until 3 January 2027'),
('Makers’ market','Place Hoche','until 23 December'),
('Les Luminéales light trail','Thabor park, entrance on Place Saint-Melaine','7 pm to midnight until 3 January, last entry 10.30 pm; €15, reduced €10'),
('Light shows on the town hall','Place de la Mairie','18 December to 3 January, 6 to 9.40 pm, every 20 minutes; free'),
('Cloister of the Couvent des Jacobins','Place Sainte-Anne','19 December to 3 January, free entry')])
+'<p>On Saturday 19 December the metro and buses are free all day, and the first hour is free in the paying car parks in the centre, which makes it the best day to come. Daily opening hours for the market stalls had not been published when we checked. On 25 December and 1 January most museums and the tourist office are closed.</p><h2>If it rains or turns cold</h2>'
+li('<strong>Les Champs Libres</strong>, near the station: the Musée de Bretagne is free, and the Espace des Sciences has an exhibition on ants until 7 March 2027, for ages 5 and up.',
'<strong>Musée des Beaux-Arts</strong>: the permanent collections are free all year.',
'<strong>The Brittany Parliament</strong>: a 90-minute guided tour indoors, under gilded ceilings.'))
rep(FR,P,'visite guidée uniquement, sur réservation auprès de l’office de tourisme.</li>',typo('visite guidée de 90 minutes uniquement, à partir de 6,50 €, à réserver auprès de l’office de tourisme (1 rue Saint-Malo). Couplée avec le centre historique, elle dure 2 heures et coûte à partir de 7,50 €.</li>'))
rep(EN,Q,'guided tours only, booked through the tourist office.</li>','90-minute guided tours only, from €6.50, booked through the tourist office (1 rue Saint-Malo). Combined with the historic centre, the tour lasts 2 hours and costs from €7.50.</li>')
rep(FR,P,'Informations relevées en novembre 2026','Informations relevées en décembre 2026'); rep(EN,Q,'Information checked in November 2026','Information checked in December 2026')
faq(FR,P,'Peut-on visiter le Parlement de Bretagne librement ?','Non, seulement en visite guidée : 90 minutes, à partir de 6,50 €, à réserver auprès de l’office de tourisme de Rennes. La visite couplée avec le centre historique dure 2 heures, à partir de 7,50 €.','fr')
faq(EN,Q,'Can you visit the Brittany Parliament on your own?','No, only on a guided tour: 90 minutes, from €6.50, booked through the Rennes tourist office. A 2-hour tour that also covers the historic centre costs from €7.50.','en')
add(FR,P,'Jusqu’à quand dure le marché de Noël de Rennes en 2026 ?','Jusqu’au 31 décembre 2026 sur le mail François-Mitterrand, jusqu’au 3 janvier 2027 place du Parlement-de-Bretagne et jusqu’au 23 décembre place Hoche.','fr')
add(EN,Q,'When does the Rennes Christmas market end in 2026?','On 31 December 2026 on Mail François-Mitterrand, on 3 January 2027 on Place du Parlement-de-Bretagne and on 23 December on Place Hoche.','en')
retitle.apply(FR,P,'Rennes : Noël 2026, Parlement et marché des Lices','Rennes en décembre : marché de Noël jusqu’au 31, Luminéales du Thabor à 15 €, métro gratuit le 19. Parlement de Bretagne en visite guidée dès 6,50 €.')
retitle.apply(EN,Q,'Rennes: Christmas 2026, Parliament and Lices Market','Rennes in December: Christmas market until the 31st, Luminéales light trail €15, free metro on the 19th. Brittany Parliament tours from €6.50.','en')
# ===== Cancale =====
P,Q='bretagne/cancale','brittany/cancale'
rep(FR,P,'<p>Des bus relient Saint-Malo à Cancale.</p>',typo('<p>La ligne 5 du réseau MAT relie la gare de Saint-Malo à l’arrêt Cancale Église en une demi-heure environ. Le port de la Houle est ensuite en contrebas, à pied. Le ticket coûte 1,40 € acheté à l’avance, 2 € à bord.</p>'+tbl(['Horaires d’hiver 2026-2027','Gare de Saint-Malo vers Cancale','Cancale Église vers Saint-Malo'],[
('Du lundi au samedi','de 7 h 27 à 20 h 17, toutes les 30 à 40 minutes','de 7 h 03 à 20 h 25, toutes les 30 à 40 minutes'),
('Dimanche et jours fériés','11 h 21, 13 h 21, 15 h 21, 17 h 22, 19 h 22','10 h, 12 h, 14 h, 16 h, 18 h')])+'<p>Le dimanche, le dernier bus pour Saint-Malo part donc à 18 h. Vérifiez l’horaire du jour sur le site du réseau MAT, surtout les 25 décembre et 1er janvier.</p>'))
rep(EN,Q,'<p>Buses link Saint-Malo and Cancale.</p>','<p>MAT bus line 5 links Saint-Malo station and the Cancale Église stop in about half an hour. La Houle harbour is then a walk downhill. A ticket costs €1.40 in advance or €2 on board.</p>'+tbl(['Winter timetable 2026-2027','Saint-Malo station to Cancale','Cancale Église to Saint-Malo'],[
('Monday to Saturday','7.27 am to 8.17 pm, every 30 to 40 minutes','7.03 am to 8.25 pm, every 30 to 40 minutes'),
('Sundays and public holidays','11.21 am, 1.21, 3.21, 5.22 and 7.22 pm','10 am, 12 noon, 2, 4 and 6 pm')])+'<p>On Sundays, then, the last bus back to Saint-Malo leaves at 6 pm. Check the day’s times on the MAT website, especially on 25 December and 1 January.</p>')
rep(FR,P,'ouvert tous les jours de l’année, en journée.</li>',typo('tous les jours de l’année, de 9 h 30 à 17 h 30, dès 9 h le samedi et le dimanche, rue des Parcs, tout au bout du port. Les horaires sont plus larges en pleine saison.</li>'))
rep(EN,Q,'open every day of the year, during the day.</li>','every day of the year, 9.30 am to 5.30 pm, from 9 am on Saturdays and Sundays, on Rue des Parcs at the far end of the harbour. It stays open later in high season.</li>')
rep(FR,P,'les parcs à huîtres ne sont visibles qu’à marée basse.</li>',typo('les parcs à huîtres ne sont visibles qu’à marée basse. La semaine de Noël 2026 est idéale, avec une mer basse en milieu de journée : voir <a href="../saint-malo/#marees-noel">les heures des marées à Saint-Malo du 22 au 27 décembre</a>, les mêmes à quelques minutes près.</li>'))
rep(EN,Q,'the oyster beds can only be seen at low tide.</li>','the oyster beds can only be seen at low tide. Christmas week 2026 is ideal, with low water in the middle of the day: see <a href="../saint-malo/#christmas-tides">the tide times in Saint-Malo from 22 to 27 December</a>, which are the same to within a few minutes.</li>')
rep(FR,P,'Informations relevées en novembre 2026 auprès de Tourisme Bretagne et de Saint-Malo Baie du Mont-Saint-Michel','Informations relevées en décembre 2026 auprès de Tourisme Bretagne et du réseau MAT'); 
rep(EN,Q,'Information checked in November 2026 with Brittany Tourism and the Saint-Malo tourist office','Information checked in December 2026 with Brittany Tourism and the MAT bus network')
faq(FR,P,'Le marché aux huîtres de Cancale est-il ouvert tous les jours ?','Oui, tous les jours de l’année : de 9 h 30 à 17 h 30 en hiver, et dès 9 h le samedi et le dimanche. Il se tient rue des Parcs, au bout du port.','fr')
faq(EN,Q,'Is the Cancale oyster market open every day?','Yes, every day of the year: 9.30 am to 5.30 pm in winter, and from 9 am on Saturdays and Sundays. It is on Rue des Parcs, at the far end of the harbour.','en')
add(FR,P,'Comment aller de Saint-Malo à Cancale en bus ?','Avec la ligne 5 du réseau MAT, de la gare de Saint-Malo à Cancale Église, en une demi-heure environ. Du lundi au samedi, un bus toutes les 30 à 40 minutes ; le dimanche, cinq bus dans chaque sens. 1,40 € à l’avance, 2 € à bord.','fr')
add(EN,Q,'How do you get from Saint-Malo to Cancale by bus?','Take MAT line 5 from Saint-Malo station to Cancale Église, about half an hour. Buses run every 30 to 40 minutes from Monday to Saturday, with five each way on Sundays. €1.40 in advance, €2 on board.','en')
retitle.apply(FR,P,'Cancale : horaires du marché aux huîtres et bus','Marché aux huîtres de Cancale : tous les jours de 9 h 30 à 17 h 30, dès 9 h le week-end. Bus 5 depuis Saint-Malo (1,40 €), marées et pointe du Grouin.')
retitle.apply(EN,Q,'Cancale: Oyster Market Hours and Bus from Saint-Malo','Cancale oyster market: daily 9.30 am to 5.30 pm, from 9 am at weekends. Bus 5 from Saint-Malo (€1.40), tides and Pointe du Grouin.','en')
# ===== Amboise =====
P,Q='chateaux-de-la-loire/amboise','loire-valley/amboise'
insert(FR,P,'<h2>'+T+' Amboise</h2>',typo('<h2 id="horaires-hiver">Horaires d’hiver 2026-2027</h2>'+tbl(['Période','Château royal','Clos Lucé'],[
('Jusqu’au 18 décembre','9 h-12 h 30 et 14 h-17 h 30','9 h-18 h'),
('Du 19 au 31 décembre, sauf le 25','9 h-17 h, sans interruption','9 h-18 h'),
('25 décembre et 1er janvier','fermé','fermé'),
('2 et 3 janvier','9 h-17 h','10 h-18 h'),
('Du 4 janvier au 5 février','10 h-12 h 30 et 14 h-16 h 30','10 h-18 h en janvier, 9 h-19 h dès février')])
+'<p>Au Clos Lucé, la billetterie ferme une heure avant le site. En janvier, commencez par le château le matin : il ferme à l’heure du déjeuner, pas le Clos Lucé.</p><h2 id="noel-2026">Amboise à Noël 2026</h2>'
+li('<strong>Au château royal</strong> : « Le Noël royal des animaux », un parcours décoré dans les salles jusqu’au 3 janvier, compris dans le billet (17,30 €, 11 € de 7 à 18 ans).',
'<strong>Au Clos Lucé</strong> : les Fééries de Noël jusqu’au 3 janvier, avec un grand sapin, des santons du XIXe siècle, des visites théâtralisées et des ateliers pendant les vacances scolaires. 20 € pour un adulte, 15 € de 7 à 18 ans et pour les étudiants, 60 € pour deux adultes et deux enfants.',
'<strong>Se garer</strong> : le château n’a pas de parking. Ceux des Tanneurs (environ 200 m) et du Marché (environ 300 m) sont gratuits ; celui du Clos Lucé, à 300 m de l’entrée, est payant.')
+'<p class="maj">Horaires et tarifs relevés le 16 décembre 2026 auprès du Clos Lucé, de l’office de tourisme du Val d’Amboise et de Val de Loire Tourisme ; vérifiez avant de partir.</p>'))
insert(EN,Q,'<h2>Our tips for visiting Amboise</h2>','<h2 id="winter-hours">Winter opening hours 2026-2027</h2>'+tbl(['Period','Royal château','Clos Lucé'],[
('Until 18 December','9 am-12.30 pm and 2-5.30 pm','9 am-6 pm'),
('19 to 31 December, except the 25th','9 am-5 pm, no lunch break','9 am-6 pm'),
('25 December and 1 January','closed','closed'),
('2 and 3 January','9 am-5 pm','10 am-6 pm'),
('4 January to 5 February','10 am-12.30 pm and 2-4.30 pm','10 am-6 pm in January, 9 am-7 pm from February')])
+'<p>At Clos Lucé the ticket office closes an hour before the site does. In January, see the château first thing: it closes over lunch, while Clos Lucé stays open.</p><h2 id="christmas-2026">Amboise at Christmas 2026</h2>'
+li('<strong>At the royal château</strong>: “Le Noël royal des animaux”, a decorated trail through the rooms until 3 January, included in the ticket (€17.30, €11 for ages 7 to 18).',
'<strong>At Clos Lucé</strong>: the Christmas “Fééries” until 3 January, with a big tree, 19th-century crib figures, costumed tours and workshops during the French school holidays. €20 for adults, €15 for ages 7 to 18 and students, €60 for two adults and two children.',
'<strong>Parking</strong>: the château has no car park. The Tanneurs (about 200 m) and Marché (about 300 m) car parks are free; the one at Clos Lucé, 300 m from the entrance, is paying.')
+'<p class="maj">Hours and prices checked on 16 December 2026 with Clos Lucé, the Amboise tourist office and Val de Loire Tourism; check before you go.</p>')
add(FR,P,'Quels sont les horaires du château d’Amboise pendant les vacances de Noël ?','De 9 h à 17 h sans interruption, du 19 décembre 2026 au 3 janvier 2027, sauf le 25 décembre et le 1er janvier, où il est fermé. Le Clos Lucé ouvre de 9 h à 18 h jusqu’au 31 décembre, puis à 10 h en janvier.','fr')
add(EN,Q,'What are the Château d’Amboise opening hours over Christmas?','9 am to 5 pm without a break from 19 December 2026 to 3 January 2027, except on 25 December and 1 January, when it is closed. Clos Lucé opens 9 am to 6 pm until 31 December, then from 10 am in January.','en')
retitle.apply(FR,P,'Amboise et Clos Lucé : horaires de Noël et prix','Château d’Amboise : 9 h-17 h pendant les vacances de Noël, 17,30 €. Clos Lucé : 9 h-18 h, 20 €. Fermés le 25 décembre et le 1er janvier. Parkings gratuits.')
retitle.apply(EN,Q,'Amboise and Clos Lucé: Christmas Hours and Prices','Château d’Amboise: 9 am-5 pm over Christmas, €17.30. Clos Lucé: 9 am-6 pm, €20. Both closed on 25 December and 1 January. Free parking nearby.','en')
# ===== Camargue =====
P,Q='provence/camargue','provence/camargue'
BA=['7 h 50','9 h 50','12 h 20','14 h 05','16 h 20','18 h 20']; BG=['8 h 34','10 h 34','13 h 04','14 h 49','17 h 05','19 h 05']; BS=['8 h 42','10 h 42','13 h 12','14 h 57','17 h 14','19 h 14']
RS=['9 h 35','11 h 05','13 h 20','15 h 05','17 h 05','19 h 35']; RG=['9 h 44','11 h 14','13 h 29','15 h 14','17 h 15','19 h 43']; RA=['10 h 25','11 h 55','14 h 10','15 h 55','17 h 58','20 h 22']
def en(t):
    h,m=re.match(r'(\d+) h (\d+)',t).groups(); h=int(h); return f'{h-12 if h>12 else h}.{m} {"pm" if h>=12 else "am"}'
rep(FR,P,'<p>Des bus relient Arles aux Saintes-Maries-de-la-Mer, avec un arrêt au parc ornithologique.</p>',typo('<p>La ligne A50 du réseau Envia part de la gare d’Arles, s’arrête au parc ornithologique (arrêt Pont de Gau, environ 45 minutes) et continue jusqu’aux Saintes-Maries-de-la-Mer, en moins d’une heure. Horaires d’hiver, du lundi au samedi, jusqu’au 31 mars :</p>'
+tbl(['Gare d’Arles','Pont de Gau','Les Saintes-Maries'],list(zip(BA,BG,BS)))+tbl(['Les Saintes-Maries','Pont de Gau','Gare d’Arles'],list(zip(RS,RG,RA)))
+'<p>Attention : aucun bus n’est annoncé le dimanche en hiver, et la ligne ne circule ni le 25 décembre ni le 1er janvier. Certains bus peuvent être réservés aux jours d’école : vérifiez votre horaire sur tout-envia.com. Le ticket s’achète à bord.</p>'))
rep(EN,Q,'<p>Buses link Arles and Saintes-Maries-de-la-Mer, stopping at the bird park.</p>','<p>Envia line A50 leaves from Arles station, stops at the bird park (Pont de Gau stop, about 45 minutes) and goes on to Saintes-Maries-de-la-Mer, in under an hour. Winter timetable, Monday to Saturday, until 31 March:</p>'
+tbl(['Arles station','Pont de Gau','Saintes-Maries'],[tuple(map(en,x)) for x in zip(BA,BG,BS)])+tbl(['Saintes-Maries','Pont de Gau','Arles station'],[tuple(map(en,x)) for x in zip(RS,RG,RA)])
+'<p>Note that no Sunday buses are listed in winter, and the line does not run on 25 December or 1 January. Some buses may only run on school days, so check your time on tout-envia.com. You can buy your ticket on board.</p>')
before(FR,P,I,typo('<h2 id="noel-2026">Noël aux Saintes-Maries-de-la-Mer</h2><p>Le village vit ses fêtes dehors, avec les chevaux et les taureaux. Les chalets de Noël ouvrent du 19 décembre 2026 au 3 janvier 2027, de 11 h à 19 h, et jusqu’à 23 h les 19, 26 et 30 décembre et le 1er janvier. Ils sont fermés le 25 décembre.</p><ol class="agenda">'+ag([
('19 déc.','Lancement des fêtes','Abrivado aux flambeaux à 19 h (des gardians à cheval encadrent les taureaux), puis spectacle équestre et son et lumière à 19 h 30.'),
('20 déc.','Roussataïo et bain de fin d’année','Lâcher de chevaux à 12 h, baignade plage des Amphores à 15 h 30.'),
('24 déc.','Crèche vivante et messe','Défilé des santons à 19 h depuis les arènes, procession et messe à 20 h à l’église ; gratuit.'),
('26 déc.','Deuxième soirée aux flambeaux','Défilé à 18 h, abrivado à 19 h, spectacle à 19 h 30.'),
('31 déc.','Feu d’artifice à 19 h','Sur la plage des Arènes, une heure pratique avec des enfants.'),
('1er janv.','Abrivado et roussataïo du Nouvel An','À 11 h 30 et 12 h, spectacle de 14 h à 16 h, musique jusqu’à 22 h.')])
+'</ol><p>Pendant une abrivado, restez derrière les barrières et tenez les enfants par la main : les chevaux passent vite et tout près.</p>'))
before(EN,Q,I,'<h2 id="christmas-2026">Christmas in Saintes-Maries-de-la-Mer</h2><p>The village celebrates outdoors, with its horses and bulls. The Christmas stalls are open from 19 December 2026 to 3 January 2027, 11 am to 7 pm, and until 11 pm on 19, 26 and 30 December and 1 January. They are closed on 25 December.</p><ol class="agenda">'+ag([
('19 Dec','The celebrations begin','Torchlit abrivado at 7 pm (riders on horseback escorting the bulls), then a horse show with sound and light at 7.30 pm.'),
('20 Dec','Roussataïo and end-of-year swim','Horses run loose through the village at noon; swim at the Amphores beach at 3.30 pm.'),
('24 Dec','Living nativity and Mass','Parade from the arena at 7 pm, procession and Mass at the church at 8 pm; free.'),
('26 Dec','Second torchlit evening','Parade at 6 pm, abrivado at 7 pm, show at 7.30 pm.'),
('31 Dec','Fireworks at 7 pm','On the Arènes beach, a handy time if you have children.'),
('1 Jan','New Year’s abrivado and roussataïo','At 11.30 am and noon, a show from 2 to 4 pm and music until 10 pm.')])
+'</ol><p>During an abrivado, stay behind the barriers and hold children by the hand: the horses pass fast and very close.</p>')
rep(FR,P,'<li><strong>Pèlerinage des gitans</strong>',typo('<li><strong>Parc ornithologique du Pont de Gau</strong> : tous les jours de 10 h à 17 h d’octobre à mars, de 9 h à 18 h d’avril à septembre, fermé le 25 décembre. 8,50 € pour un adulte, 5 € pour un enfant. Le parcours balisé fait 2,6 km.</li><li><strong>Au parc pendant les vacances de Noël</strong> : jeu de piste tous les jours (6 € le livret), visite guidée sur le flamant rose du 28 au 31 décembre à 14 h (13 €, 6 € de 4 à 12 ans).</li>')+'<li><strong>Pèlerinage des gitans</strong>')
rep(EN,Q,'<li><strong>Gypsy pilgrimage</strong>','<li><strong>Pont de Gau bird park</strong>: daily 10 am to 5 pm from October to March, 9 am to 6 pm from April to September, closed on 25 December. €8.50 for adults, €5 for children. The marked trail is 2.6 km long.</li><li><strong>At the park over Christmas</strong>: a trail game every day (€6 for the booklet), and a guided flamingo tour from 28 to 31 December at 2 pm (€13, €6 for ages 4 to 12).</li><li><strong>Gypsy pilgrimage</strong>')
rep(FR,P,'Tarifs et horaires relevés en novembre 2026','Tarifs et horaires relevés en décembre 2026'); rep(EN,Q,'Prices and opening times checked in November 2026','Prices and opening times checked in December 2026')
faq(FR,P,'Faut-il une voiture pour visiter la Camargue ?','C’est plus pratique, mais le bus A50 relie la gare d’Arles au parc ornithologique et aux Saintes-Maries-de-la-Mer : six allers et six retours par jour en hiver, du lundi au samedi. Aucun bus n’est annoncé le dimanche en hiver.','fr')
faq(EN,Q,'Do you need a car to visit the Camargue?','It is more practical, but bus A50 links Arles station, the bird park and Saintes-Maries-de-la-Mer, with six buses each way in winter, Monday to Saturday. No Sunday buses are listed in winter.','en')
add(FR,P,'Quels sont les horaires et le prix du parc ornithologique du Pont de Gau ?','En hiver, d’octobre à mars, tous les jours de 10 h à 17 h ; d’avril à septembre, de 9 h à 18 h. Fermé le 25 décembre. Entrée à 8,50 € pour un adulte et 5 € pour un enfant.','fr')
add(EN,Q,'What are the opening hours and prices at the Pont de Gau bird park?','In winter, from October to March, daily 10 am to 5 pm; from April to September, 9 am to 6 pm. Closed on 25 December. Entry is €8.50 for adults and €5 for children.','en')
retitle.apply(FR,P,'Camargue en hiver : flamants roses, bus et Noël','Pont de Gau : 10 h-17 h en hiver, 8,50 €. Bus A50 depuis Arles, fêtes aux Saintes-Maries : abrivados et feu d’artifice le 31 décembre à 19 h.')
retitle.apply(EN,Q,'The Camargue in Winter: Flamingos, Bus and Christmas','Pont de Gau bird park: 10 am-5 pm in winter, €8.50. Bus A50 from Arles, and Christmas in Saintes-Maries, with fireworks at 7 pm on 31 December.','en')
# ===== Gordes =====
P,Q='provence/gordes','provence/gordes'
insert(FR,P,'<h2>'+T+' le Luberon</h2>',typo('<h2 id="hiver-2026">Que visiter cet hiver ?</h2>'+tbl(['Lieu','Horaires','Prix'],[
('Marché de Noël de Gordes, au château','samedi 19 et dimanche 20 décembre, 10 h-18 h','gratuit'),
('Village des Bories','10 h-17 h en décembre et en janvier, dès 9 h en février ; fermé le 25 décembre et le 1er janvier','8 €, 4 € de 12 à 17 ans, gratuit avant 12 ans'),
('Abbaye de Sénanque','sur réservation ; fermée le dimanche matin, le 25 décembre et le 1er janvier','8 €, 4 € de 6 à 17 ans'),
('<a href="../roussillon/">Sentier des ocres</a>, Roussillon','11 h-16 h en décembre ; <strong>fermé du 22 au 25 décembre 2026</strong> pour travaux, puis le 1er janvier ; ouvert les 2 et 3 janvier','3,50 €')])
+'<p>Au village des Bories, la dernière entrée se fait 30 minutes avant la fermeture. En décembre, le soleil se couche vers 17 h : faites Roussillon en fin de matinée, les Bories après le déjeuner, et gardez Gordes pour la lumière du soir.</p><p class="maj">Horaires et tarifs relevés le 16 décembre 2026 auprès de Destination Luberon et de la mairie de Roussillon ; vérifiez avant de partir.</p>'))
insert(EN,Q,'<h2>Our tips for visiting the Luberon</h2>','<h2 id="winter-2026">What can you visit this winter?</h2>'+tbl(['Place','Opening hours','Price'],[
('Gordes Christmas market, at the castle','Saturday 19 and Sunday 20 December, 10 am-6 pm','free'),
('Village des Bories','10 am-5 pm in December and January, from 9 am in February; closed on 25 December and 1 January','€8, €4 for ages 12 to 17, free under 12'),
('Sénanque Abbey','by booking; closed on Sunday mornings, 25 December and 1 January','€8, €4 for ages 6 to 17'),
('<a href="../roussillon/">Ochre Trail</a>, Roussillon','11 am-4 pm in December; <strong>closed from 22 to 25 December 2026</strong> for works, and on 1 January; open on 2 and 3 January','€3.50')])
+'<p>At the Village des Bories, last entry is 30 minutes before closing. In December the sun sets at around 5 pm: see Roussillon late in the morning, the Bories after lunch, and keep Gordes for the evening light.</p><p class="maj">Hours and prices checked on 16 December 2026 with Destination Luberon and Roussillon town hall; check before you go.</p>')
add(FR,P,'Quand a lieu le marché de Noël de Gordes en 2026 ?','Le samedi 19 et le dimanche 20 décembre 2026, de 10 h à 18 h, au château de Gordes. L’entrée est gratuite.','fr')
add(EN,Q,'When is the Gordes Christmas market in 2026?','On Saturday 19 and Sunday 20 December 2026, 10 am to 6 pm, at Gordes castle. Entry is free.','en')
add(FR,P,'Combien coûte le village des Bories à Gordes ?','8 € pour un adulte, 4 € de 12 à 17 ans et pour les étudiants, gratuit pour les moins de 12 ans. En décembre et en janvier, il ouvre de 10 h à 17 h, sauf le 25 décembre et le 1er janvier.','fr')
add(EN,Q,'How much is the Village des Bories in Gordes?','€8 for adults, €4 for ages 12 to 17 and students, free under 12. In December and January it opens 10 am to 5 pm, except on 25 December and 1 January.','en')
retitle.apply(FR,P,'Gordes : marché de Noël, Bories et abbaye de Sénanque','Marché de Noël au château de Gordes les 19 et 20 décembre 2026. Horaires d’hiver et prix : village des Bories 8 €, abbaye de Sénanque 8 €, ocres 3,50 €.')
retitle.apply(EN,Q,'Gordes: Christmas Market, Bories and Sénanque Abbey','Christmas market at Gordes castle on 19 and 20 December 2026. Winter hours and prices: Village des Bories €8, Sénanque Abbey €8, Ochre Trail €3.50.','en')
# ===== Roussillon =====
P=Q='provence/roussillon'
rep(FR,P,'tous les jours de février à début janvier, avec des horaires qui suivent les saisons ; fermé en janvier.</li>',typo('en décembre, de 11 h à 16 h (arrivez avant 15 h). <strong>Fermé du 22 au 25 décembre 2026</strong> pour travaux, puis le 1er janvier. Ouvert les 2 et 3 janvier 2027 de 11 h à 16 h, puis du 6 au 28 février aux mêmes heures. Le reste de l’année, les horaires s’allongent avec les saisons, jusqu’au soir en été.</li>'))
rep(EN,Q,'every day from February to early January, with hours that follow the seasons; closed in January.</li>','in December, 11 am to 4 pm (arrive before 3 pm). <strong>Closed from 22 to 25 December 2026</strong> for works, and on 1 January. Open on 2 and 3 January 2027 from 11 am to 4 pm, then from 6 to 28 February at the same times. For the rest of the year, hours get longer with the seasons, into the evening in summer.</li>')
rep(FR,P,'Tarifs et horaires relevés en novembre 2026 auprès de l’office de tourisme du Pays d’Apt Luberon','Tarifs et horaires relevés en décembre 2026 auprès de la mairie de Roussillon et de l’office de tourisme du Luberon')
rep(EN,Q,'Prices and hours checked in November 2026 with the Pays d’Apt Luberon tourist office','Prices and hours checked in December 2026 with Roussillon town hall and the Luberon tourist office')
faq(FR,P,'Le sentier des ocres est-il ouvert en hiver ?','Oui en décembre, de 11 h à 16 h, mais il est fermé du 22 au 25 décembre 2026 pour travaux et le 1er janvier. Il ouvre les 2 et 3 janvier 2027, puis du 6 au 28 février de 11 h à 16 h.','fr')
faq(EN,Q,'Is the Ochre Trail open in winter?','Yes in December, 11 am to 4 pm, but it is closed from 22 to 25 December 2026 for works and on 1 January. It opens on 2 and 3 January 2027, then from 6 to 28 February from 11 am to 4 pm.','en')
retitle.apply(FR,P,'Sentier des ocres de Roussillon : horaires et prix','Sentier des ocres : 3,50 €, 11 h-16 h en décembre, fermé du 22 au 25 décembre 2026 pour travaux. Durée des boucles, accès et conseils à Roussillon.')
retitle.apply(EN,Q,'Roussillon Ochre Trail: Opening Hours and Price','Ochre Trail: €3.50, 11 am-4 pm in December, closed from 22 to 25 December 2026 for works. Length of the loops, getting there and tips.','en')
for a,b in (('bretagne/rennes','brittany/rennes'),('bretagne/cancale','brittany/cancale'),('chateaux-de-la-loire/amboise','loire-valley/amboise'),('provence/camargue',)*2,('provence/gordes',)*2,('provence/roussillon',)*2): stamp(FR,a); stamp(EN,b)
