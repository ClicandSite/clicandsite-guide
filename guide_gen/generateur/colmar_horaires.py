# « Marchés de Noël de Colmar : horaires 2026 et idées s'il pleut » FR+EN (06/12/2026, passage de 7 h 47) — objectif « sur place », lot 3 (Colmar).
# Sources relevées le 6/12/2026 : horaires des marchés (lun.-jeu. 11h-19h, ven.-dim. 10h-20h, 24/12 11h-17h ; marché gourmand plateau sportif de la
# Montagne-Verte tous les jours 11h-22h jusqu'au 3/01/2027, grande roue à côté) — concordants jds.fr (fiche « Marché de Noël gourmand ») et evous.fr
# (« Les marchés de Noël de Colmar en 2026 ») ; Koïfhus intérieur. 25/12, 26-27/12, 31/12, prix de la grande roue : une seule source → non écrits.
# Musée Unterlinden (musee-unterlinden.com, page tarifs : 14 €, 9 € 12-17 ans et étudiants < 30 ans, gratuit < 12 ans, audioguide 3 € ; fermé mardi,
# 1/01, 25/12 ; 9h-16h les 24 et 31/12) + horaires 9h-18h déjà relevés le 18/11 (page alsace/colmar). Musée du Jouet (jds.fr, fiche à jour déc. 2026 :
# 40 rue Vauban, 10h-17h sauf mardi, 18h pendant les vacances scolaires, 6,50 €, 5 € 8-18 ans, gratuit < 8 ans ; expo « 4026 » jusqu'au 4/01/2027).
# Haut-Koenigsbourg et navettes : page du guide (vérifiées le 18/11).
import sys; sys.path.insert(0,'/tmp/g')
from winter_gen import build
N=' '
def body(l):
    if l=='fr':
        A='../../alsace/'
        return (
 f'<p>Les marchés de Noël de <a href="{A}colmar/">Colmar</a> sont ouverts du 23{N}novembre au 29{N}décembre 2026, en accès libre, mais leurs horaires changent selon le jour. Voici les heures d’ouverture, puis les visites à faire à l’abri s’il pleut ou s’il fait trop froid.</p>'
 f'\n<h2>Les horaires des marchés de Noël 2026</h2>'
 f'<table class="tbl"><thead><tr><th>Jour</th><th>Marchés de la vieille ville</th></tr></thead><tbody>'
 f'<tr><td>Du lundi au jeudi</td><td>11{N}h-19{N}h</td></tr>'
 f'<tr><td>Du vendredi au dimanche</td><td>10{N}h-20{N}h</td></tr>'
 f'<tr><td>Jeudi 24{N}décembre</td><td>11{N}h-17{N}h</td></tr>'
 f'<tr><td>Marché gourmand (plateau sportif de la Montagne-Verte)</td><td>tous les jours 11{N}h-22{N}h, jusqu’au 3{N}janvier 2027</td></tr></tbody></table>'
 f'<p>Les marchés de la vieille ville{N}: place des Dominicains, place de l’Ancienne-Douane, place Jeanne-d’Arc, la Petite Venise (le marché des enfants) et le Koïfhus, un marché couvert d’artisans. La grande roue se trouve près du marché gourmand. Pour voir la Petite Venise illuminée, restez après la tombée de la nuit, vers 17{N}h.</p>'
 f'\n<h2>S’il pleut{N}: les visites à l’abri</h2><ul>'
 f'<li><strong>Le Koïfhus</strong>{N}: le seul marché de Noël couvert de la ville, dans l’ancienne douane.</li>'
 f'<li><strong>Le musée Unterlinden</strong>, place Unterlinden{N}: le retable d’Issenheim. Ouvert de 9{N}h à 18{N}h (dernière entrée 17{N}h{N}30), fermé le mardi. 14{N}€, 9{N}€ pour les 12-17 ans et les étudiants de moins de 30 ans, gratuit pour les moins de 12 ans (audioguide 3{N}€). Les 24 et 31{N}décembre, il ouvre de 9{N}h à 16{N}h{N}; il est fermé le 25{N}décembre et le 1er{N}janvier.</li>'
 f'<li><strong>Le musée du Jouet</strong>, 40 rue Vauban{N}: trois étages de jouets anciens et de trains miniatures. Ouvert de 10{N}h à 17{N}h (18{N}h pendant les vacances scolaires), fermé le mardi. 6,50{N}€, 5{N}€ pour les 8-18 ans, gratuit pour les moins de 8 ans. L’exposition «{N}4026 – Des jouets éternels{N}?{N}» se termine le 4{N}janvier 2027.</li>'
 f'<li><strong>Le <a href="{A}haut-koenigsbourg/">château du Haut-Kœnigsbourg</a></strong>, à 26{N}km{N}: décoré pour Noël jusqu’au 3{N}janvier 2027, 12{N}€ (8{N}€ pour les 6-17 ans), fermé les 25 et 26{N}décembre et le 1er{N}janvier.</li></ul>'
 f'\n<h2>Bon à savoir</h2><p>Le centre-ville est fermé aux voitures pendant les heures d’ouverture des marchés{N}: venez en train (30 minutes environ depuis Strasbourg) ou garez-vous en périphérie. Jusqu’au 20{N}décembre, des navettes de Noël partent de la gare vers les marchés de <a href="{A}riquewihr/">Riquewihr</a> et de <a href="{A}kaysersberg/">Kaysersberg</a>. Évitez le mardi pour les musées, et le samedi après-midi pour la foule. Le calendrier des autres marchés est sur notre page <a href="../marches-de-noel-alsace/">marchés de Noël en Alsace</a>.</p>'
 f'<p class="maj">Horaires relevés le 6{N}décembre 2026 (programme des marchés publié par la presse locale, site du musée Unterlinden, fiche du musée du Jouet){N}; ils peuvent changer, vérifiez avant de partir.</p>')
    A='../../alsace/'
    return (
 f'<p>The <a href="{A}colmar/">Colmar</a> Christmas markets are open from 23 November to 29 December 2026, free to enter, but their hours change with the day. Here are the opening times, followed by indoor visits if it rains or is too cold.</p>'
 '\n<h2>2026 Christmas market opening hours</h2>'
 '<table class="tbl"><thead><tr><th>Day</th><th>Old town markets</th></tr></thead><tbody>'
 '<tr><td>Monday to Thursday</td><td>11 am-7 pm</td></tr>'
 '<tr><td>Friday to Sunday</td><td>10 am-8 pm</td></tr>'
 '<tr><td>Thursday 24 December</td><td>11 am-5 pm</td></tr>'
 '<tr><td>Food market (Montagne-Verte sports ground)</td><td>daily 11 am-10 pm, until 3 January 2027</td></tr></tbody></table>'
 '<p>The old town markets: Place des Dominicains, Place de l’Ancienne-Douane, Place Jeanne-d’Arc, Little Venice (the children’s market) and the Koïfhus, a covered craft market. The Ferris wheel stands near the food market. To see Little Venice lit up, stay after nightfall, around 5 pm.</p>'
 '\n<h2>If it rains: indoor visits</h2><ul>'
 '<li><strong>The Koïfhus</strong>: the town’s only covered Christmas market, in the old customs house.</li>'
 '<li><strong>The Unterlinden Museum</strong>, Place Unterlinden: the Isenheim Altarpiece. Open 9 am to 6 pm (last entry 5.30 pm), closed on Tuesdays. €14, €9 for ages 12-17 and students under 30, free under 12 (audio guide €3). On 24 and 31 December it opens 9 am to 4 pm; it is closed on 25 December and 1 January.</li>'
 '<li><strong>The Toy Museum</strong>, 40 Rue Vauban: three floors of old toys and model trains. Open 10 am to 5 pm (6 pm during French school holidays), closed on Tuesdays. €6.50, €5 for ages 8-18, free under 8. The “4026 – Des jouets éternels?” exhibition ends on 4 January 2027.</li>'
 f'<li><strong><a href="{A}haut-koenigsbourg/">Haut-Kœnigsbourg Castle</a></strong>, 26 km away: decorated for Christmas until 3 January 2027, €12 (€8 for ages 6-17), closed on 25 and 26 December and 1 January.</li></ul>'
 f'\n<h2>Good to know</h2><p>The town centre is closed to cars while the markets are open: come by train (about 30 minutes from Strasbourg) or park on the outskirts. Until 20 December, Christmas shuttles leave the station for the markets of <a href="{A}riquewihr/">Riquewihr</a> and <a href="{A}kaysersberg/">Kaysersberg</a>. Avoid Tuesdays for museums, and Saturday afternoons for the crowds. The other markets’ dates are on our <a href="../alsace-christmas-markets/">Alsace Christmas markets</a> page.</p>'
 '<p class="maj">Opening hours checked on 6 December 2026 (market programme published by the local press, Unterlinden Museum website, Toy Museum listing); they may change, check before you go.</p>')
P=dict(photo='colmar', og='colmar', date='2026-12-06',
 acts=[({'fr':'alsace/colmar','en':'alsace/colmar'},0)],
 fr=dict(path='idees/marches-de-noel-colmar-horaires', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='Horaires des marchés de Colmar',
  title='Marchés de Noël de Colmar : horaires 2026 et visites',
  desc='Marchés de Noël de Colmar 2026 : 11 h-19 h du lundi au jeudi, 10 h-20 h du vendredi au dimanche, 11 h-17 h le 24 décembre. S’il pleut : Koïfhus, musées.',
  h1='Marchés de Noël de Colmar : horaires 2026',
  lead='Ouverts jusqu’au 29 décembre, mais pas aux mêmes heures en semaine et le week-end : les horaires du jour, et que faire à Colmar s’il pleut.',
  body=body('fr'), book_lead='À réserver pendant votre séjour à Colmar.',
  faq=[('Quels sont les horaires du marché de Noël de Colmar'+N+'?','En 2026, les marchés de la vieille ville ouvrent de 11 h à 19 h du lundi au jeudi et de 10 h à 20 h du vendredi au dimanche, jusqu’au 29 décembre. Le 24 décembre, ils ferment à 17 h.'),
       ('Jusqu’à quelle heure est ouvert le marché gourmand de Colmar'+N+'?','Jusqu’à 22 h : le marché gourmand, sur le plateau sportif de la Montagne-Verte, ouvre tous les jours de 11 h à 22 h jusqu’au 3 janvier 2027.'),
       ('Que faire à Colmar quand il pleut'+N+'?','Le Koïfhus, marché de Noël couvert, le musée Unterlinden (14 €, fermé le mardi) et le musée du Jouet (6,50 €, fermé le mardi). Le château du Haut-Kœnigsbourg, à 26 km, se visite aussi à l’abri.'),
       ('Le musée Unterlinden est-il ouvert à Noël'+N+'?','Il ouvre de 9 h à 16 h les 24 et 31 décembre, et il est fermé le 25 décembre et le 1er janvier.')],
  cards_t='Nos guides de Colmar et de l’Alsace', cards=[dict(href='alsace/colmar/',photo='colmar',name='Colmar',txt='La Petite Venise illuminée.'),dict(href='idees/marches-de-noel-alsace/',photo='strasbourg',name='Marchés de Noël en Alsace',txt='Dates 2026 et itinéraire.'),dict(href='alsace/haut-koenigsbourg/',photo='haut-koenigsbourg',name='Haut-Kœnigsbourg',txt='Un château fort décoré pour Noël.')]),
 en=dict(path='ideas/colmar-christmas-market-hours', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Colmar market hours',
  title='Colmar Christmas Market Hours 2026 and Rainy Days',
  desc='Colmar Christmas markets 2026: 11 am-7 pm Monday to Thursday, 10 am-8 pm Friday to Sunday, 11 am-5 pm on 24 December. If it rains: Koïfhus, museums.',
  h1='Colmar Christmas market opening hours 2026',
  lead='Open until 29 December, but not at the same times on weekdays and weekends: today’s opening hours, and what to do in Colmar if it rains.',
  body=body('en'), book_lead='To book during your stay in Colmar.',
  faq=[('What are the Colmar Christmas market opening hours?','In 2026, the old town markets open 11 am to 7 pm Monday to Thursday and 10 am to 8 pm Friday to Sunday, until 29 December. On 24 December they close at 5 pm.'),
       ('How late is the Colmar food market open?','Until 10 pm: the food market, on the Montagne-Verte sports ground, opens daily 11 am to 10 pm until 3 January 2027.'),
       ('What to do in Colmar when it rains?','The Koïfhus, a covered Christmas market, the Unterlinden Museum (€14, closed on Tuesdays) and the Toy Museum (€6.50, closed on Tuesdays). Haut-Kœnigsbourg Castle, 26 km away, is also an indoor visit.'),
       ('Is the Unterlinden Museum open at Christmas?','It opens 9 am to 4 pm on 24 and 31 December, and is closed on 25 December and 1 January.')],
  cards_t='Our Colmar and Alsace guides', cards=[dict(href='alsace/colmar/',photo='colmar',name='Colmar',txt='Little Venice lit up.'),dict(href='ideas/alsace-christmas-markets/',photo='strasbourg',name='Alsace Christmas markets',txt='2026 dates and itinerary.'),dict(href='alsace/haut-koenigsbourg/',photo='haut-koenigsbourg',name='Haut-Kœnigsbourg',txt='A castle decorated for Christmas.')]))
for l in ('fr','en'):
    assert len(P[l]['title'])<=58,(l,len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,len(P[l]['desc']))
for l in ('fr','en'): print(build(P,l))
