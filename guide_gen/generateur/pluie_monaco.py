# « Que faire à Monaco quand il pleut » FR+EN (05/12/2026)
# Sources : montecarlosbm.com (salons du casino visitables le matin 10h-13h, dernière entrée 12h15, sans condition d'âge) ;
# cotedazurfrance.fr (Collection de voitures du Prince : 10h-18h, fermée 19/11, 25/12, week-ends de Grand Prix ; 54 route de la Piscine, port Hercule) ;
# nmnm.mc + cotedazurfrance (Villa Paloma : expo Victor Brauner jusqu'au 3/01/2027 ; 6 €, gratuit le dimanche et -26 ans ; Villa Sauber fermée pour travaux) ;
# monaco-tribune nov. 2026 (Grands Appartements du Palais : du 30/03 au 15/10/2026, réouverture au printemps 2027 ; relève 11h55) ; Musée océanographique : page du guide.
import sys; sys.path.insert(0,'/tmp/g')
from winter_gen import build
N=' '
def body(l):
    if l=='fr':
        C='../../cote-d-azur/'
        return (
 f'<p>Il pleut sur la Principauté{N}? Monaco se visite très bien au sec{N}: un grand aquarium, les salons du casino, la collection de voitures du Prince et un musée d’art, le tout à distance de marche ou en bus. Voici l’ordre qui marche, avec les horaires.</p>'
 f'\n<h2>Le programme d’une journée de pluie</h2><ul>'
 f'<li><strong>Le matin, les salons du casino de Monte-Carlo</strong>{N}: ils se visitent de 10{N}h à 13{N}h (dernière entrée à 12{N}h{N}15), sans condition d’âge, avant l’ouverture des salles de jeux. L’atrium est en accès libre toute la journée.</li>'
 f'<li><strong>La <a href="{C}rocher-de-monaco/">relève de la garde</a></strong>, chaque jour à 11{N}h{N}55 devant le palais, si l’averse laisse un répit. Attention{N}: les Grands Appartements du palais sont fermés en hiver et rouvrent au printemps 2027.</li>'
 f'<li><strong>Le <a href="{C}musee-oceanographique/">Musée océanographique</a></strong>, sur le Rocher{N}: aquariums et grandes salles, environ 2{N}heures, 19 à 22{N}€ selon la saison. Le meilleur abri de Monaco, surtout avec des enfants.</li>'
 f'<li><strong>La Collection de voitures du Prince</strong>, sur le port Hercule{N}: plus d’une centaine de voitures, de 10{N}h à 18{N}h, à deux pas du circuit du <a href="{C}grand-prix-de-monaco/">Grand Prix</a>. Fermée le 25{N}décembre.</li>'
 f'<li><strong>La Villa Paloma</strong> (Nouveau Musée National de Monaco), près du <a href="{C}jardin-exotique-monaco/">Jardin exotique</a>{N}: l’exposition Victor Brauner jusqu’au 3{N}janvier 2027. 6{N}€, gratuit le dimanche et pour les moins de 26{N}ans.</li></ul>'
 f'\n<h2>Bon à savoir</h2><p>Monaco est petit{N}: les bus relient le Rocher, le port et Monte-Carlo en quelques minutes, ce qui évite de marcher sous la pluie. Depuis Nice ou Menton, le train arrive en gare souterraine, au sec. Pour la visite complète, voir notre <a href="{C}monaco/">guide de Monaco</a>{N}; s’il pleut aussi à Nice, voir <a href="../que-faire-a-nice-quand-il-pleut/">que faire à Nice quand il pleut</a>.</p>'
 f'<p class="maj">Horaires et tarifs relevés le 5{N}décembre 2026 sur les sites du casino, du Nouveau Musée National de Monaco et de Côte d’Azur France{N}; ils peuvent changer, vérifiez avant de partir.</p>')
    C='../../french-riviera/'
    return (
 '<p>Rain over the Principality? Monaco is easy to enjoy indoors: a great aquarium, the casino’s grand rooms, the Prince’s car collection and an art museum, all within walking distance or a short bus ride. Here is the order that works, with opening hours.</p>'
 '\n<h2>A rainy-day plan</h2><ul>'
 '<li><strong>In the morning, the rooms of the Casino de Monte-Carlo</strong>: open to visitors from 10 am to 1 pm (last entry 12.15 pm), with no age limit, before the gaming rooms open. The atrium is free to enter all day.</li>'
 f'<li><strong>The <a href="{C}rocher-de-monaco/">changing of the guard</a></strong>, daily at 11.55 am outside the palace, if the shower eases. Note that the palace’s State Apartments are closed in winter and reopen in spring 2027.</li>'
 f'<li><strong>The <a href="{C}musee-oceanographique/">Oceanographic Museum</a></strong> on the Rock: aquariums and grand halls, about 2 hours, €19 to €22 depending on the season. Monaco’s best shelter, especially with children.</li>'
 f'<li><strong>The Prince’s Car Collection</strong> on Port Hercule: more than a hundred cars, 10 am to 6 pm, steps from the <a href="{C}grand-prix-de-monaco/">Grand Prix</a> circuit. Closed on 25 December.</li>'
 f'<li><strong>Villa Paloma</strong> (Nouveau Musée National de Monaco), near the <a href="{C}jardin-exotique-monaco/">Exotic Garden</a>: the Victor Brauner exhibition until 3 January 2027. €6, free on Sundays and for under-26s.</li></ul>'
 f'\n<h2>Good to know</h2><p>Monaco is small: buses link the Rock, the port and Monte-Carlo in a few minutes, so you avoid walking in the rain. From Nice or Menton, the train arrives in an underground station, out of the rain. For the full visit, see our <a href="{C}monaco/">Monaco guide</a>; if it is raining in Nice too, see <a href="../nice-rainy-day/">things to do in Nice when it rains</a>.</p>'
 '<p class="maj">Opening hours and prices checked on 5 December 2026 on the websites of the casino, the Nouveau Musée National de Monaco and Côte d’Azur France; they may change, check before you go.</p>')
P=dict(photo='musee-oceanographique', og='musee-oceanographique', date='2026-12-05',
 acts=[({'fr':'cote-d-azur/musee-oceanographique','en':'french-riviera/musee-oceanographique'},0),({'fr':'cote-d-azur/grand-prix-de-monaco','en':'french-riviera/grand-prix-de-monaco'},0)],
 fr=dict(path='idees/que-faire-a-monaco-quand-il-pleut', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='Monaco quand il pleut',
  title='Que faire à Monaco quand il pleut : 5 idées au sec',
  desc='Pluie à Monaco : salons du casino (10 h-13 h), Musée océanographique, voitures du Prince, Villa Paloma (6 €, gratuit le dimanche). Horaires relevés en décembre.',
  h1='Que faire à Monaco quand il pleut',
  lead='Les salons du casino le matin, l’aquarium sur le Rocher, les voitures du Prince et un musée d’art : une journée de pluie à Monaco, dans le bon ordre.',
  body=body('fr'), book_lead='Quelques visites à réserver à Monaco.',
  faq=[('Que faire à Monaco un jour de pluie'+N+'?','Visiter les salons du casino de Monte-Carlo le matin, le Musée océanographique, la Collection de voitures du Prince sur le port Hercule et la Villa Paloma.'),
       ('Peut-on visiter le casino de Monte-Carlo sans jouer'+N+'?','Oui : les salons se visitent le matin, de 10 h à 13 h (dernière entrée à 12 h 15), sans condition d’âge. L’atrium est en accès libre toute la journée.'),
       ('Le palais princier se visite-t-il en hiver'+N+'?','Non : les Grands Appartements ont fermé le 15 octobre 2026 et rouvrent au printemps 2027. La relève de la garde a lieu tous les jours à 11 h 55.'),
       ('Quel musée est gratuit à Monaco'+N+'?','Le Nouveau Musée National de Monaco (Villa Paloma) est gratuit le dimanche et pour les moins de 26 ans ; sinon 6 €.')],
  cards_t='Nos guides de Monaco', cards=[dict(href='cote-d-azur/monaco/',photo='monaco',name='Monaco',txt='Le Rocher, le port et Monte-Carlo.'),dict(href='cote-d-azur/musee-oceanographique/',photo='musee-oceanographique',name='Musée océanographique',txt='Environ 2 heures.'),dict(href='idees/que-faire-a-nice-quand-il-pleut/',photo='musee-chagall',name='Nice quand il pleut',txt='Chagall, Matisse et Monaco.')]),
 en=dict(path='ideas/monaco-rainy-day', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Monaco on a rainy day',
  title='Things to Do in Monaco When It Rains: 5 Ideas',
  desc='Rain in Monaco: casino rooms (10 am–1 pm), Oceanographic Museum, the Prince’s cars, Villa Paloma (€6, free on Sundays). Opening hours checked in December.',
  h1='Things to do in Monaco when it rains',
  lead='The casino rooms in the morning, the aquarium on the Rock, the Prince’s cars and an art museum: a rainy day in Monaco, in the right order.',
  body=body('en'), book_lead='A few tours to book in Monaco.',
  faq=[('What can I do in Monaco on a rainy day?','Visit the rooms of the Casino de Monte-Carlo in the morning, the Oceanographic Museum, the Prince’s Car Collection on Port Hercule and Villa Paloma.'),
       ('Can you visit the Monte-Carlo casino without gambling?','Yes: the rooms are open to visitors in the morning, 10 am to 1 pm (last entry 12.15 pm), with no age limit. The atrium is free to enter all day.'),
       ('Can you visit the Prince’s Palace in winter?','No: the State Apartments closed on 15 October 2026 and reopen in spring 2027. The changing of the guard takes place daily at 11.55 am.'),
       ('Which museum is free in Monaco?','The Nouveau Musée National de Monaco (Villa Paloma) is free on Sundays and for under-26s; otherwise €6.')],
  cards_t='Our Monaco guides', cards=[dict(href='french-riviera/monaco/',photo='monaco',name='Monaco',txt='The Rock, the port and Monte-Carlo.'),dict(href='french-riviera/musee-oceanographique/',photo='musee-oceanographique',name='Oceanographic Museum',txt='About 2 hours.'),dict(href='ideas/nice-rainy-day/',photo='musee-chagall',name='Nice on a rainy day',txt='Chagall, Matisse and Monaco.')]))
for l in ('fr','en'):
    assert len(P[l]['title'])<=58,(l,len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,len(P[l]['desc']))
for l in ('fr','en'): print(build(P,l))
