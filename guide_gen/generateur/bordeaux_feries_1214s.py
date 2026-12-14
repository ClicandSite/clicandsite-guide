# « Bordeaux le 25 décembre et le 1er janvier : ce qui est ouvert » FR+EN (14/12/2026, passage de 19 h 47) — objectif « sur place » + saison Noël.
# Sources relevées le 14/12/2026 :
#  - bordeaux.fr « Fonctionnement des services municipaux les jours fériés » (màj 9/06/2026) : musées municipaux (Beaux-Arts, Aquitaine, CAPC, MADD, muséum) fermés 25/12 et 1/01.
#  - quoifaireabordeaux.com « Que faire à Bordeaux vacances de Noël 2026 » (màj 14/12/2026) : marché des Quinconces ouvert 24 et 25/12 (11 h-22 h), jusqu'au 27/12 ;
#    patinoire Pey-Berland jusqu'au 3/01, 10-22 h (23 h sam.-dim.), 5 € ; sapin Pey-Berland allumé toute la nuit 24 et 31/12 ; son et lumière place de la Bourse
#    tous les soirs jusqu'au 3/01, 18 h 30-22 h 30, toutes les 15 min (y compris 31/12 et 1-3/01).
#  - quoifaireabordeaux.com « Marché de Noël Bordeaux 2026 » (9/10/2026) : 27/11-27/12, 11 h-21 h 30, ouvert 24 et 25/12 → fermeture écrite « 21 h 30 ou 22 h selon les sources ».
#  - lebonbon.fr (17/11/2026) : patinoire 27/11/2026-3/01/2027, 10-22 h, 23 h le week-end. citizenkid (9/12/2026) : son et lumière 4/12/2026-3/01/2027, place de la Bourse.
#  - bassins-lumieres.com FAQ : ouverts les jours fériés (horaires du jour non publiés → « vérifiez »).
#  - Cité du Vin : 24/12 jusqu'à 16 h, fermée le 25 (repris des pages dimanche/pluie, relevé déc. 2026) ; 1/01 non trouvé → non écrit.
#  - bordeaux.fr « festivités de fin d'année » (màj 11/12/2026) : Pass Noël TBM 3,50 €/jour du 5 au 25/12.
import sys; sys.path.insert(0,'/tmp/g')
from winter_gen import build, FR, EN
N=' '
def body(l):
    if l=='fr':
        S='../../aquitaine/'
        return (
 f'<p>À <a href="{S}bordeaux/">Bordeaux</a>, le jour de Noël n’est pas une journée morte{N}: le marché de Noël des Quinconces reste ouvert <strong>le 25{N}décembre</strong>, la patinoire tourne au pied de la cathédrale et le son et lumière de la place de la Bourse revient chaque soir jusqu’au <strong>3{N}janvier 2027</strong>. En revanche, les musées de la Ville sont fermés le 25{N}décembre et le 1er{N}janvier. Voici ce qui est ouvert, jour par jour.</p>'
 f'\n<h2>Le tableau des fêtes</h2>'
 f'<table class="tbl"><thead><tr><th>Lieu</th><th>24{N}déc.</th><th>25{N}déc.</th><th>31{N}déc.</th><th>1er{N}janv.</th></tr></thead><tbody>'
 f'<tr><td>Marché de Noël (Quinconces)</td><td>ouvert dès 11{N}h</td><td>ouvert dès 11{N}h</td><td>terminé (fin le 27)</td><td>terminé</td></tr>'
 f'<tr><td>Patinoire (place Pey-Berland)</td><td>installée</td><td>installée</td><td>installée</td><td>installée</td></tr>'
 f'<tr><td>Son et lumière (place de la Bourse)</td><td>18{N}h{N}30-22{N}h{N}30</td><td>18{N}h{N}30-22{N}h{N}30</td><td>18{N}h{N}30-22{N}h{N}30</td><td>18{N}h{N}30-22{N}h{N}30</td></tr>'
 f'<tr><td>Musées de la Ville (Aquitaine, CAPC, Beaux-Arts…)</td><td>ouverts</td><td>fermés</td><td>ouverts</td><td>fermés</td></tr>'
 f'<tr><td>Cité du Vin</td><td>jusqu’à 16{N}h</td><td>fermée</td><td>à vérifier</td><td>à vérifier</td></tr>'
 f'<tr><td>Bassins des Lumières</td><td>horaires à vérifier</td><td>ouverts (jour férié)</td><td>horaires à vérifier</td><td>ouverts (jour férié)</td></tr></tbody></table>'
 f'<p>«{N}Installée{N}» : la patinoire est en place jusqu’au 3{N}janvier, mais aucun horaire propre aux jours de fête n’est publié{N}; vérifiez sur place.</p>'
 f'\n<h2>Le 24 et le 25 décembre</h2><ul>'
 f'<li><strong>Le marché de Noël</strong>, place des Quinconces{N}: ouvert le 24 et le 25{N}décembre à partir de 11{N}h, jusqu’au soir (21{N}h{N}30 ou 22{N}h selon les sources). L’entrée est gratuite. Dernier jour{N}: le dimanche 27{N}décembre.</li>'
 f'<li><strong>La patinoire</strong>, place Pey-Berland, au pied de la cathédrale{N}: jusqu’au 3{N}janvier, en temps normal de 10{N}h à 22{N}h (23{N}h le samedi et le dimanche), 5{N}€ la séance. Le grand sapin de la place reste allumé toute la nuit du 24{N}décembre.</li>'
 f'<li><strong>Le son et lumière «{N}Bordeaux et la Nuit des Lumières{N}»</strong>{N}: projeté sur les trois façades centrales de la place de la Bourse, de 18{N}h{N}30 à 22{N}h{N}30, une séance d’une dizaine de minutes toutes les quinze minutes. Gratuit. Le miroir d’eau est juste en face.</li>'
 f'<li><strong>Les musées</strong>{N}: le musée d’Aquitaine, le CAPC, le musée des Beaux-Arts, le musée des Arts décoratifs et du Design et le muséum sont fermés le 25{N}décembre. La Cité du Vin ferme à 16{N}h le 24 et reste fermée le 25.</li>'
 f'<li><strong>Les Bassins des Lumières</strong>, dans l’ancienne base sous-marine{N}: ouverts les jours fériés, c’est l’une des rares visites à l’abri le 25{N}décembre. Les horaires changent selon les jours des vacances{N}: vérifiez-les et réservez sur le site du lieu (16{N}€, 12,50{N}€ en tarif réduit).</li></ul>'
 f'\n<h2>Le 31 décembre et le 1er janvier</h2><ul>'
 f'<li><strong>Le 31</strong>{N}: le marché de Noël est terminé, mais la patinoire, le son et lumière (18{N}h{N}30-22{N}h{N}30) et le sapin de Pey-Berland, allumé toute la nuit, restent au programme. Les musées de la Ville sont ouverts.</li>'
 f'<li><strong>Le 1er janvier</strong>{N}: les musées de la Ville sont fermés. Le son et lumière de la place de la Bourse revient le soir, comme jusqu’au 3{N}janvier{N}; les Bassins des Lumières ouvrent aussi les jours fériés. Pour la Cité du Vin, aucun horaire n’est publié pour ce jour{N}: vérifiez avant d’y aller.</li>'
 f'<li><strong>Le dimanche 3 janvier 2027</strong>{N}: premier dimanche du mois, les musées de la Ville sont gratuits, et c’est le dernier jour de la patinoire et du son et lumière.</li></ul>'
 f'\n<h2>Se déplacer</h2><p>Jusqu’au 25{N}décembre, le «{N}Pass Noël{N}» du réseau TBM coûte 3,50{N}€ la journée pour le tram, le bus et le bateau. Vous arrivez en avion{N}? Voir <a href="../aeroport-de-bordeaux-centre-ville/">de l’aéroport de Bordeaux au centre-ville</a>.</p>'
 f'\n<h2>Et si vous restez plus longtemps</h2><p>Voir <a href="../que-faire-a-bordeaux-le-dimanche/">que faire à Bordeaux le dimanche</a> (les marchés du dimanche matin) et <a href="../que-faire-a-bordeaux-quand-il-pleut/">que faire à Bordeaux quand il pleut</a> (horaires et prix des musées). Pour une sortie, <a href="../bordeaux-saint-emilion-train/">Saint-Émilion en train</a> est à une quarantaine de minutes.</p>'
 f'<p class="maj">Horaires relevés le 14{N}décembre 2026 (Ville de Bordeaux, Bassins des Lumières, quoifaireabordeaux.com, Le Bonbon, CitizenKid{N}; Cité du Vin relevée début décembre){N}; ils peuvent changer, vérifiez avant de partir.</p>')
    S='../../aquitaine/'
    return (
 f'<p>In <a href="{S}bordeaux/">Bordeaux</a>, Christmas Day is not a dead day: the Christmas market on Place des Quinconces stays open <strong>on 25 December</strong>, the ice rink runs at the foot of the cathedral and the sound-and-light show on Place de la Bourse comes back every evening until <strong>3 January 2027</strong>. The city museums, however, are closed on 25 December and 1 January. Here is what is open, day by day.</p>'
 '\n<h2>The holiday table</h2>'
 '<table class="tbl"><thead><tr><th>Place</th><th>24 Dec</th><th>25 Dec</th><th>31 Dec</th><th>1 Jan</th></tr></thead><tbody>'
 '<tr><td>Christmas market (Quinconces)</td><td>open from 11am</td><td>open from 11am</td><td>over (ends on the 27th)</td><td>over</td></tr>'
 '<tr><td>Ice rink (Place Pey-Berland)</td><td>in place</td><td>in place</td><td>in place</td><td>in place</td></tr>'
 '<tr><td>Sound-and-light show (Place de la Bourse)</td><td>6.30-10.30pm</td><td>6.30-10.30pm</td><td>6.30-10.30pm</td><td>6.30-10.30pm</td></tr>'
 '<tr><td>City museums (Aquitaine, CAPC, Fine Arts…)</td><td>open</td><td>closed</td><td>open</td><td>closed</td></tr>'
 '<tr><td>Cité du Vin</td><td>until 4pm</td><td>closed</td><td>check</td><td>check</td></tr>'
 '<tr><td>Bassins des Lumières</td><td>check hours</td><td>open (public holiday)</td><td>check hours</td><td>open (public holiday)</td></tr></tbody></table>'
 '<p>“In place”: the rink stays until 3 January, but no specific hours are published for the holidays; check on the spot.</p>'
 '\n<h2>24 and 25 December</h2><ul>'
 '<li><strong>The Christmas market</strong>, Place des Quinconces: open on 24 and 25 December from 11am until the evening (9.30pm or 10pm depending on the source). Free entry. Last day: Sunday 27 December.</li>'
 '<li><strong>The ice rink</strong>, Place Pey-Berland, at the foot of the cathedral: until 3 January, normally from 10am to 10pm (11pm on Saturdays and Sundays), €5 a session. The big Christmas tree on the square stays lit all night on 24 December.</li>'
 '<li><strong>The “Bordeaux et la Nuit des Lumières” sound-and-light show</strong>: projected on the three central façades of Place de la Bourse, from 6.30pm to 10.30pm, a ten-minute show every fifteen minutes. Free. The Miroir d’eau is right opposite.</li>'
 '<li><strong>Museums</strong>: the Musée d’Aquitaine, the CAPC, the Fine Arts Museum, the Decorative Arts and Design Museum and the natural history museum are closed on 25 December. The Cité du Vin closes at 4pm on the 24th and stays closed on the 25th.</li>'
 '<li><strong>The Bassins des Lumières</strong>, in the former submarine base: open on public holidays, it is one of the few indoor visits on 25 December. Hours vary during the holidays: check them and book on the venue’s website (€16, €12.50 reduced).</li></ul>'
 '\n<h2>31 December and 1 January</h2><ul>'
 '<li><strong>On the 31st</strong>: the Christmas market is over, but the ice rink, the sound-and-light show (6.30-10.30pm) and the Pey-Berland tree, lit all night, are still on. The city museums are open.</li>'
 '<li><strong>On 1 January</strong>: the city museums are closed. The sound-and-light show on Place de la Bourse comes back in the evening, as every night until 3 January; the Bassins des Lumières also open on public holidays. No hours are published for the Cité du Vin on that day: check before you go.</li>'
 '<li><strong>Sunday 3 January 2027</strong>: first Sunday of the month, the city museums are free, and it is the last day of the ice rink and of the sound-and-light show.</li></ul>'
 '\n<h2>Getting around</h2><p>Until 25 December, the TBM network’s “Pass Noël” costs €3.50 a day for tram, bus and river shuttle. Arriving by plane? See <a href="../bordeaux-airport-to-city-centre/">from Bordeaux airport to the city centre</a>.</p>'
 '\n<h2>If you stay longer</h2><p>See <a href="../bordeaux-on-a-sunday/">things to do in Bordeaux on a Sunday</a> (the Sunday morning markets) and <a href="../bordeaux-rainy-day/">things to do in Bordeaux when it rains</a> (museum hours and prices). For a day out, <a href="../bordeaux-to-saint-emilion-train/">Saint-Émilion by train</a> is about forty minutes away.</p>'
 '<p class="maj">Hours checked on 14 December 2026 (City of Bordeaux, Bassins des Lumières, quoifaireabordeaux.com, Le Bonbon, CitizenKid; Cité du Vin checked in early December); they may change, check before you go.</p>')
P=dict(photo='bordeaux', og='bordeaux', date='2026-12-14',
 acts=[({'fr':'idees/que-faire-a-bordeaux-quand-il-pleut','en':'ideas/bordeaux-rainy-day'},0),({'fr':'idees/que-faire-a-bordeaux-quand-il-pleut','en':'ideas/bordeaux-rainy-day'},1)],
 fr=dict(path='idees/bordeaux-25-decembre-1er-janvier', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='Bordeaux le 25 décembre',
  title='Bordeaux le 25 décembre et 1er janvier : ce qui est ouvert',
  desc='Le 25 décembre 2026, le marché de Noël de Bordeaux est ouvert, les musées de la Ville fermés. Patinoire, son et lumière, Bassins des Lumières : jour par jour.',
  h1='Bordeaux à Noël : ce qui est ouvert du 24 décembre au 1er janvier',
  lead='Le marché des Quinconces ouvre le jour de Noël, les musées de la Ville ferment le 25 décembre et le 1er janvier : patinoire, son et lumière et visites, jour par jour.',
  body=body('fr'), book_lead='À réserver à Bordeaux pendant les fêtes.',
  faq=[('Le marché de Noël de Bordeaux est-il ouvert le 25 décembre'+N+'?','Oui : en 2026, le marché de la place des Quinconces est ouvert le 24 et le 25 décembre à partir de 11 h, et jusqu’au dimanche 27 décembre.'),
       ('Les musées de Bordeaux sont-ils ouverts le 25 décembre et le 1er janvier'+N+'?','Non : les musées de la Ville (Aquitaine, CAPC, Beaux-Arts, Arts décoratifs et Design, muséum) sont fermés ces deux jours. La Cité du Vin est fermée le 25 décembre ; les Bassins des Lumières ouvrent les jours fériés.'),
       ('Que faire à Bordeaux le soir du 25 décembre'+N+'?','Le son et lumière de la place de la Bourse, gratuit, de 18 h 30 à 22 h 30 (une séance toutes les quinze minutes), puis le miroir d’eau et la patinoire de la place Pey-Berland.'),
       ('Jusqu’à quand la patinoire de Bordeaux est-elle installée'+N+'?','Jusqu’au 3 janvier 2027, place Pey-Berland : de 10 h à 22 h en temps normal, 23 h le samedi et le dimanche, 5 € la séance.'),
       ('Que faire à Bordeaux le 1er janvier'+N+'?','Les musées de la Ville sont fermés, mais les Bassins des Lumières ouvrent les jours fériés et le son et lumière de la place de la Bourse revient le soir jusqu’au 3 janvier.')],
  cards_t='Nos guides de Gironde', cards=[dict(href='aquitaine/bordeaux/',photo='bordeaux',name='Bordeaux',txt='La place de la Bourse et la Cité du Vin.'),dict(href='idees/que-faire-a-bordeaux-quand-il-pleut/',photo='bordeaux',name='Bordeaux sous la pluie',txt='Les musées et leurs jours de fermeture.'),dict(href='aquitaine/saint-emilion/',photo='saint-emilion',name='Saint-Émilion',txt='Le village des grands vins.')]),
 en=dict(path='ideas/bordeaux-christmas-day-new-years-day', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Bordeaux on Christmas Day',
  title='Bordeaux on Christmas Day and New Year’s Day: What’s Open',
  desc='On 25 December 2026 the Bordeaux Christmas market is open and the city museums closed. Ice rink, light show, Bassins des Lumières: day by day.',
  h1='Bordeaux at Christmas: what is open from 24 December to 1 January',
  lead='The Quinconces market opens on Christmas Day, the city museums close on 25 December and 1 January: ice rink, light show and visits, day by day.',
  body=body('en'), book_lead='To book in Bordeaux over the holidays.',
  faq=[('Is the Bordeaux Christmas market open on 25 December?','Yes: in 2026 the market on Place des Quinconces is open on 24 and 25 December from 11am, and until Sunday 27 December.'),
       ('Are Bordeaux museums open on 25 December and 1 January?','No: the city museums (Aquitaine, CAPC, Fine Arts, Decorative Arts and Design, natural history) are closed on both days. The Cité du Vin is closed on 25 December; the Bassins des Lumières open on public holidays.'),
       ('What to do in Bordeaux on the evening of 25 December?','The free sound-and-light show on Place de la Bourse, from 6.30pm to 10.30pm (a show every fifteen minutes), then the Miroir d’eau and the ice rink on Place Pey-Berland.'),
       ('Until when is the Bordeaux ice rink open?','Until 3 January 2027, on Place Pey-Berland: normally from 10am to 10pm, 11pm on Saturdays and Sundays, €5 a session.'),
       ('What to do in Bordeaux on 1 January?','The city museums are closed, but the Bassins des Lumières open on public holidays and the sound-and-light show on Place de la Bourse returns in the evening until 3 January.')],
  cards_t='Our Gironde guides', cards=[dict(href='aquitaine/bordeaux/',photo='bordeaux',name='Bordeaux',txt='Place de la Bourse and the Cité du Vin.'),dict(href='ideas/bordeaux-rainy-day/',photo='bordeaux',name='Bordeaux in the rain',txt='Museums and their closing days.'),dict(href='aquitaine/saint-emilion/',photo='saint-emilion',name='Saint-Émilion',txt='The village of great wines.')]))
for l in ('fr','en'):
    assert len(P[l]['title'])<=58,(l,len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,len(P[l]['desc']))
for l in ('fr','en'): print(build(P,l))
