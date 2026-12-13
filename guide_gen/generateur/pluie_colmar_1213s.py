# « Que faire à Colmar quand il pleut » FR+EN (13/12/2026, passage de 19 h 47) — objectif « sur place », lot 3 (Colmar).
# Sources relevées le 13/12/2026 : musee-unterlinden.com (tarifs/horaires, page màj 17/11/2026 : mer.-lun. 9h-18h, fermé mardi, 24 et 31/12 9h-16h,
# fermé 1/01, 1/05, 11/11, 25/12 ; 14 €, 9 € 12-17 ans et étudiants < 30 ans, gratuit < 12 ans, audioguide 3 €) ; citypass.tourisme-colmar.com
# fiches musée du Jouet (40 rue Vauban ; déc., juil.-août et petites vacances 10h-18h tous les jours, sinon 10h-17h fermé mardi ; 6,50 €/5 € 8-18 ans ;
# fermé 1/01, 1/05, 1/11, 25/12), musée Bartholdi (30 rue des Marchands ; mar.-dim. 10h-12h/14h-18h, 16h les 24 et 31/12, fermeture annuelle
# 1/01-5/02, fermé 25/12 ; 5 €/4 €, gratuit < 18 ans), musée d'Histoire naturelle (11 rue Turenne ; période scolaire mar.-ven. 9h-12h/14h-17h,
# sam.-dim. 10h-12h/14h-18h, vacances 10h-13h/14h-18h sauf lundi ; 6 €/4,50 € ; fermé 25/12, 1/01), église des Dominicains (ouverte 5-31/03 et
# 24/07-30/12 ; 2 €), City Pass (35 €, 9-17 ans 30 €, 7 jours). Marchés de Noël (jusqu'au 29/12, Koïfhus couvert) : page du guide relevée le 6/12.
import sys; sys.path.insert(0,'/tmp/g')
from winter_gen import build
N=' '
def body(l):
    A='../../alsace/'
    if l=='fr':
        return (
 f'<p>Colmar se visite très bien sous la pluie{N}: la vieille ville est petite et ses musées sont à quelques minutes à pied les uns des autres. Le piège, ce sont les jours de fermeture{N}: le musée Unterlinden ferme le mardi, le musée Bartholdi le lundi, et l’hiver plusieurs lieux font une pause. Voici les horaires et les bons choix selon le jour.</p>'
 f'\n<h2>Les visites à l’abri</h2><ul>'
 f'<li><strong>Le musée Unterlinden</strong>, place Unterlinden{N}: le célèbre retable d’Issenheim, dans un ancien couvent. Ouvert de 9{N}h à 18{N}h (dernière entrée 17{N}h{N}30), <strong>fermé le mardi</strong>. 14{N}€, 9{N}€ pour les 12-17 ans et les étudiants de moins de 30 ans, gratuit pour les moins de 12 ans (audioguide 3{N}€). Comptez deux heures.</li>'
 f'<li><strong>Le musée du Jouet</strong>, 40 rue Vauban{N}: jouets anciens et trains miniatures sur trois étages, idéal avec des enfants. En décembre et pendant les petites vacances scolaires, ouvert tous les jours de 10{N}h à 18{N}h{N}; le reste de l’hiver de 10{N}h à 17{N}h, fermé le mardi. 6,50{N}€, 5{N}€ pour les 8-18 ans, gratuit pour les moins de 8 ans.</li>'
 f'<li><strong>Le musée Bartholdi</strong>, 30 rue des Marchands{N}: la maison natale du sculpteur de la statue de la Liberté. Du mardi au dimanche, 10{N}h-12{N}h et 14{N}h-18{N}h, <strong>fermé le lundi</strong>, et fermé pour sa pause annuelle du 1er{N}janvier au 5{N}février. 5{N}€, gratuit pour les moins de 18 ans.</li>'
 f'<li><strong>Le musée d’Histoire naturelle et d’Ethnographie</strong>, 11 rue Turenne, près de la Petite Venise. Fermé le lundi. Pendant les vacances scolaires, 10{N}h-13{N}h et 14{N}h-18{N}h{N}; en période scolaire, 9{N}h-12{N}h et 14{N}h-17{N}h en semaine, 10{N}h-12{N}h et 14{N}h-18{N}h le week-end. 6{N}€, 4,50{N}€ en tarif réduit (7-18 ans notamment).</li>'
 f'<li><strong>L’église des Dominicains</strong>, place des Dominicains{N}: la Vierge au buisson de roses de Martin Schongauer (1473). Ouverte jusqu’au 30{N}décembre, puis fermée jusqu’au 5{N}mars. 2{N}€.</li>'
 f'<li><strong>Le Koïfhus</strong>, l’ancienne douane{N}: pendant les <a href="../marches-de-noel-colmar-horaires/">marchés de Noël</a> (jusqu’au 29{N}décembre en 2026), c’est le seul marché couvert de la ville, avec des artisans.</li></ul>'
 f'\n<h2>Quel musée selon le jour{N}?</h2>'
 f'<table class="tbl"><thead><tr><th>Jour</th><th>Ouverts</th><th>Fermés</th></tr></thead><tbody>'
 f'<tr><td>Lundi</td><td>Unterlinden, musée du Jouet</td><td>Bartholdi, Histoire naturelle</td></tr>'
 f'<tr><td>Mardi</td><td>Bartholdi (sauf janvier), Histoire naturelle, musée du Jouet en décembre et pendant les vacances</td><td>Unterlinden{N}; musée du Jouet hors décembre et vacances</td></tr>'
 f'<tr><td>Du mercredi au dimanche</td><td>Tous (Bartholdi fermé du 1er{N}janvier au 5{N}février)</td><td>—</td></tr></tbody></table>'
 f'\n<h2>Pendant les fêtes</h2><p>Les 24 et 31{N}décembre, le musée Unterlinden ouvre de 9{N}h à 16{N}h et le musée Bartholdi ferme à 16{N}h. Le 25{N}décembre et le 1er{N}janvier, les musées Unterlinden, du Jouet et d’Histoire naturelle sont fermés{N}; le musée Bartholdi est fermé le 25 et en pause dès le 1er{N}janvier. Les marchés de Noël, eux, ouvrent le 25 (voir <a href="../strasbourg-colmar-25-decembre/">ce qui est ouvert du 24 décembre au 1er janvier</a>).</p>'
 f'\n<h2>Le City Pass, pour plusieurs musées</h2><p>Le Colmar City Pass (35{N}€, 30{N}€ pour les 9-17 ans, gratuit pour les moins de 8 ans) est valable 7 jours{N}: il donne accès aux cinq musées partenaires (dont Unterlinden, le musée du Jouet, Bartholdi et le musée d’Histoire naturelle) et à l’église des Dominicains, plus une promenade en barque. Avec Unterlinden (14{N}€), le musée du Jouet (6,50{N}€) et le musée d’Histoire naturelle (6{N}€), un adulte dépense déjà 26,50{N}€{N}: le pass devient intéressant si vous ajoutez la barque ou un quatrième musée.</p>'
 f'<p>Plan d’une journée pluvieuse{N}: Unterlinden le matin (sauf le mardi), déjeuner dans la vieille ville, le musée Bartholdi ou le musée du Jouet l’après-midi, puis la Petite Venise illuminée à la tombée de la nuit. Il pleut aussi à Strasbourg{N}? Voir <a href="../que-faire-a-strasbourg-quand-il-pleut/">que faire à Strasbourg quand il pleut</a>.</p>'
 f'<p class="maj">Horaires et tarifs relevés le 13{N}décembre 2026 sur le site du musée Unterlinden et sur le site du City Pass de l’office de tourisme de Colmar{N}; ils peuvent changer, vérifiez avant de partir.</p>')
    return (
 '<p>Colmar works very well in the rain: the old town is small and its museums are a few minutes’ walk apart. The catch is the closing days: the Unterlinden Museum closes on Tuesdays, the Bartholdi Museum on Mondays, and in winter several places take a break. Here are the opening hours and the best choices for each day.</p>'
 '\n<h2>Indoor visits</h2><ul>'
 '<li><strong>The Unterlinden Museum</strong>, Place Unterlinden: the famous Isenheim Altarpiece, in a former convent. Open 9 am to 6 pm (last entry 5.30 pm), <strong>closed on Tuesdays</strong>. €14, €9 for ages 12-17 and students under 30, free under 12 (audio guide €3). Allow two hours.</li>'
 '<li><strong>The Toy Museum</strong>, 40 Rue Vauban: antique toys and model trains on three floors, ideal with children. In December and during French school holidays, open daily 10 am to 6 pm; the rest of the winter 10 am to 5 pm, closed on Tuesdays. €6.50, €5 for ages 8-18, free under 8.</li>'
 '<li><strong>The Bartholdi Museum</strong>, 30 Rue des Marchands: the birthplace of the sculptor of the Statue of Liberty. Tuesday to Sunday, 10 am-12 noon and 2-6 pm, <strong>closed on Mondays</strong>, and closed for its annual break from 1 January to 5 February. €5, free under 18.</li>'
 '<li><strong>The Natural History and Ethnography Museum</strong>, 11 Rue Turenne, near Little Venice. Closed on Mondays. During French school holidays, 10 am-1 pm and 2-6 pm; in term time, 9 am-12 noon and 2-5 pm on weekdays, 10 am-12 noon and 2-6 pm at weekends. €6, €4.50 reduced (ages 7-18 among others).</li>'
 '<li><strong>The Dominican Church</strong>, Place des Dominicains: Martin Schongauer’s Madonna of the Rose Bower (1473). Open until 30 December, then closed until 5 March. €2.</li>'
 '<li><strong>The Koïfhus</strong>, the old customs house: during the <a href="../colmar-christmas-market-hours/">Christmas markets</a> (until 29 December in 2026), it is the town’s only covered market, with craftspeople.</li></ul>'
 '\n<h2>Which museum on which day?</h2>'
 '<table class="tbl"><thead><tr><th>Day</th><th>Open</th><th>Closed</th></tr></thead><tbody>'
 '<tr><td>Monday</td><td>Unterlinden, Toy Museum</td><td>Bartholdi, Natural History</td></tr>'
 '<tr><td>Tuesday</td><td>Bartholdi (except January), Natural History, Toy Museum in December and school holidays</td><td>Unterlinden; Toy Museum outside December and holidays</td></tr>'
 '<tr><td>Wednesday to Sunday</td><td>All (Bartholdi closed 1 January to 5 February)</td><td>—</td></tr></tbody></table>'
 '\n<h2>Over the holidays</h2><p>On 24 and 31 December, the Unterlinden Museum opens 9 am to 4 pm and the Bartholdi Museum closes at 4 pm. On 25 December and 1 January, the Unterlinden, Toy and Natural History museums are closed; the Bartholdi Museum is closed on the 25th and on its break from 1 January. The Christmas markets do open on the 25th (see <a href="../strasbourg-colmar-christmas-day/">what is open from 24 December to 1 January</a>).</p>'
 '\n<h2>The City Pass, for several museums</h2><p>The Colmar City Pass (€35, €30 for ages 9-17, free under 8) is valid for 7 days: it covers the five partner museums (including Unterlinden, the Toy Museum, Bartholdi and Natural History) and the Dominican Church, plus a boat trip. Unterlinden (€14), the Toy Museum (€6.50) and Natural History (€6) already add up to €26.50 for an adult: the pass pays off if you add the boat trip or a fourth museum.</p>'
 '<p>A rainy-day plan: Unterlinden in the morning (not on Tuesdays), lunch in the old town, the Bartholdi or Toy Museum in the afternoon, then Little Venice lit up at nightfall. Raining in Strasbourg too? See <a href="../strasbourg-rainy-day/">things to do in Strasbourg when it rains</a>.</p>'
 '<p class="maj">Opening hours and prices checked on 13 December 2026 on the Unterlinden Museum website and the Colmar tourist office City Pass website; they may change, check before you go.</p>')
P=dict(photo='colmar', og='colmar', date='2026-12-13',
 acts=[({'fr':'alsace/colmar','en':'alsace/colmar'},0)],
 fr=dict(path='idees/que-faire-a-colmar-quand-il-pleut', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='Colmar quand il pleut',
  title='Que faire à Colmar quand il pleut : musées, horaires',
  desc='Colmar sous la pluie : Unterlinden (14 €, fermé le mardi), musée du Jouet, musée Bartholdi (fermé le lundi), jours de fermeture et City Pass.',
  h1='Que faire à Colmar quand il pleut',
  lead='Le retable d’Issenheim, les trains miniatures du musée du Jouet, la maison de Bartholdi : à Colmar, les musées sont à deux pas les uns des autres. Il suffit de connaître leurs jours de fermeture.',
  body=body('fr'), book_lead='À réserver pour une journée pluvieuse à Colmar.',
  faq=[('Que faire à Colmar quand il pleut'+N+'?','Visiter le musée Unterlinden et le retable d’Issenheim (fermé le mardi), le musée du Jouet, le musée Bartholdi (fermé le lundi) ou le musée d’Histoire naturelle. Pendant les marchés de Noël, le Koïfhus est un marché couvert.'),
       ('Quels musées de Colmar sont ouverts le mardi'+N+'?','Le musée Bartholdi (sauf pendant sa fermeture du 1er janvier au 5 février), le musée d’Histoire naturelle et, en décembre et pendant les vacances scolaires, le musée du Jouet. Le musée Unterlinden est fermé le mardi.'),
       ('Combien coûte le musée Unterlinden'+N+'?','14 €, 9 € pour les 12-17 ans et les étudiants de moins de 30 ans, gratuit pour les moins de 12 ans. L’audioguide coûte 3 €.'),
       ('Les musées de Colmar sont-ils ouverts le 25 décembre'+N+'?','Non : les musées Unterlinden, du Jouet, Bartholdi et d’Histoire naturelle sont fermés le 25 décembre. Les marchés de Noël, eux, sont ouverts.'),
       ('Le Colmar City Pass vaut-il le coup'+N+'?','Il coûte 35 € (7 jours) et couvre cinq musées, l’église des Dominicains et une promenade en barque. Il devient rentable à partir de trois musées et la barque, ou de quatre musées.')],
  cards_t='Nos guides de Colmar et de l’Alsace', cards=[dict(href='alsace/colmar/',photo='colmar',name='Colmar',txt='La Petite Venise et les marchés de Noël.'),dict(href='idees/marches-de-noel-colmar-horaires/',photo='colmar',name='Marchés de Noël de Colmar',txt='Horaires 2026 par marché.'),dict(href='alsace/haut-koenigsbourg/',photo='haut-koenigsbourg',name='Haut-Kœnigsbourg',txt='Un château fort décoré pour Noël.')]),
 en=dict(path='ideas/colmar-rainy-day', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Colmar on a rainy day',
  title='Things to Do in Colmar When It Rains: Museums',
  desc='Colmar in the rain: Unterlinden (€14, closed Tuesdays), Toy Museum, Bartholdi Museum (closed Mondays), closing days and the City Pass.',
  h1='Things to do in Colmar when it rains',
  lead='The Isenheim Altarpiece, the model trains of the Toy Museum, Bartholdi’s house: in Colmar, the museums are a stone’s throw apart. You just need to know their closing days.',
  body=body('en'), book_lead='To book for a rainy day in Colmar.',
  faq=[('What to do in Colmar when it rains?','Visit the Unterlinden Museum and the Isenheim Altarpiece (closed Tuesdays), the Toy Museum, the Bartholdi Museum (closed Mondays) or the Natural History Museum. During the Christmas markets, the Koïfhus is a covered market.'),
       ('Which Colmar museums are open on Tuesdays?','The Bartholdi Museum (except during its closure from 1 January to 5 February), the Natural History Museum and, in December and French school holidays, the Toy Museum. The Unterlinden Museum is closed on Tuesdays.'),
       ('How much is the Unterlinden Museum?','€14, €9 for ages 12-17 and students under 30, free under 12. The audio guide costs €3.'),
       ('Are Colmar museums open on Christmas Day?','No: the Unterlinden, Toy, Bartholdi and Natural History museums are closed on 25 December. The Christmas markets are open.'),
       ('Is the Colmar City Pass worth it?','It costs €35 (7 days) and covers five museums, the Dominican Church and a boat trip. It pays off from three museums plus the boat trip, or four museums.')],
  cards_t='Our Colmar and Alsace guides', cards=[dict(href='alsace/colmar/',photo='colmar',name='Colmar',txt='Little Venice and the Christmas markets.'),dict(href='ideas/colmar-christmas-market-hours/',photo='colmar',name='Colmar Christmas markets',txt='2026 opening hours by market.'),dict(href='alsace/haut-koenigsbourg/',photo='haut-koenigsbourg',name='Haut-Kœnigsbourg',txt='A castle decorated for Christmas.')]))
for l in ('fr','en'):
    assert len(P[l]['title'])<=58,(l,len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,len(P[l]['desc']))
for l in ('fr','en'): print(build(P,l))
