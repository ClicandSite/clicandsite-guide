# « De Paris au Mont-Saint-Michel » et « De Bordeaux à Saint-Émilion » FR+EN (08/12/2026, passage de 19 h 47).
# Sources relevées le 8/12/2026 :
#  sncf-connect.com Paris → Rennes : 23 trajets/j, 1 h 52 en moyenne, 1 h 25 le plus rapide, 6 h 48 → 21 h 15, dès 10 €, Montparnasse (et Austerlitz), OUIGO / TGV INOUI.
#  sncf-connect.com Paris → Le Mont-Saint-Michel : 2 trajets/j (train jusqu'à Pontorson–Mont-Saint-Michel via Rennes, TER), 2 h 57 le plus rapide, dès 28 € ; ex. 9/12 8 h 43 → 12 h 14.
#  sncf-connect.com Rennes → Pontorson : 2 TER/j, ~48 min (11 h 26, 17 h 57 le 9/12).
#  keolis-armor.com « La gamme tarifaire » (chargée le 8/12) : Rennes ↔ Mont 15 € aller / 25 € A/R ; -26 ans 12 € / 20 € ; -4 ans gratuit ; combiné 25 €/20 €.
#  keolis-armor.com « Going to Mont Saint-Michel » : 2 lignes directes (Rennes, Saint-Malo), brochure du 2/11/2026 au 28/03/2027 ; réservation destination-montsaintmichel.com.
#  montsaintmichel.com/getting-there (màj 13/11/2026) : car Rennes ~1 h 15 depuis la gare routière (sortie Nord), 2 allers-retours/j 7 j/7 du 2/11/2026 au 28/03/2027.
#  ot-montsaintmichel.com « by bus and coach » (màj 17/10/2026) : bus Pontorson gare ↔ Mont (9 km), arrêt « Le Mont Saint-Michel », navette Le Passeur gratuite au moins 7 h 30-23 h.
#  montsaintmichel.gouv.fr fiche horaires Pontorson (30/03-11/10/2026) : 4,30 € le trajet, paiement au conducteur (espèces ou CB), ~27 min. (horaires d'hiver non relus → non écrits)
#  Abbaye : page normandie/mont-saint-michel du guide (relevé 18/11/2026).
#  sncf-connect.com Bordeaux → Saint-Émilion : 16 trajets/j, 32 min en moyenne, 29 min le plus rapide, 5 h 50 → 21 h 34, dès 6 €, direct, arrêts Cenon et Libourne, TER remboursables jusqu'à la veille.
#  saint-emilion-tourisme.com « Saint-Émilion en hiver » : OT nov.-début février mer.-dim. 10 h 30-12 h 30 / 14 h-17 h, tous les jours pendant les vacances de Noël, fermé le 25/12 ;
#   église monolithe en visite guidée seulement, sur réservation, ~1 h ; Tour du Roy à partir du 6/02 (week-ends) ; Château du Jour 2 à 4 visites/j sans réservation.
import sys, re; sys.path.insert(0,'/tmp/g')
from winter_gen import build
N=' '
SVG='<svg class="bk__i" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 8a2 2 0 0 0 2-2h14a2 2 0 0 0 2 2v2a2 2 0 0 0 0 4v2a2 2 0 0 0-2 2H5a2 2 0 0 0-2-2v-2a2 2 0 0 0 0-4z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="M14 7v10" stroke="currentColor" stroke-width="2" stroke-dasharray="2 2"/></svg>'
def li(t,d,a,b,lb1,lb2):
    return (f'<li class="act">\n  <h3 class="act__t">{t}</h3><p class="act__d">{d}</p>\n  <p class="act__btns"><a class="bk bk--via" href="{a}" rel="sponsored nofollow noopener" target="_blank">{lb1}</a>'
            f'<a class="bk bk--via" href="{b}" rel="sponsored nofollow noopener" target="_blank">{lb2}</a></p>\n</li>')
# Liens Viator repris tels quels de aquitaine/saint-emilion (campagne renommée).
SE={'fr':li('Saint-Émilion en petit groupe depuis Bordeaux','Transport, visite du village et dégustations, sans voiture.',
  'https://www.viator.com/fr-FR/tours/Bordeaux/Small-Group-St-Emilion-Half-Day-Trip-from-Bordeaux/d468-2016EMILION?pid=P00331213&amp;mcid=42383&amp;medium=link&amp;campaign=clicandsite-fr-idees-bordeaux-saint-emilion-train',
  'https://www.viator.com/fr-FR/tours/Bordeaux/Small-group-Saint-Emilion-Food-and-Wine-Tour-with-Tasting-from-Bordeaux/d468-37869P1?pid=P00331213&amp;mcid=42383&amp;medium=link&amp;campaign=clicandsite-fr-idees-bordeaux-saint-emilion-train','Demi-journée','Vins et gastronomie'),
    'en':li('Small-group Saint-Émilion trip from Bordeaux','Transport, a village visit and tastings, no car needed.',
  'https://www.viator.com/tours/Bordeaux/Small-Group-St-Emilion-Half-Day-Trip-from-Bordeaux/d468-2016EMILION?pid=P00331213&amp;mcid=42383&amp;medium=link&amp;campaign=clicandsite-en-ideas-bordeaux-to-saint-emilion-train',
  'https://www.viator.com/tours/Bordeaux/Small-group-Saint-Emilion-Food-and-Wine-Tour-with-Tasting-from-Bordeaux/d468-37869P1?pid=P00331213&amp;mcid=42383&amp;medium=link&amp;campaign=clicandsite-en-ideas-bordeaux-to-saint-emilion-train','Half day','Food and wine')}

def msm(l):
    if l=='fr':
        P='../../normandie/mont-saint-michel/'
        return (
 f'<p>Le <a href="{P}">Mont-Saint-Michel</a> n’a pas de gare{N}: depuis Paris, on y va en train jusqu’à Rennes ou Pontorson, puis en car. Comptez 3 à 4{N}heures de trajet. Voici les deux itinéraires, leurs prix et ce qu’il faut savoir cet hiver.</p>'
 f'\n<h2>Les deux itinéraires en train</h2><table class="tbl"><thead><tr><th></th><th>Par Rennes + car direct</th><th>Par Pontorson + bus local</th></tr></thead><tbody>'
 f'<tr><td>1re étape</td><td>TGV ou OUIGO Paris-Montparnasse → Rennes (1{N}h{N}25 à 2{N}h)</td><td>Paris → Rennes, puis TER Rennes → Pontorson–Mont-Saint-Michel (environ 50{N}min)</td></tr>'
 f'<tr><td>2e étape</td><td>Car Keolis Rennes → Mont-Saint-Michel, environ 1{N}h{N}15</td><td>Bus Pontorson → Mont-Saint-Michel (9{N}km), environ 30{N}min</td></tr>'
 f'<tr><td>Fréquence en hiver</td><td>2 allers-retours par jour, 7{N}jours sur 7</td><td>2 trains par jour depuis Paris avec correspondance</td></tr>'
 f'<tr><td>Prix</td><td>Train dès 10{N}€ + car 15{N}€ (12{N}€ moins de 26 ans)</td><td>Train dès 28{N}€ + bus 4,30{N}€</td></tr></tbody></table>'
 f'\n<h2>Par Rennes{N}: le plus simple</h2><p>Paris-Montparnasse → Rennes{N}: 23{N}trains par jour, de 6{N}h{N}48 à 21{N}h{N}15, en 1{N}h{N}52 en moyenne (1{N}h{N}25 pour les plus rapides), à partir de 10{N}€ en OUIGO ou TGV INOUI. '
 f'À Rennes, prenez la <strong>sortie Nord</strong> de la gare et suivez la gare routière{N}: le <strong>car direct Keolis</strong> y part pour le Mont-Saint-Michel. Du 2{N}novembre 2026 au 28{N}mars 2027, il fait <strong>deux allers-retours par jour, tous les jours</strong>, en 1{N}h{N}15 environ.</p>'
 f'<ul><li><strong>Prix du car{N}:</strong> 15{N}€ l’aller, 25{N}€ l’aller-retour{N}; 12{N}€ et 20{N}€ pour les moins de 26{N}ans{N}; gratuit avant 4{N}ans.</li>'
 f'<li>Avec deux départs seulement, <strong>réservez</strong> votre place (site Destination Mont-Saint-Michel) et calez votre TGV sur l’horaire du car, à l’aller comme au retour.</li></ul>'
 f'\n<h2>Par Pontorson{N}: le train presque jusqu’au bout</h2><p>SNCF Connect propose 2{N}trajets par jour de Paris à la gare de <strong>Pontorson–Mont-Saint-Michel</strong>, avec changement à Rennes, en 2{N}h{N}57 au plus vite et à partir de 28{N}€. Exemple pour le 9{N}décembre{N}: départ de Montparnasse à 8{N}h{N}43, arrivée à Pontorson à 12{N}h{N}14. '
 f'Un bus local relie ensuite la gare au Mont (9{N}km, une trentaine de minutes){N}: <strong>4,30{N}€ le trajet</strong>, à payer au conducteur en espèces ou par carte. Ses horaires changent selon la saison{N}: vérifiez-les auprès de l’office de tourisme du Mont avant de partir.</p>'
 f'\n<h2>À l’arrivée{N}: la navette Le Passeur</h2><p>Les cars et bus s’arrêtent près de l’office de tourisme, sur le continent. De là, la navette <strong>Le Passeur</strong>, gratuite, vous dépose à environ 350{N}mètres de l’entrée du Mont en une douzaine de minutes{N}; elle circule au moins de 7{N}h{N}30 à 23{N}h. On peut aussi marcher (comptez 45{N}minutes).</p>'
 f'\n<h2>L’abbaye cet hiver</h2><ul>'
 f'<li>Ouverte tous les jours de <strong>9{N}h{N}30 à 18{N}h</strong> (dernière entrée 17{N}h) jusqu’au 30{N}avril{N}; <strong>fermée le 25{N}décembre et le 1er{N}janvier</strong>.</li>'
 f'<li>Billet{N}: 13{N}€ en basse saison, gratuit pour les moins de 18{N}ans et les 18-25{N}ans de l’Union européenne. Gratuit pour tous le premier dimanche du mois, de novembre à mars.</li>'
 f'<li>Le village et les remparts sont en accès libre.</li></ul>'
 f'\n<h2>Bon à savoir</h2><ul>'
 f'<li><strong>Dans la journée{N}?</strong> C’est faisable, mais serré en hiver{N}: avec deux cars par jour, vous aurez quelques heures sur place. Une nuit à Rennes, à Pontorson ou au pied du Mont rend la visite plus agréable.</li>'
 f'<li>Les horaires des trains changent avec le <strong>service annuel du 13{N}décembre</strong>{N}: vérifiez votre trajet sur SNCF Connect.</li>'
 f'<li>Une excursion organisée depuis Paris évite les correspondances{N}: transport et souvent billet de l’abbaye compris.</li>'
 f'<li>L’abbaye, la marée et nos conseils{N}: voir notre <a href="{P}">guide du Mont-Saint-Michel</a>.</li></ul>'
 f'<p class="maj">Trajets, tarifs et horaires relevés le 8{N}décembre 2026 auprès de SNCF Connect, de Keolis Armor et de l’office de tourisme du Mont-Saint-Michel{N}; ils peuvent changer, vérifiez avant de partir.</p>')
    P='../../normandy/mont-saint-michel/'
    return (
 f'<p><a href="{P}">Mont-Saint-Michel</a> has no railway station: from Paris, you take a train to Rennes or Pontorson, then a coach. Allow 3 to 4 hours. Here are the two routes, their prices and what to know this winter.</p>'
 '\n<h2>Two routes by train</h2><table class="tbl"><thead><tr><th></th><th>Via Rennes + direct coach</th><th>Via Pontorson + local bus</th></tr></thead><tbody>'
 '<tr><td>Step 1</td><td>TGV or OUIGO Paris-Montparnasse → Rennes (1 h 25 to 2 h)</td><td>Paris → Rennes, then TER Rennes → Pontorson–Mont-Saint-Michel (about 50 min)</td></tr>'
 '<tr><td>Step 2</td><td>Keolis coach Rennes → Mont-Saint-Michel, about 1 h 15</td><td>Bus Pontorson → Mont-Saint-Michel (9 km), about 30 min</td></tr>'
 '<tr><td>Winter frequency</td><td>2 return trips a day, 7 days a week</td><td>2 trains a day from Paris with a connection</td></tr>'
 '<tr><td>Price</td><td>Train from €10 + coach €15 (€12 under 26)</td><td>Train from €28 + bus €4.30</td></tr></tbody></table>'
 '\n<h2>Via Rennes: the easiest</h2><p>Paris-Montparnasse → Rennes: 23 trains a day, from 6.48 am to 9.15 pm, taking 1 h 52 on average (1 h 25 for the fastest), from €10 on OUIGO or TGV INOUI. '
 'In Rennes, take the station’s <strong>north exit</strong> (Sortie Nord) and follow signs to the bus station: the <strong>direct Keolis coach</strong> to Mont-Saint-Michel leaves from there. From 2 November 2026 to 28 March 2027, it runs <strong>two return trips a day, every day</strong>, taking about 1 h 15.</p>'
 '<ul><li><strong>Coach fare:</strong> €15 one way, €25 return; €12 and €20 for under-26s; free under 4.</li>'
 '<li>With only two departures, <strong>book</strong> your seat (Destination Mont-Saint-Michel website) and time your TGV to the coach, both ways.</li></ul>'
 '\n<h2>Via Pontorson: the train almost all the way</h2><p>SNCF Connect lists 2 journeys a day from Paris to <strong>Pontorson–Mont-Saint-Michel</strong> station, changing in Rennes, in 2 h 57 at best and from €28. Example for 9 December: leave Montparnasse at 8.43 am, arrive in Pontorson at 12.14 pm. '
 'A local bus then runs from the station to the Mont (9 km, about thirty minutes): <strong>€4.30 per trip</strong>, paid to the driver in cash or by card. Its timetable changes with the season: check it with the Mont-Saint-Michel tourist office before you go.</p>'
 '\n<h2>On arrival: the Le Passeur shuttle</h2><p>Coaches and buses stop near the tourist office, on the mainland. From there, the free <strong>Le Passeur</strong> shuttle drops you about 350 metres from the Mont’s entrance in around twelve minutes; it runs at least from 7.30 am to 11 pm. You can also walk (allow 45 minutes).</p>'
 '\n<h2>The abbey this winter</h2><ul>'
 '<li>Open daily <strong>9.30 am to 6 pm</strong> (last entry 5 pm) until 30 April; <strong>closed on 25 December and 1 January</strong>.</li>'
 '<li>Ticket: €13 in low season, free for under-18s and for 18-25s from the European Union. Free for everyone on the first Sunday of the month, November to March.</li>'
 '<li>The village and the ramparts are free to explore.</li></ul>'
 '\n<h2>Good to know</h2><ul>'
 '<li><strong>As a day trip?</strong> It can be done, but it is tight in winter: with two coaches a day, you get a few hours on site. A night in Rennes, Pontorson or at the foot of the Mont makes the visit more relaxed.</li>'
 '<li>Train times change with the <strong>annual timetable of 13 December</strong>: check your journey on SNCF Connect.</li>'
 '<li>An organised day trip from Paris saves you the connections: transport and often the abbey ticket included.</li>'
 f'<li>The abbey, the tides and our tips: see our <a href="{P}">Mont-Saint-Michel guide</a>.</li></ul>'
 '<p class="maj">Routes, fares and times checked on 8 December 2026 with SNCF Connect, Keolis Armor and the Mont-Saint-Michel tourist office; they may change, check before you go.</p>')

def sem(l):
    P='../../aquitaine/'
    if l=='fr':
        return (
 f'<p><a href="{P}saint-emilion/">Saint-Émilion</a> est à une demi-heure de <a href="{P}bordeaux/">Bordeaux</a> en TER direct, à partir de 6{N}€. Pas besoin de voiture{N}: voici les horaires, le chemin depuis la gare et ce qui est ouvert au village en hiver.</p>'
 f'\n<h2>Le train, en un coup d’œil</h2><table class="tbl"><tbody>'
 f'<tr><td>Départ</td><td>Bordeaux-Saint-Jean (trams C et D)</td></tr>'
 f'<tr><td>Arrivée</td><td>gare de Saint-Émilion, en contrebas des vignes</td></tr>'
 f'<tr><td>Durée</td><td>32{N}minutes en moyenne, 29 pour les plus rapides, sans changement (arrêts à Cenon et Libourne)</td></tr>'
 f'<tr><td>Fréquence</td><td>16 trains par jour, de 5{N}h{N}50 à 21{N}h{N}34 au départ de Bordeaux</td></tr>'
 f'<tr><td>Prix</td><td>à partir de 6{N}€ l’aller</td></tr></tbody></table>'
 f'<p>Le billet TER se prend sur SNCF Connect ou aux distributeurs de la gare{N}; il est remboursable jusqu’à la veille du départ.</p>'
 f'\n<h2>De la gare au village</h2><p>La gare est au milieu des vignes{N}: le village est à une <strong>vingtaine de minutes à pied</strong>, en montée, par une petite route. Prévoyez de bonnes chaussures{N}: les ruelles pavées du village sont raides et glissantes par temps de pluie.</p>'
 f'\n<h2>Ce qui est ouvert en hiver</h2><ul>'
 f'<li><strong>Office de tourisme{N}:</strong> de novembre à début février, du mercredi au dimanche, 10{N}h{N}30-12{N}h{N}30 et 14{N}h-17{N}h{N}; <strong>tous les jours pendant les vacances de Noël</strong>, sauf le 25{N}décembre (fermé). Ouvert 7{N}jours sur 7 à partir du 6{N}février.</li>'
 f'<li><strong>Église monolithe{N}:</strong> uniquement en visite guidée (environ une heure), à réserver à l’avance, aux heures d’ouverture de l’office de tourisme.</li>'
 f'<li><strong>Tour du Roy{N}:</strong> fermée en hiver, réouverture le week-end à partir du 6{N}février.</li>'
 f'<li><strong>Châteaux viticoles{N}:</strong> la plupart reçoivent sur rendez-vous{N}; certains, comme le Château du Jour, proposent deux à quatre visites par jour sans réservation.</li></ul>'
 f'\n<h2>Bon à savoir</h2><ul>'
 f'<li><strong>Évitez le lundi et le mardi</strong> hors vacances{N}: l’accueil de l’office de tourisme est fermé, donc pas de visite de l’église monolithe.</li>'
 f'<li>Les horaires des trains changent avec le <strong>service annuel du 13{N}décembre</strong>{N}: vérifiez le dernier retour sur SNCF Connect.</li>'
 f'<li>Sans réservation de dégustation, une excursion organisée depuis Bordeaux combine transport, village et châteaux.</li>'
 f'<li>Que voir au village{N}: voir notre <a href="{P}saint-emilion/">guide de Saint-Émilion</a>. Un dimanche à Bordeaux{N}? Voir <a href="../que-faire-a-bordeaux-le-dimanche/">que faire à Bordeaux le dimanche</a>.</li></ul>'
 f'<p class="maj">Trajets et tarifs relevés le 8{N}décembre 2026 sur SNCF Connect{N}; horaires d’hiver relevés auprès de l’office de tourisme de Saint-Émilion{N}; ils peuvent changer, vérifiez avant de partir.</p>')
    return (
 f'<p><a href="{P}saint-emilion/">Saint-Émilion</a> is half an hour from <a href="{P}bordeaux/">Bordeaux</a> by direct TER train, from €6. No car needed: here are the times, the walk from the station and what is open in the village in winter.</p>'
 '\n<h2>The train at a glance</h2><table class="tbl"><tbody>'
 '<tr><td>From</td><td>Bordeaux-Saint-Jean (trams C and D)</td></tr>'
 '<tr><td>To</td><td>Saint-Émilion station, below the vineyards</td></tr>'
 '<tr><td>Journey time</td><td>32 minutes on average, 29 for the fastest, no change (stops at Cenon and Libourne)</td></tr>'
 '<tr><td>Frequency</td><td>16 trains a day, from 5.50 am to 9.34 pm from Bordeaux</td></tr>'
 '<tr><td>Fare</td><td>from €6 one way</td></tr></tbody></table>'
 '<p>Buy the TER ticket on SNCF Connect or from the station machines; it is refundable until the day before travel.</p>'
 '\n<h2>From the station to the village</h2><p>The station sits among the vines: the village is about a <strong>20-minute walk</strong>, uphill, along a small road. Wear good shoes: the village’s cobbled lanes are steep and slippery in the rain.</p>'
 '\n<h2>What is open in winter</h2><ul>'
 '<li><strong>Tourist office:</strong> November to early February, Wednesday to Sunday, 10.30 am-12.30 pm and 2-5 pm; <strong>daily during the Christmas holidays</strong>, except 25 December (closed). Open 7 days a week from 6 February.</li>'
 '<li><strong>Monolithic church:</strong> guided tours only (about an hour), booked in advance, during tourist office opening hours.</li>'
 '<li><strong>Tour du Roy:</strong> closed in winter, reopens at weekends from 6 February.</li>'
 '<li><strong>Wine châteaux:</strong> most receive visitors by appointment; some, such as Château du Jour, run two to four tours a day with no booking.</li></ul>'
 '\n<h2>Good to know</h2><ul>'
 '<li><strong>Avoid Monday and Tuesday</strong> outside the holidays: the tourist office desk is closed, so no monolithic church tour.</li>'
 '<li>Train times change with the <strong>annual timetable of 13 December</strong>: check the last train back on SNCF Connect.</li>'
 '<li>Without a tasting booking, an organised trip from Bordeaux combines transport, the village and châteaux.</li>'
 f'<li>What to see in the village: see our <a href="{P}saint-emilion/">Saint-Émilion guide</a>. A Sunday in Bordeaux? See <a href="../bordeaux-on-a-sunday/">things to do in Bordeaux on a Sunday</a>.</li></ul>'
 '<p class="maj">Routes and fares checked on 8 December 2026 on SNCF Connect; winter hours checked with the Saint-Émilion tourist office; they may change, check before you go.</p>')

PM=dict(photo='mont-saint-michel', og='mont-saint-michel', date='2026-12-08', acts=[({'fr':'normandie/mont-saint-michel','en':'normandy/mont-saint-michel'},0)],
 fr=dict(path='idees/paris-mont-saint-michel-train', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De Paris au Mont-Saint-Michel',
  title='De Paris au Mont-Saint-Michel en train et car : prix',
  desc='De Paris au Mont-Saint-Michel sans voiture : TGV jusqu’à Rennes puis car direct (15 €, 2 allers-retours par jour), ou train jusqu’à Pontorson et bus à 4,30 €.',
  h1='Comment aller de Paris au Mont-Saint-Michel en train',
  lead='Par Rennes et le car direct, ou par Pontorson et le bus local : durées, prix, horaires d’hiver et navette jusqu’au Mont.',
  body=msm('fr'), book_lead='Excursions et visites guidées du Mont.',
  faq=[('Comment aller de Paris au Mont-Saint-Michel sans voiture'+N+'?','En TGV ou OUIGO de Paris-Montparnasse à Rennes, puis en car direct Keolis jusqu’au Mont (environ 1 h 15). Autre option : train jusqu’à Pontorson–Mont-Saint-Michel puis bus local.'),
       ('Combien coûte le car de Rennes au Mont-Saint-Michel'+N+'?','15 € l’aller et 25 € l’aller-retour ; 12 € et 20 € pour les moins de 26 ans ; gratuit avant 4 ans.'),
       ('Combien de cars par jour entre Rennes et le Mont-Saint-Michel en hiver'+N+'?','Du 2 novembre 2026 au 28 mars 2027, deux allers-retours par jour, tous les jours.'),
       ('Y a-t-il une gare au Mont-Saint-Michel'+N+'?','Non. La gare la plus proche est Pontorson–Mont-Saint-Michel, à 9 km, reliée au Mont par un bus à 4,30 €.'),
       ('Peut-on faire Paris–Mont-Saint-Michel dans la journée en train'+N+'?','Oui, mais c’est serré en hiver : avec deux cars par jour depuis Rennes, il reste quelques heures sur place. Une nuit sur place est plus confortable.')],
  cards_t='Autour du Mont', cards=[dict(href='normandie/mont-saint-michel/',photo='mont-saint-michel',name='Le Mont-Saint-Michel',txt='L’abbaye, le village et les marées.')]),
 en=dict(path='ideas/paris-to-mont-saint-michel-train', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Paris to Mont-Saint-Michel',
  title='Paris to Mont-Saint-Michel by Train and Coach',
  desc='Paris to Mont-Saint-Michel without a car: TGV to Rennes then a direct coach (€15, 2 return trips a day), or train to Pontorson and a €4.30 local bus.',
  h1='How to get from Paris to Mont-Saint-Michel by train',
  lead='Via Rennes and the direct coach, or via Pontorson and the local bus: journey times, fares, winter timetable and the shuttle to the Mont.',
  body=msm('en'), book_lead='Day trips and guided tours of the Mont.',
  faq=[('How do I get from Paris to Mont-Saint-Michel without a car?','Take a TGV or OUIGO from Paris-Montparnasse to Rennes, then the direct Keolis coach to the Mont (about 1 h 15). Alternatively, take a train to Pontorson–Mont-Saint-Michel and then the local bus.'),
       ('How much is the coach from Rennes to Mont-Saint-Michel?','€15 one way and €25 return; €12 and €20 for under-26s; free under 4.'),
       ('How many coaches a day run between Rennes and Mont-Saint-Michel in winter?','From 2 November 2026 to 28 March 2027, two return trips a day, every day.'),
       ('Is there a train station at Mont-Saint-Michel?','No. The nearest station is Pontorson–Mont-Saint-Michel, 9 km away, linked to the Mont by a €4.30 bus.'),
       ('Can I do Paris to Mont-Saint-Michel as a day trip by train?','Yes, but it is tight in winter: with two coaches a day from Rennes, you get a few hours on site. Staying the night is more comfortable.')],
  cards_t='Around the Mont', cards=[dict(href='normandy/mont-saint-michel/',photo='mont-saint-michel',name='Mont-Saint-Michel',txt='The abbey, the village and the tides.')]))
PS=dict(photo='saint-emilion', og='saint-emilion', date='2026-12-08', acts=[], extra=SE,
 fr=dict(path='idees/bordeaux-saint-emilion-train', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De Bordeaux à Saint-Émilion',
  title='De Bordeaux à Saint-Émilion en train : 30 min dès 6 €',
  desc='De Bordeaux à Saint-Émilion en TER direct : 16 trains par jour, environ 30 minutes, dès 6 €. Accès à pied depuis la gare et ce qui est ouvert en hiver.',
  h1='Comment aller de Bordeaux à Saint-Émilion en train',
  lead='Horaires et prix du TER, chemin depuis la gare, horaires d’hiver de l’office de tourisme et visites de l’église monolithe.',
  body=sem('fr'), book_lead='Excursions avec dégustation depuis Bordeaux.',
  faq=[('Comment aller de Bordeaux à Saint-Émilion sans voiture'+N+'?','En TER direct depuis Bordeaux-Saint-Jean : 16 trains par jour, environ 30 minutes, puis une vingtaine de minutes à pied jusqu’au village.'),
       ('Combien coûte le train Bordeaux–Saint-Émilion'+N+'?','À partir de 6 € l’aller en TER, selon la date et la disponibilité.'),
       ('La gare de Saint-Émilion est-elle loin du village'+N+'?','Environ 20 minutes à pied, en montée, par une petite route entre les vignes.'),
       ('Peut-on visiter l’église monolithe de Saint-Émilion en hiver'+N+'?','Oui, en visite guidée seulement, réservée à l’avance, aux heures d’ouverture de l’office de tourisme (du mercredi au dimanche hors vacances, tous les jours pendant les vacances de Noël sauf le 25 décembre).')],
  cards_t='Autour de Bordeaux', cards=[dict(href='aquitaine/saint-emilion/',photo='saint-emilion',name='Saint-Émilion',txt='L’église monolithe, les remparts et les vignes.'),dict(href='aquitaine/bordeaux/',photo='bordeaux',name='Bordeaux',txt='La place de la Bourse, les quais et la Cité du Vin.')]),
 en=dict(path='ideas/bordeaux-to-saint-emilion-train', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Bordeaux to Saint-Émilion',
  title='Bordeaux to Saint-Émilion by Train: 30 Minutes, €6',
  desc='Bordeaux to Saint-Émilion by direct TER train: 16 trains a day, about 30 minutes, from €6. The walk from the station and what is open in winter.',
  h1='How to get from Bordeaux to Saint-Émilion by train',
  lead='TER times and fares, the walk from the station, the tourist office’s winter hours and monolithic church tours.',
  body=sem('en'), book_lead='Day trips with tastings from Bordeaux.',
  faq=[('How do I get from Bordeaux to Saint-Émilion without a car?','By direct TER train from Bordeaux-Saint-Jean: 16 trains a day, about 30 minutes, then a 20-minute walk to the village.'),
       ('How much is the train from Bordeaux to Saint-Émilion?','From €6 one way on the TER, depending on date and availability.'),
       ('Is Saint-Émilion station far from the village?','About 20 minutes on foot, uphill, along a small road through the vines.'),
       ('Can I visit the monolithic church in Saint-Émilion in winter?','Yes, on a guided tour only, booked in advance, during tourist office hours (Wednesday to Sunday outside the holidays, daily during the Christmas holidays except 25 December).')],
  cards_t='Around Bordeaux', cards=[dict(href='aquitaine/saint-emilion/',photo='saint-emilion',name='Saint-Émilion',txt='The monolithic church, the ramparts and the vines.'),dict(href='aquitaine/bordeaux/',photo='bordeaux',name='Bordeaux',txt='Place de la Bourse, the quays and the Cité du Vin.')]))
for P in (PM,PS):
    for l in ('fr','en'):
        out=build(P,l)
        if P.get('extra'):
            ex=P['extra'][l]
            s=open(out).read(); i=s.index('<ul class="acts">')+len('<ul class="acts">'); s=s[:i]+ex+s[i:]; open(out,'w').write(s)
        print(out)
