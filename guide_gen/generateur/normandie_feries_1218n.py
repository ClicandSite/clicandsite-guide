# « Normandie : ce qui est ouvert le 25 décembre et le 1er janvier » FR+EN (18/12/2026, passage de 1 h 47) — « sur place » / fêtes.
# Sources : faits déjà vérifiés et publiés cette semaine dans les pages du guide (relevés du 16/12/2026 sur les sites officiels) :
#  mont-saint-michel (abbaye fermée 25/12 et 1/01, ouverte 24, 26, 31 de 9 h 30 à 18 h ; Traces de Géants 18 h-minuit jusqu'au 3/01, gratuit, y compris 25 et 1/01 ;
#  balades contées 18-21 h du 19/12 au 3/01 sauf 24 et 31, 8/5 € ; marées coef. 96-99 du 25 au 27) ; caen (Mémorial 9 h 30-18 h en décembre, fermé 25/12 et 1/01, fermeture 4-25/01 ;
#  marché de Noël jusqu'au 29/12, fermé le 25, stands fermés dès 16 h le 24) ; plages-du-debarquement (tableau des musées : Overlord, Juno, Airborne, cimetière américain) ;
#  bayeux (musée de la bataille fermé 25/12 et 1/01 ; son et lumière 19/12-2/01 sauf 24, 25, 31 et 1/01 ; marché 11-23/12) ;
#  honfleur (marché de Noël 18/12-3/01, 11-18 h le 25 et le 1/01 ; musée Boudin fermé) ; deauville (Franciscaines fermées le 25, Trouville marché jusqu'au 3/01) ; etretat (sentiers libres).
# Relevé le 18/12/2026 : marché de Noël de Rouen 25/11-27/12, fermé le 25, chalets fermés à 18 h le 24, dimanche 27 de 11 h à 20 h (evous.fr 28/11/2026 ; visiterouen.com : dates) ;
#  Gros-Horloge : du mardi au dimanche 14-18 h jusqu'au 31/12, jours fériés non précisés (visiterouen.com) ; musée des Beaux-Arts : 10-18 h sauf mardi, jours fériés non précisés (seine-maritime-tourisme.com).
import sys,re; sys.path.insert(0,'/tmp/g')
from winter_gen import build
def nb(s): return re.sub(r'(?<=\d) (?=h\b|€|décembre|janvier|février|km|minutes)','\xa0',re.sub(r'(?<=\d h) (?=\d\d\b)','\xa0',s))
N='normandie/'; NE='normandy/'
F=nb('''<p>En Normandie, le 25 décembre et le 1er janvier, presque tous les musées ferment, abbaye du Mont-Saint-Michel et Mémorial de Caen compris. Il reste pourtant de belles sorties : le Mont lui-même, illuminé le soir, le marché de Noël de Honfleur, ouvert ces deux jours, et les grands paysages en accès libre, des falaises d’Étretat aux plages du Débarquement. Voici ce qui ouvre vraiment.</p>
<h2>Ouvert ou fermé : le tableau des fêtes</h2>
<table class="tbl"><thead><tr><th>Lieu</th><th>25 décembre 2026</th><th>1er janvier 2027</th></tr></thead><tbody>
<tr><td>Village et remparts du Mont-Saint-Michel</td><td><strong>Accès libre</strong></td><td><strong>Accès libre</strong></td></tr>
<tr><td>Parcours lumineux « Traces de Géants » (Mont-Saint-Michel)</td><td><strong>18 h-minuit, gratuit</strong></td><td><strong>18 h-minuit, gratuit</strong></td></tr>
<tr><td>Balades contées aux lanternes (Mont-Saint-Michel)</td><td><strong>18 h-21 h</strong></td><td><strong>18 h-21 h</strong></td></tr>
<tr><td>Marché de Noël de Honfleur</td><td><strong>11 h-18 h</strong></td><td><strong>11 h-18 h</strong></td></tr>
<tr><td>Falaises d’Étretat, plages du Débarquement</td><td><strong>Accès libre</strong></td><td><strong>Accès libre</strong></td></tr>
<tr><td>Abbaye du Mont-Saint-Michel</td><td>Fermé</td><td>Fermé</td></tr>
<tr><td>Mémorial de Caen</td><td>Fermé</td><td>Fermé</td></tr>
<tr><td>Cimetière américain de Colleville</td><td>Fermé</td><td>Fermé</td></tr>
<tr><td>Overlord Museum, Centre Juno Beach, Airborne Museum</td><td>Fermé</td><td>Fermé</td></tr>
<tr><td>Musée de la bataille de Normandie (Bayeux)</td><td>Fermé</td><td>Fermé</td></tr>
<tr><td>Musée Eugène-Boudin (Honfleur)</td><td>Fermé</td><td>Fermé</td></tr>
<tr><td>Marché de Noël de Caen</td><td>Fermé</td><td>Terminé (29 décembre)</td></tr>
<tr><td>Marché de Noël de Rouen</td><td>Fermé</td><td>Terminé (27 décembre)</td></tr>
</tbody></table>
<h2>Le Mont-Saint-Michel, la meilleure sortie de ces deux jours</h2>
<p>L’abbaye est fermée, mais le village, la Grande Rue et les remparts restent en accès libre. Le festival Mont et Merveilles continue jusqu’au 3 janvier 2027 :</p>
<ul><li><strong>Traces de Géants</strong> : un parcours lumineux dans le village et sur les remparts, tous les soirs de 18 h à minuit, y compris le 25 décembre et le 1er janvier. Gratuit et sans réservation.</li>
<li><strong>Balades contées aux lanternes</strong> : de 18 h à 21 h, du 19 décembre au 3 janvier, sauf les 24 et 31 décembre. 8 €, 5 € en tarif réduit.</li></ul>
<p>Le jour de Noël tombe pendant de grandes marées : les coefficients atteignent 96 à 99 du 25 au 27 décembre. Le 25, la mer est haute vers 7 h 40 et vers 20 h 10 : de nuit, mais le spectacle s’entend et se devine depuis les remparts. Ne descendez jamais dans la baie sans guide. L’abbaye rouvre le 26 décembre, de 9 h 30 à 18 h (dernière entrée une heure avant). Tous les détails sur <a href="../../normandie/mont-saint-michel/">notre page du Mont-Saint-Michel</a>.</p>
<h2>Honfleur : le marché de Noël ouvert les deux jours</h2>
<p>Le marché de Noël de <a href="../../normandie/honfleur/">Honfleur</a> dure du 18 décembre 2026 au 3 janvier 2027, place de l’Hôtel-de-Ville, rue Geneviève-Seydoux et place Arthur-Boudin. Il ouvre de 11 h à 18 h le 25 décembre et le 1er janvier. Le Vieux Bassin et l’église Sainte-Catherine, toute en bois, se découvrent à pied dans la foulée. Le musée Eugène-Boudin, lui, est fermé ces deux jours. Juste à côté, le marché de Noël de Trouville se tient jusqu’au 3 janvier.</p>
<h2>Les grands paysages en accès libre</h2>
<ul><li><strong><a href="../../normandie/etretat/">Étretat</a></strong> : la plage et les sentiers des falaises sont libres toute l’année. Restez sur le chemin balisé, loin du bord, et partez tôt : la nuit tombe vers 17 h.</li>
<li><strong><a href="../../normandie/plages-du-debarquement/">Les plages du Débarquement</a></strong> : Omaha Beach et Arromanches restent accessibles, mais tous les musées et le cimetière américain sont fermés le 25 décembre et le 1er janvier.</li></ul>
<h2>Caen, Bayeux et Rouen : surtout pour flâner</h2>
<ul><li><strong><a href="../../normandie/caen/">Caen</a></strong> : le Mémorial ferme le 25 décembre et le 1er janvier, puis du 4 au 25 janvier 2027 pour sa fermeture annuelle. Les autres jours de décembre, il ouvre de 9 h 30 à 18 h. Le marché de Noël ferme le 25 (et dès 16 h le 24 pour les stands) et s’achève le 29 décembre.</li>
<li><strong><a href="../../normandie/bayeux/">Bayeux</a></strong> : le son et lumière gratuit « La Cathédrale de Guillaume » a lieu du 19 décembre au 2 janvier, mais pas les 24, 25 et 31 décembre ni le 1er janvier. Le musée de la bataille de Normandie est fermé ces deux jours, et l’après-midi des 24 et 31.</li>
<li><strong><a href="../../normandie/rouen/">Rouen</a></strong> : le marché de Noël de la place de la Cathédrale est fermé le 25, ses chalets ferment à 18 h le 24, et il se termine le dimanche 27 décembre (11 h-20 h). Le Gros-Horloge ouvre du mardi au dimanche de 14 h à 18 h et le musée des Beaux-Arts tous les jours sauf le mardi, mais leurs horaires des jours fériés ne sont pas publiés : appelez avant de venir.</li></ul>
<h2>Bien préparer sa journée</h2>
<p>Sans voiture, vérifiez les horaires des trains et des cars du jour férié avant de partir, surtout le dernier retour. Depuis Paris, voir <a href="../paris-mont-saint-michel-train/">comment aller au Mont-Saint-Michel en train</a> ou <a href="../paris-caen-train/">les trains Paris-Caen</a>. Vous passez les fêtes à Paris ? Voir aussi <a href="../paris-25-decembre-1er-janvier/">ce qui est ouvert à Paris ces deux jours-là</a>.</p>
<p class="maj">Horaires relevés du 16 au 18 décembre 2026 sur les sites officiels et ceux des offices de tourisme (Mont-Saint-Michel, Caen, Bayeux, Honfleur, Rouen) ; ils peuvent changer, vérifiez avant de partir.</p>''')
E_='''<p>In Normandy, almost every museum closes on 25 December and 1 January, the Mont-Saint-Michel abbey and the Caen Memorial included. There are still good outings: the Mont itself, lit up in the evening, the Honfleur Christmas market, open on both days, and the great open-air sights, from the Étretat cliffs to the D-Day beaches. Here is what really opens.</p>
<h2>Open or closed: the holiday table</h2>
<table class="tbl"><thead><tr><th>Place</th><th>25 December 2026</th><th>1 January 2027</th></tr></thead><tbody>
<tr><td>Mont-Saint-Michel village and ramparts</td><td><strong>Free access</strong></td><td><strong>Free access</strong></td></tr>
<tr><td>“Traces de Géants” light trail (Mont-Saint-Michel)</td><td><strong>6 pm-midnight, free</strong></td><td><strong>6 pm-midnight, free</strong></td></tr>
<tr><td>Lantern storytelling walks (Mont-Saint-Michel)</td><td><strong>6-9 pm</strong></td><td><strong>6-9 pm</strong></td></tr>
<tr><td>Honfleur Christmas market</td><td><strong>11 am-6 pm</strong></td><td><strong>11 am-6 pm</strong></td></tr>
<tr><td>Étretat cliffs, D-Day beaches</td><td><strong>Free access</strong></td><td><strong>Free access</strong></td></tr>
<tr><td>Mont-Saint-Michel abbey</td><td>Closed</td><td>Closed</td></tr>
<tr><td>Caen Memorial</td><td>Closed</td><td>Closed</td></tr>
<tr><td>American Cemetery, Colleville</td><td>Closed</td><td>Closed</td></tr>
<tr><td>Overlord Museum, Juno Beach Centre, Airborne Museum</td><td>Closed</td><td>Closed</td></tr>
<tr><td>Battle of Normandy Museum (Bayeux)</td><td>Closed</td><td>Closed</td></tr>
<tr><td>Eugène Boudin Museum (Honfleur)</td><td>Closed</td><td>Closed</td></tr>
<tr><td>Caen Christmas market</td><td>Closed</td><td>Over (29 December)</td></tr>
<tr><td>Rouen Christmas market</td><td>Closed</td><td>Over (27 December)</td></tr>
</tbody></table>
<h2>Mont-Saint-Michel, the best outing on both days</h2>
<p>The abbey is closed, but the village, the Grande Rue and the ramparts stay freely accessible. The Mont et Merveilles festival runs until 3 January 2027:</p>
<ul><li><strong>Traces de Géants</strong>: a light trail through the village and along the ramparts, every evening from 6 pm to midnight, including 25 December and 1 January. Free, no booking.</li>
<li><strong>Lantern storytelling walks</strong>: 6 pm to 9 pm, from 19 December to 3 January, except 24 and 31 December. €8, €5 reduced.</li></ul>
<p>Christmas Day falls during big tides: coefficients reach 96 to 99 from 25 to 27 December. On the 25th, high tide is around 7.40 am and 8.10 pm, both in the dark, but you can hear and sense the sea rushing in from the ramparts. Never walk out into the bay without a guide. The abbey reopens on 26 December, 9.30 am to 6 pm (last admission one hour before). Full details on <a href="../../normandy/mont-saint-michel/">our Mont-Saint-Michel page</a>.</p>
<h2>Honfleur: the Christmas market is open on both days</h2>
<p>The <a href="../../normandy/honfleur/">Honfleur</a> Christmas market runs from 18 December 2026 to 3 January 2027, on Place de l’Hôtel-de-Ville, Rue Geneviève-Seydoux and Place Arthur-Boudin. It opens 11 am to 6 pm on 25 December and 1 January. The Old Harbour and the wooden Sainte-Catherine church are a short walk away. The Eugène Boudin Museum is closed on both days. Next door, the Trouville Christmas market runs until 3 January.</p>
<h2>Great open-air sights</h2>
<ul><li><strong><a href="../../normandy/etretat/">Étretat</a></strong>: the beach and the cliff paths are open all year. Stay on the marked path, well back from the edge, and set off early: it gets dark around 5 pm.</li>
<li><strong><a href="../../normandy/plages-du-debarquement/">The D-Day beaches</a></strong>: Omaha Beach and Arromanches remain accessible, but all the museums and the American Cemetery are closed on 25 December and 1 January.</li></ul>
<h2>Caen, Bayeux and Rouen: mainly for strolling</h2>
<ul><li><strong><a href="../../normandy/caen/">Caen</a></strong>: the Memorial closes on 25 December and 1 January, then from 4 to 25 January 2027 for its annual closure. On the other December days it opens 9.30 am to 6 pm. The Christmas market is closed on the 25th (and from 4 pm on the 24th for the stalls) and ends on 29 December.</li>
<li><strong><a href="../../normandy/bayeux/">Bayeux</a></strong>: the free sound and light show “La Cathédrale de Guillaume” runs from 19 December to 2 January, but not on 24, 25 and 31 December or 1 January. The Battle of Normandy Museum is closed on both days, and in the afternoon on the 24th and 31st.</li>
<li><strong><a href="../../normandy/rouen/">Rouen</a></strong>: the Christmas market on Place de la Cathédrale is closed on the 25th, its chalets close at 6 pm on the 24th, and it ends on Sunday 27 December (11 am-8 pm). The Gros-Horloge opens Tuesday to Sunday, 2 pm to 6 pm, and the Fine Arts Museum every day except Tuesday, but their public holiday hours are not published: call before you go.</li></ul>
<h2>Planning your day</h2>
<p>Without a car, check the public holiday train and bus times before you set off, especially the last one back. From Paris, see <a href="../paris-to-mont-saint-michel-train/">how to get to Mont-Saint-Michel by train</a> or <a href="../paris-to-caen-train/">Paris to Caen trains</a>. Spending the holidays in Paris? See also <a href="../paris-christmas-day-new-years-day/">what is open in Paris on the same two days</a>.</p>
<p class="maj">Opening hours checked from 16 to 18 December 2026 on the official and tourist office websites (Mont-Saint-Michel, Caen, Bayeux, Honfleur, Rouen); they may change, check before you go.</p>'''
P=dict(photo='mont-saint-michel', og='mont-saint-michel', date='2026-12-18',
 acts=[({'fr':N+'mont-saint-michel','en':NE+'mont-saint-michel'},0),({'fr':N+'plages-du-debarquement','en':NE+'plages-du-debarquement'},0),({'fr':N+'rouen','en':NE+'rouen'},0)],
 fr=dict(path='idees/normandie-25-decembre-1er-janvier', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='Normandie le 25 décembre',
  title='Normandie le 25 décembre et le 1er janvier : ce qui ouvre',
  desc='Abbaye du Mont-Saint-Michel et Mémorial de Caen fermés, mais Mont illuminé de 18 h à minuit et marché de Noël de Honfleur ouvert de 11 h à 18 h.',
  h1='Normandie : que faire le 25 décembre et le 1er janvier',
  lead='Musées fermés, mais un Mont-Saint-Michel illuminé, un marché de Noël ouvert et des paysages en accès libre : ce qui ouvre vraiment en Normandie pendant les deux jours fériés.',
  body=F, book_lead='À réserver pour les fêtes en Normandie.',
  faq=[('Le Mont-Saint-Michel est-il ouvert le 25 décembre ?','Le village et les remparts, oui : l’accès est libre. L’abbaye est fermée le 25 décembre et le 1er janvier. Le soir, le parcours lumineux Traces de Géants est gratuit de 18 h à minuit, jusqu’au 3 janvier 2027.'),
       ('Que faire en Normandie le 1er janvier 2027 ?','Le Mont-Saint-Michel (village, remparts, parcours lumineux le soir), le marché de Noël de Honfleur (11 h-18 h), les falaises d’Étretat et les plages du Débarquement, en accès libre. Les musées sont fermés.'),
       ('Le Mémorial de Caen est-il ouvert pendant les fêtes ?','Il ouvre de 9 h 30 à 18 h en décembre, mais il est fermé le 25 décembre et le 1er janvier, puis du 4 au 25 janvier 2027.'),
       ('Quel marché de Noël est ouvert le 25 décembre en Normandie ?','Celui de Honfleur, de 11 h à 18 h, comme le 1er janvier. Les marchés de Caen et de Rouen sont fermés le 25 et se terminent les 29 et 27 décembre.'),
       ('Les musées du Débarquement sont-ils ouverts le 1er janvier ?','Non : le Mémorial de Caen, l’Overlord Museum, le Centre Juno Beach, l’Airborne Museum, le musée de Bayeux et le cimetière américain sont fermés. Les plages restent en accès libre.')],
  cards_t='Nos guides de Normandie', cards=[dict(href=N+'mont-saint-michel/',photo='mont-saint-michel',name='Mont-Saint-Michel',txt='Le village et les remparts, ouverts même à Noël.'),dict(href=N+'honfleur/',photo='honfleur',name='Honfleur',txt='Le Vieux Bassin et son marché de Noël.'),dict(href=N+'etretat/',photo='etretat',name='Étretat',txt='Les falaises en accès libre toute l’année.')]),
 en=dict(path='ideas/normandy-christmas-day-new-years-day', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Normandy on Christmas Day',
  title='Normandy on Christmas Day and 1 January: What’s Open',
  desc='Mont-Saint-Michel abbey and the Caen Memorial are closed, but the Mont is lit up 6 pm-midnight and the Honfleur Christmas market opens 11 am-6 pm.',
  h1='Normandy: what to do on Christmas Day and New Year’s Day',
  lead='Museums are closed, but there is a lit-up Mont-Saint-Michel, an open Christmas market and free open-air sights: what really opens in Normandy on the two public holidays.',
  body=E_, book_lead='To book for the holidays in Normandy.',
  faq=[('Is Mont-Saint-Michel open on Christmas Day?','The village and ramparts, yes: access is free. The abbey is closed on 25 December and 1 January. In the evening, the Traces de Géants light trail is free from 6 pm to midnight, until 3 January 2027.'),
       ('What to do in Normandy on 1 January 2027?','Mont-Saint-Michel (village, ramparts, light trail in the evening), the Honfleur Christmas market (11 am-6 pm), the Étretat cliffs and the D-Day beaches, all freely accessible. Museums are closed.'),
       ('Is the Caen Memorial open over the holidays?','It opens 9.30 am to 6 pm in December, but is closed on 25 December and 1 January, then from 4 to 25 January 2027.'),
       ('Which Christmas market is open on Christmas Day in Normandy?','Honfleur’s, from 11 am to 6 pm, as on 1 January. The Caen and Rouen markets are closed on the 25th and end on 29 and 27 December.'),
       ('Are the D-Day museums open on 1 January?','No: the Caen Memorial, the Overlord Museum, the Juno Beach Centre, the Airborne Museum, the Bayeux museum and the American Cemetery are closed. The beaches remain freely accessible.')],
  cards_t='Our Normandy guides', cards=[dict(href=NE+'mont-saint-michel/',photo='mont-saint-michel',name='Mont-Saint-Michel',txt='The village and ramparts, open even at Christmas.'),dict(href=NE+'honfleur/',photo='honfleur',name='Honfleur',txt='The Old Harbour and its Christmas market.'),dict(href=NE+'etretat/',photo='etretat',name='Étretat',txt='Cliffs open all year round.')]))
P['fr']['faq']=[(q,nb(a)) for q,a in P['fr']['faq']]
for l in ('fr','en'):
    assert len(P[l]['title'])<=58,(l,len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,len(P[l]['desc']))
for l in ('fr','en'): print(build(P,l))
