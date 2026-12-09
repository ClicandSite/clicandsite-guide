# « Strasbourg → Colmar », « Nice → Menton » et « Paris → Rouen » en train, FR+EN (09/12/2026, passage de 7 h 47).
# Sources relevées le 9/12/2026 :
#  sncf-connect.com Strasbourg → Colmar (horaire du 7/12) : 42 trajets/j, 31 min moy., 26 min le plus rapide (TGV INOUI direct), 5 h 19 → 23 h 20, dès 6 € en TER (TGV vus à 11 €),
#   TER via Sélestat (certains : Erstein, Benfeld…), ~66 km ; TER remboursable jusqu'à la veille. Colmar → Strasbourg (horaire du 10/12) : 44 trajets/j, 34 min moy., 27 mini, 5 h 18 → 23 h 59, dès 6 €.
#  sncf-connect.com Nice → Menton (horaire du 4/12) : 60 trajets/j, 39 min moy., 37 mini, 5 h 53 → 22 h 24, dès 8 €, TER direct, arrêts Nice Riquier, Villefranche, Beaulieu, Èze, Cap-d'Ail,
#   Monaco-Monte-Carlo, Roquebrune-Cap-Martin, Carnolès, Menton. Menton → Nice (horaire du 10/12) : 59 trajets/j, 38 min moy., 6 h 03 → 21 h 29, dès 8 €.
#  sncf-connect.com Paris → Rouen (horaire du 10/12) : 33 trajets/j, 1 h 29 moy., 1 h 13 mini, 5 h 46 → 22 h 15, dès 10 €, Saint-Lazare → Rouen Rive-Droite, TER/Train NOMAD ;
#   certains trains s'arrêtent à Mantes-la-Jolie, Vernon-Giverny, Gaillon-Aubevoye, Val-de-Reuil, Pont-de-l'Arche, Oissel. Rouen → Paris : 31 trajets/j, 5 h 17 → 21 h 01, dès 10 €.
#   sncf-connect TER Paris → Rouen Rive-Droite : billets remboursables jusqu'à la veille, la plupart valables toute la journée (sauf promos régionales), certains trajets à réservation (Krono/Krono+).
#  Repris des pages du guide : marchés de Colmar (relevé 6/12) et de Strasbourg (18/11), navettes de Noël jusqu'au 20/12 ; bus ZOU! 600/601 (relevé 7/12, Monaco Tribune 10/02/2026) ;
#   Fête du Citron 2027 (15/11) ; Rouen (18/11 : gare à 15 min de la cathédrale, marché de Noël 25/11-27/12, Gros-Horloge 7,70 € oct.-mars 14-18 h sauf lundi, musée des Beaux-Arts gratuit).
import sys; sys.path.insert(0,'/tmp/g')
from winter_gen import build
N=' '

def col(l):
    if l=='fr':
        C='../../alsace/colmar/'; S='../../alsace/strasbourg/'
        return (
 f'<p>Entre Strasbourg et <a href="{C}">Colmar</a>, le train est imbattable en décembre{N}: une demi-heure de trajet, plus de quarante trains par jour, à partir de 6{N}€, et pas de parking à chercher dans un centre fermé aux voitures pendant les marchés de Noël. Voici les horaires, les prix et nos conseils pour faire les deux villes dans la journée.</p>'
 f'\n<h2>Le train, en un coup d’œil</h2><table class="tbl"><tbody>'
 f'<tr><td>Départ</td><td>gare de Strasbourg</td></tr>'
 f'<tr><td>Arrivée</td><td>gare de Colmar, à 15{N}minutes à pied du centre</td></tr>'
 f'<tr><td>Durée</td><td>31{N}minutes en moyenne{N}; 26 en TGV direct</td></tr>'
 f'<tr><td>Fréquence</td><td>42 trains par jour, de 5{N}h{N}19 à 23{N}h{N}20</td></tr>'
 f'<tr><td>Retour</td><td>44 trains par jour de Colmar, de 5{N}h{N}18 à 23{N}h{N}59</td></tr>'
 f'<tr><td>Prix</td><td>à partir de 6{N}€ l’aller en TER{N}; un peu plus en TGV</td></tr></tbody></table>'
 f'<p>La plupart des trains sont des TER, qui s’arrêtent à Sélestat (et parfois à Erstein ou Benfeld). Quelques TGV font le trajet sans arrêt. Le billet TER est remboursable jusqu’à la veille{N}; les TGV ont leurs propres conditions. Billets sur SNCF Connect ou aux distributeurs.</p>'
 f'\n<h2>Les deux marchés de Noël dans la journée</h2><ul>'
 f'<li><strong>Strasbourg{N}:</strong> le <a href="{S}">marché de Noël</a> est ouvert jusqu’au dimanche 27{N}décembre, en général de 11{N}h{N}30 à 21{N}h{N}; fermeture à 18{N}h les 24 et 25{N}décembre.</li>'
 f'<li><strong>Colmar{N}:</strong> les <a href="../marches-de-noel-colmar-horaires/">marchés de la vieille ville</a> ouvrent jusqu’au 29{N}décembre, de 11{N}h à 19{N}h du lundi au jeudi et de 10{N}h à 20{N}h du vendredi au dimanche (11{N}h-17{N}h le 24{N}décembre). Le marché gourmand reste ouvert jusqu’au 3{N}janvier.</li>'
 f'<li><strong>Le bon ordre{N}:</strong> Strasbourg le matin, puis le train pour Colmar en fin d’après-midi, pour voir la Petite Venise illuminée à la nuit tombée, vers 17{N}h. Les trains du soir permettent de rentrer tard à Strasbourg.</li>'
 f'<li><strong>Les villages{N}:</strong> jusqu’au 20{N}décembre, des navettes de Noël partent de la gare de Colmar vers <a href="../../alsace/kaysersberg/">Kaysersberg</a> et <a href="../../alsace/riquewihr/">Riquewihr</a>.</li></ul>'
 f'\n<h2>Bon à savoir</h2><ul>'
 f'<li>Les horaires des trains changent avec le <strong>service annuel du 13{N}décembre</strong>{N}: vérifiez votre trajet sur SNCF Connect le jour même.</li>'
 f'<li>Le samedi après-midi, les deux villes sont très fréquentées{N}: venez en semaine si vous pouvez.</li>'
 f'<li>Un jour de pluie{N}? Voir <a href="../que-faire-a-strasbourg-quand-il-pleut/">que faire à Strasbourg quand il pleut</a> et, à Colmar, le musée Unterlinden (fermé le mardi). Tout le calendrier{N}: <a href="../marches-de-noel-alsace/">marchés de Noël en Alsace</a>.</li></ul>'
 f'<p class="maj">Trajets et tarifs relevés le 9{N}décembre 2026 sur SNCF Connect (horaires des 7 et 10{N}décembre){N}; horaires des marchés relevés en novembre et décembre 2026. Ils peuvent changer, vérifiez avant de partir.</p>')
    C='../../alsace/colmar/'; S='../../alsace/strasbourg/'
    return (
 f'<p>Between Strasbourg and <a href="{C}">Colmar</a>, the train is unbeatable in December: half an hour, more than forty trains a day, from €6, and no parking to hunt for in a town centre closed to cars during the Christmas markets. Here are the times, fares and our tips for seeing both towns in one day.</p>'
 '\n<h2>The train at a glance</h2><table class="tbl"><tbody>'
 '<tr><td>From</td><td>Strasbourg station</td></tr>'
 '<tr><td>To</td><td>Colmar station, a 15-minute walk from the centre</td></tr>'
 '<tr><td>Journey time</td><td>31 minutes on average; 26 by direct TGV</td></tr>'
 '<tr><td>Frequency</td><td>42 trains a day, from 5.19 am to 11.20 pm</td></tr>'
 '<tr><td>Return</td><td>44 trains a day from Colmar, from 5.18 am to 11.59 pm</td></tr>'
 '<tr><td>Fare</td><td>from €6 one way on the TER; a little more by TGV</td></tr></tbody></table>'
 '<p>Most trains are TER regional trains stopping at Sélestat (and sometimes Erstein or Benfeld). A few TGVs run non-stop. TER tickets are refundable until the day before; TGVs have their own conditions. Buy on SNCF Connect or from the station machines.</p>'
 '\n<h2>Both Christmas markets in one day</h2><ul>'
 f'<li><strong>Strasbourg:</strong> the <a href="{S}">Christmas market</a> runs until Sunday 27 December, generally 11.30 am to 9 pm; it closes at 6 pm on 24 and 25 December.</li>'
 '<li><strong>Colmar:</strong> the <a href="../colmar-christmas-market-hours/">old-town markets</a> are open until 29 December, 11 am to 7 pm Monday to Thursday and 10 am to 8 pm Friday to Sunday (11 am-5 pm on 24 December). The food market stays open until 3 January.</li>'
 '<li><strong>The best order:</strong> Strasbourg in the morning, then the train to Colmar in the late afternoon, to see Little Venice lit up at nightfall, around 5 pm. Evening trains let you get back to Strasbourg late.</li>'
 '<li><strong>The villages:</strong> until 20 December, Christmas shuttles leave Colmar station for <a href="../../alsace/kaysersberg/">Kaysersberg</a> and <a href="../../alsace/riquewihr/">Riquewihr</a>.</li></ul>'
 '\n<h2>Good to know</h2><ul>'
 '<li>Train times change with the <strong>annual timetable of 13 December</strong>: check your journey on SNCF Connect on the day.</li>'
 '<li>On Saturday afternoons both towns are very crowded: come on a weekday if you can.</li>'
 '<li>A rainy day? See <a href="../strasbourg-rainy-day/">things to do in Strasbourg when it rains</a> and, in Colmar, the Unterlinden Museum (closed on Tuesdays). The full calendar: <a href="../alsace-christmas-markets/">Alsace Christmas markets</a>.</li></ul>'
 '<p class="maj">Routes and fares checked on 9 December 2026 on SNCF Connect (timetables for 7 and 10 December); market hours checked in November and December 2026. They may change, check before you go.</p>')

def men(l):
    if l=='fr':
        M='../../cote-d-azur/menton/'; F='../../cote-d-azur/fete-du-citron-menton/'
        return (
 f'<p>De Nice à <a href="{M}">Menton</a>, le TER longe toute la Riviera en moins de 40{N}minutes, en passant par Villefranche, Èze et Monaco. C’est aussi la façon la plus simple d’aller à la <a href="{F}">Fête du Citron</a> en février. Horaires, prix, et l’alternative en bus.</p>'
 f'\n<h2>Le train, en un coup d’œil</h2><table class="tbl"><tbody>'
 f'<tr><td>Départ</td><td>gare de Nice-Ville</td></tr>'
 f'<tr><td>Arrivée</td><td>gare de Menton</td></tr>'
 f'<tr><td>Durée</td><td>39{N}minutes en moyenne, 37 pour les plus rapides</td></tr>'
 f'<tr><td>Fréquence</td><td>environ 60 trains par jour, le premier à 5{N}h{N}53</td></tr>'
 f'<tr><td>Dernier retour</td><td><strong>21{N}h{N}29</strong> au départ de Menton</td></tr>'
 f'<tr><td>Prix</td><td>à partir de 8{N}€ l’aller</td></tr></tbody></table>'
 f'<p>Les TER sont directs et s’arrêtent à Nice-Riquier, Villefranche-sur-Mer, Beaulieu-sur-Mer, Èze, Cap-d’Ail, Monaco-Monte-Carlo, Roquebrune-Cap-Martin et Carnolès avant Menton. Le billet est remboursable jusqu’à la veille, et si vous ratez votre train, vous pouvez prendre un autre TER le même jour. Billets sur SNCF Connect ou aux distributeurs.</p>'
 f'\n<h2>Attention au dernier train du soir</h2><p>Les trains partent de Nice jusqu’en fin de soirée, mais le <strong>dernier retour de Menton vers Nice part à 21{N}h{N}29</strong>. Après, il reste le bus de nuit 601 (hors été, seulement le jeudi, le vendredi, le samedi et les veilles de jours fériés), ou le taxi.</p>'
 f'\n<h2>Le bus 600, moins cher et en bord de mer</h2><p>Le bus ZOU{N}! 600 part du square Normandie-Niemen, près du port de Nice, suit la Basse Corniche, traverse Monaco et termine à la gare routière de Menton. Un bus toutes les 10 à 15{N}minutes en semaine, toutes les 20{N}minutes le week-end et les jours fériés{N}; <strong>2,10{N}€</strong> en payant à bord par carte sans contact, 2,50{N}€ en espèces. Il est nettement plus long que le train, surtout aux heures de pointe.</p>'
 f'\n<h2>Pour la Fête du Citron 2027</h2><ul>'
 f'<li>Du 13 au 28{N}février 2027{N}: corsos des fruits d’or les dimanches 14, 21 et 28{N}février à 14{N}h{N}30, corsos nocturnes les jeudis 18 et 25{N}février à 21{N}h, expositions d’agrumes aux jardins Biovès tous les jours de 9{N}h à 18{N}h.</li>'
 f'<li>La gare de Menton est à quelques minutes à pied des jardins Biovès{N}: le train évite la circulation, très perturbée les jours de corso.</li>'
 f'<li>Le soir des corsos nocturnes, le défilé se termine vers 22{N}h{N}15, après le dernier train de l’horaire de décembre{N}: vérifiez s’il y a des trains supplémentaires avant de partir, ou prévoyez le retour.</li></ul>'
 f'\n<h2>Bon à savoir</h2><ul>'
 f'<li>Les horaires des trains changent avec le <strong>service annuel du 13{N}décembre</strong>{N}: vérifiez votre trajet sur SNCF Connect.</li>'
 f'<li>Vous vous arrêtez à Monaco en chemin{N}? Voir <a href="../nice-monaco-train-bus/">comment aller de Nice à Monaco</a>. À Menton un dimanche{N}? Voir <a href="../que-faire-a-menton-le-dimanche/">que faire à Menton le dimanche</a>.</li></ul>'
 f'<p class="maj">Trajets et tarifs relevés le 9{N}décembre 2026 sur SNCF Connect (horaires des 4 et 10{N}décembre){N}; bus 600 et 601 relevés le 7{N}décembre 2026 (fiches ZOU{N}! de la Région Sud, Monaco Tribune pour le prix){N}; Fête du Citron relevée en novembre 2026. Ils peuvent changer, vérifiez avant de partir.</p>')
    M='../../french-riviera/menton/'; F='../../french-riviera/lemon-festival-menton/'
    return (
 f'<p>From Nice to <a href="{M}">Menton</a>, the TER train runs along the whole Riviera in under 40 minutes, via Villefranche, Èze and Monaco. It is also the easiest way to get to the <a href="{F}">Lemon Festival</a> in February. Times, fares and the bus alternative.</p>'
 '\n<h2>The train at a glance</h2><table class="tbl"><tbody>'
 '<tr><td>From</td><td>Nice-Ville station</td></tr>'
 '<tr><td>To</td><td>Menton station</td></tr>'
 '<tr><td>Journey time</td><td>39 minutes on average, 37 for the fastest</td></tr>'
 '<tr><td>Frequency</td><td>about 60 trains a day, the first at 5.53 am</td></tr>'
 '<tr><td>Last train back</td><td><strong>9.29 pm</strong> from Menton</td></tr>'
 '<tr><td>Fare</td><td>from €8 one way</td></tr></tbody></table>'
 '<p>TER trains are direct and stop at Nice-Riquier, Villefranche-sur-Mer, Beaulieu-sur-Mer, Èze, Cap-d’Ail, Monaco-Monte-Carlo, Roquebrune-Cap-Martin and Carnolès before Menton. Tickets are refundable until the day before, and if you miss your train you can take another TER the same day. Buy on SNCF Connect or from the station machines.</p>'
 '\n<h2>Watch the last evening train</h2><p>Trains leave Nice until late evening, but the <strong>last train from Menton back to Nice leaves at 9.29 pm</strong>. After that there is the 601 night bus (outside summer, only on Thursday, Friday, Saturday and the eve of public holidays), or a taxi.</p>'
 '\n<h2>Bus 600: cheaper, along the sea</h2><p>The ZOU! 600 bus leaves from Square Normandie-Niemen, near the port of Nice, follows the Lower Corniche, crosses Monaco and ends at Menton bus station. A bus every 10 to 15 minutes on weekdays, every 20 minutes at weekends and on public holidays; <strong>€2.10</strong> paying on board by contactless card, €2.50 in cash. It is much slower than the train, especially at rush hour.</p>'
 '\n<h2>For the 2027 Lemon Festival</h2><ul>'
 '<li>13 to 28 February 2027: golden fruit parades on Sundays 14, 21 and 28 February at 2.30 pm, night parades on Thursdays 18 and 25 February at 9 pm, citrus displays in the Biovès gardens daily from 9 am to 6 pm.</li>'
 '<li>Menton station is a few minutes’ walk from the Biovès gardens: the train avoids the traffic, which is heavily disrupted on parade days.</li>'
 '<li>On night-parade evenings the parade ends around 10.15 pm, after the last train in the December timetable: check for extra trains before you go, or plan your return.</li></ul>'
 '\n<h2>Good to know</h2><ul>'
 '<li>Train times change with the <strong>annual timetable of 13 December</strong>: check your journey on SNCF Connect.</li>'
 '<li>Stopping in Monaco on the way? See <a href="../nice-to-monaco-train-bus/">how to get from Nice to Monaco</a>. In Menton on a Sunday? See <a href="../menton-on-a-sunday/">things to do in Menton on a Sunday</a>.</li></ul>'
 '<p class="maj">Routes and fares checked on 9 December 2026 on SNCF Connect (timetables for 4 and 10 December); buses 600 and 601 checked on 7 December 2026 (ZOU! timetables from the Région Sud, Monaco Tribune for the fare); Lemon Festival checked in November 2026. They may change, check before you go.</p>')

def rou(l):
    if l=='fr':
        R='../../normandie/rouen/'
        return (
 f'<p><a href="{R}">Rouen</a>, sa cathédrale peinte par Monet et ses rues à colombages sont à environ 1{N}h{N}30 de Paris en train, à partir de 10{N}€. Une excursion facile à la journée, surtout en décembre pour le marché de Noël. Voici les trains, le chemin jusqu’au centre et ce qu’il faut savoir pour rentrer.</p>'
 f'\n<h2>Le train, en un coup d’œil</h2><table class="tbl"><tbody>'
 f'<tr><td>Départ</td><td>Paris-Saint-Lazare</td></tr>'
 f'<tr><td>Arrivée</td><td>Rouen Rive-Droite</td></tr>'
 f'<tr><td>Durée</td><td>1{N}h{N}29 en moyenne, 1{N}h{N}13 pour les plus rapides</td></tr>'
 f'<tr><td>Fréquence</td><td>33 trains par jour, de 5{N}h{N}46 à 22{N}h{N}15</td></tr>'
 f'<tr><td>Dernier retour</td><td><strong>21{N}h{N}01</strong> au départ de Rouen (31 trains par jour)</td></tr>'
 f'<tr><td>Prix</td><td>à partir de 10{N}€ l’aller</td></tr></tbody></table>'
 f'<p>Ce sont des TER Normandie (trains Nomad). Les plus rapides vont sans arrêt jusqu’à Rouen{N}; d’autres s’arrêtent notamment à Mantes-la-Jolie, Vernon-Giverny, Val-de-Reuil et Oissel. Certains trajets sont à réservation{N}: achetez votre billet à l’avance sur SNCF Connect. Le billet est remboursable jusqu’à la veille.</p>'
 f'\n<h2>De la gare au centre</h2><p>De la gare de Rouen Rive-Droite, comptez environ <strong>15{N}minutes à pied</strong> jusqu’à la cathédrale. Tout le centre historique se visite ensuite à pied.</p>'
 f'\n<h2>Que faire à Rouen pour une journée en hiver</h2><ul>'
 f'<li><strong>Le marché de Noël</strong>, place de la Cathédrale, avec une cinquantaine de chalets, jusqu’au dimanche 27{N}décembre 2026.</li>'
 f'<li><strong>La cathédrale Notre-Dame</strong>, peinte une trentaine de fois par Monet, avec la plus haute flèche de France (151{N}m).</li>'
 f'<li><strong>Le Gros-Horloge</strong>{N}: d’octobre à mars, de 14{N}h à 18{N}h sauf le lundi{N}; 7,70{N}€, 3,90{N}€ en tarif réduit.</li>'
 f'<li><strong>Le musée des Beaux-Arts</strong>{N}: collection permanente gratuite, avec de grands tableaux impressionnistes. Une bonne option s’il pleut.</li>'
 f'<li><strong>La place du Vieux-Marché</strong>, où Jeanne d’Arc fut brûlée en 1431.</li></ul>'
 f'\n<h2>Bon à savoir</h2><ul>'
 f'<li><strong>Le dernier train pour Paris part à 21{N}h{N}01</strong>{N}: gardez-le en tête si vous restez pour les illuminations du marché de Noël.</li>'
 f'<li>Le samedi, le marché de Noël est très fréquenté{N}: venez en semaine si vous pouvez.</li>'
 f'<li>Les horaires des trains changent avec le <strong>service annuel du 13{N}décembre</strong>{N}: vérifiez votre trajet sur SNCF Connect.</li>'
 f'<li>Autres excursions en train depuis Paris{N}: <a href="../paris-versailles-train/">Versailles</a>, <a href="../paris-chantilly-train/">Chantilly</a> et <a href="../paris-mont-saint-michel-train/">le Mont-Saint-Michel</a>.</li></ul>'
 f'<p class="maj">Trajets et tarifs relevés le 9{N}décembre 2026 sur SNCF Connect (horaire du 10{N}décembre){N}; informations sur Rouen relevées en novembre 2026 auprès des sites officiels. Ils peuvent changer, vérifiez avant de partir.</p>')
    R='../../normandy/rouen/'
    return (
 f'<p><a href="{R}">Rouen</a>, with its cathedral painted by Monet and its half-timbered streets, is about 1 hour 30 from Paris by train, from €10. An easy day trip, especially in December for the Christmas market. Here are the trains, the walk to the centre and what you need to know to get back.</p>'
 '\n<h2>The train at a glance</h2><table class="tbl"><tbody>'
 '<tr><td>From</td><td>Paris-Saint-Lazare</td></tr>'
 '<tr><td>To</td><td>Rouen Rive-Droite</td></tr>'
 '<tr><td>Journey time</td><td>1 h 29 on average, 1 h 13 for the fastest</td></tr>'
 '<tr><td>Frequency</td><td>33 trains a day, from 5.46 am to 10.15 pm</td></tr>'
 '<tr><td>Last train back</td><td><strong>9.01 pm</strong> from Rouen (31 trains a day)</td></tr>'
 '<tr><td>Fare</td><td>from €10 one way</td></tr></tbody></table>'
 '<p>These are TER Normandie trains (Nomad). The fastest run non-stop to Rouen; others stop at Mantes-la-Jolie, Vernon-Giverny, Val-de-Reuil and Oissel, among others. Some journeys require a reservation: buy your ticket in advance on SNCF Connect. Tickets are refundable until the day before.</p>'
 '\n<h2>From the station to the centre</h2><p>From Rouen Rive-Droite station, allow about a <strong>15-minute walk</strong> to the cathedral. The whole historic centre can then be seen on foot.</p>'
 '\n<h2>What to do in Rouen on a winter day</h2><ul>'
 '<li><strong>The Christmas market</strong>, Place de la Cathédrale, with about fifty chalets, until Sunday 27 December 2026.</li>'
 '<li><strong>Notre-Dame Cathedral</strong>, painted some thirty times by Monet, with the tallest spire in France (151 m).</li>'
 '<li><strong>The Gros-Horloge</strong>: October to March, 2 pm to 6 pm except Monday; €7.70, €3.90 reduced.</li>'
 '<li><strong>The Museum of Fine Arts</strong>: free permanent collection, with major Impressionist paintings. A good option if it rains.</li>'
 '<li><strong>Place du Vieux-Marché</strong>, where Joan of Arc was burned in 1431.</li></ul>'
 '\n<h2>Good to know</h2><ul>'
 '<li><strong>The last train to Paris leaves at 9.01 pm</strong>: keep it in mind if you stay for the Christmas market lights.</li>'
 '<li>On Saturdays the Christmas market is very busy: come on a weekday if you can.</li>'
 '<li>Train times change with the <strong>annual timetable of 13 December</strong>: check your journey on SNCF Connect.</li>'
 '<li>More day trips by train from Paris: <a href="../paris-to-versailles-train/">Versailles</a>, <a href="../paris-to-chantilly-train/">Chantilly</a> and <a href="../paris-to-mont-saint-michel-train/">Mont-Saint-Michel</a>.</li></ul>'
 '<p class="maj">Routes and fares checked on 9 December 2026 on SNCF Connect (timetable for 10 December); Rouen information checked in November 2026 with official sites. They may change, check before you go.</p>')

PS=dict(photo='colmar', og='colmar', date='2026-12-09', acts=[({'fr':'alsace/colmar','en':'alsace/colmar'},0)],
 fr=dict(path='idees/strasbourg-colmar-train', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De Strasbourg à Colmar',
  title='De Strasbourg à Colmar en train : 31 min, dès 6 €',
  desc='De Strasbourg à Colmar en train : 42 trains par jour, 31 minutes, dès 6 €, retour jusqu’à 23 h 59. Les deux marchés de Noël dans la même journée.',
  h1='Comment aller de Strasbourg à Colmar en train',
  lead='Horaires, prix et dernier train du soir, et comment enchaîner les marchés de Noël de Strasbourg et de Colmar dans la même journée.',
  body=col('fr'), book_lead='Visites des marchés de Noël et balades à Colmar.',
  faq=[('Combien de temps faut-il pour aller de Strasbourg à Colmar en train'+N+'?','31 minutes en moyenne, 26 minutes en TGV direct. Il y a 42 trains par jour, de 5 h 19 à 23 h 20.'),
       ('Combien coûte le train Strasbourg-Colmar'+N+'?','À partir de 6 € l’aller en TER ; un peu plus en TGV.'),
       ('À quelle heure part le dernier train de Colmar pour Strasbourg'+N+'?','À 23 h 59 dans l’horaire du 10 décembre 2026. Vérifiez sur SNCF Connect, les horaires changent le 13 décembre.'),
       ('Peut-on faire les marchés de Noël de Strasbourg et de Colmar le même jour'+N+'?','Oui : Strasbourg le matin, puis le train pour Colmar en fin d’après-midi pour voir la Petite Venise illuminée, et retour en train le soir.')],
  cards_t='En Alsace', cards=[dict(href='alsace/colmar/',photo='colmar',name='Colmar',txt='La Petite Venise et ses marchés de Noël.'),dict(href='alsace/strasbourg/',photo='strasbourg',name='Strasbourg',txt='Le plus ancien marché de Noël de France.')]),
 en=dict(path='ideas/strasbourg-to-colmar-train', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Strasbourg to Colmar',
  title='Strasbourg to Colmar by Train: 31 Minutes, from €6',
  desc='Strasbourg to Colmar by train: 42 trains a day, 31 minutes, from €6, last train back at 11.59 pm. Both Christmas markets in one day.',
  h1='How to get from Strasbourg to Colmar by train',
  lead='Times, fares and the last evening train, and how to see the Strasbourg and Colmar Christmas markets on the same day.',
  body=col('en'), book_lead='Christmas market tours and walks in Colmar.',
  faq=[('How long is the train from Strasbourg to Colmar?','31 minutes on average, 26 minutes by direct TGV. There are 42 trains a day, from 5.19 am to 11.20 pm.'),
       ('How much is the Strasbourg-Colmar train?','From €6 one way on the TER; a little more by TGV.'),
       ('What time is the last train from Colmar to Strasbourg?','11.59 pm in the timetable for 10 December 2026. Check on SNCF Connect, as times change on 13 December.'),
       ('Can you visit the Strasbourg and Colmar Christmas markets on the same day?','Yes: Strasbourg in the morning, then the train to Colmar in the late afternoon to see Little Venice lit up, and back by train in the evening.')],
  cards_t='In Alsace', cards=[dict(href='alsace/colmar/',photo='colmar',name='Colmar',txt='Little Venice and its Christmas markets.'),dict(href='alsace/strasbourg/',photo='strasbourg',name='Strasbourg',txt='France’s oldest Christmas market.')]))
PM=dict(photo='menton', og='menton', date='2026-12-09', acts=[({'fr':'cote-d-azur/menton','en':'french-riviera/menton'},0)],
 fr=dict(path='idees/nice-menton-train', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De Nice à Menton',
  title='De Nice à Menton en train : 39 min, dès 8 €',
  desc='De Nice à Menton en TER : environ 60 trains par jour, 39 minutes, dès 8 €, dernier retour à 21 h 29. Le bus 600 à 2,10 € et l’accès à la Fête du Citron.',
  h1='Comment aller de Nice à Menton en train ou en bus',
  lead='Le TER par Villefranche, Èze et Monaco, le dernier train du soir, le bus 600 du bord de mer, et comment aller à la Fête du Citron 2027.',
  body=men('fr'), book_lead='Visites et activités à Menton.',
  faq=[('Comment aller de Nice à Menton en train'+N+'?','En TER depuis la gare de Nice-Ville : environ 60 trains par jour, 39 minutes en moyenne, à partir de 8 € l’aller, avec arrêts à Villefranche, Èze et Monaco.'),
       ('À quelle heure part le dernier train de Menton pour Nice'+N+'?','À 21 h 29 dans l’horaire du 10 décembre 2026. Ensuite, il reste le bus de nuit 601 (jeudi, vendredi, samedi et veilles de fêtes hors été) ou le taxi.'),
       ('Quel bus va de Nice à Menton'+N+'?','Le bus ZOU ! 600, depuis le square Normandie-Niemen près du port : toutes les 10 à 15 minutes en semaine, 2,10 € par carte sans contact, 2,50 € en espèces.'),
       ('Comment aller à la Fête du Citron depuis Nice'+N+'?','En TER jusqu’à la gare de Menton, à quelques minutes à pied des jardins Biovès. La fête a lieu du 13 au 28 février 2027.')],
  cards_t='Autour de Menton', cards=[dict(href='cote-d-azur/menton/',photo='menton',name='Menton',txt='La vieille ville, les jardins et la basilique.')]),
 en=dict(path='ideas/nice-to-menton-train', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Nice to Menton',
  title='Nice to Menton by Train: 39 Minutes, from €8',
  desc='Nice to Menton by TER train: about 60 trains a day, 39 minutes, from €8, last train back at 9.29 pm. Bus 600 at €2.10 and getting to the Lemon Festival.',
  h1='How to get from Nice to Menton by train or bus',
  lead='The TER via Villefranche, Èze and Monaco, the last evening train, the seafront bus 600, and getting to the 2027 Lemon Festival.',
  body=men('en'), book_lead='Tours and activities in Menton.',
  faq=[('How do I get from Nice to Menton by train?','By TER from Nice-Ville station: about 60 trains a day, 39 minutes on average, from €8 one way, stopping at Villefranche, Èze and Monaco.'),
       ('What time is the last train from Menton to Nice?','9.29 pm in the timetable for 10 December 2026. After that there is the 601 night bus (Thursday, Friday, Saturday and the eve of holidays outside summer) or a taxi.'),
       ('Which bus goes from Nice to Menton?','The ZOU! 600 bus, from Square Normandie-Niemen near the port: every 10 to 15 minutes on weekdays, €2.10 by contactless card, €2.50 in cash.'),
       ('How do I get to the Lemon Festival from Nice?','By TER to Menton station, a few minutes’ walk from the Biovès gardens. The festival runs from 13 to 28 February 2027.')],
  cards_t='Around Menton', cards=[dict(href='french-riviera/menton/',photo='menton',name='Menton',txt='The old town, the gardens and the basilica.')]))
PR=dict(photo='rouen', og='rouen', date='2026-12-09', acts=[({'fr':'normandie/rouen','en':'normandy/rouen'},0)],
 fr=dict(path='idees/paris-rouen-train', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De Paris à Rouen',
  title='De Paris à Rouen en train : 1 h 29, dès 10 €',
  desc='De Paris à Rouen en train depuis Saint-Lazare : 33 trains par jour, 1 h 29 en moyenne, dès 10 €, dernier retour à 21 h 01. Marché de Noël et visites.',
  h1='Comment aller de Paris à Rouen en train',
  lead='Trains depuis Saint-Lazare, chemin de la gare à la cathédrale, dernier train du soir, et que voir à Rouen pour une journée en hiver.',
  body=rou('fr'), book_lead='Visites guidées de Rouen.',
  faq=[('Combien de temps dure le trajet Paris-Rouen en train'+N+'?','1 h 29 en moyenne et 1 h 13 pour les plus rapides, depuis Paris-Saint-Lazare jusqu’à Rouen Rive-Droite. Il y a 33 trains par jour.'),
       ('Combien coûte le train de Paris à Rouen'+N+'?','À partir de 10 € l’aller.'),
       ('À quelle heure part le dernier train de Rouen pour Paris'+N+'?','À 21 h 01 dans l’horaire du 10 décembre 2026. Vérifiez sur SNCF Connect, les horaires changent le 13 décembre.'),
       ('La gare de Rouen est-elle loin du centre'+N+'?','Non : la cathédrale est à environ 15 minutes à pied de la gare Rouen Rive-Droite.')],
  cards_t='À Rouen', cards=[dict(href='normandie/rouen/',photo='rouen',name='Rouen',txt='La cathédrale de Monet et le Gros-Horloge.')]),
 en=dict(path='ideas/paris-to-rouen-train', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Paris to Rouen',
  title='Paris to Rouen by Train: 1 h 29, from €10',
  desc='Paris to Rouen by train from Saint-Lazare: 33 trains a day, 1 h 29 on average, from €10, last train back at 9.01 pm. Christmas market and sights.',
  h1='How to get from Paris to Rouen by train',
  lead='Trains from Saint-Lazare, the walk from the station to the cathedral, the last evening train, and what to see in Rouen on a winter day.',
  body=rou('en'), book_lead='Guided tours of Rouen.',
  faq=[('How long is the train from Paris to Rouen?','1 h 29 on average and 1 h 13 for the fastest, from Paris-Saint-Lazare to Rouen Rive-Droite. There are 33 trains a day.'),
       ('How much is the train from Paris to Rouen?','From €10 one way.'),
       ('What time is the last train from Rouen to Paris?','9.01 pm in the timetable for 10 December 2026. Check on SNCF Connect, as times change on 13 December.'),
       ('Is Rouen station far from the centre?','No: the cathedral is about a 15-minute walk from Rouen Rive-Droite station.')],
  cards_t='In Rouen', cards=[dict(href='normandy/rouen/',photo='rouen',name='Rouen',txt='Monet’s cathedral and the Gros-Horloge.')]))
for P in (PS,PM,PR):
    for l in ('fr','en'):
        print(build(P,l))
