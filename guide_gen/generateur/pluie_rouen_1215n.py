# « Que faire à Rouen quand il pleut » FR+EN (15/12/2026, passage de 1 h 47) — objectif « sur place ».
# Sources relevées le 15/12/2026 : historial-jeannedarc.fr (7 rue Saint-Romain ; mar.-dim. 10 h-19 h, dernière visite 17 h 15 ; fermé lundi, 25/12, 1/01, 1/05 ;
# 11 €, 8 € 6-18 ans/étudiants, famille 32 € (2 adultes + 2 enfants), gratuit < 6 ans, audioguides gratuits) ; visiterouen.com (office de tourisme) :
# Gros-Horloge 19/10-31/12 et 2/01-31/03 mar.-dim. 14 h-18 h, fermé lundi, 7,85 € / 4 € (rouen.fr : dernière entrée 17 h, audioguide 35-40 min, gratuit < 6 ans) ;
# cathédrale 1/11-31/12 lun. 14-18 h, mar.-sam. 9-12 h/14-18 h, dim. 8-12 h/14-18 h, gratuite ; Munaé 185 rue Eau-de-Robec, lun. et mer.-ven. 13 h 30-18 h 15,
# sam.-dim. 10-12 h 30/13 h 30-18 h 15, fermé mardi, gratuit (fermé 24, 25, 31/12 et 1/01 : onivapp.com 1/11/2026 citant la Ville) ;
# musée des Beaux-Arts 10-18 h, fermé mardi, 1/01, 1/05, 1/11, 11/11, 25/12, collections permanentes gratuites (onivapp.com màj 30/11/2026 + normandielovers).
import sys; sys.path.insert(0,'/tmp/g')
from winter_gen import build
N='\xa0'
def body(l):
    if l=='fr':
        return (
 f'<p>Rouen est faite pour les jours de pluie{N}: son centre historique se parcourt à pied en dix minutes, et ses grandes visites sont à l’abri. Le musée des Beaux-Arts est gratuit, la cathédrale aussi. Le seul piège, ce sont les jours de fermeture{N}: le lundi pour l’Historial et le Gros-Horloge, le mardi pour les musées.</p>'
 f'\n<h2>Les visites à l’abri</h2><ul>'
 f'<li><strong>Le musée des Beaux-Arts</strong>, esplanade Marcel-Duchamp{N}: l’une des plus belles collections impressionnistes de France, dont une cathédrale de Rouen de Monet. Collections permanentes <strong>gratuites</strong>. Ouvert de 10{N}h à 18{N}h, <strong>fermé le mardi</strong>.</li>'
 f'<li><strong>L’Historial Jeanne d’Arc</strong>, 7 rue Saint-Romain, dans l’ancien palais de l’archevêché{N}: un parcours immersif sur le procès de Jeanne. Du mardi au dimanche de 10{N}h à 19{N}h, dernière visite à 17{N}h{N}15, <strong>fermé le lundi</strong>. 11{N}€, 8{N}€ pour les 6-18 ans et les étudiants, 32{N}€ pour une famille de quatre (2 adultes, 2 enfants), gratuit pour les moins de 6 ans{N}; audioguide gratuit.</li>'
 f'<li><strong>Le Gros-Horloge</strong>, rue du Gros-Horloge{N}: on visite le mécanisme et on monte au beffroi, avec la vue sur les toits et la cathédrale. D’octobre à mars, du mardi au dimanche de 14{N}h à 18{N}h (dernière entrée 17{N}h), <strong>fermé le lundi</strong>. 7,85{N}€, 4{N}€ pour les 6-18 ans et les étudiants, gratuit pour les moins de 6 ans. Audioguide de 35 à 40 minutes.</li>'
 f'<li><strong>La cathédrale Notre-Dame</strong>, place de la Cathédrale{N}: gratuite. En novembre et décembre, ouverte le lundi de 14{N}h à 18{N}h, du mardi au samedi de 9{N}h à 12{N}h et de 14{N}h à 18{N}h, le dimanche de 8{N}h à 12{N}h et de 14{N}h à 18{N}h (sauf pendant les offices).</li>'
 f'<li><strong>Le Munaé, musée national de l’Éducation</strong>, 185 rue Eau-de-Robec{N}: salles de classe d’autrefois, jouets et livres d’enfants, à voir en famille. <strong>Gratuit</strong>. Du mercredi au vendredi et le lundi de 13{N}h{N}30 à 18{N}h{N}15, le week-end de 10{N}h à 12{N}h{N}30 et de 13{N}h{N}30 à 18{N}h{N}15, fermé le mardi.</li></ul>'
 f'\n<h2>Quelle visite selon le jour{N}?</h2>'
 f'<table class="tbl"><thead><tr><th>Jour</th><th>Ouverts</th><th>Fermés</th></tr></thead><tbody>'
 f'<tr><td>Lundi</td><td>Musée des Beaux-Arts, Munaé (après-midi), cathédrale (après-midi)</td><td>Historial Jeanne d’Arc, Gros-Horloge</td></tr>'
 f'<tr><td>Mardi</td><td>Historial, Gros-Horloge (après-midi), cathédrale</td><td>Musée des Beaux-Arts, Munaé</td></tr>'
 f'<tr><td>Du mercredi au dimanche</td><td>Tous (Gros-Horloge l’après-midi seulement)</td><td>—</td></tr></tbody></table>'
 f'\n<h2>Pendant les fêtes</h2><p>Le 25{N}décembre et le 1er{N}janvier, le musée des Beaux-Arts et l’Historial Jeanne d’Arc sont fermés{N}; le Munaé ferme aussi les 24, 25 et 31{N}décembre et le 1er{N}janvier. Le marché de Noël, place de la Cathédrale, dure jusqu’au 27{N}décembre 2026.</p>'
 f'\n<h2>Une journée pluvieuse à Rouen</h2><p>Le matin, l’Historial Jeanne d’Arc (sauf le lundi), juste à côté de la cathédrale, qu’on visite dans la foulée. Déjeuner dans le vieux Rouen. L’après-midi, le musée des Beaux-Arts (sauf le mardi) ou le Gros-Horloge, qui n’ouvre qu’à 14{N}h en hiver. Venir de Paris{N}: voir <a href="../paris-rouen-train/">le train Paris-Rouen</a>. Il pleut aussi à Paris{N}? Voir <a href="../que-faire-a-paris-quand-il-pleut/">que faire à Paris quand il pleut</a>.</p>'
 f'<p class="maj">Horaires et tarifs relevés le 15{N}décembre 2026 sur le site de l’Historial Jeanne d’Arc, de Rouen Tourisme et de la Ville de Rouen{N}; ils peuvent changer, vérifiez avant de partir.</p>')
    return (
 '<p>Rouen is made for rainy days: its historic centre is a ten-minute walk across, and its main sights are indoors. The Museum of Fine Arts is free, and so is the cathedral. The only catch is the closing days: Monday for the Historial and the Gros-Horloge, Tuesday for the museums.</p>'
 '\n<h2>Indoor visits</h2><ul>'
 '<li><strong>The Museum of Fine Arts</strong> (Musée des Beaux-Arts), Esplanade Marcel-Duchamp: one of the finest Impressionist collections in France, including one of Monet’s Rouen Cathedral paintings. Permanent collections <strong>free</strong>. Open 10 am to 6 pm, <strong>closed on Tuesdays</strong>.</li>'
 '<li><strong>The Joan of Arc Historial</strong>, 7 Rue Saint-Romain, in the former archbishop’s palace: an immersive tour of Joan’s trial. Tuesday to Sunday, 10 am to 7 pm, last tour 5.15 pm, <strong>closed on Mondays</strong>. €11, €8 for ages 6-18 and students, €32 for a family of four (2 adults, 2 children), free under 6; free audio guide.</li>'
 '<li><strong>The Gros-Horloge</strong>, Rue du Gros-Horloge: see the clock mechanism and climb the belfry for the view over the roofs and the cathedral. October to March, Tuesday to Sunday, 2 pm to 6 pm (last entry 5 pm), <strong>closed on Mondays</strong>. €7.85, €4 for ages 6-18 and students, free under 6. Audio guide of 35 to 40 minutes.</li>'
 '<li><strong>Notre-Dame Cathedral</strong>, Place de la Cathédrale: free. In November and December, open on Mondays 2 pm to 6 pm, Tuesday to Saturday 9 am-12 noon and 2-6 pm, Sunday 8 am-12 noon and 2-6 pm (except during services).</li>'
 '<li><strong>Munaé, the National Museum of Education</strong>, 185 Rue Eau-de-Robec: old classrooms, toys and children’s books, good with kids. <strong>Free</strong>. Monday and Wednesday to Friday 1.30 pm to 6.15 pm, weekends 10 am-12.30 pm and 1.30-6.15 pm, closed on Tuesdays.</li></ul>'
 '\n<h2>Which visit on which day?</h2>'
 '<table class="tbl"><thead><tr><th>Day</th><th>Open</th><th>Closed</th></tr></thead><tbody>'
 '<tr><td>Monday</td><td>Museum of Fine Arts, Munaé (afternoon), cathedral (afternoon)</td><td>Joan of Arc Historial, Gros-Horloge</td></tr>'
 '<tr><td>Tuesday</td><td>Historial, Gros-Horloge (afternoon), cathedral</td><td>Museum of Fine Arts, Munaé</td></tr>'
 '<tr><td>Wednesday to Sunday</td><td>All (Gros-Horloge afternoons only)</td><td>—</td></tr></tbody></table>'
 '\n<h2>Over the holidays</h2><p>On 25 December and 1 January, the Museum of Fine Arts and the Joan of Arc Historial are closed; Munaé also closes on 24, 25 and 31 December and 1 January. The Christmas market on Place de la Cathédrale runs until 27 December 2026.</p>'
 '\n<h2>A rainy day in Rouen</h2><p>In the morning, the Joan of Arc Historial (not on Mondays), right next to the cathedral, which you can see straight after. Lunch in old Rouen. In the afternoon, the Museum of Fine Arts (not on Tuesdays) or the Gros-Horloge, which only opens at 2 pm in winter. Coming from Paris: see <a href="../paris-to-rouen-train/">the Paris to Rouen train</a>. Raining in Paris too? See <a href="../paris-rainy-day/">things to do in Paris when it rains</a>.</p>'
 '<p class="maj">Opening hours and prices checked on 15 December 2026 on the websites of the Joan of Arc Historial, Rouen Tourisme and the City of Rouen; they may change, check before you go.</p>')
P=dict(photo='rouen', og='rouen', date='2026-12-15',
 acts=[({'fr':'normandie/rouen','en':'normandy/rouen'},0)],
 fr=dict(path='idees/que-faire-a-rouen-quand-il-pleut', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='Rouen quand il pleut',
  title='Que faire à Rouen quand il pleut : musées, horaires',
  desc='Rouen sous la pluie : musée des Beaux-Arts gratuit (fermé le mardi), Historial Jeanne d’Arc (11 €, fermé le lundi), Gros-Horloge, cathédrale.',
  h1='Que faire à Rouen quand il pleut',
  lead='Les Monet du musée des Beaux-Arts, le procès de Jeanne d’Arc, le beffroi du Gros-Horloge : à Rouen, les grandes visites sont à l’abri et à deux pas. Il suffit de connaître leurs jours de fermeture.',
  body=body('fr'), book_lead='À réserver pour une journée pluvieuse à Rouen.',
  faq=[('Que faire à Rouen quand il pleut'+N+'?','Visiter le musée des Beaux-Arts (gratuit, fermé le mardi), l’Historial Jeanne d’Arc (fermé le lundi), le Gros-Horloge l’après-midi (fermé le lundi), la cathédrale ou le Munaé, le musée national de l’Éducation (gratuit, fermé le mardi).'),
       ('Le musée des Beaux-Arts de Rouen est-il gratuit'+N+'?','Oui, les collections permanentes sont gratuites. Le musée ouvre de 10 h à 18 h et ferme le mardi, ainsi que le 25 décembre et le 1er janvier.'),
       ('Que visiter à Rouen le lundi'+N+'?','Le musée des Beaux-Arts, la cathédrale (l’après-midi en hiver) et le Munaé (l’après-midi). L’Historial Jeanne d’Arc et le Gros-Horloge sont fermés le lundi.'),
       ('Combien coûte l’Historial Jeanne d’Arc'+N+'?','11 €, 8 € pour les 6-18 ans et les étudiants, 32 € pour une famille de 2 adultes et 2 enfants, gratuit pour les moins de 6 ans. Dernière visite à 17 h 15.'),
       ('Quels sont les horaires du Gros-Horloge en hiver'+N+'?','D’octobre à mars, du mardi au dimanche de 14 h à 18 h, dernière entrée à 17 h. Entrée 7,85 €, 4 € pour les 6-18 ans.')],
  cards_t='Nos guides de Rouen et de la Normandie', cards=[dict(href='normandie/rouen/',photo='rouen',name='Rouen',txt='La cathédrale, le Gros-Horloge et le marché de Noël.'),dict(href='idees/paris-rouen-train/',photo='rouen',name='Paris-Rouen en train',txt='Horaires, durée et prix.'),dict(href='normandie/honfleur/',photo='honfleur',name='Honfleur',txt='Le Vieux Bassin et la côte de Monet.')]),
 en=dict(path='ideas/rouen-rainy-day', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Rouen on a rainy day',
  title='Things to Do in Rouen When It Rains: Museums',
  desc='Rouen in the rain: free Museum of Fine Arts (closed Tuesdays), Joan of Arc Historial (€11, closed Mondays), Gros-Horloge, cathedral.',
  h1='Things to do in Rouen when it rains',
  lead='The Monets of the Museum of Fine Arts, the trial of Joan of Arc, the Gros-Horloge belfry: in Rouen, the main sights are indoors and close together. You just need to know their closing days.',
  body=body('en'), book_lead='To book for a rainy day in Rouen.',
  faq=[('What to do in Rouen when it rains?','Visit the Museum of Fine Arts (free, closed Tuesdays), the Joan of Arc Historial (closed Mondays), the Gros-Horloge in the afternoon (closed Mondays), the cathedral or Munaé, the National Museum of Education (free, closed Tuesdays).'),
       ('Is the Rouen Museum of Fine Arts free?','Yes, the permanent collections are free. The museum opens 10 am to 6 pm and closes on Tuesdays, as well as on 25 December and 1 January.'),
       ('What to visit in Rouen on a Monday?','The Museum of Fine Arts, the cathedral (afternoons in winter) and Munaé (afternoons). The Joan of Arc Historial and the Gros-Horloge are closed on Mondays.'),
       ('How much is the Joan of Arc Historial?','€11, €8 for ages 6-18 and students, €32 for a family of 2 adults and 2 children, free under 6. Last tour at 5.15 pm.'),
       ('What are the Gros-Horloge winter opening hours?','October to March, Tuesday to Sunday, 2 pm to 6 pm, last entry 5 pm. Admission €7.85, €4 for ages 6-18.')],
  cards_t='Our Rouen and Normandy guides', cards=[dict(href='normandy/rouen/',photo='rouen',name='Rouen',txt='The cathedral, the Gros-Horloge and the Christmas market.'),dict(href='ideas/paris-to-rouen-train/',photo='rouen',name='Paris to Rouen by train',txt='Timetables, journey time and fares.'),dict(href='normandy/honfleur/',photo='honfleur',name='Honfleur',txt='The Old Harbour and Monet’s coast.')]))
for l in ('fr','en'):
    assert len(P[l]['title'])<=58,(l,len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,len(P[l]['desc']))
for l in ('fr','en'): print(build(P,l))
