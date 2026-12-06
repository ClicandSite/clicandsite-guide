# « Côte d'Azur le 25 décembre et le 1er janvier : ce qui est ouvert » FR+EN (06/12/2026, passage de 1 h 47)
# Sources relevées le 6/12/2026 : cotedazurfrance.fr (village de Noël de Nice, fiche OT Nice màj 16/11/2026 : 25/11-3/01, tous les jours, accès libre ;
# village de Noël de Cannes, fiche OT Cannes màj 24/11 : 28/11-3/01, 11h-21h dim.-jeu., 11h-22h ven.-sam., horaires exceptionnels 24/12 20h et 31/12 22h ;
# patinoire de Cannes màj 20/11 : 5 €, gratuite 4-10 ans 10h-13h ; Riviera Lines : pas de traversée le dimanche du 1/11 au 1/04 ;
# musée des Explorations du Monde màj 2/11 : gratuit le 1er dimanche du mois de novembre à mars ; Fondation Maeght màj 4/12 : toute l'année tous les jours 10h-18h) ;
# musee.oceano.org (ouvert tous les jours sauf 25/12 et week-end du GP) ; villa-ephrussi.com (2/11/2026-31/01/2027 : 10h-16h30 semaine, 10h-18h week-ends et vacances scolaires).
# Repris des pages du guide : Chagall, Matisse, Picasso Antibes, Fort Carré fermés 1/01 et 25/12 ; Monaco Forêt enchantée ; voitures du Prince fermées le 25/12 ; Nice village 12h-19h le 31/12 (nice.fr lu le 30/11).
import sys; sys.path.insert(0,'/tmp/g')
from winter_gen import build
N=' '
def body(l):
    if l=='fr':
        C='../../cote-d-azur/'
        return (
 f'<p>Noël 2026 et le Jour de l’An 2027 tombent tous les deux un vendredi. Sur la Côte d’Azur, les grands musées de Nice et d’Antibes ferment ces deux jours-là, mais les villages de Noël, l’aquarium de Monaco (le 1er{N}janvier) et les promenades en bord de mer restent accessibles. Voici, ville par ville, ce qui est ouvert et ce qui ne l’est pas.</p>'
 f'\n<h2>À Nice</h2><ul>'
 f'<li><strong>Ouvert{N}: le village de Noël</strong>, au jardin Albert-Ier et place Masséna, tous les jours jusqu’au 3{N}janvier 2027, en accès libre. Le 31{N}décembre, il ferme à 19{N}h. Voir notre <a href="{C}noel-cote-d-azur/">guide de Noël sur la Côte d’Azur</a>.</li>'
 f'<li><strong>Ouvert{N}: les balades en plein air</strong>, gratuites{N}: la <a href="{C}promenade-des-anglais/">promenade des Anglais</a>, le <a href="{C}vieux-nice/">Vieux-Nice</a> et la <a href="{C}colline-du-chateau/">colline du Château</a> (le parc ferme vers 18{N}h en hiver).</li>'
 f'<li><strong>Fermés le 25{N}décembre et le 1er{N}janvier{N}: le <a href="{C}musee-chagall/">musée Chagall</a> et le <a href="{C}musee-matisse/">musée Matisse</a></strong>. Tous deux ferment aussi le mardi{N}: pour les voir pendant les fêtes, visez le samedi 26 ou le dimanche 27{N}décembre.</li></ul>'
 f'\n<h2>À Cannes</h2><ul>'
 f'<li><strong>Ouvert{N}: le village de Noël et sa patinoire</strong>, allées de la Liberté et cours Félix-Faure, jusqu’au 3{N}janvier 2027{N}: de 11{N}h à 21{N}h du dimanche au jeudi, jusqu’à 22{N}h le vendredi et le samedi. Horaires exceptionnels le 24{N}décembre (20{N}h) et le 31{N}décembre (22{N}h). La patinoire coûte 5{N}€, gratuite pour les 4-10{N}ans le matin de 10{N}h à 13{N}h.</li>'
 f'<li><strong>À vérifier{N}: les bateaux pour les <a href="{C}iles-de-lerins/">îles de Lérins</a></strong>. En hiver, Riviera Lines ne navigue pas le dimanche (du 1er{N}novembre au 1er{N}avril){N}; pour les jours fériés, renseignez-vous la veille au quai Saint-Pierre.</li>'
 f'<li><strong>Bon plan{N}: le dimanche 3{N}janvier 2027</strong>, le musée des Explorations du Monde, au sommet du <a href="{C}le-suquet/">Suquet</a>, est gratuit (premier dimanche du mois, de novembre à mars). Il est fermé le lundi.</li></ul>'
 f'\n<h2>À Monaco</h2><ul>'
 f'<li><strong>Ouvert le 1er{N}janvier, fermé le 25{N}décembre{N}: le <a href="{C}musee-oceanographique/">Musée océanographique</a></strong>, ouvert tous les autres jours de l’année (sauf le week-end du Grand Prix). C’est aussi le cas de la Collection de voitures du Prince, sur le <a href="{C}port-hercule/">port Hercule</a>.</li>'
 f'<li><strong>Ouvert{N}: le village de Noël «{N}La Forêt enchantée{N}»</strong>, quai Albert-Ier, jusqu’au 3{N}janvier 2027, de 11{N}h à 22{N}h{N}30 (23{N}h le vendredi et le samedi){N}; le 24{N}décembre jusqu’à 19{N}h{N}30 et le 31{N}décembre jusqu’à 2{N}h{N}30.</li></ul>'
 f'\n<h2>Autour{N}: Antibes, Saint-Paul, Cap-Ferrat</h2><ul>'
 f'<li><strong>Fermés le 25{N}décembre et le 1er{N}janvier{N}: le <a href="{C}musee-picasso-antibes/">musée Picasso d’Antibes</a> et le <a href="{C}fort-carre/">Fort Carré</a></strong> (fermés aussi le lundi). Le <a href="{C}vieil-antibes/">Vieil Antibes</a> et ses remparts se visitent librement.</li>'
 f'<li><strong>La Fondation Maeght</strong>, à <a href="{C}saint-paul-de-vence/">Saint-Paul-de-Vence</a>{N}: l’office de tourisme l’annonce ouverte tous les jours de l’année, de 10{N}h à 18{N}h.</li>'
 f'<li><strong>La <a href="{C}villa-ephrussi-de-rothschild/">villa Ephrussi de Rothschild</a></strong>{N}: horaires d’hiver jusqu’au 31{N}janvier, de 10{N}h à 18{N}h le week-end et pendant les vacances scolaires. Son site ne précise pas l’ouverture du 25{N}décembre et du 1er{N}janvier{N}: appelez avant d’y aller.</li></ul>'
 f'\n<h2>Nos conseils pour ces deux jours</h2><p>Le matin du 25{N}décembre ou du 1er{N}janvier, une balade au soleil sur le bord de mer est souvent la meilleure option{N}: la promenade des Anglais, la <a href="{C}la-croisette/">Croisette</a> ou le sentier du littoral. L’après-midi, rejoignez un village de Noël. Pour le 1er{N}janvier, Monaco est le choix le plus sûr, avec l’aquarium ouvert. La veille au soir, voir nos <a href="../reveillon-cote-d-azur/">idées de réveillon sur la Côte d’Azur</a>{N}; s’il pleut, voir <a href="../que-faire-a-nice-quand-il-pleut/">que faire à Nice quand il pleut</a>.</p>'
 f'<p class="maj">Horaires relevés le 6{N}décembre 2026 sur les sites officiels (Côte d’Azur France, offices de tourisme de Nice et de Cannes, Musée océanographique, villa Ephrussi) et sur nos pages de chaque lieu{N}; les horaires des jours fériés peuvent changer, vérifiez avant de partir.</p>')
    C='../../french-riviera/'
    return (
 '<p>Christmas Day 2026 and New Year’s Day 2027 both fall on a Friday. On the French Riviera, the major museums in Nice and Antibes close on both days, but the Christmas villages, Monaco’s aquarium (on 1 January) and the seafront walks remain open. Here is what is open and what is not, town by town.</p>'
 '\n<h2>In Nice</h2><ul>'
 f'<li><strong>Open: the Christmas village</strong> in the Jardin Albert-Ier and Place Masséna, daily until 3 January 2027, free entry. On 31 December it closes at 7 pm. See our <a href="{C}christmas-french-riviera/">Christmas on the French Riviera guide</a>.</li>'
 f'<li><strong>Open: outdoor walks</strong>, free: the <a href="{C}promenade-des-anglais/">Promenade des Anglais</a>, <a href="{C}vieux-nice/">Old Nice</a> and <a href="{C}colline-du-chateau/">Castle Hill</a> (the park closes around 6 pm in winter).</li>'
 f'<li><strong>Closed on 25 December and 1 January: the <a href="{C}musee-chagall/">Chagall Museum</a> and the <a href="{C}musee-matisse/">Matisse Museum</a></strong>. Both are also closed on Tuesdays: to see them over the holidays, aim for Saturday 26 or Sunday 27 December.</li></ul>'
 '\n<h2>In Cannes</h2><ul>'
 '<li><strong>Open: the Christmas village and its ice rink</strong>, Allées de la Liberté and Cours Félix-Faure, until 3 January 2027: 11 am to 9 pm Sunday to Thursday, until 10 pm on Friday and Saturday. Special hours on 24 December (8 pm) and 31 December (10 pm). The ice rink costs €5, free for 4–10-year-olds in the morning from 10 am to 1 pm.</li>'
 f'<li><strong>To check: boats to the <a href="{C}lerins-islands/">Lérins Islands</a></strong>. In winter, Riviera Lines does not sail on Sundays (1 November to 1 April); for public holidays, ask the day before at Quai Saint-Pierre.</li>'
 f'<li><strong>Tip: on Sunday 3 January 2027</strong>, the Musée des Explorations du Monde at the top of <a href="{C}le-suquet/">Le Suquet</a> is free (first Sunday of the month, November to March). It is closed on Mondays.</li></ul>'
 '\n<h2>In Monaco</h2><ul>'
 f'<li><strong>Open on 1 January, closed on 25 December: the <a href="{C}musee-oceanographique/">Oceanographic Museum</a></strong>, open every other day of the year (except Grand Prix weekend). The same goes for the Prince’s Car Collection on <a href="{C}port-hercule/">Port Hercule</a>.</li>'
 '<li><strong>Open: the “Enchanted Forest” Christmas village</strong> on Quai Albert-Ier, until 3 January 2027, 11 am to 10.30 pm (11 pm on Friday and Saturday); until 7.30 pm on 24 December and until 2.30 am on 31 December.</li></ul>'
 '\n<h2>Nearby: Antibes, Saint-Paul, Cap-Ferrat</h2><ul>'
 f'<li><strong>Closed on 25 December and 1 January: the <a href="{C}musee-picasso-antibes/">Picasso Museum in Antibes</a> and <a href="{C}fort-carre/">Fort Carré</a></strong> (also closed on Mondays). <a href="{C}vieil-antibes/">Old Antibes</a> and its ramparts are free to explore.</li>'
 f'<li><strong>The Fondation Maeght</strong> in <a href="{C}saint-paul-de-vence/">Saint-Paul-de-Vence</a>: the tourist office lists it as open every day of the year, 10 am to 6 pm.</li>'
 f'<li><strong><a href="{C}villa-ephrussi-de-rothschild/">Villa Ephrussi de Rothschild</a></strong>: winter hours until 31 January, 10 am to 6 pm at weekends and during school holidays. Its website does not say whether it opens on 25 December and 1 January: call before you go.</li></ul>'
 '\n<h2>Our tips for these two days</h2><p>On the morning of 25 December or 1 January, a sunny walk along the seafront is often the best option: the Promenade des Anglais, <a href="' + C + 'la-croisette/">La Croisette</a> or a coastal path. In the afternoon, head to a Christmas village. On 1 January, Monaco is the safest choice, with the aquarium open. For the night before, see our <a href="../new-years-eve-french-riviera/">New Year’s Eve ideas on the French Riviera</a>; if it rains, see <a href="../nice-rainy-day/">things to do in Nice when it rains</a>.</p>'
 '<p class="maj">Opening hours checked on 6 December 2026 on official websites (Côte d’Azur France, Nice and Cannes tourist offices, Oceanographic Museum, Villa Ephrussi) and on our page for each place; public-holiday hours may change, check before you go.</p>')
P=dict(photo='noel-riviera', og='noel-riviera', date='2026-12-06',
 acts=[({'fr':'cote-d-azur/nice','en':'french-riviera/nice'},0),({'fr':'cote-d-azur/noel-cote-d-azur','en':'french-riviera/christmas-french-riviera'},0),({'fr':'cote-d-azur/cannes','en':'french-riviera/cannes'},0)],
 fr=dict(path='idees/cote-d-azur-25-decembre-1er-janvier', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='Côte d’Azur le 25 décembre et le 1er janvier',
  title='Nice, Cannes, Monaco le 25 décembre et le 1er janvier',
  desc='Villages de Noël ouverts jusqu’au 3 janvier, aquarium de Monaco ouvert le 1er janvier, musées Chagall, Matisse et Picasso fermés : le point pour les fêtes.',
  h1='Nice, Cannes et Monaco le 25 décembre et le 1er janvier : ce qui est ouvert',
  lead='Villages de Noël, aquarium de Monaco, musées fermés : ce qui ouvre le jour de Noël et le Jour de l’An sur la Côte d’Azur, ville par ville.',
  body=body('fr'), book_lead='Quelques idées à réserver pendant les fêtes.',
  faq=[('Qu’est-ce qui est ouvert à Nice le 25 décembre'+N+'?','Le village de Noël (jardin Albert-Ier et place Masséna, accès libre, jusqu’au 3 janvier 2027) et les balades en plein air : promenade des Anglais, Vieux-Nice, colline du Château. Les musées Chagall et Matisse sont fermés.'),
       ('Le musée Chagall est-il ouvert le 1er janvier'+N+'?','Non : le musée Chagall est fermé le 1er janvier, le 1er mai et le 25 décembre, ainsi que tous les mardis. Le musée Matisse aussi.'),
       ('Le Musée océanographique de Monaco est-il ouvert le 1er janvier'+N+'?','Oui : il est ouvert tous les jours sauf le 25 décembre et le week-end du Grand Prix.'),
       ('Jusqu’à quand dure le village de Noël de Cannes'+N+'?','Jusqu’au 3 janvier 2027, de 11 h à 21 h du dimanche au jeudi et jusqu’à 22 h le vendredi et le samedi, avec des horaires exceptionnels les 24 et 31 décembre.')],
  cards_t='Nos guides pour les fêtes', cards=[dict(href='cote-d-azur/noel-cote-d-azur/',photo='noel-riviera',name='Noël sur la Côte d’Azur',txt='Marchés et villages de Noël.'),dict(href='idees/reveillon-cote-d-azur/',photo='nice',name='Réveillon sur la Côte d’Azur',txt='Feux d’artifice et soirées.'),dict(href='idees/que-faire-a-monaco-quand-il-pleut/',photo='musee-oceanographique',name='Monaco quand il pleut',txt='Casino, aquarium, voitures.')]),
 en=dict(path='ideas/french-riviera-christmas-day-new-years-day', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Riviera on 25 December and 1 January',
  title='Nice, Cannes, Monaco: Open on Christmas and New Year’s Day',
  desc='Christmas villages open until 3 January, Monaco’s aquarium open on 1 January, Chagall, Matisse and Picasso museums closed: what to know for the holidays.',
  h1='Nice, Cannes and Monaco on Christmas Day and New Year’s Day: what is open',
  lead='Christmas villages, Monaco’s aquarium, closed museums: what opens on Christmas Day and New Year’s Day on the French Riviera, town by town.',
  body=body('en'), book_lead='A few ideas to book over the holidays.',
  faq=[('What is open in Nice on Christmas Day?','The Christmas village (Jardin Albert-Ier and Place Masséna, free, until 3 January 2027) and outdoor walks: Promenade des Anglais, Old Nice, Castle Hill. The Chagall and Matisse museums are closed.'),
       ('Is the Chagall Museum open on New Year’s Day?','No: the Chagall Museum is closed on 1 January, 1 May and 25 December, and every Tuesday. So is the Matisse Museum.'),
       ('Is the Oceanographic Museum in Monaco open on 1 January?','Yes: it is open every day except 25 December and Grand Prix weekend.'),
       ('How long does the Cannes Christmas village run?','Until 3 January 2027, 11 am to 9 pm Sunday to Thursday and until 10 pm on Friday and Saturday, with special hours on 24 and 31 December.')],
  cards_t='Our holiday guides', cards=[dict(href='french-riviera/christmas-french-riviera/',photo='noel-riviera',name='Christmas on the Riviera',txt='Markets and Christmas villages.'),dict(href='ideas/new-years-eve-french-riviera/',photo='nice',name='New Year’s Eve on the Riviera',txt='Fireworks and parties.'),dict(href='ideas/monaco-rainy-day/',photo='musee-oceanographique',name='Monaco on a rainy day',txt='Casino, aquarium, cars.')]))
for l in ('fr','en'):
    assert len(P[l]['title'])<=58,(l,len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,len(P[l]['desc']))
for l in ('fr','en'): print(build(P,l))
