# 3 pages « comment aller de A à B » FR+EN (11/12/2026, passage de 1 h 47).
# Sources relevées le 11/12/2026 :
#  Avignon → Arles : sncf-connect.com (en-en) timetables avignon/arles (horaire du sam. 12/12/2026 : 18 trajets/j, 37 min moy., 15 min mini,
#   5 h 53-20 h 44, départ Avignon Centre, TER + un TGV INOUI) ; route avignon/arles (TER Avignon Centre ↔ Avignon TGV 6 min) ;
#   timetables arles/avignon (sam. 12/12 : 19/j, 26 min moy., 17 mini, 6 h 41-23 h 51, arrivée Avignon Centre). Prix : « à partir de 3 € » promo → non écrit.
#  arlestourisme.com fiche Amphithéâtre : 2/11/2026-28/02/2027 tous les jours 10 h 30-16 h 30, dernière entrée 16 h, fermé 25/12 et 1/01, 11 €/9 €, gratuit < 18 ans.
#  provence-alpes-cotedazur.com fiche Théâtre antique (màj 28/09/2026) : 2/11/2026-28/02/2027 10 h 30-16 h 30, dernière entrée 30 min avant.
#  arlestourisme.com « Arles en fêtes » : Calend'Arles 4-30/12/2026 ; marché de Noël place de la République lun.-jeu. 11-20 h, ven.-dim. 11-21 h ;
#   patinoire place de la République mêmes horaires, fermée 24/12 dès 17 h et 25/12 ; Salon des santonniers 14/11/2026-10/01/2027 10-18 h sauf 25/12 et 1/01 ;
#   grande parade et feu d'artifice mer. 23/12 dès 18 h.
#  sncf-connect.com article week-end Arles : « tout se fait à pied » depuis la gare.
#  Paris → Amboise : sncf-connect.com timetables paris/amboise (sam. 12/12 : 21/j, 7 directs TER depuis Austerlitz, 14 avec 1 correspondance
#   (7 à Saint-Pierre-des-Corps, 7 à Orléans), 1 h 58 moy., 1 h 17 mini, 6 h 06-23 h 28) ; amboise/paris (sam. 12/12 : 16/j, 4 directs 6 h 34, 9 h 02,
#   11 h 29, 18 h 54 vers Austerlitz, 2 h 07 moy., 1 h 31 mini, dernier 20 h 00).
#  chateau-amboise.com horaires (billetterie) : 1-17/12 9-12 h 30 et 14-17 h ; 18-24/12 et 26-31/12 9-17 h ; fermé 25/12 et 1/01 ; 2/01 9-17 h ;
#   domaine fermé 45 min après la billetterie. Infos pratiques : 17,30 € (avec HistoPad), étudiant 14,40 €, 7-18 ans 11 €, gratuit < 7 ans.
#   Accès : gare d'Amboise à 10 min à pied de l'entrée ; navettes municipales gare-centre.
#  vinci-closluce.com infos pratiques (màj 18/11/2026) : nov.-déc. 9-18 h, janvier 10-18 h, billetterie fermée 1 h avant, fermé 25/12 et 1/01, 20 €/15 € (7-18 ans).
#  Paris → Deauville : sncf-connect.com horaires paris/trouville-deauville (jeu. 10/12 : 8/j, 4 directs 7 h 27, 12 h 29, 16 h 08, 19 h 08, 4 via Lisieux,
#   2 h 41 moy., 2 h 15 mini, Saint-Lazare, 6 h 12-19 h 08) ; trouville-deauville/paris (sam. 12/12 : 8/j, 5 directs, 3 avec correspondance
#   8 h 09, 13 h 39, 19 h 33, 2 h 26 moy., 2 h 11 mini, 8 h 09-19 h 33).
#  Repris des pages du guide (nov. 2026) : gare au bord de la Touques, plage de Deauville à 10 min, halle aux poissons de Trouville 9-19 h tous les jours (OT),
#   Planches en accès libre, pont des Belges ; Clos Lucé à 500 m du château.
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
def T(s):  # typographie FR : espace insécable avant : ; ? !
    return re.sub(r' ([:;?!])(?=[\s<]|$)', N+r'\1', s)

# ---------- Avignon → Arles ----------
def arles(l):
    if l=='fr':
        A='../../provence/arles/'; V='../../provence/avignon/'
        return T(
 f'<p><a href="{A}">Arles</a> est à un quart d’heure d’<a href="{V}">Avignon</a> par le train le plus rapide. Voici les trains de la gare d’Avignon Centre, les derniers retours, les horaires d’hiver des arènes et du théâtre antique, et le programme de Noël des Calend’Arles.</p>'
 f'\n<h2>Les trains en un coup d’œil</h2><table class="tbl"><thead><tr><th>Sens</th><th>Trajets par jour</th><th>Le plus rapide</th><th>Premier / dernier départ</th></tr></thead><tbody>'
 f'<tr><td>Avignon Centre → Arles</td><td>18</td><td>15{N}min</td><td>5{N}h{N}53 / 20{N}h{N}44</td></tr>'
 f'<tr><td>Arles → Avignon Centre</td><td>19</td><td>17{N}min</td><td>6{N}h{N}41 / 23{N}h{N}51</td></tr></tbody></table>'
 f'<p>Horaires du samedi 12 décembre 2026 sur SNCF Connect. La durée moyenne est de 37{N}minutes à l’aller et 26 au retour, car certains trajets demandent une correspondance.</p>'
 f'\n<h2>Bon à savoir avant de partir</h2><ul>'
 f'<li><strong>Partez d’Avignon Centre</strong>, la gare au pied des remparts{N}: c’est de là que partent les trains directs. Vous arrivez en TGV à Avignon TGV{N}? Une navette TER relie les deux gares en 6{N}minutes (voir <a href="../gare-avignon-tgv-centre-ville/">comment aller de la gare d’Avignon TGV au centre-ville</a>).</li>'
 f'<li><strong>Le soir, le retour est plus facile que l’aller{N}:</strong> le dernier train pour Arles part à 20{N}h{N}44, mais le dernier retour vers Avignon quitte Arles à 23{N}h{N}51.</li>'
 f'<li><strong>À l’arrivée, tout se fait à pied{N}:</strong> arènes, théâtre antique, place du Forum et cloître Saint-Trophime sont dans le centre ancien.</li>'
 f'<li><strong>Prix{N}:</strong> SNCF Connect n’affiche pas de tarif fixe pour ce trajet{N}; regardez le prix du jour au moment de réserver.</li></ul>'
 f'\n<h2>Les monuments romains en hiver</h2><table class="tbl"><tbody>'
 f'<tr><td>Amphithéâtre (arènes)</td><td>tous les jours de 10{N}h{N}30 à 16{N}h{N}30 du 2{N}novembre 2026 au 28{N}février 2027, dernière entrée à 16{N}h{N}; fermé le 25{N}décembre et le 1er{N}janvier{N}; 11{N}€, 9{N}€ en tarif réduit, gratuit pour les moins de 18{N}ans</td></tr>'
 f'<tr><td>Théâtre antique</td><td>tous les jours de 10{N}h{N}30 à 16{N}h{N}30 sur la même période, dernière entrée 30{N}minutes avant la fermeture</td></tr></tbody></table>'
 f'<p>En hiver, les monuments ferment tôt{N}: prenez un train du matin pour avoir le temps de voir les arènes et le théâtre antique avant 16{N}h.</p>'
 f'\n<h2>Noël à Arles{N}: les Calend’Arles</h2><ul>'
 f'<li><strong>Marché de Noël{N}:</strong> place de la République, du 4 au 30{N}décembre 2026, de 11{N}h à 20{N}h du lundi au jeudi et de 11{N}h à 21{N}h du vendredi au dimanche.</li>'
 f'<li><strong>Patinoire{N}:</strong> autour de l’obélisque de la place de la République, aux mêmes horaires{N}; fermée le 24{N}décembre à partir de 17{N}h et le 25{N}décembre.</li>'
 f'<li><strong>Salon des santonniers{N}:</strong> du 14{N}novembre 2026 au 10{N}janvier 2027, tous les jours de 10{N}h à 18{N}h, sauf le 25{N}décembre et le 1er{N}janvier.</li>'
 f'<li><strong>Grande parade et feu d’artifice{N}:</strong> mercredi 23{N}décembre, à partir de 18{N}h. Pensez au dernier train (23{N}h{N}51) pour rentrer à Avignon.</li></ul>'
 f'\n<h2>Une journée à Arles</h2><ul>'
 f'<li><strong>Le matin{N}:</strong> les arènes, puis le théâtre antique, à deux pas.</li>'
 f'<li><strong>À midi{N}:</strong> la place du Forum, devant le café peint par Van Gogh.</li>'
 f'<li><strong>L’après-midi{N}:</strong> le cloître Saint-Trophime, puis le marché de Noël de la place de la République.</li></ul>'
 f'<p>Vous voulez aussi voir la <a href="../../provence/camargue/">Camargue</a> ou les <a href="../../provence/baux-de-provence/">Baux-de-Provence</a>{N}? Sans voiture, une excursion organisée au départ d’Avignon est le plus simple. Un jour de pluie{N}? Voir <a href="../que-faire-a-avignon-quand-il-pleut/">que faire à Avignon quand il pleut</a>.</p>'
 f'\n<p class="maj">Trains relevés le 11{N}décembre 2026 sur SNCF Connect (horaires du 12{N}décembre){N}; les horaires changent avec le service annuel du 13{N}décembre, vérifiez votre train le jour même. Horaires et prix des monuments et programme de Noël relevés le 11{N}décembre 2026 sur les sites de l’office de tourisme d’Arles et de la Région Sud.</p>')
    A='../../provence/arles/'; V='../../provence/avignon/'
    return (
 f'<p><a href="{A}">Arles</a> is a quarter of an hour from <a href="{V}">Avignon</a> on the fastest train. Here are the trains from Avignon Centre station, the last trains back, the winter hours of the amphitheatre and Roman theatre, and the Calend’Arles Christmas programme.</p>'
 '\n<h2>Trains at a glance</h2><table class="tbl"><thead><tr><th>Direction</th><th>Journeys a day</th><th>Fastest</th><th>First / last departure</th></tr></thead><tbody>'
 '<tr><td>Avignon Centre → Arles</td><td>18</td><td>15 min</td><td>5.53 am / 8.44 pm</td></tr>'
 '<tr><td>Arles → Avignon Centre</td><td>19</td><td>17 min</td><td>6.41 am / 11.51 pm</td></tr></tbody></table>'
 '<p>Timetable for Saturday 12 December 2026 on SNCF Connect. The average journey is 37 minutes out and 26 back, as some journeys involve a change.</p>'
 '\n<h2>Good to know before you go</h2><ul>'
 '<li><strong>Leave from Avignon Centre</strong>, the station at the foot of the ramparts: that is where the direct trains start. Arriving by TGV at Avignon TGV? A TER shuttle links the two stations in 6 minutes (see <a href="../avignon-tgv-to-city-centre/">how to get from Avignon TGV station to the city centre</a>).</li>'
 '<li><strong>In the evening, coming back is easier than going:</strong> the last train to Arles leaves at 8.44 pm, but the last one back to Avignon leaves Arles at 11.51 pm.</li>'
 '<li><strong>Once there, everything is on foot:</strong> the amphitheatre, Roman theatre, Place du Forum and Saint-Trophime cloister are all in the old town.</li>'
 '<li><strong>Fares:</strong> SNCF Connect shows no fixed fare for this route; check the price of the day when you book.</li></ul>'
 '\n<h2>The Roman monuments in winter</h2><table class="tbl"><tbody>'
 '<tr><td>Amphitheatre (arena)</td><td>daily, 10.30 am to 4.30 pm from 2 November 2026 to 28 February 2027, last entry 4 pm; closed on 25 December and 1 January; €11, €9 reduced, free under 18</td></tr>'
 '<tr><td>Roman theatre</td><td>daily, 10.30 am to 4.30 pm over the same period, last entry 30 minutes before closing</td></tr></tbody></table>'
 '<p>The monuments close early in winter: take a morning train to have time for the amphitheatre and the Roman theatre before 4 pm.</p>'
 '\n<h2>Christmas in Arles: the Calend’Arles</h2><ul>'
 '<li><strong>Christmas market:</strong> Place de la République, 4 to 30 December 2026, 11 am to 8 pm Monday to Thursday and 11 am to 9 pm Friday to Sunday.</li>'
 '<li><strong>Ice rink:</strong> around the obelisk on Place de la République, same hours; closed on 24 December from 5 pm and on 25 December.</li>'
 '<li><strong>Santon makers’ fair:</strong> 14 November 2026 to 10 January 2027, daily 10 am to 6 pm, except 25 December and 1 January.</li>'
 '<li><strong>Grand parade and fireworks:</strong> Wednesday 23 December, from 6 pm. Keep the last train (11.51 pm) in mind to get back to Avignon.</li></ul>'
 '\n<h2>A day in Arles</h2><ul>'
 '<li><strong>Morning:</strong> the amphitheatre, then the Roman theatre next door.</li>'
 '<li><strong>Lunch:</strong> Place du Forum, opposite the café Van Gogh painted.</li>'
 '<li><strong>Afternoon:</strong> the Saint-Trophime cloister, then the Christmas market on Place de la République.</li></ul>'
 '<p>Want to see the <a href="../../provence/camargue/">Camargue</a> or <a href="../../provence/baux-de-provence/">Les Baux-de-Provence</a> too? Without a car, an organised trip from Avignon is the easiest option. Rainy day? See <a href="../avignon-rainy-day/">what to do in Avignon when it rains</a>.</p>'
 '\n<p class="maj">Trains checked on 11 December 2026 on SNCF Connect (timetable for 12 December); times change with the new SNCF timetable on 13 December, so check your train on the day. Monument hours and prices and the Christmas programme checked on 11 December 2026 on the Arles tourist office and Région Sud websites.</p>')

PA=dict(photo='arles', og='arles', date='2026-12-11', acts=[({'fr':'provence/arles','en':'provence/arles'},0),({'fr':'provence/avignon','en':'provence/avignon'},0)],
 fr=dict(path='idees/avignon-arles-train', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='D’Avignon à Arles en train',
  title='D’Avignon à Arles en train : horaires et visites',
  desc='Avignon-Arles en 15 min, 18 trains par jour, dernier retour à 23 h 51. Arènes ouvertes 10 h 30-16 h 30 en hiver, marché de Noël jusqu’au 30 décembre.',
  h1='Comment aller d’Avignon à Arles en train',
  lead='Les trains, les derniers retours, les horaires d’hiver des arènes et le Noël d’Arles.',
  body=arles('fr'), book_lead='Les arènes, Arles à pied et la Camargue au départ d’Avignon.',
  faq=[('Combien de temps faut-il pour aller d’Avignon à Arles en train ?','15 minutes pour le train le plus rapide, 37 minutes en moyenne. On compte 18 trajets par jour depuis Avignon Centre (horaires du 12 décembre 2026).'),
       ('À quelle heure part le dernier train d’Arles pour Avignon ?','À 23 h 51, d’après SNCF Connect pour le samedi 12 décembre 2026. Les horaires changent le 13 décembre : vérifiez le jour même.'),
       ('Les arènes d’Arles sont-elles ouvertes en hiver ?','Oui, tous les jours de 10 h 30 à 16 h 30 jusqu’au 28 février 2027, dernière entrée à 16 h, sauf le 25 décembre et le 1er janvier. Entrée 11 €, gratuite pour les moins de 18 ans.'),
       ('Quand a lieu le marché de Noël d’Arles ?','Du 4 au 30 décembre 2026, place de la République : de 11 h à 20 h du lundi au jeudi et de 11 h à 21 h du vendredi au dimanche.')],
  cards_t='Nos guides de Provence', cards=[dict(href='provence/arles/',photo='arles',name='Arles',txt='Les arènes, le théâtre antique et Van Gogh.'),dict(href='provence/avignon/',photo='avignon',name='Avignon',txt='Le palais des Papes et le pont.'),dict(href='provence/camargue/',photo='camargue',name='La Camargue',txt='Flamants roses et chevaux blancs.')]),
 en=dict(path='ideas/avignon-to-arles-train', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Avignon to Arles by train',
  title='Avignon to Arles by Train: Times and Winter Visits',
  desc='Avignon-Arles in 15 min, 18 trains a day, last train back at 11.51 pm. Amphitheatre open 10.30 am-4.30 pm in winter, Christmas market until 30 December.',
  h1='How to get from Avignon to Arles by train',
  lead='Trains, last trains back, the amphitheatre’s winter hours and Christmas in Arles.',
  body=arles('en'), book_lead='The amphitheatre, Arles on foot and the Camargue from Avignon.',
  faq=[('How long is the train from Avignon to Arles?','15 minutes on the fastest train, 37 minutes on average. There are 18 journeys a day from Avignon Centre (timetable for 12 December 2026).'),
       ('What time is the last train from Arles to Avignon?','11.51 pm, according to SNCF Connect for Saturday 12 December 2026. Times change on 13 December: check on the day.'),
       ('Is the Arles amphitheatre open in winter?','Yes, daily from 10.30 am to 4.30 pm until 28 February 2027, last entry 4 pm, except 25 December and 1 January. Entry €11, free under 18.'),
       ('When is the Arles Christmas market?','From 4 to 30 December 2026 on Place de la République: 11 am to 8 pm Monday to Thursday and 11 am to 9 pm Friday to Sunday.')],
  cards_t='Our Provence guides', cards=[dict(href='provence/arles/',photo='arles',name='Arles',txt='The amphitheatre, Roman theatre and Van Gogh.'),dict(href='provence/avignon/',photo='avignon',name='Avignon',txt='The Popes’ Palace and the bridge.'),dict(href='provence/camargue/',photo='camargue',name='The Camargue',txt='Pink flamingos and white horses.')]))

# ---------- Paris → Amboise ----------
def amboise(l):
    if l=='fr':
        A='../../chateaux-de-la-loire/amboise/'
        return T(
 f'<p><a href="{A}">Amboise</a>, son château royal et le Clos Lucé de Léonard de Vinci se visitent dans la journée depuis Paris, sans voiture. Voici les trains directs et avec correspondance, les retours du soir et les horaires de décembre des deux châteaux, qui ne sont pas les mêmes.</p>'
 f'\n<h2>Les trains en un coup d’œil</h2><table class="tbl"><thead><tr><th>Sens</th><th>Trajets par jour</th><th>Directs</th><th>Le plus rapide</th><th>Premier / dernier départ</th></tr></thead><tbody>'
 f'<tr><td>Paris → Amboise</td><td>21</td><td>7 (TER depuis Paris-Austerlitz)</td><td>1{N}h{N}17</td><td>6{N}h{N}06 / 23{N}h{N}28</td></tr>'
 f'<tr><td>Amboise → Paris</td><td>16</td><td>4 (6{N}h{N}34, 9{N}h{N}02, 11{N}h{N}29, 18{N}h{N}54)</td><td>1{N}h{N}31</td><td>6{N}h{N}34 / 20{N}h{N}00</td></tr></tbody></table>'
 f'<p>Horaires du samedi 12 décembre 2026 sur SNCF Connect. Durée moyenne{N}: 1{N}h{N}58 à l’aller, 2{N}h{N}07 au retour.</p>'
 f'\n<h2>Direct ou avec correspondance{N}?</h2><ul>'
 f'<li><strong>Les TER directs</strong> partent de la gare de Paris-Austerlitz. Pas de changement, et le retour direct arrive aussi à Austerlitz.</li>'
 f'<li><strong>Les autres trajets</strong> demandent un changement{N}: soit à Saint-Pierre-des-Corps, après un TGV ou un OUIGO depuis Paris-Montparnasse, soit à Orléans.</li>'
 f'<li><strong>Le retour se prévoit{N}:</strong> le dernier départ d’Amboise vers Paris est à 20{N}h, et le dernier direct à 18{N}h{N}54.</li></ul>'
 f'\n<h2>De la gare aux châteaux</h2><p>La gare d’Amboise est à une dizaine de minutes à pied de l’entrée du château royal, d’après le site du château{N}; des navettes de la ville relient aussi la gare au centre. Le Clos Lucé est à environ 500{N}mètres du château, par une rue en pente du centre ancien.</p>'
 f'\n<h2>Les horaires de décembre</h2><table class="tbl"><thead><tr><th></th><th>Château royal</th><th>Clos Lucé</th></tr></thead><tbody>'
 f'<tr><td>1er-17{N}décembre</td><td>9{N}h-12{N}h{N}30 et 14{N}h-17{N}h (fermé à midi)</td><td>9{N}h-18{N}h</td></tr>'
 f'<tr><td>18-24 et 26-31{N}décembre</td><td>9{N}h-17{N}h</td><td>9{N}h-18{N}h</td></tr>'
 f'<tr><td>25{N}décembre et 1er{N}janvier</td><td>fermé</td><td>fermé</td></tr>'
 f'<tr><td>Prix adulte</td><td>17,30{N}€ avec l’HistoPad{N}; 11{N}€ de 7 à 18{N}ans</td><td>20{N}€{N}; 15{N}€ de 7 à 18{N}ans</td></tr></tbody></table>'
 f'<p>Au château royal, les heures sont celles de la billetterie{N}: le domaine ferme 45{N}minutes plus tard. Au Clos Lucé, la billetterie ferme une heure avant le site. Les deux sont gratuits pour les moins de 7{N}ans.</p>'
 f'\n<h2>Une journée à Amboise</h2><ul>'
 f'<li><strong>Le matin{N}:</strong> le château royal, la chapelle Saint-Hubert où repose Léonard de Vinci et les terrasses au-dessus de la Loire. Du 1er au 17{N}décembre, arrivez avant 12{N}h{N}30{N}: la billetterie ferme à l’heure du déjeuner.</li>'
 f'<li><strong>L’après-midi{N}:</strong> le Clos Lucé, la maison où Léonard a vécu ses dernières années, et son parc aux machines.</li>'
 f'<li><strong>Le soir{N}:</strong> train de retour vers Paris, le dernier direct part à 18{N}h{N}54.</li></ul>'
 f'<p>Envie d’un autre château{N}? <a href="../../chateaux-de-la-loire/chenonceau/">Chenonceau</a> est à une vingtaine de minutes d’Amboise. Autres excursions sans voiture{N}: <a href="../paris-fontainebleau-train/">Fontainebleau</a> et <a href="../paris-chantilly-train/">Chantilly</a>.</p>'
 f'\n<p class="maj">Trains relevés le 11{N}décembre 2026 sur SNCF Connect (horaires du 12{N}décembre){N}; les horaires changent avec le service annuel du 13{N}décembre, vérifiez votre train le jour même. Horaires, prix et accès relevés le 11{N}décembre 2026 sur les sites du château royal d’Amboise et du Clos Lucé.</p>')
    A='../../loire-valley/amboise/'
    return (
 f'<p><a href="{A}">Amboise</a>, its royal château and Leonardo da Vinci’s Clos Lucé make an easy day trip from Paris without a car. Here are the direct and connecting trains, the evening trains back and the December hours of both châteaux, which are not the same.</p>'
 '\n<h2>Trains at a glance</h2><table class="tbl"><thead><tr><th>Direction</th><th>Journeys a day</th><th>Direct</th><th>Fastest</th><th>First / last departure</th></tr></thead><tbody>'
 '<tr><td>Paris → Amboise</td><td>21</td><td>7 (TER from Paris-Austerlitz)</td><td>1 h 17</td><td>6.06 am / 11.28 pm</td></tr>'
 '<tr><td>Amboise → Paris</td><td>16</td><td>4 (6.34 am, 9.02 am, 11.29 am, 6.54 pm)</td><td>1 h 31</td><td>6.34 am / 8 pm</td></tr></tbody></table>'
 '<p>Timetable for Saturday 12 December 2026 on SNCF Connect. Average journey: 1 h 58 out, 2 h 07 back.</p>'
 '\n<h2>Direct or with a change?</h2><ul>'
 '<li><strong>Direct TER trains</strong> leave from Paris-Austerlitz station. No change, and the direct trains back also arrive at Austerlitz.</li>'
 '<li><strong>Other journeys</strong> involve one change: either at Saint-Pierre-des-Corps, after a TGV or OUIGO from Paris-Montparnasse, or at Orléans.</li>'
 '<li><strong>Plan your return:</strong> the last departure from Amboise to Paris is at 8 pm, and the last direct train at 6.54 pm.</li></ul>'
 '\n<h2>From the station to the châteaux</h2><p>Amboise station is about a ten-minute walk from the royal château’s entrance, according to the château’s website; town shuttles also link the station to the centre. The Clos Lucé is about 500 metres from the château, up a sloping street in the old town.</p>'
 '\n<h2>December opening hours</h2><table class="tbl"><thead><tr><th></th><th>Royal château</th><th>Clos Lucé</th></tr></thead><tbody>'
 '<tr><td>1-17 December</td><td>9 am-12.30 pm and 2-5 pm (closed at lunchtime)</td><td>9 am-6 pm</td></tr>'
 '<tr><td>18-24 and 26-31 December</td><td>9 am-5 pm</td><td>9 am-6 pm</td></tr>'
 '<tr><td>25 December and 1 January</td><td>closed</td><td>closed</td></tr>'
 '<tr><td>Adult price</td><td>€17.30 with the HistoPad; €11 for ages 7 to 18</td><td>€20; €15 for ages 7 to 18</td></tr></tbody></table>'
 '<p>At the royal château, the times are those of the ticket office: the grounds close 45 minutes later. At the Clos Lucé, the ticket office closes an hour before the site. Both are free for under-7s.</p>'
 '\n<h2>A day in Amboise</h2><ul>'
 '<li><strong>Morning:</strong> the royal château, the Saint-Hubert chapel where Leonardo da Vinci lies, and the terraces above the Loire. From 1 to 17 December, arrive before 12.30 pm: the ticket office closes over lunch.</li>'
 '<li><strong>Afternoon:</strong> the Clos Lucé, the house where Leonardo spent his last years, and its park of machines.</li>'
 '<li><strong>Evening:</strong> train back to Paris; the last direct train leaves at 6.54 pm.</li></ul>'
 '<p>Fancy another château? <a href="../../loire-valley/chenonceau/">Chenonceau</a> is about twenty minutes from Amboise. Other car-free day trips: <a href="../paris-to-fontainebleau-train/">Fontainebleau</a> and <a href="../paris-to-chantilly-train/">Chantilly</a>.</p>'
 '\n<p class="maj">Trains checked on 11 December 2026 on SNCF Connect (timetable for 12 December); times change with the new SNCF timetable on 13 December, so check your train on the day. Hours, prices and access checked on 11 December 2026 on the Château royal d’Amboise and Clos Lucé websites.</p>')

PB=dict(photo='amboise', og='amboise', date='2026-12-11', acts=[({'fr':'chateaux-de-la-loire/amboise','en':'loire-valley/amboise'},0)],
 fr=dict(path='idees/paris-amboise-train', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De Paris à Amboise en train',
  title='De Paris à Amboise en train : horaires et châteaux',
  desc='Paris-Amboise en 1 h 17 au plus vite, 7 TER directs depuis Austerlitz. Horaires de décembre du château royal et du Clos Lucé, fermés le 25.',
  h1='Comment aller de Paris à Amboise en train',
  lead='Trains directs depuis Austerlitz, retours du soir et horaires de décembre des châteaux.',
  body=amboise('fr'), book_lead='Billets du château royal et du Clos Lucé, et excursions dans la vallée de la Loire.',
  faq=[('Y a-t-il un train direct de Paris à Amboise ?','Oui : 7 TER directs par jour au départ de Paris-Austerlitz, sur 21 trajets (horaires du 12 décembre 2026). Les autres demandent un changement à Saint-Pierre-des-Corps ou à Orléans.'),
       ('Combien de temps dure le trajet Paris-Amboise en train ?','1 h 17 pour le plus rapide, 1 h 58 en moyenne.'),
       ('À quelle heure part le dernier train d’Amboise pour Paris ?','À 20 h, et le dernier direct à 18 h 54, d’après SNCF Connect pour le samedi 12 décembre 2026. Les horaires changent le 13 décembre : vérifiez le jour même.'),
       ('Le château d’Amboise est-il ouvert en décembre ?','Oui, sauf le 25 décembre. Du 1er au 17 décembre, la billetterie ouvre de 9 h à 12 h 30 et de 14 h à 17 h ; du 18 au 31 décembre, de 9 h à 17 h. Le Clos Lucé est ouvert de 9 h à 18 h.')],
  cards_t='Nos guides des châteaux de la Loire', cards=[dict(href='chateaux-de-la-loire/amboise/',photo='amboise',name='Amboise',txt='Le château royal et le Clos Lucé.'),dict(href='chateaux-de-la-loire/chenonceau/',photo='chenonceau',name='Chenonceau',txt='Le château bâti sur le Cher.'),dict(href='chateaux-de-la-loire/chambord/',photo='chambord',name='Chambord',txt='Le plus grand château de la Loire.')]),
 en=dict(path='ideas/paris-to-amboise-train', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Paris to Amboise by train',
  title='Paris to Amboise by Train: Times and Château Hours',
  desc='Paris-Amboise in 1 h 17 at the fastest, 7 direct TER trains from Austerlitz. December hours of the royal château and Clos Lucé, closed on the 25th.',
  h1='How to get from Paris to Amboise by train',
  lead='Direct trains from Austerlitz, evening trains back and the châteaux’ December hours.',
  body=amboise('en'), book_lead='Royal château and Clos Lucé tickets, and Loire Valley tours.',
  faq=[('Is there a direct train from Paris to Amboise?','Yes: 7 direct TER trains a day from Paris-Austerlitz, out of 21 journeys (timetable for 12 December 2026). The others involve a change at Saint-Pierre-des-Corps or Orléans.'),
       ('How long is the train from Paris to Amboise?','1 h 17 on the fastest, 1 h 58 on average.'),
       ('What time is the last train from Amboise to Paris?','8 pm, and the last direct train at 6.54 pm, according to SNCF Connect for Saturday 12 December 2026. Times change on 13 December: check on the day.'),
       ('Is the Château d’Amboise open in December?','Yes, except on 25 December. From 1 to 17 December the ticket office opens 9 am-12.30 pm and 2-5 pm; from 18 to 31 December, 9 am-5 pm. The Clos Lucé is open 9 am-6 pm.')],
  cards_t='Our Loire Valley guides', cards=[dict(href='loire-valley/amboise/',photo='amboise',name='Amboise',txt='The royal château and the Clos Lucé.'),dict(href='loire-valley/chenonceau/',photo='chenonceau',name='Chenonceau',txt='The château built across the Cher.'),dict(href='loire-valley/chambord/',photo='chambord',name='Chambord',txt='The Loire’s largest château.')]))

# ---------- Paris → Deauville ----------
def deauville(l):
    if l=='fr':
        D='../../normandie/deauville/'; Tr='../../normandie/trouville/'
        return T(
 f'<p><a href="{D}">Deauville</a> et <a href="{Tr}">Trouville</a> partagent la même gare, à un peu plus de deux heures de Paris-Saint-Lazare. Voici les trains directs, ceux qui changent à Lisieux, le dernier retour et une journée à la mer en hiver, sans voiture.</p>'
 f'\n<h2>Les trains en un coup d’œil</h2><table class="tbl"><thead><tr><th>Sens</th><th>Trajets par jour</th><th>Directs</th><th>Le plus rapide</th><th>Premier / dernier départ</th></tr></thead><tbody>'
 f'<tr><td>Paris-Saint-Lazare → Trouville-Deauville</td><td>8</td><td>4 (7{N}h{N}27, 12{N}h{N}29, 16{N}h{N}08, 19{N}h{N}08)</td><td>2{N}h{N}15</td><td>6{N}h{N}12 / 19{N}h{N}08</td></tr>'
 f'<tr><td>Trouville-Deauville → Paris</td><td>8</td><td>5</td><td>2{N}h{N}11</td><td>8{N}h{N}09 / 19{N}h{N}33</td></tr></tbody></table>'
 f'<p>Horaires du jeudi 10{N}décembre (aller) et du samedi 12{N}décembre 2026 (retour) sur SNCF Connect. Durée moyenne{N}: 2{N}h{N}41 à l’aller, 2{N}h{N}26 au retour.</p>'
 f'\n<h2>Direct ou par Lisieux{N}?</h2><ul>'
 f'<li><strong>À l’aller,</strong> la moitié des trains sont directs{N}; les autres (6{N}h{N}12, 8{N}h{N}29, 13{N}h{N}56 et 18{N}h{N}08) changent à Lisieux.</li>'
 f'<li><strong>Au retour,</strong> les départs de 8{N}h{N}09, 13{N}h{N}39 et 19{N}h{N}33 ont une correspondance{N}; les cinq autres sont directs.</li>'
 f'<li><strong>Le dernier retour</strong> part à 19{N}h{N}33{N}: pour une journée, prenez le direct de 7{N}h{N}27 à Saint-Lazare.</li>'
 f'<li><strong>Prix{N}:</strong> SNCF Connect n’affiche pas de tarif fixe pour ce trajet{N}; regardez le prix du jour au moment de réserver.</li></ul>'
 f'\n<h2>À l’arrivée</h2><p>La gare Trouville-Deauville est au bord de la Touques, entre les deux villes. À gauche en sortant, Trouville et son port sont à quelques minutes{N}; la plage de Deauville est à une dizaine de minutes à pied. Le pont des Belges relie les deux rives.</p>'
 f'\n<h2>Une journée à la mer en hiver</h2><ul>'
 f'<li><strong>Le matin, Deauville{N}:</strong> les Planches et la grande plage, en accès libre toute l’année, et les villas normandes autour du casino. La plage presque vide de l’hiver a un charme particulier.</li>'
 f'<li><strong>À midi, Trouville{N}:</strong> la halle aux poissons, sur le quai, dont les poissonneries sont ouvertes tous les jours de l’année de 9{N}h à 19{N}h{N}: on y achète et on y déguste fruits de mer et poissons.</li>'
 f'<li><strong>L’après-midi{N}:</strong> la promenade de Trouville et ses villas Belle Époque, puis retour à la gare à pied.</li></ul>'
 f'<p>Autres excursions en Normandie sans voiture{N}: <a href="../paris-rouen-train/">Paris-Rouen en train</a> et <a href="../paris-bayeux-train/">Paris-Bayeux en train</a>. <a href="../../normandie/honfleur/">Honfleur</a> est à une vingtaine de minutes de Deauville en voiture.</p>'
 f'\n<p class="maj">Trains relevés le 11{N}décembre 2026 sur SNCF Connect (horaires des 10 et 12{N}décembre){N}; les horaires changent avec le service annuel du 13{N}décembre, vérifiez votre train le jour même. Gare, plage et halle aux poissons relevées en novembre 2026 auprès des offices de tourisme.</p>')
    D='../../normandy/deauville/'; Tr='../../normandy/trouville/'
    return (
 f'<p><a href="{D}">Deauville</a> and <a href="{Tr}">Trouville</a> share the same station, just over two hours from Paris-Saint-Lazare. Here are the direct trains, those that change at Lisieux, the last train back and a car-free winter day by the sea.</p>'
 '\n<h2>Trains at a glance</h2><table class="tbl"><thead><tr><th>Direction</th><th>Journeys a day</th><th>Direct</th><th>Fastest</th><th>First / last departure</th></tr></thead><tbody>'
 '<tr><td>Paris-Saint-Lazare → Trouville-Deauville</td><td>8</td><td>4 (7.27 am, 12.29 pm, 4.08 pm, 7.08 pm)</td><td>2 h 15</td><td>6.12 am / 7.08 pm</td></tr>'
 '<tr><td>Trouville-Deauville → Paris</td><td>8</td><td>5</td><td>2 h 11</td><td>8.09 am / 7.33 pm</td></tr></tbody></table>'
 '<p>Timetables for Thursday 10 December (out) and Saturday 12 December 2026 (back) on SNCF Connect. Average journey: 2 h 41 out, 2 h 26 back.</p>'
 '\n<h2>Direct or via Lisieux?</h2><ul>'
 '<li><strong>Going,</strong> half the trains are direct; the others (6.12 am, 8.29 am, 1.56 pm and 6.08 pm) change at Lisieux.</li>'
 '<li><strong>Coming back,</strong> the 8.09 am, 1.39 pm and 7.33 pm departures involve a change; the other five are direct.</li>'
 '<li><strong>The last train back</strong> leaves at 7.33 pm: for a day trip, take the 7.27 am direct train from Saint-Lazare.</li>'
 '<li><strong>Fares:</strong> SNCF Connect shows no fixed fare for this route; check the price of the day when you book.</li></ul>'
 '\n<h2>When you arrive</h2><p>Trouville-Deauville station sits on the Touques river, between the two towns. Trouville and its harbour are a few minutes away; Deauville beach is about a ten-minute walk. The Pont des Belges links the two banks.</p>'
 '\n<h2>A winter day by the sea</h2><ul>'
 '<li><strong>Morning, Deauville:</strong> the Planches boardwalk and the wide beach, open to all year-round, and the Norman villas around the casino. The near-empty winter beach has a charm of its own.</li>'
 '<li><strong>Lunch, Trouville:</strong> the fish market on the quay, whose fishmongers are open every day of the year from 9 am to 7 pm: buy or eat seafood and fish on the spot.</li>'
 '<li><strong>Afternoon:</strong> Trouville’s promenade and Belle Époque villas, then walk back to the station.</li></ul>'
 '<p>Other car-free Normandy day trips: <a href="../paris-to-rouen-train/">Paris to Rouen by train</a> and <a href="../paris-to-bayeux-train/">Paris to Bayeux by train</a>. <a href="../../normandy/honfleur/">Honfleur</a> is about twenty minutes from Deauville by car.</p>'
 '\n<p class="maj">Trains checked on 11 December 2026 on SNCF Connect (timetables for 10 and 12 December); times change with the new SNCF timetable on 13 December, so check your train on the day. Station, beach and fish market details checked in November 2026 with the tourist offices.</p>')

PC=dict(photo='deauville', og='deauville', date='2026-12-11', acts=[],
 fr=dict(path='idees/paris-deauville-train', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De Paris à Deauville en train',
  title='De Paris à Deauville en train : horaires et directs',
  desc='Paris Saint-Lazare-Deauville en 2 h 15 au plus vite, 8 trains par jour dont 4 directs, dernier retour à 19 h 33. Une journée à Deauville et Trouville.',
  h1='Comment aller de Paris à Deauville en train',
  lead='Trains directs ou par Lisieux, dernier retour et une journée à Deauville et Trouville.',
  body=deauville('fr'), book_lead='Activités et visites à Deauville et sur la Côte Fleurie.',
  faq=[('Combien de temps dure le trajet Paris-Deauville en train ?','2 h 15 pour le train direct le plus rapide, 2 h 41 en moyenne, au départ de Paris-Saint-Lazare (horaires du 10 décembre 2026).'),
       ('Y a-t-il des trains directs de Paris à Deauville ?','Oui, 4 sur 8 trajets par jour : 7 h 27, 12 h 29, 16 h 08 et 19 h 08. Les autres changent à Lisieux.'),
       ('À quelle heure part le dernier train de Deauville pour Paris ?','À 19 h 33, d’après SNCF Connect pour le samedi 12 décembre 2026. Les horaires changent le 13 décembre : vérifiez le jour même.'),
       ('La gare de Deauville est-elle loin de la plage ?','Non : la gare Trouville-Deauville est entre les deux villes, à une dizaine de minutes à pied de la plage de Deauville et à quelques minutes du port de Trouville.')],
  cards_t='Nos guides de Normandie', cards=[dict(href='normandie/deauville/',photo='deauville',name='Deauville',txt='Les Planches et la grande plage.'),dict(href='normandie/trouville/',photo='trouville',name='Trouville-sur-Mer',txt='Le port et la halle aux poissons.'),dict(href='normandie/honfleur/',photo='honfleur',name='Honfleur',txt='Le Vieux Bassin et l’église en bois.')]),
 en=dict(path='ideas/paris-to-deauville-train', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Paris to Deauville by train',
  title='Paris to Deauville by Train: Times and Direct Trains',
  desc='Paris Saint-Lazare to Deauville in 2 h 15 at the fastest, 8 trains a day including 4 direct, last train back at 7.33 pm. A day in Deauville and Trouville.',
  h1='How to get from Paris to Deauville by train',
  lead='Direct trains or via Lisieux, the last train back and a day in Deauville and Trouville.',
  body=deauville('en'), book_lead='Activities and tours in Deauville and on the Côte Fleurie.',
  faq=[('How long is the train from Paris to Deauville?','2 h 15 on the fastest direct train, 2 h 41 on average, from Paris-Saint-Lazare (timetable for 10 December 2026).'),
       ('Are there direct trains from Paris to Deauville?','Yes, 4 of the 8 daily journeys: 7.27 am, 12.29 pm, 4.08 pm and 7.08 pm. The others change at Lisieux.'),
       ('What time is the last train from Deauville to Paris?','7.33 pm, according to SNCF Connect for Saturday 12 December 2026. Times change on 13 December: check on the day.'),
       ('Is Deauville station far from the beach?','No: Trouville-Deauville station is between the two towns, about a ten-minute walk from Deauville beach and a few minutes from Trouville harbour.')],
  cards_t='Our Normandy guides', cards=[dict(href='normandy/deauville/',photo='deauville',name='Deauville',txt='The Planches and the wide beach.'),dict(href='normandy/trouville/',photo='trouville',name='Trouville-sur-Mer',txt='The harbour and the fish market.'),dict(href='normandy/honfleur/',photo='honfleur',name='Honfleur',txt='The Old Harbour and the wooden church.')]))

for P in (PA,PB,PC):
    for l in ('fr','en'):
        P[l]['faq']=[(T(q),T(a)) if l=='fr' else (q,a) for q,a in P[l]['faq']]
        P[l]['title']=T(P[l]['title']) if l=='fr' else P[l]['title']; P[l]['desc']=T(P[l]['desc']) if l=='fr' else P[l]['desc']
        assert len(P[l]['title'])<=58,(l,P[l]['title'],len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,P[l]['desc'],len(P[l]['desc']))
for P in (PA,PB,PC):
    for l in ('fr','en'):
        if not P['acts']:
            P['acts']=[]
        out=build(P,l); print(out)
        if P is PC:
            c=card_from(l,'normandie/deauville' if l=='fr' else 'normandy/deauville',['d50417-ttd','deauville-l33006'],
                'idees-paris-deauville-train' if l=='fr' else 'ideas-paris-to-deauville-train',
                'Activités à Deauville et Trouville' if l=='fr' else 'Things to do in Deauville and Trouville',
                'Visites, balades et excursions sur la Côte Fleurie.' if l=='fr' else 'Tours, walks and trips on the Côte Fleurie.',
                ['Voir les activités','Billets'] if l=='fr' else ['See activities','Tickets'])
            t=open(out).read(); t=re.sub(r'(<ul class="acts">)(.*?)(</ul>)',lambda m:m.group(1)+m.group(2)+c+m.group(3),t,count=1,flags=re.S); open(out,'w').write(t)
