# « Comment aller de Nice à Saint-Paul-de-Vence sans voiture » (train jusqu'à Cagnes-sur-Mer + bus ZOU! 655), FR+EN (13/12/2026, passage de 1 h 47).
# Sources relevées le 13/12/2026 :
#  zou.maregionsud.fr « Fiches horaires Alpes-Maritimes » : la ligne 400 Nice–Vence n'y figure plus ; ligne 655 Cagnes-sur-Mer – Vence par Saint-Paul (Proximité),
#   fiche « zou06_ligne655_cagnes_vence_juillet2025 » (publiée dans le dossier 2026-06) : arrêts Cagnes Gare, La Colle, Saint-Paul Village, Fondation Maeght, Vence Halte routière ;
#   départs de Cagnes Gare lun.-ven. 6 h 35-20 h 45 (« un départ toutes les 30 min » sur une partie de la journée), sam. 17 départs 7 h 40-19 h 30 (~toutes les 45 min) ;
#   ex. 6 h 35 Cagnes → 7 h 02 Saint-Paul Village (~27 min) ; dimanche/fériés : tableau propre (non lu en entier) → « vérifiez » ; prix non affiché → non écrit.
#  sncf-connect.com « horaires Nice → Cagnes-sur-Mer » (dim. 13/12/2026) : 69 trains/j, 6 min mini, 8 min en moyenne, dernier départ 22 h 30 ; prix non affiché.
#  cotedazurfrance.fr (CRT) + explorenicecotedazur.com (màj 4/03/2026) : Fondation Maeght tous les jours 10 h-18 h (19 h juillet-août), 18 € / 14 € réduit, gratuit < 16 ans ;
#   exposition Marco Del Re « Les fresques de la Salle Pleyel » 5/12/2026-13/06/2027 (CRT).
import sys,re; sys.path.insert(0,'/tmp/g')
from winter_gen import build
N='\xa0'
SVG='<svg class="bk__i" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 8a2 2 0 0 0 2-2h14a2 2 0 0 0 2 2v2a2 2 0 0 0 0 4v2a2 2 0 0 0-2 2H5a2 2 0 0 0-2-2v-2a2 2 0 0 0 0-4z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="M14 7v10" stroke="currentColor" stroke-width="2" stroke-dasharray="2 2"/></svg>'
def card_from(l, page, keys, tag, title, desc, labels):
    """Carte construite avec des liens partenaires DÉJÀ présents sur la page du lieu."""
    root=('/home/claude/clicandsite-guide/' if l=='fr' else '/home/claude/clicandsite-guide-en/')
    src=open(root+page+'/index.html').read()
    links=sorted(set(re.findall(r'href="(https://www\.(?:viator|getyourguide)\.[^"]+)"',src)))
    us=[[x for x in links if k in x][0] for k in keys]
    fix=lambda u: re.sub(r'(cmp|campaign)=clicandsite-(fr|en)-[a-z0-9-]+',lambda m:m.group(1)+'=clicandsite-%s-%s'%(l,tag),u)
    btn=''
    for u,lab in zip(us,labels):
        cls='gyg' if 'getyourguide' in u else 'via'
        btn+=f'<a class="bk bk--{cls}" href="{fix(u)}" rel="sponsored nofollow noopener" target="_blank">{SVG if cls=="gyg" else ""}{lab}</a>'
    return f'<li class="act">\n  <h3 class="act__t">{title}</h3><p class="act__d">{desc}</p>\n  <p class="act__btns">{btn}</p>\n</li>'
def body(l):
    if l=='fr':
        S='../../cote-d-azur/saint-paul-de-vence/'
        return (
 f'<p>Le village de <a href="{S}">Saint-Paul-de-Vence</a> est à une vingtaine de kilomètres de Nice, sur les collines au-dessus de Cagnes-sur-Mer. Il n’y a plus de bus direct depuis Nice{N}: l’ancienne ligne 400 Nice – Vence ne figure plus dans les fiches horaires de la Région. La solution la plus simple est le train jusqu’à Cagnes-sur-Mer, puis le bus ZOU{N}! 655, qui monte au village et à la Fondation Maeght.</p>'
 f'\n<h2>Le trajet en un coup d’œil</h2><table class="tbl"><thead><tr><th>Étape</th><th>Départ</th><th>Durée</th><th>Fréquence</th></tr></thead><tbody>'
 f'<tr><td>Train TER</td><td>gare de Nice-Ville</td><td>8{N}min en moyenne jusqu’à Cagnes-sur-Mer</td><td>près de 70 trains par jour</td></tr>'
 f'<tr><td>Bus ZOU{N}! 655</td><td>Cagnes Gare</td><td>une demi-heure environ jusqu’à Saint-Paul Village</td><td>environ toutes les 30{N}min en semaine, toutes les 45{N}min le samedi</td></tr></tbody></table>'
 f'<p>Comptez <strong>trois quarts d’heure à une heure</strong> de porte à porte, selon l’attente à Cagnes.</p>'
 f'\n<h2>Étape 1{N}: le train de Nice à Cagnes-sur-Mer</h2><ul>'
 f'<li><strong>Trajet{N}:</strong> de 6 à 8{N}minutes en TER sur la ligne Nice – Cannes, avec 69 trains le dimanche 13{N}décembre.</li>'
 f'<li><strong>Dernier train{N}:</strong> le dernier départ de Nice vers Cagnes est à 22{N}h{N}30 ce jour-là. Pour le retour, vérifiez l’heure sur SNCF Connect.</li>'
 f'<li><strong>À Cagnes{N}:</strong> le bus 655 part devant la gare (arrêt «{N}Cagnes Gare{N}»).</li></ul>'
 f'\n<h2>Étape 2{N}: le bus ZOU{N}! 655 jusqu’au village</h2><ul>'
 f'<li><strong>Itinéraire{N}:</strong> Cagnes Gare, La Colle-sur-Loup, Saint-Paul Village, Fondation Maeght, puis Vence.</li>'
 f'<li><strong>Durée{N}:</strong> une demi-heure environ (par exemple 6{N}h{N}35 à Cagnes, 7{N}h{N}02 à Saint-Paul Village).</li>'
 f'<li><strong>Fréquence{N}:</strong> du lundi au vendredi, premier départ de Cagnes à 6{N}h{N}35, dernier à 20{N}h{N}45, avec un bus toutes les 30{N}minutes environ{N}; le samedi, 17 départs de 7{N}h{N}40 à 19{N}h{N}30. Le dimanche et les jours fériés, l’horaire est différent{N}: vérifiez-le sur la fiche de la ligne.</li>'
 f'<li><strong>Billet{N}:</strong> sur le site ou l’application ZOU{N}!, ou aux guichets ZOU{N}! de Nice et de Grasse.</li>'
 f'<li><strong>Retour{N}:</strong> notez l’heure du dernier bus en arrivant{N}; il quitte Saint-Paul plus tôt le samedi qu’en semaine.</li></ul>'
 f'\n<h2>La Fondation Maeght en hiver</h2><table class="tbl"><tbody>'
 f'<tr><td>Horaires</td><td>tous les jours, 10{N}h-18{N}h (19{N}h en juillet et août)</td></tr>'
 f'<tr><td>Prix</td><td>18{N}€{N}; tarif réduit 14{N}€{N}; gratuit avant 16{N}ans</td></tr>'
 f'<tr><td>Exposition</td><td>Marco Del Re, «{N}Les fresques de la Salle Pleyel{N}», du 5{N}décembre 2026 au 13{N}juin 2027</td></tr>'
 f'<tr><td>Arrêt de bus</td><td>«{N}Fondation Maeght{N}», sur la ligne 655</td></tr></tbody></table>'
 f'<p>Le village lui-même est en accès libre{N}: remparts, rue Grande et galeries, tombe de Marc Chagall au cimetière.</p>'
 f'\n<h2>Notre itinéraire pour une journée</h2><ul>'
 f'<li><strong>Le matin{N}:</strong> train vers Cagnes, puis bus 655 jusqu’à l’arrêt Fondation Maeght, pour la visiter dès 10{N}h.</li>'
 f'<li><strong>Le midi{N}:</strong> descente à pied vers le village, quelques minutes plus bas.</li>'
 f'<li><strong>L’après-midi{N}:</strong> le tour des remparts et la rue Grande, puis le bus de retour vers Cagnes avant la nuit.</li></ul>'
 f'\n<h2>Bon à savoir</h2><ul>'
 f'<li>Les horaires des trains changent avec le <strong>service annuel du 13{N}décembre</strong>{N}: vérifiez votre trajet le jour même.</li>'
 f'<li>Saint-Paul et Èze sont sur deux lignes différentes{N}: pour Èze, voir <a href="../nice-eze-bus-train/">comment aller de Nice à Èze en bus ou en train</a>. Vers Antibes{N}: <a href="../nice-antibes-train/">de Nice à Antibes en train</a>.</li>'
 f'<li>Un jour de pluie{N}? Voir <a href="../que-faire-a-nice-quand-il-pleut/">que faire à Nice quand il pleut</a>.</li></ul>'
 f'<p class="maj">Bus 655 relevé le 13{N}décembre 2026 sur la fiche horaire ZOU{N}! de la Région Sud{N}; trains relevés le 13{N}décembre 2026 sur SNCF Connect{N}; Fondation Maeght relevée en décembre 2026 (office de tourisme Nice Côte d’Azur et Côte d’Azur France). Ils peuvent changer, vérifiez avant de partir.</p>')
    S='../../french-riviera/saint-paul-de-vence/'
    return (
 f'<p>The village of <a href="{S}">Saint-Paul-de-Vence</a> is about twenty kilometres from Nice, in the hills above Cagnes-sur-Mer. There is no longer a direct bus from Nice: the old line 400 Nice – Vence no longer appears in the Region’s timetables. The simplest way is the train to Cagnes-sur-Mer, then ZOU! bus 655, which climbs to the village and the Fondation Maeght.</p>'
 '\n<h2>The journey at a glance</h2><table class="tbl"><thead><tr><th>Leg</th><th>From</th><th>Time</th><th>Frequency</th></tr></thead><tbody>'
 '<tr><td>TER train</td><td>Nice-Ville station</td><td>8 min on average to Cagnes-sur-Mer</td><td>nearly 70 trains a day</td></tr>'
 '<tr><td>ZOU! bus 655</td><td>Cagnes Gare</td><td>about half an hour to Saint-Paul Village</td><td>about every 30 min on weekdays, every 45 min on Saturdays</td></tr></tbody></table>'
 '<p>Allow <strong>45 minutes to an hour</strong> door to door, depending on the wait in Cagnes.</p>'
 '\n<h2>Step 1: the train from Nice to Cagnes-sur-Mer</h2><ul>'
 '<li><strong>Journey:</strong> 6 to 8 minutes by TER on the Nice – Cannes line, with 69 trains on Sunday 13 December.</li>'
 '<li><strong>Last train:</strong> the last departure from Nice to Cagnes is at 10.30 pm that day. For the way back, check on SNCF Connect.</li>'
 '<li><strong>In Cagnes:</strong> bus 655 leaves from outside the station (“Cagnes Gare” stop).</li></ul>'
 '\n<h2>Step 2: ZOU! bus 655 to the village</h2><ul>'
 '<li><strong>Route:</strong> Cagnes Gare, La Colle-sur-Loup, Saint-Paul Village, Fondation Maeght, then Vence.</li>'
 '<li><strong>Time:</strong> about half an hour (for example 6.35 am from Cagnes, 7.02 am at Saint-Paul Village).</li>'
 '<li><strong>Frequency:</strong> Monday to Friday, first bus from Cagnes at 6.35 am, last at 8.45 pm, roughly every 30 minutes; on Saturdays, 17 departures from 7.40 am to 7.30 pm. On Sundays and public holidays the timetable is different: check the line’s timetable sheet.</li>'
 '<li><strong>Tickets:</strong> on the ZOU! website or app, or at the ZOU! desks in Nice and Grasse.</li>'
 '<li><strong>Return:</strong> note the time of the last bus when you arrive; it leaves Saint-Paul earlier on Saturdays than on weekdays.</li></ul>'
 '\n<h2>The Fondation Maeght in winter</h2><table class="tbl"><tbody>'
 '<tr><td>Hours</td><td>daily, 10 am-6 pm (7 pm in July and August)</td></tr>'
 '<tr><td>Prices</td><td>€18; reduced €14; free under 16</td></tr>'
 '<tr><td>Exhibition</td><td>Marco Del Re, “Les fresques de la Salle Pleyel”, 5 December 2026 to 13 June 2027</td></tr>'
 '<tr><td>Bus stop</td><td>“Fondation Maeght”, on line 655</td></tr></tbody></table>'
 '<p>The village itself is free to wander: ramparts, Rue Grande and its galleries, and Marc Chagall’s grave in the cemetery.</p>'
 '\n<h2>Our plan for a day</h2><ul>'
 '<li><strong>Morning:</strong> train to Cagnes, then bus 655 to the Fondation Maeght stop, to be there when it opens at 10 am.</li>'
 '<li><strong>Midday:</strong> walk down to the village, a few minutes below.</li>'
 '<li><strong>Afternoon:</strong> the ramparts and Rue Grande, then the bus back to Cagnes before dark.</li></ul>'
 '\n<h2>Good to know</h2><ul>'
 '<li>Train times change with the <strong>new SNCF timetable on 13 December</strong>: check your journey on the day.</li>'
 '<li>Saint-Paul and Èze are on different lines: for Èze, see <a href="../nice-to-eze-bus-train/">how to get from Nice to Èze by bus or train</a>. To Antibes: <a href="../nice-to-antibes-train/">Nice to Antibes by train</a>.</li>'
 '<li>Rainy day? See <a href="../nice-rainy-day/">what to do in Nice when it rains</a>.</li></ul>'
 '<p class="maj">Bus 655 checked on 13 December 2026 on the Région Sud ZOU! timetable sheet; trains checked on 13 December 2026 on SNCF Connect; Fondation Maeght checked in December 2026 (Nice Côte d’Azur tourist office and Côte d’Azur France). They may change, check before you go.</p>')

P=dict(photo='saint-paul-de-vence', og='saint-paul-de-vence', date='2026-12-13', acts=[],
 fr=dict(path='idees/nice-saint-paul-de-vence-bus', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De Nice à Saint-Paul-de-Vence',
  title='Comment aller de Nice à Saint-Paul-de-Vence sans voiture',
  desc='Train jusqu’à Cagnes-sur-Mer (8 min) puis bus ZOU 655 jusqu’au village et à la Fondation Maeght : horaires, fréquences et prix de la Fondation.',
  h1='Comment aller de Nice à Saint-Paul-de-Vence sans voiture',
  lead='Le train jusqu’à Cagnes-sur-Mer, le bus 655 jusqu’au village, et la Fondation Maeght en hiver.',
  body=body('fr'), book_lead='Excursions vers Saint-Paul-de-Vence au départ de Nice.',
  faq=[('Y a-t-il un bus direct de Nice à Saint-Paul-de-Vence'+N+'?','Non. L’ancienne ligne 400 Nice – Vence ne figure plus dans les fiches horaires ZOU ! de la Région. Prenez le train jusqu’à Cagnes-sur-Mer (8 minutes en moyenne), puis le bus ZOU ! 655 jusqu’à l’arrêt Saint-Paul Village, en une demi-heure environ.'),
       ('À quelle fréquence passe le bus 655'+N+'?','Environ toutes les 30 minutes du lundi au vendredi (de 6 h 35 à 20 h 45 au départ de Cagnes Gare) et toutes les 45 minutes le samedi (de 7 h 40 à 19 h 30). Le dimanche et les jours fériés, l’horaire est différent : vérifiez la fiche de la ligne.'),
       ('Quels sont les horaires et prix de la Fondation Maeght'+N+'?','Elle est ouverte tous les jours de 10 h à 18 h (19 h en juillet et août). L’entrée coûte 18 €, 14 € en tarif réduit, gratuit avant 16 ans (relevé en décembre 2026).'),
       ('Combien de temps faut-il pour aller de Nice à Saint-Paul-de-Vence'+N+'?','Entre trois quarts d’heure et une heure sans voiture : 8 minutes de train jusqu’à Cagnes-sur-Mer, l’attente du bus, puis une demi-heure de bus 655.')],
  cards_t='Nos guides autour de Saint-Paul', cards=[dict(href='cote-d-azur/saint-paul-de-vence/',photo='saint-paul-de-vence',name='Saint-Paul-de-Vence',txt='Le village des peintres et la Fondation Maeght.'),dict(href='cote-d-azur/nice/',photo='nice',name='Nice',txt='La Promenade, le Vieux-Nice et le cours Saleya.'),dict(href='cote-d-azur/eze/',photo='eze',name='Èze',txt='L’autre village perché, côté mer.')]),
 en=dict(path='ideas/nice-to-saint-paul-de-vence-bus', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Nice to Saint-Paul-de-Vence',
  title='How to Get from Nice to Saint-Paul-de-Vence Without a Car',
  desc='Train to Cagnes-sur-Mer (8 min), then ZOU bus 655 to the village and the Fondation Maeght: times, frequency and Fondation prices.',
  h1='How to get from Nice to Saint-Paul-de-Vence without a car',
  lead='The train to Cagnes-sur-Mer, bus 655 up to the village, and the Fondation Maeght in winter.',
  body=body('en'), book_lead='Saint-Paul-de-Vence tours from Nice.',
  faq=[('Is there a direct bus from Nice to Saint-Paul-de-Vence?','No. The old line 400 Nice – Vence no longer appears in the Region’s ZOU! timetables. Take the train to Cagnes-sur-Mer (8 minutes on average), then ZOU! bus 655 to the Saint-Paul Village stop, about half an hour.'),
       ('How often does bus 655 run?','Roughly every 30 minutes Monday to Friday (6.35 am to 8.45 pm from Cagnes Gare) and every 45 minutes on Saturdays (7.40 am to 7.30 pm). On Sundays and public holidays the timetable is different: check the line’s timetable sheet.'),
       ('What are the Fondation Maeght opening hours and prices?','It is open daily from 10 am to 6 pm (7 pm in July and August). Admission is €18, €14 reduced, free under 16 (checked in December 2026).'),
       ('How long does it take to get from Nice to Saint-Paul-de-Vence?','Between 45 minutes and an hour without a car: 8 minutes by train to Cagnes-sur-Mer, the wait for the bus, then about half an hour on bus 655.')],
  cards_t='Our guides around Saint-Paul', cards=[dict(href='french-riviera/saint-paul-de-vence/',photo='saint-paul-de-vence',name='Saint-Paul-de-Vence',txt='The painters’ village and the Fondation Maeght.'),dict(href='french-riviera/nice/',photo='nice',name='Nice',txt='The Promenade, Old Nice and the Cours Saleya.'),dict(href='french-riviera/eze/',photo='eze',name='Èze',txt='The other hilltop village, by the sea.')]))
for l in ('fr','en'):
    assert len(P[l]['title'])<=58,(l,len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,len(P[l]['desc']))
    out=build(P,l); print(out)
    c=card_from(l,'cote-d-azur/saint-paul-de-vence' if l=='fr' else 'french-riviera/saint-paul-de-vence',['l91755','d478-a14009'],'idees-nice-saint-paul-de-vence-bus' if l=='fr' else 'ideas-nice-to-saint-paul-de-vence-bus',
        'Activités à Saint-Paul-de-Vence' if l=='fr' else 'Things to do in Saint-Paul-de-Vence',
        'Visites guidées du village et excursions dans les villages perchés au départ de Nice.' if l=='fr' else 'Guided village tours and hilltop-village day trips from Nice.',
        ['Voir les activités à Saint-Paul','Toutes les visites sur Viator'] if l=='fr' else ['See activities in Saint-Paul','All tours on Viator'])
    t=open(out).read(); t=re.sub(r'(<ul class="acts">.*?)(</ul>)',lambda m:m.group(1)+c+m.group(2),t,count=1,flags=re.S); open(out,'w').write(t)
