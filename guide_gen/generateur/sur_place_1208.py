# « Que faire à Paris le dimanche » et « Aéroport de Bâle-Mulhouse → Colmar, Mulhouse, Strasbourg » FR+EN (08/12/2026, passage de 1 h 47).
# Sources relevées le 8/12/2026 : paris.fr (marché Bastille jeu. 7-13 h 30, dim. 7-14 h 30 ; marché d'Aligre mar.-ven. 7 h 30-13 h 30, sam.-dim. 7 h 30-14 h 30, fermé lundi) ;
# haussmann.galerieslafayette.com (dim. 11-20 h, lun.-sam. 10-20 h 30, màj 17/06/2026 ; horaires des fêtes variables) ; carnavalet.paris.fr (mar.-dim. 10-18 h,
# collections permanentes gratuites sans réservation, fermé lundi, 1/01, 1/05, 25/12 ; 17 h les 24 et 31/12) ; tarifs.org (1/11/2026, màj 2/12) : Orsay gratuit
# pour tous le 1er dimanche, créneau en ligne obligatoire ; Louvre non gratuit le 1er dimanche (pleinsoleilparis 18/04/2026). Repris des pages du guide (relevés nov. 2026) :
# Picasso, Rodin (oct.-mars), Orangerie (réservation), Sainte-Chapelle, Arc de Triomphe, Panthéon, Versailles (nov.-mars) gratuits le 1er dimanche ; fermés le lundi :
# Orsay, Picasso, Rodin, Catacombes, Versailles ; Arc de Triomphe 10 h-22 h 30 oct.-mars ; Catacombes 9 h 45-20 h 30.
# Bâle-Mulhouse : distribus.com (ligne 11 aéroport ↔ Saint-Louis Gare ~10 min, 7 j/7, toutes les 15-30 min lun.-ven., 30-50 min week-end et fériés ;
# lun.-ven. 5 h 20-23 h 45, sam. 6 h 20-23 h 45, dim. et fériés 5 h 50-23 h 45 ; 3 € valable 1 h, conducteur CB/espèces, SMS « EAP » au 93400, e-boutique ; < 6 ans gratuit) ;
# euroairport.com (départ parvis arrivées secteur français ; trains directs Mulhouse, Colmar, Sélestat, Strasbourg toutes les 30 min) ;
# sncf-connect.com : Saint-Louis → Mulhouse moy. 17 min (13 min), 29 trajets/j, dès 4 € ; → Colmar moy. 40 min (34 min), 32 trajets/j, 1er 5 h 30, dernier 22 h 49 ;
# → Strasbourg moy. 1 h 16 (1 h 09), 18 trajets/j, dernier 21 h 30, dès 11 €.
import sys; sys.path.insert(0,'/tmp/g')
from winter_gen import build
N=' '
def paris(l):
    if l=='fr':
        C='../../paris/'
        return (
 f'<p>À Paris, le dimanche, presque tout est ouvert{N}: les grands musées, les marchés du matin, les boutiques du Marais et les grands magasins. Deux choses à savoir{N}: le premier dimanche du mois, plusieurs musées sont gratuits (sur réservation){N}; et le lundi, beaucoup ferment, donc gardez-les pour le dimanche.</p>'
 f'\n<h2>Le matin{N}: les marchés</h2><ul>'
 f'<li><strong>Le marché <a href="{C}bastille/">Bastille</a></strong>, boulevard Richard-Lenoir (11e), entre les rues Amelot et Saint-Sabin{N}: le dimanche de 7{N}h à 14{N}h{N}30 (et le jeudi matin). Métro Richard-Lenoir ou Bréguet-Sabin.</li>'
 f'<li><strong>Le marché d’Aligre</strong>, rue et place d’Aligre (12e){N}: le samedi et le dimanche de 7{N}h{N}30 à 14{N}h{N}30, en semaine jusqu’à 13{N}h{N}30, fermé le lundi. Métro Ledru-Rollin.</li></ul>'
 f'\n<h2>L’après-midi{N}: musées et flânerie</h2><ul>'
 f'<li><strong>Les musées qui ferment le lundi</strong> sont tous ouverts le dimanche{N}: le <a href="{C}musee-d-orsay/">musée d’Orsay</a>, le <a href="{C}musee-picasso/">musée Picasso</a>, le <a href="{C}musee-rodin/">musée Rodin</a>, les <a href="{C}catacombes/">Catacombes</a> (jusqu’à 20{N}h{N}30) et le <a href="{C}versailles/">château de Versailles</a>. C’est le jour où ils sont le plus fréquentés{N}: réservez un créneau.</li>'
 f'<li><strong>Le <a href="{C}le-marais/">Marais</a></strong>, où beaucoup de boutiques ouvrent le dimanche, avec le <strong>musée Carnavalet</strong> (histoire de Paris, 23 rue Madame-de-Sévigné){N}: du mardi au dimanche de 10{N}h à 18{N}h, collections permanentes <strong>gratuites</strong> et sans réservation.</li>'
 f'<li><strong>Les <a href="{C}galeries-lafayette/">Galeries Lafayette</a> Haussmann</strong> ouvrent le dimanche de 11{N}h à 20{N}h (horaires susceptibles de changer pendant les fêtes), avec leur sapin de Noël sous la coupole.</li></ul>'
 f'\n<h2>Le premier dimanche du mois{N}: les musées gratuits</h2><p>Le premier dimanche du mois, l’entrée est gratuite pour tous au musée d’Orsay, au musée Picasso et au musée de l’Orangerie, et, d’octobre ou novembre à mars, au musée Rodin, à la <a href="{C}sainte-chapelle/">Sainte-Chapelle</a>, à l’<a href="{C}arc-de-triomphe/">Arc de Triomphe</a>, au <a href="{C}pantheon/">Panthéon</a> et au château de Versailles. <strong>Il faut presque toujours réserver un créneau en ligne</strong>, même gratuit{N}: à Orsay, sans créneau, l’entrée est refusée. Le prochain premier dimanche est le 3{N}janvier 2027. Le <a href="{C}louvre/">Louvre</a>, lui, n’est pas gratuit ce jour-là.</p>'
 f'\n<h2>Le dimanche soir</h2><p>L’<a href="{C}arc-de-triomphe/">Arc de Triomphe</a> reste ouvert jusqu’à 22{N}h{N}30 d’octobre à mars{N}: la vue sur les Champs-Élysées illuminés est l’un des plus beaux points de vue de Paris un soir de décembre. Voir aussi <a href="{C}noel-a-paris/">Noël à Paris</a>.</p>'
 f'\n<h2>Bon à savoir</h2><ul>'
 f'<li><strong>Le lundi</strong>, Orsay, Picasso, Rodin, Carnavalet, les Catacombes et Versailles sont fermés{N}: le Louvre, lui, est ouvert le lundi et fermé le mardi.</li>'
 f'<li><strong>S’il pleut</strong>, voir <a href="../que-faire-a-paris-quand-il-pleut/">que faire à Paris quand il pleut</a>, avec le bon musée selon le jour.</li>'
 f'<li><strong>Le 25{N}décembre et le 1er{N}janvier</strong>, voir <a href="../paris-25-decembre-1er-janvier/">ce qui est ouvert à Paris pendant les fêtes</a>.</li></ul>'
 f'<p class="maj">Horaires relevés en novembre et décembre 2026 auprès de la Ville de Paris, des sites officiels des musées et des Galeries Lafayette{N}; ils peuvent changer, vérifiez avant de partir.</p>')
    C='../../paris/'
    return (
 '<p>In Paris on a Sunday, almost everything is open: the big museums, the morning markets, the shops of the Marais and the department stores. Two things to know: on the first Sunday of the month, several museums are free (booking required); and on Monday many of them close, so keep those for Sunday.</p>'
 '\n<h2>Morning: the markets</h2><ul>'
 f'<li><strong>The <a href="{C}bastille/">Bastille</a> market</strong>, Boulevard Richard-Lenoir (11th), between Rue Amelot and Rue Saint-Sabin: on Sundays from 7 am to 2.30 pm (and on Thursday mornings). Metro Richard-Lenoir or Bréguet-Sabin.</li>'
 '<li><strong>The Aligre market</strong>, Rue and Place d’Aligre (12th): on Saturdays and Sundays from 7.30 am to 2.30 pm, on weekdays until 1.30 pm, closed on Mondays. Metro Ledru-Rollin.</li></ul>'
 '\n<h2>Afternoon: museums and strolling</h2><ul>'
 f'<li><strong>The museums that close on Mondays</strong> are all open on Sundays: the <a href="{C}musee-d-orsay/">Musée d’Orsay</a>, the <a href="{C}musee-picasso/">Picasso Museum</a>, the <a href="{C}musee-rodin/">Rodin Museum</a>, the <a href="{C}catacombs/">Catacombs</a> (until 8.30 pm) and the <a href="{C}versailles/">Palace of Versailles</a>. Sunday is their busiest day: book a time slot.</li>'
 f'<li><strong><a href="{C}le-marais/">Le Marais</a></strong>, where many shops open on Sundays, with the <strong>Musée Carnavalet</strong> (the history of Paris, 23 Rue Madame-de-Sévigné): Tuesday to Sunday, 10 am to 6 pm, permanent collections <strong>free</strong> with no booking.</li>'
 f'<li><strong><a href="{C}galeries-lafayette/">Galeries Lafayette</a> Haussmann</strong> opens on Sundays from 11 am to 8 pm (hours may change over the holidays), with its Christmas tree under the dome.</li></ul>'
 f'\n<h2>First Sunday of the month: free museums</h2><p>On the first Sunday of the month, entry is free for everyone at the Musée d’Orsay, the Picasso Museum and the Musée de l’Orangerie, and, from October or November to March, at the Rodin Museum, the <a href="{C}sainte-chapelle/">Sainte-Chapelle</a>, the <a href="{C}arc-de-triomphe/">Arc de Triomphe</a>, the <a href="{C}pantheon/">Panthéon</a> and the Palace of Versailles. <strong>You almost always need to book a time slot online</strong>, even for free entry: at Orsay, entry is refused without one. The next first Sunday is 3 January 2027. The <a href="{C}louvre/">Louvre</a> is not free that day.</p>'
 f'\n<h2>Sunday evening</h2><p>The <a href="{C}arc-de-triomphe/">Arc de Triomphe</a> stays open until 10.30 pm from October to March: the view over the lit-up Champs-Élysées is one of the finest in Paris on a December evening. See also <a href="{C}christmas-in-paris/">Christmas in Paris</a>.</p>'
 '\n<h2>Good to know</h2><ul>'
 '<li><strong>On Mondays</strong>, Orsay, Picasso, Rodin, Carnavalet, the Catacombs and Versailles are closed; the Louvre is open on Mondays and closed on Tuesdays.</li>'
 '<li><strong>If it rains</strong>, see <a href="../paris-rainy-day/">things to do in Paris when it rains</a>, with the right museum for each day.</li>'
 '<li><strong>On 25 December and 1 January</strong>, see <a href="../paris-christmas-day-new-years-day/">what is open in Paris over the holidays</a>.</li></ul>'
 '<p class="maj">Opening hours checked in November and December 2026 with the City of Paris, the museums’ official websites and Galeries Lafayette; they may change, check before you go.</p>')
def bale(l):
    if l=='fr':
        A='../../alsace/'
        return (
 f'<p>L’EuroAirport Bâle-Mulhouse est en France, mais il a un côté suisse et un côté français. Pour Colmar, Mulhouse ou Strasbourg, <strong>sortez côté français</strong>{N}: le bus 11 vous mène en une dizaine de minutes à la gare de Saint-Louis, d’où partent les trains régionaux.</p>'
 f'\n<h2>Étape 1{N}: le bus 11 jusqu’à la gare de Saint-Louis</h2><ul>'
 f'<li><strong>Départ</strong>{N}: le parvis des arrivées, secteur français. Arrivée à l’arrêt Saint-Louis Gare, en 10 à 15 minutes selon la circulation.</li>'
 f'<li><strong>Tous les jours</strong>, fériés compris{N}: du lundi au vendredi de 5{N}h{N}20 à 23{N}h{N}45, toutes les 15 à 30 minutes{N}; le samedi de 6{N}h{N}20 à 23{N}h{N}45 et le dimanche et les jours fériés de 5{N}h{N}50 à 23{N}h{N}45, toutes les 30 à 50 minutes.</li>'
 f'<li><strong>Prix</strong>{N}: 3{N}€ l’aller simple, valable une heure sur le réseau Distribus. En vente auprès du conducteur (carte bancaire ou espèces), sur l’e-boutique Distribus ou par SMS (envoyez «{N}EAP{N}» au 93400, opérateurs français seulement). Gratuit pour les moins de 6{N}ans accompagnés.</li></ul>'
 f'\n<h2>Étape 2{N}: le train depuis Saint-Louis</h2><p>Les TER partent environ toutes les 30 minutes vers Mulhouse, Colmar, Sélestat et Strasbourg.</p><ul>'
 f'<li><strong>Vers <a href="{A}mulhouse/">Mulhouse</a></strong>{N}: 17 minutes en moyenne (13 minutes pour le plus rapide), une trentaine de trains par jour, dès 4{N}€.</li>'
 f'<li><strong>Vers <a href="{A}colmar/">Colmar</a></strong>{N}: 40 minutes en moyenne (34 minutes pour le plus rapide), 32 trajets par jour, de 5{N}h{N}30 à 22{N}h{N}49 au départ de Saint-Louis.</li>'
 f'<li><strong>Vers <a href="{A}strasbourg/">Strasbourg</a></strong>{N}: environ 1{N}h{N}15, 18 trajets par jour, dernier départ vers 21{N}h{N}30, dès 11{N}€. Si vous allez seulement à Strasbourg, l’aéroport de Strasbourg est plus proche{N}: voir <a href="../aeroport-de-strasbourg-centre-ville/">comment aller de l’aéroport de Strasbourg au centre</a>.</li></ul>'
 f'<p>Comptez au moins une heure de l’avion à Colmar, attente du bus et correspondance comprises. Achetez le billet de train sur SNCF Connect ou au distributeur de la gare de Saint-Louis.</p>'
 f'\n<h2>En décembre{N}: les marchés de Noël</h2><p>Les marchés de Noël de Colmar sont ouverts jusqu’au 29{N}décembre, à quelques minutes à pied de la gare{N}: voir <a href="../marches-de-noel-colmar-horaires/">les horaires des marchés de Noël de Colmar</a> et <a href="../marches-de-noel-alsace/">les marchés de Noël d’Alsace</a>.</p>'
 f'<p class="maj">Horaires et prix relevés en décembre 2026 auprès de Distribus, de l’EuroAirport et de SNCF Connect{N}; ils peuvent changer (nouveaux horaires de train à partir du 13{N}décembre), vérifiez avant de partir.</p>')
    A='../../alsace/'
    return (
 '<p>EuroAirport Basel-Mulhouse is in France, but it has a Swiss side and a French side. For Colmar, Mulhouse or Strasbourg, <strong>exit on the French side</strong>: bus 11 takes you to Saint-Louis station in about ten minutes, where the regional trains leave from.</p>'
 '\n<h2>Step 1: bus 11 to Saint-Louis station</h2><ul>'
 '<li><strong>Departure</strong>: the arrivals forecourt, French sector. It reaches the Saint-Louis Gare stop in 10 to 15 minutes depending on traffic.</li>'
 '<li><strong>Every day</strong>, including public holidays: Monday to Friday from 5.20 am to 11.45 pm, every 15 to 30 minutes; Saturday from 6.20 am to 11.45 pm and Sundays and public holidays from 5.50 am to 11.45 pm, every 30 to 50 minutes.</li>'
 '<li><strong>Fare</strong>: €3 one way, valid for one hour on the Distribus network. Sold by the driver (card or cash), on the Distribus online shop or by text message (send “EAP” to 93400, French mobile operators only). Free for accompanied children under 6.</li></ul>'
 '\n<h2>Step 2: the train from Saint-Louis</h2><p>Regional TER trains leave about every 30 minutes for Mulhouse, Colmar, Sélestat and Strasbourg.</p><ul>'
 f'<li><strong>To <a href="{A}mulhouse/">Mulhouse</a></strong>: 17 minutes on average (13 minutes for the fastest), about thirty trains a day, from €4.</li>'
 f'<li><strong>To <a href="{A}colmar/">Colmar</a></strong>: 40 minutes on average (34 minutes for the fastest), 32 trips a day, from 5.30 am to 10.49 pm leaving Saint-Louis.</li>'
 f'<li><strong>To <a href="{A}strasbourg/">Strasbourg</a></strong>: about 1 hour 15 minutes, 18 trips a day, last departure around 9.30 pm, from €11. If you are only going to Strasbourg, Strasbourg airport is closer: see <a href="../strasbourg-airport-to-city-centre/">how to get from Strasbourg airport to the city centre</a>.</li></ul>'
 '<p>Allow at least an hour from the plane to Colmar, including waiting for the bus and the connection. Buy your train ticket on SNCF Connect or from the machine at Saint-Louis station.</p>'
 '\n<h2>In December: the Christmas markets</h2><p>Colmar’s Christmas markets are open until 29 December, a few minutes’ walk from the station: see <a href="../colmar-christmas-market-hours/">Colmar Christmas market hours</a> and <a href="../alsace-christmas-markets/">Alsace Christmas markets</a>.</p>'
 '<p class="maj">Times and fares checked in December 2026 with Distribus, EuroAirport and SNCF Connect; they may change (new train timetables from 13 December), check before you go.</p>')
PP=dict(photo='le-marais', og='le-marais', date='2026-12-08',
 acts=[({'fr':'paris/le-marais','en':'paris/le-marais'},0),({'fr':'paris/musee-picasso','en':'paris/musee-picasso'},0),({'fr':'paris/musee-d-orsay','en':'paris/musee-d-orsay'},0)],
 fr=dict(path='idees/que-faire-a-paris-le-dimanche', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='Paris le dimanche',
  title='Que faire à Paris le dimanche : marchés, musées, Marais',
  desc='Paris le dimanche : marchés Bastille et Aligre le matin, musées fermés le lundi, Marais et Carnavalet gratuit, musées gratuits le 1er dimanche du mois.',
  h1='Que faire à Paris le dimanche',
  lead='Les marchés le matin, les musées qui ferment le lundi, le Marais l’après-midi et l’Arc de Triomphe le soir : une journée complète à Paris un dimanche, avec les horaires.',
  body=paris('fr'), book_lead='Quelques visites à réserver à Paris.',
  faq=[('Quels marchés sont ouverts le dimanche à Paris'+N+'?','Le marché Bastille, boulevard Richard-Lenoir, de 7 h à 14 h 30, et le marché d’Aligre (12e), de 7 h 30 à 14 h 30.'),
       ('Quels musées sont gratuits le premier dimanche du mois à Paris'+N+'?','Orsay, Picasso et l’Orangerie, et en hiver Rodin, la Sainte-Chapelle, l’Arc de Triomphe, le Panthéon et Versailles. Il faut presque toujours réserver un créneau. Le Louvre n’est pas gratuit ce jour-là.'),
       ('Les magasins sont-ils ouverts le dimanche à Paris'+N+'?','Beaucoup de boutiques du Marais ouvrent le dimanche, et les Galeries Lafayette Haussmann ouvrent de 11 h à 20 h.'),
       ('Que faire à Paris un dimanche soir'+N+'?','Monter sur l’Arc de Triomphe, ouvert jusqu’à 22 h 30 d’octobre à mars, pour la vue sur les Champs-Élysées illuminés.')],
  cards_t='Nos guides de Paris', cards=[dict(href='paris/le-marais/',photo='le-marais',name='Le Marais',txt='Boutiques ouvertes le dimanche.'),dict(href='paris/bastille/',photo='bastille',name='Bastille',txt='Le marché du dimanche matin.'),dict(href='paris/musee-d-orsay/',photo='musee-d-orsay',name='Musée d’Orsay',txt='Gratuit le 1er dimanche.')]),
 en=dict(path='ideas/paris-on-a-sunday', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Paris on a Sunday',
  title='Things to Do in Paris on a Sunday: Markets, Museums',
  desc='Paris on a Sunday: Bastille and Aligre markets in the morning, museums that close on Mondays, the Marais, free museums on the first Sunday of the month.',
  h1='Things to do in Paris on a Sunday',
  lead='Markets in the morning, the museums that close on Mondays, the Marais in the afternoon and the Arc de Triomphe at night: a full Sunday in Paris, with opening hours.',
  body=paris('en'), book_lead='A few tours to book in Paris.',
  faq=[('Which markets are open on Sundays in Paris?','The Bastille market on Boulevard Richard-Lenoir, 7 am to 2.30 pm, and the Aligre market (12th), 7.30 am to 2.30 pm.'),
       ('Which Paris museums are free on the first Sunday of the month?','Orsay, Picasso and the Orangerie, and in winter Rodin, the Sainte-Chapelle, the Arc de Triomphe, the Panthéon and Versailles. You almost always need to book a time slot. The Louvre is not free that day.'),
       ('Are shops open on Sundays in Paris?','Many shops in the Marais open on Sundays, and Galeries Lafayette Haussmann opens from 11 am to 8 pm.'),
       ('What to do in Paris on a Sunday evening?','Climb the Arc de Triomphe, open until 10.30 pm from October to March, for the view over the lit-up Champs-Élysées.')],
  cards_t='Our Paris guides', cards=[dict(href='paris/le-marais/',photo='le-marais',name='Le Marais',txt='Shops open on Sundays.'),dict(href='paris/bastille/',photo='bastille',name='Bastille',txt='The Sunday morning market.'),dict(href='paris/musee-d-orsay/',photo='musee-d-orsay',name='Musée d’Orsay',txt='Free on the first Sunday.')]))
PB=dict(photo='colmar', og='colmar', date='2026-12-08',
 acts=[({'fr':'alsace/colmar','en':'alsace/colmar'},0),({'fr':'alsace/strasbourg','en':'alsace/strasbourg'},0)],
 fr=dict(path='idees/aeroport-de-bale-mulhouse-colmar', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='Aéroport de Bâle-Mulhouse',
  title='Aéroport de Bâle-Mulhouse : aller à Colmar et Mulhouse',
  desc='De l’EuroAirport à Colmar : bus 11 (3 €, 10 min) jusqu’à la gare de Saint-Louis, puis TER en 40 min. Mulhouse en 17 min dès 4 €, Strasbourg en 1 h 15.',
  h1='De l’aéroport de Bâle-Mulhouse à Colmar, Mulhouse et Strasbourg',
  lead='Sortez côté français, prenez le bus 11 jusqu’à la gare de Saint-Louis, puis le train : comptez au moins une heure jusqu’à Colmar. Horaires et prix.',
  body=bale('fr'), book_lead='Quelques visites à réserver en Alsace.',
  faq=[('Comment aller de l’aéroport de Bâle-Mulhouse à Colmar'+N+'?','Prenez le bus 11 côté français jusqu’à la gare de Saint-Louis (10 à 15 minutes, 3 €), puis un TER pour Colmar (40 minutes en moyenne). Comptez au moins une heure au total.'),
       ('Combien coûte le bus de l’EuroAirport à la gare de Saint-Louis'+N+'?','3 € l’aller simple, en vente auprès du conducteur (carte ou espèces), en ligne ou par SMS (« EAP » au 93400).'),
       ('Le bus 11 circule-t-il le dimanche'+N+'?','Oui, tous les jours y compris fériés : le dimanche de 5 h 50 à 23 h 45, toutes les 30 à 50 minutes.'),
       ('Y a-t-il un train direct depuis l’aéroport de Bâle-Mulhouse'+N+'?','Non : l’aéroport n’a pas de gare. Le train part de Saint-Louis, à une dizaine de minutes en bus.')],
  cards_t='Nos guides d’Alsace', cards=[dict(href='alsace/colmar/',photo='colmar',name='Colmar',txt='La Petite Venise et ses marchés de Noël.'),dict(href='alsace/mulhouse/',photo='mulhouse',name='Mulhouse',txt='Musée de l’Automobile et Cité du Train.'),dict(href='idees/marches-de-noel-colmar-horaires/',photo='colmar',name='Marchés de Noël de Colmar',txt='Les horaires 2026.')]),
 en=dict(path='ideas/basel-mulhouse-airport-to-colmar', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Basel-Mulhouse airport',
  title='Basel-Mulhouse Airport to Colmar and Mulhouse',
  desc='From EuroAirport to Colmar: bus 11 (€3, 10 min) to Saint-Louis station, then a 40-minute train. Mulhouse in 17 min from €4, Strasbourg in about 1 h 15.',
  h1='From Basel-Mulhouse airport to Colmar, Mulhouse and Strasbourg',
  lead='Exit on the French side, take bus 11 to Saint-Louis station, then the train: allow at least an hour to Colmar. Times and fares.',
  body=bale('en'), book_lead='A few tours to book in Alsace.',
  faq=[('How do I get from Basel-Mulhouse airport to Colmar?','Take bus 11 on the French side to Saint-Louis station (10 to 15 minutes, €3), then a TER train to Colmar (40 minutes on average). Allow at least an hour in total.'),
       ('How much is the bus from EuroAirport to Saint-Louis station?','€3 one way, sold by the driver (card or cash), online or by text message (“EAP” to 93400).'),
       ('Does bus 11 run on Sundays?','Yes, every day including public holidays: on Sundays from 5.50 am to 11.45 pm, every 30 to 50 minutes.'),
       ('Is there a direct train from Basel-Mulhouse airport?','No: the airport has no station. Trains leave from Saint-Louis, about ten minutes away by bus.')],
  cards_t='Our Alsace guides', cards=[dict(href='alsace/colmar/',photo='colmar',name='Colmar',txt='Little Venice and its Christmas markets.'),dict(href='alsace/mulhouse/',photo='mulhouse',name='Mulhouse',txt='The car museum and the railway museum.'),dict(href='ideas/colmar-christmas-market-hours/',photo='colmar',name='Colmar Christmas markets',txt='2026 opening hours.')]))
for P in (PP,PB):
    for l in ('fr','en'):
        assert len(P[l]['title'])<=58,(l,P[l]['title'],len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,P[l]['desc'],len(P[l]['desc']))
for P in (PP,PB):
    for l in ('fr','en'): print(build(P,l))
