# Page « De Paris à Blois en train » FR+EN (11/12/2026, passage de 19 h 47) — programme 8.
# Sources relevées le 11/12/2026 :
#  sncf-connect.com/train/horaires/paris/blois (horaire du sam. 12/12/2026 : 22 trajets, 1 h 46 moy., 1 h 23 mini, 6 h 06-23 h 28 ;
#   Austerlitz pour TER et OUIGO, Montparnasse pour TGV INOUI ; 10 directs : 7 h 12 OUIGO, 7 h 37 TER, 9 h 36, 11 h 07, 11 h 56 OUIGO, 12 h 37,
#   17 h 37, 18 h 12 OUIGO, 20 h 38, 23 h 28 TER) ; prix non affiché → non écrit.
#  sncf-connect.com/en-en/train/timetables/blois/paris (sam. 12/12 : 18 trajets, 7 directs TER 6 h 56, 9 h 22, 11 h 58, 19 h 14 et OUIGO 9 h 02,
#   15 h 02, 21 h 01 ; 1 h 54 moy., 1 h 25 mini ; arrivée Austerlitz 14, Montparnasse 4).
#  Château royal de Blois : tours-tourisme.fr (2/11-18/12/2026 10-17 h tous les jours ; 19/12/2026-3/01/2027 10-18 h) ; guide-tourisme-france.com
#   (19/12-3/01 10-18 h, billetterie fermée 30 min avant, fermé 25/12 et 1/01 ; 16 €, réduit 12 €, 6-17 ans 8 €, gratuit < 6 ans).
#  Repris de la page Blois du guide (nov. 2026) : château à 10 min à pied de la gare ; Chambord et Cheverny à ~20 min en voiture.
import sys,re; sys.path.insert(0,'/tmp/g')
from winter_gen import build
N='\xa0'
SVG='<svg class="bk__i" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 8a2 2 0 0 0 2-2h14a2 2 0 0 0 2 2v2a2 2 0 0 0 0 4v2a2 2 0 0 0-2 2H5a2 2 0 0 0-2-2v-2a2 2 0 0 0 0-4z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="M14 7v10" stroke="currentColor" stroke-width="2" stroke-dasharray="2 2"/></svg>'
def card_from(l, page, keys, tag, title, desc, labels):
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
def T(s): return re.sub(r' ([:;?!])(?=[\s<]|$)', N+r'\1', s)

def blois(l):
    if l=='fr':
        B='../../chateaux-de-la-loire/blois/'
        return T(
 f'<p><a href="{B}">Blois</a> est l’un des rares châteaux de la Loire où l’on arrive à pied depuis la gare{N}: c’est l’excursion la plus simple depuis Paris sans voiture. Voici les trains directs, les retours du soir et les horaires d’hiver du château royal.</p>'
 f'\n<h2>Les trains en un coup d’œil</h2><table class="tbl"><thead><tr><th>Sens</th><th>Trajets par jour</th><th>Directs</th><th>Le plus rapide</th><th>Premier / dernier départ</th></tr></thead><tbody>'
 f'<tr><td>Paris → Blois</td><td>22</td><td>10 (TER et OUIGO depuis Paris-Austerlitz)</td><td>1{N}h{N}23</td><td>6{N}h{N}06 / 23{N}h{N}28</td></tr>'
 f'<tr><td>Blois → Paris</td><td>18</td><td>7 (6{N}h{N}56, 9{N}h{N}02, 9{N}h{N}22, 11{N}h{N}58, 15{N}h{N}02, 19{N}h{N}14, 21{N}h{N}01)</td><td>1{N}h{N}25</td><td>6{N}h{N}56 / 21{N}h{N}01</td></tr></tbody></table>'
 f'<p>Horaires du samedi 12 décembre 2026 sur SNCF Connect. Durée moyenne{N}: 1{N}h{N}46 à l’aller, 1{N}h{N}54 au retour.</p>'
 f'\n<h2>Quel train prendre{N}?</h2><ul>'
 f'<li><strong>Les directs partent de Paris-Austerlitz</strong>{N}: des TER (environ 1{N}h{N}25) et des OUIGO (1{N}h{N}40 environ). Le matin, les directs de 7{N}h{N}37 et 9{N}h{N}36 arrivent à Blois en 1{N}h{N}23.</li>'
 f'<li><strong>Les autres trajets</strong> demandent une correspondance{N}; les TGV INOUI partent, eux, de Paris-Montparnasse.</li>'
 f'<li><strong>Pour le retour</strong>, le dernier direct quitte Blois à 21{N}h{N}01 (OUIGO), après celui de 19{N}h{N}14 (TER). La plupart des retours arrivent à Austerlitz, quelques-uns à Montparnasse{N}: regardez la gare sur votre billet.</li>'
 f'<li><strong>Prix{N}:</strong> SNCF Connect n’affiche pas de tarif fixe pour ce trajet{N}; comparez le prix du jour au moment de réserver.</li></ul>'
 f'\n<h2>Le château royal en hiver</h2><table class="tbl"><tbody>'
 f'<tr><td>Jusqu’au 18{N}décembre 2026</td><td>tous les jours, 10{N}h-17{N}h</td></tr>'
 f'<tr><td>Du 19{N}décembre 2026 au 3{N}janvier 2027</td><td>tous les jours, 10{N}h-18{N}h</td></tr>'
 f'<tr><td>25{N}décembre et 1er{N}janvier</td><td>fermé</td></tr>'
 f'<tr><td>Prix</td><td>16{N}€{N}; 12{N}€ en tarif réduit{N}; 8{N}€ de 6 à 17{N}ans{N}; gratuit pour les moins de 6{N}ans</td></tr></tbody></table>'
 f'<p>La billetterie ferme 30{N}minutes avant le château. Le château est à une dizaine de minutes à pied de la gare, au centre-ville.</p>'
 f'\n<h2>Une journée à Blois</h2><ul>'
 f'<li><strong>Le matin{N}:</strong> train direct de 7{N}h{N}37 ou 9{N}h{N}36 depuis Austerlitz, puis la descente à pied vers le château.</li>'
 f'<li><strong>Au château{N}:</strong> comptez 1{N}h{N}30 à 2{N}heures pour la cour aux quatre ailes, l’escalier François{N}Ier et les appartements royaux.</li>'
 f'<li><strong>Le soir{N}:</strong> retour direct à 19{N}h{N}14 ou 21{N}h{N}01.</li></ul>'
 f'<p>Chambord et Cheverny sont à une vingtaine de minutes de Blois en voiture. Autres excursions en train depuis Paris{N}: <a href="../paris-amboise-train/">Amboise</a>, <a href="../paris-fontainebleau-train/">Fontainebleau</a> et <a href="../paris-chantilly-train/">Chantilly</a>.</p>'
 f'\n<p class="maj">Trains relevés le 11{N}décembre 2026 sur SNCF Connect (horaires du 12{N}décembre){N}; les horaires changent avec le service annuel du 13{N}décembre, vérifiez votre train le jour même. Horaires et prix du château relevés le 11{N}décembre 2026 (office de tourisme de Tours et fiche du château){N}; ils peuvent changer, vérifiez avant de partir.</p>')
    B='../../loire-valley/blois/'
    return (
 f'<p><a href="{B}">Blois</a> is one of the few Loire châteaux you can walk to from the station: the easiest car-free day trip from Paris. Here are the direct trains, the evening trains back and the royal château’s winter hours.</p>'
 '\n<h2>Trains at a glance</h2><table class="tbl"><thead><tr><th>Direction</th><th>Journeys a day</th><th>Direct</th><th>Fastest</th><th>First / last departure</th></tr></thead><tbody>'
 '<tr><td>Paris → Blois</td><td>22</td><td>10 (TER and OUIGO from Paris-Austerlitz)</td><td>1 h 23</td><td>6.06 am / 11.28 pm</td></tr>'
 '<tr><td>Blois → Paris</td><td>18</td><td>7 (6.56 am, 9.02 am, 9.22 am, 11.58 am, 3.02 pm, 7.14 pm, 9.01 pm)</td><td>1 h 25</td><td>6.56 am / 9.01 pm</td></tr></tbody></table>'
 '<p>Timetable for Saturday 12 December 2026 on SNCF Connect. Average journey: 1 h 46 out, 1 h 54 back.</p>'
 '\n<h2>Which train to take?</h2><ul>'
 '<li><strong>Direct trains leave from Paris-Austerlitz</strong>: TER (about 1 h 25) and OUIGO (about 1 h 40). In the morning, the 7.37 am and 9.36 am direct trains reach Blois in 1 h 23.</li>'
 '<li><strong>Other journeys</strong> involve a change; TGV INOUI trains leave from Paris-Montparnasse.</li>'
 '<li><strong>Going back</strong>, the last direct train leaves Blois at 9.01 pm (OUIGO), after the 7.14 pm (TER). Most trains back arrive at Austerlitz, a few at Montparnasse: check the station on your ticket.</li>'
 '<li><strong>Price:</strong> SNCF Connect shows no fixed fare for this route; compare the day’s price when you book.</li></ul>'
 '\n<h2>The royal château in winter</h2><table class="tbl"><tbody>'
 '<tr><td>Until 18 December 2026</td><td>every day, 10 am-5 pm</td></tr>'
 '<tr><td>19 December 2026 to 3 January 2027</td><td>every day, 10 am-6 pm</td></tr>'
 '<tr><td>25 December and 1 January</td><td>closed</td></tr>'
 '<tr><td>Price</td><td>€16; €12 reduced; €8 for ages 6 to 17; free for under-6s</td></tr></tbody></table>'
 '<p>The ticket office closes 30 minutes before the château. The château is about a ten-minute walk from the station, in the town centre.</p>'
 '\n<h2>A day in Blois</h2><ul>'
 '<li><strong>Morning:</strong> the 7.37 am or 9.36 am direct train from Austerlitz, then walk down to the château.</li>'
 '<li><strong>At the château:</strong> allow 1 h 30 to 2 hours for the courtyard with its four wings, the François I staircase and the royal apartments.</li>'
 '<li><strong>Evening:</strong> direct train back at 7.14 pm or 9.01 pm.</li></ul>'
 '<p>Chambord and Cheverny are about twenty minutes from Blois by car. Other day trips by train from Paris: <a href="../paris-to-amboise-train/">Amboise</a>, <a href="../paris-to-fontainebleau-train/">Fontainebleau</a> and <a href="../paris-to-chantilly-train/">Chantilly</a>.</p>'
 '\n<p class="maj">Trains checked on 11 December 2026 on SNCF Connect (timetable for 12 December); times change with the new SNCF timetable on 13 December, so check your train on the day. Château hours and prices checked on 11 December 2026 (Tours tourist office and the château’s listing); they may change, check before you go.</p>')

P=dict(photo='blois', og='blois', date='2026-12-11', acts=[],
 fr=dict(path='idees/paris-blois-train', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De Paris à Blois en train',
  title='De Paris à Blois en train : horaires et château',
  desc='Paris-Blois en 1 h 23 au plus vite, 10 directs depuis Austerlitz, dernier retour direct à 21 h 01. Château ouvert tous les jours sauf le 25 décembre.',
  h1='Comment aller de Paris à Blois en train',
  lead='Trains directs depuis Austerlitz, retours du soir et horaires d’hiver du château royal, à dix minutes à pied de la gare.',
  body=blois('fr'), book_lead='Billets et visites du château royal de Blois.',
  faq=[('Y a-t-il un train direct de Paris à Blois ?','Oui : 10 trains directs par jour depuis Paris-Austerlitz (TER et OUIGO), sur 22 trajets, d’après SNCF Connect pour le samedi 12 décembre 2026.'),
       ('Combien de temps dure le trajet Paris-Blois en train ?','1 h 23 pour le plus rapide, 1 h 46 en moyenne.'),
       ('À quelle heure part le dernier train de Blois pour Paris ?','À 21 h 01 (OUIGO direct), d’après SNCF Connect pour le samedi 12 décembre 2026. Les horaires changent le 13 décembre : vérifiez le jour même.'),
       ('Le château de Blois est-il ouvert en décembre ?','Oui, tous les jours sauf le 25 décembre : de 10 h à 17 h jusqu’au 18 décembre, puis de 10 h à 18 h du 19 décembre au 3 janvier (fermé le 1er janvier). Entrée 16 €.'),
       ('La gare de Blois est-elle loin du château ?','Non, le château est à une dizaine de minutes à pied de la gare.')],
  cards_t='Nos guides des châteaux de la Loire', cards=[dict(href='chateaux-de-la-loire/blois/',photo='blois',name='Blois',txt='Le château royal au centre-ville.'),dict(href='chateaux-de-la-loire/chambord/',photo='chambord',name='Chambord',txt='Le plus grand château de la Loire.'),dict(href='idees/paris-amboise-train/',photo='amboise',name='De Paris à Amboise en train',txt='TER directs depuis Austerlitz.')]),
 en=dict(path='ideas/paris-to-blois-train', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Paris to Blois by train',
  title='Paris to Blois by Train: Times and Château Hours',
  desc='Paris-Blois in 1 h 23 at the fastest, 10 direct trains from Austerlitz, last direct back at 9.01 pm. The château is open daily except 25 December.',
  h1='How to get from Paris to Blois by train',
  lead='Direct trains from Austerlitz, evening trains back and the royal château’s winter hours, a ten-minute walk from the station.',
  body=blois('en'), book_lead='Tickets and tours of the royal château of Blois.',
  faq=[('Is there a direct train from Paris to Blois?','Yes: 10 direct trains a day from Paris-Austerlitz (TER and OUIGO), out of 22 journeys, according to SNCF Connect for Saturday 12 December 2026.'),
       ('How long is the train from Paris to Blois?','1 h 23 on the fastest, 1 h 46 on average.'),
       ('What time is the last train from Blois to Paris?','9.01 pm (direct OUIGO), according to SNCF Connect for Saturday 12 December 2026. Times change on 13 December: check on the day.'),
       ('Is the Château de Blois open in December?','Yes, every day except 25 December: 10 am-5 pm until 18 December, then 10 am-6 pm from 19 December to 3 January (closed on 1 January). Admission €16.'),
       ('Is Blois station far from the château?','No, the château is about a ten-minute walk from the station.')],
  cards_t='Our Loire Valley guides', cards=[dict(href='loire-valley/blois/',photo='blois',name='Blois',txt='The royal château in the town centre.'),dict(href='loire-valley/chambord/',photo='chambord',name='Chambord',txt='The Loire’s largest château.'),dict(href='ideas/paris-to-amboise-train/',photo='amboise',name='Paris to Amboise by train',txt='Direct TER from Austerlitz.')]))
for l in ('fr','en'):
    P[l]['faq']=[(T(q),T(a)) if l=='fr' else (q,a) for q,a in P[l]['faq']]
    if l=='fr': P[l]['title']=T(P[l]['title']); P[l]['desc']=T(P[l]['desc'])
    assert len(P[l]['title'])<=58,(l,len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,len(P[l]['desc']))
for l in ('fr','en'):
    out=build(P,l); print(out)
    c=card_from(l,'chateaux-de-la-loire/blois' if l=='fr' else 'loire-valley/blois',['d50324-ttd','l35246'],
        'idees-paris-blois-train' if l=='fr' else 'ideas-paris-to-blois-train',
        'Château royal de Blois' if l=='fr' else 'Royal château of Blois',
        'Billets, visites guidées et excursions autour de Blois.' if l=='fr' else 'Tickets, guided tours and trips around Blois.',
        ['Voir les activités','Billets'] if l=='fr' else ['See activities','Tickets'])
    t=open(out).read()
    if '<ul class="acts">' in t:
        t=re.sub(r'(<ul class="acts">)(.*?)(</ul>)',lambda m:m.group(1)+m.group(2)+c+m.group(3),t,count=1,flags=re.S); open(out,'w').write(t); print('carte ajoutée')
    else: print('PAS DE BLOC ACTS')
