# Pages « De Paris à Rennes en train » et « De Paris à Quimper en train » FR+EN (12/12/2026, passage de 7 h 47) — programmes 6 et 8 + Noël.
# Sources relevées le 12/12/2026 : sncf-connect.com en-en/train/timetables/paris/rennes et en-en/train/route/rennes/paris (dim. 13/12 : 24 et 20 directs,
#  1 h 25 / 1 h 27 mini, moy. 1 h 57 / 2 h 03, 3 OUIGO via Austerlitz ~4 h, dernier retour 22 h 35 arr. 0 h 04, dès 10 €) ;
#  sncf-connect.com/train/horaires/paris/quimper et /quimper/paris (dim. 13/12 : 11 trajets, 9 directs / 11 directs, 3 h 37 / 3 h 28, moy. 3 h 49 / 3 h 47,
#  8 h 21-20 h 00 ; 7 h 44-20 h 19 arr. 0 h 04) ; Luminéales du Thabor : tourisme-rennes.com (27/11/2026-3/01/2027, dès 5 €), unidivers.fr 30/10/2026
#  + citizenkid (19 h-minuit, dernière entrée 22 h 30, ~1 h 15, 15/10/5 €, gratuit -5 ans, pack famille 10 €/pers dès 4) ; parc fermé 18 h 30 en hiver (unidivers) ;
#  Passeurs de lumière Quimper : brittanytourism.com (4/12/2026-3/01/2027, village place Terre-au-Duc, Oiseau de feu place de la Cathédrale chaque soir, roller ~300 m²).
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
def rennes(l):
    if l=='fr':
        R='../../bretagne/rennes/'
        return T(
 f'<p><a href="{R}">Rennes</a> est à 1{N}h{N}25 de Paris-Montparnasse par les TGV les plus rapides, avec un train direct presque toutes les heures et des retours jusqu’à la fin de soirée. Cet hiver, cela permet même de voir les Luminéales du parc du Thabor, ouvertes le soir jusqu’au 3{N}janvier 2027, et de rentrer à Paris le jour même.</p>'
 f'\n<h2>Les trains en un coup d’œil</h2><table class="tbl"><thead><tr><th>Sens</th><th>Trajets par jour</th><th>Le plus rapide</th><th>Premier / dernier départ</th></tr></thead><tbody>'
 f'<tr><td>Paris → Rennes</td><td>24, tous directs</td><td>1{N}h{N}25</td><td>6{N}h{N}46 / 21{N}h{N}15</td></tr>'
 f'<tr><td>Rennes → Paris</td><td>20, tous directs</td><td>1{N}h{N}27</td><td>7{N}h{N}48 / 22{N}h{N}35</td></tr></tbody></table>'
 f'<p>Horaires SNCF Connect du dimanche 13 décembre 2026, premier jour du nouveau service annuel. Durée moyenne{N}: 1{N}h{N}57 à l’aller, 2{N}h{N}03 au retour.</p>'
 f'\n<h2>Quel train prendre{N}?</h2><ul>'
 f'<li><strong>Depuis Paris-Montparnasse</strong>, les TGV INOUI et la plupart des OUIGO mettent entre 1{N}h{N}25 et 2{N}h. Les plus rapides ce dimanche-là{N}: 19{N}h et 20{N}h (1{N}h{N}25), 10{N}h{N}57, 11{N}h{N}57, 12{N}h{N}57 et 16{N}h{N}57 (1{N}h{N}28).</li>'
 f'<li><strong>Attention à Paris-Austerlitz{N}:</strong> trois OUIGO partent de cette gare (7{N}h{N}52, 13{N}h{N}05 et 18{N}h{N}53 ce jour-là) et mettent environ 4{N}h, par la ligne classique. Vérifiez la gare et la durée avant d’acheter.</li>'
 f'<li><strong>Pour le retour</strong>, les trains se succèdent jusqu’à 22{N}h{N}35 (arrivée à Montparnasse à 0{N}h{N}04). Trois OUIGO vont eux aussi vers Austerlitz en 4{N}h environ.</li>'
 f'<li><strong>Prix{N}:</strong> SNCF Connect affiche des billets à partir de 10{N}€ de Rennes à Paris, en 2de classe et dans la limite des places{N}; le prix du jour varie beaucoup selon le train.</li></ul>'
 f'\n<h2>Les Luminéales du Thabor, cet hiver</h2><table class="tbl"><tbody>'
 f'<tr><td>Dates</td><td>du 27{N}novembre 2026 au 3{N}janvier 2027</td></tr>'
 f'<tr><td>Horaires</td><td>de 19{N}h à minuit, dernière entrée à 22{N}h{N}30{N}; comptez environ 1{N}h{N}15 de parcours</td></tr>'
 f'<tr><td>Thème 2026</td><td>«{N}Des Noëls dans le monde{N}», un parcours lumineux dans le parc du Thabor</td></tr>'
 f'<tr><td>Prix</td><td>15{N}€{N}; tarif réduit 10{N}€{N}; gratuit pour les moins de 5{N}ans{N}; pack famille 10{N}€ par personne à partir de 4{N}personnes</td></tr></tbody></table>'
 f'<p>Les sources consultées ne précisent pas d’horaires particuliers pour les 24, 25 et 31{N}décembre{N}: vérifiez auprès de l’office de tourisme de Rennes avant de prévoir ces soirs-là. En journée, le parc du Thabor ferme à 18{N}h{N}30 en hiver.</p>'
 f'\n<h2>Une journée à Rennes</h2><ul>'
 f'<li><strong>Le matin{N}:</strong> venez un samedi pour le marché des Lices, l’un des plus grands marchés de France. Depuis la gare, le métro mène au centre en quelques stations.</li>'
 f'<li><strong>L’après-midi{N}:</strong> les maisons à pans de bois autour de la place Sainte-Anne et de la rue du Chapitre, puis le Parlement de Bretagne, visible seulement en visite guidée (à réserver à l’office de tourisme).</li>'
 f'<li><strong>Le soir{N}:</strong> les Luminéales à partir de 19{N}h, puis un des derniers trains vers Paris (21{N}h{N}35 ou 22{N}h{N}35 le dimanche 13 décembre{N}; vérifiez votre jour).</li></ul>'
 f'<p>Rennes est aussi la porte d’entrée de la côte{N}: voir <a href="../rennes-saint-malo-train/">comment aller de Rennes à Saint-Malo en train</a> et <a href="../paris-mont-saint-michel-train/">comment aller de Paris au Mont-Saint-Michel</a> (par Rennes et le car direct).</p>'
 f'\n<p class="maj">Trains relevés le 12{N}décembre 2026 sur SNCF Connect (horaires du dimanche 13{N}décembre 2026){N}; vérifiez votre train le jour même. Luminéales{N}: office de tourisme de Rennes, Unidivers (30{N}octobre 2026) et CitizenKid, relevé le 12{N}décembre 2026{N}; les horaires peuvent changer, vérifiez avant de partir.</p>')
    R='../../brittany/rennes/'
    return (
 f'<p><a href="{R}">Rennes</a> is 1 h 25 from Paris-Montparnasse on the fastest TGVs, with a direct train almost every hour and trains back until late evening. This winter that even lets you see the Luminéales light trail in the Thabor park, open in the evenings until 3 January 2027, and be back in Paris the same night.</p>'
 '\n<h2>Trains at a glance</h2><table class="tbl"><thead><tr><th>Direction</th><th>Journeys a day</th><th>Fastest</th><th>First / last departure</th></tr></thead><tbody>'
 '<tr><td>Paris → Rennes</td><td>24, all direct</td><td>1 h 25</td><td>6.46 am / 9.15 pm</td></tr>'
 '<tr><td>Rennes → Paris</td><td>20, all direct</td><td>1 h 27</td><td>7.48 am / 10.35 pm</td></tr></tbody></table>'
 '<p>SNCF Connect timetable for Sunday 13 December 2026, the first day of the new yearly timetable. Average journey: 1 h 57 out, 2 h 03 back.</p>'
 '\n<h2>Which train to take?</h2><ul>'
 '<li><strong>From Paris-Montparnasse</strong>, TGV INOUI and most OUIGO trains take between 1 h 25 and 2 h. The fastest that Sunday: 7 pm and 8 pm (1 h 25), then 10.57 am, 11.57 am, 12.57 pm and 4.57 pm (1 h 28).</li>'
 '<li><strong>Watch out for Paris-Austerlitz:</strong> three OUIGO trains leave from that station (7.52 am, 1.05 pm and 6.53 pm that day) and take about 4 hours on the classic line. Check the station and journey time before you buy.</li>'
 '<li><strong>Going back</strong>, trains run until 10.35 pm (arriving at Montparnasse at 12.04 am). Three OUIGO trains also run to Austerlitz in about 4 hours.</li>'
 '<li><strong>Price:</strong> SNCF Connect shows tickets from €10 from Rennes to Paris, in 2nd class and subject to availability; the day’s price varies a lot from train to train.</li></ul>'
 '\n<h2>The Thabor Luminéales this winter</h2><table class="tbl"><tbody>'
 '<tr><td>Dates</td><td>27 November 2026 to 3 January 2027</td></tr>'
 '<tr><td>Hours</td><td>7 pm to midnight, last entry 10.30 pm; allow about 1 h 15 for the trail</td></tr>'
 '<tr><td>2026 theme</td><td>“Des Noëls dans le monde” (Christmases around the world), a light trail in the Thabor park</td></tr>'
 '<tr><td>Price</td><td>€15; reduced €10; free for under-5s; family pack €10 per person from 4 people</td></tr></tbody></table>'
 '<p>The sources we checked give no special hours for 24, 25 and 31 December: check with the Rennes tourist office before planning those evenings. In the daytime, the Thabor park closes at 6.30 pm in winter.</p>'
 '\n<h2>A day in Rennes</h2><ul>'
 '<li><strong>Morning:</strong> come on a Saturday for the Marché des Lices, one of the biggest markets in France. From the station, the metro takes you to the centre in a few stops.</li>'
 '<li><strong>Afternoon:</strong> the half-timbered houses around Place Sainte-Anne and Rue du Chapitre, then the Parliament of Brittany, open by guided tour only (book at the tourist office).</li>'
 '<li><strong>Evening:</strong> the Luminéales from 7 pm, then one of the last trains to Paris (9.35 pm or 10.35 pm on Sunday 13 December; check your day).</li></ul>'
 '<p>Rennes is also the gateway to the coast: see <a href="../rennes-to-saint-malo-train/">how to get from Rennes to Saint-Malo by train</a> and <a href="../paris-to-mont-saint-michel-train/">how to get from Paris to Mont-Saint-Michel</a> (via Rennes and the direct coach).</p>'
 '\n<p class="maj">Trains checked on 12 December 2026 on SNCF Connect (timetable for Sunday 13 December 2026); check your train on the day. Luminéales: Rennes tourist office, Unidivers (30 October 2026) and CitizenKid, checked on 12 December 2026; hours may change, check before you go.</p>')

def quimper(l):
    if l=='fr':
        Q='../../bretagne/quimper/'
        return T(
 f'<p>Des TGV directs relient Paris-Montparnasse à <a href="{Q}">Quimper</a> en un peu plus de 3{N}h{N}30 au plus vite. Avec une dizaine de trains par sens, mieux vaut viser un des directs les plus rapides et garder un œil sur le dernier retour. Cet hiver, la ville s’illumine avec «{N}Passeurs de lumière{N}», jusqu’au 3{N}janvier 2027.</p>'
 f'\n<h2>Les trains en un coup d’œil</h2><table class="tbl"><thead><tr><th>Sens</th><th>Trajets par jour</th><th>Directs</th><th>Le plus rapide</th><th>Premier / dernier départ</th></tr></thead><tbody>'
 f'<tr><td>Paris → Quimper</td><td>11</td><td>9</td><td>3{N}h{N}37</td><td>8{N}h{N}21 / 20{N}h</td></tr>'
 f'<tr><td>Quimper → Paris</td><td>11</td><td>11</td><td>3{N}h{N}28</td><td>7{N}h{N}44 / 20{N}h{N}19</td></tr></tbody></table>'
 f'<p>Horaires SNCF Connect du dimanche 13 décembre 2026, premier jour du nouveau service annuel. Durée moyenne{N}: 3{N}h{N}49 à l’aller, 3{N}h{N}47 au retour. Tous les trains partent de Paris-Montparnasse et y arrivent.</p>'
 f'\n<h2>Quel train prendre{N}?</h2><ul>'
 f'<li><strong>Les plus rapides à l’aller</strong> mettent 3{N}h{N}37 à 3{N}h{N}40{N}: 11{N}h{N}57, 12{N}h{N}57, 15{N}h{N}01, 16{N}h{N}57 et 17{N}h{N}52 ce dimanche-là. Évitez les deux trajets avec correspondance (plus de 3{N}h{N}55).</li>'
 f'<li><strong>Le premier train</strong> part à 8{N}h{N}21 et arrive à 12{N}h{N}12{N}; le dernier part à 20{N}h et arrive à 23{N}h{N}43.</li>'
 f'<li><strong>Pour le retour</strong>, le plus rapide part à 16{N}h{N}31 (3{N}h{N}28){N}; le dernier part à 20{N}h{N}19 et arrive à Montparnasse à 0{N}h{N}04.</li>'
 f'<li><strong>Prix{N}:</strong> SNCF Connect n’affiche pas de tarif fixe pour ce trajet{N}; comparez le prix du jour au moment de réserver.</li></ul>'
 f'\n<h2>Aller-retour dans la journée{N}?</h2><p>C’est possible mais long{N}: avec le train de 8{N}h{N}21 et un retour à 17{N}h{N}57 ou 19{N}h{N}06, vous avez environ six heures sur place pour plus de sept heures de train. Pour profiter aussi de Concarneau ou de la pointe du Raz, prévoyez au moins une nuit.</p>'
 f'\n<h2>Quimper à Noël 2026</h2><table class="tbl"><tbody>'
 f'<tr><td>Dates</td><td>«{N}Passeurs de lumière{N}», du 4{N}décembre 2026 au 3{N}janvier 2027</td></tr>'
 f'<tr><td>Place Terre-au-Duc</td><td>le village de Noël</td></tr>'
 f'<tr><td>Place de la Cathédrale</td><td>l’histoire de l’Oiseau de feu, projetée chaque soir</td></tr>'
 f'<tr><td>Et aussi</td><td>une piste de roller d’environ 300{N}m²</td></tr></tbody></table>'
 f'<p>Les horaires du village et des projections pour 2026 ne sont pas encore détaillés par les sources officielles consultées{N}: renseignez-vous à l’office de tourisme de Quimper en arrivant.</p>'
 f'\n<h2>Que voir en une journée</h2><ul>'
 f'<li>La cathédrale Saint-Corentin et ses deux flèches.</li>'
 f'<li>La vieille ville piétonne{N}: la place au Beurre, la rue Kéréon et leurs maisons à colombages.</li>'
 f'<li>Les quais de l’Odet et la vue depuis le mont Frugy.</li>'
 f'<li>Une crêpe de froment ou une galette de sarrasin dans la vieille ville.</li></ul>'
 f'<p>Le musée des Beaux-Arts est fermé pour travaux, avec une réouverture annoncée pour 2027. Pour une autre escapade en train en Bretagne{N}: <a href="../paris-saint-malo-train/">de Paris à Saint-Malo</a> ou <a href="../paris-rennes-train/">de Paris à Rennes</a>.</p>'
 f'\n<p class="maj">Trains relevés le 12{N}décembre 2026 sur SNCF Connect (horaires du dimanche 13{N}décembre 2026){N}; vérifiez votre train le jour même. «{N}Passeurs de lumière{N}»{N}: site officiel du tourisme en Bretagne, relevé le 12{N}décembre 2026{N}; vérifiez avant de partir.</p>')
    Q='../../brittany/quimper/'
    return (
 f'<p>Direct TGVs link Paris-Montparnasse to <a href="{Q}">Quimper</a> in just over 3 h 30 at the fastest. With about ten trains each way, aim for one of the fastest direct trains and keep an eye on the last train back. This winter the town lights up with “Passeurs de lumière”, until 3 January 2027.</p>'
 '\n<h2>Trains at a glance</h2><table class="tbl"><thead><tr><th>Direction</th><th>Journeys a day</th><th>Direct</th><th>Fastest</th><th>First / last departure</th></tr></thead><tbody>'
 '<tr><td>Paris → Quimper</td><td>11</td><td>9</td><td>3 h 37</td><td>8.21 am / 8 pm</td></tr>'
 '<tr><td>Quimper → Paris</td><td>11</td><td>11</td><td>3 h 28</td><td>7.44 am / 8.19 pm</td></tr></tbody></table>'
 '<p>SNCF Connect timetable for Sunday 13 December 2026, the first day of the new yearly timetable. Average journey: 3 h 49 out, 3 h 47 back. All trains leave from and arrive at Paris-Montparnasse.</p>'
 '\n<h2>Which train to take?</h2><ul>'
 '<li><strong>The fastest trains out</strong> take 3 h 37 to 3 h 40: 11.57 am, 12.57 pm, 3.01 pm, 4.57 pm and 5.52 pm that Sunday. Avoid the two journeys with a change (over 3 h 55).</li>'
 '<li><strong>The first train</strong> leaves at 8.21 am and arrives at 12.12 pm; the last leaves at 8 pm and arrives at 11.43 pm.</li>'
 '<li><strong>Going back</strong>, the fastest leaves at 4.31 pm (3 h 28); the last leaves at 8.19 pm and reaches Montparnasse at 12.04 am.</li>'
 '<li><strong>Price:</strong> SNCF Connect shows no fixed fare for this route; compare the day’s price when you book.</li></ul>'
 '\n<h2>A day return?</h2><p>Possible but long: with the 8.21 am train and a return at 5.57 pm or 7.06 pm, you get about six hours in town for over seven hours on the train. To see Concarneau or the Pointe du Raz too, plan at least one night.</p>'
 '\n<h2>Quimper at Christmas 2026</h2><table class="tbl"><tbody>'
 '<tr><td>Dates</td><td>“Passeurs de lumière”, 4 December 2026 to 3 January 2027</td></tr>'
 '<tr><td>Place Terre-au-Duc</td><td>the Christmas village</td></tr>'
 '<tr><td>Place de la Cathédrale</td><td>the story of the Firebird, projected every evening</td></tr>'
 '<tr><td>Also</td><td>a roller rink of about 300 m²</td></tr></tbody></table>'
 '<p>The official sources we checked do not yet give the 2026 hours of the village and the projections: ask at the Quimper tourist office when you arrive.</p>'
 '\n<h2>What to see in a day</h2><ul>'
 '<li>Saint-Corentin cathedral and its two spires.</li>'
 '<li>The pedestrian old town: Place au Beurre, Rue Kéréon and their half-timbered houses.</li>'
 '<li>The Odet quays and the view from Mont Frugy.</li>'
 '<li>A wheat crêpe or a buckwheat galette in the old town.</li></ul>'
 '<p>The fine arts museum is closed for works, with reopening announced for 2027. For another train trip in Brittany: <a href="../paris-to-saint-malo-train/">Paris to Saint-Malo</a> or <a href="../paris-to-rennes-train/">Paris to Rennes</a>.</p>'
 '\n<p class="maj">Trains checked on 12 December 2026 on SNCF Connect (timetable for Sunday 13 December 2026); check your train on the day. “Passeurs de lumière”: official Brittany tourism website, checked on 12 December 2026; check before you go.</p>')

P1=dict(photo='rennes', og='rennes', date='2026-12-12', acts=[],
 fr=dict(path='idees/paris-rennes-train', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De Paris à Rennes en train',
  title='De Paris à Rennes en train : horaires et Luminéales',
  desc='Paris-Rennes en 1 h 25 au plus vite, 24 trains directs, dernier retour à 22 h 35. Luminéales du Thabor jusqu’au 3 janvier, de 19 h à minuit.',
  h1='Comment aller de Paris à Rennes en train',
  lead='Les TGV directs depuis Montparnasse, les OUIGO lents d’Austerlitz à éviter, le dernier retour du soir et les Luminéales du Thabor cet hiver.',
  body=rennes('fr'), book_lead='Visites guidées de Rennes et excursions vers Saint-Malo et le Mont-Saint-Michel.',
  faq=[('Combien de temps dure le trajet Paris-Rennes en train ?','1 h 25 pour les TGV les plus rapides, 1 h 57 en moyenne, d’après SNCF Connect pour le dimanche 13 décembre 2026. Les OUIGO au départ de Paris-Austerlitz mettent environ 4 h.'),
       ('De quelle gare part le train pour Rennes ?','De Paris-Montparnasse pour les TGV INOUI et la plupart des OUIGO ; trois OUIGO partent de Paris-Austerlitz et sont beaucoup plus lents.'),
       ('À quelle heure part le dernier train de Rennes pour Paris ?','À 22 h 35 le dimanche 13 décembre 2026 (arrivée à Montparnasse à 0 h 04), d’après SNCF Connect. Vérifiez l’horaire de votre jour.'),
       ('Quand ont lieu les Luminéales du Thabor en 2026 ?','Du 27 novembre 2026 au 3 janvier 2027, de 19 h à minuit (dernière entrée 22 h 30). 15 €, tarif réduit 10 €, gratuit pour les moins de 5 ans.'),
       ('Peut-on faire Paris-Rennes dans la journée ?','Oui : avec plus de 20 trains directs par sens et des retours jusqu’à 22 h 35, l’aller-retour dans la journée est facile.')],
  cards_t='Nos guides de Bretagne', cards=[dict(href='bretagne/rennes/',photo='rennes',name='Rennes',txt='Le Parlement, les maisons à pans de bois et le marché des Lices.'),dict(href='bretagne/saint-malo/',photo='saint-malo',name='Saint-Malo',txt='La ville close et ses remparts.'),dict(href='idees/paris-mont-saint-michel-train/',photo='mont-saint-michel',name='De Paris au Mont-Saint-Michel',txt='Par Rennes et le car direct.')]),
 en=dict(path='ideas/paris-to-rennes-train', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Paris to Rennes by train',
  title='Paris to Rennes by Train: Times and the Luminéales',
  desc='Paris-Rennes in 1 h 25 at the fastest, 24 direct trains, last train back at 10.35 pm. Thabor Luminéales until 3 January, 7 pm to midnight.',
  h1='How to get from Paris to Rennes by train',
  lead='Direct TGVs from Montparnasse, the slow OUIGO trains from Austerlitz to avoid, the last train back and the Thabor Luminéales this winter.',
  body=rennes('en'), book_lead='Rennes guided tours and trips to Saint-Malo and Mont-Saint-Michel.',
  faq=[('How long is the train from Paris to Rennes?','1 h 25 on the fastest TGVs, 1 h 57 on average, according to SNCF Connect for Sunday 13 December 2026. OUIGO trains from Paris-Austerlitz take about 4 hours.'),
       ('Which Paris station do trains to Rennes leave from?','Paris-Montparnasse for TGV INOUI and most OUIGO trains; three OUIGO trains leave from Paris-Austerlitz and are much slower.'),
       ('What time is the last train from Rennes to Paris?','10.35 pm on Sunday 13 December 2026 (arriving at Montparnasse at 12.04 am), according to SNCF Connect. Check the times for your day.'),
       ('When are the Thabor Luminéales in 2026?','From 27 November 2026 to 3 January 2027, 7 pm to midnight (last entry 10.30 pm). €15, reduced €10, free for under-5s.'),
       ('Can I do Paris to Rennes as a day trip?','Yes: with more than 20 direct trains each way and trains back until 10.35 pm, a day return is easy.')],
  cards_t='Our Brittany guides', cards=[dict(href='brittany/rennes/',photo='rennes',name='Rennes',txt='The Parliament, half-timbered houses and the Marché des Lices.'),dict(href='brittany/saint-malo/',photo='saint-malo',name='Saint-Malo',txt='The walled town and its ramparts.'),dict(href='ideas/paris-to-mont-saint-michel-train/',photo='mont-saint-michel',name='Paris to Mont-Saint-Michel',txt='Via Rennes and the direct coach.')]))
P2=dict(photo='quimper', og='quimper', date='2026-12-12', acts=[],
 fr=dict(path='idees/paris-quimper-train', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De Paris à Quimper en train',
  title='De Paris à Quimper en train : horaires et Noël',
  desc='Paris-Quimper en TGV direct : 3 h 37 au plus vite, 11 trains par jour, dernier retour à 20 h 19. « Passeurs de lumière » jusqu’au 3 janvier 2027.',
  h1='Comment aller de Paris à Quimper en train',
  lead='Les TGV directs depuis Montparnasse, les plus rapides, le dernier train du retour et les illuminations de Noël de Quimper.',
  body=quimper('fr'), book_lead='Activités autour de Quimper et croisière aux îles des Glénan.',
  faq=[('Y a-t-il un train direct de Paris à Quimper ?','Oui : 9 TGV directs sur 11 trajets depuis Paris-Montparnasse, et 11 directs dans l’autre sens, d’après SNCF Connect pour le dimanche 13 décembre 2026.'),
       ('Combien de temps dure le trajet Paris-Quimper en train ?','3 h 37 pour le plus rapide à l’aller et 3 h 28 au retour ; environ 3 h 50 en moyenne.'),
       ('À quelle heure part le dernier train de Quimper pour Paris ?','À 20 h 19 le dimanche 13 décembre 2026 (arrivée à Montparnasse à 0 h 04), d’après SNCF Connect. Vérifiez l’horaire de votre jour.'),
       ('Peut-on faire Paris-Quimper dans la journée ?','C’est possible mais long : environ six heures sur place pour plus de sept heures de train. Mieux vaut prévoir une nuit.'),
       ('Quand ont lieu les illuminations de Noël à Quimper en 2026 ?','« Passeurs de lumière » a lieu du 4 décembre 2026 au 3 janvier 2027, avec le village de Noël place Terre-au-Duc et une projection chaque soir place de la Cathédrale.')],
  cards_t='Nos guides du Finistère', cards=[dict(href='bretagne/quimper/',photo='quimper',name='Quimper',txt='La cathédrale, la vieille ville et la faïence.'),dict(href='bretagne/concarneau/',photo='concarneau',name='Concarneau',txt='La Ville Close sur son îlot.'),dict(href='bretagne/pointe-du-raz/',photo='pointe-du-raz',name='La pointe du Raz',txt='Le bout du monde breton.')]),
 en=dict(path='ideas/paris-to-quimper-train', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Paris to Quimper by train',
  title='Paris to Quimper by Train: Times and Christmas',
  desc='Paris-Quimper by direct TGV: 3 h 37 at the fastest, 11 trains a day, last train back at 8.19 pm. “Passeurs de lumière” lights until 3 January 2027.',
  h1='How to get from Paris to Quimper by train',
  lead='Direct TGVs from Montparnasse, the fastest ones, the last train back and Quimper’s Christmas lights.',
  body=quimper('en'), book_lead='Things to do around Quimper and a cruise to the Glénan islands.',
  faq=[('Is there a direct train from Paris to Quimper?','Yes: 9 direct TGVs out of 11 journeys from Paris-Montparnasse, and 11 direct trains the other way, according to SNCF Connect for Sunday 13 December 2026.'),
       ('How long is the train from Paris to Quimper?','3 h 37 on the fastest train out and 3 h 28 back; about 3 h 50 on average.'),
       ('What time is the last train from Quimper to Paris?','8.19 pm on Sunday 13 December 2026 (arriving at Montparnasse at 12.04 am), according to SNCF Connect. Check the times for your day.'),
       ('Can I do Paris to Quimper as a day trip?','Possible but long: about six hours in town for over seven hours on the train. Better to plan a night.'),
       ('When are the Christmas lights in Quimper in 2026?','“Passeurs de lumière” runs from 4 December 2026 to 3 January 2027, with the Christmas village on Place Terre-au-Duc and a projection every evening on Place de la Cathédrale.')],
  cards_t='Our Finistère guides', cards=[dict(href='brittany/quimper/',photo='quimper',name='Quimper',txt='The cathedral, the old town and faience.'),dict(href='brittany/concarneau/',photo='concarneau',name='Concarneau',txt='The walled town on its island.'),dict(href='brittany/pointe-du-raz/',photo='pointe-du-raz',name='Pointe du Raz',txt='Brittany’s land’s end.')]))
CARDS={'rennes':(P1,{'fr':'bretagne/rennes','en':'brittany/rennes'},['d21943-ttd','l2681'],('Rennes','Rennes'),('Visites guidées de Rennes et excursions en Bretagne.','Rennes guided tours and Brittany trips.'),(['Voir les activités','Visites'],['See activities','Tours'])),
       'quimper':(P2,{'fr':'bretagne/quimper','en':'brittany/quimper'},['d21942-ttd','l99276'],('Quimper et la Cornouaille','Quimper and Cornouaille'),('Activités autour de Quimper et en Bretagne sud.','Things to do around Quimper and southern Brittany.'),(['Voir les activités','Activités'],['See activities','Activities']))}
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
