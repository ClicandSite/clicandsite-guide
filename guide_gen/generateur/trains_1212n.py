# Pages « De Paris à Caen en train » et « De Bordeaux à Sarlat en train » FR+EN (12/12/2026, passage de 1 h 47) — programme 8 + Noël.
# Sources relevées le 12/12/2026 (nuit) :
#  sncf-connect.com/train/horaires/paris/caen (jeu. 10/12 : 19 trajets, 16 directs, 1 h 54 mini, 2 h 10 moy., Saint-Lazare, 6 h 12-20 h 59 ;
#   directs 6 h 12, 8 h 29, 9 h 59, 10 h 58, 11 h 59, 12 h 59 ... 19 h 59, 20 h 59) ; prix non affiché.
#  sncf-connect.com/train/horaires/caen/paris (dim. 13/12, nouveau service : 21 trajets, 15 directs, 6 via Lisieux, 1 h 55 mini, 2 h 06 moy.,
#   8 h 06-22 h 02, tous vers Saint-Lazare).
#  memorial-caen.com/your-visit : déc. 2026 9 h 30-18 h ; fermé 2, 9, 16 et 25/12/2026 et 1/01/2027 ; 2-3/01 9-18 h ; fermeture annuelle
#   4-25/01/2027 ; 26/01-31/03 9-18 h ; billetterie fermée 1 h 15 avant ; 20,80 € / 18,50 € (10-18 ans, + 65 ans) / famille 53 €.
#  sncf-connect.com article « Caen et les plages du Débarquement » (màj 12/04/2024) : tram 1 → Université puis bus 2 → Mémorial (Twisto).
#  sncf-connect.com/en-en/train/route/bordeaux/sarlat-la-caneda (sam. 12/12 : 5 TER directs 7 h 38, 9 h 41, 13 h 39, 15 h 48, 17 h 41 ;
#   2 h 23 mini, 2 h 28 moy. ; arrêts Saint-Émilion et Bergerac ; « à partir de 35 € » 2de classe).
#  sncf-connect.com/en-en/train/route/sarlat-la-caneda/bordeaux (sam. 12/12 : 6 directs 6 h 19, 9 h 10, 12 h 47, 15 h 00, 17 h 21, 19 h 03 ;
#   2 h 20 mini, 2 h 30 moy. ; dernier arrive 21 h 23 ; dès 35 €).
#  ter.sncf.com gare de Sarlat : 1 avenue de la Gare, ligne A SarlatBus.
#  sarlat-tourisme.com « Marché de Noël et sa patinoire » : 2-31/12/2026, place de la Grande Rigaudie, tous les jours 10-20 h, ven.-sam. → 22 h,
#   village de 70 chalets, patinoire ; jds.fr (màj 6/11/2026) : entrée gratuite, la Corse à l'honneur.
#  Repris des pages du guide (nov. 2026) : marché du samedi et du mercredi matin, marché aux truffes le samedi matin de décembre à mi-mars ;
#   château de Caen (enceinte libre et gratuite), abbaye aux Hommes.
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

def H(h,m=None): return f'{h}{N}h' + (f'{N}{m}' if m else '')
def caen(l):
    if l=='fr':
        C='../../normandie/caen/'
        return T(
 f'<p><a href="{C}">Caen</a> est à deux heures de Paris-Saint-Lazare, avec un train direct presque toutes les heures. Le Mémorial, le château et l’abbaye aux Hommes se visitent facilement dans la journée. Voici les trains, les horaires d’hiver du Mémorial et ses jours de fermeture.</p>'
 f'\n<h2>Les trains en un coup d’œil</h2><table class="tbl"><thead><tr><th>Sens</th><th>Trajets par jour</th><th>Directs</th><th>Le plus rapide</th><th>Premier / dernier départ</th></tr></thead><tbody>'
 f'<tr><td>Paris → Caen</td><td>19</td><td>16, depuis Paris-Saint-Lazare</td><td>1{N}h{N}54</td><td>6{N}h{N}12 / 20{N}h{N}59</td></tr>'
 f'<tr><td>Caen → Paris</td><td>21</td><td>15 (les autres avec un changement à Lisieux)</td><td>1{N}h{N}55</td><td>8{N}h{N}06 / 22{N}h{N}02</td></tr></tbody></table>'
 f'<p>Horaires SNCF Connect du jeudi 10 décembre 2026 pour l’aller et du dimanche 13 décembre 2026 pour le retour. Durée moyenne{N}: 2{N}h{N}10 à l’aller, 2{N}h{N}06 au retour.</p>'
 f'\n<h2>Quel train prendre{N}?</h2><ul>'
 f'<li><strong>Tous les trains partent de Paris-Saint-Lazare.</strong> En journée, un direct part presque toutes les heures, souvent à la 59e minute (9{N}h{N}59, 10{N}h{N}58, 11{N}h{N}59, 12{N}h{N}59…).</li>'
 f'<li><strong>Les plus rapides</strong> mettent 1{N}h{N}54 (10{N}h{N}58 et 12{N}h{N}59 ce jeudi-là). Évitez les trajets avec correspondance, qui peuvent dépasser 2{N}h{N}30.</li>'
 f'<li><strong>Pour le retour</strong>, le dimanche 13 décembre, les directs se succèdent jusqu’à 22{N}h{N}02 (arrivée 23{N}h{N}58 à Saint-Lazare).</li>'
 f'<li><strong>Prix{N}:</strong> SNCF Connect n’affiche pas de tarif fixe pour ce trajet{N}; comparez le prix du jour au moment de réserver.</li></ul>'
 f'\n<h2>Le Mémorial de Caen en hiver</h2><table class="tbl"><tbody>'
 f'<tr><td>Décembre 2026</td><td>9{N}h{N}30-18{N}h, sauf les 2, 9, 16 et 25 décembre (fermé)</td></tr>'
 f'<tr><td>1er{N}janvier 2027</td><td>fermé</td></tr>'
 f'<tr><td>2 et 3{N}janvier 2027</td><td>9{N}h-18{N}h</td></tr>'
 f'<tr><td>Du 4 au 25{N}janvier 2027</td><td>fermeture annuelle</td></tr>'
 f'<tr><td>À partir du 26{N}janvier 2027</td><td>9{N}h-18{N}h</td></tr>'
 f'<tr><td>Prix</td><td>20,80{N}€{N}; 18,50{N}€ de 10 à 18{N}ans et après 65{N}ans{N}; billet famille 53{N}€</td></tr></tbody></table>'
 f'<p>La billetterie sur place ferme 1{N}h{N}15 avant le musée. Comptez au moins trois heures de visite. Le Mémorial n’est pas dans le centre{N}: depuis la gare, prenez le tram 1 jusqu’à Université puis le bus 2 jusqu’à l’arrêt Mémorial (réseau Twisto{N}; vérifiez l’itinéraire du jour).</p>'
 f'\n<h2>Une journée à Caen</h2><ul>'
 f'<li><strong>Le matin{N}:</strong> direct de 8{N}h{N}29 (arrivée 10{N}h{N}37), puis le Mémorial.</li>'
 f'<li><strong>L’après-midi{N}:</strong> l’enceinte du château, libre et gratuite, et l’abbaye aux Hommes, où repose Guillaume le Conquérant.</li>'
 f'<li><strong>Le soir{N}:</strong> un direct vers Paris en fin d’après-midi ou en soirée{N}; vérifiez l’horaire de votre jour.</li></ul>'
 f'<p>Pour les plages du Débarquement sans voiture, voir <a href="../paris-bayeux-train/">comment aller de Paris à Bayeux en train</a>{N}; autres excursions en train en Normandie{N}: <a href="../paris-rouen-train/">Rouen</a> et <a href="../paris-deauville-train/">Deauville</a>.</p>'
 f'\n<p class="maj">Trains relevés le 12{N}décembre 2026 sur SNCF Connect (aller{N}: horaire du 10{N}décembre{N}; retour{N}: horaire du 13{N}décembre, premier jour du nouveau service annuel){N}; vérifiez votre train le jour même. Horaires et prix du Mémorial relevés le 12{N}décembre 2026 sur le site du Mémorial{N}; ils peuvent changer, vérifiez avant de partir.</p>')
    C='../../normandy/caen/'
    return (
 f'<p><a href="{C}">Caen</a> is two hours from Paris-Saint-Lazare, with a direct train almost every hour. The Mémorial, the castle and the Abbaye aux Hommes are easy to see in a day. Here are the trains, the Mémorial’s winter hours and its closing days.</p>'
 '\n<h2>Trains at a glance</h2><table class="tbl"><thead><tr><th>Direction</th><th>Journeys a day</th><th>Direct</th><th>Fastest</th><th>First / last departure</th></tr></thead><tbody>'
 '<tr><td>Paris → Caen</td><td>19</td><td>16, from Paris-Saint-Lazare</td><td>1 h 54</td><td>6.12 am / 8.59 pm</td></tr>'
 '<tr><td>Caen → Paris</td><td>21</td><td>15 (the others with a change at Lisieux)</td><td>1 h 55</td><td>8.06 am / 10.02 pm</td></tr></tbody></table>'
 '<p>SNCF Connect timetables for Thursday 10 December 2026 (out) and Sunday 13 December 2026 (back). Average journey: 2 h 10 out, 2 h 06 back.</p>'
 '\n<h2>Which train to take?</h2><ul>'
 '<li><strong>All trains leave from Paris-Saint-Lazare.</strong> During the day there is a direct train almost every hour, often at 59 minutes past (9.59 am, 10.58 am, 11.59 am, 12.59 pm…).</li>'
 '<li><strong>The fastest</strong> take 1 h 54 (10.58 am and 12.59 pm that Thursday). Avoid journeys with a change, which can take over 2 h 30.</li>'
 '<li><strong>Going back</strong>, on Sunday 13 December direct trains run until 10.02 pm (arriving at Saint-Lazare at 11.58 pm).</li>'
 '<li><strong>Price:</strong> SNCF Connect shows no fixed fare for this route; compare the day’s price when you book.</li></ul>'
 '\n<h2>The Caen Mémorial in winter</h2><table class="tbl"><tbody>'
 '<tr><td>December 2026</td><td>9.30 am-6 pm, except 2, 9, 16 and 25 December (closed)</td></tr>'
 '<tr><td>1 January 2027</td><td>closed</td></tr>'
 '<tr><td>2 and 3 January 2027</td><td>9 am-6 pm</td></tr>'
 '<tr><td>4 to 25 January 2027</td><td>annual closure</td></tr>'
 '<tr><td>From 26 January 2027</td><td>9 am-6 pm</td></tr>'
 '<tr><td>Price</td><td>€20.80; €18.50 for ages 10 to 18 and over-65s; family ticket €53</td></tr></tbody></table>'
 '<p>The on-site ticket office closes 1 h 15 before the museum. Allow at least three hours. The Mémorial is outside the centre: from the station, take tram 1 to Université, then bus 2 to the Mémorial stop (Twisto network; check the day’s route).</p>'
 '\n<h2>A day in Caen</h2><ul>'
 '<li><strong>Morning:</strong> the 8.29 am direct train (arriving 10.37 am), then the Mémorial.</li>'
 '<li><strong>Afternoon:</strong> the castle walls, free to walk around, and the Abbaye aux Hommes, where William the Conqueror is buried.</li>'
 '<li><strong>Evening:</strong> a direct train back to Paris in the late afternoon or evening; check the times for your day.</li></ul>'
 '<p>For the D-Day beaches without a car, see <a href="../paris-to-bayeux-train/">how to get from Paris to Bayeux by train</a>; other train trips in Normandy: <a href="../paris-to-rouen-train/">Rouen</a> and <a href="../paris-to-deauville-train/">Deauville</a>.</p>'
 '\n<p class="maj">Trains checked on 12 December 2026 on SNCF Connect (out: timetable for 10 December; back: timetable for 13 December, the first day of the new yearly timetable); check your train on the day. Mémorial hours and prices checked on 12 December 2026 on the Mémorial’s website; they may change, check before you go.</p>')

def sarlat(l):
    if l=='fr':
        S='../../aquitaine/sarlat-la-caneda/'
        return T(
 f'<p>Des TER directs relient Bordeaux-Saint-Jean à <a href="{S}">Sarlat</a> en un peu moins de deux heures et demie, en passant par Saint-Émilion et Bergerac. En décembre, l’aller-retour dans la journée permet de voir la vieille ville et le marché de Noël, ouvert jusqu’à 22{N}h le vendredi et le samedi.</p>'
 f'\n<h2>Les trains en un coup d’œil</h2><table class="tbl"><thead><tr><th>Sens</th><th>Trains par jour</th><th>Départs</th><th>Le plus rapide</th></tr></thead><tbody>'
 f'<tr><td>Bordeaux → Sarlat</td><td>5 directs</td><td>7{N}h{N}38, 9{N}h{N}41, 13{N}h{N}39, 15{N}h{N}48, 17{N}h{N}41</td><td>2{N}h{N}23</td></tr>'
 f'<tr><td>Sarlat → Bordeaux</td><td>6 directs</td><td>6{N}h{N}19, 9{N}h{N}10, 12{N}h{N}47, 15{N}h{N}00, 17{N}h{N}21, 19{N}h{N}03</td><td>2{N}h{N}20</td></tr></tbody></table>'
 f'<p>Horaires SNCF Connect du samedi 12 décembre 2026. Durée moyenne{N}: 2{N}h{N}28 à l’aller, 2{N}h{N}30 au retour. Billets à partir de 35{N}€ l’aller en 2de classe selon SNCF Connect, sur certains trains et dans la limite des places.</p>'
 f'\n<h2>Bon à savoir</h2><ul>'
 f'<li><strong>Peu de trains{N}:</strong> avec 5 ou 6 trains par sens, ne ratez pas le retour. Le dernier train vers Bordeaux part à 19{N}h{N}03 (arrivée 21{N}h{N}23) ce samedi-là.</li>'
 f'<li><strong>Arrêts en route{N}:</strong> le train dessert <a href="../bordeaux-saint-emilion-train/">Saint-Émilion</a> une demi-heure après Bordeaux, puis <a href="../../aquitaine/bergerac/">Bergerac</a>.</li>'
 f'<li><strong>La gare de Sarlat</strong> (1 avenue de la Gare) est desservie par la ligne A du réseau SarlatBus.</li>'
 f'<li><strong>Les horaires changent</strong> avec le service annuel SNCF du 13 décembre 2026{N}: vérifiez votre train le jour même.</li></ul>'
 f'\n<h2>Le marché de Noël de Sarlat 2026</h2><table class="tbl"><tbody>'
 f'<tr><td>Dates</td><td>du 2 au 31{N}décembre 2026</td></tr>'
 f'<tr><td>Horaires</td><td>tous les jours, 10{N}h-20{N}h{N}; jusqu’à 22{N}h le vendredi et le samedi</td></tr>'
 f'<tr><td>Lieu</td><td>place de la Grande Rigaudie, dans le centre historique</td></tr>'
 f'<tr><td>Sur place</td><td>un village d’environ 70{N}chalets, une patinoire, des animations{N}; la Corse est la région à l’honneur cette année</td></tr>'
 f'<tr><td>Entrée</td><td>gratuite</td></tr></tbody></table>'
 f'<p>Les horaires des 24, 25 et 31{N}décembre ne sont pas détaillés par l’office de tourisme{N}: renseignez-vous sur place avant de prévoir ces jours-là.</p>'
 f'\n<h2>Une journée à Sarlat</h2><ul>'
 f'<li><strong>Le matin{N}:</strong> train de 7{N}h{N}38 (arrivée 10{N}h{N}09). Le samedi, c’est le jour du grand marché, avec le marché aux truffes le matin de décembre à mi-mars.</li>'
 f'<li><strong>L’après-midi{N}:</strong> la place de la Liberté, la cathédrale Saint-Sacerdos, la maison de La Boétie et les ruelles autour de la place du Marché-aux-Oies.</li>'
 f'<li><strong>À la tombée de la nuit{N}:</strong> le marché de Noël et la patinoire, puis le train de 17{N}h{N}21 ou 19{N}h{N}03.</li></ul>'
 f'<p>Pour aller plus loin dans le Périgord noir (La Roque-Gageac, Beynac, Castelnaud), une voiture ou une excursion organisée reste plus pratique{N}: ces villages ne sont pas desservis par le train.</p>'
 f'\n<p class="maj">Trains relevés le 12{N}décembre 2026 sur SNCF Connect (horaires du 12{N}décembre){N}; vérifiez votre train le jour même. Marché de Noël{N}: office de tourisme de Sarlat et JDS (relevé le 12{N}décembre 2026){N}; les horaires peuvent changer, vérifiez avant de partir.</p>')
    S='../../aquitaine/sarlat-la-caneda/'
    return (
 f'<p>Direct TER trains link Bordeaux-Saint-Jean to <a href="{S}">Sarlat</a> in just under two and a half hours, via Saint-Émilion and Bergerac. In December, a day return lets you see the old town and the Christmas market, open until 10 pm on Fridays and Saturdays.</p>'
 '\n<h2>Trains at a glance</h2><table class="tbl"><thead><tr><th>Direction</th><th>Trains a day</th><th>Departures</th><th>Fastest</th></tr></thead><tbody>'
 '<tr><td>Bordeaux → Sarlat</td><td>5 direct</td><td>7.38 am, 9.41 am, 1.39 pm, 3.48 pm, 5.41 pm</td><td>2 h 23</td></tr>'
 '<tr><td>Sarlat → Bordeaux</td><td>6 direct</td><td>6.19 am, 9.10 am, 12.47 pm, 3.00 pm, 5.21 pm, 7.03 pm</td><td>2 h 20</td></tr></tbody></table>'
 '<p>SNCF Connect timetable for Saturday 12 December 2026. Average journey: 2 h 28 out, 2 h 30 back. Tickets from €35 one way in 2nd class according to SNCF Connect, on some trains and subject to availability.</p>'
 '\n<h2>Good to know</h2><ul>'
 '<li><strong>Few trains:</strong> with 5 or 6 trains each way, don’t miss the last one back. The last train to Bordeaux leaves at 7.03 pm (arriving 9.23 pm) that Saturday.</li>'
 '<li><strong>Stops on the way:</strong> the train calls at <a href="../bordeaux-to-saint-emilion-train/">Saint-Émilion</a> half an hour after Bordeaux, then <a href="../../aquitaine/bergerac/">Bergerac</a>.</li>'
 '<li><strong>Sarlat station</strong> (1 avenue de la Gare) is served by line A of the SarlatBus network.</li>'
 '<li><strong>Times change</strong> with the new SNCF timetable on 13 December 2026: check your train on the day.</li></ul>'
 '\n<h2>Sarlat Christmas market 2026</h2><table class="tbl"><tbody>'
 '<tr><td>Dates</td><td>2 to 31 December 2026</td></tr>'
 '<tr><td>Hours</td><td>every day, 10 am-8 pm; until 10 pm on Fridays and Saturdays</td></tr>'
 '<tr><td>Where</td><td>Place de la Grande Rigaudie, in the historic centre</td></tr>'
 '<tr><td>What’s there</td><td>a village of about 70 chalets, an ice rink and entertainment; Corsica is the guest region this year</td></tr>'
 '<tr><td>Entry</td><td>free</td></tr></tbody></table>'
 '<p>The tourist office does not give separate hours for 24, 25 and 31 December: ask locally before planning a visit on those days.</p>'
 '\n<h2>A day in Sarlat</h2><ul>'
 '<li><strong>Morning:</strong> the 7.38 am train (arriving 10.09 am). Saturday is the big market day, with the truffle market in the morning from December to mid-March.</li>'
 '<li><strong>Afternoon:</strong> Place de la Liberté, Saint-Sacerdos cathedral, La Boétie’s house and the lanes around Place du Marché-aux-Oies.</li>'
 '<li><strong>At nightfall:</strong> the Christmas market and the ice rink, then the 5.21 pm or 7.03 pm train.</li></ul>'
 '<p>To go further into the Périgord Noir (La Roque-Gageac, Beynac, Castelnaud), a car or an organised tour is easier: these villages have no train station.</p>'
 '\n<p class="maj">Trains checked on 12 December 2026 on SNCF Connect (timetable for 12 December); check your train on the day. Christmas market: Sarlat tourist office and JDS (checked on 12 December 2026); hours may change, check before you go.</p>')

P1=dict(photo='caen', og='caen', date='2026-12-12', acts=[],
 fr=dict(path='idees/paris-caen-train', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De Paris à Caen en train',
  title='De Paris à Caen en train : horaires et Mémorial',
  desc='Paris-Caen en 1 h 54 au plus vite, 16 directs depuis Saint-Lazare. Mémorial ouvert en décembre de 9 h 30 à 18 h, fermé le 25 et du 4 au 25 janvier.',
  h1='Comment aller de Paris à Caen en train',
  lead='Trains directs depuis Saint-Lazare, retours du soir, et les horaires d’hiver du Mémorial avec ses jours de fermeture.',
  body=caen('fr'), book_lead='Billets du Mémorial de Caen et excursions en Normandie.',
  faq=[('Y a-t-il un train direct de Paris à Caen ?','Oui : 16 trains directs sur 19 trajets, tous depuis Paris-Saint-Lazare, d’après SNCF Connect pour le jeudi 10 décembre 2026.'),
       ('Combien de temps dure le trajet Paris-Caen en train ?','1 h 54 pour le plus rapide, 2 h 10 en moyenne.'),
       ('À quelle heure part le dernier train de Caen pour Paris ?','À 22 h 02 le dimanche 13 décembre 2026 (arrivée 23 h 58 à Saint-Lazare), d’après SNCF Connect. Vérifiez l’horaire de votre jour.'),
       ('Le Mémorial de Caen est-il ouvert en décembre et en janvier ?','En décembre 2026, de 9 h 30 à 18 h, sauf les 2, 9, 16 et 25 décembre. Fermé le 1er janvier, ouvert les 2 et 3 janvier, puis fermeture annuelle du 4 au 25 janvier 2027.'),
       ('Comment aller de la gare de Caen au Mémorial ?','Tram 1 jusqu’à Université, puis bus 2 jusqu’à l’arrêt Mémorial (réseau Twisto).')],
  cards_t='Nos guides de Normandie', cards=[dict(href='normandie/caen/',photo='caen',name='Caen',txt='Le Mémorial, le château et les abbayes.'),dict(href='normandie/plages-du-debarquement/',photo='plages-du-debarquement',name='Les plages du Débarquement',txt='Omaha, Utah, Juno et le cimetière américain.'),dict(href='idees/paris-bayeux-train/',photo='bayeux',name='De Paris à Bayeux en train',txt='11 directs depuis Saint-Lazare.')]),
 en=dict(path='ideas/paris-to-caen-train', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Paris to Caen by train',
  title='Paris to Caen by Train: Times and the Mémorial',
  desc='Paris-Caen in 1 h 54 at the fastest, 16 direct trains from Saint-Lazare. The Mémorial opens 9.30 am-6 pm in December, closed 25 Dec and 4-25 January.',
  h1='How to get from Paris to Caen by train',
  lead='Direct trains from Saint-Lazare, evening trains back, and the Mémorial’s winter hours and closing days.',
  body=caen('en'), book_lead='Caen Mémorial tickets and Normandy trips.',
  faq=[('Is there a direct train from Paris to Caen?','Yes: 16 direct trains out of 19 journeys, all from Paris-Saint-Lazare, according to SNCF Connect for Thursday 10 December 2026.'),
       ('How long is the train from Paris to Caen?','1 h 54 on the fastest, 2 h 10 on average.'),
       ('What time is the last train from Caen to Paris?','10.02 pm on Sunday 13 December 2026 (arriving at Saint-Lazare at 11.58 pm), according to SNCF Connect. Check the times for your day.'),
       ('Is the Caen Mémorial open in December and January?','In December 2026, 9.30 am-6 pm except 2, 9, 16 and 25 December. Closed on 1 January, open on 2 and 3 January, then closed for the year from 4 to 25 January 2027.'),
       ('How do I get from Caen station to the Mémorial?','Tram 1 to Université, then bus 2 to the Mémorial stop (Twisto network).')],
  cards_t='Our Normandy guides', cards=[dict(href='normandy/caen/',photo='caen',name='Caen',txt='The Mémorial, the castle and the abbeys.'),dict(href='normandy/plages-du-debarquement/',photo='plages-du-debarquement',name='The D-Day beaches',txt='Omaha, Utah, Juno and the American cemetery.'),dict(href='ideas/paris-to-bayeux-train/',photo='bayeux',name='Paris to Bayeux by train',txt='11 direct trains from Saint-Lazare.')]))
P2=dict(photo='sarlat-la-caneda', og='sarlat-la-caneda', date='2026-12-12', acts=[],
 fr=dict(path='idees/bordeaux-sarlat-train', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De Bordeaux à Sarlat en train',
  title='De Bordeaux à Sarlat en train : horaires et Noël',
  desc='Bordeaux-Sarlat en TER direct : 5 trains par jour, 2 h 23 au plus vite, dernier retour à 19 h 03. Marché de Noël du 2 au 31 décembre, entrée gratuite.',
  h1='Comment aller de Bordeaux à Sarlat en train',
  lead='Les cinq TER directs de la journée, le dernier train de retour et le marché de Noël de Sarlat 2026, ouvert tous les jours de décembre.',
  body=sarlat('fr'), book_lead='Visites de Sarlat et excursions dans la vallée de la Dordogne.',
  faq=[('Y a-t-il un train direct de Bordeaux à Sarlat ?','Oui : 5 TER directs par jour depuis Bordeaux-Saint-Jean, via Saint-Émilion et Bergerac, d’après SNCF Connect pour le samedi 12 décembre 2026.'),
       ('Combien de temps dure le trajet Bordeaux-Sarlat en train ?','2 h 23 pour le plus rapide, 2 h 28 en moyenne.'),
       ('À quelle heure part le dernier train de Sarlat pour Bordeaux ?','À 19 h 03 (arrivée 21 h 23) le samedi 12 décembre 2026, d’après SNCF Connect. Vérifiez l’horaire de votre jour.'),
       ('Combien coûte le train Bordeaux-Sarlat ?','À partir de 35 € l’aller en 2de classe selon SNCF Connect, sur certains trains et dans la limite des places.'),
       ('Quand a lieu le marché de Noël de Sarlat en 2026 ?','Du 2 au 31 décembre 2026, place de la Grande Rigaudie, tous les jours de 10 h à 20 h et jusqu’à 22 h le vendredi et le samedi. Entrée gratuite, avec une patinoire.')],
  cards_t='Nos guides du Périgord', cards=[dict(href='aquitaine/sarlat-la-caneda/',photo='sarlat-la-caneda',name='Sarlat-la-Canéda',txt='La ville médiévale du Périgord noir.'),dict(href='aquitaine/la-roque-gageac/',photo='la-roque-gageac',name='La Roque-Gageac',txt='Le village au pied de la falaise.'),dict(href='idees/bordeaux-saint-emilion-train/',photo='saint-emilion',name='De Bordeaux à Saint-Émilion en train',txt='Le village du vin à 30 minutes.')]),
 en=dict(path='ideas/bordeaux-to-sarlat-train', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Bordeaux to Sarlat by train',
  title='Bordeaux to Sarlat by Train: Times and Christmas',
  desc='Bordeaux-Sarlat by direct TER: 5 trains a day, 2 h 23 at the fastest, last train back at 7.03 pm. Christmas market from 2 to 31 December, free entry.',
  h1='How to get from Bordeaux to Sarlat by train',
  lead='The day’s five direct TER trains, the last train back and the 2026 Sarlat Christmas market, open every day in December.',
  body=sarlat('en'), book_lead='Sarlat tours and trips in the Dordogne valley.',
  faq=[('Is there a direct train from Bordeaux to Sarlat?','Yes: 5 direct TER trains a day from Bordeaux-Saint-Jean, via Saint-Émilion and Bergerac, according to SNCF Connect for Saturday 12 December 2026.'),
       ('How long is the train from Bordeaux to Sarlat?','2 h 23 on the fastest, 2 h 28 on average.'),
       ('What time is the last train from Sarlat to Bordeaux?','7.03 pm (arriving 9.23 pm) on Saturday 12 December 2026, according to SNCF Connect. Check the times for your day.'),
       ('How much is the train from Bordeaux to Sarlat?','From €35 one way in 2nd class according to SNCF Connect, on some trains and subject to availability.'),
       ('When is the Sarlat Christmas market in 2026?','From 2 to 31 December 2026, on Place de la Grande Rigaudie, every day 10 am-8 pm and until 10 pm on Fridays and Saturdays. Free entry, with an ice rink.')],
  cards_t='Our Périgord guides', cards=[dict(href='aquitaine/sarlat-la-caneda/',photo='sarlat-la-caneda',name='Sarlat-la-Canéda',txt='The medieval town of the Périgord Noir.'),dict(href='aquitaine/la-roque-gageac/',photo='la-roque-gageac',name='La Roque-Gageac',txt='The village beneath the cliff.'),dict(href='ideas/bordeaux-to-saint-emilion-train/',photo='saint-emilion',name='Bordeaux to Saint-Émilion by train',txt='The wine village 30 minutes away.')]))
CARDS={'caen':(P1,{'fr':'normandie/caen','en':'normandy/caen'},['d183-ttd','l5062'],('Mémorial de Caen','Caen Mémorial'),('Billets du Mémorial et excursions en Normandie.','Mémorial tickets and Normandy trips.'),(['Voir les activités','Billets'],['See activities','Tickets'])),
       'sarlat':(P2,{'fr':'aquitaine/sarlat-la-caneda','en':'aquitaine/sarlat-la-caneda'},['d24181-ttd','l1356'],('Sarlat et le Périgord noir','Sarlat and the Périgord Noir'),('Visites de Sarlat, châteaux et vallée de la Dordogne.','Sarlat tours, châteaux and the Dordogne valley.'),(['Voir les activités','Visites'],['See activities','Tours']))}
for k,(P,pages,keys,tt,dd,labs) in CARDS.items():
    for l in ('fr','en'):
        P[l]['faq']=[(T(q),T(a)) if l=='fr' else (q,a) for q,a in P[l]['faq']]
        if l=='fr': P[l]['title']=T(P[l]['title']); P[l]['desc']=T(P[l]['desc'])
        assert len(P[l]['title'])<=58,(k,l,len(P[l]['title'])); assert len(P[l]['desc'])<=160,(k,l,len(P[l]['desc']))
    for i,l in enumerate(('fr','en')):
        out=build(P,l); print(out)
        tag=P[l]['path'].replace('/','-')
        c=card_from(l,pages[l],keys,tag,tt[i],dd[i],labs[i])
        t=open(out).read()
        if '<ul class="acts">' in t:
            t=re.sub(r'(<ul class="acts">)(.*?)(</ul>)',lambda m:m.group(1)+m.group(2)+c+m.group(3),t,count=1,flags=re.S); open(out,'w').write(t); print('carte ajoutée')
        else: print('PAS DE BLOC ACTS')
