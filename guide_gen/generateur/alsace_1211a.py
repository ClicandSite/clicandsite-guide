# 3 pages « comment aller de A à B » FR+EN (11/12/2026, passage de 13 h 47).
# Sources relevées le 11/12/2026 :
#  sncf-connect.com horaires strasbourg/mulhouse (sam. 12/12 : 40 trajets/j, tous directs, 58 min moy., 49 min mini en TGV, TER toutes les 30 min env., 5 h 51-23 h 20 (arr. 0 h 22)) ;
#   mulhouse/strasbourg (12/12 : 40/j, 1 h moy., 49 mini, 5 h 35-22 h 34 ; « à partir de 11 € » aller 2nde Fluo, sous réserve).
#  Marché de Noël de Mulhouse 2026 : jds.fr + evous.fr concordants (20/11-27/12, lun.-jeu. 11-20 h, ven.-dim. 10-21 h, 24/12 fermeture 18 h, 25/12 fermé, 26/12 ouverture 12 h,
#   27/12 fermeture 18 h ; place de la Réunion et environs ; entrée libre) ; noel-mulhouse.fr : étoffe 2026 « Jardin d'hiver », P+R conseillé (horaires non lisibles sur le site officiel).
#  citedutrain.com : 1/11-31/12 10-17 h, tous les jours sauf 25/12 ; tram 3 arrêt « Musées ». musee-automobile.fr : tous les jours sauf 25/12, 19 € / 13 € (4-17 ans), visite ~2 h.
#  sncf-connect.com paris/strasbourg (ven. 11/12 : 27/j depuis Paris Est, 1 h 45 mini, 2 h 10 moy., 6 h 41-21 h 55) ; strasbourg/paris (12/12 : 15/j, 1 h 43 mini, 2 h 14 moy., 5 h 33-20 h 25 ; 18 h 57, 19 h 58 OUIGO, 20 h 25).
#  sncf-connect.com paris/colmar (12/12 : 18/j, 4 directs TGV 7 h 16, 9 h 15, 10 h 43, 18 h 54 ; 2 h 23 mini, 2 h 50 moy. ; autres via Strasbourg (Paris Est) ou Mulhouse (Gare de Lyon, TGV Lyria) ; 6 h 44-20 h 25) ;
#   colmar/paris (12/12 : 17/j, 2 h 20 mini, 2 h 49 moy., 6 h 37-19 h 44 ; 19 h 25 direct arr. 22 h 13).
#  Marchés de Strasbourg et Colmar : repris des pages du guide (relevés nov.-déc. 2026).
import sys,re; sys.path.insert(0,'/tmp/g')
from winter_gen import build
from obernai_1211m import card_from, T
N='\xa0'

def mulhouse(l):
    if l=='fr':
        M='../../alsace/mulhouse/'; S='../../alsace/strasbourg/'
        return T(
 f'<p><a href="{M}">Mulhouse</a> est à moins d’une heure de <a href="{S}">Strasbourg</a>, avec un train direct environ toutes les demi-heures. En décembre, on y va pour son marché de Noël, ouvert jusqu’au 27{N}décembre, et pour ses deux grands musées, la Cité du Train et le musée national de l’Automobile, parfaits quand il pleut.</p>'
 f'\n<h2>Les trains en un coup d’œil</h2><table class="tbl"><thead><tr><th>Sens</th><th>Trajets par jour</th><th>Durée</th><th>Premier / dernier départ</th></tr></thead><tbody>'
 f'<tr><td>Strasbourg → Mulhouse</td><td>40, tous directs</td><td>49{N}min au plus vite, 58 en moyenne</td><td>5{N}h{N}51 / 23{N}h{N}20</td></tr>'
 f'<tr><td>Mulhouse → Strasbourg</td><td>40, tous directs</td><td>49{N}min au plus vite, 1{N}h en moyenne</td><td>5{N}h{N}35 / 22{N}h{N}34</td></tr></tbody></table>'
 f'<p>Horaires du samedi 12 décembre 2026 sur SNCF Connect. La plupart sont des TER (53 à 64{N}minutes){N}; quelques TGV font le trajet en 49{N}minutes.</p>'
 f'\n<h2>Bon à savoir avant de partir</h2><ul>'
 f'<li><strong>Prix{N}:</strong> SNCF Connect affiche le trajet Mulhouse-Strasbourg à partir de 11{N}€ l’aller en 2de classe (tarif Fluo, selon disponibilité). Vérifiez le prix du jour au moment de réserver.</li>'
 f'<li><strong>Le soir{N}:</strong> le dernier départ de Mulhouse vers Strasbourg est à 22{N}h{N}34. Dans l’autre sens, le dernier train part de Strasbourg à 23{N}h{N}20 et arrive à 0{N}h{N}22.</li>'
 f'<li><strong>Le 13{N}décembre, les horaires changent</strong> avec le nouveau service annuel de la SNCF{N}: vérifiez votre train le jour même.</li>'
 f'<li><strong>Depuis la gare{N}:</strong> le tram 3, arrêt «{N}Musées{N}», dessert la Cité du Train.</li></ul>'
 f'\n<h2>Le marché de Noël de Mulhouse 2026</h2><table class="tbl"><tbody>'
 f'<tr><td>Dates</td><td>du vendredi 20{N}novembre au dimanche 27{N}décembre 2026, entrée libre</td></tr>'
 f'<tr><td>Horaires</td><td>de 11{N}h à 20{N}h du lundi au jeudi, de 10{N}h à 21{N}h du vendredi au dimanche</td></tr>'
 f'<tr><td>Jours particuliers</td><td>fermeture à 18{N}h le 24{N}décembre{N}; fermé le 25{N}; ouverture à 12{N}h le 26{N}; fermeture à 18{N}h le 27</td></tr>'
 f'<tr><td>Où</td><td>dans le centre, autour de la place de la Réunion et du temple Saint-Étienne</td></tr></tbody></table>'
 f'<p>Chaque année, Mulhouse dédie son Noël à une étoffe créée pour l’occasion, clin d’œil à son passé textile{N}: celle de 2026 s’appelle «{N}Jardin d’hiver{N}». Pour venir en voiture, la ville conseille les parkings-relais avec le tram (P+R).</p>'
 f'\n<h2>Les musées, l’idée pour un jour de pluie</h2><ul>'
 f'<li><strong>La Cité du Train{N}:</strong> ouverte tous les jours sauf le 25{N}décembre, de 10{N}h à 17{N}h jusqu’au 31{N}mars. Comptez au moins deux heures.</li>'
 f'<li><strong>Le musée national de l’Automobile{N}:</strong> ouvert tous les jours sauf le 25{N}décembre{N}; 19{N}€ en plein tarif, 13{N}€ de 4 à 17 ans (tarifs 2026). Comptez environ deux heures de visite.</li></ul>'
 f'\n<h2>Une journée type depuis Strasbourg</h2><ul>'
 f'<li><strong>Le matin{N}:</strong> train vers 9{N}h, puis la Cité du Train ou le musée de l’Automobile.</li>'
 f'<li><strong>L’après-midi{N}:</strong> la place de la Réunion et son hôtel de ville peint, puis le marché de Noël à la tombée de la nuit.</li>'
 f'<li><strong>Le soir{N}:</strong> retour à Strasbourg, un train environ toutes les demi-heures jusqu’en fin de soirée.</li></ul>'
 f'<p>Vous voulez enchaîner les marchés{N}? Voir <a href="../strasbourg-colmar-train/">comment aller de Strasbourg à Colmar en train</a> et tout le calendrier des <a href="../marches-de-noel-alsace/">marchés de Noël en Alsace</a>. Vous arrivez en avion{N}? Voir <a href="../aeroport-de-bale-mulhouse-colmar/">l’aéroport de Bâle-Mulhouse</a>.</p>'
 f'\n<p class="maj">Trains relevés le 11{N}décembre 2026 sur SNCF Connect (horaires du 12{N}décembre){N}; les horaires changent avec le service annuel du 13{N}décembre, vérifiez votre train le jour même. Marché de Noël de Mulhouse relevé le 11{N}décembre 2026 (agenda JDS, site noel-mulhouse.fr){N}; musées relevés le 11{N}décembre 2026 sur leurs sites officiels.</p>')
    M='../../alsace/mulhouse/'; S='../../alsace/strasbourg/'
    return (
 f'<p><a href="{M}">Mulhouse</a> is less than an hour from <a href="{S}">Strasbourg</a>, with a direct train roughly every half hour. In December, people go for its Christmas market, open until 27 December, and its two big museums, the Cité du Train railway museum and the National Automobile Museum, perfect on a rainy day.</p>'
 '\n<h2>Trains at a glance</h2><table class="tbl"><thead><tr><th>Direction</th><th>Journeys a day</th><th>Journey time</th><th>First / last departure</th></tr></thead><tbody>'
 '<tr><td>Strasbourg → Mulhouse</td><td>40, all direct</td><td>49 min at the fastest, 58 on average</td><td>5.51 am / 11.20 pm</td></tr>'
 '<tr><td>Mulhouse → Strasbourg</td><td>40, all direct</td><td>49 min at the fastest, 1 h on average</td><td>5.35 am / 10.34 pm</td></tr></tbody></table>'
 '<p>Timetable for Saturday 12 December 2026 on SNCF Connect. Most are TER trains (53 to 64 minutes); a few TGVs make the trip in 49 minutes.</p>'
 '\n<h2>Good to know before you go</h2><ul>'
 '<li><strong>Fares:</strong> SNCF Connect shows Mulhouse-Strasbourg from €11 one way in 2nd class (Fluo fare, subject to availability). Check the price of the day when you book.</li>'
 '<li><strong>In the evening:</strong> the last departure from Mulhouse to Strasbourg is at 10.34 pm. The other way, the last train leaves Strasbourg at 11.20 pm and arrives at 0.22 am.</li>'
 '<li><strong>Times change on 13 December</strong> with the new SNCF timetable: check your train on the day.</li>'
 '<li><strong>From the station:</strong> tram line 3, stop “Musées”, serves the Cité du Train.</li></ul>'
 '\n<h2>Mulhouse Christmas market 2026</h2><table class="tbl"><tbody>'
 '<tr><td>Dates</td><td>Friday 20 November to Sunday 27 December 2026, free entry</td></tr>'
 '<tr><td>Hours</td><td>11 am to 8 pm Monday to Thursday, 10 am to 9 pm Friday to Sunday</td></tr>'
 '<tr><td>Special days</td><td>closes at 6 pm on 24 December; closed on the 25th; opens at noon on the 26th; closes at 6 pm on the 27th</td></tr>'
 '<tr><td>Where</td><td>in the centre, around Place de la Réunion and St Stephen’s church</td></tr></tbody></table>'
 '<p>Every year Mulhouse dedicates its Christmas to a fabric designed for the occasion, a nod to its textile past: the 2026 one is called “Jardin d’hiver” (Winter Garden). If you come by car, the city recommends the park-and-ride car parks with the tram (P+R).</p>'
 '\n<h2>The museums, the rainy-day plan</h2><ul>'
 '<li><strong>Cité du Train:</strong> open every day except 25 December, 10 am to 5 pm until 31 March. Allow at least two hours.</li>'
 '<li><strong>National Automobile Museum:</strong> open every day except 25 December; €19 full price, €13 for ages 4 to 17 (2026 prices). Allow about two hours.</li></ul>'
 '\n<h2>A typical day from Strasbourg</h2><ul>'
 '<li><strong>Morning:</strong> train around 9 am, then the Cité du Train or the Automobile Museum.</li>'
 '<li><strong>Afternoon:</strong> Place de la Réunion and its painted town hall, then the Christmas market at nightfall.</li>'
 '<li><strong>Evening:</strong> back to Strasbourg, with a train roughly every half hour until late evening.</li></ul>'
 '<p>Want to see more markets? See <a href="../strasbourg-to-colmar-train/">how to get from Strasbourg to Colmar by train</a> and the <a href="../alsace-christmas-markets/">Alsace Christmas markets</a>. Flying in? See <a href="../basel-mulhouse-airport-to-colmar/">Basel-Mulhouse airport</a>.</p>'
 '\n<p class="maj">Trains checked on 11 December 2026 on SNCF Connect (timetable for 12 December); times change with the new SNCF timetable on 13 December, so check your train on the day. Mulhouse Christmas market checked on 11 December 2026 (JDS listings, noel-mulhouse.fr); museums checked on 11 December 2026 on their official websites.</p>')

def paris_strasbourg(l):
    if l=='fr':
        S='../../alsace/strasbourg/'
        return T(
 f'<p>Le TGV met <a href="{S}">Strasbourg</a> à 1{N}h{N}45 de Paris. En décembre, c’est le moyen le plus simple de venir voir le plus ancien marché de Noël de France, ouvert jusqu’au 24{N}décembre. Voici les trains, les derniers retours et ce qu’il faut savoir avant de réserver.</p>'
 f'\n<h2>Les trains en un coup d’œil</h2><table class="tbl"><thead><tr><th>Sens</th><th>Trajets par jour</th><th>Durée</th><th>Premier / dernier départ</th></tr></thead><tbody>'
 f'<tr><td>Paris Est → Strasbourg</td><td>27</td><td>1{N}h{N}45 au plus vite, 2{N}h{N}10 en moyenne</td><td>6{N}h{N}41 / 21{N}h{N}55</td></tr>'
 f'<tr><td>Strasbourg → Paris Est</td><td>15</td><td>1{N}h{N}43 au plus vite, 2{N}h{N}14 en moyenne</td><td>5{N}h{N}33 / 20{N}h{N}25</td></tr></tbody></table>'
 f'<p>Horaires du vendredi 11 (aller) et du samedi 12 décembre 2026 (retour) sur SNCF Connect. Tous partent de la gare de l’Est.</p>'
 f'\n<h2>Bon à savoir avant de réserver</h2><ul>'
 f'<li><strong>TGV INOUI et OUIGO{N}:</strong> la plupart des trains directs mettent 1{N}h{N}45 à 1{N}h{N}50. Quelques départs sont bien plus lents (correspondance ou nombreux arrêts, jusqu’à près de 5{N}h){N}: regardez la durée avant de choisir.</li>'
 f'<li><strong>Le retour du soir{N}:</strong> les derniers départs de Strasbourg sont à 18{N}h{N}57 (arrivée 20{N}h{N}42), 19{N}h{N}58 en OUIGO (arrivée 22{N}h{N}24) et 20{N}h{N}25 (arrivée 22{N}h{N}13). Pour voir le marché illuminé, il faut donc partir assez tôt ou dormir sur place.</li>'
 f'<li><strong>Prix{N}:</strong> SNCF Connect n’affiche pas de tarif fixe{N}: les prix montent vite en décembre, surtout le week-end. Réservez tôt.</li>'
 f'<li><strong>Le 13{N}décembre, les horaires changent</strong> avec le nouveau service annuel de la SNCF{N}: vérifiez votre train le jour même.</li></ul>'
 f'\n<h2>Le marché de Noël de Strasbourg 2026</h2><table class="tbl"><tbody>'
 f'<tr><td>Dates</td><td>du vendredi 27{N}novembre au jeudi 24{N}décembre 2026, entrée libre</td></tr>'
 f'<tr><td>Horaires</td><td>en général de 11{N}h{N}30 à 21{N}h{N}; jusqu’à 18{N}h le 24{N}décembre</td></tr>'
 f'<tr><td>Fermeture</td><td>le marché ne rouvre pas après le 24{N}décembre</td></tr></tbody></table>'
 f'<p>Vous venez entre Noël et le Nouvel An{N}? Le marché de Strasbourg sera fermé{N}: voyez plutôt ce qui reste ouvert dans notre page <a href="../strasbourg-colmar-25-decembre/">Strasbourg et Colmar le 25 décembre</a>, ou le marché d’Obernai, ouvert jusqu’au 31 (voir <a href="../strasbourg-obernai-train/">Strasbourg-Obernai en train</a>).</p>'
 f'\n<h2>Un week-end type</h2><ul>'
 f'<li><strong>Jour 1{N}:</strong> TGV du matin, la cathédrale et la place Broglie, puis la Petite France à la tombée de la nuit.</li>'
 f'<li><strong>Jour 2{N}:</strong> <a href="../strasbourg-colmar-train/">Colmar en TER</a> (une demi-heure environ) ou une croisière sur l’Ill, puis TGV du soir.</li></ul>'
 f'<p>Un jour de pluie{N}? Voir <a href="../que-faire-a-strasbourg-quand-il-pleut/">que faire à Strasbourg quand il pleut</a>. Tous les marchés{N}: <a href="../marches-de-noel-alsace/">marchés de Noël en Alsace</a>.</p>'
 f'\n<p class="maj">Trains relevés le 11{N}décembre 2026 sur SNCF Connect (horaires des 11 et 12{N}décembre){N}; les horaires changent avec le service annuel du 13{N}décembre, vérifiez votre train le jour même. Dates du marché de Noël relevées en novembre 2026</p>')
    S='../../alsace/strasbourg/'
    return (
 f'<p>The TGV puts <a href="{S}">Strasbourg</a> 1 h 45 from Paris. In December it is the easiest way to see France’s oldest Christmas market, open until 24 December. Here are the trains, the last trains back and what to know before you book.</p>'
 '\n<h2>Trains at a glance</h2><table class="tbl"><thead><tr><th>Direction</th><th>Journeys a day</th><th>Journey time</th><th>First / last departure</th></tr></thead><tbody>'
 '<tr><td>Paris Est → Strasbourg</td><td>27</td><td>1 h 45 at the fastest, 2 h 10 on average</td><td>6.41 am / 9.55 pm</td></tr>'
 '<tr><td>Strasbourg → Paris Est</td><td>15</td><td>1 h 43 at the fastest, 2 h 14 on average</td><td>5.33 am / 8.25 pm</td></tr></tbody></table>'
 '<p>Timetables for Friday 11 (outbound) and Saturday 12 December 2026 (return) on SNCF Connect. All trains use Paris Gare de l’Est.</p>'
 '\n<h2>Good to know before you book</h2><ul>'
 '<li><strong>TGV INOUI and OUIGO:</strong> most direct trains take 1 h 45 to 1 h 50. A few departures are much slower (a change or many stops, up to nearly 5 hours): check the journey time before you choose.</li>'
 '<li><strong>Coming back in the evening:</strong> the last departures from Strasbourg are at 6.57 pm (arriving 8.42 pm), 7.58 pm on OUIGO (arriving 10.24 pm) and 8.25 pm (arriving 10.13 pm). To see the market lit up, you need to leave fairly early or stay the night.</li>'
 '<li><strong>Fares:</strong> SNCF Connect shows no fixed fare: prices rise fast in December, especially at weekends. Book early.</li>'
 '<li><strong>Times change on 13 December</strong> with the new SNCF timetable: check your train on the day.</li></ul>'
 '\n<h2>Strasbourg Christmas market 2026</h2><table class="tbl"><tbody>'
 '<tr><td>Dates</td><td>Friday 27 November to Thursday 24 December 2026, free entry</td></tr>'
 '<tr><td>Hours</td><td>generally 11.30 am to 9 pm; until 6 pm on 24 December</td></tr>'
 '<tr><td>Closed</td><td>the market does not reopen after 24 December</td></tr></tbody></table>'
 '<p>Coming between Christmas and New Year? Strasbourg’s market will be closed: see what stays open on our page <a href="../strasbourg-colmar-christmas-day/">Strasbourg and Colmar on Christmas Day</a>, or the Obernai market, open until the 31st (see <a href="../strasbourg-to-obernai-train/">Strasbourg to Obernai by train</a>).</p>'
 '\n<h2>A typical weekend</h2><ul>'
 '<li><strong>Day 1:</strong> morning TGV, the cathedral and Place Broglie, then Petite France at nightfall.</li>'
 '<li><strong>Day 2:</strong> <a href="../strasbourg-to-colmar-train/">Colmar by TER</a> (about half an hour) or a boat trip on the Ill, then the evening TGV.</li></ul>'
 '<p>Rainy day? See <a href="../strasbourg-rainy-day/">what to do in Strasbourg when it rains</a>. All the markets: <a href="../alsace-christmas-markets/">Alsace Christmas markets</a>.</p>'
 '\n<p class="maj">Trains checked on 11 December 2026 on SNCF Connect (timetables for 11 and 12 December); times change with the new SNCF timetable on 13 December, so check your train on the day. Christmas market dates checked in November 2026</p>')

def paris_colmar(l):
    if l=='fr':
        C='../../alsace/colmar/'
        return T(
 f'<p>Paris-<a href="{C}">Colmar</a>, c’est 2{N}h{N}23 en TGV direct… mais il n’y a que quatre directs par jour. Les autres trains passent par Strasbourg ou par Mulhouse. Voici comment choisir, les derniers retours et les horaires des marchés de Noël de Colmar.</p>'
 f'\n<h2>Les trains en un coup d’œil</h2><table class="tbl"><thead><tr><th>Sens</th><th>Trajets par jour</th><th>Durée</th><th>Premier / dernier départ</th></tr></thead><tbody>'
 f'<tr><td>Paris → Colmar</td><td>18, dont 4 directs</td><td>2{N}h{N}23 au plus vite, 2{N}h{N}50 en moyenne</td><td>6{N}h{N}44 / 20{N}h{N}25</td></tr>'
 f'<tr><td>Colmar → Paris</td><td>17</td><td>2{N}h{N}20 au plus vite, 2{N}h{N}49 en moyenne</td><td>6{N}h{N}37 / 19{N}h{N}44</td></tr></tbody></table>'
 f'<p>Horaires du samedi 12 décembre 2026 sur SNCF Connect.</p>'
 f'\n<h2>Direct ou avec correspondance{N}?</h2><ul>'
 f'<li><strong>Les 4 TGV directs</strong> partent de Paris Est à 7{N}h{N}16, 9{N}h{N}15, 10{N}h{N}43 et 18{N}h{N}54 (2{N}h{N}23 à 2{N}h{N}30).</li>'
 f'<li><strong>Via Strasbourg{N}:</strong> la majorité des autres trains partent aussi de Paris Est, avec un changement à Strasbourg pour un TER{N}; comptez 2{N}h{N}30 à 2{N}h{N}50.</li>'
 f'<li><strong>Via Mulhouse{N}:</strong> quelques trajets partent de Paris Gare de Lyon, en TGV Lyria jusqu’à Mulhouse puis en TER{N}; plus longs, 3{N}h{N}10 à 3{N}h{N}50.</li>'
 f'<li><strong>Le retour du soir{N}:</strong> le dernier direct part de Colmar à 19{N}h{N}25 (arrivée 22{N}h{N}13){N}; le 19{N}h{N}44, avec changement à Strasbourg, arrive aussi à 22{N}h{N}13.</li>'
 f'<li><strong>Prix{N}:</strong> pas de tarif fixe affiché{N}; en décembre, réservez tôt.</li>'
 f'<li><strong>Le 13{N}décembre, les horaires changent</strong> avec le nouveau service annuel de la SNCF{N}: vérifiez votre train le jour même.</li></ul>'
 f'\n<h2>Les marchés de Noël de Colmar 2026</h2><table class="tbl"><tbody>'
 f'<tr><td>Dates</td><td>jusqu’au 29{N}décembre 2026</td></tr>'
 f'<tr><td>Horaires</td><td>de 11{N}h à 19{N}h du lundi au jeudi, de 10{N}h à 20{N}h du vendredi au dimanche{N}; de 11{N}h à 17{N}h le 24{N}décembre</td></tr></tbody></table>'
 f'<p>Tous les détails, marché par marché, dans notre page <a href="../marches-de-noel-colmar-horaires/">horaires des marchés de Noël de Colmar</a>. Contrairement à celui de Strasbourg, ils restent ouverts après Noël, y compris le 25{N}décembre (de 10{N}h à 20{N}h).</p>'
 f'\n<h2>Bien organiser son séjour</h2><ul>'
 f'<li><strong>Combiner avec Strasbourg{N}:</strong> les deux villes sont à une demi-heure environ en TER (voir <a href="../strasbourg-colmar-train/">Strasbourg-Colmar en train</a>){N}; un aller Paris-Strasbourg et un retour Colmar-Paris évitent un aller-retour.</li>'
 f'<li><strong>Les villages{N}:</strong> Riquewihr, Kaysersberg et Eguisheim sont tout près de Colmar (voir le calendrier des <a href="../marches-de-noel-alsace/">marchés de Noël en Alsace</a>).</li>'
 f'<li><strong>En avion{N}?</strong> L’aéroport le plus proche est celui de Bâle-Mulhouse (voir <a href="../aeroport-de-bale-mulhouse-colmar/">aéroport de Bâle-Mulhouse → Colmar</a>).</li></ul>'
 f'\n<p class="maj">Trains relevés le 11{N}décembre 2026 sur SNCF Connect (horaires du 12{N}décembre){N}; les horaires changent avec le service annuel du 13{N}décembre, vérifiez votre train le jour même. Horaires des marchés de Colmar relevés le 6{N}décembre 2026.</p>')
    C='../../alsace/colmar/'
    return (
 f'<p>Paris to <a href="{C}">Colmar</a> takes 2 h 23 on a direct TGV… but there are only four direct trains a day. The others go via Strasbourg or Mulhouse. Here is how to choose, the last trains back and the Colmar Christmas market hours.</p>'
 '\n<h2>Trains at a glance</h2><table class="tbl"><thead><tr><th>Direction</th><th>Journeys a day</th><th>Journey time</th><th>First / last departure</th></tr></thead><tbody>'
 '<tr><td>Paris → Colmar</td><td>18, including 4 direct</td><td>2 h 23 at the fastest, 2 h 50 on average</td><td>6.44 am / 8.25 pm</td></tr>'
 '<tr><td>Colmar → Paris</td><td>17</td><td>2 h 20 at the fastest, 2 h 49 on average</td><td>6.37 am / 7.44 pm</td></tr></tbody></table>'
 '<p>Timetable for Saturday 12 December 2026 on SNCF Connect.</p>'
 '\n<h2>Direct or with a change?</h2><ul>'
 '<li><strong>The 4 direct TGVs</strong> leave Paris Est at 7.16 am, 9.15 am, 10.43 am and 6.54 pm (2 h 23 to 2 h 30).</li>'
 '<li><strong>Via Strasbourg:</strong> most other trains also leave from Paris Est, with a change at Strasbourg onto a TER; allow 2 h 30 to 2 h 50.</li>'
 '<li><strong>Via Mulhouse:</strong> a few journeys leave from Paris Gare de Lyon, by TGV Lyria to Mulhouse then TER; longer, 3 h 10 to 3 h 50.</li>'
 '<li><strong>Coming back in the evening:</strong> the last direct train leaves Colmar at 7.25 pm (arriving 10.13 pm); the 7.44 pm, with a change at Strasbourg, also arrives at 10.13 pm.</li>'
 '<li><strong>Fares:</strong> no fixed fare shown; in December, book early.</li>'
 '<li><strong>Times change on 13 December</strong> with the new SNCF timetable: check your train on the day.</li></ul>'
 '\n<h2>Colmar Christmas markets 2026</h2><table class="tbl"><tbody>'
 '<tr><td>Dates</td><td>until 29 December 2026</td></tr>'
 '<tr><td>Hours</td><td>11 am to 7 pm Monday to Thursday, 10 am to 8 pm Friday to Sunday; 11 am to 5 pm on 24 December</td></tr></tbody></table>'
 '<p>All the details, market by market, on our page <a href="../colmar-christmas-market-hours/">Colmar Christmas market hours</a>. Unlike Strasbourg’s, they stay open after Christmas, including on 25 December (10 am to 8 pm).</p>'
 '\n<h2>Planning your trip</h2><ul>'
 '<li><strong>Combine with Strasbourg:</strong> the two cities are about half an hour apart by TER (see <a href="../strasbourg-to-colmar-train/">Strasbourg to Colmar by train</a>); Paris-Strasbourg out and Colmar-Paris back saves doubling back.</li>'
 '<li><strong>The villages:</strong> Riquewihr, Kaysersberg and Eguisheim are close to Colmar (see the <a href="../alsace-christmas-markets/">Alsace Christmas markets</a>).</li>'
 '<li><strong>Flying in?</strong> The nearest airport is Basel-Mulhouse (see <a href="../basel-mulhouse-airport-to-colmar/">Basel-Mulhouse airport to Colmar</a>).</li></ul>'
 '\n<p class="maj">Trains checked on 11 December 2026 on SNCF Connect (timetable for 12 December); times change with the new SNCF timetable on 13 December, so check your train on the day. Colmar market hours checked on 6 December 2026.</p>')

def cards(a,b,c,fr):
    D={'mulhouse':('alsace/mulhouse/','Mulhouse','La Cité du Train et le musée de l’Automobile.','The railway and car museums.'),
       'strasbourg':('alsace/strasbourg/','Strasbourg','Le plus ancien marché de Noël de France.','France’s oldest Christmas market.'),
       'colmar':('alsace/colmar/','Colmar','La Petite Venise et ses marchés de Noël.','Little Venice and its Christmas markets.'),
       'obernai':('alsace/obernai/','Obernai','La place du Marché et le mont Sainte-Odile.','Place du Marché and Mont Sainte-Odile.'),
       'riquewihr':('alsace/riquewihr/','Riquewihr','Le village fortifié du vignoble.','The walled wine village.')}
    return [dict(href=D[k][0],photo=k,name=D[k][1],txt=D[k][2] if fr else D[k][3]) for k in (a,b,c)]

PAGES=[
 dict(photo='mulhouse', og='mulhouse', date='2026-12-11', acts=[({'fr':'alsace/strasbourg','en':'alsace/strasbourg'},0)],
  card=('alsace/mulhouse',['d22940-76654P670'],'Visite de Mulhouse','Une introduction à Mulhouse en deux heures avec un habitant.','Tour of Mulhouse','A two-hour introduction to Mulhouse with a local.',['Réserver'],['Book']),
  fr=dict(path='idees/strasbourg-mulhouse-train', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De Strasbourg à Mulhouse en train',
   title='De Strasbourg à Mulhouse en train : horaires et Noël',
   desc='Strasbourg-Mulhouse en 49 min, 40 trains directs par jour. Marché de Noël de Mulhouse jusqu’au 27 décembre, Cité du Train et musée de l’Automobile.',
   h1='Comment aller de Strasbourg à Mulhouse en train', lead='Les trains directs, le marché de Noël de Mulhouse et ses musées pour un jour de pluie.',
   body=mulhouse('fr'), book_lead='Visites de Mulhouse et de Strasbourg.',
   faq=[('Combien de temps faut-il pour aller de Strasbourg à Mulhouse en train ?','49 minutes en TGV, 53 à 64 minutes en TER. Il y a 40 trajets directs par jour (horaires du 12 décembre 2026).'),
        ('Quel est le dernier train de Mulhouse pour Strasbourg ?','Le dernier départ est à 22 h 34, d’après SNCF Connect pour le 12 décembre 2026. Les horaires changent le 13 décembre : vérifiez le jour même.'),
        ('Quand a lieu le marché de Noël de Mulhouse en 2026 ?','Du 20 novembre au 27 décembre 2026, de 11 h à 20 h du lundi au jeudi et de 10 h à 21 h du vendredi au dimanche. Il ferme à 18 h le 24 décembre, est fermé le 25 et ouvre à 12 h le 26.'),
        ('Les musées de Mulhouse sont-ils ouverts à Noël ?','La Cité du Train et le musée national de l’Automobile sont ouverts tous les jours sauf le 25 décembre.')],
   cards_t='Nos guides d’Alsace', cards=cards('mulhouse','strasbourg','colmar',True)),
  en=dict(path='ideas/strasbourg-to-mulhouse-train', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Strasbourg to Mulhouse by train',
   title='Strasbourg to Mulhouse by Train: Times and Christmas',
   desc='Strasbourg-Mulhouse in 49 min, 40 direct trains a day. Mulhouse Christmas market until 27 December, plus the railway and car museums.',
   h1='How to get from Strasbourg to Mulhouse by train', lead='Direct trains, the Mulhouse Christmas market and its museums for a rainy day.',
   body=mulhouse('en'), book_lead='Tours of Mulhouse and Strasbourg.',
   faq=[('How long is the train from Strasbourg to Mulhouse?','49 minutes by TGV, 53 to 64 minutes by TER. There are 40 direct journeys a day (timetable for 12 December 2026).'),
        ('What time is the last train from Mulhouse to Strasbourg?','The last departure is at 10.34 pm, according to SNCF Connect for 12 December 2026. Times change on 13 December: check on the day.'),
        ('When is the Mulhouse Christmas market in 2026?','From 20 November to 27 December 2026, 11 am to 8 pm Monday to Thursday and 10 am to 9 pm Friday to Sunday. It closes at 6 pm on 24 December, is closed on the 25th and opens at noon on the 26th.'),
        ('Are the Mulhouse museums open at Christmas?','The Cité du Train and the National Automobile Museum are open every day except 25 December.')],
   cards_t='Our Alsace guides', cards=cards('mulhouse','strasbourg','colmar',False))),
 dict(photo='strasbourg', og='strasbourg', date='2026-12-11', acts=[({'fr':'alsace/strasbourg','en':'alsace/strasbourg'},0)],
  card=('alsace/strasbourg',['d5502-ttd','christmas-market-tours-tc2182'],'Activités à Strasbourg','Visites guidées, marchés de Noël et dégustations.','Things to do in Strasbourg','Guided tours, Christmas markets and food tours.',['Voir les activités','Marchés de Noël'],['See activities','Christmas markets']),
  fr=dict(path='idees/paris-strasbourg-train', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De Paris à Strasbourg en train',
   title='De Paris à Strasbourg en train : TGV et marché de Noël',
   desc='Paris-Strasbourg en 1 h 45, 27 trains par jour depuis la gare de l’Est. Derniers retours du soir et marché de Noël de Strasbourg jusqu’au 24 décembre.',
   h1='Comment aller de Paris à Strasbourg en train', lead='Les TGV depuis Paris Est, les derniers retours et le marché de Noël de Strasbourg.',
   body=paris_strasbourg('fr'), book_lead='Visites, croisières et marchés de Noël à Strasbourg.',
   faq=[('Combien de temps dure le trajet Paris-Strasbourg en train ?','1 h 45 pour les TGV directs les plus rapides, 2 h 10 en moyenne. 27 trains partent de Paris Est chaque jour (horaires du 11 décembre 2026).'),
        ('À quelle heure part le dernier train de Strasbourg pour Paris ?','À 20 h 25, avec une arrivée à 22 h 13 à Paris Est, d’après SNCF Connect pour le 12 décembre 2026. Les horaires changent le 13 décembre : vérifiez le jour même.'),
        ('De quelle gare part le train pour Strasbourg ?','De la gare de l’Est, à Paris.'),
        ('Jusqu’à quand dure le marché de Noël de Strasbourg ?','Jusqu’au jeudi 24 décembre 2026, avec une fermeture à 18 h ce jour-là. Il ne rouvre pas après Noël.')],
   cards_t='Nos guides d’Alsace', cards=cards('strasbourg','colmar','obernai',True)),
  en=dict(path='ideas/paris-to-strasbourg-train', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Paris to Strasbourg by train',
   title='Paris to Strasbourg by Train: TGV and Christmas Market',
   desc='Paris-Strasbourg in 1 h 45, 27 trains a day from Gare de l’Est. The last trains back in the evening and the Strasbourg Christmas market until 24 December.',
   h1='How to get from Paris to Strasbourg by train', lead='TGVs from Paris Est, the last trains back and the Strasbourg Christmas market.',
   body=paris_strasbourg('en'), book_lead='Tours, boat trips and Christmas markets in Strasbourg.',
   faq=[('How long is the train from Paris to Strasbourg?','1 h 45 on the fastest direct TGVs, 2 h 10 on average. 27 trains leave Paris Est every day (timetable for 11 December 2026).'),
        ('What time is the last train from Strasbourg to Paris?','8.25 pm, arriving at Paris Est at 10.13 pm, according to SNCF Connect for 12 December 2026. Times change on 13 December: check on the day.'),
        ('Which Paris station do trains to Strasbourg leave from?','Gare de l’Est.'),
        ('How long does the Strasbourg Christmas market last?','Until Thursday 24 December 2026, closing at 6 pm that day. It does not reopen after Christmas.')],
   cards_t='Our Alsace guides', cards=cards('strasbourg','colmar','obernai',False))),
 dict(photo='colmar', og='colmar', date='2026-12-11', acts=[({'fr':'alsace/colmar','en':'alsace/colmar'},0)],
  card=('alsace/colmar',['d22940-ttd','christmas-market-tours-tc2182'],'Activités à Colmar','Visites guidées, marchés de Noël et dégustations.','Things to do in Colmar','Guided tours, Christmas markets and food tours.',['Voir les activités','Marchés de Noël'],['See activities','Christmas markets']),
  fr=dict(path='idees/paris-colmar-train', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De Paris à Colmar en train',
   title='De Paris à Colmar en train : directs et correspondances',
   desc='Paris-Colmar en 2 h 23 : 4 TGV directs par jour, les autres via Strasbourg ou Mulhouse. Derniers retours et horaires des marchés de Noël de Colmar.',
   h1='Comment aller de Paris à Colmar en train', lead='Les 4 TGV directs, les trajets via Strasbourg ou Mulhouse et les marchés de Noël de Colmar.',
   body=paris_colmar('fr'), book_lead='Visites, barques et marchés de Noël à Colmar.',
   faq=[('Y a-t-il des trains directs entre Paris et Colmar ?','Oui, quatre TGV directs par jour depuis Paris Est (7 h 16, 9 h 15, 10 h 43 et 18 h 54 le 12 décembre 2026), en 2 h 23 à 2 h 30. Les autres trains demandent un changement à Strasbourg ou à Mulhouse.'),
        ('Combien de temps dure le trajet Paris-Colmar ?','2 h 23 au plus vite, 2 h 50 en moyenne sur les 18 trajets du jour (horaires du 12 décembre 2026).'),
        ('Quel est le dernier train de Colmar pour Paris ?','Le dernier direct part à 19 h 25 et arrive à 22 h 13 ; le 19 h 44, avec changement à Strasbourg, arrive aussi à 22 h 13 (SNCF Connect, 12 décembre 2026). Les horaires changent le 13 décembre : vérifiez le jour même.'),
        ('Jusqu’à quand durent les marchés de Noël de Colmar ?','Jusqu’au 29 décembre 2026, de 11 h à 19 h du lundi au jeudi et de 10 h à 20 h du vendredi au dimanche ; de 11 h à 17 h le 24 décembre.')],
   cards_t='Nos guides d’Alsace', cards=cards('colmar','riquewihr','strasbourg',True)),
  en=dict(path='ideas/paris-to-colmar-train', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Paris to Colmar by train',
   title='Paris to Colmar by Train: Direct Trains and Changes',
   desc='Paris-Colmar in 2 h 23: 4 direct TGVs a day, the others via Strasbourg or Mulhouse. The last trains back and the Colmar Christmas market hours.',
   h1='How to get from Paris to Colmar by train', lead='The 4 direct TGVs, journeys via Strasbourg or Mulhouse and the Colmar Christmas markets.',
   body=paris_colmar('en'), book_lead='Tours, boat rides and Christmas markets in Colmar.',
   faq=[('Are there direct trains from Paris to Colmar?','Yes, four direct TGVs a day from Paris Est (7.16 am, 9.15 am, 10.43 am and 6.54 pm on 12 December 2026), taking 2 h 23 to 2 h 30. Other trains involve a change at Strasbourg or Mulhouse.'),
        ('How long is the train from Paris to Colmar?','2 h 23 at the fastest, 2 h 50 on average over the 18 daily journeys (timetable for 12 December 2026).'),
        ('What time is the last train from Colmar to Paris?','The last direct train leaves at 7.25 pm and arrives at 10.13 pm; the 7.44 pm, with a change at Strasbourg, also arrives at 10.13 pm (SNCF Connect, 12 December 2026). Times change on 13 December: check on the day.'),
        ('How long do the Colmar Christmas markets last?','Until 29 December 2026, 11 am to 7 pm Monday to Thursday and 10 am to 8 pm Friday to Sunday; 11 am to 5 pm on 24 December.')],
   cards_t='Our Alsace guides', cards=cards('colmar','riquewihr','strasbourg',False))),
]

if __name__=='__main__':
    for P in PAGES:
        for l in ('fr','en'):
            P[l]['faq']=[(T(q),T(a)) if l=='fr' else (q,a) for q,a in P[l]['faq']]
            P[l]['title']=T(P[l]['title']) if l=='fr' else P[l]['title']; P[l]['desc']=T(P[l]['desc']) if l=='fr' else P[l]['desc']
            assert len(P[l]['title'])<=58,(l,P[l]['title'],len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,P[l]['desc'],len(P[l]['desc']))
            out=build(P,l); print(out)
            pg,keys,tf,df,te,de,lf,le=P['card']
            tag=P[l]['path'].replace('/','-')
            c=card_from(l,pg,keys,tag,tf if l=='fr' else te,df if l=='fr' else de,lf if l=='fr' else le)
            t=open(out).read(); t=re.sub(r'(<ul class="acts">)(.*?)(</ul>)',lambda m:m.group(1)+c+m.group(2)+m.group(3),t,count=1,flags=re.S); open(out,'w').write(t)
