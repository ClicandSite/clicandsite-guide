# « Que faire à Bordeaux le dimanche » et « De Nice à Cannes en train » FR+EN (08/12/2026, passage de 7 h 47).
# Sources relevées le 8/12/2026 :
#  bordeaux.fr « Les marchés de Bordeaux » (màj 25/11/2026) : marchés du dimanche 7 h-14 h — marché des Quais (quai des Chartrons), Marie-Brizard, Pey-Berland (aussi mercredi),
#   Pouyanne ; halle des Capucins dim. 6 h-14 h ; brocante du dimanche place Canteloup.
#  Repris de la page pluie Bordeaux (relevé 6/12/2026, bordeaux.fr) : musée d'Aquitaine et CAPC mar.-dim. 11-18 h, fermés lundi et jours fériés ; MusBA 11-18 h sauf mardi ;
#   7 €/4 € ; musées municipaux gratuits le 1er dimanche (3/01/2027). Cité du Vin (page aquitaine/bordeaux, relevé nov. 2026) : tous les jours 10-18 h jusqu'au 3/01/2027,
#   19 h le samedi, 16 h le 24/12, fermée le 25/12 ; tram B.
#  sncf-connect.com Nice → Cannes (fiche du 8/12/2026) : 86 trajets/jour, moyenne 37 min, plus rapide 27 min, 1er départ 5 h 33, dernier 22 h 42 (arrivée 23 h 21),
#   dès 10 € (ZOU!), TER + OUIGO + TGV INOUI (ceux-ci ne s'arrêtent qu'à Antibes) ; arrêts TER : Nice Saint-Augustin, Saint-Laurent-du-Var, Cros-de-Cagnes, Cagnes-sur-Mer,
#   Villeneuve-Loubet-Plage, Biot, Antibes, Juan-les-Pins, Golfe-Juan-Vallauris ; ~31 km ; gare de Cannes à quelques centaines de mètres de la Croisette, Palm Bus et ZOU! ;
#   billets TER remboursables jusqu'à la veille. Bus 81 aéroport → Cannes : page aeroport-de-nice du guide.
import sys; sys.path.insert(0,'/tmp/g')
from winter_gen import build
N=' '
def bx(l):
    A='../../aquitaine/'
    if l=='fr':
        return (
 f'<p>Le dimanche à Bordeaux, c’est d’abord le marché{N}: les quais des Chartrons, la halle des Capucins et la place Pey-Berland s’animent dès 7{N}h. L’après-midi, les musées de la Ville et la Cité du Vin sont ouverts, et les quais se parcourent à pied jusqu’au miroir d’eau.</p>'
 f'\n<h2>Le matin{N}: les marchés</h2><ul>'
 f'<li><strong>Le marché des Quais</strong>, quai des Chartrons, au bord de la Garonne{N}: le dimanche de 7{N}h à 14{N}h. Le plus agréable pour un premier dimanche à Bordeaux.</li>'
 f'<li><strong>La halle des Capucins</strong>, place des Capucins (quartier Saint-Michel){N}: le «{N}ventre de Bordeaux{N}», ouverte le dimanche de 6{N}h à 14{N}h, avec ses comptoirs où l’on mange des huîtres ou un plat du jour au milieu des étals.</li>'
 f'<li><strong>Le marché Pey-Berland</strong>, au pied de la cathédrale, le dimanche (et le mercredi) de 7{N}h à 14{N}h.</li>'
 f'<li><strong>La brocante du dimanche</strong>, place Canteloup, devant la basilique Saint-Michel.</li></ul>'
 f'\n<h2>L’après-midi{N}: musées et Cité du Vin</h2><ul>'
 f'<li><strong>La Cité du Vin</strong>, au bord de la Garonne (tram B){N}: jusqu’au 3{N}janvier 2027, ouverte tous les jours de 10{N}h à 18{N}h, avec un verre au belvédère compris dans le billet. Voir notre <a href="{A}bordeaux/">guide de Bordeaux</a>.</li>'
 f'<li><strong>Le musée d’Aquitaine</strong> (20 cours Pasteur) et le <strong>CAPC</strong> (7 rue Ferrère, aux Chartrons){N}: du mardi au dimanche, 11{N}h-18{N}h. Ils ferment le lundi{N}: le dimanche est donc le bon jour.</li>'
 f'<li><strong>Le musée des Beaux-Arts</strong> (20 cours d’Albret){N}: ouvert le dimanche, 11{N}h-18{N}h (fermé le mardi).</li>'
 f'<li><strong>Les quais et le miroir d’eau</strong>, place de la Bourse{N}: accès libre, à voir à la tombée de la nuit, quand la façade s’illumine.</li></ul>'
 f'<p>Les musées de la Ville coûtent 7{N}€ (4{N}€ en tarif réduit), 9{N}€ avec une exposition temporaire.</p>'
 f'\n<h2>Le premier dimanche du mois{N}: musées gratuits</h2><p>Le premier dimanche du mois, les musées de la Ville de Bordeaux (Aquitaine, CAPC, Beaux-Arts) sont gratuits, expositions comprises. Le prochain{N}: le 3{N}janvier 2027. Comptez plus de monde que d’habitude.</p>'
 f'\n<h2>Bon à savoir</h2><ul>'
 f'<li><strong>Le lundi</strong>, le musée d’Aquitaine et le CAPC sont fermés{N}; le mardi, c’est le musée des Beaux-Arts.</li>'
 f'<li><strong>Pendant les fêtes</strong>, les musées de la Ville sont fermés les jours fériés (25{N}décembre et 1er{N}janvier){N}; la Cité du Vin ferme à 16{N}h le 24{N}décembre et reste fermée le 25.</li>'
 f'<li><strong>S’il pleut</strong>, voir <a href="../que-faire-a-bordeaux-quand-il-pleut/">que faire à Bordeaux quand il pleut</a>. Vous arrivez en avion{N}? Voir <a href="../aeroport-de-bordeaux-centre-ville/">de l’aéroport au centre-ville</a> (le tram F circule aussi le dimanche).</li></ul>'
 f'<p class="maj">Horaires relevés en novembre et décembre 2026 auprès de la Ville de Bordeaux et de la Cité du Vin{N}; ils peuvent changer, vérifiez avant de partir.</p>')
    return (
 '<p>Sunday in Bordeaux starts at the market: the Chartrons quays, the Capucins market hall and Place Pey-Berland come alive from 7 am. In the afternoon, the city museums and the Cité du Vin are open, and you can walk along the riverside to the water mirror.</p>'
 '\n<h2>Morning: the markets</h2><ul>'
 '<li><strong>The Marché des Quais</strong>, Quai des Chartrons, on the Garonne: Sundays from 7 am to 2 pm. The nicest one for a first Sunday in Bordeaux.</li>'
 '<li><strong>The Capucins market hall</strong>, Place des Capucins (Saint-Michel district): “the belly of Bordeaux”, open on Sundays from 6 am to 2 pm, with counters where you can eat oysters or a dish of the day among the stalls.</li>'
 '<li><strong>The Pey-Berland market</strong>, at the foot of the cathedral, on Sundays (and Wednesdays) from 7 am to 2 pm.</li>'
 '<li><strong>The Sunday flea market</strong>, Place Canteloup, in front of the Basilica of Saint-Michel.</li></ul>'
 '\n<h2>Afternoon: museums and the Cité du Vin</h2><ul>'
 f'<li><strong>The Cité du Vin</strong>, on the Garonne (tram B): until 3 January 2027, open every day from 10 am to 6 pm, with a glass at the belvedere included in the ticket. See our <a href="{A}bordeaux/">Bordeaux guide</a>.</li>'
 '<li><strong>The Musée d’Aquitaine</strong> (20 Cours Pasteur) and the <strong>CAPC</strong> (7 Rue Ferrère, in the Chartrons): Tuesday to Sunday, 11 am to 6 pm. They close on Mondays, so Sunday is the right day.</li>'
 '<li><strong>The Fine Arts Museum</strong> (20 Cours d’Albret): open on Sundays, 11 am to 6 pm (closed on Tuesdays).</li>'
 '<li><strong>The riverside and the water mirror</strong>, Place de la Bourse: free, best at nightfall when the façade lights up.</li></ul>'
 '<p>The city museums cost €7 (€4 reduced), €9 with a temporary exhibition.</p>'
 '\n<h2>First Sunday of the month: free museums</h2><p>On the first Sunday of the month, the City of Bordeaux museums (Aquitaine, CAPC, Fine Arts) are free, exhibitions included. The next one: 3 January 2027. Expect more people than usual.</p>'
 '\n<h2>Good to know</h2><ul>'
 '<li><strong>On Mondays</strong>, the Musée d’Aquitaine and the CAPC are closed; on Tuesdays, the Fine Arts Museum.</li>'
 '<li><strong>Over the holidays</strong>, the city museums are closed on public holidays (25 December and 1 January); the Cité du Vin closes at 4 pm on 24 December and stays closed on the 25th.</li>'
 '<li><strong>If it rains</strong>, see <a href="../bordeaux-rainy-day/">things to do in Bordeaux when it rains</a>. Flying in? See <a href="../bordeaux-airport-to-city-centre/">from the airport to the city centre</a> (tram F also runs on Sundays).</li></ul>'
 '<p class="maj">Opening hours checked in November and December 2026 with the City of Bordeaux and the Cité du Vin; they may change, check before you go.</p>')
def nc(l):
    if l=='fr':
        C='../../cote-d-azur/'
        return (
 f'<p>Entre Nice et Cannes, le train est la solution la plus simple{N}: 86 trajets par jour, une demi-heure à quarante minutes de trajet, et une arrivée à quelques centaines de mètres de la <a href="{C}la-croisette/">Croisette</a>. Voici les horaires, les prix et les arrêts en chemin.</p>'
 f'\n<h2>Le train, en un coup d’œil</h2><table class="tbl"><thead><tr><th>Depuis Nice-Ville</th><th></th></tr></thead><tbody>'
 f'<tr><td>Durée</td><td>37 minutes en moyenne, 27 minutes pour les plus rapides</td></tr>'
 f'<tr><td>Fréquence</td><td>86 trajets par jour</td></tr>'
 f'<tr><td>Premier départ</td><td>5{N}h{N}33</td></tr>'
 f'<tr><td>Dernier départ</td><td>22{N}h{N}42 (arrivée à Cannes à 23{N}h{N}21)</td></tr>'
 f'<tr><td>Prix</td><td>à partir de 10{N}€ l’aller en 2de classe</td></tr></tbody></table>'
 f'\n<h2>TER, TGV ou OUIGO{N}?</h2><ul>'
 f'<li><strong>Le TER (ZOU{N}!)</strong> fait la majorité des trajets. Selon les trains, il s’arrête à Nice Saint-Augustin (près de l’aéroport), Saint-Laurent-du-Var, Cros-de-Cagnes, Cagnes-sur-Mer, Villeneuve-Loubet-Plage, Biot, <a href="{C}antibes/">Antibes</a>, <a href="{C}juan-les-pins/">Juan-les-Pins</a> et Golfe-Juan-Vallauris. Les plus rapides mettent moins d’une demi-heure, les omnibus jusqu’à 43 minutes.</li>'
 f'<li><strong>Les TGV INOUI et OUIGO</strong> qui longent la côte s’arrêtent seulement à Antibes{N}: un peu plus rapides, mais il faut un billet réservé pour ce train précis.</li></ul>'
 f'<p>Les billets TER sont remboursables jusqu’à la veille du départ. Les vélos voyagent gratuitement dans les TER. Achetez le billet sur SNCF Connect, sur l’appli ou au distributeur de la gare.</p>'
 f'\n<h2>En arrivant à Cannes</h2><p>La gare de Cannes est en plein centre, à quelques centaines de mètres de la Croisette. Le <a href="{C}marche-forville/">marché Forville</a> et le <a href="{C}le-suquet/">Suquet</a> se rejoignent à pied{N}; les bus urbains Palm Bus et les cars ZOU{N}! partent devant la gare. Pour les <a href="{C}iles-de-lerins/">îles de Lérins</a>, les bateaux partent du quai Laubeuf, sur le port, à dix minutes à pied.</p>'
 f'\n<h2>Depuis l’aéroport de Nice</h2><p>Si vous sortez de l’avion, pas besoin de passer par la gare de Nice-Ville{N}: le bus ZOU{N}! 81 part du terminal 2 (quai 2) pour la gare de Cannes. Voir <a href="../aeroport-de-nice-monaco-antibes-cannes/">comment aller de l’aéroport de Nice à Cannes, Antibes ou Monaco</a>. La gare de Nice Saint-Augustin, desservie par les TER, est aussi proche de l’aéroport.</p>'
 f'\n<h2>Bon à savoir</h2><ul>'
 f'<li><strong>Le soir</strong>, le dernier train quitte Nice à 22{N}h{N}42{N}: pour le retour depuis Cannes, vérifiez l’horaire du dernier train sur SNCF Connect avant de dîner.</li>'
 f'<li><strong>Le dimanche à Cannes</strong>, voir <a href="../que-faire-a-cannes-le-dimanche/">que faire à Cannes le dimanche</a>{N}; s’il pleut, <a href="../que-faire-a-cannes-quand-il-pleut/">que faire à Cannes quand il pleut</a>.</li>'
 f'<li><strong>Pour Monaco</strong>, voir <a href="../nice-monaco-train-bus/">comment aller de Nice à Monaco</a>.</li></ul>'
 f'<p class="maj">Horaires et prix relevés le 8{N}décembre 2026 sur SNCF Connect{N}; les horaires changent avec le service d’hiver du 13{N}décembre, vérifiez avant de partir.</p>')
    C='../../french-riviera/'
    return (
 f'<p>Between Nice and Cannes, the train is the easiest option: 86 trips a day, half an hour to forty minutes on board, and you arrive a few hundred metres from <a href="{C}la-croisette/">La Croisette</a>. Here are the times, the fares and the stops on the way.</p>'
 '\n<h2>The train at a glance</h2><table class="tbl"><thead><tr><th>From Nice-Ville</th><th></th></tr></thead><tbody>'
 '<tr><td>Journey time</td><td>37 minutes on average, 27 minutes for the fastest</td></tr>'
 '<tr><td>Frequency</td><td>86 trips a day</td></tr>'
 '<tr><td>First departure</td><td>5.33 am</td></tr>'
 '<tr><td>Last departure</td><td>10.42 pm (arriving in Cannes at 11.21 pm)</td></tr>'
 '<tr><td>Fare</td><td>from €10 one way in 2nd class</td></tr></tbody></table>'
 '\n<h2>TER, TGV or OUIGO?</h2><ul>'
 f'<li><strong>The TER regional train (ZOU!)</strong> runs most trips. Depending on the train, it stops at Nice Saint-Augustin (near the airport), Saint-Laurent-du-Var, Cros-de-Cagnes, Cagnes-sur-Mer, Villeneuve-Loubet-Plage, Biot, <a href="{C}antibes/">Antibes</a>, <a href="{C}juan-les-pins/">Juan-les-Pins</a> and Golfe-Juan-Vallauris. The fastest take under half an hour, stopping trains up to 43 minutes.</li>'
 '<li><strong>TGV INOUI and OUIGO</strong> trains running along the coast only stop at Antibes: a little faster, but you need a ticket booked for that specific train.</li></ul>'
 '<p>TER tickets are refundable until the day before departure. Bikes travel free on TER trains. Buy your ticket on SNCF Connect, in the app or from the machine at the station.</p>'
 f'\n<h2>Arriving in Cannes</h2><p>Cannes station is right in the centre, a few hundred metres from La Croisette. The <a href="{C}marche-forville/">Forville market</a> and <a href="{C}le-suquet/">Le Suquet</a> are within walking distance; Palm Bus city buses and ZOU! coaches leave from outside the station. For the <a href="{C}lerins-islands/">Lérins Islands</a>, boats leave from Quai Laubeuf, at the harbour, a ten-minute walk away.</p>'
 '\n<h2>From Nice airport</h2><p>If you are coming off a plane, there is no need to go via Nice-Ville station: ZOU! bus 81 leaves from Terminal 2 (bay 2) for Cannes station. See <a href="../nice-airport-to-monaco-antibes-cannes/">how to get from Nice airport to Cannes, Antibes or Monaco</a>. Nice Saint-Augustin station, served by TER trains, is also close to the airport.</p>'
 '\n<h2>Good to know</h2><ul>'
 '<li><strong>In the evening</strong>, the last train leaves Nice at 10.42 pm: for the return from Cannes, check the time of the last train on SNCF Connect before dinner.</li>'
 '<li><strong>On a Sunday in Cannes</strong>, see <a href="../cannes-on-a-sunday/">things to do in Cannes on a Sunday</a>; if it rains, <a href="../cannes-rainy-day/">things to do in Cannes when it rains</a>.</li>'
 '<li><strong>For Monaco</strong>, see <a href="../nice-to-monaco-train-bus/">how to get from Nice to Monaco</a>.</li></ul>'
 '<p class="maj">Times and fares checked on 8 December 2026 on SNCF Connect; timetables change with the winter service from 13 December, check before you go.</p>')
PB=dict(photo='bordeaux', og='bordeaux', date='2026-12-08',
 acts=[({'fr':'idees/que-faire-a-bordeaux-quand-il-pleut','en':'ideas/bordeaux-rainy-day'},0),({'fr':'idees/que-faire-a-bordeaux-quand-il-pleut','en':'ideas/bordeaux-rainy-day'},2)],
 fr=dict(path='idees/que-faire-a-bordeaux-le-dimanche', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='Bordeaux le dimanche',
  title='Que faire à Bordeaux le dimanche : marchés et musées',
  desc='Bordeaux le dimanche : marché des Quais aux Chartrons et halle des Capucins le matin, Cité du Vin et musées l’après-midi, gratuits le 1er dimanche du mois.',
  h1='Que faire à Bordeaux le dimanche',
  lead='Les marchés le matin, la Cité du Vin et les musées l’après-midi, le miroir d’eau le soir : un dimanche à Bordeaux, avec les horaires.',
  body=bx('fr'), book_lead='Quelques visites à réserver à Bordeaux.',
  faq=[('Quels marchés sont ouverts le dimanche à Bordeaux'+N+'?','Le marché des Quais (quai des Chartrons) et le marché Pey-Berland, de 7 h à 14 h, et la halle des Capucins, de 6 h à 14 h.'),
       ('Les musées de Bordeaux sont-ils ouverts le dimanche'+N+'?','Oui : le musée d’Aquitaine, le CAPC et le musée des Beaux-Arts ouvrent de 11 h à 18 h, et la Cité du Vin de 10 h à 18 h jusqu’au 3 janvier 2027.'),
       ('Les musées de Bordeaux sont-ils gratuits le premier dimanche du mois'+N+'?','Oui, les musées de la Ville sont gratuits le premier dimanche du mois, expositions comprises. Le prochain : le 3 janvier 2027.'),
       ('Le marché des Capucins est-il ouvert le dimanche'+N+'?','Oui, de 6 h à 14 h.')],
  cards_t='Nos guides de Gironde', cards=[dict(href='aquitaine/bordeaux/',photo='bordeaux',name='Bordeaux',txt='La place de la Bourse et la Cité du Vin.'),dict(href='idees/que-faire-a-bordeaux-quand-il-pleut/',photo='bordeaux',name='Bordeaux sous la pluie',txt='Les musées et leurs jours de fermeture.'),dict(href='aquitaine/saint-emilion/',photo='saint-emilion',name='Saint-Émilion',txt='Le village des grands vins.')]),
 en=dict(path='ideas/bordeaux-on-a-sunday', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Bordeaux on a Sunday',
  title='Things to Do in Bordeaux on a Sunday: Markets, Museums',
  desc='Bordeaux on a Sunday: the Chartrons riverside market and the Capucins hall in the morning, the Cité du Vin and museums, free on the first Sunday of the month.',
  h1='Things to do in Bordeaux on a Sunday',
  lead='Markets in the morning, the Cité du Vin and museums in the afternoon, the water mirror at night: a Sunday in Bordeaux, with opening hours.',
  body=bx('en'), book_lead='A few tours to book in Bordeaux.',
  faq=[('Which markets are open on Sundays in Bordeaux?','The Marché des Quais (Quai des Chartrons) and the Pey-Berland market, 7 am to 2 pm, and the Capucins market hall, 6 am to 2 pm.'),
       ('Are Bordeaux museums open on Sundays?','Yes: the Musée d’Aquitaine, the CAPC and the Fine Arts Museum open 11 am to 6 pm, and the Cité du Vin 10 am to 6 pm until 3 January 2027.'),
       ('Are Bordeaux museums free on the first Sunday of the month?','Yes, the city museums are free on the first Sunday of the month, exhibitions included. The next one: 3 January 2027.'),
       ('Is the Capucins market open on Sundays?','Yes, from 6 am to 2 pm.')],
  cards_t='Our Gironde guides', cards=[dict(href='aquitaine/bordeaux/',photo='bordeaux',name='Bordeaux',txt='Place de la Bourse and the Cité du Vin.'),dict(href='ideas/bordeaux-rainy-day/',photo='bordeaux',name='Bordeaux in the rain',txt='Museums and their closing days.'),dict(href='aquitaine/saint-emilion/',photo='saint-emilion',name='Saint-Émilion',txt='The village of great wines.')]))
PC=dict(photo='cannes', og='cannes', date='2026-12-08',
 acts=[({'fr':'cote-d-azur/cannes','en':'french-riviera/cannes'},0),({'fr':'cote-d-azur/antibes','en':'french-riviera/antibes'},0)],
 fr=dict(path='idees/nice-cannes-train', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De Nice à Cannes en train',
  title='De Nice à Cannes en train : durée, prix, dernier train',
  desc='De Nice à Cannes en train : 86 trajets par jour, 27 à 43 minutes, dès 10 €. Premier départ 5 h 33, dernier 22 h 42. Arrêts à Antibes et Juan-les-Pins.',
  h1='Comment aller de Nice à Cannes en train',
  lead='86 trains par jour, une demi-heure de trajet en moyenne et une gare à deux pas de la Croisette : horaires, prix et arrêts en chemin.',
  body=nc('fr'), book_lead='Une fois à Cannes, quelques sorties à réserver.',
  faq=[('Combien de temps faut-il en train de Nice à Cannes'+N+'?','37 minutes en moyenne, 27 minutes pour les trains les plus rapides.'),
       ('Combien coûte le train de Nice à Cannes'+N+'?','À partir de 10 € l’aller en 2de classe, selon SNCF Connect.'),
       ('À quelle heure part le dernier train de Nice pour Cannes'+N+'?','À 22 h 42, avec une arrivée à Cannes à 23 h 21. Le premier part à 5 h 33.'),
       ('Le train de Nice à Cannes s’arrête-t-il à Antibes'+N+'?','Oui : les TGV et OUIGO de la côte s’arrêtent seulement à Antibes, et les TER y desservent aussi, selon les trains, Juan-les-Pins et Golfe-Juan-Vallauris.')],
  cards_t='Nos guides de la Côte d’Azur', cards=[dict(href='cote-d-azur/cannes/',photo='cannes',name='Cannes',txt='La Croisette, le Suquet et Lérins.'),dict(href='cote-d-azur/antibes/',photo='antibes',name='Antibes',txt='Remparts, Picasso et port Vauban.'),dict(href='cote-d-azur/nice/',photo='nice',name='Nice',txt='Vieux-Nice, Promenade et marchés.')]),
 en=dict(path='ideas/nice-to-cannes-train', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Nice to Cannes by train',
  title='Nice to Cannes by Train: Journey Time, Fare, Last Train',
  desc='Nice to Cannes by train: 86 trips a day, 27 to 43 minutes, from €10. First departure 5.33 am, last 10.42 pm. Stops at Antibes and Juan-les-Pins.',
  h1='How to get from Nice to Cannes by train',
  lead='86 trains a day, half an hour on average and a station a short walk from La Croisette: times, fares and stops on the way.',
  body=nc('en'), book_lead='Once in Cannes, a few trips to book.',
  faq=[('How long is the train from Nice to Cannes?','37 minutes on average, 27 minutes for the fastest trains.'),
       ('How much is the train from Nice to Cannes?','From €10 one way in 2nd class, according to SNCF Connect.'),
       ('What time is the last train from Nice to Cannes?','At 10.42 pm, arriving in Cannes at 11.21 pm. The first leaves at 5.33 am.'),
       ('Does the Nice to Cannes train stop at Antibes?','Yes: the coastal TGV and OUIGO trains stop only at Antibes, and TER trains also serve, depending on the train, Juan-les-Pins and Golfe-Juan-Vallauris.')],
  cards_t='Our French Riviera guides', cards=[dict(href='french-riviera/cannes/',photo='cannes',name='Cannes',txt='La Croisette, Le Suquet and Lérins.'),dict(href='french-riviera/antibes/',photo='antibes',name='Antibes',txt='Ramparts, Picasso and Port Vauban.'),dict(href='french-riviera/nice/',photo='nice',name='Nice',txt='Old Nice, the Promenade and markets.')]))
for P in (PB,PC):
    for l in ('fr','en'):
        assert len(P[l]['title'])<=58,(l,P[l]['title'],len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,P[l]['desc'],len(P[l]['desc']))
for P in (PB,PC):
    for l in ('fr','en'): print(build(P,l))
