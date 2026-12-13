# « Comment aller de Nice ou Menton à Vintimille (marché du vendredi) en train », FR+EN (13/12/2026, passage de 7 h 47).
# Sources relevées le 13/12/2026 :
#  sncf-connect.com horaires Nice → Vintimille (sam. 12/12/2026) : 34 trajets, 33 directs (21 h 16 avec correspondance à Monaco), 53 min mini, 56 min moy., 5 h 53-23 h 22 ; prix non affiché.
#  sncf-connect.com horaires Vintimille → Nice (lun. 14/12/2026) : 30 trajets, 29 directs, 50 min mini, 53 min moy., premier 6 h 11, dernier 21 h 16 (avec correspondance) ; prix non affiché.
#  sncf-connect.com horaires Menton → Vintimille (lun. 14/12/2026) : 28 trajets, 9 min mini, 11 min moy., 6 h 35-21 h 09.
#  ventimiglia.it (site touristique de Vintimille, màj 26/03/2024) : marché le vendredi dès 7 h sur le front de mer ; vêtements, maroquinerie, chaussures, lunettes, objets, maison.
#  25/12/2026 et 1/01/2027 sont des vendredis : tenue du marché non annoncée (recherche 13/12) → « vérifiez ».
import sys,re; sys.path.insert(0,'/tmp/g')
from winter_gen import build
from saintpaul_card import card_from
N='\xa0'
def body(l):
    if l=='fr':
        M='../../cote-d-azur/menton/'
        return (
 f'<p>Vintimille (Ventimiglia), première ville italienne après la frontière, est connue pour son grand <strong>marché du vendredi</strong> sur le front de mer. Depuis Nice ou <a href="{M}">Menton</a>, le TER de la ligne côtière y va sans changement{N}: c’est le moyen le plus simple, car la ville est très encombrée le vendredi.</p>'
 f'\n<h2>Le trajet en un coup d’œil</h2><table class="tbl"><thead><tr><th>Départ</th><th>Durée</th><th>Trains par jour</th><th>Premier et dernier départ</th></tr></thead><tbody>'
 f'<tr><td>Nice-Ville</td><td>56{N}min en moyenne (53{N}min mini)</td><td>34, presque tous directs</td><td>5{N}h{N}53 – 23{N}h{N}22</td></tr>'
 f'<tr><td>Menton</td><td>11{N}min en moyenne (9{N}min mini)</td><td>28</td><td>6{N}h{N}35 – 21{N}h{N}09</td></tr>'
 f'<tr><td>Vintimille → Nice (retour)</td><td>53{N}min en moyenne</td><td>30</td><td>6{N}h{N}11 – 21{N}h{N}16</td></tr></tbody></table>'
 f'<p>Relevé sur SNCF Connect pour le samedi 12 et le lundi 14{N}décembre 2026, avec le nouveau service annuel.</p>'
 f'\n<h2>Le train depuis Nice</h2><ul>'
 f'<li><strong>Ligne{N}:</strong> TER de la côte, qui passe par Villefranche, Monaco et <a href="{M}">Menton</a>. Le terminus est Ventimiglia.</li>'
 f'<li><strong>Fréquence{N}:</strong> 34 trajets le samedi 12{N}décembre, dont 33 directs.</li>'
 f'<li><strong>Retour{N}:</strong> le lundi 14{N}décembre, le premier train part de Vintimille à 6{N}h{N}11 et le dernier à 21{N}h{N}16 (avec un changement à Monaco). Vérifiez l’heure du dernier train le jour même.</li>'
 f'<li><strong>Billet{N}:</strong> le prix n’est pas affiché sur la page des horaires{N}; achetez-le avant de monter, sur SNCF Connect ou à la gare.</li></ul>'
 f'\n<h2>Le train depuis Menton</h2><p>Vintimille n’est qu’à 9 à 11{N}minutes de Menton, avec 28 trains le lundi 14{N}décembre, de 6{N}h{N}35 à 21{N}h{N}09. Pour venir de Nice à Menton, voir <a href="../nice-menton-train/">comment aller de Nice à Menton en train</a>.</p>'
 f'\n<h2>Le marché du vendredi</h2><table class="tbl"><tbody>'
 f'<tr><td>Jour</td><td>le vendredi, à partir de 7{N}h</td></tr>'
 f'<tr><td>Lieu</td><td>le front de mer, à quelques minutes à pied de la gare</td></tr>'
 f'<tr><td>On y trouve</td><td>vêtements, maroquinerie, chaussures, lunettes, objets et articles pour la maison</td></tr></tbody></table>'
 f'<p><strong>Attention à Noël{N}:</strong> le 25{N}décembre 2026 et le 1er{N}janvier 2027 tombent un vendredi. Au 13{N}décembre, la tenue du marché ces deux jours n’était pas annoncée{N}: vérifiez auprès de l’office de tourisme de Vintimille avant de partir.</p>'
 f'\n<h2>Nos conseils</h2><ul>'
 f'<li>Partez tôt{N}: les trains du vendredi matin sont les plus chargés, et le marché commence dès 7{N}h.</li>'
 f'<li>Vintimille est en Italie{N}: emportez une pièce d’identité.</li>'
 f'<li>Évitez la voiture le vendredi{N}: la circulation et le stationnement sont difficiles autour du marché.</li>'
 f'<li>Au retour, arrêtez-vous à <a href="{M}">Menton</a>, dix minutes avant Nice sur la même ligne, ou à Monaco (<a href="../nice-monaco-train-bus/">de Nice à Monaco en train ou en bus</a>).</li>'
 f'<li>Un dimanche à Menton{N}? Voir <a href="../que-faire-a-menton-le-dimanche/">que faire à Menton le dimanche</a>.</li></ul>'
 f'<p class="maj">Trains relevés le 13{N}décembre 2026 sur SNCF Connect (horaires des 12 et 14{N}décembre){N}; marché d’après le site touristique de Vintimille (ventimiglia.it). Ils peuvent changer, vérifiez avant de partir.</p>')
    M='../../french-riviera/menton/'
    return (
 f'<p>Ventimiglia, the first Italian town over the border, is known for its big <strong>Friday market</strong> on the seafront. From Nice or <a href="{M}">Menton</a>, the coastal TER train goes there without changing: it is the easiest option, as the town is very congested on Fridays.</p>'
 '\n<h2>The journey at a glance</h2><table class="tbl"><thead><tr><th>From</th><th>Time</th><th>Trains a day</th><th>First and last departure</th></tr></thead><tbody>'
 '<tr><td>Nice-Ville</td><td>56 min on average (53 min fastest)</td><td>34, almost all direct</td><td>5.53 am – 11.22 pm</td></tr>'
 '<tr><td>Menton</td><td>11 min on average (9 min fastest)</td><td>28</td><td>6.35 am – 9.09 pm</td></tr>'
 '<tr><td>Ventimiglia → Nice (return)</td><td>53 min on average</td><td>30</td><td>6.11 am – 9.16 pm</td></tr></tbody></table>'
 '<p>Checked on SNCF Connect for Saturday 12 and Monday 14 December 2026, with the new annual timetable.</p>'
 '\n<h2>The train from Nice</h2><ul>'
 f'<li><strong>Line:</strong> the coastal TER, via Villefranche, Monaco and <a href="{M}">Menton</a>. The terminus is Ventimiglia.</li>'
 '<li><strong>Frequency:</strong> 34 journeys on Saturday 12 December, 33 of them direct.</li>'
 '<li><strong>Return:</strong> on Monday 14 December, the first train leaves Ventimiglia at 6.11 am and the last at 9.16 pm (with a change in Monaco). Check the last train on the day.</li>'
 '<li><strong>Tickets:</strong> the fare is not shown on the timetable page; buy before boarding, on SNCF Connect or at the station.</li></ul>'
 '\n<h2>The train from Menton</h2><p>Ventimiglia is only 9 to 11 minutes from Menton, with 28 trains on Monday 14 December, from 6.35 am to 9.09 pm. To get from Nice to Menton, see <a href="../nice-to-menton-train/">Nice to Menton by train</a>.</p>'
 '\n<h2>The Friday market</h2><table class="tbl"><tbody>'
 '<tr><td>Day</td><td>Fridays, from 7 am</td></tr>'
 '<tr><td>Where</td><td>the seafront, a few minutes’ walk from the station</td></tr>'
 '<tr><td>What you’ll find</td><td>clothes, leather goods, shoes, glasses, objects and homeware</td></tr></tbody></table>'
 '<p><strong>Christmas warning:</strong> 25 December 2026 and 1 January 2027 both fall on a Friday. As of 13 December, whether the market runs on those days had not been announced: check with the Ventimiglia tourist office before you go.</p>'
 '\n<h2>Our tips</h2><ul>'
 '<li>Go early: Friday morning trains are the busiest, and the market starts at 7 am.</li>'
 '<li>Ventimiglia is in Italy: bring an ID card or passport.</li>'
 '<li>Avoid driving on Fridays: traffic and parking are difficult around the market.</li>'
 f'<li>On the way back, stop in <a href="{M}">Menton</a>, ten minutes down the line, or in Monaco (<a href="../nice-to-monaco-train-bus/">Nice to Monaco by train or bus</a>).</li>'
 '<li>A Sunday in Menton? See <a href="../menton-on-a-sunday/">what to do in Menton on a Sunday</a>.</li></ul>'
 '<p class="maj">Trains checked on 13 December 2026 on SNCF Connect (timetables for 12 and 14 December); market details from the Ventimiglia tourism website (ventimiglia.it). They may change, check before you go.</p>')

P=dict(photo='menton', og='menton', date='2026-12-13', acts=[],
 fr=dict(path='idees/nice-menton-vintimille-train', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De Nice à Vintimille',
  title='Aller au marché de Vintimille en train depuis Nice',
  desc='TER direct de Nice (56 min) ou de Menton (11 min) jusqu’à Vintimille : horaires, premier et dernier train, et le marché du vendredi dès 7 h.',
  h1='Aller au marché de Vintimille en train depuis Nice ou Menton',
  lead='Le TER de la côte jusqu’en Italie, les horaires de décembre et le marché du vendredi.',
  body=body('fr'), book_lead='Activités et excursions autour de Menton.',
  faq=[('Combien de temps dure le train de Nice à Vintimille'+N+'?','56 minutes en moyenne (53 minutes au plus court), en TER direct depuis Nice-Ville : 34 trajets le samedi 12 décembre 2026, de 5 h 53 à 23 h 22.'),
       ('Quel est le dernier train de Vintimille pour Nice'+N+'?','Le lundi 14 décembre 2026, le dernier départ de Vintimille vers Nice était à 21 h 16, avec un changement à Monaco. Vérifiez l’horaire le jour même sur SNCF Connect.'),
       ('Quand a lieu le marché de Vintimille'+N+'?','Le vendredi, à partir de 7 h, sur le front de mer. Le 25 décembre 2026 et le 1er janvier 2027 tombent un vendredi : leur tenue n’était pas annoncée au 13 décembre, vérifiez avant de partir.'),
       ('Comment aller de Menton à Vintimille'+N+'?','En TER, en 9 à 11 minutes : 28 trains le lundi 14 décembre 2026, de 6 h 35 à 21 h 09.')],
  cards_t='Nos guides autour de Menton', cards=[dict(href='cote-d-azur/menton/',photo='menton',name='Menton',txt='La vieille ville, les jardins et la Fête du Citron.'),dict(href='idees/nice-menton-train/',photo='menton',name='De Nice à Menton en train',txt='Horaires et conseils pour la ligne côtière.'),dict(href='cote-d-azur/monaco/',photo='monaco',name='Monaco',txt='Le Rocher, Monte-Carlo et le port.')]),
 en=dict(path='ideas/nice-to-ventimiglia-train', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Nice to Ventimiglia',
  title='Nice to Ventimiglia Market by Train',
  desc='Direct TER from Nice (56 min) or Menton (11 min) to Ventimiglia: timetable, first and last train, and the Friday market from 7 am.',
  h1='Nice or Menton to the Ventimiglia market by train',
  lead='The coastal TER into Italy, December train times and the Friday market.',
  body=body('en'), book_lead='Tours and day trips around Menton.',
  faq=[('How long is the train from Nice to Ventimiglia?','56 minutes on average (53 minutes fastest) by direct TER from Nice-Ville: 34 journeys on Saturday 12 December 2026, from 5.53 am to 11.22 pm.'),
       ('What is the last train from Ventimiglia to Nice?','On Monday 14 December 2026, the last departure from Ventimiglia to Nice was at 9.16 pm, with a change in Monaco. Check on SNCF Connect on the day.'),
       ('When is the Ventimiglia market?','On Fridays, from 7 am, on the seafront. 25 December 2026 and 1 January 2027 both fall on a Friday: whether it runs had not been announced as of 13 December, so check before you go.'),
       ('How do I get from Menton to Ventimiglia?','By TER, in 9 to 11 minutes: 28 trains on Monday 14 December 2026, from 6.35 am to 9.09 pm.')],
  cards_t='Our guides around Menton', cards=[dict(href='french-riviera/menton/',photo='menton',name='Menton',txt='The old town, the gardens and the Lemon Festival.'),dict(href='ideas/nice-to-menton-train/',photo='menton',name='Nice to Menton by train',txt='Times and tips for the coastal line.'),dict(href='french-riviera/monaco/',photo='monaco',name='Monaco',txt='The Rock, Monte-Carlo and the harbour.')]))
for l in ('fr','en'):
    assert len(P[l]['title'])<=58,(l,len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,len(P[l]['desc']))
    out=build(P,l); print(out)
    c=card_from(l,'cote-d-azur/menton' if l=='fr' else 'french-riviera/menton',['menton-l294/?','d23076-ttd'],'idees-nice-menton-vintimille-train' if l=='fr' else 'ideas-nice-to-ventimiglia-train',
        'Activités à Menton' if l=='fr' else 'Things to do in Menton',
        'Visites de la vieille ville, des jardins et excursions sur la Riviera au départ de Menton.' if l=='fr' else 'Old-town and garden tours, and Riviera day trips from Menton.',
        ['Voir les activités à Menton','Toutes les visites sur Viator'] if l=='fr' else ['See activities in Menton','All tours on Viator'])
    t=open(out).read(); t=re.sub(r'(<ul class="acts">.*?)(</ul>)',lambda m:m.group(1)+c+m.group(2),t,count=1,flags=re.S); open(out,'w').write(t)
