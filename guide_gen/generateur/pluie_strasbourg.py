# « Que faire à Strasbourg quand il pleut » FR+EN (06/12/2026, passage de 7 h 47) — objectif « sur place », lot 3 (Strasbourg).
# Sources relevées le 6/12/2026 : strasbourg.eu/web/musees/tous-les-horaires (horaires de la semaine du 7/12, 24/12 et 31/12 10h-13h/14h-16h,
# fermés 25/12 et 1/01 ; Musée historique fermé le 31/12 ; Musée alsacien fermé pour travaux du 7/07/2025 au 1/06/2028 ; Palais Rohan fermé le mardi,
# autres musées le lundi) ; fiches « informations pratiques » Œuvre Notre-Dame (3 place du Château, 9 €/5 €, dernier billet 17h30, tarif réduit avec le
# billet de l'horloge) et Musée historique (2 rue du Vieux-Marché-aux-Poissons) ; en.musees.strasbourg.eu/price (9 €/5 €, gratuit moins de 18 ans,
# billets aux caisses seulement) ; batorama.com (circuit rouge 1 h 10). Cathédrale, horloge (2 €), marché de Noël : page alsace/strasbourg du guide.
import sys; sys.path.insert(0,'/tmp/g')
from winter_gen import build
N=' '
def body(l):
    if l=='fr':
        A='../../alsace/'
        return (
 f'<p>Strasbourg se visite très bien sous la pluie{N}: la cathédrale, une dizaine de musées de la Ville à quelques minutes à pied les uns des autres, et un tour de la Grande Île en bateau. Seul piège{N}: les musées ne ferment pas tous le même jour. Voici les horaires d’hiver et les bons choix selon le jour.</p>'
 f'\n<h2>Les visites à l’abri</h2><ul>'
 f'<li><strong>La <a href="{A}strasbourg/">cathédrale Notre-Dame</a></strong>{N}: entrée libre en dehors des offices. L’horloge astronomique{N}: film de présentation à 12{N}h, puis défilé des apôtres à 12{N}h{N}30 (2{N}€, 1,50{N}€ pour les 6-18 ans).</li>'
 f'<li><strong>Le musée de l’Œuvre Notre-Dame</strong>, 3 place du Château, juste à côté{N}: les sculptures et vitraux d’origine de la cathédrale. Avec le billet de l’horloge, l’entrée passe au tarif réduit.</li>'
 f'<li><strong>Le palais Rohan</strong>, au pied de la cathédrale{N}: trois musées sous le même toit (Beaux-Arts, Arts décoratifs, Archéologique). Attention, ils sont fermés le <strong>mardi</strong>.</li>'
 f'<li><strong>Le Musée historique</strong>, 2 rue du Vieux-Marché-aux-Poissons{N}: l’histoire de la ville, à deux pas du palais Rohan.</li>'
 f'<li><strong>Le musée d’Art moderne et contemporain</strong>, au bord de l’Ill, et le <strong>musée Tomi Ungerer</strong> (illustration), idéal avec des enfants.</li>'
 f'<li><strong>Une croisière sur l’Ill</strong>{N}: le circuit rouge de Batorama fait le tour de la Grande Île en 1{N}h{N}10.</li></ul>'
 f'\n<h2>Horaires et prix des musées (hiver 2026-2027)</h2>'
 f'<table class="tbl"><thead><tr><th>Musées</th><th>Fermés</th><th>Horaires</th></tr></thead><tbody>'
 f'<tr><td>Œuvre Notre-Dame, Musée historique, Art moderne et contemporain, Tomi Ungerer, Musée zoologique</td><td>le lundi</td><td>mar.-ven. 10{N}h-13{N}h et 14{N}h-18{N}h{N}; sam.-dim. 10{N}h-18{N}h</td></tr>'
 f'<tr><td>Palais Rohan (Beaux-Arts, Arts décoratifs, Archéologique)</td><td>le mardi</td><td>lun. et mer.-ven. 10{N}h-13{N}h et 14{N}h-18{N}h{N}; sam.-dim. 10{N}h-18{N}h</td></tr></tbody></table>'
 f'<p>Entrée{N}: 9{N}€, 5{N}€ en tarif réduit, gratuite pour les moins de 18 ans. Les billets s’achètent aux caisses des musées (pas de vente en ligne pour l’instant){N}; le dernier billet du jour est vendu à 17{N}h{N}30. Le <strong>Musée alsacien est fermé pour travaux</strong> jusqu’au 1er{N}juin 2028.</p>'
 f'\n<h2>Pendant les fêtes</h2><p>Les 24 et 31{N}décembre, les musées ouvrent de 10{N}h à 13{N}h et de 14{N}h à 16{N}h (le Musée historique est fermé le 31). Ils sont fermés le 25{N}décembre et le 1er{N}janvier. Le marché de Noël est ouvert jusqu’au 27{N}décembre{N}; les chalets ferment à 18{N}h les 24 et 25{N}décembre. Plan de la journée pluvieuse{N}: la cathédrale et l’horloge vers midi, le palais Rohan ou l’Œuvre Notre-Dame l’après-midi, puis les marchés illuminés à la tombée de la nuit. Pour les dates des autres villes, voir les <a href="../marches-de-noel-alsace/">marchés de Noël en Alsace</a>.</p>'
 f'<p class="maj">Horaires et tarifs relevés le 6{N}décembre 2026 sur le site des musées de la Ville de Strasbourg et de Batorama{N}; ils peuvent changer pendant les expositions, vérifiez avant de partir.</p>')
    A='../../alsace/'
    return (
 '<p>Strasbourg works very well in the rain: the cathedral, a dozen city museums a few minutes’ walk apart, and a boat trip around the Grande Île. The one catch: the museums do not all close on the same day. Here are the winter opening hours and the best choices for each day.</p>'
 '\n<h2>Indoor visits</h2><ul>'
 f'<li><strong><a href="{A}strasbourg/">Notre-Dame Cathedral</a></strong>: free entry outside services. The astronomical clock: presentation film at 12 noon, then the parade of the apostles at 12.30 pm (€2, €1.50 for ages 6-18).</li>'
 '<li><strong>The Œuvre Notre-Dame Museum</strong>, 3 Place du Château, right next door: the cathedral’s original sculptures and stained glass. With your clock ticket, you get the reduced rate.</li>'
 '<li><strong>The Palais Rohan</strong>, at the foot of the cathedral: three museums under one roof (Fine Arts, Decorative Arts, Archaeology). Note that they are closed on <strong>Tuesdays</strong>.</li>'
 '<li><strong>The Historical Museum</strong>, 2 Rue du Vieux-Marché-aux-Poissons: the history of the city, a short walk from the Palais Rohan.</li>'
 '<li><strong>The Museum of Modern and Contemporary Art</strong>, on the Ill, and the <strong>Tomi Ungerer Museum</strong> (illustration), ideal with children.</li>'
 '<li><strong>A boat trip on the Ill</strong>: Batorama’s red tour circles the Grande Île in 1 hour 10 minutes.</li></ul>'
 '\n<h2>Museum hours and prices (winter 2026-2027)</h2>'
 '<table class="tbl"><thead><tr><th>Museums</th><th>Closed</th><th>Hours</th></tr></thead><tbody>'
 '<tr><td>Œuvre Notre-Dame, Historical Museum, Modern and Contemporary Art, Tomi Ungerer, Zoological Museum</td><td>Mondays</td><td>Tue-Fri 10 am-1 pm and 2-6 pm; Sat-Sun 10 am-6 pm</td></tr>'
 '<tr><td>Palais Rohan (Fine Arts, Decorative Arts, Archaeology)</td><td>Tuesdays</td><td>Mon and Wed-Fri 10 am-1 pm and 2-6 pm; Sat-Sun 10 am-6 pm</td></tr></tbody></table>'
 '<p>Admission: €9, €5 reduced, free for under-18s. Tickets are sold at the museum desks only (no online sales for now); the last ticket of the day is sold at 5.30 pm. The <strong>Alsatian Museum is closed for works</strong> until 1 June 2028.</p>'
 '\n<h2>Over the holidays</h2><p>On 24 and 31 December, the museums open 10 am to 1 pm and 2 to 4 pm (the Historical Museum is closed on the 31st). They are closed on 25 December and 1 January. The Christmas market runs until 27 December; the stalls close at 6 pm on 24 and 25 December. A rainy-day plan: the cathedral and the clock around noon, the Palais Rohan or the Œuvre Notre-Dame in the afternoon, then the lit-up markets at nightfall. For the other towns’ dates, see the <a href="../alsace-christmas-markets/">Alsace Christmas markets</a>.</p>'
 '<p class="maj">Opening hours and prices checked on 6 December 2026 on the Strasbourg city museums and Batorama websites; they may change during exhibitions, check before you go.</p>')
P=dict(photo='strasbourg', og='strasbourg', date='2026-12-06',
 acts=[({'fr':'alsace/strasbourg','en':'alsace/strasbourg'},0),({'fr':'idees/marches-de-noel-alsace','en':'ideas/alsace-christmas-markets'},0)],
 fr=dict(path='idees/que-faire-a-strasbourg-quand-il-pleut', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='Strasbourg quand il pleut',
  title='Que faire à Strasbourg quand il pleut : musées, horaires',
  desc='Strasbourg sous la pluie : cathédrale et horloge (12 h 30), musées à 9 € (gratuits moins de 18 ans), palais Rohan fermé le mardi, croisière sur l’Ill.',
  h1='Que faire à Strasbourg quand il pleut',
  lead='La cathédrale, l’horloge astronomique, une dizaine de musées dans la Grande Île et un tour en bateau : à Strasbourg, la pluie ne gâche pas la journée. Il suffit de connaître les jours de fermeture.',
  body=body('fr'), book_lead='À réserver pour une journée pluvieuse à Strasbourg.',
  faq=[('Que faire à Strasbourg quand il pleut'+N+'?','Visiter la cathédrale et son horloge astronomique (défilé des apôtres à 12 h 30), puis les musées de la Ville : l’Œuvre Notre-Dame, le palais Rohan, le Musée historique ou le musée Tomi Ungerer. Une croisière sur l’Ill fait aussi le tour de la Grande Île en 1 h 10.'),
       ('Combien coûtent les musées de Strasbourg'+N+'?','9 € l’entrée, 5 € en tarif réduit, et gratuit pour les moins de 18 ans. Les billets s’achètent aux caisses des musées.'),
       ('Quels musées de Strasbourg sont fermés le lundi'+N+'?','L’Œuvre Notre-Dame, le Musée historique, le musée d’Art moderne et contemporain, le musée Tomi Ungerer et le Musée zoologique. Les trois musées du palais Rohan ferment, eux, le mardi.'),
       ('Les musées de Strasbourg sont-ils ouverts à Noël'+N+'?','Ils ouvrent les 24 et 31 décembre de 10 h à 13 h et de 14 h à 16 h, et sont fermés le 25 décembre et le 1er janvier. Le Musée historique est aussi fermé le 31 décembre.'),
       ('Le Musée alsacien est-il ouvert'+N+'?','Non, il est fermé pour travaux jusqu’au 1er juin 2028.')],
  cards_t='Nos guides de Strasbourg et de l’Alsace', cards=[dict(href='alsace/strasbourg/',photo='strasbourg',name='Strasbourg',txt='Le plus ancien marché de Noël de France.'),dict(href='idees/marches-de-noel-alsace/',photo='colmar',name='Marchés de Noël en Alsace',txt='Dates 2026 et itinéraire.'),dict(href='alsace/haut-koenigsbourg/',photo='haut-koenigsbourg',name='Haut-Kœnigsbourg',txt='Un château fort décoré pour Noël.')]),
 en=dict(path='ideas/strasbourg-rainy-day', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Strasbourg on a rainy day',
  title='Things to Do in Strasbourg When It Rains: Museums',
  desc='Strasbourg in the rain: cathedral and clock (12.30 pm), museums at €9 (free under 18), Palais Rohan closed on Tuesdays, boat trip on the Ill.',
  h1='Things to do in Strasbourg when it rains',
  lead='The cathedral, the astronomical clock, a dozen museums on the Grande Île and a boat trip: in Strasbourg, rain does not spoil the day. You just need to know the closing days.',
  body=body('en'), book_lead='To book for a rainy day in Strasbourg.',
  faq=[('What to do in Strasbourg when it rains?','Visit the cathedral and its astronomical clock (parade of the apostles at 12.30 pm), then the city museums: the Œuvre Notre-Dame, the Palais Rohan, the Historical Museum or the Tomi Ungerer Museum. A boat trip on the Ill also circles the Grande Île in 1 hour 10 minutes.'),
       ('How much are the Strasbourg museums?','€9 per museum, €5 reduced, and free for under-18s. Tickets are sold at the museum desks.'),
       ('Which Strasbourg museums are closed on Mondays?','The Œuvre Notre-Dame, the Historical Museum, the Museum of Modern and Contemporary Art, the Tomi Ungerer Museum and the Zoological Museum. The three Palais Rohan museums close on Tuesdays instead.'),
       ('Are the Strasbourg museums open at Christmas?','They open on 24 and 31 December from 10 am to 1 pm and 2 to 4 pm, and are closed on 25 December and 1 January. The Historical Museum is also closed on 31 December.'),
       ('Is the Alsatian Museum open?','No, it is closed for works until 1 June 2028.')],
  cards_t='Our Strasbourg and Alsace guides', cards=[dict(href='alsace/strasbourg/',photo='strasbourg',name='Strasbourg',txt='France’s oldest Christmas market.'),dict(href='ideas/alsace-christmas-markets/',photo='colmar',name='Alsace Christmas markets',txt='2026 dates and itinerary.'),dict(href='alsace/haut-koenigsbourg/',photo='haut-koenigsbourg',name='Haut-Kœnigsbourg',txt='A castle decorated for Christmas.')]))
for l in ('fr','en'):
    assert len(P[l]['title'])<=58,(l,len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,len(P[l]['desc']))
for l in ('fr','en'): print(build(P,l))
