# « Marseille → Aix-en-Provence » et « Nice → Antibes » en train, FR+EN (09/12/2026, passage de 19 h 47).
# Sources relevées le 9/12/2026 :
#  sncf-connect.com Marseille → Aix-en-Provence (horaire du jeudi 10/12/2026) : 37 trains/j, 44 min moy., 39 mini, 5 h 36 → 21 h 53, tous TER,
#   Marseille Saint-Charles → Aix-en-Provence (centre), arrêts selon trains Picon-Busserine, Sainte-Marthe, Saint-Joseph, Saint-Antoine, Septèmes, Simiane, Gardanne ;
#   TER remboursables jusqu'à la veille. Prix : non affiché (Omio incohérent, confond avec Aix TGV) → non écrit.
#  sncf-connect.com Aix-en-Provence → Marseille (horaire du 10/12) : 40 trains/j, 43 min moy., 36 mini, 5 h 53 → 22 h 23.
#  provence-alpes-cotedazur.com fiche « Gare SNCF d'Aix-en-Provence (centre-ville) » (màj 8/12/2026 par l'OT d'Aix) : rue Gustave-Desplaces, à 5 min à pied de la gare routière,
#   de l'office de tourisme et du cours Mirabeau ; guichets lun.-sam. 8 h 30-12 h / 13 h-16 h 45, dim. et fériés 12 h-17 h 30.
#  sncf-connect.com article « 48 heures à Aix » : bus 40 depuis la gare TGV, direct, environ toutes les demi-heures.
#  marseille-tourisme.com : la ligne 50 relie Marseille à Aix. Fréquence et durée du car reprises de provence/aix-en-provence (12/11/2026 : toutes les 10 à 15 min depuis Saint-Charles, ~40 min).
#  Repris de idees/que-faire-a-aix-en-provence-quand-il-pleut (relevé 6/12) : Caumont 10-18 h, expo Cartier-Bresson jusqu'au 21/03/2027, 16,50 € ; Vasarely 10-18 h fermée 25/12 et 1/01, 15 € ;
#   Granet fermé lundi ; atelier Cézanne fermé jusqu'au printemps 2027 ; marché de Noël cours Mirabeau jusqu'au 31/12 (fermé le 25).
#  sncf-connect.com Nice → Antibes (horaire du 10/12/2026) : 86 trains/j, 26 min moy., 16 mini, 5 h 33 → 22 h 42, Nice-Ville → Antibes, TER par Saint-Augustin, Saint-Laurent-du-Var,
#   Cros-de-Cagnes, Cagnes-sur-Mer, Villeneuve-Loubet-Plage, Biot ; TGV/OUIGO sans arrêt. Prix : 2 € (FR, 10/12) vs 7 € (EN, 2/11) incohérent → non écrit.
#  sncf-connect.com Antibes → Nice (horaire du 2/11/2026, copie du 1/11) : 83 trains/j, 25 min moy., 5 h 48 → 23 h 02 → dernier retour donné « vers 23 h, à vérifier ».
#  cotedazurfrance.fr fiche « Gare SNCF d'Antibes » (màj 6/07/2026 par l'OT d'Antibes) : place Pierre-Semard, environ 10 min à pied du centre historique.
#  Repris de idees/que-faire-a-antibes-le-dimanche et cote-d-azur/antibes (relevés 11-12/2026) : marché provençal cours Masséna tous les matins sauf lundi (sept.-mai) jusqu'à 13 h ;
#   musée Picasso 10-13 h / 14-18 h, fermé lundi et 25/12, 1/01, 12 €, gratuit < 18 ans, expo Claude Picasso jusqu'au 10/01/2027 ; Fort Carré 10-17 h, 5 €, fermé lundi ; pass musées 15 €/7 j.
import sys; sys.path.insert(0,'/tmp/g')
from winter_gen import build
N=' '
def sup(x): return f'<sup>{x}</sup>'

def aix(l):
    if l=='fr':
        A='../../provence/aix-en-provence/'; M='../../provence/marseille/'
        return (
 f'<p><a href="{A}">Aix-en-Provence</a> est à trois quarts d’heure de <a href="{M}">Marseille</a> en TER, avec 37 trains par jour. La gare d’Aix est en plein centre, à cinq minutes à pied du cours Mirabeau{N}: pas besoin de navette. Voici les horaires, le dernier train du soir, l’autre solution en car, et que faire à Aix en décembre.</p>'
 f'\n<h2>Le train, en un coup d’œil</h2><table class="tbl"><tbody>'
 f'<tr><td>Départ</td><td>Marseille Saint-Charles</td></tr>'
 f'<tr><td>Arrivée</td><td>gare d’Aix-en-Provence (centre-ville), à 5{N}minutes à pied du cours Mirabeau</td></tr>'
 f'<tr><td>Durée</td><td>44{N}minutes en moyenne, 39 pour les plus rapides</td></tr>'
 f'<tr><td>Fréquence</td><td>37 trains par jour, de 5{N}h{N}36 à 21{N}h{N}53 au départ de Marseille</td></tr>'
 f'<tr><td>Dernier retour</td><td><strong>22{N}h{N}23</strong> au départ d’Aix (40 trains par jour)</td></tr>'
 f'<tr><td>Arrêts</td><td>selon les trains, Saint-Antoine, Septèmes, Simiane, Gardanne…</td></tr></tbody></table>'
 f'<p>Ce sont uniquement des TER. Le billet est remboursable jusqu’à la veille{N}; achetez-le sur SNCF Connect ou aux distributeurs, où le prix du jour s’affiche. Certains trains marquent tous les arrêts des quartiers nord de Marseille, d’autres seulement Saint-Antoine, Simiane et Gardanne{N}: ce sont les plus rapides.</p>'
 f'<p><strong>Attention à la gare{N}:</strong> la gare d’<em>Aix-en-Provence TGV</em> est une autre gare, en pleine campagne, hors de la ville. Depuis Marseille, le TER vous dépose directement en ville. Si vous arrivez en TGV, le bus 40 relie la gare TGV au centre, environ toutes les demi-heures.</p>'
 f'\n<h2>L’autre solution{N}: le car 50</h2><p>Le car de la <strong>ligne 50</strong> part de la gare routière de Marseille Saint-Charles et arrive à la gare routière d’Aix, à cinq minutes à pied de la gare SNCF. Les départs sont fréquents, toutes les 10 à 15{N}minutes, pour un trajet d’environ 40{N}minutes, plus long aux heures de pointe.</p>'
 f'\n<h2>Que faire à Aix en décembre</h2><ul>'
 f'<li><strong>Le marché de Noël du cours Mirabeau</strong>, jusqu’au 31{N}décembre 2026 (fermé le 25), avec la foire aux santons.</li>'
 f'<li><strong>Caumont centre d’art</strong>, dans le quartier Mazarin{N}: l’exposition Henri Cartier-Bresson jusqu’au 21{N}mars 2027, tous les jours de 10{N}h à 18{N}h, 16,50{N}€.</li>'
 f'<li><strong>La Fondation Vasarely</strong>, au Jas de Bouffan{N}: tous les jours de 10{N}h à 18{N}h, 15{N}€, fermée le 25{N}décembre et le 1{sup("er")}{N}janvier.</li>'
 f'<li><strong>Le musée Granet</strong> et ses toiles de Cézanne, fermé le lundi. L’atelier de Cézanne, lui, est fermé pour restauration jusqu’au printemps 2027.</li>'
 f'<li>Les marchés du matin, place Richelme, et les calissons, la spécialité de la ville.</li></ul>'
 f'\n<h2>Bon à savoir</h2><ul>'
 f'<li>Les horaires des trains changent avec le <strong>service annuel du 13{N}décembre</strong>{N}: vérifiez votre trajet sur SNCF Connect le jour même.</li>'
 f'<li>Un jour de pluie{N}? Voir <a href="../que-faire-a-aix-en-provence-quand-il-pleut/">que faire à Aix-en-Provence quand il pleut</a> et <a href="../que-faire-a-marseille-quand-il-pleut/">à Marseille</a>. Vous arrivez en avion{N}? Voir <a href="../aeroport-de-marseille-centre-ville/">l’aéroport de Marseille</a> (navette directe pour Aix). Et pour la mer{N}: <a href="../marseille-cassis-train/">de Marseille à Cassis en train</a>.</li></ul>'
 f'<p class="maj">Trajets relevés le 9{N}décembre 2026 sur SNCF Connect (horaire du 10{N}décembre){N}; gare d’Aix relevée sur la fiche de l’office de tourisme d’Aix (mise à jour le 8{N}décembre 2026){N}; car 50 relevé auprès de l’office de tourisme de Marseille et en novembre 2026{N}; musées et marché de Noël relevés le 6{N}décembre 2026. Ils peuvent changer, vérifiez avant de partir.</p>')
    A='../../provence/aix-en-provence/'; M='../../provence/marseille/'
    return (
 f'<p><a href="{A}">Aix-en-Provence</a> is three quarters of an hour from <a href="{M}">Marseille</a> by TER, with 37 trains a day. Aix station is right in the centre, a five-minute walk from the Cours Mirabeau: no shuttle needed. Here are the times, the last evening train, the coach alternative, and what to do in Aix in December.</p>'
 '\n<h2>The train at a glance</h2><table class="tbl"><tbody>'
 '<tr><td>From</td><td>Marseille Saint-Charles</td></tr>'
 '<tr><td>To</td><td>Aix-en-Provence (town centre) station, a 5-minute walk from the Cours Mirabeau</td></tr>'
 '<tr><td>Journey time</td><td>44 minutes on average, 39 for the fastest</td></tr>'
 '<tr><td>Frequency</td><td>37 trains a day, from 5.36 am to 9.53 pm from Marseille</td></tr>'
 '<tr><td>Last train back</td><td><strong>10.23 pm</strong> from Aix (40 trains a day)</td></tr>'
 '<tr><td>Stops</td><td>depending on the train, Saint-Antoine, Septèmes, Simiane, Gardanne…</td></tr></tbody></table>'
 '<p>These are TER trains only. Tickets are refundable until the day before; buy them on SNCF Connect or from the station machines, which show the day’s fare. Some trains call at every stop in the northern districts of Marseille, others only at Saint-Antoine, Simiane and Gardanne: those are the fastest.</p>'
 '<p><strong>Mind the station:</strong> <em>Aix-en-Provence TGV</em> is a different station, out in the countryside, outside the town. From Marseille, the TER drops you straight in town. If you arrive by TGV, bus 40 links the TGV station with the centre, roughly every half hour.</p>'
 '\n<h2>The alternative: coach 50</h2><p>The <strong>line 50</strong> coach leaves from the Marseille Saint-Charles bus station and arrives at the Aix bus station, a five-minute walk from the train station. Departures are frequent, every 10 to 15 minutes, for a journey of about 40 minutes, longer at rush hour.</p>'
 '\n<h2>What to do in Aix in December</h2><ul>'
 '<li><strong>The Christmas market on the Cours Mirabeau</strong>, until 31 December 2026 (closed on the 25th), with the santons fair.</li>'
 '<li><strong>Caumont Centre d’Art</strong>, in the Mazarin quarter: the Henri Cartier-Bresson exhibition until 21 March 2027, daily from 10 am to 6 pm, €16.50.</li>'
 '<li><strong>The Fondation Vasarely</strong>, at the Jas de Bouffan: daily from 10 am to 6 pm, €15, closed on 25 December and 1 January.</li>'
 '<li><strong>The Musée Granet</strong> and its Cézanne paintings, closed on Mondays. Cézanne’s studio is closed for restoration until spring 2027.</li>'
 '<li>The morning markets on Place Richelme, and calissons, the town’s speciality.</li></ul>'
 '\n<h2>Good to know</h2><ul>'
 '<li>Train times change with the <strong>annual timetable of 13 December</strong>: check your journey on SNCF Connect on the day.</li>'
 '<li>A rainy day? See <a href="../aix-en-provence-rainy-day/">things to do in Aix-en-Provence when it rains</a> and <a href="../marseille-rainy-day/">in Marseille</a>. Flying in? See <a href="../marseille-airport-to-city-centre/">Marseille airport</a> (direct shuttle to Aix). And for the sea: <a href="../marseille-to-cassis-train/">Marseille to Cassis by train</a>.</li></ul>'
 '<p class="maj">Routes checked on 9 December 2026 on SNCF Connect (timetable for 10 December); Aix station checked on the Aix tourist office listing (updated 8 December 2026); coach 50 checked with the Marseille tourist office and in November 2026; museums and Christmas market checked on 6 December 2026. They may change, check before you go.</p>')

def ant(l):
    if l=='fr':
        A='../../cote-d-azur/antibes/'; Nn='../../cote-d-azur/nice/'; P='../../cote-d-azur/musee-picasso-antibes/'; F='../../cote-d-azur/fort-carre/'; V='../../cote-d-azur/vieil-antibes/'
        return (
 f'<p>Entre <a href="{Nn}">Nice</a> et <a href="{A}">Antibes</a>, il y a un train presque tous les quarts d’heure{N}: 86 trajets par jour, 26{N}minutes en moyenne. La gare d’Antibes est à une dizaine de minutes à pied de la vieille ville. Horaires, arrêts, dernier train et programme d’une journée à Antibes en hiver.</p>'
 f'\n<h2>Le train, en un coup d’œil</h2><table class="tbl"><tbody>'
 f'<tr><td>Départ</td><td>Nice-Ville</td></tr>'
 f'<tr><td>Arrivée</td><td>gare d’Antibes, place Pierre-Semard, à 10{N}minutes à pied du centre historique</td></tr>'
 f'<tr><td>Durée</td><td>26{N}minutes en moyenne, 16 pour les plus rapides</td></tr>'
 f'<tr><td>Fréquence</td><td>86 trajets par jour, de 5{N}h{N}33 à 22{N}h{N}42 au départ de Nice</td></tr>'
 f'<tr><td>Dernier retour</td><td>vers 23{N}h au départ d’Antibes (à vérifier le jour même)</td></tr></tbody></table>'
 f'\n<h2>TER, TGV ou OUIGO{N}?</h2><p>Le TER fait la majorité des trajets. Selon les trains, il s’arrête à Nice Saint-Augustin (près de l’aéroport), Saint-Laurent-du-Var, Cros-de-Cagnes, Cagnes-sur-Mer, Villeneuve-Loubet-Plage et Biot. Les TGV INOUI et OUIGO qui longent la côte vont de Nice à Antibes sans arrêt, en un quart d’heure environ, mais il faut un billet réservé pour ce train précis. Le billet TER est remboursable jusqu’à la veille{N}; le prix du jour s’affiche sur SNCF Connect et aux distributeurs.</p>'
 f'\n<h2>Une journée à Antibes en hiver</h2><ul>'
 f'<li><strong>Le matin, le marché provençal</strong>, sous la halle du cours Masséna, dans le <a href="{V}">Vieil Antibes</a>{N}: tous les matins jusqu’à 13{N}h, sauf le lundi (de septembre à mai).</li>'
 f'<li><strong>Le <a href="{P}">musée Picasso</a></strong>, au château Grimaldi, au bord des remparts{N}: 10{N}h-13{N}h et 14{N}h-18{N}h, 12{N}€, gratuit pour les moins de 18 ans. Exposition «{N}Claude Picasso – Une vie en marges{N}» jusqu’au 10{N}janvier 2027.</li>'
 f'<li><strong>Le <a href="{F}">Fort Carré</a></strong>, au bout du port Vauban{N}: 10{N}h-17{N}h, 5{N}€{N}; il ferme par mauvais temps. Le pass musées à 15{N}€ couvre le fort et le musée Picasso pendant 7{N}jours.</li>'
 f'<li><strong>L’après-midi</strong>, les remparts face à la mer, puis le sentier du Cap d’Antibes depuis la plage de la Garoupe (fermé par gros temps).</li></ul>'
 f'\n<h2>Bon à savoir</h2><ul>'
 f'<li><strong>Évitez le lundi</strong>{N}: le marché, le musée Picasso et le Fort Carré sont fermés. Le musée Picasso et le Fort Carré ferment aussi le 25{N}décembre et le 1{sup("er")}{N}janvier.</li>'
 f'<li>Les horaires des trains changent avec le <strong>service annuel du 13{N}décembre</strong>{N}: vérifiez le dernier train sur SNCF Connect avant de dîner.</li>'
 f'<li>Un dimanche{N}? Voir <a href="../que-faire-a-antibes-le-dimanche/">que faire à Antibes le dimanche</a>. Depuis l’aéroport{N}: <a href="../aeroport-de-nice-monaco-antibes-cannes/">de l’aéroport de Nice à Antibes</a>. Plus loin sur la côte{N}: <a href="../nice-cannes-train/">de Nice à Cannes en train</a>.</li></ul>'
 f'<p class="maj">Trajets relevés le 9{N}décembre 2026 sur SNCF Connect (horaires des 2{N}novembre et 10{N}décembre){N}; gare d’Antibes relevée sur la fiche de l’office de tourisme d’Antibes Juan-les-Pins (mise à jour en juillet 2026){N}; marché, musée et fort relevés en novembre et décembre 2026. Ils peuvent changer, vérifiez avant de partir.</p>')
    A='../../french-riviera/antibes/'; Nn='../../french-riviera/nice/'; P='../../french-riviera/musee-picasso-antibes/'; F='../../french-riviera/fort-carre/'; V='../../french-riviera/vieil-antibes/'
    return (
 f'<p>Between <a href="{Nn}">Nice</a> and <a href="{A}">Antibes</a> there is a train almost every quarter of an hour: 86 journeys a day, 26 minutes on average. Antibes station is about ten minutes’ walk from the old town. Times, stops, the last train and a day in Antibes in winter.</p>'
 '\n<h2>The train at a glance</h2><table class="tbl"><tbody>'
 '<tr><td>From</td><td>Nice-Ville</td></tr>'
 '<tr><td>To</td><td>Antibes station, Place Pierre-Semard, a 10-minute walk from the historic centre</td></tr>'
 '<tr><td>Journey time</td><td>26 minutes on average, 16 for the fastest</td></tr>'
 '<tr><td>Frequency</td><td>86 journeys a day, from 5.33 am to 10.42 pm from Nice</td></tr>'
 '<tr><td>Last train back</td><td>around 11 pm from Antibes (check on the day)</td></tr></tbody></table>'
 '\n<h2>TER, TGV or OUIGO?</h2><p>TER trains run most of the services. Depending on the train, they stop at Nice Saint-Augustin (near the airport), Saint-Laurent-du-Var, Cros-de-Cagnes, Cagnes-sur-Mer, Villeneuve-Loubet-Plage and Biot. The TGV INOUI and OUIGO trains running along the coast go from Nice to Antibes non-stop, in about a quarter of an hour, but you need a ticket booked for that specific train. TER tickets are refundable until the day before; the day’s fare is shown on SNCF Connect and at the station machines.</p>'
 '\n<h2>A day in Antibes in winter</h2><ul>'
 f'<li><strong>In the morning, the Provençal market</strong>, under the hall on Cours Masséna, in <a href="{V}">Old Antibes</a>: every morning until 1 pm, except Mondays (September to May).</li>'
 f'<li><strong>The <a href="{P}">Picasso Museum</a></strong>, in the Château Grimaldi, on the ramparts: 10 am-1 pm and 2-6 pm, €12, free for under-18s. Exhibition “Claude Picasso – Une vie en marges” until 10 January 2027.</li>'
 f'<li><strong><a href="{F}">Fort Carré</a></strong>, at the end of Port Vauban: 10 am-5 pm, €5; it closes in bad weather. The €15 museum pass covers the fort and the Picasso Museum for 7 days.</li>'
 '<li><strong>In the afternoon</strong>, the ramparts facing the sea, then the Cap d’Antibes coastal path from La Garoupe beach (closed in rough weather).</li></ul>'
 '\n<h2>Good to know</h2><ul>'
 '<li><strong>Avoid Mondays</strong>: the market, the Picasso Museum and Fort Carré are closed. The Picasso Museum and Fort Carré also close on 25 December and 1 January.</li>'
 '<li>Train times change with the <strong>annual timetable of 13 December</strong>: check the last train on SNCF Connect before dinner.</li>'
 '<li>On a Sunday? See <a href="../antibes-on-a-sunday/">things to do in Antibes on a Sunday</a>. From the airport: <a href="../nice-airport-to-monaco-antibes-cannes/">Nice airport to Antibes</a>. Further along the coast: <a href="../nice-to-cannes-train/">Nice to Cannes by train</a>.</li></ul>'
 '<p class="maj">Routes checked on 9 December 2026 on SNCF Connect (timetables for 2 November and 10 December); Antibes station checked on the Antibes Juan-les-Pins tourist office listing (updated July 2026); market, museum and fort checked in November and December 2026. They may change, check before you go.</p>')

PA=dict(photo='aix-en-provence', og='aix-en-provence', date='2026-12-09', acts=[({'fr':'provence/aix-en-provence','en':'provence/aix-en-provence'},0)],
 fr=dict(path='idees/marseille-aix-en-provence-train', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De Marseille à Aix-en-Provence',
  title='De Marseille à Aix-en-Provence en train ou en car',
  desc='De Marseille à Aix en TER : 37 trains par jour, 44 minutes, gare à 5 minutes du cours Mirabeau, dernier retour à 22 h 23. Car 50 et que faire à Aix.',
  h1='Comment aller de Marseille à Aix-en-Provence en train ou en car',
  lead='Le TER en trois quarts d’heure jusqu’au centre d’Aix, le piège de la gare TGV, le car 50 et que faire à Aix en décembre.',
  body=aix('fr'), book_lead='Visites guidées d’Aix-en-Provence.',
  faq=[('Combien de temps dure le train de Marseille à Aix-en-Provence'+N+'?','44 minutes en moyenne, 39 pour les plus rapides, de Marseille Saint-Charles à la gare d’Aix-en-Provence centre. Il y a 37 trains par jour, de 5 h 36 à 21 h 53.'),
       ('À quelle heure part le dernier train d’Aix pour Marseille'+N+'?','À 22 h 23 dans l’horaire du 10 décembre 2026. Les horaires changent le 13 décembre : vérifiez sur SNCF Connect.'),
       ('La gare d’Aix-en-Provence est-elle dans le centre'+N+'?','Oui, la gare d’Aix-en-Provence (centre-ville), où arrivent les TER de Marseille, est à 5 minutes à pied du cours Mirabeau. La gare Aix-en-Provence TGV, elle, est hors de la ville (bus 40).'),
       ('Vaut-il mieux prendre le train ou le car entre Marseille et Aix'+N+'?','Le car 50 part toutes les 10 à 15 minutes de la gare routière Saint-Charles, en 40 minutes environ, mais il peut être ralenti par les bouchons. Le train est plus régulier, avec 37 départs par jour.')],
  cards_t='Autour d’Aix', cards=[dict(href='provence/aix-en-provence/',photo='aix-en-provence',name='Aix-en-Provence',txt='Le cours Mirabeau et la ville de Cézanne.'),dict(href='provence/marseille/',photo='marseille',name='Marseille',txt='Le Vieux-Port et Notre-Dame de la Garde.')]),
 en=dict(path='ideas/marseille-to-aix-en-provence-train', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Marseille to Aix-en-Provence',
  title='Marseille to Aix-en-Provence by Train or Coach',
  desc='Marseille to Aix by TER: 37 trains a day, 44 minutes, station 5 minutes from the Cours Mirabeau, last train back 10.23 pm. Coach 50 and what to do in Aix.',
  h1='How to get from Marseille to Aix-en-Provence by train or coach',
  lead='The 45-minute TER to central Aix, the TGV station trap, coach 50 and what to do in Aix in December.',
  body=aix('en'), book_lead='Guided tours of Aix-en-Provence.',
  faq=[('How long is the train from Marseille to Aix-en-Provence?','44 minutes on average, 39 for the fastest, from Marseille Saint-Charles to Aix-en-Provence town-centre station. There are 37 trains a day, from 5.36 am to 9.53 pm.'),
       ('What time is the last train from Aix to Marseille?','10.23 pm in the timetable for 10 December 2026. Times change on 13 December: check on SNCF Connect.'),
       ('Is Aix-en-Provence station in the town centre?','Yes, Aix-en-Provence (town centre) station, where the TER trains from Marseille arrive, is a 5-minute walk from the Cours Mirabeau. Aix-en-Provence TGV station is outside the town (bus 40).'),
       ('Is it better to take the train or the coach between Marseille and Aix?','Coach 50 leaves every 10 to 15 minutes from the Saint-Charles bus station and takes about 40 minutes, but traffic can slow it down. The train is more reliable, with 37 departures a day.')],
  cards_t='Around Aix', cards=[dict(href='provence/aix-en-provence/',photo='aix-en-provence',name='Aix-en-Provence',txt='The Cours Mirabeau and Cézanne’s town.'),dict(href='provence/marseille/',photo='marseille',name='Marseille',txt='The Old Port and Notre-Dame de la Garde.')]))
PN=dict(photo='vieil-antibes', og='vieil-antibes', date='2026-12-09', acts=[({'fr':'idees/que-faire-a-antibes-le-dimanche','en':'ideas/antibes-on-a-sunday'},0),({'fr':'cote-d-azur/antibes','en':'french-riviera/antibes'},0)],
 fr=dict(path='idees/nice-antibes-train', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De Nice à Antibes',
  title='De Nice à Antibes en train : 86 trajets par jour',
  desc='De Nice à Antibes en train : 86 trajets par jour, 26 minutes en moyenne, de 5 h 33 à 22 h 42. Gare à 10 minutes de la vieille ville, musée Picasso, Fort Carré.',
  h1='Comment aller de Nice à Antibes en train',
  lead='Un train presque tous les quarts d’heure, TER ou TGV, le dernier départ du soir, et une journée à Antibes en hiver.',
  body=ant('fr'), book_lead='Quelques visites à réserver à Antibes.',
  faq=[('Combien de temps dure le train de Nice à Antibes'+N+'?','26 minutes en moyenne, 16 pour les plus rapides (TGV et OUIGO sans arrêt). Il y a 86 trajets par jour au départ de Nice-Ville.'),
       ('À quelle heure part le dernier train de Nice pour Antibes'+N+'?','À 22 h 42 dans l’horaire du 10 décembre 2026 ; le premier part à 5 h 33. Les horaires changent le 13 décembre : vérifiez sur SNCF Connect.'),
       ('La gare d’Antibes est-elle loin de la vieille ville'+N+'?','Non, environ 10 minutes à pied du centre historique, du marché provençal et du musée Picasso.'),
       ('Que faire à Antibes en une journée en hiver'+N+'?','Le marché provençal du cours Masséna le matin, le musée Picasso au château Grimaldi, puis le Fort Carré ou le sentier du Cap. Évitez le lundi, jour de fermeture du marché, du musée et du fort.')],
  cards_t='À Antibes', cards=[dict(href='cote-d-azur/antibes/',photo='antibes',name='Antibes',txt='Remparts, Picasso et port Vauban.'),dict(href='cote-d-azur/musee-picasso-antibes/',photo='musee-picasso-antibes',name='Musée Picasso',txt='Au château Grimaldi.'),dict(href='cote-d-azur/vieil-antibes/',photo='vieil-antibes',name='Le Vieil Antibes',txt='Le marché et les ruelles.')]),
 en=dict(path='ideas/nice-to-antibes-train', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Nice to Antibes',
  title='Nice to Antibes by Train: 86 Journeys a Day',
  desc='Nice to Antibes by train: 86 journeys a day, 26 minutes on average, from 5.33 am to 10.42 pm. Station 10 minutes from the old town, Picasso Museum, Fort Carré.',
  h1='How to get from Nice to Antibes by train',
  lead='A train almost every quarter of an hour, TER or TGV, the last evening departure, and a day in Antibes in winter.',
  body=ant('en'), book_lead='A few things to book in Antibes.',
  faq=[('How long is the train from Nice to Antibes?','26 minutes on average, 16 for the fastest (non-stop TGV and OUIGO). There are 86 journeys a day from Nice-Ville.'),
       ('What time is the last train from Nice to Antibes?','10.42 pm in the timetable for 10 December 2026; the first leaves at 5.33 am. Times change on 13 December: check on SNCF Connect.'),
       ('Is Antibes station far from the old town?','No, about a 10-minute walk from the historic centre, the Provençal market and the Picasso Museum.'),
       ('What to do in Antibes in a day in winter?','The Provençal market on Cours Masséna in the morning, the Picasso Museum in the Château Grimaldi, then Fort Carré or the Cap path. Avoid Mondays, when the market, the museum and the fort are closed.')],
  cards_t='In Antibes', cards=[dict(href='french-riviera/antibes/',photo='antibes',name='Antibes',txt='Ramparts, Picasso and Port Vauban.'),dict(href='french-riviera/musee-picasso-antibes/',photo='musee-picasso-antibes',name='Picasso Museum',txt='In the Château Grimaldi.'),dict(href='french-riviera/vieil-antibes/',photo='vieil-antibes',name='Old Antibes',txt='The market and the lanes.')]))
for P in (PA,PN):
    for l in ('fr','en'):
        assert len(P[l]['title'])<=58,(l,P[l]['title'],len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,P[l]['desc'],len(P[l]['desc']))
for P in (PA,PN):
    for l in ('fr','en'):
        print(build(P,l))
