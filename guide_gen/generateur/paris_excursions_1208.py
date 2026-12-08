# « De Paris à Versailles / Disneyland / Fontainebleau » FR+EN (08/12/2026, passage de 13 h 47).
# Sources relevées le 8/12/2026 :
#  iledefrance-mobilites.fr « Les tarifs 2026 » : ticket Métro-Train-RER 2,55 € (réduit 1,30 €), Bus-Tram 2,05 €, Navigo jour 12,30 € toutes zones sauf aéroports.
#  iledefrance-mobilites.fr fiche ticket Métro-Train-RER : valable métro, RER, trains en Île-de-France ; 2 h après validation ; correspondances train/RER/métro mais PAS avec bus/tram ;
#   sur passe Navigo Easy ou téléphone (appli Île-de-France Mobilités).
#  en.versailles-tourisme.com (OT de Versailles) : RER C → Versailles Château Rive Gauche 30-35 min, ~8 min à pied ; ligne L Saint-Lazare → Versailles Rive Droite 25-30 min, ~15 min à pied ;
#   ligne N Montparnasse → Versailles Chantiers 12-25 min, ~20 min à pied ; bus 171 Pont de Sèvres → château.
#  monrercetlignev.transilien.com calendrier travaux : du lundi 16/11 au vendredi 18/12 (sauf week-end et fêtes), trafic interrompu le soir (23 h) entre Javel et Versailles Château RG,
#   dernier départ de Versailles Château RG 22 h 25 ; report ligne N, métro, tram, bus 169 et 171.
#  en.chateauversailles.fr calendrier 24/12/2026 : château 9 h-17 h 30, Trianon 12 h-17 h 30, jardins et parc 8 h-18 h ; château et Trianon fermés lundi, 25/12, 1/01 (jardins ouverts).
#   Gratuit le 1er dimanche nov.-mars, créneau obligatoire : page paris/versailles du guide (relevé nov. 2026).
#  sncf-connect.com article Disneyland (màj 10/04/2025) : RER A 40 min depuis le centre ; certains trains vont à Boissy-Saint-Léger ; correspondances Châtelet-Les Halles, Nation, Gare de Lyon,
#   Auber, Charles-de-Gaulle-Étoile ; TGV Marne-la-Vallée-Chessy. Sortiraparis (màj 7/10/2026) : 35 à 45 min, service jusque vers 0 h 30, TGV depuis CDG 2 en ~10 min.
#   Noël Enchanté 7/11/2026-6/01/2027 et billets datés : page paris/disneyland-paris du guide (relevé 27/11/2026).
#  chateaudefontainebleau.fr « How to get there » : train gare de Lyon → Fontainebleau-Avon, bus 1 direction Les Lilas arrêt « Château » ; oct.-mars 9 h 30-17 h (dernier accès 16 h 15),
#   fermé mardi, 1/01, 1/05, 25/12 ; parc et jardins gratuits. fontainebleau-tourisme.com (màj 16/04/2026) : ligne R, trains vers Montargis, Sens ou Montereau, ~40 min.
import sys, re; sys.path.insert(0,'/tmp/g')
from winter_gen import build, FR, EN
N=' '
SVG='<svg class="bk__i" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 8a2 2 0 0 0 2-2h14a2 2 0 0 0 2 2v2a2 2 0 0 0 0 4v2a2 2 0 0 0-2 2H5a2 2 0 0 0-2-2v-2a2 2 0 0 0 0-4z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="M14 7v10" stroke="currentColor" stroke-width="2" stroke-dasharray="2 2"/></svg>'
def li(t,d,gyg,via,lb1,lb2):
    return (f'<li class="act">\n  <h3 class="act__t">{t}</h3><p class="act__d">{d}</p>\n  <p class="act__btns"><a class="bk bk--gyg" href="{gyg}" rel="sponsored nofollow noopener" target="_blank">{SVG}{lb1}</a>'
            f'<a class="bk bk--via" href="{via}" rel="sponsored nofollow noopener" target="_blank">{lb2}</a></p>\n</li>')
# Liens partenaires repris tels quels des pages paris/disneyland-paris et paris/versailles (campagne renommée).
DIS={'fr':li('Billets Disneyland Paris','Billets datés pour un ou deux parcs, et formules avec le train.',
  'https://www.getyourguide.fr/disneyland-paris-l2603/?partner_id=XMYSXGR&amp;cmp=clicandsite-fr-idees-paris-disneyland-rer-a&amp;utm_medium=online_publisher',
  'https://www.viator.com/fr-FR/tours/Paris/Disneyland-Paris-Express-Tickets-for-Train-and-Parks/d479-6601P4?pid=P00331213&amp;mcid=42383&amp;medium=link&amp;campaign=clicandsite-fr-idees-paris-disneyland-rer-a','Billets','Billet train + parcs'),
     'en':li('Disneyland Paris tickets','Dated tickets for one or two parks, and train-and-park deals.',
  'https://www.getyourguide.com/disneyland-paris-l2603/?partner_id=XMYSXGR&amp;cmp=clicandsite-en-ideas-paris-to-disneyland-rer-a&amp;utm_medium=online_publisher',
  'https://www.viator.com/tours/Paris/Disneyland-Paris-Express-Tickets-for-Train-and-Parks/d479-6601P4?pid=P00331213&amp;mcid=42383&amp;medium=link&amp;campaign=clicandsite-en-ideas-paris-to-disneyland-rer-a','Tickets','Train + park ticket')}
VER2={'fr':li('Visite guidée du château de Versailles','Avec un guide, pour comprendre la galerie des Glaces et les Grands Appartements.',
  'https://www.viator.com/fr-FR/tours/Paris/Golden-Versailles-Palace-and-Garden-Tour/d479-67584P2?pid=P00331213&amp;mcid=42383&amp;medium=link&amp;campaign=clicandsite-fr-idees-paris-versailles-train',
  'https://www.viator.com/fr-FR/tours/Versailles/Versailles-Palace-Tour/d763-5460P10?pid=P00331213&amp;mcid=42383&amp;medium=link&amp;campaign=clicandsite-fr-idees-paris-versailles-train','Château et jardins','Visite guidée'),
      'en':li('Guided tour of the Palace of Versailles','With a guide, to make sense of the Hall of Mirrors and the State Apartments.',
  'https://www.viator.com/tours/Paris/Golden-Versailles-Palace-and-Garden-Tour/d479-67584P2?pid=P00331213&amp;mcid=42383&amp;medium=link&amp;campaign=clicandsite-en-ideas-paris-to-versailles-train',
  'https://www.viator.com/tours/Versailles/Versailles-Palace-Tour/d763-5460P10?pid=P00331213&amp;mcid=42383&amp;medium=link&amp;campaign=clicandsite-en-ideas-paris-to-versailles-train','Palace and gardens','Guided tour')}
TICK_FR=(f'<h2>Quel ticket{N}?</h2><p>Un simple <strong>ticket Métro-Train-RER</strong> suffit{N}: depuis 2025, il coûte le même prix partout en Île-de-France, soit 2,55{N}€ en 2026 (1,30{N}€ en tarif réduit). '
 f'Il est valable 2{N}heures à partir de la validation, avec les correspondances entre métro, RER et trains, mais pas avec les bus. Les tickets en carton n’existent plus{N}: achetez-le sur l’appli Île-de-France Mobilités ou chargez-le sur un passe Navigo Easy aux distributeurs. '
 f'Pour une journée de déplacements, le forfait Navigo Jour coûte 12,30{N}€, toutes zones (hors aéroports).</p>')
TICK_EN=('<h2>Which ticket?</h2><p>A single <strong>Métro-Train-RER ticket</strong> is enough: since 2025 it costs the same everywhere in the Paris region, €2.55 in 2026 (€1.30 reduced fare). '
 'It is valid for 2 hours from validation, with transfers between metro, RER and trains, but not onto buses. Paper tickets no longer exist: buy it in the Île-de-France Mobilités app or load it onto a Navigo Easy pass at a ticket machine. '
 'For a full day of travel, the Navigo Jour day pass costs €12.30, all zones (airports excluded).</p>')
def ver(l):
    if l=='fr':
        P='../../paris/'
        return (
 f'<p>Le <a href="{P}versailles/">château de Versailles</a> est à une demi-heure de Paris en RER C, pour le prix d’un ticket de métro. Trois lignes y mènent, chacune vers une gare différente{N}: voici laquelle prendre, combien de temps prévoir et les pièges de décembre.</p>'
 f'\n<h2>Les trois façons d’y aller en train</h2><table class="tbl"><thead><tr><th>Ligne</th><th>Départ à Paris</th><th>Gare d’arrivée</th><th>Trajet</th><th>À pied jusqu’au château</th></tr></thead><tbody>'
 f'<tr><td><strong>RER C</strong></td><td>Saint-Michel Notre-Dame, Musée d’Orsay, Invalides, Champ de Mars-Tour Eiffel</td><td>Versailles Château Rive Gauche</td><td>30 à 35 min</td><td>environ 8 min</td></tr>'
 f'<tr><td><strong>Ligne L</strong></td><td>Saint-Lazare (ou La Défense)</td><td>Versailles Rive Droite (terminus)</td><td>25 à 30 min</td><td>environ 15 min</td></tr>'
 f'<tr><td><strong>Ligne N</strong></td><td>Montparnasse</td><td>Versailles Chantiers</td><td>12 à 25 min</td><td>environ 20 min</td></tr></tbody></table>'
 f'<p><strong>Le plus simple{N}: le RER C</strong>, qui part du centre et s’arrête au plus près du château. Montez dans un train affichant «{N}Versailles Château Rive Gauche{N}» au terminus{N}: tous les RER C ne vont pas à Versailles. Depuis le sud-ouest de Paris, le <strong>bus 171</strong> relie aussi Pont de Sèvres (métro 9) au pied du château.</p>'
 '\n'+TICK_FR+
 f'\n<h2>Attention en décembre{N}: RER C interrompu le soir</h2><p>Jusqu’au <strong>vendredi 18{N}décembre 2026</strong>, du lundi au vendredi (sauf jours fériés), le RER C est interrompu le soir entre Javel et Versailles Château Rive Gauche pour travaux{N}: le dernier train quitte Versailles Château Rive Gauche à <strong>22{N}h{N}25</strong>. Après, rentrez par la ligne N (Versailles Chantiers) ou les bus 169 et 171. Le château fermant à 17{N}h{N}30, cela ne gêne que les dîners sur place.</p>'
 f'\n<h2>Les horaires du château cet hiver</h2><ul>'
 f'<li><strong>Château{N}:</strong> 9{N}h-17{N}h{N}30{N}; <strong>Trianon</strong>{N}: 12{N}h-17{N}h{N}30{N}; <strong>jardins et parc</strong>{N}: 8{N}h-18{N}h.</li>'
 f'<li><strong>Fermé le lundi</strong>, le 25{N}décembre et le 1er{N}janvier (château et Trianon){N}: les jardins restent ouverts ces jours-là.</li>'
 f'<li>Un <strong>créneau horaire est obligatoire</strong>, même pour les entrées gratuites. De novembre à mars, le château est gratuit pour tous le premier dimanche du mois (le prochain{N}: 3{N}janvier 2027), sur réservation.</li></ul>'
 f'\n<h2>Bon à savoir</h2><ul>'
 f'<li><strong>Arrivez tôt</strong>{N}: le mardi et le dimanche sont les jours les plus chargés, le château étant fermé le lundi.</li>'
 f'<li>Les horaires des trains changent avec le <strong>service annuel du 13{N}décembre</strong>{N}: vérifiez votre train sur l’appli Île-de-France Mobilités ou SNCF Connect.</li>'
 f'<li>Ce que l’on voit au château, les billets et nos conseils{N}: voir notre <a href="{P}versailles/">guide de Versailles</a>. Autres excursions en train{N}: <a href="../paris-fontainebleau-train/">Fontainebleau</a>, <a href="../paris-disneyland-rer-a/">Disneyland Paris</a>.</li></ul>'
 f'<p class="maj">Trajets, tarifs et horaires relevés le 8{N}décembre 2026 auprès d’Île-de-France Mobilités, de Transilien, de l’office de tourisme et du château de Versailles{N}; ils peuvent changer, vérifiez avant de partir.</p>')
    P='../../paris/'
    return (
 f'<p>The <a href="{P}versailles/">Palace of Versailles</a> is half an hour from Paris on the RER C, for the price of a metro ticket. Three lines go there, each to a different station: here is which one to take, how long to allow and what to watch out for in December.</p>'
 '\n<h2>Three ways to get there by train</h2><table class="tbl"><thead><tr><th>Line</th><th>From Paris</th><th>Arrival station</th><th>Journey</th><th>Walk to the palace</th></tr></thead><tbody>'
 '<tr><td><strong>RER C</strong></td><td>Saint-Michel Notre-Dame, Musée d’Orsay, Invalides, Champ de Mars-Tour Eiffel</td><td>Versailles Château Rive Gauche</td><td>30 to 35 min</td><td>about 8 min</td></tr>'
 '<tr><td><strong>Line L</strong></td><td>Saint-Lazare (or La Défense)</td><td>Versailles Rive Droite (terminus)</td><td>25 to 30 min</td><td>about 15 min</td></tr>'
 '<tr><td><strong>Line N</strong></td><td>Montparnasse</td><td>Versailles Chantiers</td><td>12 to 25 min</td><td>about 20 min</td></tr></tbody></table>'
 '<p><strong>The easiest: the RER C</strong>, which leaves from the centre and stops closest to the palace. Board a train showing “Versailles Château Rive Gauche” as its terminus: not every RER C goes to Versailles. From south-west Paris, <strong>bus 171</strong> also runs from Pont de Sèvres (metro 9) to the foot of the palace.</p>'
 '\n'+TICK_EN+
 '\n<h2>December warning: RER C cut in the evening</h2><p>Until <strong>Friday 18 December 2026</strong>, Monday to Friday (except public holidays), the RER C is cut in the evening between Javel and Versailles Château Rive Gauche for engineering works: the last train leaves Versailles Château Rive Gauche at <strong>10.25 pm</strong>. After that, go back on line N (Versailles Chantiers) or buses 169 and 171. As the palace closes at 5.30 pm, this only matters if you stay for dinner.</p>'
 '\n<h2>Palace opening hours this winter</h2><ul>'
 '<li><strong>Palace:</strong> 9 am to 5.30 pm; <strong>Trianon</strong>: 12 noon to 5.30 pm; <strong>gardens and park</strong>: 8 am to 6 pm.</li>'
 '<li><strong>Closed on Mondays</strong>, 25 December and 1 January (palace and Trianon): the gardens stay open on those days.</li>'
 '<li>A <strong>time slot is compulsory</strong>, even for free admission. From November to March, the palace is free for everyone on the first Sunday of the month (next: 3 January 2027), with a booking.</li></ul>'
 '\n<h2>Good to know</h2><ul>'
 '<li><strong>Arrive early</strong>: Tuesday and Sunday are the busiest days, as the palace is closed on Mondays.</li>'
 '<li>Train times change with the <strong>annual timetable of 13 December</strong>: check your train in the Île-de-France Mobilités or SNCF Connect app.</li>'
 f'<li>What to see, tickets and tips: see our <a href="{P}versailles/">Versailles guide</a>. Other day trips by train: <a href="../paris-to-fontainebleau-train/">Fontainebleau</a>, <a href="../paris-to-disneyland-rer-a/">Disneyland Paris</a>.</li></ul>'
 '<p class="maj">Routes, fares and opening hours checked on 8 December 2026 with Île-de-France Mobilités, Transilien, the Versailles tourist office and the Palace of Versailles; they may change, check before you go.</p>')
def dis(l):
    P='../../paris/'
    if l=='fr':
        return (
 f'<p>Pas besoin de navette ni de voiture pour <a href="{P}disneyland-paris/">Disneyland Paris</a>{N}: le RER A va de Paris jusqu’à la gare de Marne-la-Vallée–Chessy, juste devant l’entrée des parcs, en une quarantaine de minutes. Voici où le prendre, quel train choisir et combien ça coûte.</p>'
 f'\n<h2>Le RER A, en un coup d’œil</h2><table class="tbl"><thead><tr><th>Depuis le centre de Paris</th><th></th></tr></thead><tbody>'
 f'<tr><td>Gares de départ</td><td>Charles-de-Gaulle–Étoile, Auber, Châtelet–Les Halles, Gare de Lyon, Nation</td></tr>'
 f'<tr><td>Arrivée</td><td>Marne-la-Vallée–Chessy (terminus), à l’entrée des parcs</td></tr>'
 f'<tr><td>Durée</td><td>environ 40 minutes (35 à 45 selon la gare de départ)</td></tr>'
 f'<tr><td>Prix</td><td>2,55{N}€ l’aller (ticket Métro-Train-RER 2026)</td></tr>'
 f'<tr><td>Derniers trains</td><td>jusque vers 0{N}h{N}30</td></tr></tbody></table>'
 f'<p><strong>Le piège{N}:</strong> à l’est de Paris, le RER A se divise en deux branches. Vérifiez sur les écrans du quai que le train va bien à <strong>Marne-la-Vallée–Chessy</strong>{N}: certains vont à Boissy-Saint-Léger. Il n’y a pas de métro direct{N}: depuis votre hôtel, rejoignez l’une des gares ci-dessus.</p>'
 '\n'+TICK_FR+
 f'<p>Le ticket Métro-Train-RER couvre le métro et le RER A dans la même course, à condition de ne pas sortir des gares (2{N}heures maximum). Un aller-retour coûte donc 5,10{N}€ par adulte{N}; le Navigo Jour à 12,30{N}€ ne devient intéressant que si vous circulez beaucoup le même jour.</p>'
 f'\n<h2>En TGV, depuis l’aéroport ou la province</h2><p>La gare TGV de Marne-la-Vallée–Chessy est au même endroit que la gare du RER. Depuis l’aéroport de Roissy-Charles-de-Gaulle (terminal 2), le TGV y arrive en une dizaine de minutes{N}: il faut alors un billet réservé pour ce train. De nombreuses villes de France (Lille, Lyon, Marseille, Rennes, Nantes, Bordeaux, Strasbourg…) y sont reliées directement. Arrivée à Roissy{N}? Voir aussi <a href="../aeroport-cdg-roissy-paris/">comment aller de Roissy à Paris</a>.</p>'
 f'\n<h2>Bon à savoir cet hiver</h2><ul>'
 f'<li><strong>Noël Enchanté Disney</strong> se tient jusqu’au mercredi 6{N}janvier 2027. Évitez si possible les 24, 25 et 26{N}décembre et le 1er{N}janvier, les jours les plus chargés.</li>'
 f'<li><strong>Les billets sont datés</strong> et ne se vendent pas à l’entrée des parcs, sauf exceptions{N}: achetez-les avant de prendre le RER.</li>'
 f'<li>Les horaires des trains changent avec le <strong>service annuel du 13{N}décembre</strong>{N}; consultez l’appli Île-de-France Mobilités avant de partir, surtout pour le dernier retour après le spectacle du soir.</li>'
 f'<li>Les parcs, les nouveautés 2026 et nos conseils{N}: voir notre <a href="{P}disneyland-paris/">guide de Disneyland Paris</a>. Autres excursions en train{N}: <a href="../paris-versailles-train/">Versailles</a>, <a href="../paris-fontainebleau-train/">Fontainebleau</a>.</li></ul>'
 f'<p class="maj">Trajets et tarifs relevés le 8{N}décembre 2026 auprès d’Île-de-France Mobilités et de SNCF Connect{N}; ils peuvent changer, vérifiez avant de partir.</p>')
    return (
 f'<p>No need for a shuttle or a car to reach <a href="{P}disneyland-paris/">Disneyland Paris</a>: the RER A runs from Paris to Marne-la-Vallée–Chessy station, right in front of the park entrance, in about forty minutes. Here is where to board, which train to take and what it costs.</p>'
 '\n<h2>The RER A at a glance</h2><table class="tbl"><thead><tr><th>From central Paris</th><th></th></tr></thead><tbody>'
 '<tr><td>Boarding stations</td><td>Charles-de-Gaulle–Étoile, Auber, Châtelet–Les Halles, Gare de Lyon, Nation</td></tr>'
 '<tr><td>Arrival</td><td>Marne-la-Vallée–Chessy (terminus), at the park entrance</td></tr>'
 '<tr><td>Journey time</td><td>about 40 minutes (35 to 45 depending on where you board)</td></tr>'
 '<tr><td>Fare</td><td>€2.55 one way (2026 Métro-Train-RER ticket)</td></tr>'
 '<tr><td>Last trains</td><td>until around 12.30 am</td></tr></tbody></table>'
 '<p><strong>The catch:</strong> east of Paris, the RER A splits into two branches. Check on the platform screens that your train is going to <strong>Marne-la-Vallée–Chessy</strong>: some go to Boissy-Saint-Léger instead. There is no direct metro: from your hotel, get to one of the stations above.</p>'
 '\n'+TICK_EN+
 '<p>The Métro-Train-RER ticket covers the metro and the RER A in the same journey, as long as you do not exit the stations (2 hours maximum). A return trip therefore costs €5.10 per adult; the €12.30 Navigo Jour pass only pays off if you travel a lot on the same day.</p>'
 '\n<h2>By TGV, from the airport or elsewhere in France</h2><p>The Marne-la-Vallée–Chessy TGV station is in the same place as the RER station. From Roissy-Charles-de-Gaulle airport (Terminal 2), the TGV gets there in about ten minutes: you then need a ticket booked for that train. Many French cities (Lille, Lyon, Marseille, Rennes, Nantes, Bordeaux, Strasbourg…) have direct trains. Landing at CDG? See also <a href="../cdg-airport-to-paris/">how to get from CDG airport to Paris</a>.</p>'
 '\n<h2>Good to know this winter</h2><ul>'
 '<li><strong>Disney Enchanted Christmas</strong> runs until Wednesday 6 January 2027. If you can, avoid 24, 25 and 26 December and 1 January, the busiest days.</li>'
 '<li><strong>Tickets are dated</strong> and are not sold at the park gates, with some exceptions: buy them before you get on the RER.</li>'
 '<li>Train times change with the <strong>annual timetable of 13 December</strong>; check the Île-de-France Mobilités app before you go, especially for the last train back after the evening show.</li>'
 f'<li>The parks, what is new in 2026 and our tips: see our <a href="{P}disneyland-paris/">Disneyland Paris guide</a>. Other day trips by train: <a href="../paris-to-versailles-train/">Versailles</a>, <a href="../paris-to-fontainebleau-train/">Fontainebleau</a>.</li></ul>'
 '<p class="maj">Routes and fares checked on 8 December 2026 with Île-de-France Mobilités and SNCF Connect; they may change, check before you go.</p>')
def fon(l):
    P='../../paris/'
    if l=='fr':
        return (
 f'<p>Le <a href="{P}fontainebleau/">château de Fontainebleau</a> se rejoint en train depuis la gare de Lyon, en une quarantaine de minutes, puis en bus jusqu’à la grille du château. Une excursion facile à la journée, pour le prix de deux tickets dans chaque sens.</p>'
 f'\n<h2>Le trajet, étape par étape</h2><ol>'
 f'<li><strong>Train ligne R</strong> depuis Paris gare de Lyon, en direction de Montargis, Sens ou Montereau{N}: descendez à <strong>Fontainebleau-Avon</strong>, après une quarantaine de minutes.</li>'
 f'<li><strong>Bus ligne 1</strong>, direction Les Lilas, devant la gare{N}: descendez à l’arrêt <strong>«{N}Château{N}»</strong>.</li></ol>'
 f'\n<h2>Combien ça coûte{N}?</h2><p>La gare de Fontainebleau-Avon est en Île-de-France{N}: le train coûte le prix d’un <strong>ticket Métro-Train-RER, 2,55{N}€</strong> en 2026. Ce ticket ne permet pas de monter dans le bus{N}: il faut en plus un <strong>ticket Bus-Tram à 2,05{N}€</strong>. Comptez donc 4,60{N}€ par trajet et par adulte, 9,20{N}€ l’aller-retour. Avec le forfait <strong>Navigo Jour à 12,30{N}€</strong> (toutes zones, trains et bus), tout est compris, métro jusqu’à la gare de Lyon inclus.</p>'
 f'<p>Les tickets en carton n’existent plus{N}: achetez-les sur l’appli Île-de-France Mobilités ou chargez-les sur un passe Navigo Easy aux distributeurs.</p>'
 f'\n<h2>Les horaires du château cet hiver</h2><ul>'
 f'<li>D’octobre à mars{N}: <strong>9{N}h{N}30-17{N}h</strong>, dernier accès à 16{N}h{N}15.</li>'
 f'<li><strong>Fermé le mardi</strong>, le 25{N}décembre et le 1er{N}janvier. Le parc et les jardins sont gratuits, même le mardi.</li>'
 f'<li>Le château est gratuit pour tous le premier dimanche du mois (sauf juillet et août){N}: le prochain, le 3{N}janvier 2027.</li>'
 f'<li>En décembre et janvier, l’appartement du Pape ne se visite que le week-end et pendant les vacances scolaires.</li></ul>'
 f'\n<h2>Bon à savoir</h2><ul>'
 f'<li>Le <strong>mardi</strong>, jour de fermeture à Fontainebleau, est un bon jour pour <a href="../paris-versailles-train/">Versailles</a>, fermé le lundi.</li>'
 f'<li>Les horaires des trains changent avec le <strong>service annuel du 13{N}décembre</strong>{N}: vérifiez votre train sur l’appli Île-de-France Mobilités ou SNCF Connect, surtout pour le retour.</li>'
 f'<li>L’histoire du château, ce qu’il faut voir et les visites{N}: voir notre <a href="{P}fontainebleau/">guide de Fontainebleau</a>.</li></ul>'
 f'<p class="maj">Trajets, tarifs et horaires relevés le 8{N}décembre 2026 auprès d’Île-de-France Mobilités, du château et de l’office de tourisme de Fontainebleau{N}; ils peuvent changer, vérifiez avant de partir.</p>')
    return (
 f'<p>The <a href="{P}fontainebleau/">Château de Fontainebleau</a> is about forty minutes by train from Gare de Lyon, then a short bus ride to the palace gates. An easy day trip, for the price of two tickets each way.</p>'
 '\n<h2>The journey, step by step</h2><ol>'
 '<li><strong>Line R train</strong> from Paris Gare de Lyon, towards Montargis, Sens or Montereau: get off at <strong>Fontainebleau-Avon</strong>, after about forty minutes.</li>'
 '<li><strong>Bus line 1</strong>, towards Les Lilas, outside the station: get off at the <strong>“Château”</strong> stop.</li></ol>'
 '\n<h2>How much does it cost?</h2><p>Fontainebleau-Avon station is in the Paris region: the train costs one <strong>Métro-Train-RER ticket, €2.55</strong> in 2026. That ticket is not valid on the bus: you also need a <strong>Bus-Tram ticket at €2.05</strong>. So allow €4.60 per adult each way, €9.20 return. With the <strong>Navigo Jour day pass at €12.30</strong> (all zones, trains and buses), everything is covered, including the metro to Gare de Lyon.</p>'
 '<p>Paper tickets no longer exist: buy them in the Île-de-France Mobilités app or load them onto a Navigo Easy pass at a ticket machine.</p>'
 '\n<h2>Palace opening hours this winter</h2><ul>'
 '<li>October to March: <strong>9.30 am to 5 pm</strong>, last entry 4.15 pm.</li>'
 '<li><strong>Closed on Tuesdays</strong>, 25 December and 1 January. The park and gardens are free, even on Tuesdays.</li>'
 '<li>The palace is free for everyone on the first Sunday of the month (except July and August): next one, 3 January 2027.</li>'
 '<li>In December and January, the Pope’s Apartment can only be visited at weekends and during French school holidays.</li></ul>'
 '\n<h2>Good to know</h2><ul>'
 '<li><strong>Tuesday</strong>, when Fontainebleau is closed, is a good day for <a href="../paris-to-versailles-train/">Versailles</a>, which closes on Mondays.</li>'
 '<li>Train times change with the <strong>annual timetable of 13 December</strong>: check your train in the Île-de-France Mobilités or SNCF Connect app, especially for the way back.</li>'
 f'<li>The palace’s history, what to see and tours: see our <a href="{P}fontainebleau/">Fontainebleau guide</a>.</li></ul>'
 '<p class="maj">Routes, fares and opening hours checked on 8 December 2026 with Île-de-France Mobilités, the palace and the Fontainebleau tourist office; they may change, check before you go.</p>')

CP={'fr':[dict(href='paris/versailles/',photo='versailles',name='Versailles',txt='Le château, les jardins et Trianon.'),dict(href='paris/fontainebleau/',photo='fontainebleau',name='Fontainebleau',txt='La demeure des rois, de François Ier à Napoléon.'),dict(href='paris/disneyland-paris/',photo='disneyland-paris',name='Disneyland Paris',txt='Les deux parcs et Noël Enchanté.')],
    'en':[dict(href='paris/versailles/',photo='versailles',name='Versailles',txt='The palace, the gardens and Trianon.'),dict(href='paris/fontainebleau/',photo='fontainebleau',name='Fontainebleau',txt='Home of kings, from Francis I to Napoleon.'),dict(href='paris/disneyland-paris/',photo='disneyland-paris',name='Disneyland Paris',txt='Both parks and Enchanted Christmas.')]}
PV=dict(photo='versailles', og='versailles', date='2026-12-08', acts=[({'fr':'idees/cadeau-de-noel-experience','en':'ideas/christmas-experience-gifts-france'},2)], extra=VER2,
 fr=dict(path='idees/paris-versailles-train', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De Paris à Versailles',
  title='De Paris à Versailles : RER C ou train, prix et durée',
  desc='De Paris au château de Versailles : RER C jusqu’à Versailles Château Rive Gauche en 30 à 35 min, lignes L et N, ticket à 2,55 €, travaux du soir en décembre.',
  h1='Comment aller de Paris à Versailles',
  lead='RER C, ligne L ou ligne N : quelle gare choisir, combien de temps prévoir, quel ticket acheter, et l’interruption du RER C le soir jusqu’au 18 décembre.',
  body=ver('fr'), book_lead='Billets et visites guidées du château.',
  faq=[('Comment aller de Paris au château de Versailles'+N+'?','Le plus simple est le RER C jusqu’à Versailles Château Rive Gauche (30 à 35 minutes), à environ 8 minutes à pied du château. Sinon, ligne L depuis Saint-Lazare ou ligne N depuis Montparnasse.'),
       ('Combien coûte le RER pour Versailles'+N+'?','Un ticket Métro-Train-RER, soit 2,55 € l’aller en 2026, le même prix partout en Île-de-France.'),
       ('Quelle est la gare la plus proche du château de Versailles'+N+'?','Versailles Château Rive Gauche, terminus du RER C, à environ 8 minutes à pied.'),
       ('Le RER C circule-t-il le soir jusqu’à Versailles en décembre'+N+'?','Jusqu’au vendredi 18 décembre 2026, en semaine, il est interrompu le soir entre Javel et Versailles : dernier départ de Versailles Château Rive Gauche à 22 h 25.'),
       ('Le château de Versailles est-il ouvert le lundi'+N+'?','Non, le château et Trianon sont fermés le lundi, ainsi que le 25 décembre et le 1er janvier. Les jardins restent ouverts.')],
  cards_t='Excursions depuis Paris', cards=CP['fr']),
 en=dict(path='ideas/paris-to-versailles-train', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Paris to Versailles',
  title='Paris to Versailles by RER C or Train: Times, Fares',
  desc='Paris to the Palace of Versailles: RER C to Versailles Château Rive Gauche in 30-35 min, lines L and N, a €2.55 ticket, and December evening works.',
  h1='How to get from Paris to Versailles',
  lead='RER C, line L or line N: which station to choose, how long it takes, which ticket to buy, and the evening RER C closure until 18 December.',
  body=ver('en'), book_lead='Palace tickets and guided tours.',
  faq=[('How do I get from Paris to the Palace of Versailles?','The easiest way is the RER C to Versailles Château Rive Gauche (30 to 35 minutes), about 8 minutes’ walk from the palace. Otherwise, line L from Saint-Lazare or line N from Montparnasse.'),
       ('How much is the RER to Versailles?','One Métro-Train-RER ticket, €2.55 one way in 2026, the same price anywhere in the Paris region.'),
       ('Which station is closest to the Palace of Versailles?','Versailles Château Rive Gauche, the RER C terminus, about 8 minutes’ walk away.'),
       ('Does the RER C run to Versailles in the evening in December?','Until Friday 18 December 2026, on weekdays, it is cut in the evening between Javel and Versailles: last departure from Versailles Château Rive Gauche at 10.25 pm.'),
       ('Is the Palace of Versailles open on Mondays?','No, the palace and Trianon are closed on Mondays, as well as on 25 December and 1 January. The gardens stay open.')],
  cards_t='Day trips from Paris', cards=CP['en']))
PD=dict(photo='disneyland-paris', og='disneyland-paris', date='2026-12-08', acts=[], extra=DIS,
 fr=dict(path='idees/paris-disneyland-rer-a', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De Paris à Disneyland',
  title='De Paris à Disneyland en RER A : durée, prix, gares',
  desc='De Paris à Disneyland Paris en RER A : environ 40 minutes jusqu’à Marne-la-Vallée–Chessy, ticket à 2,55 €, gares de départ et le piège de la branche Boissy.',
  h1='Comment aller de Paris à Disneyland en RER A',
  lead='Où prendre le RER A, quel train choisir pour ne pas finir à Boissy-Saint-Léger, combien coûte le trajet et comment venir de Roissy en TGV.',
  body=dis('fr'), book_lead='Billets pour les parcs, à acheter avant de partir.',
  faq=[('Combien de temps faut-il en RER de Paris à Disneyland'+N+'?','Environ 40 minutes depuis le centre de Paris, 35 à 45 selon la gare de départ, jusqu’à Marne-la-Vallée–Chessy.'),
       ('Combien coûte le RER A pour Disneyland'+N+'?','Un ticket Métro-Train-RER, soit 2,55 € l’aller en 2026 (5,10 € l’aller-retour).'),
       ('Où prendre le RER A pour Disneyland'+N+'?','À Charles-de-Gaulle–Étoile, Auber, Châtelet–Les Halles, Gare de Lyon ou Nation, dans un train allant à Marne-la-Vallée–Chessy (et non Boissy-Saint-Léger).'),
       ('Peut-on aller de Roissy à Disneyland en train'+N+'?','Oui, en TGV depuis la gare de l’aéroport (terminal 2), en une dizaine de minutes, avec un billet réservé pour ce train.')],
  cards_t='Excursions depuis Paris', cards=CP['fr']),
 en=dict(path='ideas/paris-to-disneyland-rer-a', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Paris to Disneyland',
  title='Paris to Disneyland by RER A: Journey Time and Fare',
  desc='Paris to Disneyland Paris by RER A: about 40 minutes to Marne-la-Vallée–Chessy, a €2.55 ticket, where to board and the Boissy branch to avoid.',
  h1='How to get from Paris to Disneyland by RER A',
  lead='Where to catch the RER A, which train to take so you do not end up in Boissy-Saint-Léger, what it costs and how to come from CDG by TGV.',
  body=dis('en'), book_lead='Park tickets, to buy before you go.',
  faq=[('How long is the RER from Paris to Disneyland?','About 40 minutes from central Paris, 35 to 45 depending on where you board, to Marne-la-Vallée–Chessy.'),
       ('How much is the RER A to Disneyland?','One Métro-Train-RER ticket, €2.55 one way in 2026 (€5.10 return).'),
       ('Where do I catch the RER A to Disneyland?','At Charles-de-Gaulle–Étoile, Auber, Châtelet–Les Halles, Gare de Lyon or Nation, on a train bound for Marne-la-Vallée–Chessy (not Boissy-Saint-Léger).'),
       ('Can I get from CDG airport to Disneyland by train?','Yes, by TGV from the airport station (Terminal 2), in about ten minutes, with a ticket booked for that train.')],
  cards_t='Day trips from Paris', cards=CP['en']))
PF=dict(photo='fontainebleau', og='fontainebleau', date='2026-12-08', acts=[({'fr':'paris/fontainebleau','en':'paris/fontainebleau'},0)],
 fr=dict(path='idees/paris-fontainebleau-train', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De Paris à Fontainebleau',
  title='De Paris à Fontainebleau en train : ligne R et bus 1',
  desc='De Paris au château de Fontainebleau : train ligne R depuis la gare de Lyon (40 min) puis bus 1, 4,60 € le trajet. Horaires d’hiver, jours de fermeture.',
  h1='Comment aller de Paris à Fontainebleau en train',
  lead='Train depuis la gare de Lyon, bus jusqu’au château, tickets à prévoir et horaires d’hiver : l’excursion à Fontainebleau sans voiture.',
  body=fon('fr'), book_lead='Excursions et visites de Fontainebleau.',
  faq=[('Comment aller de Paris au château de Fontainebleau'+N+'?','En train ligne R depuis la gare de Lyon jusqu’à Fontainebleau-Avon (environ 40 minutes), puis bus 1 direction Les Lilas jusqu’à l’arrêt Château.'),
       ('Combien coûte le train pour Fontainebleau'+N+'?','Un ticket Métro-Train-RER à 2,55 € pour le train, plus un ticket Bus-Tram à 2,05 € pour le bus : 4,60 € par trajet. Le Navigo Jour à 12,30 € couvre tout.'),
       ('Le château de Fontainebleau est-il ouvert le mardi'+N+'?','Non, il est fermé le mardi, ainsi que le 25 décembre et le 1er janvier. Le parc et les jardins restent gratuits et ouverts.'),
       ('Quels sont les horaires du château de Fontainebleau en hiver'+N+'?','D’octobre à mars, de 9 h 30 à 17 h, dernier accès à 16 h 15.')],
  cards_t='Excursions depuis Paris', cards=CP['fr']),
 en=dict(path='ideas/paris-to-fontainebleau-train', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Paris to Fontainebleau',
  title='Paris to Fontainebleau by Train: Line R and Bus 1',
  desc='Paris to the Château de Fontainebleau: line R train from Gare de Lyon (40 min), bus 1 to the Château stop, €4.60 each way. Winter hours and closing days.',
  h1='How to get from Paris to Fontainebleau by train',
  lead='Train from Gare de Lyon, bus to the palace, which tickets you need and winter opening hours: Fontainebleau without a car.',
  body=fon('en'), book_lead='Fontainebleau day trips and tours.',
  faq=[('How do I get from Paris to the Château de Fontainebleau?','Take a line R train from Gare de Lyon to Fontainebleau-Avon (about 40 minutes), then bus 1 towards Les Lilas to the Château stop.'),
       ('How much is the train to Fontainebleau?','One €2.55 Métro-Train-RER ticket for the train, plus a €2.05 Bus-Tram ticket for the bus: €4.60 each way. The €12.30 Navigo Jour pass covers everything.'),
       ('Is the Château de Fontainebleau open on Tuesdays?','No, it is closed on Tuesdays, as well as on 25 December and 1 January. The park and gardens stay open and free.'),
       ('What are the winter opening hours of the Château de Fontainebleau?','From October to March, 9.30 am to 5 pm, last entry 4.15 pm.')],
  cards_t='Day trips from Paris', cards=CP['en']))
for P in (PV,PD,PF):
    for l in ('fr','en'):
        assert len(P[l]['title'])<=58,(l,P[l]['title'],len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,P[l]['desc'],len(P[l]['desc']))
for P in (PV,PD,PF):
    for l in ('fr','en'):
        out=build(P,l)
        if P.get('extra'):
            ex=P['extra'][l]
            if 'getyourguide' not in ex: ex=ex.replace('class="bk bk--gyg"','class="bk bk--via"').replace(SVG,'')
            s=open(out).read(); i=s.index('<ul class="acts">')+len('<ul class="acts">'); s=s[:i]+ex+s[i:]; open(out,'w').write(s)
        print(out)
