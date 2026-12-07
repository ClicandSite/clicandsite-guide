# « Nice → Monaco en train ou en bus » et « Aéroport de Bordeaux → centre-ville » FR+EN (07/12/2026, passage de 7 h 47) — objectif « sur place », programme 8.
# Sources relevées le 7/12/2026 :
#  - SNCF Connect (trajet Nice → Monaco) : ~55 trains par jour, premier 5 h 53, dernier 21 h 36 depuis Nice, ~25 min (22 min le plus rapide), à partir de 7 € l'aller en 2de classe, gare Monaco-Monte-Carlo souterraine.
#  - ZOU! fiche ligne 600 (horaires valables à partir du 6/04/2026) : Nice Square Normandie-Niemen → Villefranche, Beaulieu, Èze, Cap-d'Ail, Monaco (Sainte-Dévote Gare, Casino, Office de tourisme, place des Moulins) → Menton gare routière ; paiement par carte bancaire au valideur.
#    Monaco Tribune (9-10/02/2026) : 2,10 € sans contact, 2,50 € en espèces au conducteur, bus toutes les 10-15 min, toutes les 20 min le week-end et les jours fériés.
#  - ZOU! fiche ligne 602 (valable à partir du 7/06/2026) : Nice Vauban → Villefranche → col de Villefranche → Èze Village → Cap-d'Ail → Monaco Office de tourisme ; dimanche seulement du 7/06 au 27/09/2026.
#  - ZOU! fiche ligne 601 (1/09/2026) + Monaco Tribune : bus de nuit, hors été jeudi, vendredi, samedi et veilles de fêtes ; titres Lignes d'Azur non acceptés.
#  - zou.maregionsud.fr (tarifs) : Pass Sud Azur Explore, trains + cars + trams des Alpes-Maritimes et de Monaco, dès 35 € pour 3 jours.
#  - bordeaux.aeroport.fr (page tram) : ligne F depuis le 6/12/2025, aéroport ↔ gare Saint-Jean, ~35 min jusqu'à Hôtel de Ville, ~45 min jusqu'à Saint-Jean, toutes les 10 min (15 le dimanche),
#    premier départ 5 h en semaine, dernier minuit (1 h jeu.-sam.), ticket 1,90 €, carnet 10 voyages 15,70 €, arrêt devant le Parking Express près du hall B ; Relay, distributeurs, appli TBM.
#    bordeaux.fr (3/12/2025, màj 10/12/2025) : ligne F Mérignac Aéroport – gare Saint-Jean – gare de Bègles, par le centre et l'hôpital Pellegrin, 45 min aéroport–Saint-Jean ; ligne A = Le Haillan Rostand ↔ Lormont/Bassens/Carbon-Blanc.
#    Le Bonbon (29/09/2026) : ticket 1 voyage 1,90 € en 2026, inchangé en 2027.
#  - bordeaux.aeroport.fr (navette 30'Direct) : ~30 min aéroport ↔ gare Saint-Jean, tous les jours fériés compris, hall B porte 7 ↔ gare hall 2 sortie centre-ville, achat en ligne, -10 % sur l'aller-retour, gratuit < 5 ans. Prix non affiché → non écrit.
import sys, re; sys.path.insert(0,'/tmp/g')
from winter_gen import build, FR, EN
N=' '
def nm(l):
    R='../../cote-d-azur/' if l=='fr' else '../../french-riviera/'
    if l=='fr': return (
 f'<p>Entre Nice et Monaco, le <strong>train</strong> est le plus rapide{N}: environ 25 minutes jusqu’à la gare de Monaco-Monte-Carlo, avec plus de cinquante trains par jour. Le <strong>bus 600</strong>, moins cher, suit le bord de mer et s’arrête au cœur de Monaco. Le <strong>bus 602</strong> passe, lui, par le village d’Èze. Voici comment choisir.</p>'
 f'\n<h2>Les solutions en un coup d’œil</h2>'
 f'<table class="tbl"><thead><tr><th>Transport</th><th>Départ à Nice</th><th>Durée</th><th>Prix</th></tr></thead><tbody>'
 f'<tr><td>Train TER</td><td>gare Nice-Ville</td><td>environ 25{N}min</td><td>à partir de 7{N}€ l’aller</td></tr>'
 f'<tr><td>Bus ZOU{N}! 600 (bord de mer)</td><td>square Normandie-Niemen, près du port</td><td>plus long, selon la circulation</td><td>2,10{N}€ sans contact, 2,50{N}€ en espèces</td></tr>'
 f'<tr><td>Bus ZOU{N}! 602 (par Èze village)</td><td>Nice Vauban</td><td>selon la circulation</td><td>billet ZOU{N}!</td></tr></tbody></table>'
 f'\n<h2>Le train, le plus rapide</h2><ul>'
 f'<li><strong>Fréquence</strong>{N}: une cinquantaine de trains par jour depuis Nice-Ville, le premier vers 5{N}h{N}53 et le dernier vers 21{N}h{N}36.</li>'
 f'<li><strong>Durée</strong>{N}: 25 minutes en moyenne, 22 pour les plus rapides. Le train longe la côte et dessert Villefranche-sur-Mer, Beaulieu-sur-Mer et Èze (en bord de mer) en chemin.</li>'
 f'<li><strong>Arrivée</strong>{N}: la gare de Monaco-Monte-Carlo est souterraine, au centre de la Principauté. De là, le Rocher, le port Hercule et le casino se rejoignent à pied.</li>'
 f'<li><strong>Le soir</strong>{N}: le dernier train part de Nice vers 21{N}h{N}36. Après, il reste le bus de nuit 601 (voir plus bas).</li></ul>'
 f'\n<h2>Le bus 600, le moins cher</h2><p>Le bus ZOU{N}! 600 part du square Normandie-Niemen, près du port de Nice, et suit la Basse Corniche{N}: Villefranche-sur-Mer, Beaulieu-sur-Mer, Èze-bord-de-mer et Cap-d’Ail, puis il traverse Monaco (Sainte-Dévote, Casino, office de tourisme, place des Moulins) avant de continuer vers Menton. Un bus passe toutes les 10 à 15 minutes en semaine, toutes les 20 minutes le week-end et les jours fériés. Le plus simple est de payer à bord avec sa carte bancaire sans contact{N}: 2,10{N}€, contre 2,50{N}€ en espèces auprès du conducteur. Les enfants de moins de 4 ans voyagent gratuitement. C’est plus long que le train, mais la vue sur la mer est superbe.</p>'
 f'\n<h2>Le bus 602, par le village d’Èze</h2><p>Pour monter au <a href="{R}eze/">village perché d’Èze</a>, prenez le bus 602 à Nice Vauban{N}: il passe par Villefranche et le col de Villefranche, s’arrête à Èze Village puis descend vers Cap-d’Ail et l’office de tourisme de Monaco. D’après la fiche horaire de juin 2026, il ne circule le dimanche qu’en été{N}: en hiver, vérifiez avant de partir.</p>'
 f'\n<h2>Tard le soir{N}: le bus de nuit 601</h2><p>Le bus de nuit 601 relie Nice, Monaco et Menton{N}: hors été, il circule le jeudi, le vendredi, le samedi et les veilles de jours fériés. Les tickets du réseau urbain de Nice (Lignes d’Azur) n’y sont pas acceptés.</p>'
 f'\n<h2>Plusieurs jours sur la Côte{N}?</h2><p>Le Pass Sud Azur Explore donne accès aux trains, aux cars et aux trams des Alpes-Maritimes et de Monaco, à partir de 35{N}€ pour trois jours. Il devient intéressant si vous enchaînez Monaco, Menton et Èze. Vous arrivez en avion{N}? Voir <a href="../aeroport-de-nice-monaco-antibes-cannes/">comment aller de l’aéroport de Nice à Monaco</a> (bus 80 express).</p>'
 f'\n<h2>Une fois à Monaco</h2><p>Voir notre guide de <a href="{R}monaco/">Monaco</a>, le <a href="{R}port-hercule/">port Hercule</a> et son village de Noël, et, s’il pleut, <a href="../que-faire-a-monaco-quand-il-pleut/">que faire à Monaco quand il pleut</a>.</p>'
 f'<p class="maj">Horaires et prix relevés le 7{N}décembre 2026 (SNCF Connect, fiches horaires ZOU{N}! de la Région Sud, Monaco Tribune pour le prix du bus 600){N}; ils peuvent changer, vérifiez avant de partir.</p>')
    return (
 '<p>Between Nice and Monaco, the <strong>train</strong> is the fastest: about 25 minutes to Monaco-Monte-Carlo station, with more than fifty trains a day. The cheaper <strong>bus 600</strong> follows the seafront and stops in the heart of Monaco. <strong>Bus 602</strong> goes via the hilltop village of Èze. Here is how to choose.</p>'
 '\n<h2>The options at a glance</h2>'
 '<table class="tbl"><thead><tr><th>Transport</th><th>From Nice</th><th>Time</th><th>Fare</th></tr></thead><tbody>'
 '<tr><td>TER train</td><td>Nice-Ville station</td><td>about 25 min</td><td>from €7 one way</td></tr>'
 '<tr><td>ZOU! bus 600 (seafront)</td><td>Square Normandie-Niemen, near the port</td><td>longer, depends on traffic</td><td>€2.10 contactless, €2.50 cash</td></tr>'
 '<tr><td>ZOU! bus 602 (via Èze village)</td><td>Nice Vauban</td><td>depends on traffic</td><td>ZOU! ticket</td></tr></tbody></table>'
 '\n<h2>The train, the fastest option</h2><ul>'
 '<li><strong>Frequency</strong>: around fifty trains a day from Nice-Ville, the first at about 5:53 am and the last at about 9:36 pm.</li>'
 '<li><strong>Journey time</strong>: 25 minutes on average, 22 for the fastest. The line hugs the coast and calls at Villefranche-sur-Mer, Beaulieu-sur-Mer and Èze (by the sea) on the way.</li>'
 '<li><strong>Arrival</strong>: Monaco-Monte-Carlo station is underground, in the centre of the Principality. From there, the Rock, Port Hercule and the casino are within walking distance.</li>'
 '<li><strong>In the evening</strong>: the last train leaves Nice at about 9:36 pm. After that, there is the 601 night bus (see below).</li></ul>'
 f'\n<h2>Bus 600, the cheapest option</h2><p>ZOU! bus 600 leaves from Square Normandie-Niemen, near the port of Nice, and follows the Lower Corniche: Villefranche-sur-Mer, Beaulieu-sur-Mer, Èze-bord-de-mer and Cap-d’Ail, then crosses Monaco (Sainte-Dévote, Casino, tourist office, Place des Moulins) before carrying on to Menton. A bus runs every 10 to 15 minutes on weekdays, every 20 minutes at weekends and on public holidays. The easiest way to pay is on board with a contactless bank card: €2.10, against €2.50 in cash to the driver. Children under 4 travel free. It is slower than the train, but the sea views are superb.</p>'
 f'\n<h2>Bus 602, via the village of Èze</h2><p>To go up to the <a href="{R}eze/">hilltop village of Èze</a>, take bus 602 from Nice Vauban: it runs via Villefranche and the Col de Villefranche, stops at Èze Village, then heads down to Cap-d’Ail and Monaco’s tourist office. According to the June 2026 timetable, it only runs on Sundays in summer: in winter, check before you go.</p>'
 '\n<h2>Late at night: the 601 night bus</h2><p>The 601 night bus links Nice, Monaco and Menton: outside summer, it runs on Thursdays, Fridays, Saturdays and the evenings before public holidays. Nice city network tickets (Lignes d’Azur) are not accepted.</p>'
 '\n<h2>Several days on the Riviera?</h2><p>The Pass Sud Azur Explore covers trains, coaches and trams in the Alpes-Maritimes and Monaco, from €35 for three days. It pays off if you combine Monaco, Menton and Èze. Arriving by plane? See <a href="../nice-airport-to-monaco-antibes-cannes/">how to get from Nice airport to Monaco</a> (bus 80 express).</p>'
 f'\n<h2>Once in Monaco</h2><p>See our guides to <a href="{R}monaco/">Monaco</a> and <a href="{R}port-hercule/">Port Hercule</a> with its Christmas village, and, if it rains, <a href="../monaco-rainy-day/">things to do in Monaco when it rains</a>.</p>'
 '<p class="maj">Times and fares checked on 7 December 2026 (SNCF Connect, Région Sud ZOU! timetables, Monaco Tribune for the bus 600 fare); they may change, check before you go.</p>')
def bx(l):
    A='../../aquitaine/'
    if l=='fr': return (
 f'<p>Depuis le 6{N}décembre 2025, c’est la <strong>ligne F du tram</strong> qui relie l’aéroport de Bordeaux-Mérignac au centre-ville{N}: environ 35 minutes jusqu’à l’arrêt Hôtel de Ville, 45 jusqu’à la gare Saint-Jean, pour 1,90{N}€. La ligne A, qui desservait l’aéroport auparavant, n’y va plus. Pour la gare, une navette directe met une trentaine de minutes.</p>'
 f'\n<h2>Les solutions en un coup d’œil</h2>'
 f'<table class="tbl"><thead><tr><th>Transport</th><th>Jusqu’à</th><th>Durée</th><th>Prix</th></tr></thead><tbody>'
 f'<tr><td>Tram F</td><td>Hôtel de Ville (centre), puis gare Saint-Jean</td><td>environ 35{N}min jusqu’au centre, 45{N}min jusqu’à la gare</td><td>1,90{N}€ le voyage, 15,70{N}€ les dix</td></tr>'
 f'<tr><td>Navette 30’Direct</td><td>gare Saint-Jean</td><td>environ 30{N}min</td><td>sur le site de la navette (−10{N}% sur l’aller-retour)</td></tr></tbody></table>'
 f'\n<h2>Le tram F, le moins cher</h2><ul>'
 f'<li><strong>Où le prendre</strong>{N}: l’arrêt est devant le Parking Express, près du hall B.</li>'
 f'<li><strong>Fréquence</strong>{N}: un tram toutes les 10 minutes en semaine et le samedi, toutes les 15 minutes le dimanche.</li>'
 f'<li><strong>Horaires</strong>{N}: premier départ vers 5{N}h en semaine, dernier vers minuit, et jusqu’à 1{N}h du matin le jeudi, le vendredi et le samedi.</li>'
 f'<li><strong>Le ticket</strong>{N}: 1,90{N}€ le voyage ou 15,70{N}€ le carnet de dix, en vente au Relay de l’aéroport, aux distributeurs (à l’arrêt de tram et près de l’arrêt de bus du hall B) et dans l’application TBM.</li>'
 f'<li><strong>Correspondances</strong>{N}: avec les autres lignes de tram (A, B, C, D et E) pour rejoindre tous les quartiers.</li></ul>'
 f'\n<h2>La navette 30’Direct, pour la gare</h2><p>Si vous avez un train à prendre, la navette 30’Direct relie l’aéroport (hall B, près de la porte 7) au parvis de la gare Saint-Jean (hall 2, sortie centre-ville) en une trentaine de minutes, tous les jours, jours fériés compris. Le billet s’achète en ligne{N}; l’aller-retour bénéficie de 10{N}% de réduction et les enfants de moins de 5 ans voyagent gratuitement.</p>'
 f'\n<h2>Une fois à Bordeaux</h2><p>Depuis l’arrêt Hôtel de Ville, la cathédrale Saint-André est juste à côté et la place de la Bourse à quelques minutes à pied. Voir notre guide de <a href="{A}bordeaux/">Bordeaux</a>, et pour une journée grise, <a href="../que-faire-a-bordeaux-quand-il-pleut/">que faire à Bordeaux quand il pleut</a>. Les vignobles de <a href="{A}saint-emilion/">Saint-Émilion</a> sont à moins d’une heure.</p>'
 f'<p class="maj">Horaires et prix relevés le 7{N}décembre 2026 (aéroport de Bordeaux, Ville de Bordeaux){N}; ils peuvent changer, vérifiez avant de partir.</p>')
    return (
 '<p>Since 6 December 2025, <strong>tram line F</strong> has linked Bordeaux-Mérignac airport with the city centre: about 35 minutes to the Hôtel de Ville stop, 45 to Saint-Jean station, for €1.90. Line A, which used to serve the airport, no longer goes there. For the station, a direct shuttle takes about thirty minutes.</p>'
 '\n<h2>The options at a glance</h2>'
 '<table class="tbl"><thead><tr><th>Transport</th><th>To</th><th>Time</th><th>Fare</th></tr></thead><tbody>'
 '<tr><td>Tram F</td><td>Hôtel de Ville (centre), then Saint-Jean station</td><td>about 35 min to the centre, 45 min to the station</td><td>€1.90 per journey, €15.70 for ten</td></tr>'
 '<tr><td>30’Direct shuttle</td><td>Saint-Jean station</td><td>about 30 min</td><td>on the shuttle’s website (10% off returns)</td></tr></tbody></table>'
 '\n<h2>Tram F, the cheapest option</h2><ul>'
 '<li><strong>Where to catch it</strong>: the stop is in front of the Parking Express, near Hall B.</li>'
 '<li><strong>Frequency</strong>: a tram every 10 minutes on weekdays and Saturdays, every 15 minutes on Sundays.</li>'
 '<li><strong>Hours</strong>: first departure at about 5 am on weekdays, last at about midnight, and up to 1 am on Thursdays, Fridays and Saturdays.</li>'
 '<li><strong>Tickets</strong>: €1.90 per journey or €15.70 for a book of ten, sold at the airport Relay shop, at ticket machines (at the tram stop and near the Hall B bus stop) and in the TBM app.</li>'
 '<li><strong>Connections</strong>: with the other tram lines (A, B, C, D and E) to reach every part of the city.</li></ul>'
 '\n<h2>The 30’Direct shuttle, for the station</h2><p>If you have a train to catch, the 30’Direct shuttle links the airport (Hall B, near gate 7) with the forecourt of Saint-Jean station (Hall 2, city-centre exit) in about thirty minutes, every day, public holidays included. Tickets are sold online; returns are 10% cheaper and children under 5 travel free.</p>'
 f'\n<h2>Once in Bordeaux</h2><p>From the Hôtel de Ville stop, Saint-André Cathedral is right next door and Place de la Bourse a few minutes’ walk away. See our guide to <a href="{A}bordeaux/">Bordeaux</a>, and for a grey day, <a href="../bordeaux-rainy-day/">things to do in Bordeaux when it rains</a>. The vineyards of <a href="{A}saint-emilion/">Saint-Émilion</a> are less than an hour away.</p>'
 '<p class="maj">Times and fares checked on 7 December 2026 (Bordeaux airport, City of Bordeaux); they may change, check before you go.</p>')
PN=dict(photo='monaco', og='monaco', date='2026-12-07',
 acts=[({'fr':'cote-d-azur/monte-carlo','en':'french-riviera/monte-carlo'},0),({'fr':'cote-d-azur/nice','en':'french-riviera/nice'},0)],
 fr=dict(path='idees/nice-monaco-train-bus', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De Nice à Monaco',
  title='Nice - Monaco en train ou en bus : durée et prix',
  desc='De Nice à Monaco : train en 25 min environ (dès 7 €, 55 trains par jour), bus 600 par le bord de mer à 2,10 €, bus 602 par Èze village, bus de nuit 601.',
  h1='Comment aller de Nice à Monaco en train ou en bus',
  lead='Train, bus du bord de mer, bus par Èze ou bus de nuit : les façons d’aller de Nice à Monaco, avec la durée, le prix et les horaires.',
  body=nm('fr'), book_lead='Une fois à Monaco, les visites à réserver.',
  faq=[('Comment aller de Nice à Monaco'+N+'?','Le plus rapide est le train TER depuis la gare Nice-Ville : environ 25 minutes jusqu’à la gare de Monaco-Monte-Carlo, une cinquantaine de trains par jour. Le bus 600, depuis le square Normandie-Niemen, est moins cher mais plus long.'),
       ('Combien coûte le train de Nice à Monaco'+N+'?','À partir de 7 € l’aller en seconde classe, selon SNCF Connect.'),
       ('Combien coûte le bus de Nice à Monaco'+N+'?','Le bus 600 coûte 2,10 € en payant à bord par carte bancaire sans contact, 2,50 € en espèces. Gratuit pour les moins de 4 ans.'),
       ('Quel est le dernier train de Nice pour Monaco'+N+'?','Vers 21 h 36 depuis Nice-Ville. Ensuite, le bus de nuit 601 circule hors été le jeudi, le vendredi, le samedi et les veilles de jours fériés.'),
       ('Quel bus pour aller à Èze village depuis Nice'+N+'?','Le bus 602, depuis Nice Vauban, qui continue ensuite jusqu’à Monaco. Le dimanche, il ne circule qu’en été.')],
  cards_t='Nos guides de la Côte d’Azur', cards=[dict(href='cote-d-azur/monaco/',photo='monaco',name='Monaco',txt='Le Rocher, le palais et Monte-Carlo.'),dict(href='cote-d-azur/eze/',photo='eze',name='Èze',txt='Le village perché, sur la ligne 602.'),dict(href='cote-d-azur/port-hercule/',photo='port-hercule',name='Le port Hercule',txt='Le village de Noël de Monaco.')]),
 en=dict(path='ideas/nice-to-monaco-train-bus', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Nice to Monaco',
  title='Nice to Monaco by Train or Bus: Time and Fares',
  desc='From Nice to Monaco: train in about 25 min (from €7, 55 trains a day), seafront bus 600 for €2.10, bus 602 via Èze village, 601 night bus.',
  h1='How to get from Nice to Monaco by train or bus',
  lead='Train, seafront bus, bus via Èze or night bus: the ways to get from Nice to Monaco, with journey time, fare and timetable.',
  body=nm('en'), book_lead='Once in Monaco, tours to book.',
  faq=[('How do I get from Nice to Monaco?','The fastest way is the TER train from Nice-Ville station: about 25 minutes to Monaco-Monte-Carlo station, around fifty trains a day. Bus 600, from Square Normandie-Niemen, is cheaper but slower.'),
       ('How much is the train from Nice to Monaco?','From €7 one way in second class, according to SNCF Connect.'),
       ('How much is the bus from Nice to Monaco?','Bus 600 costs €2.10 if you pay on board with a contactless bank card, €2.50 in cash. Free for under-4s.'),
       ('What time is the last train from Nice to Monaco?','At about 9:36 pm from Nice-Ville. After that, the 601 night bus runs outside summer on Thursdays, Fridays, Saturdays and the evenings before public holidays.'),
       ('Which bus goes to Èze village from Nice?','Bus 602, from Nice Vauban, which then carries on to Monaco. On Sundays it only runs in summer.')],
  cards_t='Our French Riviera guides', cards=[dict(href='french-riviera/monaco/',photo='monaco',name='Monaco',txt='The Rock, the palace and Monte-Carlo.'),dict(href='french-riviera/eze/',photo='eze',name='Èze',txt='The hilltop village, on line 602.'),dict(href='french-riviera/port-hercule/',photo='port-hercule',name='Port Hercule',txt='Monaco’s Christmas village.')]))
PB=dict(photo='bordeaux', og='bordeaux', date='2026-12-07', acts=[],
 fr=dict(path='idees/aeroport-de-bordeaux-centre-ville', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De l’aéroport de Bordeaux au centre',
  title='Aéroport de Bordeaux - centre-ville : tram F et navette',
  desc='De l’aéroport de Mérignac au centre de Bordeaux : tram F depuis décembre 2025, 35 min jusqu’à Hôtel de Ville pour 1,90 €, navette 30’Direct pour la gare.',
  h1='Comment aller de l’aéroport de Bordeaux au centre-ville',
  lead='Tram F ou navette 30’Direct : comment rejoindre le centre de Bordeaux et la gare Saint-Jean depuis l’aéroport de Mérignac, avec la durée, le prix et les horaires.',
  body=bx('fr'), book_lead='Une fois à Bordeaux, les visites à réserver.',
  faq=[('Comment aller de l’aéroport de Bordeaux au centre-ville'+N+'?','Avec la ligne F du tram, depuis l’arrêt situé devant le Parking Express, près du hall B : environ 35 minutes jusqu’à l’arrêt Hôtel de Ville, pour 1,90 €.'),
       ('Le tram A va-t-il encore à l’aéroport de Bordeaux'+N+'?','Non. Depuis le 6 décembre 2025, c’est la ligne F qui dessert l’aéroport, jusqu’à la gare Saint-Jean et la gare de Bègles.'),
       ('Comment aller de l’aéroport de Bordeaux à la gare Saint-Jean'+N+'?','Avec le tram F, direct en 45 minutes environ, ou avec la navette 30’Direct, en une trentaine de minutes, du hall B au parvis de la gare.'),
       ('Combien coûte le tram depuis l’aéroport de Bordeaux'+N+'?','1,90 € le voyage, ou 15,70 € le carnet de dix voyages.'),
       ('Quels sont les horaires du tram F à l’aéroport'+N+'?','Premier départ vers 5 h en semaine, dernier vers minuit (1 h le jeudi, le vendredi et le samedi), un tram toutes les 10 minutes, toutes les 15 minutes le dimanche.')],
  cards_t='Nos guides de Gironde', cards=[dict(href='aquitaine/bordeaux/',photo='bordeaux',name='Bordeaux',txt='La place de la Bourse et la Cité du Vin.'),dict(href='aquitaine/saint-emilion/',photo='saint-emilion',name='Saint-Émilion',txt='Le village des grands vins.'),dict(href='aquitaine/dune-du-pilat/',photo='dune-du-pilat',name='La dune du Pilat',txt='La plus haute dune d’Europe.')]),
 en=dict(path='ideas/bordeaux-airport-to-city-centre', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Bordeaux airport to the centre',
  title='Bordeaux Airport to City Centre: Tram F and Shuttle',
  desc='From Mérignac airport to central Bordeaux: tram F since December 2025, 35 min to Hôtel de Ville for €1.90, or the 30’Direct shuttle to the station.',
  h1='How to get from Bordeaux airport to the city centre',
  lead='Tram F or the 30’Direct shuttle: how to reach central Bordeaux and Saint-Jean station from Mérignac airport, with journey time, fare and hours.',
  body=bx('en'), book_lead='Once in Bordeaux, tours to book.',
  faq=[('How do I get from Bordeaux airport to the city centre?','Take tram line F, from the stop in front of the Parking Express, near Hall B: about 35 minutes to the Hôtel de Ville stop, for €1.90.'),
       ('Does tram A still go to Bordeaux airport?','No. Since 6 December 2025, line F serves the airport, running to Saint-Jean station and Bègles station.'),
       ('How do I get from Bordeaux airport to Saint-Jean station?','By tram F, direct in about 45 minutes, or by the 30’Direct shuttle, in about thirty minutes, from Hall B to the station forecourt.'),
       ('How much is the tram from Bordeaux airport?','€1.90 per journey, or €15.70 for a book of ten.'),
       ('What are tram F hours at the airport?','First departure at about 5 am on weekdays, last at about midnight (1 am on Thursdays, Fridays and Saturdays), a tram every 10 minutes, every 15 minutes on Sundays.')],
  cards_t='Our Gironde guides', cards=[dict(href='aquitaine/bordeaux/',photo='bordeaux',name='Bordeaux',txt='Place de la Bourse and the Cité du Vin.'),dict(href='aquitaine/saint-emilion/',photo='saint-emilion',name='Saint-Émilion',txt='The village of great wines.'),dict(href='aquitaine/dune-du-pilat/',photo='dune-du-pilat',name='The Dune du Pilat',txt='Europe’s highest dune.')]))
for P in (PN,PB):
    for l in ('fr','en'):
        assert len(P[l]['title'])<=58,(l,P[l]['title'],len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,P[l]['desc'],len(P[l]['desc']))
# cartes d'activités Bordeaux : reprises des liens déjà présents sur aquitaine/bordeaux (fonction bdx_acts de pluie_sudouest.py)
src=open('/tmp/g/pluie_sudouest.py').read(); src=src[src.index('SVG='):src.index('NOTE_FR=')]; ns={'re':re}; exec(src,ns)
for P in (PN,PB):
    for l in ('fr','en'):
        out=build(P,l); print(out)
        if P is PB:
            s=open(out).read(); assert '<ul class="acts"></ul>' in s
            a=ns['bdx_acts'](l).replace('idees-que-faire-a-bordeaux-quand-il-pleut','idees-aeroport-de-bordeaux-centre-ville').replace('ideas-bordeaux-rainy-day','ideas-bordeaux-airport-to-city-centre')
            s=s.replace('<ul class="acts"></ul>','<ul class="acts">'+a+'</ul>',1); open(out,'w').write(s)
