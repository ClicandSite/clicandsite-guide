# « Aéroport de Biarritz → Biarritz, Bayonne, Saint-Jean-de-Luz » FR+EN (19/12/2026, passage de 1 h 47) — objectif « sur place », programme 8.
# Sources :
#  - biarritz.aeroport.fr (page accès, relevée le 18-19/12/2026) : gare routière couverte reliée au terminal, distributeur Txik Txak, 6 quais ;
#    temps indicatifs Biarritz 5 min, Anglet 10, Bayonne 15, Saint-Jean-de-Luz 20 ; ligne 3 Saint-Jean-de-Luz ⇔ Bayonne Gare tous les jours 5 h 36-23 h 34,
#    toutes les 15 min (20 le samedi, 30 le dimanche) ; ligne 8 Aéroport ⇔ Izarbel par la gare de Biarritz, lun.-ven. 6 h 30-20 h 30, toutes les 15 à 30 min ;
#    terminal ouvert 5 h 30-22 h 30.
#  - transitapp ligne 3 (relevé 14/12/2026, cf. biq_1214n.py) : Bayonne Gare-Parvis 5 h 38 → Aéroport 5 h 57 → Saint-Jean-de-Luz Halte routière 6 h 28.
#  - txiktxak.fr « titres 1 voyage » (page modifiée le 18/12/2026) : 1 voyage 1,40 € 90 min ; 10 voyages 10,50 € ; pass 1 jour 3,80 €, 3 jours 8,70 €, 7 jours 14,60 € ;
#    sans contact 1,40 € (1 h 30, correspondances), jusqu'à 5 personnes par carte, plafond 3,80 €/jour/personne ; SMS « BUS3 » au 93064 ; Euskopass A/R 6,50 € (bus + Euskotren vers Saint-Sébastien depuis Hendaye).
#  - txiktxak.fr (transport public) : Tram'bus T1 Biarritz ⇔ Bayonne en moins de 30 min ; navettes électriques gratuites dans les centres de Biarritz et Bayonne (5 lignes l'hiver).
import sys; sys.path.insert(0,'/tmp/g')
from winter_gen import build
N='\xa0'; PB='../../pays-basque/'; PE='../../basque-country/'
def body(l):
    if l=='fr': return (
 f'<p>L’aéroport de Biarritz Pays basque est presque en ville{N}: selon l’aéroport, il faut environ 5 minutes en voiture pour Biarritz, 15 pour Bayonne et 20 pour Saint-Jean-de-Luz. Sans voiture, les <strong>bus Txik Txak</strong> partent d’une gare routière couverte reliée directement à l’aérogare, avec un distributeur de billets. Le ticket coûte 1,40{N}€.</p>'
 f'\n<h2>Les solutions en un coup d’œil</h2>'
 f'<table class="tbl"><thead><tr><th>Bus</th><th>Jusqu’à</th><th>Durée</th><th>Quand</th></tr></thead><tbody>'
 f'<tr><td>Ligne 3</td><td>gare de <a href="{PB}bayonne/">Bayonne</a></td><td>une vingtaine de minutes</td><td>tous les jours</td></tr>'
 f'<tr><td>Ligne 3 (autre sens)</td><td>halte routière de <a href="{PB}saint-jean-de-luz/">Saint-Jean-de-Luz</a></td><td>une demi-heure environ</td><td>tous les jours</td></tr>'
 f'<tr><td>Ligne 8</td><td>gare de <a href="{PB}biarritz/">Biarritz</a>, puis Izarbel</td><td>quelques minutes</td><td>du lundi au vendredi</td></tr></tbody></table>'
 f'<p>Durées relevées sur le premier bus du lundi 14{N}décembre 2026{N}: 19 minutes de l’aéroport à la gare de Bayonne, 31 minutes jusqu’à Saint-Jean-de-Luz.</p>'
 f'\n<h2>La ligne 3, pour Bayonne, Anglet et Saint-Jean-de-Luz</h2><ul>'
 f'<li><strong>Le trajet</strong>{N}: la ligne relie la gare de Bayonne à Saint-Jean-de-Luz en passant par l’aéroport. Vers Bayonne, prenez le bus direction «{N}Bayonne Gare{N}»{N}; vers la côte sud, direction Saint-Jean-de-Luz.</li>'
 f'<li><strong>Les horaires</strong>{N}: selon l’aéroport, la ligne roule tous les jours de 5{N}h{N}36 à 23{N}h{N}34, avec un bus toutes les 15 minutes en semaine, toutes les 20 minutes le samedi et toutes les 30 minutes le dimanche.</li>'
 f'<li><strong>Pour l’Espagne</strong>{N}: le billet Euskopass (6,50{N}€ l’aller-retour) combine le bus Txik Txak et le train basque Euskotren depuis Hendaye jusqu’à Saint-Sébastien.</li></ul>'
 f'\n<h2>La ligne 8, pour le centre de Biarritz</h2><p>C’est la seule ligne qui relie directement l’aéroport à la gare de Biarritz, du lundi au vendredi, de 6{N}h{N}30 à 20{N}h{N}30, toutes les 15 à 30 minutes. La ligne 3 ne passe pas par le centre de Biarritz{N}: le soir, le week-end ou un jour férié, préparez votre trajet sur le calculateur d’itinéraires de Txik Txak ou prévoyez un taxi. Une fois à Biarritz, des navettes électriques gratuites circulent dans le centre (5 lignes en hiver), et le Tram’bus T1 relie Biarritz à Bayonne en moins de 30 minutes.</p>'
 f'\n<h2>Les billets</h2>'
 f'<table class="tbl"><thead><tr><th>Billet</th><th>Prix</th><th>Ce qu’il permet</th></tr></thead><tbody>'
 f'<tr><td>1 voyage</td><td>1,40{N}€</td><td>90 minutes, correspondances comprises (pas de retour sur la même ligne)</td></tr>'
 f'<tr><td>Carte bancaire sans contact</td><td>1,40{N}€ par validation</td><td>1 h 30, correspondances comprises{N}; jamais plus de 3,80{N}€ par jour et par personne{N}; une carte pour 5 personnes au plus</td></tr>'
 f'<tr><td>Pass 1 jour</td><td>3,80{N}€</td><td>trajets illimités le jour de la première validation</td></tr>'
 f'<tr><td>10 voyages</td><td>10,50{N}€</td><td>10 trajets, partageables</td></tr>'
 f'<tr><td>Pass 3 jours / 7 jours</td><td>8,70{N}€ / 14,60{N}€</td><td>trajets illimités</td></tr></tbody></table>'
 f'<p>Le ticket 1 voyage et le pass 1 jour s’achètent à bord, au distributeur de la gare routière de l’aéroport ou sur la boutique en ligne de Txik Txak. On peut aussi acheter un ticket par SMS (envoyez «{N}BUS3{N}» au 93064 pour la ligne 3).</p>'
 f'\n<h2>Bon à savoir</h2><ul>'
 f'<li>L’aérogare est ouverte tous les jours de 5{N}h{N}30 à 22{N}h{N}30.</li>'
 f'<li>Les jours fériés, et en particulier le 25{N}décembre et le 1er{N}janvier, vérifiez l’horaire du jour avant de partir{N}: voir aussi <a href="../pays-basque-25-decembre-1er-janvier/">ce qui est ouvert au Pays basque le 25{N}décembre et le 1er{N}janvier</a>.</li>'
 f'<li>Un jour de pluie à l’arrivée{N}? Voir <a href="../que-faire-a-biarritz-quand-il-pleut/">que faire à Biarritz quand il pleut</a> et <a href="../que-faire-a-bayonne-quand-il-pleut/">à Bayonne</a>.</li></ul>'
 f'<p class="maj">Horaires et prix relevés en décembre 2026 (le 19 pour l’aéroport, le 18 pour les tarifs Txik Txak, le 14 pour les durées de la ligne 3) sur les sites de l’aéroport de Biarritz Pays basque et du réseau Txik Txak{N}; ils peuvent changer, vérifiez avant de partir.</p>')
    return (
 '<p>Biarritz Pays Basque airport is practically in town: according to the airport, it takes about 5 minutes by car to Biarritz, 15 to Bayonne and 20 to Saint-Jean-de-Luz. Without a car, <strong>Txik Txak buses</strong> leave from a covered bus station linked directly to the terminal, with a ticket machine. A ticket costs €1.40.</p>'
 '\n<h2>The options at a glance</h2>'
 '<table class="tbl"><thead><tr><th>Bus</th><th>To</th><th>Time</th><th>When</th></tr></thead><tbody>'
 f'<tr><td>Line 3</td><td><a href="{PE}bayonne/">Bayonne</a> station</td><td>about 20 minutes</td><td>every day</td></tr>'
 f'<tr><td>Line 3 (other direction)</td><td><a href="{PE}saint-jean-de-luz/">Saint-Jean-de-Luz</a> bus station</td><td>about half an hour</td><td>every day</td></tr>'
 f'<tr><td>Line 8</td><td><a href="{PE}biarritz/">Biarritz</a> station, then Izarbel</td><td>a few minutes</td><td>Monday to Friday</td></tr></tbody></table>'
 '<p>Times checked on the first bus of Monday 14 December 2026: 19 minutes from the airport to Bayonne station, 31 minutes to Saint-Jean-de-Luz.</p>'
 '\n<h2>Line 3, to Bayonne, Anglet and Saint-Jean-de-Luz</h2><ul>'
 '<li><strong>The route</strong>: the line links Bayonne station with Saint-Jean-de-Luz via the airport. For Bayonne, take the bus towards “Bayonne Gare”; for the south coast, towards Saint-Jean-de-Luz.</li>'
 '<li><strong>Hours</strong>: according to the airport, the line runs every day from 5:36 am to 11:34 pm, with a bus every 15 minutes on weekdays, every 20 minutes on Saturdays and every 30 minutes on Sundays.</li>'
 '<li><strong>To Spain</strong>: the Euskopass ticket (€6.50 return) combines the Txik Txak bus with the Basque Euskotren train from Hendaye to San Sebastián.</li></ul>'
 '\n<h2>Line 8, to central Biarritz</h2><p>This is the only line that links the airport directly with Biarritz station, Monday to Friday, 6:30 am to 8:30 pm, every 15 to 30 minutes. Line 3 does not go through central Biarritz: in the evening, at weekends or on a public holiday, plan your trip with the Txik Txak journey planner or allow for a taxi. Once in Biarritz, free electric shuttles run around the centre (5 lines in winter), and the T1 Tram’bus links Biarritz with Bayonne in under 30 minutes.</p>'
 '\n<h2>Tickets</h2>'
 '<table class="tbl"><thead><tr><th>Ticket</th><th>Price</th><th>What it gives you</th></tr></thead><tbody>'
 '<tr><td>Single</td><td>€1.40</td><td>90 minutes, transfers included (no return on the same line)</td></tr>'
 '<tr><td>Contactless bank card</td><td>€1.40 per tap</td><td>90 minutes, transfers included; never more than €3.80 a day per person; one card for up to 5 people</td></tr>'
 '<tr><td>1-day pass</td><td>€3.80</td><td>unlimited travel on the day of first use</td></tr>'
 '<tr><td>10 trips</td><td>€10.50</td><td>10 journeys, shareable</td></tr>'
 '<tr><td>3-day / 7-day pass</td><td>€8.70 / €14.60</td><td>unlimited travel</td></tr></tbody></table>'
 '<p>Singles and 1-day passes are sold on board, at the machine in the airport bus station or in the Txik Txak online shop. You can also buy a ticket by text message (send “BUS3” to 93064 for line 3; French numbers).</p>'
 '\n<h2>Good to know</h2><ul>'
 '<li>The terminal is open every day from 5:30 am to 10:30 pm.</li>'
 '<li>On public holidays, especially 25 December and 1 January, check that day’s timetable before you set off: see also <a href="../basque-country-christmas-day-new-years-day/">what is open in the Basque Country on Christmas Day and New Year’s Day</a>.</li>'
 '<li>Rainy on arrival? See <a href="../biarritz-rainy-day/">things to do in Biarritz when it rains</a> and <a href="../bayonne-rainy-day/">in Bayonne</a>.</li></ul>'
 '<p class="maj">Times and fares checked in December 2026 (19th for the airport, 18th for Txik Txak fares, 14th for line 3 journey times) on the websites of Biarritz Pays Basque airport and the Txik Txak network; they may change, check before you go.</p>')
NB='pays-basque/'; NE='basque-country/'
P=dict(photo='biarritz', og='biarritz', date='2026-12-19',
 acts=[({'fr':NB+'biarritz','en':NE+'biarritz'},0),({'fr':NB+'bayonne','en':NE+'bayonne'},0),({'fr':NB+'saint-jean-de-luz','en':NE+'saint-jean-de-luz'},0)],
 fr=dict(path='idees/aeroport-de-biarritz-bayonne-saint-jean-de-luz', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De l’aéroport de Biarritz en ville',
  title='Aéroport de Biarritz : bus Bayonne, Saint-Jean-de-Luz',
  desc='De l’aéroport de Biarritz : ligne 3 vers Bayonne (20 min) et Saint-Jean-de-Luz (30 min) tous les jours, ligne 8 vers Biarritz en semaine, ticket 1,40 €.',
  h1='Comment aller de l’aéroport de Biarritz à Biarritz, Bayonne et Saint-Jean-de-Luz',
  lead='Les bus Txik Txak depuis l’aérogare, leurs horaires, la durée du trajet et le bon billet, de 1,40 € le voyage au pass de 3,80 € la journée.',
  body=body('fr'), book_lead='Une fois au Pays basque, les visites à réserver.',
  faq=[('Comment aller de l’aéroport de Biarritz à Bayonne'+N+'?','Avec la ligne 3 du réseau Txik Txak, direction Bayonne Gare : une vingtaine de minutes jusqu’à la gare de Bayonne, tous les jours, pour 1,40 €.'),
       ('Comment aller de l’aéroport de Biarritz au centre de Biarritz'+N+'?','En semaine, la ligne 8 relie l’aéroport à la gare de Biarritz de 6 h 30 à 20 h 30. La ligne 3 ne passe pas par le centre de Biarritz : le week-end, préparez le trajet sur le calculateur Txik Txak ou prenez un taxi (5 minutes de route environ).'),
       ('Y a-t-il un bus de l’aéroport de Biarritz à Saint-Jean-de-Luz'+N+'?','Oui, la ligne 3, tous les jours : une demi-heure environ jusqu’à la halte routière de Saint-Jean-de-Luz.'),
       ('Combien coûte le bus à l’aéroport de Biarritz'+N+'?','1,40 € le voyage (90 minutes, correspondances comprises), aussi payable par carte bancaire sans contact dans le bus, plafonné à 3,80 € par jour. Le pass 1 jour coûte 3,80 €.'),
       ('Les bus roulent-ils le dimanche'+N+'?','La ligne 3 oui, avec un bus toutes les 30 minutes environ selon l’aéroport. La ligne 8 ne roule que du lundi au vendredi.')],
  cards_t='Nos guides du Pays basque', cards=[dict(href=NB+'biarritz/',photo='biarritz',name='Biarritz',txt='Le Rocher de la Vierge, l’Aquarium, la Grande Plage.'),dict(href=NB+'bayonne/',photo='bayonne',name='Bayonne',txt='Le Petit Bayonne, la cathédrale, le chocolat.'),dict(href=NB+'saint-jean-de-luz/',photo='saint-jean-de-luz',name='Saint-Jean-de-Luz',txt='La baie abritée et le vieux port.')]),
 en=dict(path='ideas/biarritz-airport-to-bayonne-saint-jean-de-luz', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Biarritz airport to town',
  title='Biarritz Airport to Bayonne & Saint-Jean-de-Luz by Bus',
  desc='From Biarritz airport: line 3 to Bayonne (20 min) and Saint-Jean-de-Luz (30 min) every day, line 8 to Biarritz on weekdays, €1.40 a ticket.',
  h1='How to get from Biarritz airport to Biarritz, Bayonne and Saint-Jean-de-Luz',
  lead='Txik Txak buses from the terminal: hours, journey times and the right ticket, from €1.40 a trip to the €3.80 day pass.',
  body=body('en'), book_lead='Once in the Basque Country, tours to book.',
  faq=[('How do I get from Biarritz airport to Bayonne?','Take Txik Txak line 3 towards Bayonne Gare: about 20 minutes to Bayonne station, every day, for €1.40.'),
       ('How do I get from Biarritz airport to central Biarritz?','On weekdays, line 8 links the airport with Biarritz station from 6:30 am to 8:30 pm. Line 3 does not go through central Biarritz: at weekends, plan the trip with the Txik Txak journey planner or take a taxi (about 5 minutes by road).'),
       ('Is there a bus from Biarritz airport to Saint-Jean-de-Luz?','Yes, line 3, every day: about half an hour to Saint-Jean-de-Luz bus station.'),
       ('How much is the bus from Biarritz airport?','€1.40 a trip (90 minutes, transfers included), also payable by contactless bank card on the bus, capped at €3.80 a day. The 1-day pass costs €3.80.'),
       ('Do the buses run on Sundays?','Line 3 does, with a bus about every 30 minutes according to the airport. Line 8 runs Monday to Friday only.')],
  cards_t='Our Basque Country guides', cards=[dict(href=NE+'biarritz/',photo='biarritz',name='Biarritz',txt='Rocher de la Vierge, the Aquarium, the Grande Plage.'),dict(href=NE+'bayonne/',photo='bayonne',name='Bayonne',txt='Petit Bayonne, the cathedral, chocolate.'),dict(href=NE+'saint-jean-de-luz/',photo='saint-jean-de-luz',name='Saint-Jean-de-Luz',txt='The sheltered bay and the old port.')]))
for l in ('fr','en'):
    assert len(P[l]['title'])<=58,(l,len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,len(P[l]['desc']))
for l in ('fr','en'):
    assert not __import__('os').path.exists(('/home/claude/clicandsite-guide/' if l=='fr' else '/home/claude/clicandsite-guide-en/')+P[l]['path']), 'existe déjà'
    print(build(P,l))
