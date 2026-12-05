# Pages « Que faire à Cannes / Nice quand il pleut » FR + EN (05/12/2026) — mots-clés « sur place »
# Sources : cannes.com + OT Cannes (musée des Explorations du Monde : 6,50 €/3,50 €, gratuit -18 ans, oct-mars fermé le lundi, 10h-13h/14h-17h) ;
# cotedazurfrance.fr (musée Bonnard : expo « Les Collections – Les Couleurs de la mémoire » 21/11/2026-23/05/2027, 8 €/5 €, mar-dim 10h-18h, fermé lundi) ;
# faits déjà vérifiés sur les pages du guide (Forville, Grasse, Picasso Antibes, Palm Beach, Chagall, Matisse, Musée océanographique).
import sys; sys.path.insert(0,'/tmp/g')
from winter_gen import build
N=' '
def cannes(l):
    if l=='fr':
        C='../../cote-d-azur/'
        return (
 f'<p>Il pleut sur la Croisette{N}? Cannes compte moins de musées que Nice, mais une journée de pluie s’occupe très bien{N}: un musée avec la plus belle vue de la ville, un marché couvert, un grand peintre à dix minutes en bus et deux escapades faciles en train.</p>'
 f'\n<h2>À Cannes même</h2><ul>'
 f'<li><strong>Le musée des Explorations du Monde</strong> (ancien musée de la Castre), au sommet du <a href="{C}le-suquet/">Suquet</a>{N}: arts premiers, antiquités, instruments de musique et peinture orientaliste, dans l’ancien château des moines de Lérins. D’octobre à mars, il ouvre de 10{N}h à 13{N}h et de 14{N}h à 17{N}h, sauf le lundi. Entrée 6,50{N}€, 3,50{N}€ en tarif réduit, gratuite pour les moins de 18{N}ans. Si l’averse se calme, montez à la tour{N}: la vue sur la baie est la meilleure de Cannes.</li>'
 f'<li><strong>Le <a href="{C}marche-forville/">marché Forville</a></strong>, juste en dessous{N}: une halle couverte, du mardi au dimanche le matin (de 7{N}h à 13{N}h en semaine). Le lundi, place à la brocante.</li>'
 f'<li><strong>Le shopping de la rue d’Antibes</strong>, parallèle à la Croisette, et ses boutiques couvertes{N}; le soir, le casino Royal Palm du <a href="{C}palm-beach/">Palm Beach</a> (entrée gratuite, réservée aux majeurs avec une pièce d’identité, tenue élégante demandée).</li></ul>'
 f'\n<h2>À quelques minutes</h2><ul>'
 f'<li><strong>Le musée Bonnard, au Cannet</strong>{N}: le premier musée consacré au peintre Pierre Bonnard, qui a vécu au Cannet. Jusqu’au 23{N}mai 2027, l’exposition «{N}Les Collections – Les Couleurs de la mémoire{N}». Du mardi au dimanche, de 10{N}h à 18{N}h{N}; 8{N}€, 5{N}€ en tarif réduit.</li>'
 f'<li><strong><a href="{C}grasse/">Grasse</a></strong>, à une demi-heure en TER{N}: les visites des usines des grandes parfumeries sont généralement gratuites, et un atelier de création de parfum (1 à 2{N}heures, payant) occupe une matinée entière.</li>'
 f'<li><strong>Le <a href="{C}musee-picasso-antibes/">musée Picasso d’Antibes</a></strong>, à une dizaine de minutes en train{N}: comptez une heure de visite, 12{N}€ (gratuit pour les moins de 18{N}ans), fermé le lundi.</li></ul>'
 f'\n<h2>Bon à savoir</h2><p>Le lundi, plusieurs musées sont fermés (Explorations du Monde, Bonnard, Picasso){N}: gardez ce jour-là pour Grasse ou le shopping. Les sorties en bateau vers les <a href="{C}iles-de-lerins/">îles de Lérins</a> peuvent être annulées par gros temps{N}: vérifiez avant de vous rendre au port. Pour toute la ville, voir notre <a href="{C}cannes/">guide de Cannes</a>.</p>'
 f'<p class="maj">Horaires et tarifs relevés le 5{N}décembre 2026 sur les sites de la ville de Cannes, de l’office de tourisme et de Côte d’Azur France{N}; ils peuvent changer, vérifiez avant de partir.</p>')
    C='../../french-riviera/'
    return (
 '<p>Rain on the Croisette? Cannes has fewer museums than Nice, but a rainy day is easy to fill: a museum with the best view in town, a covered market, a great painter ten minutes away by bus and two easy train trips.</p>'
 '\n<h2>In Cannes</h2><ul>'
 f'<li><strong>The Musée des Explorations du Monde</strong> (formerly the Musée de la Castre), at the top of <a href="{C}le-suquet/">Le Suquet</a>: tribal art, antiquities, musical instruments and Orientalist painting, in the former castle of the Lérins monks. From October to March it opens 10 am–1 pm and 2–5 pm, closed on Mondays. Entry €6.50, €3.50 reduced, free under 18. If the shower eases, climb the tower: the view over the bay is the best in Cannes.</li>'
 f'<li><strong><a href="{C}marche-forville/">Forville market</a></strong>, just below: a covered hall, open Tuesday to Sunday mornings (7 am to 1 pm on weekdays). On Mondays it becomes a flea market.</li>'
 f'<li><strong>Shopping on Rue d’Antibes</strong>, parallel to the Croisette; in the evening, the Royal Palm casino at the <a href="{C}palm-beach/">Palm Beach</a> (free entry, adults only with ID, smart dress required).</li></ul>'
 '\n<h2>A few minutes away</h2><ul>'
 '<li><strong>The Musée Bonnard in Le Cannet</strong>: the first museum devoted to the painter Pierre Bonnard, who lived in Le Cannet. Until 23 May 2027, the exhibition “Les Collections – Les Couleurs de la mémoire”. Tuesday to Sunday, 10 am–6 pm; €8, €5 reduced.</li>'
 f'<li><strong><a href="{C}grasse/">Grasse</a></strong>, half an hour by regional train: factory tours of the big perfume houses are usually free, and a perfume-making workshop (1 to 2 hours, paid) fills a whole morning.</li>'
 f'<li><strong>The <a href="{C}musee-picasso-antibes/">Picasso Museum in Antibes</a></strong>, about ten minutes by train: allow an hour, €12 (free under 18), closed on Mondays.</li></ul>'
 f'\n<h2>Good to know</h2><p>On Mondays several museums are closed (Explorations du Monde, Bonnard, Picasso): keep that day for Grasse or shopping. Boat trips to the <a href="{C}lerins-islands/">Lérins Islands</a> can be cancelled in rough weather: check before heading to the port. For the whole town, see our <a href="{C}cannes/">Cannes guide</a>.</p>'
 '<p class="maj">Opening hours and prices checked on 5 December 2026 on the websites of the City of Cannes, the tourist office and Côte d’Azur France; they may change, check before you go.</p>')
def nice(l):
    if l=='fr':
        C='../../cote-d-azur/'
        return (
 f'<p>Il pleut à Nice{N}? Bonne nouvelle{N}: c’est la ville des grands musées de la Côte d’Azur, et Monaco ou Antibes sont à quelques minutes de train. Voici de quoi remplir une journée au sec.</p>'
 f'\n<h2>Les musées de Nice</h2><ul>'
 f'<li><strong>Le <a href="{C}musee-chagall/">musée national Marc Chagall</a></strong>, à Cimiez{N}: ouvert tous les jours sauf le mardi, de 10{N}h à 13{N}h et de 14{N}h{N}30 à 17{N}h en hiver. 10{N}€ (12{N}€ pendant les expositions), gratuit le premier dimanche du mois. Comptez une heure.</li>'
 f'<li><strong>Le <a href="{C}musee-matisse/">musée Matisse</a></strong>, à vingt minutes à pied du musée Chagall{N}: 12{N}€, fermé le mardi. Comptez 1{N}h à 1{N}h{N}30. Les deux musées font une belle matinée sur la colline de Cimiez.</li>'
 f'<li><strong>Le <a href="{C}vieux-nice/">Vieux-Nice</a></strong>{N}: ses ruelles étroites protègent bien des averses, avec des églises baroques, des épiceries et des bars à socca pour se mettre à l’abri.</li></ul>'
 f'\n<h2>À quelques minutes en train</h2><ul>'
 f'<li><strong>Le <a href="{C}musee-oceanographique/">Musée océanographique de Monaco</a></strong>{N}: aquariums et grandes salles sur le Rocher, environ 2{N}heures de visite, 19 à 22{N}€ selon la saison. Idéal avec des enfants.</li>'
 f'<li><strong>Le <a href="{C}musee-picasso-antibes/">musée Picasso d’Antibes</a></strong>{N}: une heure de visite, 12{N}€, fermé le lundi.</li></ul>'
 f'\n<h2>Bon à savoir</h2><p>Le mardi, les musées Chagall et Matisse sont fermés{N}: c’est le jour pour Monaco. Le lundi, c’est le musée Picasso d’Antibes qui ferme. Pour le reste de la ville, voir notre <a href="{C}nice/">guide de Nice</a>, et si le soleil revient, la <a href="{C}colline-du-chateau/">colline du Château</a>.</p>'
 f'<p class="maj">Horaires et tarifs relevés en novembre et décembre 2026 sur les sites officiels des musées{N}; ils peuvent changer, vérifiez avant de partir.</p>')
    C='../../french-riviera/'
    return (
 '<p>Rain in Nice? Good news: it is the Riviera’s city of great museums, and Monaco and Antibes are a few minutes away by train. Here is how to fill a dry day.</p>'
 '\n<h2>Nice’s museums</h2><ul>'
 f'<li><strong>The <a href="{C}musee-chagall/">Marc Chagall National Museum</a></strong> in Cimiez: open daily except Tuesday, 10 am–1 pm and 2.30–5 pm in winter. €10 (€12 during exhibitions), free on the first Sunday of the month. Allow an hour.</li>'
 f'<li><strong>The <a href="{C}musee-matisse/">Matisse Museum</a></strong>, twenty minutes’ walk from the Chagall Museum: €12, closed on Tuesdays. Allow 1 to 1.5 hours. Together they make a fine morning on Cimiez hill.</li>'
 f'<li><strong><a href="{C}vieux-nice/">Old Nice</a></strong>: its narrow lanes are a good shelter from showers, with Baroque churches, delis and socca bars to duck into.</li></ul>'
 '\n<h2>A few minutes by train</h2><ul>'
 f'<li><strong>The <a href="{C}musee-oceanographique/">Oceanographic Museum of Monaco</a></strong>: aquariums and grand halls on the Rock, about 2 hours, €19 to €22 depending on the season. Ideal with children.</li>'
 f'<li><strong>The <a href="{C}musee-picasso-antibes/">Picasso Museum in Antibes</a></strong>: an hour’s visit, €12, closed on Mondays.</li></ul>'
 f'\n<h2>Good to know</h2><p>On Tuesdays the Chagall and Matisse museums are closed: that is the day for Monaco. On Mondays it is the Picasso Museum in Antibes that closes. For the rest of the city, see our <a href="{C}nice/">Nice guide</a>, and if the sun comes back, <a href="{C}colline-du-chateau/">Castle Hill</a>.</p>'
 '<p class="maj">Opening hours and prices checked in November and December 2026 on the museums’ official websites; they may change, check before you go.</p>')
PC=dict(photo='le-suquet', og='le-suquet', date='2026-12-05',
 acts=[({'fr':'cote-d-azur/le-suquet','en':'french-riviera/le-suquet'},0),({'fr':'cote-d-azur/musee-picasso-antibes','en':'french-riviera/musee-picasso-antibes'},0)],
 fr=dict(path='idees/que-faire-a-cannes-quand-il-pleut', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='Cannes quand il pleut',
  title='Que faire à Cannes quand il pleut : 6 idées au sec',
  desc='Pluie à Cannes : musée des Explorations du Monde (6,50 €), marché Forville couvert, musée Bonnard au Cannet, Grasse et Picasso à Antibes en train. Horaires.',
  h1='Que faire à Cannes quand il pleut',
  lead='Un musée perché sur le Suquet, un marché couvert, Bonnard au Cannet, les parfumeurs de Grasse : six idées pour une journée de pluie à Cannes, avec les horaires.',
  body=cannes('fr'), book_lead='Quelques visites à réserver à Cannes et autour.',
  faq=[('Que faire à Cannes un jour de pluie'+N+'?','Visiter le musée des Explorations du Monde au Suquet, flâner au marché Forville couvert, voir le musée Bonnard au Cannet, ou partir en train à Grasse (parfumeries) ou à Antibes (musée Picasso).'),
       ('Y a-t-il des musées à Cannes'+N+'?','Oui : le musée des Explorations du Monde, l’ancien musée de la Castre, au sommet du Suquet (6,50 €, gratuit pour les moins de 18 ans, fermé le lundi d’octobre à mars). Le musée Bonnard est au Cannet, juste au-dessus de Cannes.'),
       ('Quels musées sont ouverts le lundi près de Cannes'+N+'?','Le lundi, le musée des Explorations du Monde, le musée Bonnard et le musée Picasso d’Antibes sont fermés : préférez une visite de parfumerie à Grasse.'),
       ('Le bateau pour les îles de Lérins part-il quand il pleut'+N+'?','Les traversées peuvent être annulées par gros temps : vérifiez auprès de la compagnie avant d’aller au port.')],
  cards_t='Nos guides de Cannes', cards=[dict(href='cote-d-azur/cannes/',photo='cannes',name='Cannes',txt='Croisette, Suquet et îles.'),dict(href='cote-d-azur/grasse/',photo='grasse',name='Grasse',txt='Parfumeries et ateliers.'),dict(href='idees/que-faire-a-nice-quand-il-pleut/',photo='musee-chagall',name='Nice quand il pleut',txt='Chagall, Matisse et Monaco.')]),
 en=dict(path='ideas/cannes-rainy-day', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Cannes on a rainy day',
  title='Things to Do in Cannes When It Rains: 6 Ideas',
  desc='Rain in Cannes: Explorations du Monde museum (€6.50), covered Forville market, Bonnard museum in Le Cannet, Grasse and Picasso in Antibes by train. Hours.',
  h1='Things to do in Cannes when it rains',
  lead='A museum on Le Suquet, a covered market, Bonnard in Le Cannet, the perfumers of Grasse: six ideas for a rainy day in Cannes, with opening hours.',
  body=cannes('en'), book_lead='A few tours to book in and around Cannes.',
  faq=[('What can I do in Cannes on a rainy day?','Visit the Explorations du Monde museum on Le Suquet, browse the covered Forville market, see the Bonnard museum in Le Cannet, or take the train to Grasse (perfume houses) or Antibes (Picasso Museum).'),
       ('Are there museums in Cannes?','Yes: the Musée des Explorations du Monde, formerly the Musée de la Castre, at the top of Le Suquet (€6.50, free under 18, closed on Mondays from October to March). The Bonnard museum is in Le Cannet, just above Cannes.'),
       ('Which museums are open on Mondays near Cannes?','On Mondays the Explorations du Monde museum, the Bonnard museum and the Picasso Museum in Antibes are closed: go for a perfume house tour in Grasse instead.'),
       ('Do boats to the Lérins Islands run in the rain?','Crossings can be cancelled in rough weather: check with the boat company before going to the port.')],
  cards_t='Our Cannes guides', cards=[dict(href='french-riviera/cannes/',photo='cannes',name='Cannes',txt='Croisette, Le Suquet and the islands.'),dict(href='french-riviera/grasse/',photo='grasse',name='Grasse',txt='Perfume houses and workshops.'),dict(href='ideas/nice-rainy-day/',photo='musee-chagall',name='Nice on a rainy day',txt='Chagall, Matisse and Monaco.')]))
PN=dict(photo='musee-chagall', og='musee-chagall', date='2026-12-05',
 acts=[({'fr':'cote-d-azur/musee-chagall','en':'french-riviera/musee-chagall'},0),({'fr':'cote-d-azur/musee-oceanographique','en':'french-riviera/musee-oceanographique'},0),({'fr':'cote-d-azur/nice','en':'french-riviera/nice'},0)],
 fr=dict(path='idees/que-faire-a-nice-quand-il-pleut', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='Nice quand il pleut',
  title='Que faire à Nice quand il pleut : musées et idées',
  desc='Pluie à Nice : musée Chagall (10 €, fermé le mardi), musée Matisse, Vieux-Nice, Musée océanographique de Monaco et Picasso à Antibes en train. Horaires.',
  h1='Que faire à Nice quand il pleut',
  lead='Chagall et Matisse à Cimiez, les ruelles du Vieux-Nice, l’aquarium de Monaco à quelques minutes de train : de quoi remplir une journée de pluie à Nice.',
  body=nice('fr'), book_lead='Quelques visites à réserver à Nice et autour.',
  faq=[('Que faire à Nice un jour de pluie'+N+'?','Visiter les musées Chagall et Matisse à Cimiez, se promener dans les ruelles du Vieux-Nice, ou prendre le train pour le Musée océanographique de Monaco ou le musée Picasso d’Antibes.'),
       ('Quel jour les musées de Nice sont-ils fermés'+N+'?','Les musées Chagall et Matisse ferment le mardi. Le musée Picasso d’Antibes ferme le lundi.'),
       ('Combien coûte le musée Chagall'+N+'?','10 € plein tarif hors exposition, 12 € pendant les expositions, gratuit le premier dimanche du mois.'),
       ('Que faire avec des enfants à Nice quand il pleut'+N+'?','Le Musée océanographique de Monaco, à quelques minutes de train : aquariums et grandes salles, environ 2 heures de visite.')],
  cards_t='Nos guides de Nice', cards=[dict(href='cote-d-azur/nice/',photo='nice',name='Nice',txt='Vieux-Nice, Promenade et musées.'),dict(href='cote-d-azur/musee-matisse/',photo='musee-matisse',name='Musée Matisse',txt='À Cimiez, 12 €.'),dict(href='idees/que-faire-a-cannes-quand-il-pleut/',photo='le-suquet',name='Cannes quand il pleut',txt='Musées, marché et Grasse.')]),
 en=dict(path='ideas/nice-rainy-day', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Nice on a rainy day',
  title='Things to Do in Nice When It Rains: Museums',
  desc='Rain in Nice: Chagall Museum (€10, closed Tuesdays), Matisse Museum, Old Nice, Monaco’s Oceanographic Museum and Picasso in Antibes by train. Opening hours.',
  h1='Things to do in Nice when it rains',
  lead='Chagall and Matisse in Cimiez, the lanes of Old Nice, Monaco’s aquarium a few minutes away by train: how to fill a rainy day in Nice.',
  body=nice('en'), book_lead='A few tours to book in and around Nice.',
  faq=[('What can I do in Nice on a rainy day?','Visit the Chagall and Matisse museums in Cimiez, wander the lanes of Old Nice, or take the train to Monaco’s Oceanographic Museum or the Picasso Museum in Antibes.'),
       ('Which day are Nice museums closed?','The Chagall and Matisse museums close on Tuesdays. The Picasso Museum in Antibes closes on Mondays.'),
       ('How much is the Chagall Museum?','€10 full price outside exhibitions, €12 during exhibitions, free on the first Sunday of the month.'),
       ('What can kids do in Nice when it rains?','Monaco’s Oceanographic Museum, a few minutes away by train: aquariums and grand halls, about 2 hours.')],
  cards_t='Our Nice guides', cards=[dict(href='french-riviera/nice/',photo='nice',name='Nice',txt='Old Nice, the Promenade and museums.'),dict(href='french-riviera/musee-matisse/',photo='musee-matisse',name='Matisse Museum',txt='In Cimiez, €12.'),dict(href='ideas/cannes-rainy-day/',photo='le-suquet',name='Cannes on a rainy day',txt='Museums, market and Grasse.')]))
for P in (PC,PN):
    for l in ('fr','en'):
        assert len(P[l]['title'])<=58,(l,len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,len(P[l]['desc']),P[l]['desc'])
for P in (PC,PN):
    for l in ('fr','en'): print(build(P,l))
