# « Marseille → Cassis » et « Cannes → Grasse » en train, FR+EN (09/12/2026, passage de 13 h 47).
# Sources relevées le 9/12/2026 :
#  sncf-connect.com Marseille → Cassis (fiche trajet, horaire du 25/11/2026) : 30 trains/j, 17 min moy., 16 mini, 5 h 41 → 21 h 42, dès 8 €, TER direct via Aubagne, ~30 km,
#   départ affiché Marseille-Blancarde ; TER annulables/remboursables jusqu'à la veille, valables la journée (sauf promos). Horaire du samedi 5/12 : 27 trains, 6 h 43 → 23 h 42.
#  sncf-connect.com Cassis → Marseille (horaire du 10/12) : 30 trains/j, 17 min moy., 6 h 02 → 22 h 32.
#  ot-cassis.com « coming to Cassis » : gare à 3 km du centre, navette, taxis, ~40 min à pied ; ligne 78 Marseille (Castellane) → Cassis centre-ville tous les jours, toutes les 45 min.
#  marseille-tourisme.com bus vers Cassis : L 78 (ex-M8) par la Gineste, départ 16 avenue de Toulon (6e).
#  lametropolemobilite.fr bus de Cassis (réseau du 7/07/2025) : ligne 371 Brégadan ↔ gare de Cassis via le centre, 6 h 35-20 h 38, toutes les 30 min en basse saison ; 372 parking des Gorguettes ↔ centre 8 h 30-19 h 30.
#  provence-alpes-cotedazur.com fiche GIE des bateliers cassidains (màj 12/08/2026) : ouvert tous les jours toute l'année selon météo, fermé le 25/12 et le matin du 1/01 ;
#   3 calanques 1 h 21 €, 5 calanques 1 h 20 25 €, 8 calanques 1 h 50 29 €, 9 calanques 2 h 20 33 € ; billetterie quai Saint-Pierre.
#  sncf-connect.com Cannes → Grasse (horaire du 10/12) : 25 trains/j, 7 h 06 → 21 h 36, TER direct par Ranguin et Mouans-Sartoux, ~17 km ;
#   Grasse → Cannes (horaire du 1/12) : 27 trains/j, 24 min moy., 18 mini, 6 h 38 → 22 h 08. Prix : non publié (Omio 7 €, incohérent) → non écrit.
#  usines-parfum.fragonard.com : Usine historique, 20 bd Fragonard, tous les jours 9 h-18 h, entrée et visite guidée gratuites sans réservation, dernière visite 1 h avant
#   la fermeture, fermée le 25/12 et jusqu'à 11 h le 1/01 (fiche Pays de Grasse Tourisme màj 20/10/2026 : 9 h-18 h toute l'année).
#  Repris de cote-d-azur/grasse (relevé 11/2026) : musée international de la Parfumerie 6 €, 10 h-18 h sept.-juin, expo Barclay jusqu'au 7/03/2027 ; gare → navette vers la gare routière (Thouron).
#  Repris de provence/calanques : Port-Miou à 20 min à pied du centre.
import sys; sys.path.insert(0,'/tmp/g')
from winter_gen import build
N=' '

def cas(l):
    if l=='fr':
        C='../../provence/calanques/'; M='../../provence/marseille/'
        return (
 f'<p>Cassis, son petit port et les <a href="{C}">calanques</a> sont à moins de 20{N}minutes de <a href="{M}">Marseille</a> en train, à partir de 8{N}€. Le piège{N}: la gare est à 3{N}km du port. Voici comment faire le trajet en train ou en car, et comment rejoindre le centre et les bateaux des calanques.</p>'
 f'\n<h2>Le train, en un coup d’œil</h2><table class="tbl"><tbody>'
 f'<tr><td>Départ</td><td>Marseille (gare indiquée sur votre billet)</td></tr>'
 f'<tr><td>Arrivée</td><td>gare de Cassis, à 3{N}km du port</td></tr>'
 f'<tr><td>Durée</td><td>17{N}minutes en moyenne, arrêt à Aubagne</td></tr>'
 f'<tr><td>Fréquence</td><td>environ 30 trains par jour en semaine, de 5{N}h{N}41 à 21{N}h{N}42</td></tr>'
 f'<tr><td>Dernier retour</td><td><strong>22{N}h{N}32</strong> au départ de Cassis (horaire du 10{N}décembre)</td></tr>'
 f'<tr><td>Prix</td><td>à partir de 8{N}€ l’aller</td></tr></tbody></table>'
 f'<p>Ce sont des TER directs de la ligne Marseille-Toulon. En décembre 2026, SNCF Connect affiche ces trains au départ et à l’arrivée de la gare de <strong>Marseille-Blancarde</strong>{N}: regardez bien la gare écrite sur votre billet avant de partir. Le billet TER est remboursable jusqu’à la veille et valable toute la journée sur le même trajet (sauf billets promotionnels). Le week-end, il y a un peu moins de trains.</p>'
 f'\n<h2>De la gare de Cassis au port</h2><ul>'
 f'<li><strong>En bus{N}:</strong> la ligne 371 relie la gare au centre-ville, de 6{N}h{N}35 à 20{N}h{N}38, toutes les 30{N}minutes en basse saison.</li>'
 f'<li><strong>À pied{N}:</strong> comptez environ 40{N}minutes, en descente à l’aller… et en montée au retour.</li>'
 f'<li><strong>En taxi{N}:</strong> des taxis desservent la gare{N}; mieux vaut réserver en hiver.</li></ul>'
 f'\n<h2>L’autre solution{N}: le car 78, directement au centre</h2><p>Le car <strong>78</strong> (l’ancienne ligne M8) part du 16, avenue de Toulon, près de la place Castellane (6{sup("e")} arrondissement), passe par la route de la Gineste et arrive au <strong>centre de Cassis</strong>, sans changement. Il circule tous les jours, environ toutes les 45{N}minutes. Il est plus long que le train, mais il vous dépose à quelques minutes du port{N}: c’est souvent le plus simple pour une journée aux calanques.</p>'
 f'\n<h2>Une fois à Cassis, en hiver</h2><ul>'
 f'<li><strong>Les bateaux des calanques</strong> partent du port toute l’année, tous les jours selon la météo (billetterie quai Saint-Pierre){N}: 3 calanques en 1{N}h pour 21{N}€, 5 calanques en 1{N}h{N}20 pour 25{N}€, 8 calanques en 1{N}h{N}50 pour 29{N}€, 9 calanques en 2{N}h{N}20 pour 33{N}€. Pas de départ le 25{N}décembre ni le matin du 1{sup("er")}{N}janvier.</li>'
 f'<li><strong>À pied{N}:</strong> Port-Miou est à 20{N}minutes du centre, puis Port-Pin et En-Vau par un sentier rocheux. L’hiver est la meilleure saison pour marcher, au calme. Voir <a href="{C}">les calanques de Cassis</a>.</li>'
 f'<li>Par mistral ou mer forte, les bateaux ne sortent pas{N}: regardez la météo la veille et gardez la randonnée en plan B.</li></ul>'
 f'\n<h2>Bon à savoir</h2><ul>'
 f'<li>Les horaires des trains changent avec le <strong>service annuel du 13{N}décembre</strong>{N}: vérifiez votre trajet sur SNCF Connect le jour même.</li>'
 f'<li>Le dernier bus 371 vers la gare part vers 20{N}h{N}30{N}: si vous rentrez par un train plus tardif, prévoyez la marche ou un taxi.</li>'
 f'<li>Un jour de pluie{N}? Voir <a href="../que-faire-a-marseille-quand-il-pleut/">que faire à Marseille quand il pleut</a>. Vous arrivez en avion{N}? Voir <a href="../aeroport-de-marseille-centre-ville/">comment aller de l’aéroport de Marseille au centre</a>.</li></ul>'
 f'<p class="maj">Trajets et tarifs relevés le 9{N}décembre 2026 sur SNCF Connect (horaires des 25{N}novembre, 5 et 10{N}décembre){N}; bus et car relevés auprès de l’office de tourisme de Cassis, de l’office de tourisme de Marseille et de La Métropole Mobilité{N}; bateaux relevés sur la fiche officielle des bateliers cassidains (mise à jour en août 2026). Ils peuvent changer, vérifiez avant de partir.</p>')
    C='../../provence/calanques/'; M='../../provence/marseille/'
    return (
 f'<p>Cassis, its little harbour and the <a href="{C}">Calanques</a> are under 20 minutes from <a href="{M}">Marseille</a> by train, from €8. The catch: the station is 3 km from the harbour. Here is how to make the trip by train or by coach, and how to reach the town centre and the Calanques boats.</p>'
 '\n<h2>The train at a glance</h2><table class="tbl"><tbody>'
 '<tr><td>From</td><td>Marseille (check the station on your ticket)</td></tr>'
 '<tr><td>To</td><td>Cassis station, 3 km from the harbour</td></tr>'
 '<tr><td>Journey time</td><td>17 minutes on average, stopping at Aubagne</td></tr>'
 '<tr><td>Frequency</td><td>about 30 trains a day on weekdays, from 5.41 am to 9.42 pm</td></tr>'
 '<tr><td>Last train back</td><td><strong>10.32 pm</strong> from Cassis (timetable for 10 December)</td></tr>'
 '<tr><td>Fare</td><td>from €8 one way</td></tr></tbody></table>'
 '<p>These are direct TER trains on the Marseille-Toulon line. In December 2026, SNCF Connect shows them leaving from and arriving at <strong>Marseille-Blancarde</strong> station: check the station printed on your ticket before you set off. TER tickets are refundable until the day before and valid all day on the same route (except promotional fares). There are slightly fewer trains at weekends.</p>'
 '\n<h2>From Cassis station to the harbour</h2><ul>'
 '<li><strong>By bus:</strong> line 371 links the station with the town centre, from 6.35 am to 8.38 pm, every 30 minutes in the low season.</li>'
 '<li><strong>On foot:</strong> allow about 40 minutes, downhill on the way in… and uphill on the way back.</li>'
 '<li><strong>By taxi:</strong> taxis serve the station; booking ahead is wiser in winter.</li></ul>'
 '\n<h2>The alternative: coach 78, straight to the centre</h2><p>Coach <strong>78</strong> (formerly line M8) leaves from 16 avenue de Toulon, near Place Castellane (6th arrondissement), takes the Gineste road and arrives in <strong>central Cassis</strong>, with no change. It runs every day, roughly every 45 minutes. It is slower than the train, but it drops you a few minutes from the harbour: often the simplest option for a day in the Calanques.</p>'
 '\n<h2>Once in Cassis, in winter</h2><ul>'
 '<li><strong>Calanques boat trips</strong> leave the harbour all year round, daily depending on the weather (ticket office on Quai Saint-Pierre): 3 calanques in 1 hour for €21, 5 calanques in 1 h 20 for €25, 8 calanques in 1 h 50 for €29, 9 calanques in 2 h 20 for €33. No sailings on 25 December or on the morning of 1 January.</li>'
 f'<li><strong>On foot:</strong> Port-Miou is 20 minutes from the centre, then Port-Pin and En-Vau along a rocky path. Winter is the best season for walking, in peace. See <a href="{C}">the Calanques of Cassis</a>.</li>'
 '<li>When the mistral blows or the sea is rough, the boats stay in: check the forecast the day before and keep the walk as plan B.</li></ul>'
 '\n<h2>Good to know</h2><ul>'
 '<li>Train times change with the <strong>annual timetable of 13 December</strong>: check your journey on SNCF Connect on the day.</li>'
 '<li>The last 371 bus to the station leaves around 8.30 pm: if you are catching a later train, plan to walk or take a taxi.</li>'
 '<li>A rainy day? See <a href="../marseille-rainy-day/">things to do in Marseille when it rains</a>. Flying in? See <a href="../marseille-airport-to-city-centre/">how to get from Marseille airport to the city centre</a>.</li></ul>'
 '<p class="maj">Routes and fares checked on 9 December 2026 on SNCF Connect (timetables for 25 November, 5 and 10 December); bus and coach checked with the Cassis tourist office, the Marseille tourist office and La Métropole Mobilité; boat trips checked on the official listing of the Cassis boatmen (updated August 2026). They may change, check before you go.</p>')

def sup(x): return f'<sup>{x}</sup>'

def gra(l):
    if l=='fr':
        G='../../cote-d-azur/grasse/'; C='../../cote-d-azur/cannes/'
        return (
 f'<p><a href="{G}">Grasse</a>, la capitale du parfum, est à une vingtaine de minutes de <a href="{C}">Cannes</a> par le TER qui monte dans les collines. Une demi-journée facile, même en hiver{N}: les usines de parfum se visitent gratuitement et le musée international de la Parfumerie est ouvert tous les jours. Horaires, chemin jusqu’au centre et dernier train.</p>'
 f'\n<h2>Le train, en un coup d’œil</h2><table class="tbl"><tbody>'
 f'<tr><td>Départ</td><td>Cannes</td></tr>'
 f'<tr><td>Arrivée</td><td>gare de Grasse, terminus, en bas de la ville</td></tr>'
 f'<tr><td>Durée</td><td>environ 20 à 25{N}minutes (24 en moyenne dans le sens Grasse-Cannes)</td></tr>'
 f'<tr><td>Fréquence</td><td>25 trains par jour, de 7{N}h{N}06 à 21{N}h{N}36 au départ de Cannes</td></tr>'
 f'<tr><td>Dernier retour</td><td><strong>22{N}h{N}08</strong> au départ de Grasse (27 trains par jour)</td></tr>'
 f'<tr><td>Arrêts</td><td>Ranguin et Mouans-Sartoux</td></tr></tbody></table>'
 f'<p>Ce sont des TER directs. Le billet TER est remboursable jusqu’à la veille{N}; achetez-le sur SNCF Connect ou aux distributeurs, où le prix du jour s’affiche. Certains trains viennent de plus loin sur la côte{N}: regardez bien la destination «{N}Grasse{N}» sur les écrans.</p>'
 f'\n<h2>De la gare au centre historique</h2><p>La gare est au pied de la ville, et le centre historique est perché au-dessus. Une navette monte à la gare routière (arrêt Thouron), au bord de la vieille ville{N}; à pied, la montée est raide. Si vous êtes en voiture, les parkings les plus proches du centre sont ceux du cours Honoré-Cresp et de La Foux.</p>'
 f'\n<h2>Que faire à Grasse pour une demi-journée</h2><ul>'
 f'<li><strong>L’usine historique Fragonard</strong>, 20 boulevard Fragonard{N}: ouverte tous les jours de 9{N}h à 18{N}h, <strong>entrée et visite guidée gratuites</strong>, sans réservation (dernière visite une heure avant la fermeture). Fermée le 25{N}décembre et jusqu’à 11{N}h le 1{sup("er")}{N}janvier.</li>'
 f'<li><strong>Le musée international de la Parfumerie</strong>{N}: 6{N}€, ouvert tous les jours de 10{N}h à 18{N}h de septembre à juin (sauf le premier lundi de certains mois). Exposition «{N}Une nuit au musée – signée Barclay{N}» jusqu’au 7{N}mars 2027.</li>'
 f'<li><strong>Un atelier de création de parfum</strong>{N}: une à deux heures avec un parfumeur, à réserver à l’avance.</li>'
 f'<li><strong>La vieille ville et la cathédrale</strong>, qui abrite des tableaux de Rubens et de Fragonard, enfant du pays.</li></ul>'
 f'\n<h2>Bon à savoir</h2><ul>'
 f'<li>Le <strong>dernier train pour Cannes part de Grasse à 22{N}h{N}08</strong> (horaire du 1{sup("er")}{N}décembre){N}; les horaires changent avec le <strong>service annuel du 13{N}décembre</strong>, vérifiez sur SNCF Connect.</li>'
 f'<li>Un dimanche à Cannes{N}? Voir <a href="../que-faire-a-cannes-le-dimanche/">que faire à Cannes le dimanche</a>. Un jour de pluie{N}? Voir <a href="../que-faire-a-cannes-quand-il-pleut/">que faire à Cannes quand il pleut</a>. Depuis Nice{N}: <a href="../nice-cannes-train/">le train de Nice à Cannes</a>.</li></ul>'
 f'<p class="maj">Trajets relevés le 9{N}décembre 2026 sur SNCF Connect (horaires des 1{sup("er")} et 10{N}décembre){N}; usine Fragonard relevée sur le site de Fragonard et la fiche de Pays de Grasse Tourisme (mise à jour en octobre 2026){N}; musée et accès relevés en novembre 2026. Ils peuvent changer, vérifiez avant de partir.</p>')
    G='../../french-riviera/grasse/'; C='../../french-riviera/cannes/'
    return (
 f'<p><a href="{G}">Grasse</a>, the perfume capital, is about twenty minutes from <a href="{C}">Cannes</a> on the TER that climbs into the hills. An easy half-day, even in winter: the perfume factories can be visited for free and the International Perfume Museum is open every day. Times, the way up to the centre and the last train.</p>'
 '\n<h2>The train at a glance</h2><table class="tbl"><tbody>'
 '<tr><td>From</td><td>Cannes</td></tr>'
 '<tr><td>To</td><td>Grasse station, the end of the line, at the bottom of the town</td></tr>'
 '<tr><td>Journey time</td><td>about 20 to 25 minutes (24 on average from Grasse to Cannes)</td></tr>'
 '<tr><td>Frequency</td><td>25 trains a day, from 7.06 am to 9.36 pm from Cannes</td></tr>'
 '<tr><td>Last train back</td><td><strong>10.08 pm</strong> from Grasse (27 trains a day)</td></tr>'
 '<tr><td>Stops</td><td>Ranguin and Mouans-Sartoux</td></tr></tbody></table>'
 '<p>These are direct TER trains. TER tickets are refundable until the day before; buy them on SNCF Connect or from the station machines, which show the day’s fare. Some trains come from further along the coast: look for “Grasse” as the destination on the screens.</p>'
 '\n<h2>From the station to the old town</h2><p>The station is at the foot of the town, and the old centre sits above it. A shuttle climbs to the bus station (Thouron stop), on the edge of the old town; on foot, the climb is steep. If you are driving, the car parks closest to the centre are Cours Honoré-Cresp and La Foux.</p>'
 '\n<h2>What to do in Grasse in half a day</h2><ul>'
 '<li><strong>The Fragonard historic factory</strong>, 20 boulevard Fragonard: open every day from 9 am to 6 pm, <strong>free admission and guided tour</strong>, no booking (last tour one hour before closing). Closed on 25 December and until 11 am on 1 January.</li>'
 '<li><strong>The International Perfume Museum</strong>: €6, open daily from 10 am to 6 pm from September to June (except the first Monday of some months). Exhibition “Une nuit au musée – signée Barclay” until 7 March 2027.</li>'
 '<li><strong>A perfume-making workshop</strong>: one to two hours with a perfumer, to book ahead.</li>'
 '<li><strong>The old town and the cathedral</strong>, which holds paintings by Rubens and by Fragonard, a son of the town.</li></ul>'
 '\n<h2>Good to know</h2><ul>'
 '<li>The <strong>last train to Cannes leaves Grasse at 10.08 pm</strong> (timetable for 1 December); times change with the <strong>annual timetable of 13 December</strong>, check on SNCF Connect.</li>'
 '<li>In Cannes on a Sunday? See <a href="../cannes-on-a-sunday/">things to do in Cannes on a Sunday</a>. A rainy day? See <a href="../cannes-rainy-day/">things to do in Cannes when it rains</a>. From Nice: <a href="../nice-to-cannes-train/">the Nice to Cannes train</a>.</li></ul>'
 '<p class="maj">Routes checked on 9 December 2026 on SNCF Connect (timetables for 1 and 10 December); Fragonard factory checked on the Fragonard website and the Pays de Grasse Tourisme listing (updated October 2026); museum and access checked in November 2026. They may change, check before you go.</p>')

SVG='<svg class="bk__i" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 8a2 2 0 0 0 2-2h14a2 2 0 0 0 2 2v2a2 2 0 0 0 0 4v2a2 2 0 0 0-2 2H5a2 2 0 0 0-2-2v-2a2 2 0 0 0 0-4z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="M14 7v10" stroke="currentColor" stroke-width="2" stroke-dasharray="2 2"/></svg>'
def li(t,d,gyg,via,lb1,lb2):
    return (f'<li class="act">\n  <h3 class="act__t">{t}</h3><p class="act__d">{d}</p>\n  <p class="act__btns"><a class="bk bk--gyg" href="{gyg}" rel="sponsored nofollow noopener" target="_blank">{SVG}{lb1}</a>'
            f'<a class="bk bk--via" href="{via}" rel="sponsored nofollow noopener" target="_blank">{lb2}</a></p>\n</li>')
# Liens partenaires repris tels quels de cote-d-azur/grasse et french-riviera/grasse (campagne renommée).
GRA={'fr':li('Ateliers de parfum et visites à Grasse','Créer son parfum avec un parfumeur, visites guidées de la ville et des parfumeries.',
  'https://www.getyourguide.fr/grasse-l2037/?partner_id=XMYSXGR&amp;cmp=clicandsite-fr-idees-cannes-grasse-train&amp;utm_medium=online_publisher',
  'https://www.viator.com/fr-FR/tours/Grasse/LAtelier-des-parfums/d50323-6748P2?pid=P00331213&amp;mcid=42383&amp;medium=link&amp;campaign=clicandsite-fr-idees-cannes-grasse-train','Activités à Grasse','Atelier des parfums'),
     'en':li('Perfume workshops and tours in Grasse','Create your own perfume with a perfumer, guided tours of the town and the perfumeries.',
  'https://www.getyourguide.com/grasse-l2037/?partner_id=XMYSXGR&amp;cmp=clicandsite-en-ideas-cannes-to-grasse-train&amp;utm_medium=online_publisher',
  'https://www.viator.com/tours/Grasse/LAtelier-des-parfums/d50323-6748P2?pid=P00331213&amp;mcid=42383&amp;medium=link&amp;campaign=clicandsite-en-ideas-cannes-to-grasse-train','Things to do in Grasse','Perfume workshop')}

PC=dict(photo='calanques', og='calanques', date='2026-12-09', acts=[({'fr':'provence/calanques','en':'provence/calanques'},0)],
 fr=dict(path='idees/marseille-cassis-train', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De Marseille à Cassis',
  title='De Marseille à Cassis en train : 17 min, dès 8 €',
  desc='De Marseille à Cassis en TER : 30 trains par jour, 17 minutes, dès 8 €, dernier retour à 22 h 32. Bus 371 jusqu’au port, car 78 et bateaux des calanques.',
  h1='Comment aller de Marseille à Cassis en train ou en car',
  lead='Le TER en 17 minutes, la gare à 3 km du port et le bus 371, le car 78 qui dépose au centre, et les bateaux des calanques en hiver.',
  body=cas('fr'), book_lead='Bateaux et randonnées dans les calanques.',
  faq=[('Combien de temps dure le train de Marseille à Cassis'+N+'?','17 minutes en moyenne, avec un arrêt à Aubagne. Il y a environ 30 trains par jour en semaine, à partir de 8 € l’aller.'),
       ('La gare de Cassis est-elle loin du port'+N+'?','Oui, à 3 km. Le bus 371 relie la gare au centre toutes les 30 minutes en basse saison, de 6 h 35 à 20 h 38 ; à pied, comptez environ 40 minutes.'),
       ('Quel bus va de Marseille à Cassis'+N+'?','Le car 78, depuis le 16 avenue de Toulon près de Castellane : tous les jours, environ toutes les 45 minutes, jusqu’au centre de Cassis par la route de la Gineste.'),
       ('Les bateaux des calanques partent-ils de Cassis en hiver'+N+'?','Oui, toute l’année, tous les jours selon la météo : 3 calanques en 1 h pour 21 €. Pas de départ le 25 décembre ni le matin du 1er janvier.')],
  cards_t='Autour de Cassis', cards=[dict(href='provence/calanques/',photo='calanques',name='Les calanques de Cassis',txt='Port-Miou, Port-Pin et En-Vau, à pied ou en bateau.'),dict(href='provence/marseille/',photo='marseille',name='Marseille',txt='Le Vieux-Port et Notre-Dame de la Garde.')]),
 en=dict(path='ideas/marseille-to-cassis-train', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Marseille to Cassis',
  title='Marseille to Cassis by Train: 17 Minutes, from €8',
  desc='Marseille to Cassis by TER: 30 trains a day, 17 minutes, from €8, last train back at 10.32 pm. Bus 371 to the harbour, coach 78 and Calanques boats.',
  h1='How to get from Marseille to Cassis by train or coach',
  lead='The 17-minute TER, the station 3 km from the harbour and bus 371, coach 78 to the town centre, and Calanques boat trips in winter.',
  body=cas('en'), book_lead='Boat trips and hikes in the Calanques.',
  faq=[('How long is the train from Marseille to Cassis?','17 minutes on average, stopping at Aubagne. There are about 30 trains a day on weekdays, from €8 one way.'),
       ('Is Cassis station far from the harbour?','Yes, 3 km. Bus 371 links the station with the centre every 30 minutes in the low season, from 6.35 am to 8.38 pm; on foot, allow about 40 minutes.'),
       ('Which bus goes from Marseille to Cassis?','Coach 78, from 16 avenue de Toulon near Castellane: every day, roughly every 45 minutes, to central Cassis via the Gineste road.'),
       ('Do Calanques boat trips run from Cassis in winter?','Yes, all year round, daily depending on the weather: 3 calanques in 1 hour for €21. No sailings on 25 December or on the morning of 1 January.')],
  cards_t='Around Cassis', cards=[dict(href='provence/calanques/',photo='calanques',name='The Calanques of Cassis',txt='Port-Miou, Port-Pin and En-Vau, on foot or by boat.'),dict(href='provence/marseille/',photo='marseille',name='Marseille',txt='The Old Port and Notre-Dame de la Garde.')]))
PG=dict(photo='grasse', og='grasse', date='2026-12-09', acts=[], extra=GRA,
 fr=dict(path='idees/cannes-grasse-train', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De Cannes à Grasse',
  title='De Cannes à Grasse en train : horaires, dernier train',
  desc='De Cannes à Grasse en TER : 25 trains par jour, une vingtaine de minutes, dernier retour à 22 h 08. Navette vers le centre et usine Fragonard gratuite.',
  h1='Comment aller de Cannes à Grasse en train',
  lead='Le TER des collines, le chemin de la gare à la vieille ville, le dernier train du soir, et que faire à Grasse en une demi-journée.',
  body=gra('fr'), book_lead='Ateliers de parfum et visites à Grasse.',
  faq=[('Combien de temps faut-il pour aller de Cannes à Grasse en train'+N+'?','Une vingtaine de minutes en TER direct, par Ranguin et Mouans-Sartoux. Il y a 25 trains par jour au départ de Cannes, de 7 h 06 à 21 h 36.'),
       ('À quelle heure part le dernier train de Grasse pour Cannes'+N+'?','À 22 h 08 dans l’horaire du 1er décembre 2026. Vérifiez sur SNCF Connect, les horaires changent le 13 décembre.'),
       ('La gare de Grasse est-elle loin du centre'+N+'?','Elle est en bas de la ville. Une navette monte à la gare routière (arrêt Thouron), au bord de la vieille ville ; à pied, la montée est raide.'),
       ('La visite de l’usine Fragonard à Grasse est-elle gratuite'+N+'?','Oui : entrée et visite guidée gratuites, sans réservation, tous les jours de 9 h à 18 h. Fermée le 25 décembre et jusqu’à 11 h le 1er janvier.')],
  cards_t='Autour de Grasse', cards=[dict(href='cote-d-azur/grasse/',photo='grasse',name='Grasse',txt='Parfumeries, musée et vieille ville.')]),
 en=dict(path='ideas/cannes-to-grasse-train', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Cannes to Grasse',
  title='Cannes to Grasse by Train: Times and Last Train',
  desc='Cannes to Grasse by TER: 25 trains a day, about twenty minutes, last train back at 10.08 pm. Shuttle to the centre and the free Fragonard factory tour.',
  h1='How to get from Cannes to Grasse by train',
  lead='The hill-country TER, the way from the station to the old town, the last evening train, and what to do in Grasse in half a day.',
  body=gra('en'), book_lead='Perfume workshops and tours in Grasse.',
  faq=[('How long is the train from Cannes to Grasse?','About twenty minutes by direct TER, via Ranguin and Mouans-Sartoux. There are 25 trains a day from Cannes, from 7.06 am to 9.36 pm.'),
       ('What time is the last train from Grasse to Cannes?','10.08 pm in the timetable for 1 December 2026. Check on SNCF Connect, as times change on 13 December.'),
       ('Is Grasse station far from the centre?','It is at the bottom of the town. A shuttle climbs to the bus station (Thouron stop), on the edge of the old town; on foot, the climb is steep.'),
       ('Is the Fragonard factory tour in Grasse free?','Yes: free admission and guided tour, no booking, every day from 9 am to 6 pm. Closed on 25 December and until 11 am on 1 January.')],
  cards_t='Around Grasse', cards=[dict(href='french-riviera/grasse/',photo='grasse',name='Grasse',txt='Perfumeries, museum and old town.')]))
for P in (PC,PG):
    for l in ('fr','en'):
        assert len(P[l]['title'])<=58,(l,P[l]['title'],len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,P[l]['desc'],len(P[l]['desc']))
for P in (PC,PG):
    for l in ('fr','en'):
        out=build(P,l)
        if P.get('extra'):
            s=open(out).read(); i=s.index('<ul class="acts">')+len('<ul class="acts">'); s=s[:i]+P['extra'][l]+s[i:]; open(out,'w').write(s)
        print(out)
