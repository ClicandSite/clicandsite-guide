# 18/12/2026 13 h 47 : NOUVELLE PAGE « Que faire à Chamonix sans skier » FR+EN (objectif 2 : gens sur place, vacances de Noël).
# Sources relevées le 18/12/2026 :
#  - Aiguille du Midi : en.chamonix.com (office de tourisme) fiche téléphérique : fermé 2/11-18/12/2026 ; 19/12/2026-28/03/2027 8 h 10-16 h 30, dernier AR 15 h ; AR 83 € / enfant 5-14 ans 70,60 € / famille 257,40 €
#    recoupé chamonix.net/francais/remontees-mecaniques/dates-horaires (1re montée 8 h 10, dernière montée AR 15 h, dernière descente 16 h 30)
#  - Montenvers : en.chamonix.com (5/12/2026-12/03/2027, 10 h-16 h 30 ; 49,70 € / 42,20 € 5-14 ans, train + télécabine + expositions + grotte ; ~100 marches) ; chamonix.net (dernière descente 16 h 30)
#  - Brévent : en.chamonix.com (12/12/2026-5/02/2027, 8 h 50-16 h 45 ; AR 43 € / 36,60 €)
#  - Piscine Richard Bozon : en.chamonix.com (dès 19/12 : lun.-ven. 12 h-19 h 30, week-end 14 h-19 h 30 ; fermée 25/12 ; 6,80 € / 5 € 6-18 ans)
#  - Musée des Cristaux : brochure musées 2026 de la communauté de communes (vacances : mar.-dim. 10-12 h / 14-18 h ; fermé 25/12 ; 8 € ; gratuit -18 ans)
#  - Musée du Mont-Blanc : en.chamonix.com (16/12/2026-30/05/2027 mer.-dim. 10 h-18 h ; fermé 25/12, 1/01 ; 12 € ; gratuit -18 ans). La brochure dit « tous les jours sauf mardi » → on écrit mercredi-dimanche (commun aux deux).
#  - Village de Noël : chamonix.net (17/12/2026-4/01/2027, 11 h 30-19 h, nocturnes 21 h les sam. 19 et 26/12 ; patinoire extérieure 14 h-20 h du 16/12 au 7/03, 6 à 8 €, 25 € famille, patins compris)
#  - Parade de Noël : hautesavoiemontblanc-tourisme.com (jeudi 24/12/2026 17 h 30, rues piétonnes, gratuit)
#  Écarté : patinoire Richard Bozon (fiche « fermé du 14/12 au 7/03 »), tarifs du musée du Mont-Blanc « à venir » dans la brochure.
import sys; sys.path.insert(0,'/tmp/g')
import re
src=open('/tmp/g/bretagne_marseille_1216a.py').read(); exec(src[:src.index('# ===== Saint-Malo =====')])
from winter_gen import build
from liens_util import add as liens
a='../../alpes/'; b='../../french-alps/'
bf=typo('<p>Pas de ski aujourd’hui, temps couvert, ou un membre de la famille qui ne skie pas ? À Chamonix, on peut monter à près de 3 842 m, marcher face à un glacier ou passer l’après-midi à la piscine sans chaussures de ski. Voici ce qui est ouvert pendant les vacances de Noël 2026, avec les horaires et les prix.</p>'
'<h2 id="choisir">Que faire selon la météo</h2>'
+tbl(['Météo','Le bon choix'],[
('<strong>Grand ciel bleu</strong>','L’Aiguille du Midi, à monter le matin, puis le Brévent l’après-midi'),
('Nuageux en altitude','Le train du Montenvers et la grotte de glace, le musée des Cristaux'),
('Neige ou pluie','La piscine Richard Bozon, le musée du Mont-Blanc, le village de Noël'),
('En soirée','La patinoire du village de Noël, ouverte jusqu’à 20 h')])
+'<h2 id="aiguille-du-midi">L’Aiguille du Midi (réouverture le 19 décembre)</h2>'
'<p>Le téléphérique part du centre de Chamonix et monte à 3 842 m. Il est fermé jusqu’au 18 décembre 2026 et fonctionne tous les jours <strong>du 19 décembre au 28 mars 2027, de 8 h 10 à 16 h 30</strong> : dernière montée aller-retour à 15 h, dernière descente à 16 h 30. L’aller-retour coûte <strong>83 €</strong> pour un adulte, 70,60 € de 5 à 14 ans, 257,40 € le forfait famille, gratuit avant 5 ans.</p>'
+li('Regardez la météo du sommet avant d’acheter : par temps couvert, on ne voit rien.',
'Au sommet, il fait souvent -10 °C ou moins en hiver : bonnet, gants et lunettes de soleil.',
'Le forfait Mont-Blanc Unlimited (104 € la journée) comprend l’Aiguille du Midi : si un skieur de la famille l’a déjà, inutile de racheter un billet pour lui.')
+'<h2 id="montenvers">Le train du Montenvers et la Mer de Glace</h2>'
'<p>Le petit train à crémaillère rouge part de la gare du Montenvers, à côté de la gare SNCF, et monte face à la Mer de Glace. Il circule tous les jours <strong>du 5 décembre 2026 au 12 mars 2027, de 10 h à 16 h</strong>, dernière descente à 16 h 30. Le billet à <strong>49,70 €</strong> (42,20 € de 5 à 14 ans, gratuit avant 5 ans) comprend le train, la télécabine, les expositions et la grotte de glace.</p>'
+li('Pour la grotte, comptez une centaine de marches après la télécabine : prévoyez de bonnes chaussures.',
'C’est la meilleure sortie quand le sommet de l’Aiguille du Midi est dans les nuages.')
+'<h2 id="brevent">Le Brévent, le balcon face au mont Blanc</h2>'
'<p>La télécabine puis le téléphérique du Brévent montent à 2 525 m, sur le versant ensoleillé, avec la vue sur tout le massif du Mont-Blanc. Ouvert tous les jours du 12 décembre 2026 au 5 février 2027, de 8 h 50 à 16 h 45. L’aller-retour coûte <strong>43 €</strong> pour un adulte et 36,60 € pour un enfant. Une bonne option pour monter avec des skieurs et les retrouver au restaurant.</p>'
+'<h2 id="piscine">La piscine Richard Bozon</h2>'
'<p>À partir du 19 décembre, la piscine est ouverte du lundi au vendredi de 12 h à 19 h 30, et le week-end de 14 h à 19 h 30. Entrée <strong>6,80 €</strong> pour un adulte, 5 € de 6 à 18 ans, gratuit avant 6 ans. <strong>Fermée le 25 décembre.</strong></p>'
'<h2 id="musees">Les musées</h2>'
+li('<strong>Le musée du Mont-Blanc</strong> (ancien Musée alpin) : l’histoire de l’alpinisme et de la vallée. Ouvert du mercredi au dimanche, de 10 h à 18 h, à partir du 16 décembre ; fermé le lundi, le mardi, le 25 décembre et le 1er janvier. 12 €, gratuit pour les moins de 18 ans.',
'<strong>Le musée des Cristaux</strong> (espace Tairraz) : pendant les vacances scolaires, du mardi au dimanche de 10 h à 12 h et de 14 h à 18 h ; fermé le 25 décembre. 8 € pour un adulte, gratuit pour les moins de 18 ans.')
+'<h2 id="noel">Noël à Chamonix</h2>'
+li('<strong>Le village de Noël</strong> : du 17 décembre 2026 au 4 janvier 2027, tous les jours de 11 h 30 à 19 h, avec deux soirées jusqu’à 21 h, les samedis 19 et 26 décembre. Entrée libre : chalets d’artisans et de producteurs, animations.',
'<strong>La patinoire en plein air</strong> du village de Noël : tous les jours de 14 h à 20 h, du 16 décembre au 7 mars 2027. De 6 à 8 € par personne ou 25 € pour une famille, patins compris.',
'<strong>La parade de Noël</strong> : jeudi 24 décembre à 17 h 30 dans les rues piétonnes, gratuite, avec le Père Noël, des échassiers et des jongleurs.')
+'<h2 id="25-decembre">Le 25 décembre et le 1er janvier</h2>'
'<p>Le 25 décembre, la piscine, le musée du Mont-Blanc et le musée des Cristaux sont fermés. Le 1er janvier, le musée du Mont-Blanc est fermé. Ce jour-là, misez sur les remontées (Aiguille du Midi, Montenvers, Brévent) et sur le village de Noël, et vérifiez les horaires la veille.</p>'
'<h2 id="conseils">Bon à savoir</h2>'
+li('Toutes les remontées fonctionnent « sous réserve de conditions météo favorables » : un jour de vent fort, l’Aiguille du Midi peut rester fermée.',
f'Pour les forfaits et l’accès à la vallée, voir <a href="{a}chamonix/">notre guide de Chamonix</a> ; pour l’état des domaines, <a href="../stations-de-ski-ouvertes/">les stations de ski ouvertes</a>.')
+'<p class="maj">Horaires et prix relevés en décembre 2026 (le 18) auprès de l’office de tourisme de Chamonix, de la communauté de communes et de chamonix.net ; ils peuvent changer, vérifiez avant de partir.</p>')
be=('<p>No skiing today, low cloud, or someone in the family who doesn’t ski? In Chamonix you can still ride up to 3,842 m, walk out in front of a glacier or spend the afternoon at the pool without ski boots. Here is what is open over the 2026 Christmas holidays, with hours and prices.</p>'
'<h2 id="by-weather">What to do, depending on the weather</h2>'
+tbl(['Weather','Best choice'],[
('<strong>Clear blue sky</strong>','The Aiguille du Midi in the morning, then the Brévent in the afternoon'),
('Cloud at altitude','The Montenvers train and ice cave, the Crystal Museum'),
('Snow or rain','The Richard Bozon pool, the Mont-Blanc Museum, the Christmas village'),
('In the evening','The Christmas village ice rink, open until 8 pm')])
+'<h2 id="aiguille-du-midi">The Aiguille du Midi (reopens on 19 December)</h2>'
'<p>The cable car leaves from the centre of Chamonix and climbs to 3,842 m. It is closed until 18 December 2026 and runs daily <strong>from 19 December to 28 March 2027, 8.10 am to 4.30 pm</strong>: last return ascent at 3 pm, last descent at 4.30 pm. A return ticket costs <strong>€83</strong> for an adult, €70.60 for ages 5 to 14 and €257.40 for a family pass; under-5s go free.</p>'
+li('Check the summit weather before you buy: in cloud you will see nothing.',
'It is often -10 °C or colder at the top in winter: hat, gloves and sunglasses.',
'The Mont-Blanc Unlimited pass (€104 a day) includes the Aiguille du Midi, so skiers who already have it don’t need a separate ticket.')
+'<h2 id="montenvers">The Montenvers train and the Mer de Glace</h2>'
'<p>The little red rack railway leaves from the Montenvers station, next to the main railway station, and climbs to face the Mer de Glace glacier. It runs daily <strong>from 5 December 2026 to 12 March 2027, 10 am to 4 pm</strong>, last descent at 4.30 pm. The <strong>€49.70</strong> ticket (€42.20 for ages 5 to 14, free under 5) includes the train, the gondola, the exhibitions and the ice cave.</p>'
+li('Allow about a hundred steps down to the ice cave after the gondola: wear good shoes.',
'It is the best outing when the top of the Aiguille du Midi is in the clouds.')
+'<h2 id="brevent">The Brévent, facing Mont Blanc</h2>'
'<p>The Brévent gondola and cable car climb to 2,525 m on the sunny side of the valley, with a view over the whole Mont Blanc range. Open daily from 12 December 2026 to 5 February 2027, 8.50 am to 4.45 pm. A return ticket costs <strong>€43</strong> for an adult and €36.60 for a child. A good way to go up with skiers and meet them for lunch.</p>'
'<h2 id="pool">The Richard Bozon swimming pool</h2>'
'<p>From 19 December, the pool is open Monday to Friday from 12 noon to 7.30 pm, and at weekends from 2 to 7.30 pm. Entry is <strong>€6.80</strong> for an adult, €5 for ages 6 to 18, free under 6. <strong>Closed on 25 December.</strong></p>'
'<h2 id="museums">Museums</h2>'
+li('<strong>The Mont-Blanc Museum</strong> (formerly the Alpine Museum): the story of mountaineering and the valley. Open Wednesday to Sunday, 10 am to 6 pm, from 16 December; closed on Mondays, Tuesdays, 25 December and 1 January. €12, free for under-18s.',
'<strong>The Crystal Museum</strong> (Espace Tairraz): during the school holidays, Tuesday to Sunday, 10 am to 12 noon and 2 to 6 pm; closed on 25 December. €8 for an adult, free for under-18s.')
+'<h2 id="christmas">Christmas in Chamonix</h2>'
+li('<strong>The Christmas village</strong>: from 17 December 2026 to 4 January 2027, daily from 11.30 am to 7 pm, with two late evenings until 9 pm on Saturday 19 and Saturday 26 December. Free entry: craft and local food chalets, entertainment.',
'<strong>The open-air ice rink</strong> in the Christmas village: daily from 2 to 8 pm, from 16 December to 7 March 2027. €6 to €8 per person or €25 for a family, skates included.',
'<strong>The Christmas parade</strong>: Thursday 24 December at 5.30 pm in the pedestrian streets, free, with Father Christmas, stilt walkers and jugglers.')
+'<h2 id="christmas-day">On 25 December and 1 January</h2>'
'<p>On 25 December the pool, the Mont-Blanc Museum and the Crystal Museum are closed. On 1 January the Mont-Blanc Museum is closed. On those days, go for the lifts (Aiguille du Midi, Montenvers, Brévent) and the Christmas village, and check the hours the day before.</p>'
'<h2 id="tips">Good to know</h2>'
+li('All the lifts run “subject to favourable weather”: on a windy day the Aiguille du Midi may stay closed.',
f'For lift passes and getting to the valley, see <a href="{b}chamonix/">our Chamonix guide</a>; for which areas are open, see <a href="../ski-resort-opening-dates/">ski resort opening dates</a>.')
+'<p class="maj">Hours and prices checked in December 2026 (on the 18th) with the Chamonix tourist office, the valley council and chamonix.net; they may change, check before you go.</p>')
P=dict(photo='chamonix',og='chamonix',date='2026-12-18',
 acts=[({'fr':'idees/stations-de-ski-ouvertes','en':'ideas/ski-resort-opening-dates'},1)],
 fr=dict(path='idees/que-faire-a-chamonix-sans-skier',home='Accueil',crumbs=[('Idées','idees/')],crumb_last='Chamonix sans skier',
 title='Que faire à Chamonix sans skier : horaires de Noël',
 desc='Aiguille du Midi dès le 19 décembre, train du Montenvers, Brévent, piscine, musées, village de Noël : horaires et prix pour les vacances de Noël 2026.',
 h1='Que faire à Chamonix sans skier pendant les vacances de Noël',
 lead='Aiguille du Midi, Mer de Glace, piscine, musées et village de Noël : ce qui est ouvert à Chamonix, à quelle heure et à quel prix, selon la météo du jour.',
 body=bf,book_lead='Des billets à réserver pour le mont Blanc.',
 faq=[(typo(q),typo(x)) for q,x in [
 ('Que faire à Chamonix quand on ne skie pas ?','Monter à l’Aiguille du Midi (3 842 m) par beau temps, prendre le train du Montenvers jusqu’à la Mer de Glace et sa grotte, monter au Brévent face au mont Blanc, nager à la piscine Richard Bozon, visiter le musée du Mont-Blanc ou le musée des Cristaux, patiner au village de Noël.'),
 ('L’Aiguille du Midi est-elle ouverte en décembre 2026 ?','Elle est fermée jusqu’au 18 décembre et rouvre le 19 décembre 2026, tous les jours de 8 h 10 à 16 h 30, jusqu’au 28 mars 2027. Dernière montée aller-retour à 15 h. L’aller-retour coûte 83 € pour un adulte.'),
 ('Le train du Montenvers fonctionne-t-il en hiver ?','Oui, tous les jours du 5 décembre 2026 au 12 mars 2027, de 10 h à 16 h, dernière descente à 16 h 30. Le billet à 49,70 € comprend la télécabine et la grotte de glace.'),
 ('Que faire à Chamonix quand il fait mauvais ?','La piscine Richard Bozon, le musée du Mont-Blanc (du mercredi au dimanche), le musée des Cristaux et le village de Noël. Si les nuages sont seulement en altitude, le train du Montenvers reste une bonne sortie.'),
 ('Qu’est-ce qui est fermé à Chamonix le 25 décembre ?','La piscine Richard Bozon, le musée du Mont-Blanc et le musée des Cristaux. Le 24 décembre, la parade de Noël passe dans les rues piétonnes à 17 h 30.')]],
 cards_t='Nos guides pour les Alpes à Noël',cards=[dict(href='alpes/chamonix/',photo='chamonix',name='Chamonix',txt='Forfaits 2026-2027 et accès à la vallée.'),dict(href='idees/stations-de-ski-ouvertes/',photo='alpes',name='Stations ouvertes',txt='Dates d’ouverture et reports, station par station.'),dict(href='idees/ou-skier-a-noel-2026/',photo='les-deux-alpes',name='Où skier à Noël',txt='Les stations les plus sûres pour les fêtes.')]),
 en=dict(path='ideas/chamonix-without-skiing',home='Home',crumbs=[('Ideas','ideas/')],crumb_last='Chamonix without skiing',
 title='Things to Do in Chamonix Without Skiing at Christmas',
 desc='Aiguille du Midi from 19 December, the Montenvers train, the Brévent, the pool, museums and the Christmas village: hours and prices for Christmas 2026.',
 h1='Things to do in Chamonix without skiing over Christmas',
 lead='Aiguille du Midi, Mer de Glace, swimming pool, museums and Christmas village: what is open in Chamonix, when and at what price, depending on the weather.',
 body=be,book_lead='Tickets to book for Mont Blanc.',
 faq=[
 ('What can I do in Chamonix if I don’t ski?','Ride up the Aiguille du Midi (3,842 m) on a clear day, take the Montenvers train to the Mer de Glace and its ice cave, go up the Brévent facing Mont Blanc, swim at the Richard Bozon pool, visit the Mont-Blanc Museum or the Crystal Museum, and skate at the Christmas village.'),
 ('Is the Aiguille du Midi open in December 2026?','It is closed until 18 December and reopens on 19 December 2026, daily from 8.10 am to 4.30 pm, until 28 March 2027. Last return ascent at 3 pm. A return ticket costs €83 for an adult.'),
 ('Does the Montenvers train run in winter?','Yes, daily from 5 December 2026 to 12 March 2027, 10 am to 4 pm, last descent at 4.30 pm. The €49.70 ticket includes the gondola and the ice cave.'),
 ('What can I do in Chamonix in bad weather?','The Richard Bozon pool, the Mont-Blanc Museum (Wednesday to Sunday), the Crystal Museum and the Christmas village. If the cloud is only at altitude, the Montenvers train is still worth it.'),
 ('What is closed in Chamonix on 25 December?','The Richard Bozon pool, the Mont-Blanc Museum and the Crystal Museum. On 24 December, the Christmas parade goes through the pedestrian streets at 5.30 pm.')],
 cards_t='Our guides for the Alps at Christmas',cards=[dict(href='french-alps/chamonix/',photo='chamonix',name='Chamonix',txt='2026-2027 lift passes and getting there.'),dict(href='ideas/ski-resort-opening-dates/',photo='alpes',name='Resorts open now',txt='Opening dates and delays, resort by resort.'),dict(href='ideas/where-to-ski-christmas-2026/',photo='les-deux-alpes',name='Where to ski at Christmas',txt='The safest resorts for the holidays.')]))
for l in ('fr','en'):
    assert len(P[l]['title'])<=58,(l,len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,len(P[l]['desc'])); print(build(P,l))
F,G='../../idees/que-faire-a-chamonix-sans-skier/','../../ideas/chamonix-without-skiing/'
tf=typo('Un jour sans ski ? Voir <a href="{u}">que faire à Chamonix sans skier : horaires et prix des vacances de Noël</a>.')
te='A day off the slopes? See <a href="{u}">things to do in Chamonix without skiing, with Christmas hours and prices</a>.'
liens({'fr':('idees/que-faire-a-chamonix-sans-skier','Chamonix sans skier','Aiguille du Midi, Mer de Glace, piscine : horaires de Noël.','chamonix'),'en':('ideas/chamonix-without-skiing','Chamonix without skiing','Aiguille du Midi, Mer de Glace, pool: Christmas hours.','chamonix')},
 {'fr':[('alpes/chamonix',F,tf)]+[(p,'../que-faire-a-chamonix-sans-skier/',tf) for p in ('idees/stations-de-ski-ouvertes','idees/ou-skier-a-noel-2026','idees/vacances-de-noel-2026','idees/prix-forfaits-ski-2026-2027')],
  'en':[('french-alps/chamonix',G,te)]+[(p,'../chamonix-without-skiing/',te) for p in ('ideas/ski-resort-opening-dates','ideas/where-to-ski-christmas-2026','ideas/christmas-holidays-2026','ideas/ski-pass-prices-2026-2027')]},'2026-12-18')
# FAQ sur la page Chamonix
add(FR,'alpes/chamonix','Que faire à Chamonix sans skier ?','Monter à l’Aiguille du Midi (rouverte le 19 décembre 2026, 83 € l’aller-retour), prendre le train du Montenvers jusqu’à la Mer de Glace (49,70 €), aller à la piscine Richard Bozon ou au musée du Mont-Blanc, et patiner au village de Noël (17 décembre-4 janvier).','fr')
add(EN,'french-alps/chamonix','What can I do in Chamonix without skiing?','Ride up the Aiguille du Midi (reopened on 19 December 2026, €83 return), take the Montenvers train to the Mer de Glace (€49.70), go to the Richard Bozon pool or the Mont-Blanc Museum, and skate at the Christmas village (17 December to 4 January).','en')
for r,p in ((FR,'alpes/chamonix'),(EN,'french-alps/chamonix')):
    s=rd(r,p); s=re.sub(r'Mis à jour le \d+ \w+ 2026','Mis à jour le 18 décembre 2026',s); s=re.sub(r'Updated \d+ \w+ 2026','Updated 18 December 2026',s); wr(r,p,s)
