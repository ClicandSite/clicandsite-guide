# « Que faire à Nice le dimanche » et « Que faire à Cannes le dimanche » FR+EN (07/12/2026, passage de 19 h 47) — objectif « sur place ».
# Sources : explorenicecotedazur.com et cotedazurfrance.fr (marché aux fleurs du cours Saleya : mardi-dimanche, fermé le lundi, fiches 2026 ;
# heure de fin du dimanche non publiée → non écrite) ; cotedazurfrance.fr fiche Planaria màj 5/11/2026 (19,50 €/12 €, quai Saint-Pierre,
# horaires d'hiver non publiés → « appelez », 04 92 98 71 38). Repris des pages du guide (relevés nov.-déc. 2026, déjà vérifiés) :
# musée Matisse (tous les jours sauf mardi, 10-17 h nov.-mars, 12 €, fermé 1/01, 25/12), Chagall (sauf mardi, 10-13 h / 14 h 30-17 h, 10 €/12 €,
# gratuit 1er dimanche), colline du Château (~8 h 30-18 h oct.-mars), palais Lascaris (5 €, fermé mardi), village de Noël de Nice (jardin Albert-Ier
# et place Masséna, accès libre, jusqu'au 3/01/2027), Musée océanographique (fermé seulement le 25/12) ; Cannes : marché Forville (week-end 7 h-13 h 30,
# brocante le lundi), musée des Explorations du Monde (oct.-mars 10-13 h / 14-17 h sauf lundi, 6,50 €, gratuit < 18 ans et 1er dimanche nov.-mars),
# village de Noël (jusqu'au 3/01/2027, dim.-jeu. 11-21 h, patinoire 5 €), Riviera Lines (pas de traversée le dimanche du 1/11 au 1/04),
# tour-monastère de Lérins (le dimanche l'après-midi seulement), musée Bonnard (mar.-dim. 10-18 h, 8 €/5 €).
import sys; sys.path.insert(0,'/tmp/g')
from winter_gen import build
N=' '
def nice(l):
    if l=='fr':
        C='../../cote-d-azur/'
        return (
 f'<p>À Nice, le dimanche est un bon jour de visite{N}: le marché aux fleurs du cours Saleya, les musées Matisse et Chagall et la colline du Château sont ouverts. Le jour à éviter pour les musées, c’est le mardi. Voici une journée complète, avec les horaires d’hiver.</p>'
 f'\n<h2>Le programme d’un dimanche à Nice</h2><ul>'
 f'<li><strong>Le matin, le marché aux fleurs du <a href="{C}cours-saleya/">cours Saleya</a></strong>, dans le <a href="{C}vieux-nice/">Vieux-Nice</a>{N}: fleurs, fruits et légumes du mardi au dimanche, le matin. Venez avant midi{N}: les étals se replient en début d’après-midi. Le lundi, il laisse la place à la brocante.</li>'
 f'<li><strong>La <a href="{C}colline-du-chateau/">colline du Château</a></strong>, juste au-dessus{N}: le parc ouvre vers 8{N}h{N}30 et ferme vers 18{N}h d’octobre à mars. Gratuit, avec la plus belle vue sur la baie des Anges.</li>'
 f'<li><strong>L’après-midi, Cimiez et ses deux musées</strong>{N}: le <a href="{C}musee-chagall/">musée Chagall</a> (10{N}h-13{N}h et 14{N}h{N}30-17{N}h en hiver, 10{N}€, 12{N}€ pendant les expositions, <strong>gratuit le premier dimanche du mois</strong>) et le <a href="{C}musee-matisse/">musée Matisse</a> (10{N}h-17{N}h de novembre à mars, 12{N}€), à vingt minutes à pied l’un de l’autre.</li>'
 f'<li><strong>En fin de journée, le village de Noël</strong>, au jardin Albert-Ier et sur la <a href="{C}place-massena/">place Masséna</a>, en accès libre jusqu’au 3{N}janvier 2027, puis la <a href="{C}promenade-des-anglais/">promenade des Anglais</a> au coucher du soleil.</li></ul>'
 f'\n<h2>Bon à savoir</h2><ul>'
 f'<li><strong>Le mardi</strong>, les musées Chagall et Matisse et le palais Lascaris (5{N}€, dans le Vieux-Nice) sont fermés{N}: gardez ce jour pour Monaco, dont le Musée océanographique est ouvert tous les jours sauf le 25{N}décembre. Voir <a href="../nice-monaco-train-bus/">comment aller de Nice à Monaco en train ou en bus</a>.</li>'
 f'<li><strong>Le lundi</strong>, le cours Saleya devient une grande brocante (de 7{N}h à 18{N}h){N}: un bon plan pour chiner, pas pour les fleurs.</li>'
 f'<li><strong>Les 25{N}décembre et 1er{N}janvier</strong>, les musées Chagall et Matisse sont fermés{N}: voir <a href="../cote-d-azur-25-decembre-1er-janvier/">ce qui est ouvert à Nice, Cannes et Monaco pendant les fêtes</a>.</li>'
 f'<li><strong>S’il pleut</strong>, voir <a href="../que-faire-a-nice-quand-il-pleut/">que faire à Nice quand il pleut</a>.</li></ul>'
 f'<p class="maj">Horaires relevés en novembre et décembre 2026 auprès de l’office de tourisme Nice Côte d’Azur, de Côte d’Azur France et des sites de chaque lieu{N}; ils peuvent changer, vérifiez avant de partir.</p>')
    C='../../french-riviera/'
    return (
 '<p>In Nice, Sunday is a good sightseeing day: the Cours Saleya flower market, the Matisse and Chagall museums and Castle Hill are all open. The day to avoid for museums is Tuesday. Here is a full day, with winter opening hours.</p>'
 '\n<h2>A Sunday in Nice</h2><ul>'
 f'<li><strong>In the morning, the <a href="{C}cours-saleya/">Cours Saleya</a> flower market</strong>, in <a href="{C}vieux-nice/">Old Nice</a>: flowers, fruit and vegetables from Tuesday to Sunday, in the morning. Come before noon: the stalls pack up in the early afternoon. On Mondays it makes way for the flea market.</li>'
 f'<li><strong><a href="{C}colline-du-chateau/">Castle Hill</a></strong>, right above: the park opens at about 8.30 am and closes at about 6 pm from October to March. Free, with the best view over the Baie des Anges.</li>'
 f'<li><strong>In the afternoon, Cimiez and its two museums</strong>: the <a href="{C}musee-chagall/">Chagall Museum</a> (10 am-1 pm and 2.30-5 pm in winter, €10, €12 during exhibitions, <strong>free on the first Sunday of the month</strong>) and the <a href="{C}musee-matisse/">Matisse Museum</a> (10 am-5 pm from November to March, €12), twenty minutes’ walk apart.</li>'
 f'<li><strong>At the end of the day, the Christmas village</strong> in the Jardin Albert-Ier and on <a href="{C}place-massena/">Place Masséna</a>, free to enter until 3 January 2027, then the <a href="{C}promenade-des-anglais/">Promenade des Anglais</a> at sunset.</li></ul>'
 '\n<h2>Good to know</h2><ul>'
 '<li><strong>On Tuesdays</strong>, the Chagall and Matisse museums and the Palais Lascaris (€5, in Old Nice) are closed: keep that day for Monaco, whose Oceanographic Museum is open every day except 25 December. See <a href="../nice-to-monaco-train-bus/">how to get from Nice to Monaco by train or bus</a>.</li>'
 '<li><strong>On Mondays</strong>, the Cours Saleya becomes a big flea market (7 am to 6 pm): good for browsing antiques, not for flowers.</li>'
 '<li><strong>On 25 December and 1 January</strong>, the Chagall and Matisse museums are closed: see <a href="../french-riviera-christmas-day-new-years-day/">what is open in Nice, Cannes and Monaco over the holidays</a>.</li>'
 '<li><strong>If it rains</strong>, see <a href="../nice-rainy-day/">things to do in Nice when it rains</a>.</li></ul>'
 '<p class="maj">Opening hours checked in November and December 2026 with the Nice Côte d’Azur tourist office, Côte d’Azur France and the website of each place; they may change, check before you go.</p>')
def cannes(l):
    if l=='fr':
        C='../../cote-d-azur/'
        return (
 f'<p>À Cannes, le dimanche, le marché Forville, le musée du Suquet et le village de Noël sont ouverts. Le piège, en hiver, c’est le bateau{N}: <strong>Riviera Lines ne va pas à l’île Sainte-Marguerite le dimanche</strong> du 1er{N}novembre au 1er{N}avril. Voici comment organiser la journée.</p>'
 f'\n<h2>Le programme d’un dimanche à Cannes</h2><ul>'
 f'<li><strong>Le matin, le <a href="{C}marche-forville/">marché Forville</a></strong>, la halle couverte au pied du Suquet{N}: le samedi et le dimanche, de 7{N}h à 13{N}h{N}30. Le lundi, c’est jour de brocante.</li>'
 f'<li><strong>Le <a href="{C}le-suquet/">Suquet</a> et le musée des Explorations du Monde</strong>, au sommet de la vieille ville{N}: d’octobre à mars, ouvert de 10{N}h à 13{N}h et de 14{N}h à 17{N}h, sauf le lundi. 6,50{N}€, gratuit pour les moins de 18{N}ans et pour tous le premier dimanche du mois, de novembre à mars (prochain{N}: le dimanche 3{N}janvier 2027). Depuis la tour, la vue file sur la baie et les îles.</li>'
 f'<li><strong>Le village de Noël et sa patinoire</strong>, allées de la Liberté et cours Félix-Faure, jusqu’au 3{N}janvier 2027{N}: le dimanche de 11{N}h à 21{N}h. Patinoire 5{N}€.</li>'
 f'<li><strong>L’après-midi, la <a href="{C}la-croisette/">Croisette</a></strong> à pied, ou le musée Bonnard, au Cannet, à dix minutes en bus{N}: du mardi au dimanche, de 10{N}h à 18{N}h, 8{N}€ (5{N}€ en tarif réduit).</li></ul>'
 f'\n<h2>Et les îles de Lérins le dimanche{N}?</h2><p>Pour l’île Sainte-Marguerite, la compagnie Riviera Lines ne navigue pas le dimanche du 1er{N}novembre au 1er{N}avril. Pour l’île Saint-Honorat, la compagnie de l’abbaye, Planaria, assure des navettes toute l’année depuis le bout du quai Saint-Pierre (19,50{N}€ l’adulte, 12{N}€ l’enfant){N}; ses horaires d’hiver ne sont pas publiés en ligne, appelez la veille au 04{N}92{N}98{N}71{N}38. Sur place, la tour-monastère de l’abbaye ne se visite le dimanche que l’après-midi. Tout savoir sur <a href="{C}iles-de-lerins/">les îles de Lérins</a>.</p>'
 f'\n<h2>Bon à savoir</h2><ul>'
 f'<li><strong>Le lundi</strong>, le musée des Explorations du Monde, le musée Bonnard et le musée Picasso d’Antibes sont fermés, et Forville devient une brocante.</li>'
 f'<li><strong>Les 25{N}décembre et 1er{N}janvier</strong>, voir <a href="../cote-d-azur-25-decembre-1er-janvier/">ce qui est ouvert à Cannes, Nice et Monaco pendant les fêtes</a>.</li>'
 f'<li><strong>Envie de bouger{N}?</strong> Antibes est à une dizaine de minutes en train{N}: voir <a href="../que-faire-a-antibes-le-dimanche/">que faire à Antibes le dimanche</a>. S’il pleut, voir <a href="../que-faire-a-cannes-quand-il-pleut/">que faire à Cannes quand il pleut</a>.</li></ul>'
 f'<p class="maj">Horaires relevés en novembre et décembre 2026 auprès de la Ville et de l’office de tourisme de Cannes, de Côte d’Azur France et des sites de chaque lieu{N}; ils peuvent changer, vérifiez avant de partir.</p>')
    C='../../french-riviera/'
    return (
 '<p>In Cannes on a Sunday, the Forville market, the Suquet museum and the Christmas village are open. The winter trap is the boat: <strong>Riviera Lines does not sail to Sainte-Marguerite island on Sundays</strong> from 1 November to 1 April. Here is how to plan the day.</p>'
 '\n<h2>A Sunday in Cannes</h2><ul>'
 f'<li><strong>In the morning, the <a href="{C}marche-forville/">Forville market</a></strong>, the covered hall below the Suquet: on Saturdays and Sundays, 7 am to 1.30 pm. Monday is flea-market day.</li>'
 f'<li><strong><a href="{C}le-suquet/">Le Suquet</a> and the Musée des Explorations du Monde</strong>, at the top of the old town: from October to March, open 10 am-1 pm and 2-5 pm, closed on Mondays. €6.50, free for under-18s and for everyone on the first Sunday of the month from November to March (next one: Sunday 3 January 2027). From the tower, the view sweeps over the bay and the islands.</li>'
 '<li><strong>The Christmas village and its ice rink</strong>, on Allées de la Liberté and Cours Félix-Faure, until 3 January 2027: on Sundays from 11 am to 9 pm. Ice rink €5.</li>'
 f'<li><strong>In the afternoon, the <a href="{C}la-croisette/">Croisette</a></strong> on foot, or the Bonnard Museum in Le Cannet, ten minutes away by bus: Tuesday to Sunday, 10 am to 6 pm, €8 (€5 reduced).</li></ul>'
 f'\n<h2>What about the Lérins islands on a Sunday?</h2><p>For Sainte-Marguerite island, Riviera Lines does not sail on Sundays from 1 November to 1 April. For Saint-Honorat island, the abbey’s boat company, Planaria, runs shuttles all year from the end of Quai Saint-Pierre (€19.50 adults, €12 children); its winter times are not published online, so call the day before on +33 4 92 98 71 38. On the island, the abbey’s fortified tower can only be visited in the afternoon on Sundays. Everything about <a href="{C}lerins-islands/">the Lérins islands</a>.</p>'
 '\n<h2>Good to know</h2><ul>'
 '<li><strong>On Mondays</strong>, the Musée des Explorations du Monde, the Bonnard Museum and the Picasso Museum in Antibes are closed, and Forville becomes a flea market.</li>'
 '<li><strong>On 25 December and 1 January</strong>, see <a href="../french-riviera-christmas-day-new-years-day/">what is open in Cannes, Nice and Monaco over the holidays</a>.</li>'
 '<li><strong>Fancy a change?</strong> Antibes is about ten minutes away by train: see <a href="../antibes-on-a-sunday/">things to do in Antibes on a Sunday</a>. If it rains, see <a href="../cannes-rainy-day/">things to do in Cannes when it rains</a>.</li></ul>'
 '<p class="maj">Opening hours checked in November and December 2026 with the City and tourist office of Cannes, Côte d’Azur France and the website of each place; they may change, check before you go.</p>')
PN=dict(photo='cours-saleya', og='cours-saleya', date='2026-12-07',
 acts=[({'fr':'cote-d-azur/vieux-nice','en':'french-riviera/vieux-nice'},0),({'fr':'cote-d-azur/vieux-nice','en':'french-riviera/vieux-nice'},1),({'fr':'cote-d-azur/nice','en':'french-riviera/nice'},0)],
 fr=dict(path='idees/que-faire-a-nice-le-dimanche', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='Nice le dimanche',
  title='Que faire à Nice le dimanche : marché, Matisse, Chagall',
  desc='Nice le dimanche : marché aux fleurs du cours Saleya le matin, colline du Château, musées Chagall et Matisse ouverts, village de Noël. Fermés le mardi.',
  h1='Que faire à Nice le dimanche',
  lead='Le marché aux fleurs le matin, la colline du Château, les musées de Cimiez l’après-midi : à Nice, tout est ouvert le dimanche. C’est le mardi que les musées ferment.',
  body=nice('fr'), book_lead='Quelques visites à réserver à Nice.',
  faq=[('Le marché du cours Saleya est-il ouvert le dimanche'+N+'?','Oui : le marché aux fleurs et aux produits frais se tient du mardi au dimanche, le matin. Le lundi, il est remplacé par une brocante.'),
       ('Les musées de Nice sont-ils ouverts le dimanche'+N+'?','Oui : les musées Chagall et Matisse ouvrent le dimanche et ferment le mardi. Le musée Chagall est gratuit le premier dimanche du mois.'),
       ('Que faire à Nice un dimanche soir'+N+'?','Jusqu’au 3 janvier 2027, le village de Noël du jardin Albert-Ier et de la place Masséna, en accès libre, puis une promenade sur la promenade des Anglais.'),
       ('Que faire à Nice le mardi'+N+'?','Les musées Chagall et Matisse et le palais Lascaris sont fermés : c’est le bon jour pour Monaco, à environ 25 minutes en train.')],
  cards_t='Nos guides de Nice', cards=[dict(href='cote-d-azur/cours-saleya/',photo='cours-saleya',name='Le cours Saleya',txt='Le marché aux fleurs.'),dict(href='cote-d-azur/musee-chagall/',photo='musee-chagall',name='Musée Chagall',txt='Gratuit le 1er dimanche.'),dict(href='cote-d-azur/colline-du-chateau/',photo='colline-du-chateau',name='La colline du Château',txt='La vue sur la baie.')]),
 en=dict(path='ideas/nice-on-a-sunday', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Nice on a Sunday',
  title='Things to Do in Nice on a Sunday: Market and Museums',
  desc='Nice on a Sunday: Cours Saleya flower market in the morning, Castle Hill, Chagall and Matisse museums open, Christmas village. Museums close on Tuesdays.',
  h1='Things to do in Nice on a Sunday',
  lead='The flower market in the morning, Castle Hill, the Cimiez museums in the afternoon: in Nice, everything is open on Sundays. Museums close on Tuesdays.',
  body=nice('en'), book_lead='A few tours to book in Nice.',
  faq=[('Is the Cours Saleya market open on Sundays?','Yes: the flower and fresh produce market runs from Tuesday to Sunday, in the morning. On Mondays it is replaced by a flea market.'),
       ('Are museums in Nice open on Sundays?','Yes: the Chagall and Matisse museums open on Sundays and close on Tuesdays. The Chagall Museum is free on the first Sunday of the month.'),
       ('What to do in Nice on a Sunday evening?','Until 3 January 2027, the Christmas village in the Jardin Albert-Ier and on Place Masséna, free to enter, then a stroll along the Promenade des Anglais.'),
       ('What to do in Nice on a Tuesday?','The Chagall and Matisse museums and the Palais Lascaris are closed: it is the right day for Monaco, about 25 minutes away by train.')],
  cards_t='Our Nice guides', cards=[dict(href='french-riviera/cours-saleya/',photo='cours-saleya',name='Cours Saleya',txt='The flower market.'),dict(href='french-riviera/musee-chagall/',photo='musee-chagall',name='Chagall Museum',txt='Free on the first Sunday.'),dict(href='french-riviera/colline-du-chateau/',photo='colline-du-chateau',name='Castle Hill',txt='The view over the bay.')]))
PC=dict(photo='le-suquet', og='le-suquet', date='2026-12-07',
 acts=[({'fr':'cote-d-azur/le-suquet','en':'french-riviera/le-suquet'},0),({'fr':'cote-d-azur/cannes','en':'french-riviera/cannes'},0)],
 fr=dict(path='idees/que-faire-a-cannes-le-dimanche', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='Cannes le dimanche',
  title='Que faire à Cannes le dimanche : Forville, Suquet, îles',
  desc='Cannes le dimanche : marché Forville jusqu’à 13 h 30, musée du Suquet (6,50 €), village de Noël. En hiver, pas de bateau Riviera Lines pour Sainte-Marguerite.',
  h1='Que faire à Cannes le dimanche',
  lead='Le marché Forville le matin, le Suquet et son musée, le village de Noël : ce qui est ouvert à Cannes le dimanche, et ce qu’il faut savoir sur les bateaux pour les îles en hiver.',
  body=cannes('fr'), book_lead='Quelques visites à réserver à Cannes.',
  faq=[('Le marché Forville est-il ouvert le dimanche'+N+'?','Oui : le samedi et le dimanche, de 7 h à 13 h 30. Le lundi, la halle accueille une brocante.'),
       ('Peut-on aller aux îles de Lérins le dimanche en hiver'+N+'?','Pas avec Riviera Lines, qui ne va pas à Sainte-Marguerite le dimanche du 1er novembre au 1er avril. Planaria dessert Saint-Honorat toute l’année : appelez la veille pour les horaires d’hiver (04 92 98 71 38).'),
       ('Le musée du Suquet est-il ouvert le dimanche'+N+'?','Oui : le musée des Explorations du Monde ouvre le dimanche de 10 h à 13 h et de 14 h à 17 h d’octobre à mars. Il est gratuit le premier dimanche du mois de novembre à mars, et fermé le lundi.'),
       ('Quels sont les horaires du village de Noël de Cannes le dimanche'+N+'?','De 11 h à 21 h, jusqu’au 3 janvier 2027 (22 h le vendredi et le samedi).')],
  cards_t='Nos guides de Cannes', cards=[dict(href='cote-d-azur/marche-forville/',photo='marche-forville',name='Le marché Forville',txt='Ouvert le dimanche matin.'),dict(href='cote-d-azur/le-suquet/',photo='le-suquet',name='Le Suquet',txt='La vieille ville et son musée.'),dict(href='cote-d-azur/iles-de-lerins/',photo='cannes',name='Les îles de Lérins',txt='Bateaux et horaires.')]),
 en=dict(path='ideas/cannes-on-a-sunday', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Cannes on a Sunday',
  title='Things to Do in Cannes on a Sunday: Market, Suquet',
  desc='Cannes on a Sunday: Forville market until 1.30 pm, Suquet museum (€6.50), Christmas village. In winter, no Riviera Lines boat to Sainte-Marguerite.',
  h1='Things to do in Cannes on a Sunday',
  lead='The Forville market in the morning, the Suquet and its museum, the Christmas village: what is open in Cannes on a Sunday, and what to know about island boats in winter.',
  body=cannes('en'), book_lead='A few tours to book in Cannes.',
  faq=[('Is the Forville market open on Sundays?','Yes: on Saturdays and Sundays, 7 am to 1.30 pm. On Mondays the hall hosts a flea market.'),
       ('Can you visit the Lérins islands on a Sunday in winter?','Not with Riviera Lines, which does not sail to Sainte-Marguerite on Sundays from 1 November to 1 April. Planaria serves Saint-Honorat all year: call the day before for winter times (+33 4 92 98 71 38).'),
       ('Is the Suquet museum open on Sundays?','Yes: the Musée des Explorations du Monde opens on Sundays 10 am-1 pm and 2-5 pm from October to March. It is free on the first Sunday of the month from November to March, and closed on Mondays.'),
       ('What are the Cannes Christmas village hours on Sundays?','11 am to 9 pm, until 3 January 2027 (10 pm on Fridays and Saturdays).')],
  cards_t='Our Cannes guides', cards=[dict(href='french-riviera/marche-forville/',photo='marche-forville',name='Forville market',txt='Open on Sunday mornings.'),dict(href='french-riviera/le-suquet/',photo='le-suquet',name='Le Suquet',txt='The old town and its museum.'),dict(href='french-riviera/lerins-islands/',photo='cannes',name='The Lérins islands',txt='Boats and times.')]))
for P in (PN,PC):
    for l in ('fr','en'):
        assert len(P[l]['title'])<=58,(l,P[l]['title'],len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,P[l]['desc'],len(P[l]['desc']))
for P in (PN,PC):
    for l in ('fr','en'): print(build(P,l))
