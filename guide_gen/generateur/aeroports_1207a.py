# « Aéroport de Marseille → centre », « Aéroport de Beauvais → Paris », « Aéroport de Strasbourg → centre » FR+EN (07/12/2026, passage de 13 h 47) — objectif « sur place », programme 8.
# Sources relevées le 7/12/2026 :
#  - marseille.aeroport.fr (page A1) : 25/30-50 min, 101 A/R par jour, toutes les 10 min 7 h-20 h puis 20 min ; 1er départ aéroport 4 h 05 ; billet en ligne, guichet (CB/espèces), à bord sans contact.
#    lametropolemobilite.fr : A1 25 à 50 min ; depuis l'aéroport toutes les 20 min de 20 h à 1 h 40 (1 h 50 du printemps à la Toussaint) ; A2 Aix ↔ aéroport via gare Aix TGV, depuis l'aéroport toutes les 30 min de 5 h 35, dernier retour 0 h 25.
#    marseille-tourisme.com (fiche OT màj 26/11/2026) : 15 € simple, 16 € simple + RTM, 26 € A/R, 12-25 ans 7 €, 6-11 ans 5 €, < 6 ans gratuit ; départ aéroport MP1 ; gare routière Saint-Charles côté rue Honnorat.
#    marseille.aeroport.fr (trains) : LeBus 13 quai 5, ~5 min jusqu'à la gare Vitrolles-Aéroport, 57 A/R par jour, billet à bord ; jusqu'à 73 TER par jour. (taxis) : station devant le terminal 1, 86 taxis 24 h/24, tarif kilométrique préfectoral, 04 42 14 24 44.
#  - aeroportparisbeauvais.com (navette Aérobus) : A01 Porte Maillot 22-24 bd Pershing, dès 1 h 15, jusqu'à 100 A/R/jour, en ligne 17,90 €/29,90 €, enfant 9,90/19,90 €, sur place 18/35 €, départs aéroport toutes les 15-30 min 7 h 30-23 h 30, 20 min après l'atterrissage, attend les derniers vols ;
#    A04 La Villette : en ligne uniquement, dès 1 h 30, jusqu'à 10 A/R, quai 18 parking Indigo Villette Nord, 30 av. Corentin-Cariou. Concordant aerobus.fr (17,90/29,90 Porte Maillot). Prix La Villette contradictoire (15,90 vs 17,90) → non écrit.
#  - strasbourg.aeroport.fr (shuttle train) : ~8 min, jusqu'à 5 trains/h, passerelle couverte, TER seul 3,20 €, billet combiné 4,60 € (24 h bus+tram+TER dans l'Eurométropole) ; fiche horaire jusqu'au 12/12/2026.
#    strasbourg.eu : aéroport à 10 km, 9 min, jusqu'à 4 trains/h ; ticket tram 1,90 € ; cathédrale à 15 min à pied de la gare.
import sys, re; sys.path.insert(0,'/tmp/g')
from winter_gen import build, FR, EN
N=' '
def mrs(l):
    P='../../provence/'
    if l=='fr': return (
 f'<p>Depuis l’aéroport Marseille-Provence, à Marignane, la <strong>navette A1</strong> est la façon la plus simple de rejoindre Marseille{N}: elle mène à la gare Saint-Charles en 25 à 50 minutes selon la circulation, pour 15{N}€. Une autre navette, l’<strong>A2</strong>, file vers Aix-en-Provence. On peut aussi prendre le train depuis la gare voisine de Vitrolles.</p>'
 f'\n<h2>Les solutions en un coup d’œil</h2>'
 f'<table class="tbl"><thead><tr><th>Transport</th><th>Jusqu’à</th><th>Durée</th><th>Prix</th></tr></thead><tbody>'
 f'<tr><td>Navette A1</td><td>gare Saint-Charles (Marseille)</td><td>25 à 50{N}min</td><td>15{N}€ l’aller, 26{N}€ l’aller-retour</td></tr>'
 f'<tr><td>Navette A2</td><td>Aix-en-Provence, par la gare Aix TGV</td><td>selon la circulation</td><td>sur le site de La Métropole Mobilité</td></tr>'
 f'<tr><td>Bus 13 + train TER</td><td>gare Vitrolles-Aéroport, puis TER</td><td>5{N}min de bus, puis le train</td><td>billets séparés</td></tr>'
 f'<tr><td>Taxi</td><td>votre adresse</td><td>selon la circulation</td><td>au compteur (tarif fixé par la préfecture)</td></tr></tbody></table>'
 f'\n<h2>La navette A1, vers Marseille</h2><ul>'
 f'<li><strong>Fréquence</strong>{N}: un bus toutes les 10 minutes de 7{N}h à 20{N}h, toutes les 20 minutes le reste du temps. Une centaine d’allers-retours par jour, dimanches et jours fériés compris.</li>'
 f'<li><strong>Horaires</strong>{N}: premier départ de l’aéroport vers 4{N}h{N}05, derniers départs vers 1{N}h{N}40 du matin (1{N}h{N}50 des vacances de printemps à la Toussaint).</li>'
 f'<li><strong>Prix</strong>{N}: 15{N}€ l’aller, 26{N}€ l’aller-retour, 7{N}€ pour les 12-25 ans, 5{N}€ pour les 6-11 ans, gratuit avant 6 ans. Une formule à 16{N}€ inclut aussi un trajet sur le réseau RTM (métro, tram, bus de Marseille).</li>'
 f'<li><strong>Le billet</strong>{N}: en ligne sur la boutique de l’aéroport, au guichet (carte ou espèces) ou à bord, en payant par carte bancaire sans contact.</li>'
 f'<li><strong>À l’arrivée</strong>{N}: la gare Saint-Charles est desservie par les lignes 1 et 2 du métro{N}; le Vieux-Port est à deux stations par la ligne 1.</li></ul>'
 f'\n<h2>La navette A2, vers Aix-en-Provence</h2><p>Pour <a href="{P}aix-en-provence/">Aix-en-Provence</a>, la navette A2 part de l’aéroport toutes les 30 minutes à partir de 5{N}h{N}35, jusqu’au dernier retour vers 0{N}h{N}25. Elle passe par la gare Aix TGV avant d’arriver à la gare routière d’Aix, en ville.</p>'
 f'\n<h2>Le train, par la gare de Vitrolles</h2><p>La gare Vitrolles-Aéroport-Marseille-Provence est à 5 minutes de l’aérogare par le bus 13 (quai 5 de la gare routière, 57 allers-retours par jour, billet à bord). Jusqu’à 73 trains TER s’y arrêtent chaque jour. Pratique si vous continuez en train{N}; pour le centre de Marseille, la navette A1 reste plus simple. Horaires et prix des trains sur SNCF Connect.</p>'
 f'\n<h2>Le taxi</h2><p>La station de taxis est devant le terminal 1{N}: 86 taxis s’y relaient 24 heures sur 24. Il n’y a pas de forfait{N}: le prix est celui du compteur, au tarif fixé par la préfecture. Paiement en espèces ou par carte.</p>'
 f'\n<h2>Une fois à Marseille</h2><p>Voir notre guide de <a href="{P}marseille/">Marseille</a>, les <a href="{P}calanques/">calanques</a> et, pour une journée grise, <a href="../que-faire-a-marseille-quand-il-pleut/">que faire à Marseille quand il pleut</a>.</p>'
 f'<p class="maj">Horaires et prix relevés le 7{N}décembre 2026 (aéroport Marseille-Provence, La Métropole Mobilité, office de tourisme de Marseille){N}; ils peuvent changer, vérifiez avant de partir.</p>')
    return (
 '<p>From Marseille-Provence airport, in Marignane, the <strong>A1 shuttle bus</strong> is the simplest way into Marseille: it runs to Saint-Charles station in 25 to 50 minutes depending on traffic, for €15. Another shuttle, the <strong>A2</strong>, heads to Aix-en-Provence. You can also take the train from nearby Vitrolles station.</p>'
 '\n<h2>The options at a glance</h2>'
 '<table class="tbl"><thead><tr><th>Transport</th><th>To</th><th>Time</th><th>Fare</th></tr></thead><tbody>'
 '<tr><td>A1 shuttle</td><td>Saint-Charles station (Marseille)</td><td>25 to 50 min</td><td>€15 one way, €26 return</td></tr>'
 '<tr><td>A2 shuttle</td><td>Aix-en-Provence, via Aix TGV station</td><td>depends on traffic</td><td>on the La Métropole Mobilité website</td></tr>'
 '<tr><td>Bus 13 + TER train</td><td>Vitrolles-Aéroport station, then TER</td><td>5 min by bus, then the train</td><td>separate tickets</td></tr>'
 '<tr><td>Taxi</td><td>your address</td><td>depends on traffic</td><td>metered (rate set by the prefecture)</td></tr></tbody></table>'
 '\n<h2>The A1 shuttle, to Marseille</h2><ul>'
 '<li><strong>Frequency</strong>: a bus every 10 minutes from 7 am to 8 pm, every 20 minutes the rest of the time. Around a hundred return trips a day, Sundays and public holidays included.</li>'
 '<li><strong>Hours</strong>: first departure from the airport at about 4:05 am, last departures at about 1:40 am (1:50 am from the spring holidays to All Saints’ Day).</li>'
 '<li><strong>Fares</strong>: €15 one way, €26 return, €7 for ages 12-25, €5 for ages 6-11, free under 6. A €16 option also includes one journey on the RTM network (Marseille metro, tram and buses).</li>'
 '<li><strong>Tickets</strong>: online from the airport shop, at the ticket desk (card or cash) or on board, paying by contactless bank card.</li>'
 '<li><strong>On arrival</strong>: Saint-Charles station is served by metro lines 1 and 2; the Old Port is two stops away on line 1.</li></ul>'
 '\n<h2>The A2 shuttle, to Aix-en-Provence</h2><p>For <a href="../../provence/aix-en-provence/">Aix-en-Provence</a>, the A2 shuttle leaves the airport every 30 minutes from 5:35 am, until the last return at about 12:25 am. It calls at Aix TGV station before reaching Aix bus station, in town.</p>'
 '\n<h2>The train, via Vitrolles station</h2><p>Vitrolles-Aéroport-Marseille-Provence station is 5 minutes from the terminal by bus 13 (platform 5 of the bus station, 57 return trips a day, tickets on board). Up to 73 TER trains stop there every day. Handy if you are carrying on by train; for central Marseille, the A1 shuttle is simpler. Train times and fares on SNCF Connect.</p>'
 '\n<h2>Taxis</h2><p>The taxi rank is outside Terminal 1: 86 taxis work it around the clock. There is no flat fare: you pay the meter, at the rate set by the prefecture. Cash or card.</p>'
 '\n<h2>Once in Marseille</h2><p>See our guides to <a href="../../provence/marseille/">Marseille</a> and the <a href="../../provence/calanques/">calanques</a>, and for a grey day, <a href="../marseille-rainy-day/">things to do in Marseille when it rains</a>.</p>'
 '<p class="maj">Times and fares checked on 7 December 2026 (Marseille-Provence airport, La Métropole Mobilité, Marseille tourist office); they may change, check before you go.</p>')
def bva(l):
    P='../../paris/'
    if l=='fr': return (
 f'<p>L’aéroport de Beauvais-Tillé, où se posent surtout des vols à bas prix, est loin de Paris{N}: comptez au moins 1{N}h{N}15 de route. La solution officielle est la <strong>navette Aérobus</strong>, vers la <strong>porte Maillot</strong> (la plus fréquente) ou vers <strong>La Villette</strong>. Son grand avantage{N}: ses horaires suivent ceux des vols.</p>'
 f'\n<h2>Les deux navettes en un coup d’œil</h2>'
 f'<table class="tbl"><thead><tr><th>Navette</th><th>Arrivée à Paris</th><th>Durée</th><th>Prix adulte</th></tr></thead><tbody>'
 f'<tr><td>A01 Porte Maillot</td><td>22-24 boulevard Pershing (17<sup>e</sup>)</td><td>à partir de 1{N}h{N}15</td><td>17,90{N}€ en ligne, 18{N}€ sur place</td></tr>'
 f'<tr><td>A04 La Villette</td><td>parking du parc de la Villette (19<sup>e</sup>)</td><td>à partir de 1{N}h{N}30</td><td>en ligne uniquement, sur aerobus.fr</td></tr></tbody></table>'
 f'\n<h2>La navette de la porte Maillot</h2><ul>'
 f'<li><strong>Fréquence</strong>{N}: jusqu’à 100 allers-retours par jour. Depuis l’aéroport, un départ toutes les 15 à 30 minutes en moyenne, entre 7{N}h{N}30 et 23{N}h{N}30, prévu une vingtaine de minutes après chaque atterrissage. Les navettes attendent les derniers vols de la journée, même en retard.</li>'
 f'<li><strong>Prix</strong>{N}: en ligne, 17,90{N}€ l’aller et 29,90{N}€ l’aller-retour (9,90{N}€ et 19,90{N}€ pour les 4-11 ans){N}; sur place, 18{N}€ l’aller et 35{N}€ l’aller-retour, enfants compris. Gratuit jusqu’à 3 ans.</li>'
 f'<li><strong>Le billet</strong>{N}: en ligne jusqu’au départ, ou à l’aéroport (espèces ou carte). À la porte Maillot, la billetterie n’accepte que la carte bancaire.</li>'
 f'<li><strong>À l’arrivée</strong>{N}: la porte Maillot est desservie par la ligne 1 du métro (qui file vers les Champs-Élysées, le Louvre et le Marais), les RER C et E et le tram T3b.</li></ul>'
 f'\n<h2>La navette de La Villette</h2><p>Moins fréquente (jusqu’à 10 allers-retours par jour, sans arrêt), elle arrive à la gare routière du parking Indigo Parc de la Villette Nord-Cité des Sciences (niveau 0, quai 18, 30 avenue Corentin-Cariou), près de la ligne 7 du métro et du tram T3b. Le billet s’achète uniquement en ligne et ne vaut que pour la date et l’heure choisies. Pratique pour le nord-est de Paris et <a href="{P}la-villette/">La Villette</a>.</p>'
 f'\n<h2>Pour le retour</h2><p>Depuis Paris, l’aéroport conseille de prendre la navette environ 3{N}h{N}30 avant l’heure du vol. Les départs de la porte Maillot ont lieu entre 3{N}h et 19{N}h{N}30. Pour La Villette, comptez 10 à 15 minutes de plus pour l’embarquement.</p>'
 f'\n<h2>Arrivé par un autre aéroport{N}?</h2><p>Voir <a href="../aeroport-cdg-roissy-paris/">comment aller de Roissy-CDG à Paris</a> et <a href="../aeroport-d-orly-paris/">d’Orly à Paris</a>.</p>'
 f'<p class="maj">Horaires et prix relevés le 7{N}décembre 2026 (aéroport Paris-Beauvais, Aérobus){N}; ils peuvent changer, vérifiez avant de partir.</p>')
    return (
 '<p>Beauvais-Tillé airport, used mainly by low-cost flights, is a long way from Paris: allow at least 1 hr 15 by road. The official option is the <strong>Aérobus shuttle</strong>, to <strong>Porte Maillot</strong> (the most frequent) or to <strong>La Villette</strong>. Its big advantage: the timetable follows the flights.</p>'
 '\n<h2>The two shuttles at a glance</h2>'
 '<table class="tbl"><thead><tr><th>Shuttle</th><th>Arrives in Paris</th><th>Time</th><th>Adult fare</th></tr></thead><tbody>'
 '<tr><td>A01 Porte Maillot</td><td>22-24 boulevard Pershing (17th)</td><td>from 1 hr 15</td><td>€17.90 online, €18 on site</td></tr>'
 '<tr><td>A04 La Villette</td><td>Parc de la Villette car park (19th)</td><td>from 1 hr 30</td><td>online only, on aerobus.fr</td></tr></tbody></table>'
 '\n<h2>The Porte Maillot shuttle</h2><ul>'
 '<li><strong>Frequency</strong>: up to 100 return trips a day. From the airport, a departure every 15 to 30 minutes on average, between 7:30 am and 11:30 pm, scheduled about twenty minutes after each landing. Shuttles wait for the day’s last flights, even when they are late.</li>'
 '<li><strong>Fares</strong>: online, €17.90 one way and €29.90 return (€9.90 and €19.90 for ages 4-11); on site, €18 one way and €35 return, children included. Free up to age 3.</li>'
 '<li><strong>Tickets</strong>: online until departure, or at the airport (cash or card). At Porte Maillot, the ticket office only takes bank cards.</li>'
 '<li><strong>On arrival</strong>: Porte Maillot is served by metro line 1 (which runs to the Champs-Élysées, the Louvre and the Marais), RER C and E and tram T3b.</li></ul>'
 f'\n<h2>The La Villette shuttle</h2><p>Less frequent (up to 10 non-stop return trips a day), it arrives at the bus station of the Indigo Parc de la Villette Nord-Cité des Sciences car park (level 0, platform 18, 30 avenue Corentin-Cariou), near metro line 7 and tram T3b. Tickets are sold online only and are valid only for the date and time chosen. Handy for north-east Paris and <a href="{P}la-villette/">La Villette</a>.</p>'
 '\n<h2>Going back</h2><p>From Paris, the airport advises taking the shuttle about 3 hr 30 before your flight time. Departures from Porte Maillot run between 3 am and 7:30 pm. For La Villette, allow 10 to 15 extra minutes for boarding.</p>'
 '\n<h2>Landing at another airport?</h2><p>See <a href="../cdg-airport-to-paris/">how to get from CDG airport to Paris</a> and <a href="../orly-airport-to-paris/">from Orly to Paris</a>.</p>'
 '<p class="maj">Times and fares checked on 7 December 2026 (Paris-Beauvais airport, Aérobus); they may change, check before you go.</p>')
def sxb(l):
    A='../../alsace/'
    if l=='fr': return (
 f'<p>L’aéroport de Strasbourg-Entzheim, à une dizaine de kilomètres de la ville, a sa propre gare{N}: une <strong>navette ferroviaire</strong> rejoint la gare de Strasbourg en 8 à 9 minutes, pour 3,20{N}€. C’est de loin le plus simple, y compris pendant les marchés de Noël, quand les routes du centre sont chargées.</p>'
 f'\n<h2>Le train, en pratique</h2><ul>'
 f'<li><strong>Accès</strong>{N}: une passerelle couverte relie l’aérogare au quai de la gare «{N}Entzheim-Aéroport{N}», sans sortir sous la pluie.</li>'
 f'<li><strong>Fréquence</strong>{N}: plusieurs trains par heure (jusqu’à cinq, selon l’aéroport). Une nouvelle grille horaire entre en vigueur à la mi-décembre{N}: vérifiez votre train sur SNCF Connect ou TER Grand Est.</li>'
 f'<li><strong>Durée</strong>{N}: 8 à 9 minutes jusqu’à la gare de Strasbourg.</li></ul>'
 f'\n<h2>Quel billet choisir{N}?</h2>'
 f'<table class="tbl"><thead><tr><th>Billet</th><th>Ce qu’il couvre</th><th>Prix</th></tr></thead><tbody>'
 f'<tr><td>Billet TER</td><td>l’aller aéroport → gare de Strasbourg</td><td>3,20{N}€</td></tr>'
 f'<tr><td>Billet combiné 24{N}h</td><td>24 heures de trajets illimités en TER, tram et bus dans l’Eurométropole, aéroport compris</td><td>4,60{N}€</td></tr></tbody></table>'
 f'<p>Le billet combiné se vend aux distributeurs de l’aéroport (carte bancaire acceptée){N}: si vous prenez le tram dans la journée, il est plus avantageux que le billet de train suivi d’un ticket de tram à 1,90{N}€.</p>'
 f'\n<h2>De la gare au centre historique</h2><p>De la gare de Strasbourg, la cathédrale est à une quinzaine de minutes à pied, à travers la Grande Île. Le tram dessert aussi le centre. Le <a href="{A}strasbourg/">Christkindelsmärik</a>, le marché de Noël de la place Broglie, est ouvert jusqu’au 27 décembre{N}: voir <a href="../marches-de-noel-alsace/">les marchés de Noël d’Alsace</a>.</p>'
 f'\n<h2>Une fois à Strasbourg</h2><p>Voir notre guide de <a href="{A}strasbourg/">Strasbourg</a>, et pour une journée grise, <a href="../que-faire-a-strasbourg-quand-il-pleut/">que faire à Strasbourg quand il pleut</a>. <a href="{A}colmar/">Colmar</a> et ses marchés de Noël sont accessibles en train depuis la gare de Strasbourg.</p>'
 f'<p class="maj">Horaires et prix relevés le 7{N}décembre 2026 (aéroport de Strasbourg, Ville et Eurométropole de Strasbourg){N}; ils peuvent changer, vérifiez avant de partir.</p>')
    return (
 '<p>Strasbourg-Entzheim airport, about ten kilometres from the city, has its own station: a <strong>shuttle train</strong> runs to Strasbourg station in 8 to 9 minutes, for €3.20. It is by far the simplest option, including during the Christmas markets, when roads into the centre are busy.</p>'
 '\n<h2>The train in practice</h2><ul>'
 '<li><strong>Access</strong>: a covered footbridge links the terminal with the platform of “Entzheim-Aéroport” station, so you stay dry.</li>'
 '<li><strong>Frequency</strong>: several trains an hour (up to five, according to the airport). A new timetable comes into force in mid-December: check your train on SNCF Connect or TER Grand Est.</li>'
 '<li><strong>Journey time</strong>: 8 to 9 minutes to Strasbourg station.</li></ul>'
 '\n<h2>Which ticket?</h2>'
 '<table class="tbl"><thead><tr><th>Ticket</th><th>What it covers</th><th>Fare</th></tr></thead><tbody>'
 '<tr><td>TER ticket</td><td>one way, airport → Strasbourg station</td><td>€3.20</td></tr>'
 '<tr><td>24-hour combined ticket</td><td>24 hours of unlimited TER, tram and bus travel within the Eurometropole, airport included</td><td>€4.60</td></tr></tbody></table>'
 '<p>The combined ticket is sold at the airport ticket machines (bank cards accepted): if you will use the tram that day, it beats a train ticket plus a €1.90 tram ticket.</p>'
 f'\n<h2>From the station to the old town</h2><p>From Strasbourg station, the cathedral is about fifteen minutes’ walk away, across the Grande Île. Trams also serve the centre. The <a href="{A}strasbourg/">Christkindelsmärik</a>, the Christmas market on Place Broglie, is open until 27 December: see <a href="../alsace-christmas-markets/">Alsace Christmas markets</a>.</p>'
 f'\n<h2>Once in Strasbourg</h2><p>See our guide to <a href="{A}strasbourg/">Strasbourg</a>, and for a grey day, <a href="../strasbourg-rainy-day/">things to do in Strasbourg when it rains</a>. <a href="{A}colmar/">Colmar</a> and its Christmas markets can be reached by train from Strasbourg station.</p>'
 '<p class="maj">Times and fares checked on 7 December 2026 (Strasbourg airport, City and Eurometropole of Strasbourg); they may change, check before you go.</p>')
PM=dict(photo='marseille', og='marseille', date='2026-12-07',
 acts=[({'fr':'provence/marseille','en':'provence/marseille'},0),({'fr':'provence/calanques','en':'provence/calanques'},0)],
 fr=dict(path='idees/aeroport-de-marseille-centre-ville', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De l’aéroport de Marseille au centre',
  title='Aéroport de Marseille - centre-ville : navette A1, prix',
  desc='De l’aéroport Marseille-Provence à la gare Saint-Charles : navette A1 en 25 à 50 min pour 15 €, toutes les 10 min en journée ; navette A2 pour Aix, train, taxi.',
  h1='Comment aller de l’aéroport de Marseille au centre-ville',
  lead='Navette A1 vers la gare Saint-Charles, navette A2 vers Aix, train par Vitrolles ou taxi : les solutions depuis l’aéroport Marseille-Provence, avec durée, prix et horaires.',
  body=mrs('fr'), book_lead='Une fois à Marseille, les visites à réserver.',
  faq=[('Comment aller de l’aéroport de Marseille au centre-ville'+N+'?','Avec la navette A1, qui relie l’aéroport à la gare Saint-Charles en 25 à 50 minutes selon la circulation, pour 15 € l’aller. Un bus part toutes les 10 minutes de 7 h à 20 h.'),
       ('Combien coûte la navette de l’aéroport de Marseille'+N+'?','15 € l’aller, 26 € l’aller-retour, 7 € pour les 12-25 ans, 5 € pour les 6-11 ans, gratuit avant 6 ans.'),
       ('Quels sont les horaires de la navette A1'+N+'?','Premier départ de l’aéroport vers 4 h 05, derniers départs vers 1 h 40 du matin (1 h 50 des vacances de printemps à la Toussaint), toutes les 10 minutes de 7 h à 20 h et toutes les 20 minutes en dehors.'),
       ('Comment aller de l’aéroport de Marseille à Aix-en-Provence'+N+'?','Avec la navette A2, toutes les 30 minutes depuis l’aéroport à partir de 5 h 35, qui passe par la gare Aix TGV avant la gare routière d’Aix.'),
       ('Y a-t-il un forfait taxi entre l’aéroport et Marseille'+N+'?','Non : les taxis de l’aéroport, devant le terminal 1, roulent au compteur, au tarif fixé par la préfecture.')],
  cards_t='Nos guides de Provence', cards=[dict(href='provence/marseille/',photo='marseille',name='Marseille',txt='Le Vieux-Port et Notre-Dame-de-la-Garde.'),dict(href='provence/calanques/',photo='calanques',name='Les calanques',txt='Criques et falaises entre Marseille et Cassis.'),dict(href='provence/aix-en-provence/',photo='aix-en-provence',name='Aix-en-Provence',txt='Le cours Mirabeau, par la navette A2.')]),
 en=dict(path='ideas/marseille-airport-to-city-centre', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Marseille airport to the centre',
  title='Marseille Airport to City Centre: A1 Shuttle, Fares',
  desc='From Marseille-Provence airport to Saint-Charles station: A1 shuttle in 25 to 50 min for €15, every 10 min by day; A2 shuttle to Aix, train, taxi.',
  h1='How to get from Marseille airport to the city centre',
  lead='A1 shuttle to Saint-Charles station, A2 shuttle to Aix, train via Vitrolles or taxi: the options from Marseille-Provence airport, with journey time, fares and hours.',
  body=mrs('en'), book_lead='Once in Marseille, tours to book.',
  faq=[('How do I get from Marseille airport to the city centre?','Take the A1 shuttle, which links the airport with Saint-Charles station in 25 to 50 minutes depending on traffic, for €15 one way. A bus leaves every 10 minutes from 7 am to 8 pm.'),
       ('How much is the Marseille airport shuttle?','€15 one way, €26 return, €7 for ages 12-25, €5 for ages 6-11, free under 6.'),
       ('What are the A1 shuttle hours?','First departure from the airport at about 4:05 am, last departures at about 1:40 am (1:50 am from the spring holidays to All Saints’ Day), every 10 minutes from 7 am to 8 pm and every 20 minutes otherwise.'),
       ('How do I get from Marseille airport to Aix-en-Provence?','Take the A2 shuttle, every 30 minutes from the airport from 5:35 am, which calls at Aix TGV station before Aix bus station.'),
       ('Is there a flat taxi fare between the airport and Marseille?','No: airport taxis, outside Terminal 1, run on the meter, at the rate set by the prefecture.')],
  cards_t='Our Provence guides', cards=[dict(href='provence/marseille/',photo='marseille',name='Marseille',txt='The Old Port and Notre-Dame-de-la-Garde.'),dict(href='provence/calanques/',photo='calanques',name='The calanques',txt='Coves and cliffs between Marseille and Cassis.'),dict(href='provence/aix-en-provence/',photo='aix-en-provence',name='Aix-en-Provence',txt='Cours Mirabeau, on the A2 shuttle.')]))
PB=dict(photo='paris', og='paris', date='2026-12-07',
 acts=[({'fr':'paris/tour-eiffel','en':'paris/eiffel-tower'},0),({'fr':'paris/louvre','en':'paris/louvre'},0)],
 fr=dict(path='idees/aeroport-de-beauvais-paris', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De l’aéroport de Beauvais à Paris',
  title='Aéroport de Beauvais - Paris : navette Aérobus, prix',
  desc='De l’aéroport de Beauvais à Paris : navette Aérobus vers la porte Maillot dès 1 h 15, 17,90 € en ligne, départs calés sur les vols ; navette vers La Villette.',
  h1='Comment aller de l’aéroport de Beauvais à Paris',
  lead='Navette Aérobus vers la porte Maillot ou La Villette : durée, prix, horaires et conseils pour le retour depuis Paris.',
  body=bva('fr'), book_lead='Une fois à Paris, les visites à réserver.',
  faq=[('Comment aller de l’aéroport de Beauvais à Paris'+N+'?','Avec la navette Aérobus, qui relie l’aéroport à la porte Maillot (boulevard Pershing) en 1 h 15 au minimum, selon la circulation. Une autre navette, moins fréquente, va à La Villette.'),
       ('Combien coûte la navette Beauvais - Paris'+N+'?','Pour la porte Maillot : 17,90 € l’aller en ligne (29,90 € l’aller-retour), 18 € sur place. 9,90 € pour les 4-11 ans en ligne, gratuit jusqu’à 3 ans.'),
       ('La navette attend-elle les vols en retard'+N+'?','Oui : les navettes partent environ 20 minutes après l’atterrissage et attendent les derniers vols de la journée, même en retard.'),
       ('Combien de temps avant le vol prendre la navette à Paris'+N+'?','L’aéroport conseille environ 3 h 30 avant l’heure du vol. Les départs de la porte Maillot ont lieu entre 3 h et 19 h 30.'),
       ('Peut-on acheter le billet de la navette La Villette sur place'+N+'?','Non : le billet de la navette de La Villette s’achète uniquement en ligne et ne vaut que pour la date et l’heure choisies.')],
  cards_t='Nos guides de Paris', cards=[dict(href='paris/arc-de-triomphe/',photo='arc-de-triomphe',name='L’Arc de triomphe',txt='À deux stations de métro de la porte Maillot.'),dict(href='paris/la-villette/',photo='la-villette',name='La Villette',txt='Le terminus de la navette A04.'),dict(href='paris/tour-eiffel/',photo='tour-eiffel',name='La tour Eiffel',txt='Horaires, billets et accès.')]),
 en=dict(path='ideas/beauvais-airport-to-paris', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Beauvais airport to Paris',
  title='Beauvais Airport to Paris: Aérobus Shuttle, Fares',
  desc='From Beauvais airport to Paris: Aérobus shuttle to Porte Maillot from 1 hr 15, €17.90 online, departures timed to flights; shuttle to La Villette.',
  h1='How to get from Beauvais airport to Paris',
  lead='Aérobus shuttle to Porte Maillot or La Villette: journey time, fares, hours and tips for the trip back from Paris.',
  body=bva('en'), book_lead='Once in Paris, tours to book.',
  faq=[('How do I get from Beauvais airport to Paris?','Take the Aérobus shuttle, which links the airport with Porte Maillot (boulevard Pershing) in at least 1 hr 15, depending on traffic. Another, less frequent shuttle runs to La Villette.'),
       ('How much is the Beauvais to Paris shuttle?','To Porte Maillot: €17.90 one way online (€29.90 return), €18 on site. €9.90 for ages 4-11 online, free up to age 3.'),
       ('Does the shuttle wait for late flights?','Yes: shuttles leave about 20 minutes after landing and wait for the day’s last flights, even when they are late.'),
       ('How early should I take the shuttle from Paris?','The airport advises about 3 hr 30 before your flight time. Departures from Porte Maillot run between 3 am and 7:30 pm.'),
       ('Can I buy a La Villette shuttle ticket on site?','No: La Villette shuttle tickets are sold online only and are valid only for the date and time chosen.')],
  cards_t='Our Paris guides', cards=[dict(href='paris/arc-de-triomphe/',photo='arc-de-triomphe',name='Arc de Triomphe',txt='Two metro stops from Porte Maillot.'),dict(href='paris/la-villette/',photo='la-villette',name='La Villette',txt='Where the A04 shuttle ends.'),dict(href='paris/eiffel-tower/',photo='tour-eiffel',name='Eiffel Tower',txt='Hours, tickets and access.')]))
PS=dict(photo='strasbourg', og='strasbourg', date='2026-12-07',
 acts=[({'fr':'alsace/strasbourg','en':'alsace/strasbourg'},0),({'fr':'alsace/colmar','en':'alsace/colmar'},0)],
 fr=dict(path='idees/aeroport-de-strasbourg-centre-ville', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De l’aéroport de Strasbourg au centre',
  title='Aéroport de Strasbourg - centre : train en 9 min, 3,20 €',
  desc='De l’aéroport de Strasbourg-Entzheim à la gare : navette ferroviaire en 8 à 9 minutes pour 3,20 €, ou billet combiné train + tram 24 h à 4,60 €.',
  h1='Comment aller de l’aéroport de Strasbourg au centre-ville',
  lead='La navette ferroviaire d’Entzheim, le bon billet (TER ou combiné 24 h) et le chemin de la gare au centre historique et aux marchés de Noël.',
  body=sxb('fr'), book_lead='Une fois à Strasbourg, les visites à réserver.',
  faq=[('Comment aller de l’aéroport de Strasbourg au centre-ville'+N+'?','Avec la navette ferroviaire : la gare est reliée à l’aérogare par une passerelle couverte, et le train rejoint la gare de Strasbourg en 8 à 9 minutes. La cathédrale est ensuite à une quinzaine de minutes à pied.'),
       ('Combien coûte le train de l’aéroport d’Entzheim à Strasbourg'+N+'?','3,20 € l’aller. Le billet combiné à 4,60 € donne en plus 24 heures de trajets illimités en tram, bus et TER dans l’Eurométropole.'),
       ('Où acheter le billet combiné train + tram'+N+'?','Aux distributeurs de l’aéroport, qui acceptent la carte bancaire.'),
       ('Combien de trains entre l’aéroport et Strasbourg'+N+'?','Plusieurs par heure, jusqu’à cinq selon l’aéroport. Une nouvelle grille horaire s’applique à partir de la mi-décembre : vérifiez sur SNCF Connect.')],
  cards_t='Nos guides d’Alsace', cards=[dict(href='alsace/strasbourg/',photo='strasbourg',name='Strasbourg',txt='La cathédrale et le Christkindelsmärik.'),dict(href='alsace/colmar/',photo='colmar',name='Colmar',txt='La Petite Venise et ses marchés de Noël.'),dict(href='alsace/riquewihr/',photo='riquewihr',name='Riquewihr',txt='Le village du vignoble.')]),
 en=dict(path='ideas/strasbourg-airport-to-city-centre', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Strasbourg airport to the centre',
  title='Strasbourg Airport to City Centre: Train in 9 Min',
  desc='From Strasbourg-Entzheim airport to the station: shuttle train in 8 to 9 minutes for €3.20, or a 24-hour train + tram combined ticket for €4.60.',
  h1='How to get from Strasbourg airport to the city centre',
  lead='The Entzheim shuttle train, the right ticket (TER or 24-hour combined) and the way from the station to the old town and the Christmas markets.',
  body=sxb('en'), book_lead='Once in Strasbourg, tours to book.',
  faq=[('How do I get from Strasbourg airport to the city centre?','Take the shuttle train: the station is linked to the terminal by a covered footbridge, and the train reaches Strasbourg station in 8 to 9 minutes. The cathedral is then about fifteen minutes’ walk away.'),
       ('How much is the train from Entzheim airport to Strasbourg?','€3.20 one way. The €4.60 combined ticket also gives 24 hours of unlimited tram, bus and TER travel within the Eurometropole.'),
       ('Where can I buy the train + tram combined ticket?','At the airport ticket machines, which take bank cards.'),
       ('How many trains run between the airport and Strasbourg?','Several an hour, up to five according to the airport. A new timetable applies from mid-December: check on SNCF Connect.')],
  cards_t='Our Alsace guides', cards=[dict(href='alsace/strasbourg/',photo='strasbourg',name='Strasbourg',txt='The cathedral and the Christkindelsmärik.'),dict(href='alsace/colmar/',photo='colmar',name='Colmar',txt='Little Venice and its Christmas markets.'),dict(href='alsace/riquewihr/',photo='riquewihr',name='Riquewihr',txt='The wine village.')]))
for P in (PM,PB,PS):
    for l in ('fr','en'):
        assert len(P[l]['title'])<=58,(l,P[l]['title'],len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,P[l]['desc'],len(P[l]['desc']))
for P in (PM,PB,PS):
    for l in ('fr','en'): print(build(P,l))
