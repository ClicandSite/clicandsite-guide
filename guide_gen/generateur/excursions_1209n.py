# « De Paris à Chantilly en train » et « De la gare d'Avignon TGV au centre-ville » FR+EN (09/12/2026, passage de 1 h 47).
# Sources relevées le 9/12/2026 :
#  sncf-connect.com Paris → Chantilly : 37 trajets/j, 29 min en moyenne, 23 min le plus rapide, 6 h 03 → 22 h 28, dès 3 €, Paris-Nord → Chantilly-Gouvieux, TER Hauts-de-France, quelques trajets avec correspondance à Creil.
#  chantilly-senlis-tourisme.com « Festivités de Noël » : château tous les jours pendant les vacances sauf mardi 10-17 h, parc 10-18 h, Grandes Écuries 12-17 h ; fermé le 25/12, ouvert le 1/01 ;
#   fermeture annuelle du 4 au 22 janvier ; spectacle équestre « Le Noël oublié » 28/11-3/01 (14 h 30 les 7, 9, 10, 12-14, 16, 17, 19-24, 26-31/12, 2 et 3/01) ; veillée enchantée 20-23/12 17 h 30-21 h.
#  chantilly-senlis-tourisme.com agenda « Noël enchanté au château » (màj 10/11/2026) : 14/11/2026-3/01/2027 ; billet 1 jour 18 €/14,50 € ; 1 jour + spectacle 32 €/26 €.
#  tarifs.org (màj 13/11/2026, vérifiés 8/12) : gratuit avant 7 ans ; parc seul 9 €/7 €.
#  Page paris/chantilly du guide (relevé nov. 2026) : RER D ~45 min ; gare → château ~25 min à pied ; parking 5 €.
#  sncf-connect.com Avignon TGV → Avignon Centre : 31 trajets/j, ~5-6 min, 6 h 12 → 21 h 43 (horaire du 10/12), dès 4 €, TER direct, billets remboursables jusqu'à la veille ;
#   Avignon Centre → Avignon TGV : 5 h 38 → 20 h 44 ; Avignon TGV à ~6 km du centre ; Avignon Centre desservie par le tram T1 et les bus Orizo. Omio (9/12) : 4 €, trains ZOU!.
#  sncf-connect.com catalogue Orizo : ticket 1,40 € (1 h correspondances), carte 10 voyages 10 €, pass journée 4 € ; navettes gratuites Baladine.
#  Page provence/avignon du guide (relevé 12/11/2026) : palais des Papes 10-17 h jusqu'au 18/12, 10-18 h pendant les vacances de Noël, ~16 €/13 €.
import sys; sys.path.insert(0,'/tmp/g')
from winter_gen import build
N=' '

def chan(l):
    P='../../paris/chantilly/'
    if l=='fr':
        return (
 f'<p>Le <a href="{P}">château de Chantilly</a> est à moins d’une demi-heure de Paris en TER, à partir de 3{N}€. Voici les trains, le chemin de la gare au château et ce qui est ouvert pendant les fêtes, jusqu’à la fermeture annuelle de janvier.</p>'
 f'\n<h2>Le train, en un coup d’œil</h2><table class="tbl"><tbody>'
 f'<tr><td>Départ</td><td>Paris-Gare du Nord (grandes lignes)</td></tr>'
 f'<tr><td>Arrivée</td><td>gare de Chantilly-Gouvieux</td></tr>'
 f'<tr><td>Durée</td><td>29{N}minutes en moyenne, 23 pour les plus rapides{N}; quelques trajets avec changement à Creil</td></tr>'
 f'<tr><td>Fréquence</td><td>37 trains par jour, de 6{N}h{N}03 à 22{N}h{N}28 au départ de Paris</td></tr>'
 f'<tr><td>Prix</td><td>à partir de 3{N}€ l’aller en TER</td></tr></tbody></table>'
 f'<p>Le TER Hauts-de-France est le plus rapide. Le RER{N}D va aussi à Chantilly-Gouvieux, mais il met environ 45{N}minutes. Billets sur SNCF Connect ou aux distributeurs de la gare du Nord.</p>'
 f'\n<h2>De la gare au château</h2><p>Comptez environ <strong>25{N}minutes à pied</strong> à travers la ville, ou un peu plus en longeant l’hippodrome et les Grandes Écuries. Un bus urbain dessert aussi la gare{N}: vérifiez ses horaires sur place, car il ne circule pas à toute heure.</p>'
 f'\n<h2>Ce qui est ouvert pendant les fêtes</h2><ul>'
 f'<li><strong>Château et musée Condé{N}:</strong> 10{N}h-17{N}h, tous les jours sauf le mardi{N}; parc 10{N}h-18{N}h{N}; Grandes Écuries 12{N}h-17{N}h.</li>'
 f'<li><strong>Fermé le 25{N}décembre</strong>, <strong>ouvert le 1er{N}janvier</strong>.</li>'
 f'<li><strong>Noël enchanté{N}:</strong> décors de Noël dans le château jusqu’au 3{N}janvier 2027.</li>'
 f'<li><strong>Spectacle équestre «{N}Le Noël oublié{N}»</strong> aux Grandes Écuries, jusqu’au 3{N}janvier, à 14{N}h{N}30 la plupart des jours de décembre (et à 16{N}h{N}30 certains jours){N}: consultez le calendrier avant de réserver.</li>'
 f'<li><strong>Veillée enchantée</strong> (visite nocturne théâtralisée){N}: du 20 au 23{N}décembre, de 17{N}h{N}30 à 21{N}h.</li>'
 f'<li><strong>Fermeture annuelle du 4 au 22{N}janvier 2027</strong>{N}: ne prévoyez pas Chantilly ces jours-là.</li></ul>'
 f'\n<h2>Les billets</h2><ul>'
 f'<li>Billet 1 jour (château, parc, Grandes Écuries){N}: <strong>18{N}€</strong>, 14,50{N}€ en tarif réduit{N}; gratuit avant 7{N}ans.</li>'
 f'<li>Billet 1 jour + spectacle équestre{N}: <strong>32{N}€</strong>, 26{N}€ en tarif réduit.</li>'
 f'<li>Parc seul{N}: 9{N}€.</li></ul>'
 f'\n<h2>Bon à savoir</h2><ul>'
 f'<li><strong>Jamais le mardi</strong>{N}: le domaine est fermé. Le lundi est en revanche une bonne idée, quand beaucoup de musées parisiens sont fermés.</li>'
 f'<li>En hiver, le château ferme à 17{N}h{N}: partez de Paris le matin pour avoir le temps de voir le musée Condé, les écuries et le parc.</li>'
 f'<li>Les horaires des trains changent avec le <strong>service annuel du 13{N}décembre</strong>{N}: vérifiez votre trajet sur SNCF Connect.</li>'
 f'<li>Le musée Condé, les écuries et nos conseils{N}: voir notre <a href="{P}">guide de Chantilly</a>. Autres sorties en train{N}: <a href="../paris-versailles-train/">Versailles</a> et <a href="../paris-fontainebleau-train/">Fontainebleau</a>.</li></ul>'
 f'<p class="maj">Trajets et tarifs relevés le 9{N}décembre 2026 sur SNCF Connect et auprès de l’office de tourisme Chantilly-Senlis{N}; ils peuvent changer, vérifiez avant de partir.</p>')
    return (
 f'<p>The <a href="{P}">Château de Chantilly</a> is under half an hour from Paris by TER train, from €3. Here are the trains, the walk from the station and what is open over the holidays, until the annual closure in January.</p>'
 '\n<h2>The train at a glance</h2><table class="tbl"><tbody>'
 '<tr><td>From</td><td>Paris-Gare du Nord (main lines)</td></tr>'
 '<tr><td>To</td><td>Chantilly-Gouvieux station</td></tr>'
 '<tr><td>Journey time</td><td>29 minutes on average, 23 for the fastest; a few journeys change at Creil</td></tr>'
 '<tr><td>Frequency</td><td>37 trains a day, from 6.03 am to 10.28 pm from Paris</td></tr>'
 '<tr><td>Fare</td><td>from €3 one way on the TER</td></tr></tbody></table>'
 '<p>The Hauts-de-France TER is the fastest. RER D also runs to Chantilly-Gouvieux, but takes about 45 minutes. Buy tickets on SNCF Connect or from the machines at Gare du Nord.</p>'
 '\n<h2>From the station to the château</h2><p>Allow about a <strong>25-minute walk</strong> through the town, or a little longer past the racecourse and the Great Stables. A town bus also serves the station: check its times locally, as it does not run at all hours.</p>'
 '\n<h2>What is open over the holidays</h2><ul>'
 '<li><strong>Château and Musée Condé:</strong> 10 am-5 pm, daily except Tuesday; park 10 am-6 pm; Great Stables 12-5 pm.</li>'
 '<li><strong>Closed on 25 December</strong>, <strong>open on 1 January</strong>.</li>'
 '<li><strong>Enchanted Christmas:</strong> Christmas decorations in the château until 3 January 2027.</li>'
 '<li><strong>Equestrian show “Le Noël oublié”</strong> at the Great Stables, until 3 January, at 2.30 pm on most days in December (and 4.30 pm on some days): check the calendar before booking.</li>'
 '<li><strong>Enchanted evening</strong> (theatrical night tour): 20 to 23 December, 5.30 pm to 9 pm.</li>'
 '<li><strong>Annual closure from 4 to 22 January 2027</strong>: do not plan Chantilly on those days.</li></ul>'
 '\n<h2>Tickets</h2><ul>'
 '<li>1-day ticket (château, park, Great Stables): <strong>€18</strong>, €14.50 reduced; free under 7.</li>'
 '<li>1-day ticket + equestrian show: <strong>€32</strong>, €26 reduced.</li>'
 '<li>Park only: €9.</li></ul>'
 '\n<h2>Good to know</h2><ul>'
 '<li><strong>Never on a Tuesday</strong>: the estate is closed. Monday, on the other hand, is a good idea, when many Paris museums are closed.</li>'
 '<li>In winter the château closes at 5 pm: leave Paris in the morning to have time for the Musée Condé, the stables and the park.</li>'
 '<li>Train times change with the <strong>annual timetable of 13 December</strong>: check your journey on SNCF Connect.</li>'
 f'<li>The Musée Condé, the stables and our tips: see our <a href="{P}">Chantilly guide</a>. More day trips by train: <a href="../paris-to-versailles-train/">Versailles</a> and <a href="../paris-to-fontainebleau-train/">Fontainebleau</a>.</li></ul>'
 '<p class="maj">Routes and fares checked on 9 December 2026 on SNCF Connect and with the Chantilly-Senlis tourist office; they may change, check before you go.</p>')

def avi(l):
    P='../../provence/avignon/'
    if l=='fr':
        return (
 f'<p>Les TGV s’arrêtent à la gare d’<strong>Avignon TGV</strong>, à environ 6{N}km du centre. Pour rejoindre les remparts et le <a href="{P}">palais des Papes</a>, le plus simple est le petit train TER qui fait la navette en 5{N}minutes jusqu’à la gare d’Avignon Centre. Horaires, prix et autres solutions.</p>'
 f'\n<h2>La navette TER, en un coup d’œil</h2><table class="tbl"><tbody>'
 f'<tr><td>Trajet</td><td>Avignon TGV → Avignon Centre, direct</td></tr>'
 f'<tr><td>Durée</td><td>5 à 6{N}minutes</td></tr>'
 f'<tr><td>Fréquence</td><td>31 trains par jour, en général toutes les 30{N}minutes</td></tr>'
 f'<tr><td>Horaires</td><td>de 6{N}h{N}12 à 21{N}h{N}43 au départ d’Avignon TGV{N}; de 5{N}h{N}38 à 20{N}h{N}44 dans l’autre sens</td></tr>'
 f'<tr><td>Prix</td><td>4{N}€ l’aller</td></tr></tbody></table>'
 f'<p>Le billet (réseau régional ZOU{N}!) s’achète sur SNCF Connect ou aux distributeurs de la gare TGV, <strong>avant de monter</strong>. Il est remboursable jusqu’à la veille.</p>'
 f'\n<h2>À l’arrivée{N}: Avignon Centre</h2><p>La gare d’Avignon Centre est juste au pied des remparts{N}: on entre dans la vieille ville à pied, par la porte de la République, puis la rue de la République mène à la place de l’Horloge et au palais des Papes. Le tram T1 et les bus Orizo partent aussi de la gare.</p>'
 f'\n<h2>Après 21{N}h{N}43, ou avec beaucoup de bagages</h2><ul>'
 f'<li><strong>Bus Orizo{N}:</strong> le réseau du Grand Avignon dessert aussi la gare TGV, plus lentement que le train{N}; ticket 1,40{N}€ (correspondances pendant 1{N}heure), pass journée 4{N}€.</li>'
 f'<li><strong>Taxi ou chauffeur{N}:</strong> la seule solution après le dernier train. Réservez à l’avance si vous arrivez tard.</li>'
 f'<li><strong>Vous repartez en TGV{N}?</strong> Le dernier train vers la gare TGV part d’Avignon Centre à 20{N}h{N}44{N}: pour un TGV plus tardif, prévoyez un taxi.</li></ul>'
 f'\n<h2>Le palais des Papes cet hiver</h2><ul>'
 f'<li>Ouvert tous les jours, de <strong>10{N}h à 17{N}h jusqu’au 18{N}décembre</strong>, puis de <strong>10{N}h à 18{N}h pendant les vacances de Noël</strong>{N}; dernière entrée une heure avant la fermeture.</li>'
 f'<li>Environ 16{N}€ en plein tarif, 13{N}€ en tarif réduit{N}; des billets combinés avec le pont d’Avignon sont proposés.</li></ul>'
 f'\n<h2>Bon à savoir</h2><ul>'
 f'<li>Les horaires des trains changent avec le <strong>service annuel du 13{N}décembre</strong>{N}: vérifiez la navette sur SNCF Connect le jour même.</li>'
 f'<li>Un jour de pluie{N}? Voir <a href="../que-faire-a-avignon-quand-il-pleut/">que faire à Avignon quand il pleut</a>. Le palais, le pont et nos conseils{N}: voir notre <a href="{P}">guide d’Avignon</a>.</li></ul>'
 f'<p class="maj">Horaires et tarifs relevés le 9{N}décembre 2026 sur SNCF Connect (horaire du 10{N}décembre) et sur le catalogue du réseau Orizo{N}; ils peuvent changer, vérifiez avant de partir.</p>')
    return (
 f'<p>TGV trains stop at <strong>Avignon TGV</strong> station, about 6 km from the centre. To reach the ramparts and the <a href="{P}">Palais des Papes</a>, the easiest way is the small TER train that shuttles in 5 minutes to Avignon Centre station. Times, fares and other options.</p>'
 '\n<h2>The TER shuttle at a glance</h2><table class="tbl"><tbody>'
 '<tr><td>Route</td><td>Avignon TGV → Avignon Centre, direct</td></tr>'
 '<tr><td>Journey time</td><td>5 to 6 minutes</td></tr>'
 '<tr><td>Frequency</td><td>31 trains a day, usually every 30 minutes</td></tr>'
 '<tr><td>Times</td><td>6.12 am to 9.43 pm from Avignon TGV; 5.38 am to 8.44 pm the other way</td></tr>'
 '<tr><td>Fare</td><td>€4 one way</td></tr></tbody></table>'
 '<p>Buy the ticket (ZOU! regional network) on SNCF Connect or from the machines at the TGV station, <strong>before boarding</strong>. It is refundable until the day before.</p>'
 '\n<h2>On arrival: Avignon Centre</h2><p>Avignon Centre station sits right below the ramparts: walk into the old town through Porte de la République, then Rue de la République leads to Place de l’Horloge and the Palais des Papes. Tram T1 and Orizo buses also leave from the station.</p>'
 '\n<h2>After 9.43 pm, or with lots of luggage</h2><ul>'
 '<li><strong>Orizo bus:</strong> the Grand Avignon network also serves the TGV station, more slowly than the train; ticket €1.40 (transfers for 1 hour), day pass €4.</li>'
 '<li><strong>Taxi or private driver:</strong> the only option after the last train. Book ahead if you arrive late.</li>'
 '<li><strong>Leaving by TGV?</strong> The last train to the TGV station leaves Avignon Centre at 8.44 pm: for a later TGV, plan a taxi.</li></ul>'
 '\n<h2>The Palais des Papes this winter</h2><ul>'
 '<li>Open daily, <strong>10 am to 5 pm until 18 December</strong>, then <strong>10 am to 6 pm during the Christmas holidays</strong>; last entry one hour before closing.</li>'
 '<li>About €16 full price, €13 reduced; combined tickets with the Pont d’Avignon are available.</li></ul>'
 '\n<h2>Good to know</h2><ul>'
 '<li>Train times change with the <strong>annual timetable of 13 December</strong>: check the shuttle on SNCF Connect on the day.</li>'
 f'<li>A rainy day? See <a href="../avignon-rainy-day/">things to do in Avignon when it rains</a>. The palace, the bridge and our tips: see our <a href="{P}">Avignon guide</a>.</li></ul>'
 '<p class="maj">Times and fares checked on 9 December 2026 on SNCF Connect (timetable for 10 December) and in the Orizo network catalogue; they may change, check before you go.</p>')

PC=dict(photo='chantilly', og='chantilly', date='2026-12-09', acts=[({'fr':'paris/chantilly','en':'paris/chantilly'},0)],
 fr=dict(path='idees/paris-chantilly-train', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De Paris à Chantilly',
  title='De Paris à Chantilly en train : 29 min, dès 3 €',
  desc='De Paris à Chantilly en TER depuis la gare du Nord : 37 trains par jour, moins de 30 minutes, dès 3 €. Accès au château, Noël et fermeture de janvier.',
  h1='Comment aller de Paris à Chantilly en train',
  lead='TER depuis la gare du Nord, chemin de la gare au château, horaires des fêtes (fermé le 25 décembre et le mardi) et fermeture annuelle du 4 au 22 janvier.',
  body=chan('fr'), book_lead='Billets du château et excursions depuis Paris.',
  faq=[('Comment aller de Paris à Chantilly en train'+N+'?','En TER depuis Paris-Gare du Nord jusqu’à Chantilly-Gouvieux : 37 trains par jour, 29 minutes en moyenne, à partir de 3 €. Le RER D y va aussi, en 45 minutes environ.'),
       ('Combien de temps à pied de la gare de Chantilly au château'+N+'?','Environ 25 minutes à travers la ville.'),
       ('Le château de Chantilly est-il ouvert le 25 décembre et le 1er janvier'+N+'?','Il est fermé le 25 décembre et ouvert le 1er janvier 2027, de 10 h à 17 h. Il est aussi fermé tous les mardis.'),
       ('Quand le château de Chantilly est-il fermé en janvier'+N+'?','Fermeture annuelle du 4 au 22 janvier 2027 inclus.'),
       ('Combien coûte l’entrée du château de Chantilly'+N+'?','18 € le billet 1 jour (14,50 € en tarif réduit), gratuit avant 7 ans ; 32 € avec le spectacle équestre.')],
  cards_t='Autour de Chantilly', cards=[dict(href='paris/chantilly/',photo='chantilly',name='Le château de Chantilly',txt='Le musée Condé, les Grandes Écuries et le parc.')]),
 en=dict(path='ideas/paris-to-chantilly-train', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Paris to Chantilly',
  title='Paris to Chantilly by Train: 29 Minutes, from €3',
  desc='Paris to Chantilly by TER train from Gare du Nord: 37 trains a day, under 30 minutes, from €3. Getting to the château, Christmas hours and the January closure.',
  h1='How to get from Paris to Chantilly by train',
  lead='TER from Gare du Nord, the walk from the station to the château, holiday hours (closed on 25 December and Tuesdays) and the annual closure from 4 to 22 January.',
  body=chan('en'), book_lead='Château tickets and day trips from Paris.',
  faq=[('How do I get from Paris to Chantilly by train?','By TER from Paris-Gare du Nord to Chantilly-Gouvieux: 37 trains a day, 29 minutes on average, from €3. RER D also goes there, in about 45 minutes.'),
       ('How long is the walk from Chantilly station to the château?','About 25 minutes through the town.'),
       ('Is the Château de Chantilly open on 25 December and 1 January?','It is closed on 25 December and open on 1 January 2027, 10 am to 5 pm. It is also closed every Tuesday.'),
       ('When is the Château de Chantilly closed in January?','Annual closure from 4 to 22 January 2027 inclusive.'),
       ('How much is the Château de Chantilly entry?','€18 for a 1-day ticket (€14.50 reduced), free under 7; €32 with the equestrian show.')],
  cards_t='Around Chantilly', cards=[dict(href='paris/chantilly/',photo='chantilly',name='Château de Chantilly',txt='The Musée Condé, the Great Stables and the park.')]))
PA=dict(photo='avignon', og='avignon', date='2026-12-09', acts=[({'fr':'provence/avignon','en':'provence/avignon'},0)],
 fr=dict(path='idees/gare-avignon-tgv-centre-ville', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='Gare d’Avignon TGV → centre',
  title='Gare d’Avignon TGV au centre-ville : navette 5 min',
  desc='De la gare d’Avignon TGV au centre : navette TER de 5 minutes, 31 trains par jour de 6 h 12 à 21 h 43, 4 €. Bus à 1,40 € et taxi après le dernier train.',
  h1='Comment aller de la gare d’Avignon TGV au centre-ville',
  lead='La navette TER jusqu’à Avignon Centre (horaires, prix), le bus, le taxi après le dernier train, et les horaires d’hiver du palais des Papes.',
  body=avi('fr'), book_lead='Visites du palais des Papes et excursions depuis Avignon.',
  faq=[('Comment aller de la gare d’Avignon TGV au centre-ville'+N+'?','Par la navette TER directe jusqu’à Avignon Centre : 5 à 6 minutes, en général toutes les 30 minutes, de 6 h 12 à 21 h 43, 4 € l’aller.'),
       ('Combien coûte la navette entre Avignon TGV et Avignon Centre'+N+'?','4 € l’aller, billet à acheter avant de monter sur SNCF Connect ou aux distributeurs.'),
       ('Quelle est la distance entre la gare TGV et le centre d’Avignon'+N+'?','Environ 6 km. La gare d’Avignon Centre est, elle, juste au pied des remparts.'),
       ('Comment rejoindre la gare TGV après 21 h depuis Avignon'+N+'?','Le dernier train d’Avignon Centre vers Avignon TGV part à 20 h 44 : au-delà, il faut un taxi ou un chauffeur réservé.')],
  cards_t='À Avignon', cards=[dict(href='provence/avignon/',photo='avignon',name='Avignon',txt='Le palais des Papes, le pont et les remparts.')]),
 en=dict(path='ideas/avignon-tgv-to-city-centre', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Avignon TGV to the centre',
  title='Avignon TGV Station to the City Centre: 5-Min Train',
  desc='From Avignon TGV station to the centre: 5-minute TER shuttle, 31 trains a day from 6.12 am to 9.43 pm, €4. €1.40 bus, taxis after the last train.',
  h1='How to get from Avignon TGV station to the city centre',
  lead='The TER shuttle to Avignon Centre (times, fares), the bus, taxis after the last train, and the Palais des Papes winter hours.',
  body=avi('en'), book_lead='Palais des Papes tours and day trips from Avignon.',
  faq=[('How do I get from Avignon TGV station to the city centre?','Take the direct TER shuttle to Avignon Centre: 5 to 6 minutes, usually every 30 minutes, from 6.12 am to 9.43 pm, €4 one way.'),
       ('How much is the shuttle between Avignon TGV and Avignon Centre?','€4 one way; buy the ticket before boarding, on SNCF Connect or from the machines.'),
       ('How far is Avignon TGV station from the centre?','About 6 km. Avignon Centre station, on the other hand, is right below the ramparts.'),
       ('How do I get to the TGV station after 9 pm from Avignon?','The last train from Avignon Centre to Avignon TGV leaves at 8.44 pm: after that, you need a taxi or a booked driver.')],
  cards_t='In Avignon', cards=[dict(href='provence/avignon/',photo='avignon',name='Avignon',txt='The Palais des Papes, the bridge and the ramparts.')]))
for P in (PC,PA):
    for l in ('fr','en'):
        print(build(P,l))
