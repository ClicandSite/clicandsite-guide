# « De Nice à Villefranche-sur-Mer et au Cap-Ferrat sans voiture », FR+EN (10/12/2026, passage de 19 h 47).
# Sources relevées le 10/12/2026 :
#  ter.sncf.com « trajet Nice – Villefranche-sur-mer » : TER Nice-Ville → Villefranche, environ 5 min, 60 allers-retours/j, premier 5 h 50, dernier 22 h 20 ;
#   aller simple plein tarif 3,60 €, 2,60 € avec la carte ZOU ! Malin (valable aussi pour un accompagnant), 1,80 € par personne en mini-groupe ZOU !.
#  ter.sncf.com « trajet Villefranche-sur-mer – Nice » : premier 6 h 36, dernier 23 h 35, mêmes prix.
#  villa-ephrussi.com « Access conditions » : hiver 2/11/2026-31/01/2027 semaine 10 h-16 h 30, week-end et vacances scolaires 10 h-18 h,
#   dernière entrée 30 min avant ; FERMETURE EXCEPTIONNELLE lundi 14/12/2026 ; restaurant le week-end seulement ; bus 15 depuis le port de Nice (~25 min)
#   ou depuis la gare de Beaulieu (~7 min), arrêt « Passable – Rothschild » ; bus 600 arrêt « Pont Saint Jean » + 15 min à pied depuis Monaco/Menton.
#  explorenicecotedazur.com fiche villa : fermetures exceptionnelles 14/12/2026 et 25/12/2026 ; 18 €/12 € (7-17 ans, étudiants < 25 ans), gratuit < 7 ans.
#  provence-alpes-cotedazur.com (màj 21/10/2026) : tarifs 2026 18 €/12 €.
#  Repris des pages du guide (nov.-déc. 2026) : gare de Villefranche au bord de la plage des Marinières ; chapelle Saint-Pierre (Cocteau), rue Obscure,
#   citadelle (entrée libre, jardins en semaine 10-17 h en hiver, musées fermés pour rénovation) ; bus ZOU ! 600 (2,10 € sans contact, 2,50 € espèces,
#   square Normandie-Niemen, Villefranche, Beaulieu) ; sentier du littoral du Cap-Ferrat ; villa Kérylos à Beaulieu près de la gare.
#  Service annuel SNCF : les horaires changent le dimanche 13/12/2026.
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
        V='../../cote-d-azur/villefranche-sur-mer/'; C='../../cote-d-azur/saint-jean-cap-ferrat/'; E='../../cote-d-azur/villa-ephrussi-de-rothschild/'
        return (
 f'<p><a href="{V}">Villefranche-sur-Mer</a> est à cinq minutes de Nice en train, et la <a href="{E}">villa Ephrussi de Rothschild</a>, sur la presqu’île du <a href="{C}">Cap-Ferrat</a>, à une demi-heure en bus. Pas besoin de voiture{N}: voici les trains, les bus, les prix et les horaires d’hiver de la villa, avec une fermeture exceptionnelle à connaître en décembre.</p>'
 f'\n<h2>Les solutions en un coup d’œil</h2><table class="tbl"><thead><tr><th>Pour aller à</th><th>Le plus simple</th><th>Durée</th><th>Prix</th></tr></thead><tbody>'
 f'<tr><td>Villefranche-sur-Mer</td><td>TER depuis la gare Nice-Ville</td><td>environ 5{N}min</td><td>3,60{N}€ l’aller</td></tr>'
 f'<tr><td>Villa Ephrussi de Rothschild</td><td>bus 15 depuis le port de Nice, arrêt «{N}Passable – Rothschild{N}»</td><td>environ 25{N}min</td><td>ticket du réseau Lignes d’Azur</td></tr>'
 f'<tr><td>Villa Ephrussi, par le train</td><td>TER jusqu’à Beaulieu-sur-Mer, puis bus 15</td><td>environ 7{N}min de bus</td><td>train + ticket de bus</td></tr></tbody></table>'
 f'\n<h2>Le train jusqu’à Villefranche</h2><ul>'
 f'<li><strong>Fréquence{N}:</strong> une soixantaine d’allers-retours par jour. Au départ de Nice-Ville, le premier train part à 5{N}h{N}50 et le dernier à 22{N}h{N}20.</li>'
 f'<li><strong>Retour{N}:</strong> de Villefranche vers Nice-Ville, de 6{N}h{N}36 à <strong>23{N}h{N}35</strong>, de quoi dîner sur le port.</li>'
 f'<li><strong>Prix{N}:</strong> 3,60{N}€ l’aller simple en plein tarif, 2,60{N}€ avec la carte ZOU{N}! Malin (la réduction vaut aussi pour un accompagnant), et 1,80{N}€ par personne avec le billet mini-groupe ZOU{N}!.</li>'
 f'<li><strong>Arrivée{N}:</strong> la gare est au bord de la plage des Marinières{N}; la vieille ville et le port sont à quelques minutes à pied.</li></ul>'
 f'<p>Le bus ZOU{N}! 600, qui part du square Normandie-Niemen près du port de Nice, dessert aussi Villefranche et Beaulieu en longeant la mer{N}: 2,10{N}€ avec une carte bancaire sans contact, 2,50{N}€ en espèces. Plus lent que le train, mais la vue est superbe.</p>'
 f'\n<h2>Jusqu’à la villa Ephrussi et au Cap-Ferrat</h2><ul>'
 f'<li><strong>En bus depuis Nice{N}:</strong> le bus 15 part du port de Nice et s’arrête à «{N}Passable – Rothschild{N}», juste sous la villa, en 25{N}minutes environ.</li>'
 f'<li><strong>En train puis en bus{N}:</strong> descendez à Beaulieu-sur-Mer, l’arrêt après Villefranche, puis prenez le bus 15 à la gare (environ 7{N}minutes). La villa Kérylos est tout près de la gare de Beaulieu.</li>'
 f'<li><strong>Depuis Monaco ou Menton{N}:</strong> bus 600 jusqu’à l’arrêt «{N}Pont Saint Jean{N}», puis une quinzaine de minutes à pied.</li></ul>'
 f'\n<h2>La villa Ephrussi en hiver</h2><table class="tbl"><tbody>'
 f'<tr><td>Horaires (2{N}novembre 2026 – 31{N}janvier 2027)</td><td>10{N}h-16{N}h{N}30 en semaine{N}; 10{N}h-18{N}h le week-end et pendant les vacances scolaires{N}; dernière entrée 30{N}minutes avant la fermeture</td></tr>'
 f'<tr><td>Fermetures</td><td><strong>lundi 14{N}décembre 2026</strong> (fermeture exceptionnelle) et 25{N}décembre</td></tr>'
 f'<tr><td>Prix</td><td>18{N}€{N}; 12{N}€ de 7 à 17{N}ans et pour les étudiants de moins de 25{N}ans{N}; gratuit avant 7{N}ans</td></tr>'
 f'<tr><td>Restaurant</td><td>le week-end seulement en hiver</td></tr></tbody></table>'
 f'\n<h2>Une journée sans voiture</h2><ul>'
 f'<li><strong>Le matin, Villefranche{N}:</strong> la chapelle Saint-Pierre décorée par Jean Cocteau, la rue Obscure sous ses voûtes, la citadelle (entrée libre{N}; jardins ouverts en semaine en hiver).</li>'
 f'<li><strong>L’après-midi, le Cap-Ferrat{N}:</strong> la villa Ephrussi et ses jardins (comptez deux heures), puis un bout du <a href="../../cote-d-azur/sentier-du-cap-ferrat/">sentier du littoral</a>.</li>'
 f'<li><strong>Le soir{N}:</strong> retour à Nice en train depuis Villefranche ou Beaulieu.</li></ul>'
 f'\n<h2>Bon à savoir</h2><ul>'
 f'<li>Les horaires des trains changent avec le <strong>service annuel du 13{N}décembre</strong>{N}: vérifiez votre trajet sur SNCF Connect ou TER Sud le jour même.</li>'
 f'<li>Vous continuez vers Monaco{N}? Voir <a href="../nice-monaco-train-bus/">comment aller de Nice à Monaco en train ou en bus</a>. Vers Menton{N}: <a href="../nice-menton-train/">de Nice à Menton en train</a>.</li>'
 f'<li>Un jour de pluie à Nice{N}? Voir <a href="../que-faire-a-nice-quand-il-pleut/">que faire à Nice quand il pleut</a>.</li></ul>'
 f'<p class="maj">Trains et prix relevés le 10{N}décembre 2026 sur le site TER Sud{N}; horaires, fermetures et accès de la villa relevés le 10{N}décembre 2026 sur le site de la villa Ephrussi et l’office de tourisme Nice Côte d’Azur{N}; bus 600 et Villefranche relevés en novembre et décembre 2026. Ils peuvent changer, vérifiez avant de partir.</p>')
    V='../../french-riviera/villefranche-sur-mer/'; C='../../french-riviera/saint-jean-cap-ferrat/'; E='../../french-riviera/villa-ephrussi-de-rothschild/'
    return (
 f'<p><a href="{V}">Villefranche-sur-Mer</a> is five minutes from Nice by train, and the <a href="{E}">Villa Ephrussi de Rothschild</a>, on the <a href="{C}">Cap-Ferrat</a> peninsula, half an hour by bus. No car needed: here are the trains, buses, fares and the villa’s winter hours, including a one-off closure to know about in December.</p>'
 '\n<h2>Your options at a glance</h2><table class="tbl"><thead><tr><th>To</th><th>Easiest way</th><th>Time</th><th>Fare</th></tr></thead><tbody>'
 '<tr><td>Villefranche-sur-Mer</td><td>TER train from Nice-Ville station</td><td>about 5 min</td><td>€3.60 one way</td></tr>'
 '<tr><td>Villa Ephrussi de Rothschild</td><td>bus 15 from the port of Nice, stop “Passable – Rothschild”</td><td>about 25 min</td><td>Lignes d’Azur bus ticket</td></tr>'
 '<tr><td>Villa Ephrussi, by train</td><td>TER to Beaulieu-sur-Mer, then bus 15</td><td>about 7 min by bus</td><td>train + bus ticket</td></tr></tbody></table>'
 '\n<h2>The train to Villefranche</h2><ul>'
 '<li><strong>Frequency:</strong> around sixty return services a day. From Nice-Ville, the first train leaves at 5.50 am and the last at 10.20 pm.</li>'
 '<li><strong>Coming back:</strong> from Villefranche to Nice-Ville, 6.36 am to <strong>11.35 pm</strong>, so you can have dinner by the harbour.</li>'
 '<li><strong>Fares:</strong> €3.60 one way at full fare, €2.60 with the ZOU! Malin card (the discount also covers one companion), and €1.80 per person with the ZOU! mini-group ticket.</li>'
 '<li><strong>Arrival:</strong> the station sits right on Marinières beach; the old town and harbour are a few minutes’ walk away.</li></ul>'
 '<p>The ZOU! 600 bus, from Square Normandie-Niemen near the port of Nice, also serves Villefranche and Beaulieu along the coast: €2.10 with a contactless bank card, €2.50 in cash. Slower than the train, but the view is superb.</p>'
 '\n<h2>On to the Villa Ephrussi and Cap-Ferrat</h2><ul>'
 '<li><strong>By bus from Nice:</strong> bus 15 leaves from the port of Nice and stops at “Passable – Rothschild”, just below the villa, in about 25 minutes.</li>'
 '<li><strong>By train, then bus:</strong> get off at Beaulieu-sur-Mer, the stop after Villefranche, and take bus 15 from the station (about 7 minutes). Villa Kérylos is close to Beaulieu station.</li>'
 '<li><strong>From Monaco or Menton:</strong> bus 600 to the “Pont Saint Jean” stop, then about 15 minutes on foot.</li></ul>'
 '\n<h2>The Villa Ephrussi in winter</h2><table class="tbl"><tbody>'
 '<tr><td>Hours (2 November 2026 – 31 January 2027)</td><td>10 am-4.30 pm on weekdays; 10 am-6 pm at weekends and during school holidays; last entry 30 minutes before closing</td></tr>'
 '<tr><td>Closures</td><td><strong>Monday 14 December 2026</strong> (one-off closure) and 25 December</td></tr>'
 '<tr><td>Prices</td><td>€18; €12 for ages 7 to 17 and students under 25; free under 7</td></tr>'
 '<tr><td>Restaurant</td><td>weekends only in winter</td></tr></tbody></table>'
 '\n<h2>A day without a car</h2><ul>'
 '<li><strong>Morning, Villefranche:</strong> the Saint-Pierre chapel decorated by Jean Cocteau, the vaulted Rue Obscure, the citadel (free entry; gardens open on weekdays in winter).</li>'
 '<li><strong>Afternoon, Cap-Ferrat:</strong> the Villa Ephrussi and its gardens (allow two hours), then part of the <a href="../../french-riviera/sentier-du-cap-ferrat/">coastal path</a>.</li>'
 '<li><strong>Evening:</strong> back to Nice by train from Villefranche or Beaulieu.</li></ul>'
 '\n<h2>Good to know</h2><ul>'
 '<li>Train times change with the <strong>new SNCF timetable on 13 December</strong>: check your journey on SNCF Connect or TER Sud on the day.</li>'
 '<li>Heading on to Monaco? See <a href="../nice-to-monaco-train-bus/">how to get from Nice to Monaco by train or bus</a>. To Menton: <a href="../nice-to-menton-train/">Nice to Menton by train</a>.</li>'
 '<li>Rainy day in Nice? See <a href="../nice-rainy-day/">what to do in Nice when it rains</a>.</li></ul>'
 '<p class="maj">Trains and fares checked on 10 December 2026 on the TER Sud website; villa hours, closures and access checked on 10 December 2026 on the Villa Ephrussi website and the Nice Côte d’Azur tourist office; bus 600 and Villefranche details checked in November and December 2026. They may change, check before you go.</p>')

P=dict(photo='villefranche-sur-mer', og='villefranche-sur-mer', date='2026-12-10',
 acts=[({'fr':'cote-d-azur/saint-jean-cap-ferrat','en':'french-riviera/saint-jean-cap-ferrat'},0)],
 fr=dict(path='idees/nice-villefranche-cap-ferrat', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De Nice à Villefranche et au Cap-Ferrat',
  title='De Nice à Villefranche et au Cap-Ferrat sans voiture',
  desc='Train Nice-Villefranche en 5 min (3,60 €, dernier retour 23 h 35), bus 15 pour la villa Ephrussi, fermée le 14 décembre. Horaires d’hiver et prix.',
  h1='Comment aller de Nice à Villefranche-sur-Mer et au Cap-Ferrat',
  lead='Le train pour Villefranche, le bus 15 pour la villa Ephrussi, les prix et les horaires d’hiver.',
  body=body('fr'), book_lead='Bateau autour du Cap-Ferrat et transferts sur la Riviera.',
  faq=[('Comment aller de Nice à Villefranche-sur-Mer'+N+'?','Le plus simple est le TER depuis la gare Nice-Ville : environ 5 minutes, une soixantaine d’allers-retours par jour, 3,60 € l’aller en plein tarif. Le bus ZOU ! 600 longe aussi la côte depuis le port de Nice.'),
       ('À quelle heure part le dernier train de Villefranche pour Nice'+N+'?','À 23 h 35, d’après le site TER Sud consulté le 10 décembre 2026. Les horaires changent le 13 décembre : vérifiez le jour même.'),
       ('Comment aller à la villa Ephrussi de Rothschild sans voiture'+N+'?','En bus 15 depuis le port de Nice (environ 25 minutes), arrêt « Passable – Rothschild ». Ou en train jusqu’à Beaulieu-sur-Mer, puis bus 15 (environ 7 minutes).'),
       ('La villa Ephrussi est-elle ouverte en décembre'+N+'?','Oui, de 10 h à 16 h 30 en semaine et de 10 h à 18 h le week-end et pendant les vacances scolaires. Elle est exceptionnellement fermée le lundi 14 décembre 2026, et fermée le 25 décembre.')],
  cards_t='Nos guides autour de Nice', cards=[dict(href='cote-d-azur/villefranche-sur-mer/',photo='villefranche-sur-mer',name='Villefranche-sur-Mer',txt='La rade, le port et la chapelle Cocteau.'),dict(href='cote-d-azur/villa-ephrussi-de-rothschild/',photo='villa-ephrussi-de-rothschild',name='Villa Ephrussi de Rothschild',txt='Le palais rose et ses neuf jardins.'),dict(href='cote-d-azur/saint-jean-cap-ferrat/',photo='saint-jean-cap-ferrat',name='Saint-Jean-Cap-Ferrat',txt='La presqu’île et son sentier du littoral.')]),
 en=dict(path='ideas/nice-to-villefranche-cap-ferrat', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Nice to Villefranche and Cap-Ferrat',
  title='Nice to Villefranche and Cap-Ferrat Without a Car',
  desc='Nice-Villefranche by train in 5 min (€3.60, last train back 11.35 pm), bus 15 to the Villa Ephrussi, closed on 14 December. Winter hours and fares.',
  h1='How to get from Nice to Villefranche-sur-Mer and Cap-Ferrat',
  lead='The train to Villefranche, bus 15 to the Villa Ephrussi, fares and winter hours.',
  body=body('en'), book_lead='Cap-Ferrat boat trips and Riviera transfers.',
  faq=[('How do I get from Nice to Villefranche-sur-Mer?','The easiest way is the TER train from Nice-Ville station: about 5 minutes, around sixty return services a day, €3.60 one way at full fare. The ZOU! 600 bus also runs along the coast from the port of Nice.'),
       ('What time is the last train from Villefranche to Nice?','11.35 pm, according to the TER Sud website checked on 10 December 2026. Times change on 13 December: check on the day.'),
       ('How do I get to the Villa Ephrussi de Rothschild without a car?','Bus 15 from the port of Nice (about 25 minutes), stop “Passable – Rothschild”. Or take the train to Beaulieu-sur-Mer, then bus 15 (about 7 minutes).'),
       ('Is the Villa Ephrussi open in December?','Yes, 10 am to 4.30 pm on weekdays and 10 am to 6 pm at weekends and during school holidays. It is exceptionally closed on Monday 14 December 2026, and closed on 25 December.')],
  cards_t='Our guides around Nice', cards=[dict(href='french-riviera/villefranche-sur-mer/',photo='villefranche-sur-mer',name='Villefranche-sur-Mer',txt='The bay, the harbour and the Cocteau chapel.'),dict(href='french-riviera/villa-ephrussi-de-rothschild/',photo='villa-ephrussi-de-rothschild',name='Villa Ephrussi de Rothschild',txt='The pink palace and its nine gardens.'),dict(href='french-riviera/saint-jean-cap-ferrat/',photo='saint-jean-cap-ferrat',name='Saint-Jean-Cap-Ferrat',txt='The peninsula and its coastal path.')]))
for l in ('fr','en'):
    assert len(P[l]['title'])<=58,(l,len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,len(P[l]['desc']))
    out=build(P,l); print(out)
    c=card_from(l,'cote-d-azur/villefranche-sur-mer' if l=='fr' else 'french-riviera/villefranche-sur-mer',['d50322-ttd'],'idees-nice-villefranche-cap-ferrat' if l=='fr' else 'ideas-nice-to-villefranche-cap-ferrat',
        'Activités à Villefranche et au Cap-Ferrat' if l=='fr' else 'Things to do in Villefranche and Cap-Ferrat',
        'Balades en bateau dans la rade, visites et excursions sur la Riviera.' if l=='fr' else 'Boat trips in the bay, tours and Riviera excursions.',
        ['Voir les activités'] if l=='fr' else ['See activities'])
    t=open(out).read(); t=re.sub(r'(<ul class="acts">.*?)(</ul>)',lambda m:m.group(1)+c+m.group(2),t,count=1,flags=re.S); open(out,'w').write(t)
