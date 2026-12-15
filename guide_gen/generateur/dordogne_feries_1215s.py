# « Dordogne : ce qui est ouvert le 25 décembre et le 1er janvier » FR+EN (15/12/2026, passage de 19 h 47) — « sur place » / fêtes.
# Sources relevées le 15/12/2026 : dordogne-perigord-tourisme.fr « crèches du Périgord noir » 1/12/2026-3/01/2027 (Roque St-Christophe, Castelnaud, Marqueyssac, Milandes,
# Roc de Cazelle, Proumeyssac, Reignac : horaires + 25/12 et 1/01) ; castelnaud.com (vacances 10-17 h, 25/12 14-17 h, dernière entrée 1 h avant, 13,60/6,80 €) ;
# fiche Castelnaud Noël (màj 9/12 : visite nocturne 17 h 30 les 26-30/12 et 1/01, 14,90/7,50 €) ; Milandes Noël (fermé 25/12 et 1/01, 15/9,50 €) ;
# programme officiel Noël Sarlat 2026 (marché 10-20 h, 22 h ven.-sam., 18 h les 24 et 31, marché et patinoire fermés le 25, patinoire 5 €) ;
# fiches Reignac 12,50/7/5 €, Roque 11,90/7,50/5 €, Cazelle 9,90/5,50 €, Proumeyssac 13,60/11,40/9,90 € (basse saison, pas de visite 11 h 30-14 h 30) ;
# musée national de Préhistoire (19/12-3/01, 9 h 30-12 h 30 / 14-17 h 30, 16 h les 24 et 31, fermé 25/12 et 1/01) ;
# Lascaux IV : fiche 10-18 h jusqu'au 3/01 ; fermé 25/12 et 1/01 = page du guide (nov. 2026) ; fermeture 4/01-6/02, réouverture 7/02 (bienendordogne.fr citant lascaux.fr).
# Périgueux (programme officiel 2026, PDF) : village 4/12-2/01 fermé 25/12 et 1/01, patinoire idem 6/4 €, fête foraine 5/12-3/01 ouverte 25/12 et 1/01 ; Bergerac : marché 4-27/12, fermé le 25.
# Beynac : jours fériés non confirmés par le site officiel → « appelez ».
import sys,re; sys.path.insert(0,'/tmp/g')
from winter_gen import build
def nb(s): return re.sub(r'(?<=\d) (?=h\b|€|décembre|janvier|février|km|minutes)','\xa0',re.sub(r'(?<=\d h) (?=\d\d\b)','\xa0',s))
F=nb('''<p>Bonne surprise dans le Périgord noir : deux grands sites restent ouverts même le jour de Noël, le château de Castelnaud et les jardins de Marqueyssac, l’après-midi. Le 1er janvier, le choix est plus large : trois sites troglodytiques de la vallée de la Vézère rouvrent à 13 h. Voici le détail, jour par jour.</p>
<h2>Ouvert ou fermé : le tableau des fêtes</h2>
<table class="tbl"><thead><tr><th>Site</th><th>25 décembre 2026</th><th>1er janvier 2027</th></tr></thead><tbody>
<tr><td>Château de Castelnaud</td><td><strong>14 h-17 h</strong></td><td><strong>10 h-17 h</strong></td></tr>
<tr><td>Jardins de Marqueyssac</td><td><strong>14 h-17 h</strong></td><td><strong>11 h-17 h</strong></td></tr>
<tr><td>Fête foraine de Périgueux</td><td><strong>Dès 14 h</strong></td><td><strong>Dès 14 h</strong></td></tr>
<tr><td>Roque Saint-Christophe</td><td>Fermé</td><td><strong>13 h-17 h</strong></td></tr>
<tr><td>Maison forte de Reignac</td><td>Fermé</td><td><strong>13 h-18 h</strong></td></tr>
<tr><td>Grottes du Roc de Cazelle</td><td>Fermé</td><td><strong>13 h-17 h</strong></td></tr>
<tr><td>Château des Milandes</td><td>Fermé</td><td>Fermé</td></tr>
<tr><td>Gouffre de Proumeyssac</td><td>Fermé</td><td>Fermé</td></tr>
<tr><td>Lascaux IV</td><td>Fermé</td><td>Fermé</td></tr>
<tr><td>Musée national de Préhistoire</td><td>Fermé</td><td>Fermé</td></tr>
<tr><td>Marché de Noël de Sarlat</td><td>Fermé</td><td>Terminé</td></tr>
</tbody></table>
<p>Le <a href="../../aquitaine/chateau-de-beynac/">château de Beynac</a> annonce une ouverture toute l’année, mais son site ne précise pas ces deux jours fériés : appelez avant de venir (05 53 29 50 40).</p>
<h2>Le 25 décembre : Castelnaud et Marqueyssac</h2>
<p>Les deux sites sont voisins, à environ 3 km l’un de l’autre, et ouvrent tous les deux de 14 h à 17 h. En trois heures, il est difficile de bien voir les deux : la dernière entrée se fait une heure avant la fermeture, et il faut environ 2 heures pour chacun. Choisissez selon la météo.</p>
<ul><li><strong>S’il pleut, <a href="../../aquitaine/chateau-de-castelnaud/">Castelnaud</a></strong> : les salles abritent le musée de la guerre au Moyen Âge, une crèche et une exposition en Playmobil. 13,60 € par adulte, 6,80 € de 10 à 17 ans, gratuit pour les moins de 10 ans.</li>
<li><strong>S’il fait beau, <a href="../../aquitaine/jardins-de-marqueyssac/">Marqueyssac</a></strong> : les buis taillés et le belvédère au-dessus de la Dordogne. Tarifs 2026 : 12,90 € par adulte, 6,50 € de 10 à 17 ans, gratuit pour les moins de 10 ans.</li></ul>
<p>À Sarlat, le marché de Noël et la patinoire sont fermés toute la journée du 25, mais la vieille ville se parcourt librement. À <a href="../../aquitaine/perigueux/">Périgueux</a>, la fête foraine des allées Tourny est annoncée ouverte le 25 décembre et le 1er janvier à partir de 14 h ; le village de Noël et la patinoire, eux, sont fermés ces deux jours.</p>
<h2>Le 1er janvier : châteaux le matin, falaises l’après-midi</h2>
<p>Castelnaud ouvre dès 10 h et Marqueyssac dès 11 h. L’après-midi, trois sites de la vallée de la Vézère prennent le relais à partir de 13 h :</p>
<ul><li><strong>La Roque Saint-Christophe</strong>, à Peyzac-le-Moustier : une falaise habitée pendant des millénaires, avec une grande crèche pendant les fêtes. 11,90 €, 7,50 € de 15 à 17 ans, 5 € de 8 à 14 ans, gratuit avant 8 ans.</li>
<li><strong>La maison forte de Reignac</strong>, à Tursac : un château bâti dans la falaise, en grande partie à l’abri. 12,50 €, 7 € de 15 à 17 ans, 5 € de 8 à 14 ans, gratuit avant 8 ans.</li>
<li><strong>Les grottes du Roc de Cazelle</strong>, aux Eyzies : la vie des hommes de la préhistoire en scènes grandeur nature. 9,90 €, 5,50 € de 5 à 13 ans, gratuit avant 5 ans.</li></ul>
<p>En fin de journée, Castelnaud propose une visite théâtrale nocturne, « Dans les pas d’Aliénor », à 17 h 30 : 14,90 € par adulte, 7,50 € de 11 à 17 ans, sur réservation. Elle a lieu aussi du 26 au 30 décembre.</p>
<h2>Les autres jours des vacances</h2>
<ul><li><strong>Castelnaud</strong> : 10 h-17 h du 20 décembre au 3 janvier. <strong>Marqueyssac</strong> : 11 h-17 h.</li>
<li><strong><a href="../../aquitaine/chateau-des-milandes/">Les Milandes</a></strong> : 10 h-19 h jusqu’au 3 janvier, sauf les 25 décembre et 1er janvier. 15 €, 9,50 € de 5 à 16 ans.</li>
<li><strong>Roque Saint-Christophe</strong> : 10 h-17 h 30. <strong>Reignac</strong> : 10 h-18 h. <strong>Roc de Cazelle</strong> : 10 h-17 h.</li>
<li><strong>Gouffre de Proumeyssac</strong>, à Audrix : 10 h 30-17 h du 20 décembre au 3 janvier, sans visite entre 11 h 30 et 14 h 30. 13,60 €, 11,40 € de 12 à 17 ans, 9,90 € de 4 à 11 ans.</li>
<li><strong><a href="../../aquitaine/lascaux/">Lascaux IV</a></strong> : 10 h-18 h, sur créneau à réserver, 23 € dès 13 ans. Le site ferme ensuite à partir du 4 janvier, avec une réouverture annoncée le 7 février 2027.</li>
<li><strong>Musée national de Préhistoire</strong>, aux Eyzies : 9 h 30-12 h 30 et 14 h-17 h 30, fermeture à 16 h les 24 et 31 décembre.</li>
<li><strong>Marché de Noël de <a href="../../aquitaine/sarlat-la-caneda/">Sarlat</a></strong> : 10 h-20 h, jusqu’à 22 h le vendredi et le samedi, fermeture à 18 h les 24 et 31 décembre. Patinoire : 5 € la séance d’une heure.</li></ul>
<h2>Bien préparer sa journée</h2>
<p>La nuit tombe tôt et la plupart des sites ferment à 17 h : commencez par celui qui compte le plus pour vous. Prévoyez une voiture : la plupart de ces sites sont loin d’une gare. Sans voiture, Sarlat reste accessible depuis Bordeaux : voir <a href="../bordeaux-sarlat-train/">les trains Bordeaux-Sarlat</a>. Vous passez par Bordeaux ? Voir aussi <a href="../bordeaux-25-decembre-1er-janvier/">ce qui est ouvert à Bordeaux ces deux jours-là</a>.</p>
<p class="maj">Horaires et tarifs relevés le 15 décembre 2026 auprès de Dordogne-Périgord Tourisme, de l’office de tourisme de Sarlat, du programme de Noël de Périgueux et du château de Castelnaud (Lascaux IV les 25 décembre et 1er janvier : relevé en novembre 2026) ; ils peuvent changer, appelez avant de faire la route.</p>''')
E_='''<p>Good news in the Périgord Noir: two major sights stay open even on Christmas Day, the Château de Castelnaud and the Marqueyssac gardens, both in the afternoon. On New Year’s Day the choice is wider, as three cliff and cave sites in the Vézère valley reopen at 1 pm. Here is the full picture, day by day.</p>
<h2>Open or closed: the holiday table</h2>
<table class="tbl"><thead><tr><th>Sight</th><th>25 December 2026</th><th>1 January 2027</th></tr></thead><tbody>
<tr><td>Château de Castelnaud</td><td><strong>2-5 pm</strong></td><td><strong>10 am-5 pm</strong></td></tr>
<tr><td>Marqueyssac gardens</td><td><strong>2-5 pm</strong></td><td><strong>11 am-5 pm</strong></td></tr>
<tr><td>Périgueux funfair</td><td><strong>From 2 pm</strong></td><td><strong>From 2 pm</strong></td></tr>
<tr><td>La Roque Saint-Christophe</td><td>Closed</td><td><strong>1-5 pm</strong></td></tr>
<tr><td>Maison forte de Reignac</td><td>Closed</td><td><strong>1-6 pm</strong></td></tr>
<tr><td>Roc de Cazelle caves</td><td>Closed</td><td><strong>1-5 pm</strong></td></tr>
<tr><td>Château des Milandes</td><td>Closed</td><td>Closed</td></tr>
<tr><td>Gouffre de Proumeyssac</td><td>Closed</td><td>Closed</td></tr>
<tr><td>Lascaux IV</td><td>Closed</td><td>Closed</td></tr>
<tr><td>National Museum of Prehistory</td><td>Closed</td><td>Closed</td></tr>
<tr><td>Sarlat Christmas market</td><td>Closed</td><td>Over</td></tr>
</tbody></table>
<p>The <a href="../../aquitaine/chateau-de-beynac/">Château de Beynac</a> says it opens all year, but its website does not mention these two public holidays: call before you go (+33 5 53 29 50 40).</p>
<h2>Christmas Day: Castelnaud and Marqueyssac</h2>
<p>The two are neighbours, about 3 km apart, and both open from 2 pm to 5 pm. Three hours is too short to do justice to both: last admission is one hour before closing, and each takes about 2 hours. Let the weather decide.</p>
<ul><li><strong>If it rains, <a href="../../aquitaine/chateau-de-castelnaud/">Castelnaud</a></strong>: its rooms hold the museum of medieval warfare, plus a Playmobil nativity scene and exhibition. €13.60 for adults, €6.80 for ages 10 to 17, free under 10.</li>
<li><strong>If it is fine, <a href="../../aquitaine/jardins-de-marqueyssac/">Marqueyssac</a></strong>: clipped boxwood and a belvedere high above the Dordogne. 2026 prices: €12.90 for adults, €6.50 for ages 10 to 17, free under 10.</li></ul>
<p>In Sarlat, the Christmas market and the ice rink are closed all day on the 25th, but you can still wander through the old town. In <a href="../../aquitaine/perigueux/">Périgueux</a>, the funfair on the Allées Tourny is announced as open on 25 December and 1 January from 2 pm; the Christmas village and the ice rink are closed on both days.</p>
<h2>New Year’s Day: castles in the morning, cliffs in the afternoon</h2>
<p>Castelnaud opens at 10 am and Marqueyssac at 11 am. In the afternoon, three sites in the Vézère valley take over from 1 pm:</p>
<ul><li><strong>La Roque Saint-Christophe</strong>, in Peyzac-le-Moustier: a cliff lived in for thousands of years, with a large nativity scene over the holidays. €11.90, €7.50 for ages 15 to 17, €5 for ages 8 to 14, free under 8.</li>
<li><strong>Maison forte de Reignac</strong>, in Tursac: a castle built into the rock face, mostly under cover. €12.50, €7 for ages 15 to 17, €5 for ages 8 to 14, free under 8.</li>
<li><strong>The Roc de Cazelle caves</strong>, in Les Eyzies: prehistoric life in full-size scenes. €9.90, €5.50 for ages 5 to 13, free under 5.</li></ul>
<p>At the end of the day, Castelnaud runs a theatrical evening tour in French, “Dans les pas d’Aliénor”, at 5.30 pm: €14.90 for adults, €7.50 for ages 11 to 17, booking required. It also runs from 26 to 30 December.</p>
<h2>The other days of the holidays</h2>
<ul><li><strong>Castelnaud</strong>: 10 am-5 pm from 20 December to 3 January. <strong>Marqueyssac</strong>: 11 am-5 pm.</li>
<li><strong><a href="../../aquitaine/chateau-des-milandes/">Les Milandes</a></strong>: 10 am-7 pm until 3 January, except 25 December and 1 January. €15, €9.50 for ages 5 to 16.</li>
<li><strong>La Roque Saint-Christophe</strong>: 10 am-5.30 pm. <strong>Reignac</strong>: 10 am-6 pm. <strong>Roc de Cazelle</strong>: 10 am-5 pm.</li>
<li><strong>Gouffre de Proumeyssac</strong>, in Audrix: 10.30 am-5 pm from 20 December to 3 January, with no tours between 11.30 am and 2.30 pm. €13.60, €11.40 for ages 12 to 17, €9.90 for ages 4 to 11.</li>
<li><strong><a href="../../aquitaine/lascaux/">Lascaux IV</a></strong>: 10 am-6 pm, timed slots to book ahead, €23 from age 13. It then closes from 4 January, with reopening announced for 7 February 2027.</li>
<li><strong>National Museum of Prehistory</strong>, in Les Eyzies: 9.30 am-12.30 pm and 2-5.30 pm, closing at 4 pm on 24 and 31 December.</li>
<li><strong><a href="../../aquitaine/sarlat-la-caneda/">Sarlat</a> Christmas market</strong>: 10 am-8 pm, until 10 pm on Fridays and Saturdays, closing at 6 pm on 24 and 31 December. Ice rink: €5 for a one-hour session.</li></ul>
<h2>Planning your day</h2>
<p>It gets dark early and most sights close at 5 pm, so start with the one you care about most. Plan on having a car: most of these sights are far from a railway station. Without one, Sarlat can be reached from Bordeaux: see <a href="../bordeaux-to-sarlat-train/">Bordeaux to Sarlat trains</a>. Passing through Bordeaux? See <a href="../bordeaux-christmas-day-new-years-day/">what is open in Bordeaux on the same two days</a>.</p>
<p class="maj">Opening hours and prices checked on 15 December 2026 with Dordogne-Périgord Tourisme, the Sarlat tourist office, the Périgueux Christmas programme and the Château de Castelnaud (Lascaux IV on 25 December and 1 January: checked in November 2026); they may change, call before you set off.</p>'''
A='aquitaine/'
P=dict(photo='chateau-de-castelnaud', og='chateau-de-castelnaud', date='2026-12-15',
 acts=[({'fr':A+'chateau-des-milandes','en':A+'chateau-des-milandes'},0),({'fr':A+'jardins-de-marqueyssac','en':A+'jardins-de-marqueyssac'},0)],
 fr=dict(path='idees/dordogne-25-decembre-1er-janvier', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='Dordogne le 25 décembre',
  title='Dordogne le 25 décembre et le 1er janvier : sites ouverts',
  desc='Castelnaud et Marqueyssac ouvrent le 25 décembre de 14 h à 17 h. Reignac, Roque Saint-Christophe : 1er janvier dès 13 h. Horaires et prix.',
  h1='Dordogne : que faire le 25 décembre et le 1er janvier',
  lead='Un château et des jardins ouverts le jour de Noël, des falaises habitées le 1er janvier : ce qui ouvre vraiment en Périgord noir pendant les deux jours fériés, avec les horaires et les prix.',
  body=F, book_lead='À réserver pour les fêtes dans la vallée de la Dordogne.',
  faq=[('Quel château de Dordogne est ouvert le 25 décembre ?','Le château de Castelnaud, de 14 h à 17 h, dernière entrée une heure avant la fermeture. Les jardins de Marqueyssac ouvrent aux mêmes heures. Le château des Milandes est fermé.'),
       ('Que faire en Dordogne le 1er janvier 2027 ?','Le château de Castelnaud (10 h-17 h), les jardins de Marqueyssac (11 h-17 h), la Roque Saint-Christophe et le Roc de Cazelle (13 h-17 h), la maison forte de Reignac (13 h-18 h).'),
       ('Le marché de Noël de Sarlat est-il ouvert le 25 décembre ?','Non, le marché et la patinoire sont fermés toute la journée. Ils ferment à 18 h le 24 et le 31 décembre, dernier jour du marché.'),
       ('Lascaux est-il ouvert pendant les vacances de Noël ?','Oui, de 10 h à 18 h jusqu’au 3 janvier 2027, sauf le 25 décembre et le 1er janvier, sur créneau à réserver. Le site ferme ensuite, avec une réouverture annoncée le 7 février.'),
       ('Le gouffre de Proumeyssac est-il ouvert à Noël ?','Il est fermé le 25 décembre et le 1er janvier. Les autres jours, du 20 décembre au 3 janvier, il ouvre de 10 h 30 à 17 h, sans visite entre 11 h 30 et 14 h 30.')],
  cards_t='Nos guides du Périgord noir', cards=[dict(href=A+'chateau-de-castelnaud/',photo='chateau-de-castelnaud',name='Castelnaud',txt='La forteresse ouverte même le jour de Noël.'),dict(href=A+'jardins-de-marqueyssac/',photo='jardins-de-marqueyssac',name='Marqueyssac',txt='Les jardins suspendus au-dessus de la Dordogne.'),dict(href=A+'sarlat-la-caneda/',photo='sarlat-la-caneda',name='Sarlat',txt='La ville médiévale et son marché de Noël.')]),
 en=dict(path='ideas/dordogne-christmas-day-new-years-day', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Dordogne on Christmas Day',
  title='Dordogne on Christmas Day and 1 January: What’s Open',
  desc='Castelnaud and Marqueyssac open 2-5 pm on 25 December. Reignac and La Roque Saint-Christophe open from 1 pm on 1 January. Hours and prices.',
  h1='Dordogne: what to do on Christmas Day and New Year’s Day',
  lead='A castle and gardens open on Christmas Day, cliff dwellings on New Year’s Day: what really opens in the Périgord Noir on the two public holidays, with hours and prices.',
  body=E_, book_lead='To book for the holidays in the Dordogne valley.',
  faq=[('Which castle in the Dordogne is open on Christmas Day?','The Château de Castelnaud, from 2 pm to 5 pm, last admission one hour before closing. The Marqueyssac gardens keep the same hours. Les Milandes is closed.'),
       ('What to do in the Dordogne on 1 January 2027?','The Château de Castelnaud (10 am-5 pm), the Marqueyssac gardens (11 am-5 pm), La Roque Saint-Christophe and the Roc de Cazelle (1-5 pm), the Maison forte de Reignac (1-6 pm).'),
       ('Is the Sarlat Christmas market open on Christmas Day?','No, the market and the ice rink are closed all day. They close at 6 pm on 24 December and on 31 December, the last day of the market.'),
       ('Is Lascaux open over the Christmas holidays?','Yes, 10 am to 6 pm until 3 January 2027, except 25 December and 1 January, with timed slots to book. It then closes, with reopening announced for 7 February.'),
       ('Is the Gouffre de Proumeyssac open at Christmas?','It is closed on 25 December and 1 January. On the other days from 20 December to 3 January it opens 10.30 am to 5 pm, with no tours between 11.30 am and 2.30 pm.')],
  cards_t='Our Périgord Noir guides', cards=[dict(href=A+'chateau-de-castelnaud/',photo='chateau-de-castelnaud',name='Castelnaud',txt='The fortress that opens even on Christmas Day.'),dict(href=A+'jardins-de-marqueyssac/',photo='jardins-de-marqueyssac',name='Marqueyssac',txt='Hanging gardens above the Dordogne.'),dict(href=A+'sarlat-la-caneda/',photo='sarlat-la-caneda',name='Sarlat',txt='The medieval town and its Christmas market.')]))
P['fr']['faq']=[(q,nb(a)) for q,a in P['fr']['faq']]
for l in ('fr','en'):
    assert len(P[l]['title'])<=58,(l,len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,len(P[l]['desc']))
for l in ('fr','en'): print(build(P,l))
