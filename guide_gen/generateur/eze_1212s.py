# « Comment aller de Nice à Èze » (bus 82, train + bus 83 ou sentier Nietzsche), FR+EN (12/12/2026, passage de 19 h 47).
# Sources relevées le 12/12/2026 :
#  transitapp.com « bus 82 – Lignes d'Azur – Nice » (horaire du dim. 13/12/2026) : Vauban → Plateau de la Justice, 27 arrêts ~30 min ;
#   Vauban 8 h 30 → « Eze village » 8 h 55 (~25 min), puis Col d'Èze ; un départ toutes les 45 à 75 min.
#  transitapp.com « bus 83 » (horaire relevé le 11/10/2026) : Gare Èze → Èze village ~21 min, un départ toutes les 75 min environ.
#  sncf-connect.com « trajet Nice – Èze » (horaire du dim. 13/12/2026) : 63 trains/j, 9 min mini, 11 min en moyenne ; prix non affiché → non écrit.
#  explorenicecotedazur.com « Bus et tram » (màj 2/12/2026) : ticket Lignes d'Azur 1,70 €.
#  zou.maregionsud.fr fiche ligne 602 (été 2026) : Nice Vauban – Villefranche – Col de Villefranche – Èze Village – Cap-d'Ail – Monaco ; horaires d'hiver non lus → « vérifiez ».
#  Repris des pages du guide (nov. 2026) : jardin d'Èze 10 €/6 € (12-17 ans, étudiants), gratuit < 12 ans, 9 h-16 h 30 de novembre à mars ;
#   parkings Colette et Figuiera, parking de l'Oppidum au col d'Èze + navette gratuite toutes les 15 min ; sentier Nietzsche 2,1 km, 400 m, 1 h 30 montée / 45 min descente,
#   départ à 200 m à l'est de la gare d'Èze-sur-Mer.
#  Service annuel SNCF : nouveaux horaires le dimanche 13/12/2026.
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
        E='../../cote-d-azur/eze/'; S='../../cote-d-azur/sentier-nietzsche/'
        return (
 f'<p>Le village perché d’<a href="{E}">Èze</a> est à une demi-heure de Nice, entre la mer et la Moyenne Corniche. Sans voiture, deux solutions{N}: le bus 82, qui monte directement au village, ou le train jusqu’à la gare d’Èze-sur-Mer, au bord de l’eau, puis le bus 83 ou le <a href="{S}">sentier Nietzsche</a>. Voici les durées, les prix et les horaires d’hiver du jardin d’Èze.</p>'
 f'\n<h2>Les solutions en un coup d’œil</h2><table class="tbl"><thead><tr><th>Comment</th><th>Départ</th><th>Durée</th><th>Prix</th></tr></thead><tbody>'
 f'<tr><td>Bus 82 (Lignes d’Azur)</td><td>Vauban, à Nice</td><td>environ 25{N}min jusqu’à «{N}Eze village{N}»</td><td>1,70{N}€ le ticket</td></tr>'
 f'<tr><td>Train TER + bus 83</td><td>gare de Nice</td><td>10{N}min de train, puis une vingtaine de minutes de bus</td><td>billet TER + ticket de bus</td></tr>'
 f'<tr><td>Train TER + sentier Nietzsche</td><td>gare de Nice</td><td>10{N}min de train, puis 1{N}h{N}30 de montée</td><td>billet TER</td></tr></tbody></table>'
 f'\n<h2>Le bus 82, le plus direct</h2><ul>'
 f'<li><strong>Départ{N}:</strong> arrêt Vauban, à Nice. Le bus monte par la Moyenne Corniche et le col de Villefranche.</li>'
 f'<li><strong>Arrêt{N}:</strong> «{N}Eze village{N}», au pied du vieux village, environ 25{N}minutes après Vauban. Le bus continue ensuite vers le col d’Èze.</li>'
 f'<li><strong>Fréquence{N}:</strong> un bus toutes les 45 à 75{N}minutes environ. Notez l’heure du retour en arrivant.</li>'
 f'<li><strong>Prix{N}:</strong> un ticket Lignes d’Azur, 1,70{N}€.</li></ul>'
 f'<p>La ligne ZOU{N}! 602 Nice – Monaco passe aussi par Èze village (Vauban, Villefranche, col de Villefranche, Èze, Cap-d’Ail, Monaco){N}: vérifiez ses horaires d’hiver avant de compter dessus.</p>'
 f'\n<h2>Le train jusqu’à Èze-sur-Mer</h2><ul>'
 f'<li><strong>Trajet{N}:</strong> une dizaine de minutes en TER sur la ligne Nice – Monaco – Vintimille, avec une soixantaine de trains par jour.</li>'
 f'<li><strong>Arrivée{N}:</strong> la gare d’Èze est au bord de la mer, 400{N}mètres sous le village.</li>'
 f'<li><strong>Pour monter au village{N}:</strong> le bus 83 part de la gare et rejoint «{N}Eze village{N}» en une vingtaine de minutes, environ toutes les heures et quart.</li>'
 f'<li><strong>Ou à pied{N}:</strong> le <a href="{S}">sentier Nietzsche</a> démarre à 200{N}mètres à l’est de la gare{N}: 2,1{N}km, 400{N}mètres de dénivelé, environ 1{N}h{N}30 de montée raide et caillouteuse, 45{N}minutes à la descente.</li></ul>'
 f'\n<h2>Notre itinéraire pour une journée</h2><ul>'
 f'<li><strong>Le matin{N}:</strong> bus 82 depuis Vauban, pour arriver au village avant 10{N}h, avant les excursions en car.</li>'
 f'<li><strong>Sur place{N}:</strong> les ruelles, l’église Notre-Dame-de-l’Assomption et le jardin d’Èze au sommet, pour la vue sur le Cap-Ferrat.</li>'
 f'<li><strong>L’après-midi{N}:</strong> descente par le sentier Nietzsche (45{N}minutes) jusqu’à la gare d’Èze-sur-Mer, puis retour à Nice en train.</li></ul>'
 f'\n<h2>Le jardin d’Èze en hiver</h2><table class="tbl"><tbody>'
 f'<tr><td>Horaires (novembre à mars)</td><td>tous les jours, 9{N}h-16{N}h{N}30</td></tr>'
 f'<tr><td>Prix</td><td>10{N}€{N}; 6{N}€ de 12 à 17{N}ans et pour les étudiants{N}; gratuit avant 12{N}ans</td></tr>'
 f'<tr><td>Le village</td><td>accès libre{N}; seul le jardin est payant</td></tr></tbody></table>'
 f'\n<h2>En voiture{N}: où se garer</h2><p>Les places Colette et Figuiera sont à moins de 200{N}mètres du village, mais vite pleines. Le parking de l’Oppidum, au col d’Èze, est relié au village par une navette gratuite toutes les 15{N}minutes.</p>'
 f'\n<h2>Bon à savoir</h2><ul>'
 f'<li>Les horaires des trains changent avec le <strong>service annuel du 13{N}décembre</strong>{N}: vérifiez votre trajet et l’heure du dernier train sur SNCF Connect le jour même.</li>'
 f'<li>Vous continuez vers Monaco{N}? Voir <a href="../nice-monaco-train-bus/">comment aller de Nice à Monaco en train ou en bus</a>. Vers Villefranche et la villa Ephrussi{N}: <a href="../nice-villefranche-cap-ferrat/">de Nice à Villefranche et au Cap-Ferrat</a>.</li>'
 f'<li>Un jour de pluie{N}? Voir <a href="../que-faire-a-nice-quand-il-pleut/">que faire à Nice quand il pleut</a>.</li></ul>'
 f'<p class="maj">Bus 82 et 83 relevés le 12{N}décembre 2026 (horaires du 13{N}décembre pour le 82, de l’automne 2026 pour le 83){N}; trains relevés le 12{N}décembre 2026 sur SNCF Connect{N}; prix du ticket relevé sur le site de l’office de tourisme Nice Côte d’Azur (décembre 2026){N}; jardin, parkings et sentier relevés en novembre 2026. Ils peuvent changer, vérifiez avant de partir.</p>')
    E='../../french-riviera/eze/'; S='../../french-riviera/sentier-nietzsche/'
    return (
 f'<p>The hilltop village of <a href="{E}">Èze</a> is half an hour from Nice, between the sea and the Moyenne Corniche. Without a car you have two options: bus 82, which climbs straight to the village, or the train to Èze-sur-Mer station by the sea, then bus 83 or the <a href="{S}">Nietzsche path</a>. Here are the journey times, fares and the winter hours of the Jardin d’Èze.</p>'
 '\n<h2>Your options at a glance</h2><table class="tbl"><thead><tr><th>How</th><th>From</th><th>Time</th><th>Fare</th></tr></thead><tbody>'
 '<tr><td>Bus 82 (Lignes d’Azur)</td><td>Vauban, Nice</td><td>about 25 min to “Eze village”</td><td>€1.70 ticket</td></tr>'
 '<tr><td>TER train + bus 83</td><td>Nice station</td><td>10 min by train, then about 20 min by bus</td><td>train ticket + bus ticket</td></tr>'
 '<tr><td>TER train + Nietzsche path</td><td>Nice station</td><td>10 min by train, then a 1 h 30 climb</td><td>train ticket</td></tr></tbody></table>'
 '\n<h2>Bus 82, the most direct</h2><ul>'
 '<li><strong>Departure:</strong> the Vauban stop in Nice. The bus climbs via the Moyenne Corniche and the Col de Villefranche.</li>'
 '<li><strong>Stop:</strong> “Eze village”, at the foot of the old village, about 25 minutes from Vauban. The bus then carries on to the Col d’Èze.</li>'
 '<li><strong>Frequency:</strong> roughly one bus every 45 to 75 minutes. Note the time of your return bus when you arrive.</li>'
 '<li><strong>Fare:</strong> one Lignes d’Azur ticket, €1.70.</li></ul>'
 '<p>The ZOU! 602 Nice – Monaco bus also stops at Èze village (Vauban, Villefranche, Col de Villefranche, Èze, Cap-d’Ail, Monaco): check its winter timetable before relying on it.</p>'
 '\n<h2>The train to Èze-sur-Mer</h2><ul>'
 '<li><strong>Journey:</strong> about ten minutes by TER on the Nice – Monaco – Ventimiglia line, with around sixty trains a day.</li>'
 '<li><strong>Arrival:</strong> Èze station is by the sea, 400 metres below the village.</li>'
 '<li><strong>Up to the village:</strong> bus 83 leaves from the station and reaches “Eze village” in about twenty minutes, roughly every 75 minutes.</li>'
 '<li><strong>Or on foot:</strong> the <a href="'+S+'">Nietzsche path</a> starts 200 metres east of the station: 2.1 km, 400 metres of climbing, about 1 h 30 up a steep, stony trail, 45 minutes down.</li></ul>'
 '\n<h2>Our plan for a day</h2><ul>'
 '<li><strong>Morning:</strong> bus 82 from Vauban, to reach the village before 10 am, ahead of the coach tours.</li>'
 '<li><strong>In the village:</strong> the lanes, the Notre-Dame-de-l’Assomption church and the Jardin d’Èze at the top, for the view over Cap-Ferrat.</li>'
 '<li><strong>Afternoon:</strong> walk down the Nietzsche path (45 minutes) to Èze-sur-Mer station, then take the train back to Nice.</li></ul>'
 '\n<h2>The Jardin d’Èze in winter</h2><table class="tbl"><tbody>'
 '<tr><td>Hours (November to March)</td><td>daily, 9 am-4.30 pm</td></tr>'
 '<tr><td>Prices</td><td>€10; €6 for ages 12 to 17 and students; free under 12</td></tr>'
 '<tr><td>The village</td><td>free to wander; only the garden charges admission</td></tr></tbody></table>'
 '\n<h2>By car: where to park</h2><p>The Colette and Figuiera car parks are less than 200 metres from the village but fill up fast. The Oppidum car park at the Col d’Èze is linked to the village by a free shuttle every 15 minutes.</p>'
 '\n<h2>Good to know</h2><ul>'
 '<li>Train times change with the <strong>new SNCF timetable on 13 December</strong>: check your journey and the last train on SNCF Connect on the day.</li>'
 '<li>Heading on to Monaco? See <a href="../nice-to-monaco-train-bus/">how to get from Nice to Monaco by train or bus</a>. To Villefranche and the Villa Ephrussi: <a href="../nice-to-villefranche-cap-ferrat/">Nice to Villefranche and Cap-Ferrat</a>.</li>'
 '<li>Rainy day? See <a href="../nice-rainy-day/">what to do in Nice when it rains</a>.</li></ul>'
 '<p class="maj">Buses 82 and 83 checked on 12 December 2026 (13 December timetable for the 82, autumn 2026 for the 83); trains checked on 12 December 2026 on SNCF Connect; ticket price checked on the Nice Côte d’Azur tourist office website (December 2026); garden, car parks and path checked in November 2026. They may change, check before you go.</p>')

P=dict(photo='eze', og='eze', date='2026-12-12', acts=[],
 fr=dict(path='idees/nice-eze-bus-train', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De Nice à Èze',
  title='Comment aller de Nice à Èze en bus ou en train',
  desc='Bus 82 depuis Vauban (25 min, 1,70 €), ou train jusqu’à Èze-sur-Mer puis bus 83 ou sentier Nietzsche. Horaires d’hiver du jardin et parkings.',
  h1='Comment aller de Nice à Èze en bus ou en train',
  lead='Le bus 82 jusqu’au village, le train et le sentier Nietzsche, les prix et le jardin d’Èze en hiver.',
  body=body('fr'), book_lead='Excursions à Èze et Monaco au départ de Nice.',
  faq=[('Comment aller de Nice à Èze village en bus'+N+'?','Prenez le bus 82 des Lignes d’Azur à l’arrêt Vauban : il monte par la Moyenne Corniche et dépose à l’arrêt « Eze village » en 25 minutes environ, pour un ticket à 1,70 €. Il passe toutes les 45 à 75 minutes environ.'),
       ('Peut-on aller à Èze en train'+N+'?','Oui, jusqu’à la gare d’Èze-sur-Mer, au bord de la mer, en une dizaine de minutes depuis Nice. Pour monter au village, 400 mètres plus haut, prenez le bus 83 (une vingtaine de minutes) ou le sentier Nietzsche (environ 1 h 30 de montée).'),
       ('Le village d’Èze est-il payant'+N+'?','Non, le village est en accès libre. Seul le jardin d’Èze, au sommet, est payant : 10 €, 6 € de 12 à 17 ans et pour les étudiants, gratuit avant 12 ans.'),
       ('Quels sont les horaires du jardin d’Èze en hiver'+N+'?','De novembre à mars, il est ouvert tous les jours de 9 h à 16 h 30 (relevé en novembre 2026).')],
  cards_t='Nos guides autour d’Èze', cards=[dict(href='cote-d-azur/eze/',photo='eze',name='Èze',txt='Le village perché et son jardin.'),dict(href='cote-d-azur/sentier-nietzsche/',photo='sentier-nietzsche',name='Le sentier Nietzsche',txt='De la mer au village, 400 mètres plus haut.'),dict(href='cote-d-azur/monaco/',photo='monaco',name='Monaco',txt='Le Rocher, le port et Monte-Carlo.')]),
 en=dict(path='ideas/nice-to-eze-bus-train', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Nice to Èze',
  title='How to Get from Nice to Èze by Bus or Train',
  desc='Bus 82 from Vauban (25 min, €1.70), or the train to Èze-sur-Mer then bus 83 or the Nietzsche path. Winter garden hours and parking.',
  h1='How to get from Nice to Èze by bus or train',
  lead='Bus 82 to the village, the train and the Nietzsche path, fares and the Jardin d’Èze in winter.',
  body=body('en'), book_lead='Èze and Monaco tours from Nice.',
  faq=[('How do I get from Nice to Èze village by bus?','Take Lignes d’Azur bus 82 from the Vauban stop: it climbs via the Moyenne Corniche and stops at “Eze village” in about 25 minutes, for a €1.70 ticket. It runs roughly every 45 to 75 minutes.'),
       ('Can you get to Èze by train?','Yes, to Èze-sur-Mer station by the sea, about ten minutes from Nice. To reach the village 400 metres above, take bus 83 (about twenty minutes) or the Nietzsche path (about 1 h 30 uphill).'),
       ('Do you have to pay to visit Èze?','No, the village is free to wander. Only the Jardin d’Èze at the top charges admission: €10, €6 for ages 12 to 17 and students, free under 12.'),
       ('What are the Jardin d’Èze winter opening hours?','From November to March it is open daily from 9 am to 4.30 pm (checked in November 2026).')],
  cards_t='Our guides around Èze', cards=[dict(href='french-riviera/eze/',photo='eze',name='Èze',txt='The hilltop village and its garden.'),dict(href='french-riviera/sentier-nietzsche/',photo='sentier-nietzsche',name='The Nietzsche path',txt='From the sea to the village, 400 metres up.'),dict(href='french-riviera/monaco/',photo='monaco',name='Monaco',txt='The Rock, the harbour and Monte-Carlo.')]))
for l in ('fr','en'):
    assert len(P[l]['title'])<=58,(l,len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,len(P[l]['desc']))
    out=build(P,l); print(out)
    c=card_from(l,'cote-d-azur/eze' if l=='fr' else 'french-riviera/eze',['eze-l12561','d478-88256P3'],'idees-nice-eze-bus-train' if l=='fr' else 'ideas-nice-to-eze-bus-train',
        'Activités à Èze et Monaco' if l=='fr' else 'Things to do in Èze and Monaco',
        'Visites du village, excursions Èze et Monaco en petit groupe au départ de Nice.' if l=='fr' else 'Village tours and small-group Èze and Monaco trips from Nice.',
        ['Voir les activités à Èze','Èze et Monaco en petit groupe'] if l=='fr' else ['See activities in Èze','Èze and Monaco small-group tour'])
    t=open(out).read(); t=re.sub(r'(<ul class="acts">.*?)(</ul>)',lambda m:m.group(1)+c+m.group(2),t,count=1,flags=re.S); open(out,'w').write(t)
