# 17/12/2026 13 h 47 : NOUVELLE PAGE « Musées en nocturne à Paris » FR+EN (requêtes GSC : nocturne orsay, nocturne orsay jeudi)
# + enrichissement : marchés de Noël ouverts après le 25 décembre, Louvre et Invalides (pas de nocturne gratuite le 1er janvier), Paris 25/12-1/01, ski Massif central.
# Sources relevées le 17/12/2026 :
#  - louvre.fr/visiter/horaires-tarifs (mer. et ven. 21 h ; 24 et 31/12 fermeture 17 h ; réservation obligatoire du 19/12 au 4/01 ; gratuit 1er vendredi après 18 h ; fermé 25/12 et 1/01)
#  - quaibranly.fr (jeu. 22 h, caisses 21 h, 14 € ; lundi ouvert pendant les vacances scolaires) ; toureiffel.paris (9 h 30-23 h, minuit du 18 au 21/12 ; 36,70 / 23,50 €)
#  - parisjetaime.com : Arts et Métiers (ven. 21 h, gratuit 18-21 h, 12 €), Hôtel de la Marine (ven. 21 h 30, 17 €), Marmottan (jeu. 21 h, 14 €), Monnaie (mer. 21 h, 12 €), Chasse (mer. 21 h 30, dernière entrée 21 h, 13 €), Grand Palais (ven. 22 h)
#  - listes croisées : expo.paris (11/12/2026), offi.fr (8/10/2026), culturezvous.com (16/07/2026), mesinfos.fr (22/08/2026). Écartés car contradictoires : Fondation Cartier, musée Maillol (travaux), Jacquemart-André, Atelier des Lumières.
#  - Orsay : 21 h 45, 12 € dès 18 h (page du guide + dorsay.museum, non officiel) ; aucun horaire publié pour les jeudis 24 et 31/12.
#  - marchés : le-guide-des-marches.com (8-11/12), bulletindescommunes.net (7 et 14/12), pixidia.com (7/12), paris.fr (Tuileries 11 h-23 h 45) + pages du guide
#  - ski : skiinfo.fr (Massif central, 19/12), titre France 3 Auvergne « manque de neige »
import sys; sys.path.insert(0,'/tmp/g')
import glob,re
src=open('/tmp/g/bretagne_marseille_1216a.py').read(); exec(src[:src.index('# ===== Saint-Malo =====')])
from winter_gen import build
from liens_util import add as liens
def stamp(r,p):
    s=rd(r,p); s=re.sub(r'Mis à jour le \d+ \w+ 2026','Mis à jour le 17 décembre 2026',s); s=re.sub(r'Updated \d+ \w+ 2026','Updated 17 December 2026',s); wr(r,p,s)
a='../../paris/'
bf=typo('<p>La nuit tombe avant 17 h en décembre et beaucoup de musées ferment à 18 h. Mais chaque soir ou presque, un grand musée de Paris reste ouvert jusqu’à 21 h ou 22 h, avec souvent moins de monde qu’en journée. <strong>Le jeudi est le meilleur soir</strong> : Orsay, le quai Branly et Marmottan ouvrent tous les trois.</p>'
'<h2 id="par-soir">Quel musée est ouvert ce soir ?</h2>'
+tbl(['Soir','Musée','Jusqu’à','Prix'],[
('Lundi','Musée du Luxembourg','22 h','pendant les expositions seulement'),
('Mardi','Jeu de Paume (photographie, Tuileries)','21 h','pendant les expositions seulement'),
('<strong>Mercredi</strong>',f'<a href="{a}louvre/">Louvre</a>','21 h','22 €, 32 € hors Espace économique européen'),
('Mercredi','Musée de la Chasse et de la Nature (Marais)','21 h 30, dernière entrée 21 h','13 €'),
('Mercredi','Monnaie de Paris','21 h','12 €'),
('<strong>Jeudi</strong>',f'<a href="{a}musee-d-orsay/">Musée d’Orsay</a>','21 h 45','12 € à partir de 18 h'),
('Jeudi','Musée du quai Branly','22 h, caisses jusqu’à 21 h','14 €'),
('Jeudi','Musée Marmottan Monet','21 h','14 €'),
('Jeudi','Palais de Tokyo (art contemporain)','minuit','selon l’exposition'),
('<strong>Vendredi</strong>',f'<a href="{a}louvre/">Louvre</a>','21 h','22 €, 32 € hors Espace économique européen'),
('Vendredi','Musée des Arts et Métiers','21 h','<strong>gratuit de 18 h à 21 h</strong>'),
('Vendredi','Hôtel de la Marine (place de la Concorde)','21 h 30','17 € les appartements'),
('Vendredi','Grand Palais','22 h','selon l’exposition')])
+'<p>D’autres musées n’ouvrent le soir qu’une ou deux fois par mois : le musée de Cluny les premier et troisième jeudis (21 h), le musée de la Marine le premier jeudi (22 h), '
f'<a href="{a}invalides/">les Invalides</a> le premier vendredi (22 h). Le vendredi, <a href="{a}musee-de-l-orangerie/">l’Orangerie</a> ouvre souvent jusqu’à 21 h pendant ses expositions.</p>'
'<h2 id="tous-les-soirs">Ouverts tard presque tous les soirs</h2>'
+li(f'<strong><a href="{a}tour-eiffel/">La tour Eiffel</a></strong> : de 9 h 30 à 23 h en décembre, et jusqu’à minuit du vendredi 18 au lundi 21 décembre 2026. Le 31, elle ferme à 21 h.',
f'<strong><a href="{a}arc-de-triomphe/">L’Arc de Triomphe</a></strong> : jusqu’à 22 h 30 d’octobre à mars, 16 €. De la terrasse, on voit la tour Eiffel scintiller et les Champs-Élysées illuminés.',
f'<strong><a href="{a}catacombes/">Les Catacombes</a></strong> : jusqu’à 20 h 30 du mardi au dimanche, sur réservation.',
f'<strong><a href="{a}croisiere-sur-la-seine/">Les croisières sur la Seine</a></strong> : des départs en soirée toute l’année, une heure environ pour la promenade commentée.')
+'<h2 id="gratuit">Les soirées gratuites</h2>'
+li('<strong>Chaque vendredi de 18 h à 21 h</strong> : le musée des Arts et Métiers (métro Arts et Métiers), avec le pendule de Foucault et l’avion de Clément Ader.',
'<strong>Le premier vendredi du mois après 18 h</strong> : le Louvre, sauf en juillet et août. <strong>Attention en janvier 2027</strong> : le premier vendredi tombe le 1er janvier, jour de fermeture. La prochaine soirée gratuite est donc le vendredi 5 février, sur réservation.')
+'<h2 id="fetes">Pendant les fêtes : les pièges de Noël 2026</h2>'
+li('<strong>Le Louvre</strong> est fermé les vendredis 25 décembre et 1er janvier, et il ferme dès 17 h les 24 et 31 décembre. Pour une soirée au musée, visez les mercredis 23 et 30 décembre. Du 19 décembre au 4 janvier, la réservation est obligatoire pour presque tous les visiteurs.',
'<strong>Orsay et le quai Branly</strong> : le 24 et le 31 décembre tombent un jeudi. Nous n’avons pas trouvé d’horaires de nocturne confirmés pour ces deux soirs : vérifiez sur le site du musée avant de partir.',
'<strong>Le quai Branly</strong> ouvre aussi le lundi pendant les vacances scolaires, alors qu’il est fermé ce jour-là le reste de l’année.')
+f'<p>Pour le reste du programme, voir <a href="../paris-25-decembre-1er-janvier/">ce qui est ouvert à Paris le 25 décembre et le 1er janvier</a>.</p>'
'<h2 id="soirees">Trois soirées toutes faites</h2>'
+li('<strong>Mercredi ou vendredi, autour du Louvre</strong> : entrez vers 18 h, quand les groupes repartent, et gardez la Joconde pour la dernière heure. À la sortie, la Pyramide éclairée et les Tuileries sont juste là.',
'<strong>Jeudi, côté Seine</strong> : Orsay dès 18 h au tarif de 12 €, puis une promenade sur les quais ou une croisière. Deux heures suffisent pour l’étage impressionniste.',
'<strong>Vendredi sans dépenser</strong> : les Arts et Métiers gratuits à 18 h, puis un dîner dans <a href="'+a+'le-marais/">le Marais</a>, à dix minutes à pied.')
+'<h2 id="conseils">Bon à savoir</h2>'
+li('La dernière entrée se fait 30 minutes à une heure avant la fermeture, et les salles se vident avant l’heure : au Louvre, une demi-heure avant.',
'Arriver vers 18 h ou 18 h 30 est le bon compromis : il reste deux à trois heures de visite.',
f'Pour la journée, voir <a href="../que-faire-a-paris-quand-il-pleut/">le bon musée selon le jour</a> et <a href="../que-faire-a-paris-le-dimanche/">que faire à Paris le dimanche</a>.')
+'<p class="maj">Horaires et prix relevés le 17 décembre 2026 sur les sites du Louvre, du quai Branly et de la tour Eiffel, auprès de l’office de tourisme de Paris et dans la presse culturelle ; ils peuvent changer, vérifiez avant de partir.</p>')
be=('<p>It gets dark before 5 pm in December, and many Paris museums close at 6 pm. But on almost every evening, at least one major museum stays open until 9 or 10 pm, often with fewer people than during the day. <strong>Thursday is the best evening</strong>: Orsay, Quai Branly and Marmottan are all open late.</p>'
'<h2 id="by-evening">Which museum is open tonight?</h2>'
+tbl(['Evening','Museum','Until','Price'],[
('Monday','Musée du Luxembourg','10 pm','during exhibitions only'),
('Tuesday','Jeu de Paume (photography, Tuileries)','9 pm','during exhibitions only'),
('<strong>Wednesday</strong>',f'<a href="{a}louvre/">Louvre</a>','9 pm','€22 for EEA residents, €32 for other visitors'),
('Wednesday','Museum of Hunting and Nature (Marais)','9.30 pm, last entry 9 pm','€13'),
('Wednesday','Monnaie de Paris (the Paris Mint)','9 pm','€12'),
('<strong>Thursday</strong>',f'<a href="{a}musee-d-orsay/">Musée d’Orsay</a>','9.45 pm','€12 from 6 pm'),
('Thursday','Musée du quai Branly','10 pm, ticket desk until 9 pm','€14'),
('Thursday','Musée Marmottan Monet','9 pm','€14'),
('Thursday','Palais de Tokyo (contemporary art)','midnight','depends on the exhibition'),
('<strong>Friday</strong>',f'<a href="{a}louvre/">Louvre</a>','9 pm','€22 for EEA residents, €32 for other visitors'),
('Friday','Musée des Arts et Métiers (science and inventions)','9 pm','<strong>free from 6 to 9 pm</strong>'),
('Friday','Hôtel de la Marine (Place de la Concorde)','9.30 pm','€17 for the apartments'),
('Friday','Grand Palais','10 pm','depends on the exhibition')])
+'<p>Other museums open late only once or twice a month: the Musée de Cluny on the first and third Thursdays (9 pm), the Maritime Museum on the first Thursday (10 pm) and '
f'<a href="{a}invalides/">Les Invalides</a> on the first Friday (10 pm). On Fridays, the <a href="{a}musee-de-l-orangerie/">Orangerie</a> often stays open until 9 pm during its exhibitions.</p>'
'<h2 id="every-evening">Open late almost every evening</h2>'
+li(f'<strong><a href="{a}eiffel-tower/">The Eiffel Tower</a></strong>: 9.30 am to 11 pm in December, and until midnight from Friday 18 to Monday 21 December 2026. On the 31st it closes at 9 pm.',
f'<strong><a href="{a}arc-de-triomphe/">The Arc de Triomphe</a></strong>: until 10.30 pm from October to March, €16. The terrace is the place to watch the Eiffel Tower sparkle above the Champs-Élysées lights.',
f'<strong><a href="{a}catacombs/">The Catacombs</a></strong>: until 8.30 pm from Tuesday to Sunday, booking required.',
f'<strong><a href="{a}seine-cruise/">Seine cruises</a></strong>: evening departures all year round, about an hour for the sightseeing cruise.')
+'<h2 id="free">Free evenings</h2>'
+li('<strong>Every Friday from 6 to 9 pm</strong>: the Musée des Arts et Métiers (metro Arts et Métiers), with Foucault’s pendulum and Clément Ader’s flying machine.',
'<strong>The first Friday of the month after 6 pm</strong>: the Louvre, except in July and August. <strong>Watch out in January 2027</strong>: the first Friday falls on 1 January, when the museum is closed. The next free evening is therefore Friday 5 February, with a booked slot.')
+'<h2 id="holidays">Over the holidays: what to watch for at Christmas 2026</h2>'
+li('<strong>The Louvre</strong> is closed on Friday 25 December and Friday 1 January, and closes at 5 pm on 24 and 31 December. For an evening visit, aim for Wednesday 23 or Wednesday 30 December. From 19 December to 4 January, booking is compulsory for almost all visitors.',
'<strong>Orsay and Quai Branly</strong>: 24 and 31 December both fall on a Thursday. We could not find confirmed late hours for those two evenings, so check the museum’s website before you go.',
'<strong>Quai Branly</strong> also opens on Mondays during the French school holidays, although it is closed on Mondays the rest of the year.')
+'<p>For everything else, see <a href="../paris-christmas-day-new-years-day/">what is open in Paris on Christmas Day and New Year’s Day</a>.</p>'
'<h2 id="evenings">Three ready-made evenings</h2>'
+li('<strong>Wednesday or Friday, around the Louvre</strong>: go in at about 6 pm, as the groups leave, and keep the Mona Lisa for the last hour. The lit-up Pyramid and the Tuileries are right outside.',
'<strong>Thursday, by the Seine</strong>: Orsay from 6 pm at the €12 rate, then a walk along the river or a cruise. Two hours is enough for the Impressionist floor.',
f'<strong>Friday on a budget</strong>: the free Arts et Métiers museum at 6 pm, then dinner in <a href="{a}le-marais/">the Marais</a>, ten minutes away on foot.')
+'<h2 id="tips">Good to know</h2>'
+li('Last entry is 30 minutes to an hour before closing, and the rooms are cleared early: half an hour before closing at the Louvre.',
'Arriving at 6 or 6.30 pm works best: you still have two to three hours inside.',
'For daytime plans, see <a href="../paris-rainy-day/">which museum to visit on which day</a> and <a href="../paris-on-a-sunday/">Paris on a Sunday</a>.')
+'<p class="maj">Hours and prices checked on 17 December 2026 on the Louvre, Quai Branly and Eiffel Tower websites, with the Paris tourist office and in the arts press; they may change, check before you go.</p>')
P=dict(photo='louvre',og='louvre',date='2026-12-17',
 acts=[({'fr':'paris/louvre','en':'paris/louvre'},0),({'fr':'paris/musee-d-orsay','en':'paris/musee-d-orsay'},0),({'fr':'paris/tour-eiffel','en':'paris/eiffel-tower'},0)],
 fr=dict(path='idees/musees-nocturnes-paris',home='Accueil',crumbs=[('Idées','idees/')],crumb_last='Musées en nocturne à Paris',
 title='Musées ouverts le soir à Paris : nocturnes par jour',
 desc='Louvre le mercredi et le vendredi, Orsay le jeudi jusqu’à 21 h 45, Arts et Métiers gratuit le vendredi soir : les nocturnes des musées de Paris, jour par jour.',
 h1='Musées ouverts le soir à Paris : les nocturnes, jour par jour',
 lead='Quel musée visiter ce soir à Paris ? Les nocturnes du lundi au vendredi, les soirées gratuites et les pièges des fêtes de fin d’année.',
 body=bf,book_lead='Des billets à réserver pour une soirée à Paris.',
 faq=[(typo(q),typo(x)) for q,x in [
 ('Quels musées sont ouverts le soir à Paris ?','Le Louvre le mercredi et le vendredi jusqu’à 21 h, le musée d’Orsay le jeudi jusqu’à 21 h 45, le quai Branly le jeudi jusqu’à 22 h, la Monnaie de Paris le mercredi jusqu’à 21 h, et les Arts et Métiers le vendredi jusqu’à 21 h.'),
 ('Quel soir le musée d’Orsay est-il en nocturne ?','Le jeudi, jusqu’à 21 h 45. Le billet coûte 12 € à partir de 18 h, contre 16 € en ligne en journée.'),
 ('Quel musée est gratuit le soir à Paris ?','Le musée des Arts et Métiers, chaque vendredi de 18 h à 21 h. Le Louvre est gratuit le premier vendredi du mois après 18 h, sauf en juillet et août ; en janvier 2027, ce vendredi tombe le 1er janvier, jour de fermeture.'),
 ('Le Louvre est-il ouvert le soir pendant les vacances de Noël 2026 ?','Oui, les mercredis 23 et 30 décembre jusqu’à 21 h. Il ferme à 17 h les 24 et 31 décembre et reste fermé le 25 décembre et le 1er janvier. La réservation est obligatoire pour presque tous du 19 décembre au 4 janvier.'),
 ('Que faire à Paris le lundi ou le mardi soir ?','Monter à la tour Eiffel ou sur l’Arc de Triomphe, ouverts tard tous les soirs en hiver sauf jours de fermeture. Le musée du Luxembourg (lundi) et le Jeu de Paume (mardi) ouvrent aussi le soir pendant leurs expositions.')]],
 cards_t='Nos guides pour une soirée à Paris',cards=[dict(href='paris/musee-d-orsay/',photo='musee-d-orsay',name='Musée d’Orsay',txt='La nocturne du jeudi à 12 €.'),dict(href='paris/arc-de-triomphe/',photo='arc-de-triomphe',name='Arc de Triomphe',txt='La terrasse jusqu’à 22 h 30.'),dict(href='paris/tour-eiffel/',photo='tour-eiffel',name='Tour Eiffel',txt='Billets, horaires et bons créneaux.')]),
 en=dict(path='ideas/paris-museums-open-late',home='Home',crumbs=[('Ideas','ideas/')],crumb_last='Paris museums open late',
 title='Paris Museums Open Late: Which One on Which Evening',
 desc='The Louvre on Wednesdays and Fridays, Orsay on Thursdays until 9.45 pm, a free museum on Friday evenings: late openings in Paris, day by day.',
 h1='Paris museums open late, evening by evening',
 lead='Which museum can you visit in Paris tonight? Late openings from Monday to Friday, free evenings, and what changes over the Christmas holidays.',
 body=be,book_lead='Tickets to book for an evening in Paris.',
 faq=[
 ('Which museums are open late in Paris?','The Louvre on Wednesdays and Fridays until 9 pm, the Musée d’Orsay on Thursdays until 9.45 pm, Quai Branly on Thursdays until 10 pm, the Monnaie de Paris on Wednesdays until 9 pm and Arts et Métiers on Fridays until 9 pm.'),
 ('Which evening is the Musée d’Orsay open late?','Thursday, until 9.45 pm. Tickets cost €12 from 6 pm, compared with €16 online during the day.'),
 ('Which Paris museum is free in the evening?','The Musée des Arts et Métiers, every Friday from 6 to 9 pm. The Louvre is free on the first Friday of the month after 6 pm, except in July and August; in January 2027 that Friday is 1 January, when it is closed.'),
 ('Is the Louvre open in the evening over Christmas 2026?','Yes, on Wednesday 23 and Wednesday 30 December until 9 pm. It closes at 5 pm on 24 and 31 December, and is closed on 25 December and 1 January. Booking is compulsory for almost everyone from 19 December to 4 January.'),
 ('What can I do in Paris on a Monday or Tuesday evening?','Go up the Eiffel Tower or the Arc de Triomphe, which stay open late every evening in winter except on closing days. The Musée du Luxembourg (Monday) and Jeu de Paume (Tuesday) also open late during their exhibitions.')],
 cards_t='Our guides for an evening in Paris',cards=[dict(href='paris/musee-d-orsay/',photo='musee-d-orsay',name='Musée d’Orsay',txt='Thursday late opening for €12.'),dict(href='paris/arc-de-triomphe/',photo='arc-de-triomphe',name='Arc de Triomphe',txt='The terrace until 10.30 pm.'),dict(href='paris/eiffel-tower/',photo='tour-eiffel',name='Eiffel Tower',txt='Tickets, hours and the best time slots.')]))
for l in ('fr','en'):
    assert len(P[l]['title'])<=58; assert len(P[l]['desc'])<=160,(l,len(P[l]['desc'])); print(build(P,l))
F,G='../../idees/musees-nocturnes-paris/','../../ideas/paris-museums-open-late/'
tf=typo('Envie d’un musée le soir ? Voir <a href="{u}">les musées ouverts en nocturne à Paris, jour par jour</a>.')
te='Fancy a museum in the evening? See <a href="{u}">which Paris museums open late, evening by evening</a>.'
liens({'fr':('idees/musees-nocturnes-paris','Musées le soir à Paris','Les nocturnes jour par jour, et les soirées gratuites.','louvre'),'en':('ideas/paris-museums-open-late','Paris museums open late','Late openings by evening, and the free ones.','louvre')},
 {'fr':[(p,F,tf) for p in ('paris/louvre','paris/musee-d-orsay','paris/invalides','paris/arc-de-triomphe')]+[(p,'../musees-nocturnes-paris/',tf) for p in ('idees/que-faire-a-paris-quand-il-pleut','idees/que-faire-a-paris-en-hiver')],
  'en':[(p,G,te) for p in ('paris/louvre','paris/musee-d-orsay','paris/invalides','paris/arc-de-triomphe')]+[(p,'../paris-museums-open-late/',te) for p in ('ideas/paris-rainy-day','ideas/things-to-do-in-paris-in-winter')]},'2026-12-17')
# ===== Louvre, Invalides =====
s=rd(FR,'paris/louvre'); s,k=re.subn(r'(le premier vendredi du mois après 18[ \xa0]h \(sauf juillet et août\))\.?',lambda m:m[1]+typo('. En janvier 2027, il tombe le 1er janvier, jour de fermeture : prochaine soirée gratuite le 5 février.</li><li><strong>Vacances de Noël 2026</strong> : fermeture à 17 h les 24 et 31 décembre ; réservation obligatoire pour presque tous du 19 décembre au 4 janvier.'),s); assert k==1; wr(FR,'paris/louvre',s)
s=rd(EN,'paris/louvre'); s,k=re.subn(r'(the first Friday of the month after 6pm \(except July and August\))\.?',r'\1. In January 2027 it falls on 1 January, when the museum is closed: the next free evening is 5 February.</li><li><strong>Christmas holidays 2026</strong>: closes at 5pm on 24 and 31 December; booking compulsory for almost everyone from 19 December to 4 January.',s); assert k==1; wr(EN,'paris/louvre',s)
rep(FR,'paris/invalides','une belle occasion de voir le Dôme le soir.',typo('une belle occasion de voir le Dôme le soir. En janvier 2027, ce vendredi tombe le 1er janvier, jour de fermeture : visez plutôt le 5 février.'))
rep(EN,'paris/invalides','a lovely chance to see the Dôme in the evening.','a lovely chance to see the Dôme in the evening. In January 2027 that Friday is 1 January, when the site is closed: aim for 5 February instead.')
# ===== Paris 25/12 =====
rep(FR,'idees/paris-25-decembre-1er-janvier','certains sites ferment plus tôt que d’habitude :',typo('certains sites ferment plus tôt que d’habitude (le Louvre à 17 h, par exemple, avec réservation obligatoire pour presque tous du 19 décembre au 4 janvier) :'))
rep(EN,'ideas/paris-christmas-day-new-years-day','some sites close earlier than usual:','some sites close earlier than usual (the Louvre at 5pm, for example, with booking compulsory for almost everyone from 19 December to 4 January):')
for r,p,x,y in [(FR,'idees/paris-25-decembre-1er-janvier','11 h à 23 h 30','11 h à 23 h 45'),(FR,'idees/marches-de-noel-france','11 h à 23 h 30','11 h à 23 h 45'),(FR,'paris/noel-a-paris','11 h à 23 h 30','11 h à 23 h 45'),(EN,'ideas/christmas-markets-france','11 am to 11.30 pm','11 am to 11.45 pm'),(EN,'ideas/paris-christmas-day-new-years-day','11am to 11.30pm','11am to 11.45pm')]: rep(r,p,x,typo(y) if r==FR else y,0)
# ===== Marchés après Noël =====
M,W='idees/marches-de-noel-france','ideas/christmas-markets-france'
c='../../cote-d-azur/';d='../../french-riviera/'
TF=[(f'<a href="{a}noel-a-paris/">Paris, Tuileries</a>','ouvert, 11 h-23 h 45','3 janvier'),('Paris, Champs-Élysées','horaires du 25 non publiés','4 janvier'),(f'<a href="{a}la-defense/">Paris, La Défense</a>','ouvert, 15 h-23 h','31 décembre'),
('<a href="../cote-d-azur-25-decembre-1er-janvier/">Nice</a>','ouvert, 14 h-23 h','3 janvier'),('Cannes','ouvert, 11 h-22 h','3 janvier'),('Monaco','ouvert, 11 h-23 h','3 janvier'),
('<a href="../marches-de-noel-colmar-horaires/">Colmar</a>','ouvert, 10 h-20 h','29 décembre ; marché gourmand le 3 janvier'),('<a href="../../alsace/obernai/">Obernai</a>','fermé','31 décembre'),
('<a href="../../bretagne/saint-malo/">Saint-Malo</a>','ouvert, 15 h-21 h','début janvier'),('<a href="../../provence/marseille/">Marseille</a>','annoncé ouvert, horaires non publiés','3 janvier'),
('<a href="../bordeaux-25-decembre-1er-janvier/">Bordeaux</a>','ouvert, à confirmer sur place','27 décembre'),('Nantes','ouvert, 15 h-21 h','27 décembre'),('Toulouse','ouvert l’après-midi, horaires à vérifier','27 décembre'),('<a href="../../normandie/rouen/">Rouen</a>','fermé','27 décembre'),
('Lille, Metz, Montpellier, Amiens','fermés','30 décembre')]
TE=[(f'<a href="{a}christmas-in-paris/">Paris, Tuileries</a>','open, 11 am-11.45 pm','3 January'),('Paris, Champs-Élysées','hours on the 25th not published','4 January'),(f'<a href="{a}la-defense/">Paris, La Défense</a>','open, 3-11 pm','31 December'),
('<a href="../french-riviera-christmas-day-new-years-day/">Nice</a>','open, 2-11 pm','3 January'),('Cannes','open, 11 am-10 pm','3 January'),('Monaco','open, 11 am-11 pm','3 January'),
('<a href="../colmar-christmas-market-hours/">Colmar</a>','open, 10 am-8 pm','29 December; food market 3 January'),('<a href="../../alsace/obernai/">Obernai</a>','closed','31 December'),
('<a href="../../brittany/saint-malo/">Saint-Malo</a>','open, 3-9 pm','early January'),('<a href="../../provence/marseille/">Marseille</a>','announced as open, hours not published','3 January'),
('<a href="../bordeaux-christmas-day-new-years-day/">Bordeaux</a>','open, check locally','27 December'),('Nantes','open, 3-9 pm','27 December'),('Toulouse','open in the afternoon, check the hours','27 December'),('<a href="../../normandy/rouen/">Rouen</a>','closed','27 December'),
('Lille, Metz, Montpellier, Amiens','closed','30 December')]
rep(FR,M,'<h2>Quelle région choisir ?</h2>',typo('<h2 id="apres-noel">Quels marchés restent ouverts après le 25 décembre ?</h2><p>Vous partez entre Noël et le Nouvel An ? Strasbourg et Lyon ont déjà remballé le 24 au soir, mais beaucoup de marchés continuent. Le 25 décembre et le 1er janvier 2027 tombent un vendredi.</p>'+tbl(['Marché','Le 25 décembre','Dernier jour'],TF)
 +'<p><strong>Notre choix</strong> : Colmar jusqu’au 29 pour l’ambiance alsacienne, puis Paris ou la Côte d’Azur jusqu’au 3 janvier. Le dernier jour, des chalets ferment souvent plus tôt : venez plutôt la veille.</p><p class="maj">Tableau relevé le 17 décembre 2026 d’après les villes, les offices de tourisme et les calendriers qui les citent ; vérifiez les horaires avant de vous déplacer.</p>')+'<h2>Quelle région choisir\xa0?</h2>')
rep(EN,W,'<h2>Which region to choose?</h2>','<h2 id="after-christmas">Which markets stay open after 25 December?</h2><p>Travelling between Christmas and New Year? Strasbourg and Lyon pack up on the evening of the 24th, but many markets carry on. Both 25 December and 1 January 2027 fall on a Friday.</p>'+tbl(['Market','On 25 December','Last day'],TE)
 +'<p><strong>Our pick</strong>: Colmar until the 29th for the Alsatian atmosphere, then Paris or the French Riviera until 3 January. Some stalls close early on the last day, so go the day before if you can.</p><p class="maj">Table checked on 17 December 2026 against cities, tourist offices and calendars quoting them; check the hours before you travel.</p><h2>Which region to choose?</h2>')
faq(FR,M,'Quels marchés de Noël sont ouverts après Noël ?','Jusqu’au 3 ou 4 janvier 2027 : Paris (Tuileries et Champs-Élysées), Nice, Cannes, Monaco et Marseille. Colmar ferme le 29 décembre (marché gourmand le 3 janvier), Lille, Metz et Montpellier le 30, Obernai et La Défense le 31, Bordeaux, Nantes et Toulouse le 27.','fr')
faq(EN,W,'Which Christmas markets are open after Christmas?','Until 3 or 4 January 2027: Paris (Tuileries and Champs-Élysées), Nice, Cannes, Monaco and Marseille. Colmar closes on 29 December (food market on 3 January), Lille, Metz and Montpellier on the 30th, Obernai and La Défense on the 31st, Bordeaux, Nantes and Toulouse on the 27th.','en')
add(FR,M,'Quels marchés de Noël sont ouverts le 25 décembre 2026 ?','Colmar (10 h-20 h), Nice (14 h-23 h), Cannes, Monaco, les Tuileries à Paris (11 h-23 h 45), La Défense (15 h-23 h), Saint-Malo et Nantes (15 h-21 h). Strasbourg a fermé la veille ; Lille, Metz, Obernai et Rouen sont fermés ce jour-là.','fr')
add(EN,W,'Which French Christmas markets are open on 25 December 2026?','Colmar (10 am-8 pm), Nice (2-11 pm), Cannes, Monaco, the Tuileries in Paris (11 am-11.45 pm), La Défense (3-11 pm), Saint-Malo and Nantes (3-9 pm). Strasbourg closes the day before; Lille, Metz, Obernai and Rouen are closed that day.','en')
retitle.apply(FR,M,'Marchés de Noël 2026 : dates et ouverts après Noël','Calendrier 2026 des marchés de Noël en France, et ceux ouverts le 25 décembre et jusqu’en janvier : Paris, Nice, Cannes, Colmar, Marseille, Saint-Malo.')
retitle.apply(EN,W,'French Christmas Markets 2026: Dates, Open After 25 Dec','2026 dates for Christmas markets in France, and those open on 25 December and into January: Paris, Nice, Cannes, Colmar, Marseille, Saint-Malo.','en')
# ===== Ski : Massif central =====
K,L='idees/stations-de-ski-ouvertes','ideas/ski-resort-opening-dates'
rep(FR,K,'<p><strong>Pyrénées : ce qui ouvre vraiment',typo('<p><strong>Massif central</strong> : Super-Besse, Le Mont-Dore, Chastreix-Sancy et Le Lioran sont annoncées pour le samedi 19 décembre (relevé du 17 décembre), mais la neige manque en Auvergne : regardez le bulletin de la station la veille, l’ouverture peut se limiter à quelques pistes.</p>')+'<p><strong>Pyrénées\xa0: ce qui ouvre vraiment')
rep(EN,L,'<p><strong>Pyrenees: what really opens','<p><strong>Massif Central</strong>: Super-Besse, Le Mont-Dore, Chastreix-Sancy and Le Lioran are listed to open on Saturday 19 December (checked 17 December), but snow is short in the Auvergne: read the resort’s bulletin the day before, as only a few runs may open.</p><p><strong>Pyrenees: what really opens')
for r,ps in ((FR,['paris/louvre','paris/invalides','idees/paris-25-decembre-1er-janvier',M,K]),(EN,['paris/louvre','paris/invalides','ideas/paris-christmas-day-new-years-day',W,L])):
    for p in ps: stamp(r,p)
# tableau à 3 colonnes (lisible sur mobile)
for r,p,h in ((FR,'idees/musees-nocturnes-paris','Horaire et prix'),(EN,'ideas/paris-museums-open-late','Hours and price')):
    s=rd(r,p); i=s.index('<div class="tbl">'); j=s.index('</table>',i); t=s[i:j]; w='Jusqu’à ' if r==FR else 'Until '
    t=re.sub(r'(<thead><tr><th>.*?</th><th>.*?</th>)<th>.*?</th><th>.*?</th>',r'\1<th>'+h+'</th>',t)
    t=re.sub(r'(<tr><td>(?:(?!</td>).)*</td><td>(?:(?!</td>).)*</td>)<td>((?:(?!</td>).)*)</td><td>((?:(?!</td>).)*)</td>',lambda m:m[1]+'<td>'+w+m[2]+'<br>'+m[3][0].upper()+m[3][1:]+'</td>',t)
    wr(r,p,s[:i]+t+s[j:])
