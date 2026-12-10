# « Rennes → Saint-Malo », « Paris → Saint-Malo » et « Paris → Bayeux » en train, FR+EN (10/12/2026, passage de 13 h 47).
# Sources relevées le 10/12/2026 :
#  sncf-connect.com Rennes → Saint-Malo (horaire du mercredi 9/12/2026) : 21 trains/j, 55 min moy., 42 mini (TGV INOUI direct), 6 h 35 → 21 h 39 ;
#   TER par Pontchaillou, Montreuil-sur-Ille, Dingé, Combourg, Bonnemain, Dol-de-Bretagne, La Fresnais, La Gouesnière-Cancale-Saint-Méloir ; prix non affiché → non écrit.
#  sncf-connect.com Saint-Malo → Rennes (horaire du vendredi 4/12/2026) : 21 trains/j, 54 min moy., 42 mini, 5 h 25 → 20 h 31.
#  sncf-connect.com Paris → Saint-Malo (horaire du vendredi 11/12/2026) : 15 trains/j, 5 directs, les autres avec correspondance à Rennes ; 2 h 41 moy., 2 h 28 mini ;
#   7 h 00 → 20 h 15, Paris-Montparnasse. Prix non affiché → non écrit.
#  sncf-connect.com Saint-Malo → Paris (horaire du 11/12/2026) : 13 trains/j, 3 directs (6 h 07, 12 h 04, 17 h 42), 10 via Rennes, 2 h 13 mini, 5 h 25 → 20 h 31.
#  aquarium-st-malo.com (relevé 10/12/2026) : billet non daté adulte (12 ans et +) 20,50 €, enfant 3-11 ans 16,50 € ; « billet malin » daté en ligne 19 €/15 € (4 jours avant).
#   Horaires d'hiver non lisibles de façon fiable → renvoi au site.
#  sncf-connect.com Paris → Bayeux (horaire du vendredi 4/12/2026) : 14 trains/j, 11 directs, 3 via Caen ; 2 h 23 moy., 2 h 12 mini ; 6 h 12 → 20 h 59 ; Paris Saint-Lazare.
#  sncf-connect.com Bayeux → Paris (horaire du 11/12/2026) : 14 trains/j, 10 directs, 2 h 13 mini, 6 h 40 → 20 h 13.
#  sncf-connect.com Caen → Bayeux (horaire du 11/12/2026) : 28 TER/j, 18 min moy., 15 mini, 5 h 48 → 22 h 57.
#  abmc.gov « Plan your visit » Normandy American Cemetery (relevé 10/12/2026) : 9 h-17 h, dernière entrée 16 h 30, tous les jours sauf 25/12 et 1/01, gratuit ;
#   réservation obligatoire d'avril à août ; 9 389 sépultures (page « About »).
#  Repris des pages du guide (nov. 2026) : gare de Saint-Malo à 20 min à pied d'Intra-Muros ; remparts gratuits toute l'année ; Grand Bé à marée basse ;
#   gare de Bayeux à 15 min à pied du centre ; Tapisserie au British Museum jusqu'au 11/07/2027, musée fermé (réouverture prévue en 2027) ;
#   minibus vers les plages depuis Bayeux ; Mémorial de Caen 20,80 €, fermé trois semaines en janvier.
#  Service annuel SNCF : les horaires changent le dimanche 13/12/2026 (mention reprise des pages trains du 9/12).
import sys,re; sys.path.insert(0,'/tmp/g')
from winter_gen import build
N='\xa0'
def sup(x): return f'<sup>{x}</sup>'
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
MAJ_SNCF='13'+N+'décembre'

# ---------------- RENNES → SAINT-MALO
def rsm(l):
    if l=='fr':
        S='../../bretagne/saint-malo/'; R='../../bretagne/rennes/'
        return (
 f'<p>De <a href="{R}">Rennes</a> à <a href="{S}">Saint-Malo</a>, le train met moins d’une heure, avec 21 trains par jour. La plupart sont des TER qui s’arrêtent dans les villages d’Ille-et-Vilaine{N}; quelques TGV font le trajet sans arrêt en 42{N}minutes. Voici les horaires, le dernier train du soir et que faire à Saint-Malo en décembre.</p>'
 f'\n<h2>Le train, en un coup d’œil</h2><table class="tbl"><tbody>'
 f'<tr><td>Départ</td><td>gare de Rennes</td></tr>'
 f'<tr><td>Arrivée</td><td>gare de Saint-Malo, à une vingtaine de minutes à pied d’Intra-Muros</td></tr>'
 f'<tr><td>Durée</td><td>55{N}minutes en moyenne, 42 pour les TGV directs</td></tr>'
 f'<tr><td>Fréquence</td><td>21 trains par jour, de 6{N}h{N}35 à 21{N}h{N}39 au départ de Rennes</td></tr>'
 f'<tr><td>Dernier retour</td><td><strong>20{N}h{N}31</strong> au départ de Saint-Malo (21 trains par jour, le premier à 5{N}h{N}25)</td></tr>'
 f'<tr><td>Arrêts des TER</td><td>selon les trains, Rennes-Pontchaillou, Montreuil-sur-Ille, Dingé, Combourg, Bonnemain, Dol-de-Bretagne, La Fresnais, La Gouesnière–Cancale–Saint-Méloir</td></tr></tbody></table>'
 f'<p>Le prix n’est pas le même pour un TER et un TGV{N}: comparez sur SNCF Connect, qui affiche le tarif du jour. Avec un TGV, la réservation est obligatoire{N}; avec un TER, le billet n’est pas lié à un train précis.</p>'
 f'<p><strong>Attention au soir{N}:</strong> le dernier départ de Saint-Malo vers Rennes est à 20{N}h{N}31, plus tôt que le dernier aller (21{N}h{N}39). Pour un dîner à Saint-Malo, prévoyez de dormir sur place.</p>'
 f'\n<h2>Que faire à Saint-Malo en décembre</h2><ul>'
 f'<li><strong>Le tour des remparts</strong>, environ deux kilomètres au-dessus de la mer, gratuit et ouvert toute l’année. Par grande marée, les vagues frappent la digue du Sillon.</li>'
 f'<li><strong>Le Grand Bé et le Fort National</strong>, accessibles à pied seulement à marée basse{N}: vérifiez l’horaire des marées et repartez avant que la mer ne remonte.</li>'
 f'<li><strong>Le Grand Aquarium</strong>, à l’abri un jour de pluie{N}: 20,50{N}€ pour un adulte, 16,50{N}€ de 3 à 11{N}ans, un peu moins en réservant en ligne au moins quatre jours avant. Les jours et heures d’ouverture changent selon les périodes{N}: vérifiez-les sur le site de l’aquarium.</li>'
 f'<li>Les rues de granit d’Intra-Muros, la cathédrale Saint-Vincent et les crêperies.</li></ul>'
 f'\n<h2>Bon à savoir</h2><ul>'
 f'<li>Les horaires des trains changent avec le <strong>service annuel du {MAJ_SNCF}</strong>{N}: vérifiez votre trajet sur SNCF Connect le jour même.</li>'
 f'<li>Le TER s’arrête à Dol-de-Bretagne et à La Gouesnière–Cancale–Saint-Méloir, pratiques pour <a href="../../bretagne/cancale/">Cancale</a>. Pour le Mont-Saint-Michel, voir <a href="../paris-mont-saint-michel-train/">comment aller au Mont-Saint-Michel en train</a>.</li>'
 f'<li>Depuis Paris{N}? Voir <a href="../paris-saint-malo-train/">de Paris à Saint-Malo en train</a> (TGV directs ou correspondance à Rennes).</li></ul>'
 f'<p class="maj">Trajets relevés le 10{N}décembre 2026 sur SNCF Connect (horaires du 9{N}décembre à l’aller et du 4{N}décembre au retour){N}; tarifs du Grand Aquarium relevés le 10{N}décembre 2026 sur son site officiel{N}; informations sur Saint-Malo relevées en novembre 2026. Ils peuvent changer, vérifiez avant de partir.</p>')
    S='../../brittany/saint-malo/'; R='../../brittany/rennes/'
    return (
 f'<p>From <a href="{R}">Rennes</a> to <a href="{S}">Saint-Malo</a>, the train takes under an hour, with 21 trains a day. Most are TER trains stopping at villages in Ille-et-Vilaine; a few TGVs run non-stop in 42 minutes. Here are the times, the last evening train and what to do in Saint-Malo in December.</p>'
 '\n<h2>The train at a glance</h2><table class="tbl"><tbody>'
 '<tr><td>From</td><td>Rennes station</td></tr>'
 '<tr><td>To</td><td>Saint-Malo station, about a 20-minute walk from Intra-Muros</td></tr>'
 '<tr><td>Journey time</td><td>55 minutes on average, 42 for the direct TGVs</td></tr>'
 '<tr><td>Frequency</td><td>21 trains a day, from 6.35 am to 9.39 pm from Rennes</td></tr>'
 '<tr><td>Last train back</td><td><strong>8.31 pm</strong> from Saint-Malo (21 trains a day, the first at 5.25 am)</td></tr>'
 '<tr><td>TER stops</td><td>depending on the train, Rennes-Pontchaillou, Montreuil-sur-Ille, Dingé, Combourg, Bonnemain, Dol-de-Bretagne, La Fresnais, La Gouesnière–Cancale–Saint-Méloir</td></tr></tbody></table>'
 '<p>TER and TGV fares differ: compare on SNCF Connect, which shows the day’s price. On a TGV, a seat reservation is compulsory; a TER ticket is not tied to a specific train.</p>'
 '<p><strong>Mind the evening:</strong> the last train from Saint-Malo to Rennes leaves at 8.31 pm, earlier than the last outbound train (9.39 pm). For dinner in Saint-Malo, plan to stay the night.</p>'
 '\n<h2>What to do in Saint-Malo in December</h2><ul>'
 '<li><strong>The ramparts walk</strong>, about two kilometres above the sea, free and open all year. At spring tides, waves crash against the Sillon sea wall.</li>'
 '<li><strong>Grand Bé and Fort National</strong>, reachable on foot only at low tide: check the tide times and head back before the sea comes in.</li>'
 '<li><strong>The Grand Aquarium</strong>, a good rainy-day option: €20.50 for adults, €16.50 for ages 3 to 11, a little less when booked online at least four days ahead. Opening days and hours vary through the year: check them on the aquarium’s website.</li>'
 '<li>The granite streets of Intra-Muros, Saint-Vincent Cathedral and the crêperies.</li></ul>'
 '\n<h2>Good to know</h2><ul>'
 '<li>Train times change with the <strong>new SNCF timetable on 13 December</strong>: check your journey on SNCF Connect on the day.</li>'
 '<li>The TER stops at Dol-de-Bretagne and La Gouesnière–Cancale–Saint-Méloir, handy for <a href="../../brittany/cancale/">Cancale</a>. For Mont-Saint-Michel, see <a href="../paris-to-mont-saint-michel-train/">how to get to Mont-Saint-Michel by train</a>.</li>'
 '<li>Coming from Paris? See <a href="../paris-to-saint-malo-train/">Paris to Saint-Malo by train</a> (direct TGVs or a change in Rennes).</li></ul>'
 '<p class="maj">Journeys checked on 10 December 2026 on SNCF Connect (timetables for 9 December outbound and 4 December for the return); Grand Aquarium prices checked on 10 December 2026 on its official website; Saint-Malo information checked in November 2026. They may change, check before you go.</p>')

# ---------------- PARIS → SAINT-MALO
def psm(l):
    if l=='fr':
        S='../../bretagne/saint-malo/'
        return (
 f'<p>Paris-Montparnasse – <a href="{S}">Saint-Malo</a>{N}: environ 2{N}h{N}30 de train. Le vendredi 11{N}décembre 2026, 15 trains font le trajet{N}: 5 TGV directs, les autres avec une correspondance à Rennes. Voici comment choisir, les derniers trains du retour et quoi faire en arrivant.</p>'
 f'\n<h2>Le train, en un coup d’œil</h2><table class="tbl"><tbody>'
 f'<tr><td>Départ</td><td>Paris-Montparnasse</td></tr>'
 f'<tr><td>Arrivée</td><td>gare de Saint-Malo, à une vingtaine de minutes à pied d’Intra-Muros</td></tr>'
 f'<tr><td>Durée</td><td>2{N}h{N}41 en moyenne{N}; le plus rapide 2{N}h{N}28 à l’aller et 2{N}h{N}13 au retour</td></tr>'
 f'<tr><td>Fréquence</td><td>15 trains par jour, de 7{N}h à 20{N}h{N}15 au départ de Paris (horaire du 11{N}décembre)</td></tr>'
 f'<tr><td>Directs</td><td>5 à l’aller{N}; 3 au retour, à 6{N}h{N}07, 12{N}h{N}04 et 17{N}h{N}42</td></tr>'
 f'<tr><td>Dernier retour</td><td><strong>20{N}h{N}31</strong> au départ de Saint-Malo, avec correspondance à Rennes (13 trains par jour)</td></tr></tbody></table>'
 f'<p><strong>Direct ou avec correspondance{N}?</strong> Le direct évite de changer de train avec les bagages. Avec correspondance, on prend le TGV jusqu’à Rennes puis un TER ou un TGV jusqu’à Saint-Malo (environ 55{N}minutes en TER){N}: la durée totale est proche, mais vérifiez le temps de correspondance. Les prix changent selon le jour et l’heure{N}: comparez sur SNCF Connect.</p>'
 f'\n<h2>En arrivant à Saint-Malo</h2><ul>'
 f'<li>Comptez une vingtaine de minutes à pied jusqu’à la ville close, Intra-Muros.</li>'
 f'<li><strong>Les remparts</strong>{N}: deux kilomètres de promenade au-dessus de la mer, gratuits toute l’année.</li>'
 f'<li><strong>Le Grand Bé</strong>, où repose Chateaubriand, et le Fort National{N}: à pied seulement à marée basse, regardez l’horaire des marées.</li>'
 f'<li><strong>Le Grand Aquarium</strong> par mauvais temps{N}: 20,50{N}€ pour un adulte, 16,50{N}€ de 3 à 11{N}ans{N}; jours et heures d’ouverture sur le site de l’aquarium.</li></ul>'
 f'\n<h2>Pour un week-end en Bretagne</h2><ul>'
 f'<li><a href="../../bretagne/dinan/">Dinan</a> et <a href="../../bretagne/cancale/">Cancale</a> sont proches de Saint-Malo, mais plus simples en voiture qu’en train.</li>'
 f'<li>Une nuit à Rennes{N}? Voir <a href="../rennes-saint-malo-train/">de Rennes à Saint-Malo en train</a> (21 trains par jour).</li>'
 f'<li>Le Mont-Saint-Michel en plus{N}? Voir <a href="../paris-mont-saint-michel-train/">de Paris au Mont-Saint-Michel en train</a>.</li>'
 f'<li>Les horaires changent avec le <strong>service annuel du {MAJ_SNCF}</strong>{N}: vérifiez votre trajet sur SNCF Connect.</li></ul>'
 f'<p class="maj">Trajets relevés le 10{N}décembre 2026 sur SNCF Connect (horaire du vendredi 11{N}décembre){N}; tarifs du Grand Aquarium relevés le 10{N}décembre 2026 sur son site officiel{N}; informations sur Saint-Malo relevées en novembre 2026. Ils peuvent changer, vérifiez avant de partir.</p>')
    S='../../brittany/saint-malo/'
    return (
 f'<p>Paris-Montparnasse to <a href="{S}">Saint-Malo</a>: about 2 hours 30 by train. On Friday 11 December 2026, 15 trains make the trip: 5 direct TGVs, the others with a change in Rennes. Here is how to choose, the last trains back and what to do when you arrive.</p>'
 '\n<h2>The train at a glance</h2><table class="tbl"><tbody>'
 '<tr><td>From</td><td>Paris-Montparnasse</td></tr>'
 '<tr><td>To</td><td>Saint-Malo station, about a 20-minute walk from Intra-Muros</td></tr>'
 '<tr><td>Journey time</td><td>2 h 41 on average; fastest 2 h 28 outbound and 2 h 13 on the way back</td></tr>'
 '<tr><td>Frequency</td><td>15 trains a day, from 7 am to 8.15 pm from Paris (timetable for 11 December)</td></tr>'
 '<tr><td>Direct trains</td><td>5 outbound; 3 back, at 6.07 am, 12.04 pm and 5.42 pm</td></tr>'
 '<tr><td>Last train back</td><td><strong>8.31 pm</strong> from Saint-Malo, with a change in Rennes (13 trains a day)</td></tr></tbody></table>'
 '<p><strong>Direct or with a change?</strong> A direct train saves changing with your luggage. With a change, you take the TGV to Rennes, then a TER or TGV to Saint-Malo (about 55 minutes by TER): the total time is similar, but check the connection time. Fares vary with the day and time: compare on SNCF Connect.</p>'
 '\n<h2>When you arrive in Saint-Malo</h2><ul>'
 '<li>Allow about 20 minutes on foot to the walled town, Intra-Muros.</li>'
 '<li><strong>The ramparts</strong>: a two-kilometre walk above the sea, free all year.</li>'
 '<li><strong>Grand Bé</strong>, where Chateaubriand is buried, and Fort National: on foot only at low tide, check the tide times.</li>'
 '<li><strong>The Grand Aquarium</strong> in bad weather: €20.50 for adults, €16.50 for ages 3 to 11; opening days and hours on the aquarium’s website.</li></ul>'
 '\n<h2>For a weekend in Brittany</h2><ul>'
 '<li><a href="../../brittany/dinan/">Dinan</a> and <a href="../../brittany/cancale/">Cancale</a> are close to Saint-Malo, but easier by car than by train.</li>'
 '<li>A night in Rennes? See <a href="../rennes-to-saint-malo-train/">Rennes to Saint-Malo by train</a> (21 trains a day).</li>'
 '<li>Adding Mont-Saint-Michel? See <a href="../paris-to-mont-saint-michel-train/">Paris to Mont-Saint-Michel by train</a>.</li>'
 '<li>Times change with the <strong>new SNCF timetable on 13 December</strong>: check your journey on SNCF Connect.</li></ul>'
 '<p class="maj">Journeys checked on 10 December 2026 on SNCF Connect (timetable for Friday 11 December); Grand Aquarium prices checked on 10 December 2026 on its official website; Saint-Malo information checked in November 2026. They may change, check before you go.</p>')

# ---------------- PARIS → BAYEUX
def pby(l):
    if l=='fr':
        B='../../normandie/bayeux/'; D='../../normandie/plages-du-debarquement/'; C='../../normandie/caen/'
        return (
 f'<p><a href="{B}">Bayeux</a> est la meilleure base pour visiter les <a href="{D}">plages du Débarquement</a>, et on y va très bien en train depuis Paris-Saint-Lazare{N}: 14 trains par jour, dont 11 directs, en 2{N}h{N}23 en moyenne. Voici les horaires, comment rejoindre les plages sans voiture et ce qui est ouvert en hiver.</p>'
 f'\n<h2>Le train, en un coup d’œil</h2><table class="tbl"><tbody>'
 f'<tr><td>Départ</td><td>Paris-Saint-Lazare</td></tr>'
 f'<tr><td>Arrivée</td><td>gare de Bayeux, à un quart d’heure à pied du centre</td></tr>'
 f'<tr><td>Durée</td><td>2{N}h{N}23 en moyenne, 2{N}h{N}12 pour les plus rapides</td></tr>'
 f'<tr><td>Fréquence</td><td>14 trains par jour, de 6{N}h{N}12 à 20{N}h{N}59{N}; 11 directs, les autres avec correspondance à Caen</td></tr>'
 f'<tr><td>Dernier retour</td><td><strong>20{N}h{N}13</strong> au départ de Bayeux (14 trains par jour, 10 directs, le premier à 6{N}h{N}40)</td></tr></tbody></table>'
 f'<p>Les trains directs passent par Caen. Si vous manquez un direct, les TER entre Caen et Bayeux sont fréquents{N}: 28 par jour, en 15 à 20{N}minutes. Les prix changent selon le jour et l’heure{N}: comparez sur SNCF Connect.</p>'
 f'\n<h2>Rejoindre les plages sans voiture</h2><p>Les sites sont répartis sur une centaine de kilomètres de côte{N}: sans voiture, le plus simple est une <strong>visite guidée en minibus au départ de Bayeux</strong>, qui enchaîne Omaha Beach, la Pointe du Hoc et le cimetière américain. Omaha Beach et Arromanches sont à une vingtaine de minutes de route.</p>'
 f'\n<h2>Ce qui est ouvert en hiver</h2><ul>'
 f'<li><strong>Le cimetière américain de Colleville-sur-Mer</strong>{N}: gratuit, de 9{N}h à 17{N}h (dernière entrée 16{N}h{N}30), tous les jours sauf le 25{N}décembre et le 1{sup("er")}{N}janvier. 9{N}389 soldats américains y reposent.</li>'
 f'<li><strong>La cathédrale de Bayeux</strong>, entrée libre, et la vieille ville au bord de l’Aure.</li>'
 f'<li><strong>La Tapisserie de Bayeux n’est pas à Bayeux</strong>{N}: le musée est fermé pour travaux et la tapisserie est exposée au British Museum, à Londres, jusqu’au 11{N}juillet 2027.</li>'
 f'<li><a href="{C}">Le Mémorial de Caen</a>, sur le chemin{N}: 20,80{N}€, au moins trois heures de visite. Il ferme trois semaines en janvier{N}: vérifiez les dates avant d’y aller.</li></ul>'
 f'\n<h2>Bon à savoir</h2><ul>'
 f'<li>En hiver, les jours sont courts{N}: prenez un train tôt le matin et gardez les sites en plein air pour le milieu de journée.</li>'
 f'<li>Les horaires changent avec le <strong>service annuel du {MAJ_SNCF}</strong>{N}: vérifiez votre trajet sur SNCF Connect le jour même.</li>'
 f'<li>Autres trains depuis Paris{N}: <a href="../paris-mont-saint-michel-train/">le Mont-Saint-Michel</a> et <a href="../paris-rouen-train/">Rouen</a>.</li></ul>'
 f'<p class="maj">Trajets relevés le 10{N}décembre 2026 sur SNCF Connect (horaires du 4{N}décembre à l’aller et du 11{N}décembre au retour){N}; cimetière américain relevé le 10{N}décembre 2026 sur le site de l’American Battle Monuments Commission{N}; informations sur Bayeux et Caen relevées en novembre 2026. Ils peuvent changer, vérifiez avant de partir.</p>')
    B='../../normandy/bayeux/'; D='../../normandy/plages-du-debarquement/'; C='../../normandy/caen/'
    return (
 f'<p><a href="{B}">Bayeux</a> is the best base for visiting the <a href="{D}">D-Day beaches</a>, and it is easy to reach by train from Paris-Saint-Lazare: 14 trains a day, 11 of them direct, taking 2 h 23 on average. Here are the times, how to reach the beaches without a car and what is open in winter.</p>'
 '\n<h2>The train at a glance</h2><table class="tbl"><tbody>'
 '<tr><td>From</td><td>Paris-Saint-Lazare</td></tr>'
 '<tr><td>To</td><td>Bayeux station, a 15-minute walk from the centre</td></tr>'
 '<tr><td>Journey time</td><td>2 h 23 on average, 2 h 12 for the fastest</td></tr>'
 '<tr><td>Frequency</td><td>14 trains a day, from 6.12 am to 8.59 pm; 11 direct, the others with a change in Caen</td></tr>'
 '<tr><td>Last train back</td><td><strong>8.13 pm</strong> from Bayeux (14 trains a day, 10 direct, the first at 6.40 am)</td></tr></tbody></table>'
 '<p>The direct trains run via Caen. If you miss a direct one, TER trains between Caen and Bayeux are frequent: 28 a day, taking 15 to 20 minutes. Fares vary with the day and time: compare on SNCF Connect.</p>'
 '\n<h2>Reaching the beaches without a car</h2><p>The sites are spread along about a hundred kilometres of coast: without a car, the easiest option is a <strong>guided minibus tour from Bayeux</strong>, taking in Omaha Beach, Pointe du Hoc and the American Cemetery. Omaha Beach and Arromanches are about twenty minutes’ drive away.</p>'
 '\n<h2>What is open in winter</h2><ul>'
 '<li><strong>The Normandy American Cemetery at Colleville-sur-Mer</strong>: free, 9 am to 5 pm (last entry 4.30 pm), daily except 25 December and 1 January. 9,389 American soldiers are buried there.</li>'
 '<li><strong>Bayeux Cathedral</strong>, free entry, and the old town along the Aure.</li>'
 '<li><strong>The Bayeux Tapestry is not in Bayeux</strong>: the museum is closed for works and the tapestry is on display at the British Museum in London until 11 July 2027.</li>'
 f'<li><a href="{C}">The Caen Memorial</a>, on the way: €20.80, allow at least three hours. It closes for three weeks in January: check the dates before you go.</li></ul>'
 '\n<h2>Good to know</h2><ul>'
 '<li>Winter days are short: take an early train and keep the outdoor sites for the middle of the day.</li>'
 '<li>Times change with the <strong>new SNCF timetable on 13 December</strong>: check your journey on SNCF Connect on the day.</li>'
 '<li>Other trains from Paris: <a href="../paris-to-mont-saint-michel-train/">Mont-Saint-Michel</a> and <a href="../paris-to-rouen-train/">Rouen</a>.</li></ul>'
 '<p class="maj">Journeys checked on 10 December 2026 on SNCF Connect (timetables for 4 December outbound and 11 December for the return); American Cemetery checked on 10 December 2026 on the American Battle Monuments Commission website; Bayeux and Caen information checked in November 2026. They may change, check before you go.</p>')

PR=dict(photo='saint-malo', og='saint-malo', date='2026-12-10', acts=[({'fr':'bretagne/saint-malo','en':'brittany/saint-malo'},0)],
 fr=dict(path='idees/rennes-saint-malo-train', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De Rennes à Saint-Malo',
  title='De Rennes à Saint-Malo en train : horaires, durée',
  desc='De Rennes à Saint-Malo en train : 21 trains par jour, 55 minutes en moyenne, 42 en TGV direct, dernier retour à 20 h 31. Que faire à Saint-Malo en hiver.',
  h1='Comment aller de Rennes à Saint-Malo en train',
  lead='Le TER en moins d’une heure ou le TGV direct en 42 minutes, le dernier train du soir et que faire à Saint-Malo en décembre.',
  body=rsm('fr'), book_lead='Visites guidées à Saint-Malo.',
  faq=[('Combien de temps dure le train de Rennes à Saint-Malo'+N+'?','55 minutes en moyenne et 42 minutes pour les TGV directs. Il y a 21 trains par jour, de 6 h 35 à 21 h 39 au départ de Rennes.'),
       ('À quelle heure part le dernier train de Saint-Malo pour Rennes'+N+'?','À 20 h 31 dans l’horaire du 4 décembre 2026. Les horaires changent le 13 décembre : vérifiez sur SNCF Connect.'),
       ('La gare de Saint-Malo est-elle loin d’Intra-Muros'+N+'?','Comptez une vingtaine de minutes à pied jusqu’à la ville close.'),
       ('Quels sont les arrêts du TER entre Rennes et Saint-Malo'+N+'?','Selon les trains : Rennes-Pontchaillou, Montreuil-sur-Ille, Dingé, Combourg, Bonnemain, Dol-de-Bretagne, La Fresnais et La Gouesnière–Cancale–Saint-Méloir. Les TGV directs ne s’arrêtent pas.')],
  cards_t='Nos guides de Bretagne', cards=[dict(href='bretagne/saint-malo/',photo='saint-malo',name='Saint-Malo',txt='Les remparts, Intra-Muros et le Grand Bé.'),dict(href='bretagne/rennes/',photo='rennes',name='Rennes',txt='Le Parlement de Bretagne et le marché des Lices.'),dict(href='bretagne/cancale/',photo='cancale',name='Cancale',txt='Le port des huîtres, près de Saint-Malo.')]),
 en=dict(path='ideas/rennes-to-saint-malo-train', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Rennes to Saint-Malo',
  title='Rennes to Saint-Malo by Train: Times and Duration',
  desc='Rennes to Saint-Malo by train: 21 trains a day, 55 minutes on average, 42 by direct TGV, last train back 8.31 pm. What to do in Saint-Malo in winter.',
  h1='How to get from Rennes to Saint-Malo by train',
  lead='The TER in under an hour or the direct TGV in 42 minutes, the last evening train and what to do in Saint-Malo in December.',
  body=rsm('en'), book_lead='Guided tours in Saint-Malo.',
  faq=[('How long is the train from Rennes to Saint-Malo?','55 minutes on average and 42 minutes for the direct TGVs. There are 21 trains a day, from 6.35 am to 9.39 pm from Rennes.'),
       ('What time is the last train from Saint-Malo to Rennes?','8.31 pm in the timetable for 4 December 2026. Times change on 13 December: check on SNCF Connect.'),
       ('Is Saint-Malo station far from Intra-Muros?','Allow about 20 minutes on foot to the walled town.'),
       ('Where does the TER stop between Rennes and Saint-Malo?','Depending on the train: Rennes-Pontchaillou, Montreuil-sur-Ille, Dingé, Combourg, Bonnemain, Dol-de-Bretagne, La Fresnais and La Gouesnière–Cancale–Saint-Méloir. The direct TGVs do not stop.')],
  cards_t='Our Brittany guides', cards=[dict(href='brittany/saint-malo/',photo='saint-malo',name='Saint-Malo',txt='The ramparts, Intra-Muros and Grand Bé.'),dict(href='brittany/rennes/',photo='rennes',name='Rennes',txt='The Brittany Parliament and the Lices market.'),dict(href='brittany/cancale/',photo='cancale',name='Cancale',txt='The oyster port near Saint-Malo.')]))
PS=dict(photo='saint-malo', og='saint-malo', date='2026-12-10', acts=[({'fr':'bretagne/saint-malo','en':'brittany/saint-malo'},0),({'fr':'normandie/mont-saint-michel','en':'normandy/mont-saint-michel'},0)],
 fr=dict(path='idees/paris-saint-malo-train', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De Paris à Saint-Malo',
  title='De Paris à Saint-Malo en train : TGV direct ou Rennes',
  desc='De Paris-Montparnasse à Saint-Malo : 15 trains par jour, 5 TGV directs, 2 h 30 environ, dernier retour à 20 h 31. Que faire en arrivant à Saint-Malo.',
  h1='Comment aller de Paris à Saint-Malo en train',
  lead='TGV direct ou correspondance à Rennes, les derniers trains du retour et quoi faire en arrivant à Saint-Malo.',
  body=psm('fr'), book_lead='Visites guidées à Saint-Malo et au Mont-Saint-Michel.',
  faq=[('Combien de temps dure le train de Paris à Saint-Malo'+N+'?','2 h 41 en moyenne d’après SNCF Connect, 2 h 28 pour le plus rapide à l’aller et 2 h 13 au retour, au départ de Paris-Montparnasse.'),
       ('Y a-t-il des TGV directs entre Paris et Saint-Malo'+N+'?','Oui : 5 directs sur 15 trains à l’aller le vendredi 11 décembre 2026, et 3 au retour (6 h 07, 12 h 04 et 17 h 42). Les autres trains ont une correspondance à Rennes.'),
       ('À quelle heure part le dernier train de Saint-Malo pour Paris'+N+'?','À 20 h 31, avec une correspondance à Rennes, dans l’horaire du 11 décembre 2026. Les horaires changent le 13 décembre : vérifiez sur SNCF Connect.'),
       ('De quelle gare de Paris part le train pour Saint-Malo'+N+'?','De Paris-Montparnasse.')],
  cards_t='Nos guides de Bretagne', cards=[dict(href='bretagne/saint-malo/',photo='saint-malo',name='Saint-Malo',txt='Les remparts, Intra-Muros et le Grand Bé.'),dict(href='bretagne/dinan/',photo='dinan',name='Dinan',txt='La cité médiévale au bord de la Rance.'),dict(href='bretagne/cancale/',photo='cancale',name='Cancale',txt='Le port des huîtres, près de Saint-Malo.')]),
 en=dict(path='ideas/paris-to-saint-malo-train', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Paris to Saint-Malo',
  title='Paris to Saint-Malo by Train: Direct TGV or via Rennes',
  desc='Paris-Montparnasse to Saint-Malo: 15 trains a day, 5 direct TGVs, about 2.5 hours, last train back 8.31 pm. What to do when you arrive in Saint-Malo.',
  h1='How to get from Paris to Saint-Malo by train',
  lead='Direct TGV or a change in Rennes, the last trains back and what to do when you arrive in Saint-Malo.',
  body=psm('en'), book_lead='Guided tours in Saint-Malo and at Mont-Saint-Michel.',
  faq=[('How long is the train from Paris to Saint-Malo?','2 h 41 on average according to SNCF Connect, 2 h 28 for the fastest outbound and 2 h 13 on the way back, from Paris-Montparnasse.'),
       ('Are there direct TGVs between Paris and Saint-Malo?','Yes: 5 direct out of 15 trains outbound on Friday 11 December 2026, and 3 on the way back (6.07 am, 12.04 pm and 5.42 pm). The other trains involve a change in Rennes.'),
       ('What time is the last train from Saint-Malo to Paris?','8.31 pm, with a change in Rennes, in the timetable for 11 December 2026. Times change on 13 December: check on SNCF Connect.'),
       ('Which Paris station does the Saint-Malo train leave from?','Paris-Montparnasse.')],
  cards_t='Our Brittany guides', cards=[dict(href='brittany/saint-malo/',photo='saint-malo',name='Saint-Malo',txt='The ramparts, Intra-Muros and Grand Bé.'),dict(href='brittany/dinan/',photo='dinan',name='Dinan',txt='The medieval town on the Rance.'),dict(href='brittany/cancale/',photo='cancale',name='Cancale',txt='The oyster port near Saint-Malo.')]))
PB=dict(photo='bayeux', og='bayeux', date='2026-12-10', acts=[({'fr':'normandie/plages-du-debarquement','en':'normandy/plages-du-debarquement'},0)],
 fr=dict(path='idees/paris-bayeux-train', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De Paris à Bayeux',
  title='De Paris à Bayeux en train : plages du Débarquement',
  desc='De Paris-Saint-Lazare à Bayeux : 14 trains par jour dont 11 directs, 2 h 23 en moyenne, dernier retour à 20 h 13. Rejoindre les plages sans voiture.',
  h1='Comment aller de Paris à Bayeux en train (plages du Débarquement)',
  lead='Les trains directs depuis Saint-Lazare, le dernier retour, les plages sans voiture et ce qui est ouvert en hiver.',
  body=pby('fr'), book_lead='Visites des plages du Débarquement au départ de Bayeux.',
  faq=[('Combien de temps dure le train de Paris à Bayeux'+N+'?','2 h 23 en moyenne et 2 h 12 pour les plus rapides, au départ de Paris-Saint-Lazare. Il y a 14 trains par jour, dont 11 directs.'),
       ('À quelle heure part le dernier train de Bayeux pour Paris'+N+'?','À 20 h 13 dans l’horaire du 11 décembre 2026. Les horaires changent le 13 décembre : vérifiez sur SNCF Connect.'),
       ('Comment aller aux plages du Débarquement sans voiture'+N+'?','Le plus simple est une visite guidée en minibus au départ de Bayeux : elle enchaîne Omaha Beach, la Pointe du Hoc et le cimetière américain.'),
       ('Le cimetière américain de Colleville est-il ouvert en hiver'+N+'?','Oui, tous les jours de 9 h à 17 h (dernière entrée 16 h 30), sauf le 25 décembre et le 1er janvier. L’entrée est gratuite.')],
  cards_t='Nos guides de Normandie', cards=[dict(href='normandie/bayeux/',photo='bayeux',name='Bayeux',txt='La cathédrale et la base des plages.'),dict(href='normandie/plages-du-debarquement/',photo='plages-du-debarquement',name='Plages du Débarquement',txt='Omaha Beach, la Pointe du Hoc et le cimetière américain.'),dict(href='normandie/caen/',photo='caen',name='Caen',txt='Le Mémorial et le château de Guillaume.')]),
 en=dict(path='ideas/paris-to-bayeux-train', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Paris to Bayeux',
  title='Paris to Bayeux by Train for the D-Day Beaches',
  desc='Paris-Saint-Lazare to Bayeux: 14 trains a day, 11 direct, 2 h 23 on average, last train back 8.13 pm. How to reach the D-Day beaches without a car.',
  h1='How to get from Paris to Bayeux by train (D-Day beaches)',
  lead='Direct trains from Saint-Lazare, the last train back, the beaches without a car and what is open in winter.',
  body=pby('en'), book_lead='D-Day beach tours from Bayeux.',
  faq=[('How long is the train from Paris to Bayeux?','2 h 23 on average and 2 h 12 for the fastest, from Paris-Saint-Lazare. There are 14 trains a day, 11 of them direct.'),
       ('What time is the last train from Bayeux to Paris?','8.13 pm in the timetable for 11 December 2026. Times change on 13 December: check on SNCF Connect.'),
       ('How do I get to the D-Day beaches without a car?','The easiest option is a guided minibus tour from Bayeux, taking in Omaha Beach, Pointe du Hoc and the American Cemetery.'),
       ('Is the Normandy American Cemetery open in winter?','Yes, daily from 9 am to 5 pm (last entry 4.30 pm), except 25 December and 1 January. Entry is free.')],
  cards_t='Our Normandy guides', cards=[dict(href='normandy/bayeux/',photo='bayeux',name='Bayeux',txt='The cathedral and a base for the beaches.'),dict(href='normandy/plages-du-debarquement/',photo='plages-du-debarquement',name='D-Day beaches',txt='Omaha Beach, Pointe du Hoc and the American Cemetery.'),dict(href='normandy/caen/',photo='caen',name='Caen',txt='The Memorial and William’s castle.')]))
for P in (PR,PS,PB):
    for l in ('fr','en'):
        assert len(P[l]['title'])<=58,(l,P[l]['title'],len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,P[l]['desc'],len(P[l]['desc']))
for P in (PR,PS,PB):
    for l in ('fr','en'):
        out=build(P,l); print(out)
        s=open(out).read()
        if P is PR:
            c=card_from(l,'bretagne/saint-malo' if l=='fr' else 'brittany/saint-malo',['287930P10'],'idees-rennes-saint-malo-train' if l=='fr' else 'ideas-rennes-to-saint-malo-train',
                'Saint-Malo en 1944 : visite guidée à pied' if l=='fr' else 'Saint-Malo in 1944: guided walking tour',
                'Intra-Muros, détruite puis reconstruite : une visite pour comprendre la ville.' if l=='fr' else 'Intra-Muros, destroyed then rebuilt: a tour to understand the town.',
                ['Voir l’offre' if l=='fr' else 'See the offer'])
        elif P is PB:
            c=card_from(l,'normandie/bayeux' if l=='fr' else 'normandy/bayeux',['bayeux-l32401','d909-ttd'],'idees-paris-bayeux-train' if l=='fr' else 'ideas-paris-to-bayeux-train',
                'Visites au départ de Bayeux' if l=='fr' else 'Tours from Bayeux',
                'Plages du Débarquement en minibus et visites de la ville.' if l=='fr' else 'D-Day beaches by minibus and town tours.',
                ['Billets','Autres billets'] if l=='fr' else ['Tickets','More tickets'])
        else: c=''
        if c:
            s=s.replace('</ul>',c+'</ul>',1) if False else re.sub(r'(<ul class="acts">.*?)(</ul>)',lambda m:m.group(1)+c+m.group(2),s,count=1,flags=re.S)
            open(out,'w').write(s)
