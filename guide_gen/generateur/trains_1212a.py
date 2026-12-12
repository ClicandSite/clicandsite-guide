# Pages « De Bordeaux à Arcachon en train » et « De Marseille à Avignon en train » FR+EN (12/12/2026, passage de 13 h 47) — programme 8.
# Sources relevées le 12/12/2026 :
#  sncf-connect.com/train/horaires/bordeaux/arcachon (dim. 13/12 : 20 directs, 17 TER + 3 TGV INOUI 12 h 57/17 h 24/19 h 25 ; 36 min mini (TGV 17 h 24),
#   51 min moy. ; 8 h 03-22 h 02 ; prix non affiché).
#  sncf-connect.com/train/horaires/arcachon/bordeaux (sam. 12/12 : 23 directs, 21 TER + 2 TGV (5 h 59, 16 h 23) ; 40 min mini ; 53 min moy. ;
#   5 h 59-21 h 05 arr. 21 h 58).
#  transitapp.com Baïa ligne 3 « Gare d'Arcachon - Dune du Pilat » : un départ toutes les 60 min, ~31 min de trajet (sam. 12/12/2026).
#  Dune : accès gratuit toute l'année, pas d'escalier en hiver (repris de la page du guide, nov. 2026).
#  sncf-connect.com/train/horaires/marseille/avignon (dim. 13/12 : 40 trajets, 23 TER directs vers Avignon Centre, 1 h 18-1 h 55 ; 43 min mini (7 h 34
#   TGV + TER via Avignon TGV) ; moy. 1 h 21 ; 6 h 08-22 h 40 (arr. 0 h 09)).
#  sncf-connect.com/train/horaires/avignon/marseille (dim. 13/12 : 43 trajets, 25 TER directs, 42 min mini avec changement à Avignon TGV ;
#   moy. 1 h 24 ; 5 h 52-21 h 44 (arr. 22 h 26) ; dernier direct 20 h 30).
#  palais-des-papes.com/tarifs : ouvert tous les jours toute l'année ; 2/11-18/12 10-17 h ; 19-31/12 10-18 h ; 1-4/01 10-18 h ; 5/01-6/02 10-17 h ;
#   dernière entrée 1 h avant ; palais 16 €/13 €/10 € (10-17 ans) ; palais + pont 19,50 €/16 €/12 € ; gratuit -10 ans.
#  Musées de la Ville (Petit Palais, Calvet, Lapidaire) gratuits, fermés lundi, 25/12, 1/01 : repris de la page pluie Avignon (relevé 6/12).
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

def arcachon(l):
    if l=='fr':
        D='../../aquitaine/dune-du-pilat/'
        return T(
 f'<p>Arcachon est à moins d’une heure de Bordeaux-Saint-Jean, avec un train direct presque toutes les heures. Depuis la gare d’Arcachon, un bus mène à la <a href="{D}">dune du Pilat</a>, qui se visite gratuitement toute l’année. Voici les trains, le bus et ce qu’il faut savoir en hiver.</p>'
 f'\n<h2>Les trains en un coup d’œil</h2><table class="tbl"><thead><tr><th>Sens</th><th>Trains par jour</th><th>Le plus rapide</th><th>Durée moyenne</th><th>Premier / dernier départ</th></tr></thead><tbody>'
 f'<tr><td>Bordeaux → Arcachon</td><td>20, tous directs</td><td>36{N}min (TGV)</td><td>51{N}min</td><td>8{N}h{N}03 / 22{N}h{N}02</td></tr>'
 f'<tr><td>Arcachon → Bordeaux</td><td>23, tous directs</td><td>40{N}min (TGV)</td><td>53{N}min</td><td>5{N}h{N}59 / 21{N}h{N}05</td></tr></tbody></table>'
 f'<p>Horaires SNCF Connect du dimanche 13 décembre 2026 pour l’aller et du samedi 12 décembre 2026 pour le retour.</p>'
 f'\n<h2>Quel train prendre{N}?</h2><ul>'
 f'<li><strong>Le TER</strong> fait l’essentiel des trajets{N}: ce dimanche-là, un départ de Bordeaux-Saint-Jean à la 3e minute de chaque heure (10{N}h{N}03, 11{N}h{N}03, 12{N}h{N}03…), plus quelques trains à la demie.</li>'
 f'<li><strong>Les TGV INOUI</strong> sont un peu plus rapides (3 par jour dans ce sens{N}: 12{N}h{N}57, 17{N}h{N}24 et 19{N}h{N}25), mais demandent un billet avec réservation.</li>'
 f'<li><strong>Pour le retour</strong>, le samedi 12 décembre, des trains partent d’Arcachon toutes les demi-heures le matin et en fin d’après-midi{N}; le dernier part à 21{N}h{N}05 (arrivée 21{N}h{N}58 à Bordeaux).</li>'
 f'<li><strong>Prix{N}:</strong> SNCF Connect n’affiche pas de tarif fixe pour ce trajet{N}; vérifiez le prix du jour au moment de réserver.</li></ul>'
 f'\n<h2>De la gare d’Arcachon à la dune du Pilat</h2><ul>'
 f'<li><strong>En bus{N}:</strong> la ligne 3 du réseau Baïa relie la gare d’Arcachon à l’arrêt Dune du Pilat, à raison d’environ un bus par heure le samedi 12 décembre 2026, en une demi-heure environ. Vérifiez l’horaire du retour avant de monter sur la dune.</li>'
 f'<li><strong>Sur la dune{N}:</strong> l’accès est gratuit toute l’année. L’escalier n’est installé que d’avril à la Toussaint{N}: en hiver, on monte directement dans le sable.</li>'
 f'<li><strong>En hiver</strong>, prenez un coupe-vent et des chaussures fermées{N}: il souffle fort au sommet, et la nuit tombe tôt en décembre.</li></ul>'
 f'\n<h2>Une journée à Arcachon sans voiture</h2><ul>'
 f'<li><strong>Le matin{N}:</strong> un TER depuis Bordeaux, puis la promenade du front de mer et la jetée Thiers.</li>'
 f'<li><strong>À midi{N}:</strong> la ville d’Hiver, ses villas du XIXe{N}siècle sur les hauteurs, puis un déjeuner en ville.</li>'
 f'<li><strong>L’après-midi{N}:</strong> le bus 3 jusqu’à la dune, pour le panorama sur le banc d’Arguin et le Cap Ferret, puis le train du soir vers Bordeaux.</li></ul>'
 f'<p>D’autres sorties en train depuis Bordeaux{N}: <a href="../bordeaux-saint-emilion-train/">Saint-Émilion</a> et <a href="../bordeaux-sarlat-train/">Sarlat</a>.</p>'
 f'\n<p class="maj">Trains relevés le 12{N}décembre 2026 sur SNCF Connect (aller{N}: horaire du 13{N}décembre, premier jour du nouveau service annuel{N}; retour{N}: horaire du 12{N}décembre){N}; vérifiez votre train le jour même. Bus Baïa{N}: horaire du 12{N}décembre 2026{N}; il peut changer, vérifiez avant de partir.</p>')
    D='../../aquitaine/dune-du-pilat/'
    return (
 f'<p>Arcachon is less than an hour from Bordeaux-Saint-Jean, with a direct train almost every hour. From Arcachon station a bus runs to the <a href="{D}">Dune du Pilat</a>, which is free to visit all year. Here are the trains, the bus and what to know in winter.</p>'
 '\n<h2>Trains at a glance</h2><table class="tbl"><thead><tr><th>Direction</th><th>Trains a day</th><th>Fastest</th><th>Average</th><th>First / last departure</th></tr></thead><tbody>'
 '<tr><td>Bordeaux → Arcachon</td><td>20, all direct</td><td>36 min (TGV)</td><td>51 min</td><td>8.03 am / 10.02 pm</td></tr>'
 '<tr><td>Arcachon → Bordeaux</td><td>23, all direct</td><td>40 min (TGV)</td><td>53 min</td><td>5.59 am / 9.05 pm</td></tr></tbody></table>'
 '<p>SNCF Connect timetables for Sunday 13 December 2026 (out) and Saturday 12 December 2026 (back).</p>'
 '\n<h2>Which train to take?</h2><ul>'
 '<li><strong>TER trains</strong> run most journeys: that Sunday, one leaves Bordeaux-Saint-Jean at 3 minutes past every hour (10.03 am, 11.03 am, 12.03 pm…), plus a few on the half hour.</li>'
 '<li><strong>TGV INOUI trains</strong> are slightly faster (3 a day this way: 12.57 pm, 5.24 pm and 7.25 pm) but need a ticket with a seat reservation.</li>'
 '<li><strong>Going back</strong>, on Saturday 12 December trains leave Arcachon every half hour in the morning and late afternoon; the last one leaves at 9.05 pm (arriving in Bordeaux at 9.58 pm).</li>'
 '<li><strong>Price:</strong> SNCF Connect shows no fixed fare for this route; check the day’s price when you book.</li></ul>'
 '\n<h2>From Arcachon station to the Dune du Pilat</h2><ul>'
 '<li><strong>By bus:</strong> Baïa line 3 runs from Arcachon station to the Dune du Pilat stop, about once an hour on Saturday 12 December 2026, in roughly half an hour. Check the time of the bus back before you climb the dune.</li>'
 '<li><strong>On the dune:</strong> access is free all year. The staircase is only in place from April to All Saints’ Day: in winter you climb straight up the sand.</li>'
 '<li><strong>In winter</strong>, bring a windproof jacket and closed shoes: it is very windy at the top, and night falls early in December.</li></ul>'
 '\n<h2>A day in Arcachon without a car</h2><ul>'
 '<li><strong>Morning:</strong> a TER from Bordeaux, then the seafront promenade and the Jetée Thiers.</li>'
 '<li><strong>Midday:</strong> the Ville d’Hiver and its 19th-century villas on the hill, then lunch in town.</li>'
 '<li><strong>Afternoon:</strong> bus 3 to the dune for the view over the Banc d’Arguin and Cap Ferret, then an evening train back to Bordeaux.</li></ul>'
 '<p>More train trips from Bordeaux: <a href="../bordeaux-to-saint-emilion-train/">Saint-Émilion</a> and <a href="../bordeaux-to-sarlat-train/">Sarlat</a>.</p>'
 '\n<p class="maj">Trains checked on 12 December 2026 on SNCF Connect (out: timetable for 13 December, the first day of the new yearly timetable; back: timetable for 12 December); check your train on the day. Baïa bus: timetable for 12 December 2026; it may change, check before you go.</p>')

def avignon(l):
    if l=='fr':
        A='../../provence/avignon/'
        return T(
 f'<p>De Marseille-Saint-Charles, des TER directs rejoignent la gare d’<a href="{A}">Avignon</a> Centre, au pied des remparts, en un peu moins d’une heure et demie. Avec un changement à Avignon TGV, on peut gagner une demi-heure. Voici les trains, les derniers retours et les horaires d’hiver du palais des Papes.</p>'
 f'\n<h2>Les trains en un coup d’œil</h2><table class="tbl"><thead><tr><th>Sens</th><th>Trajets par jour</th><th>TER directs</th><th>Le plus rapide</th><th>Premier / dernier départ</th></tr></thead><tbody>'
 f'<tr><td>Marseille → Avignon Centre</td><td>40</td><td>23 (1{N}h{N}18 à 1{N}h{N}55)</td><td>43{N}min, avec changement à Avignon TGV</td><td>6{N}h{N}08 / 22{N}h{N}40</td></tr>'
 f'<tr><td>Avignon Centre → Marseille</td><td>43</td><td>25</td><td>42{N}min, avec changement à Avignon TGV</td><td>5{N}h{N}52 / 21{N}h{N}44</td></tr></tbody></table>'
 f'<p>Horaires SNCF Connect du dimanche 13 décembre 2026, premier jour du nouveau service annuel. Durée moyenne{N}: 1{N}h{N}21 à l’aller, 1{N}h{N}24 au retour.</p>'
 f'\n<h2>Direct ou avec changement{N}?</h2><ul>'
 f'<li><strong>Le TER direct</strong> est le plus simple{N}: pas de réservation, arrivée dans le centre. Les plus rapides mettent environ 1{N}h{N}20 à 1{N}h{N}25 (8{N}h{N}40, 10{N}h{N}42, 11{N}h{N}40 ce dimanche-là){N}; certains, plus lents, s’arrêtent partout et approchent les 2{N}h.</li>'
 f'<li><strong>TGV puis navette{N}:</strong> un TGV jusqu’à Avignon TGV, puis le TER navette jusqu’à Avignon Centre. Le plus rapide ce dimanche{N}: 7{N}h{N}34, arrivée 8{N}h{N}17. Le TGV demande un billet avec réservation{N}; voir <a href="../gare-avignon-tgv-centre-ville/">comment aller de la gare d’Avignon TGV au centre-ville</a>.</li>'
 f'<li><strong>Pour le retour</strong>, le dernier TER direct part d’Avignon Centre à 20{N}h{N}30{N}; ensuite, il faut changer à Avignon TGV (dernier départ 21{N}h{N}44, arrivée 22{N}h{N}26 à Marseille).</li>'
 f'<li><strong>Prix{N}:</strong> SNCF Connect n’affiche pas de tarif fixe pour ce trajet{N}; vérifiez le prix du jour au moment de réserver.</li></ul>'
 f'\n<h2>Le palais des Papes cet hiver</h2><table class="tbl"><tbody>'
 f'<tr><td>Jusqu’au 18{N}décembre 2026</td><td>10{N}h-17{N}h</td></tr>'
 f'<tr><td>Du 19 au 31{N}décembre 2026</td><td>10{N}h-18{N}h</td></tr>'
 f'<tr><td>Du 1er au 4{N}janvier 2027</td><td>10{N}h-18{N}h</td></tr>'
 f'<tr><td>Du 5{N}janvier au 6{N}février 2027</td><td>10{N}h-17{N}h</td></tr>'
 f'<tr><td>Prix</td><td>16{N}€{N}; 13{N}€ en tarif réduit{N}; 10{N}€ de 10 à 17{N}ans{N}; gratuit avant 10{N}ans. Billet palais + pont d’Avignon{N}: 19,50{N}€</td></tr></tbody></table>'
 f'<p>Le site officiel indique un palais ouvert tous les jours, toute l’année{N}; dernière entrée une heure avant la fermeture. Juste à côté, les musées de la Ville (Petit Palais, Calvet, Lapidaire) sont gratuits, mais fermés le lundi, le 25{N}décembre et le 1er{N}janvier.</p>'
 f'\n<h2>Une journée à Avignon depuis Marseille</h2><ul>'
 f'<li><strong>Le matin{N}:</strong> le TER direct de 8{N}h{N}40 (arrivée 10{N}h{N}05), puis le palais des Papes (comptez deux heures).</li>'
 f'<li><strong>L’après-midi{N}:</strong> le pont Saint-Bénezet, le rocher des Doms et le musée du Petit Palais, sur la place du Palais.</li>'
 f'<li><strong>Le soir{N}:</strong> le TER direct de 17{N}h{N}51 ou de 19{N}h{N}03, ou plus tard avec un changement à Avignon TGV.</li></ul>'
 f'<p>Un jour de pluie{N}? Voir <a href="../que-faire-a-avignon-quand-il-pleut/">que faire à Avignon quand il pleut</a>. Autres sorties en train depuis Marseille{N}: <a href="../marseille-aix-en-provence-train/">Aix-en-Provence</a> et <a href="../marseille-cassis-train/">Cassis</a>.</p>'
 f'\n<p class="maj">Trains relevés le 12{N}décembre 2026 sur SNCF Connect (horaires du 13{N}décembre){N}; vérifiez votre train le jour même. Horaires et prix du palais des Papes relevés le 12{N}décembre 2026 sur son site officiel{N}; musées de la Ville{N}: site de la Ville d’Avignon, relevé le 6{N}décembre 2026. Ils peuvent changer, vérifiez avant de partir.</p>')
    A='../../provence/avignon/'
    return (
 f'<p>From Marseille-Saint-Charles, direct TER trains reach <a href="{A}">Avignon</a> Centre station, just outside the ramparts, in just under an hour and a half. With a change at Avignon TGV you can save half an hour. Here are the trains, the last ones back and the Palais des Papes’ winter hours.</p>'
 '\n<h2>Trains at a glance</h2><table class="tbl"><thead><tr><th>Direction</th><th>Journeys a day</th><th>Direct TER</th><th>Fastest</th><th>First / last departure</th></tr></thead><tbody>'
 '<tr><td>Marseille → Avignon Centre</td><td>40</td><td>23 (1 h 18 to 1 h 55)</td><td>43 min, with a change at Avignon TGV</td><td>6.08 am / 10.40 pm</td></tr>'
 '<tr><td>Avignon Centre → Marseille</td><td>43</td><td>25</td><td>42 min, with a change at Avignon TGV</td><td>5.52 am / 9.44 pm</td></tr></tbody></table>'
 '<p>SNCF Connect timetable for Sunday 13 December 2026, the first day of the new yearly timetable. Average journey: 1 h 21 out, 1 h 24 back.</p>'
 '\n<h2>Direct or with a change?</h2><ul>'
 '<li><strong>The direct TER</strong> is simplest: no reservation, and you arrive in the centre. The fastest take about 1 h 20 to 1 h 25 (8.40 am, 10.42 am, 11.40 am that Sunday); slower ones stop everywhere and take nearly 2 hours.</li>'
 '<li><strong>TGV then shuttle:</strong> a TGV to Avignon TGV, then the TER shuttle to Avignon Centre. The fastest that Sunday: 7.34 am, arriving 8.17 am. The TGV needs a ticket with a seat reservation; see <a href="../avignon-tgv-to-city-centre/">how to get from Avignon TGV station to the city centre</a>.</li>'
 '<li><strong>Going back</strong>, the last direct TER leaves Avignon Centre at 8.30 pm; after that you change at Avignon TGV (last departure 9.44 pm, arriving in Marseille at 10.26 pm).</li>'
 '<li><strong>Price:</strong> SNCF Connect shows no fixed fare for this route; check the day’s price when you book.</li></ul>'
 '\n<h2>The Palais des Papes this winter</h2><table class="tbl"><tbody>'
 '<tr><td>Until 18 December 2026</td><td>10 am-5 pm</td></tr>'
 '<tr><td>19 to 31 December 2026</td><td>10 am-6 pm</td></tr>'
 '<tr><td>1 to 4 January 2027</td><td>10 am-6 pm</td></tr>'
 '<tr><td>5 January to 6 February 2027</td><td>10 am-5 pm</td></tr>'
 '<tr><td>Price</td><td>€16; €13 reduced; €10 for ages 10 to 17; free under 10. Palace + Pont d’Avignon ticket: €19.50</td></tr></tbody></table>'
 '<p>The official website says the palace is open every day, all year; last entry one hour before closing. Next door, the city museums (Petit Palais, Calvet, Lapidaire) are free, but closed on Mondays, 25 December and 1 January.</p>'
 '\n<h2>A day in Avignon from Marseille</h2><ul>'
 '<li><strong>Morning:</strong> the 8.40 am direct TER (arriving 10.05 am), then the Palais des Papes (allow two hours).</li>'
 '<li><strong>Afternoon:</strong> the Pont Saint-Bénezet, the Rocher des Doms and the Petit Palais museum on Place du Palais.</li>'
 '<li><strong>Evening:</strong> the 5.51 pm or 7.03 pm direct TER, or later with a change at Avignon TGV.</li></ul>'
 '<p>Rainy day? See <a href="../avignon-rainy-day/">what to do in Avignon when it rains</a>. More train trips from Marseille: <a href="../marseille-to-aix-en-provence-train/">Aix-en-Provence</a> and <a href="../marseille-to-cassis-train/">Cassis</a>.</p>'
 '\n<p class="maj">Trains checked on 12 December 2026 on SNCF Connect (timetable for 13 December); check your train on the day. Palais des Papes hours and prices checked on 12 December 2026 on its official website; city museums: City of Avignon website, checked on 6 December 2026. They may change, check before you go.</p>')

P1=dict(photo='dune-du-pilat', og='dune-du-pilat', date='2026-12-12', acts=[],
 fr=dict(path='idees/bordeaux-arcachon-train', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De Bordeaux à Arcachon en train',
  title='De Bordeaux à Arcachon en train : horaires et dune',
  desc='Bordeaux-Arcachon : 20 trains directs, 51 min en moyenne, dernier retour à 21 h 05. Puis le bus 3 jusqu’à la dune du Pilat, gratuite toute l’année.',
  h1='Comment aller de Bordeaux à Arcachon en train',
  lead='Les trains directs depuis Bordeaux-Saint-Jean, le dernier retour du soir et le bus jusqu’à la dune du Pilat.',
  body=arcachon('fr'), book_lead='Excursions à la dune du Pilat et sur le bassin d’Arcachon.',
  faq=[('Y a-t-il un train direct de Bordeaux à Arcachon ?','Oui : 20 trains directs depuis Bordeaux-Saint-Jean le dimanche 13 décembre 2026, surtout des TER, d’après SNCF Connect.'),
       ('Combien de temps dure le trajet Bordeaux-Arcachon en train ?','51 minutes en moyenne, 36 minutes pour le TGV le plus rapide.'),
       ('À quelle heure part le dernier train d’Arcachon pour Bordeaux ?','À 21 h 05 (arrivée 21 h 58) le samedi 12 décembre 2026, d’après SNCF Connect. Vérifiez l’horaire de votre jour.'),
       ('Comment aller de la gare d’Arcachon à la dune du Pilat ?','Avec la ligne 3 du réseau Baïa, de la gare d’Arcachon à l’arrêt Dune du Pilat : environ un bus par heure et une demi-heure de trajet le 12 décembre 2026.'),
       ('La dune du Pilat est-elle accessible en hiver ?','Oui, l’accès est gratuit toute l’année. En hiver, il n’y a pas d’escalier : on monte directement dans le sable.')],
  cards_t='Nos guides autour de Bordeaux', cards=[dict(href='aquitaine/dune-du-pilat/',photo='dune-du-pilat',name='La dune du Pilat',txt='La plus haute dune d’Europe.'),dict(href='aquitaine/bordeaux/',photo='bordeaux',name='Bordeaux',txt='Les quais, la Cité du Vin et le centre classé.'),dict(href='idees/bordeaux-saint-emilion-train/',photo='saint-emilion',name='De Bordeaux à Saint-Émilion en train',txt='Le village du vin à 30 minutes.')]),
 en=dict(path='ideas/bordeaux-to-arcachon-train', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Bordeaux to Arcachon by train',
  title='Bordeaux to Arcachon by Train: Times and the Dune',
  desc='Bordeaux-Arcachon: 20 direct trains, 51 min on average, last train back at 9.05 pm. Then bus 3 to the Dune du Pilat, free to visit all year.',
  h1='How to get from Bordeaux to Arcachon by train',
  lead='Direct trains from Bordeaux-Saint-Jean, the last evening train back and the bus to the Dune du Pilat.',
  body=arcachon('en'), book_lead='Dune du Pilat and Arcachon Bay trips.',
  faq=[('Is there a direct train from Bordeaux to Arcachon?','Yes: 20 direct trains from Bordeaux-Saint-Jean on Sunday 13 December 2026, mostly TER, according to SNCF Connect.'),
       ('How long is the train from Bordeaux to Arcachon?','51 minutes on average, 36 minutes on the fastest TGV.'),
       ('What time is the last train from Arcachon to Bordeaux?','9.05 pm (arriving 9.58 pm) on Saturday 12 December 2026, according to SNCF Connect. Check the times for your day.'),
       ('How do I get from Arcachon station to the Dune du Pilat?','Take Baïa bus line 3 from Arcachon station to the Dune du Pilat stop: about one bus an hour and a half-hour ride on 12 December 2026.'),
       ('Can you visit the Dune du Pilat in winter?','Yes, access is free all year. In winter there is no staircase: you climb straight up the sand.')],
  cards_t='Our guides around Bordeaux', cards=[dict(href='aquitaine/dune-du-pilat/',photo='dune-du-pilat',name='The Dune du Pilat',txt='Europe’s highest sand dune.'),dict(href='aquitaine/bordeaux/',photo='bordeaux',name='Bordeaux',txt='The quays, the Cité du Vin and the listed centre.'),dict(href='ideas/bordeaux-to-saint-emilion-train/',photo='saint-emilion',name='Bordeaux to Saint-Émilion by train',txt='The wine village 30 minutes away.')]))
P2=dict(photo='avignon', og='avignon', date='2026-12-12', acts=[],
 fr=dict(path='idees/marseille-avignon-train', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De Marseille à Avignon en train',
  title='De Marseille à Avignon en train : horaires et palais',
  desc='Marseille-Avignon : 23 TER directs par jour vers Avignon Centre, 43 min au plus vite via Avignon TGV. Palais des Papes ouvert tous les jours cet hiver.',
  h1='Comment aller de Marseille à Avignon en train',
  lead='TER directs jusqu’au centre ou TGV avec changement, derniers trains du soir et horaires d’hiver du palais des Papes.',
  body=avignon('fr'), book_lead='Billets du palais des Papes et visites d’Avignon.',
  faq=[('Y a-t-il un train direct de Marseille à Avignon ?','Oui : 23 TER directs de Marseille-Saint-Charles à Avignon Centre le dimanche 13 décembre 2026, d’après SNCF Connect.'),
       ('Combien de temps dure le trajet Marseille-Avignon en train ?','Environ 1 h 20 à 1 h 25 en TER direct rapide, 1 h 21 en moyenne, et 43 minutes au plus vite avec un TGV et un changement à Avignon TGV.'),
       ('À quelle heure part le dernier train d’Avignon pour Marseille ?','Le dernier TER direct part d’Avignon Centre à 20 h 30 ; le dernier départ, avec changement à Avignon TGV, est à 21 h 44 (arrivée 22 h 26), le dimanche 13 décembre 2026.'),
       ('Quels sont les horaires du palais des Papes en décembre ?','De 10 h à 17 h jusqu’au 18 décembre 2026, puis de 10 h à 18 h du 19 décembre au 4 janvier. Dernière entrée une heure avant la fermeture.'),
       ('Combien coûte le palais des Papes ?','16 €, 13 € en tarif réduit, 10 € de 10 à 17 ans, gratuit avant 10 ans ; 19,50 € avec le pont d’Avignon (site officiel, décembre 2026).')],
  cards_t='Nos guides de Provence', cards=[dict(href='provence/avignon/',photo='avignon',name='Avignon',txt='Le palais des Papes et le pont.'),dict(href='provence/marseille/',photo='marseille',name='Marseille',txt='Le Vieux-Port, le Panier et Notre-Dame-de-la-Garde.'),dict(href='idees/avignon-arles-train/',photo='arles',name='D’Avignon à Arles en train',txt='15 minutes au plus vite.')]),
 en=dict(path='ideas/marseille-to-avignon-train', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Marseille to Avignon by train',
  title='Marseille to Avignon by Train: Times and the Palace',
  desc='Marseille-Avignon: 23 direct TER trains a day to Avignon Centre, 43 min at the fastest via Avignon TGV. The Palais des Papes is open daily this winter.',
  h1='How to get from Marseille to Avignon by train',
  lead='Direct TER trains to the centre or a TGV with a change, the last evening trains and the Palais des Papes’ winter hours.',
  body=avignon('en'), book_lead='Palais des Papes tickets and Avignon tours.',
  faq=[('Is there a direct train from Marseille to Avignon?','Yes: 23 direct TER trains from Marseille-Saint-Charles to Avignon Centre on Sunday 13 December 2026, according to SNCF Connect.'),
       ('How long is the train from Marseille to Avignon?','About 1 h 20 to 1 h 25 on a fast direct TER, 1 h 21 on average, and 43 minutes at the fastest with a TGV and a change at Avignon TGV.'),
       ('What time is the last train from Avignon to Marseille?','The last direct TER leaves Avignon Centre at 8.30 pm; the last departure, with a change at Avignon TGV, is at 9.44 pm (arriving 10.26 pm), on Sunday 13 December 2026.'),
       ('What are the Palais des Papes opening hours in December?','10 am-5 pm until 18 December 2026, then 10 am-6 pm from 19 December to 4 January. Last entry one hour before closing.'),
       ('How much is the Palais des Papes?','€16, €13 reduced, €10 for ages 10 to 17, free under 10; €19.50 with the Pont d’Avignon (official website, December 2026).')],
  cards_t='Our Provence guides', cards=[dict(href='provence/avignon/',photo='avignon',name='Avignon',txt='The Palais des Papes and the bridge.'),dict(href='provence/marseille/',photo='marseille',name='Marseille',txt='The Old Port, Le Panier and Notre-Dame de la Garde.'),dict(href='ideas/avignon-to-arles-train/',photo='arles',name='Avignon to Arles by train',txt='15 minutes at the fastest.')]))
CARDS={'arcachon':(P1,{'fr':'aquitaine/dune-du-pilat','en':'aquitaine/dune-du-pilat'},['d26516-ttd','l3438'],('Dune du Pilat et bassin d’Arcachon','Dune du Pilat and Arcachon Bay'),('Excursions à la dune et sur le bassin.','Trips to the dune and around the bay.'),(['Voir les activités','Excursions'],['See activities','Trips'])),
       'avignon':(P2,{'fr':'provence/avignon','en':'provence/avignon'},['d483-ttd','l60039'],('Palais des Papes et Avignon','Palais des Papes and Avignon'),('Billets du palais et visites de la ville.','Palace tickets and city tours.'),(['Voir les activités','Billets'],['See activities','Tickets']))}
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
