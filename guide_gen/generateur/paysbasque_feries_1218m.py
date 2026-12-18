# « Pays basque : ce qui est ouvert le 25 décembre et le 1er janvier » FR+EN (18/12/2026, passage de 7 h 47) — « sur place » / fêtes.
# Sources (relevées le 18/12/2026) :
#  tourisme64.com fiche Aquarium de Biarritz (copie du 17/12/2026) : hors saison 9 h 30-19 h, dernière entrée 18 h, « ouvert toute l'année, jours fériés inclus », « fermé le 25/12 » ; 17 €/12 €/15 €.
#  tourisme64.com fiche Cité de l'Océan : vacances de décembre 10 h-19 h « sauf fermeture le 25 décembre » ; 1er janvier non précisé ; guide-du-paysbasque.com : fermeture du 4 au 29 janvier 2027.
#  tourisme64.com fiche Phare de Biarritz (copie du 17/12/2026) : vacances 14 h-17 h, fermé les 21, 24, 25/12 et le 1/01 ; 5 €, 3 € de 4 à 11 ans.
#  evous.fr (28/11/2026) « Biarritz en lumières » : village de Noël au Jardin public 1/12-3/01, 11 h 30 ; vacances jusqu'à 22 h ; 24/12 et 3/01 fermeture 19 h ; 25/12 et 1/01 ouverture 15 h ; projections 19/12-3/01 18 h 30-22 h.
#  guide-du-paysbasque.com « Noël à Bayonne » : 27/11/2026-3/01/2027, place du Réduit, grande roue de 50 m, gratuit ; horaires non publiés.
#  guide-du-paysbasque.com « Bain de midi » Anglet : 1/01/2027 à midi, accès libre et gratuit.
#  Pages du guide (relevés du 6/12 sur tourisme64) : Musée basque fermé les jours fériés, Bonnat-Helleu fermé 25/12 et 1/01 ; grottes de Sare fermées 24, 25/12 et 1/01 ; train de la Rhune fermé jusqu'au 28/03/2027.
import sys,re; sys.path.insert(0,'/tmp/g')
from winter_gen import build
def nb(s): return re.sub(r'(?<=\d) (?=h\b|€|décembre|janvier|février|mars|m\b|minutes)','\xa0',re.sub(r'(?<=\d h) (?=\d\d\b)','\xa0',s))
N='pays-basque/'; NE='basque-country/'
F=nb('''<p>Au Pays basque, le 25 décembre et le 1er janvier, les musées de Bayonne, les grottes de Sare et le phare de Biarritz ferment. Mais Biarritz reste vivante : le village de Noël ouvre l’après-midi ces deux jours, les façades s’illuminent le soir, et l’Aquarium ouvre le 1er janvier. Et le jour de l’An, on peut se jeter à l’eau à Anglet, à midi pile. Voici ce qui ouvre vraiment.</p>
<h2>Ouvert ou fermé : le tableau des fêtes</h2>
<table class="tbl"><thead><tr><th>Lieu</th><th>25 décembre 2026</th><th>1er janvier 2027</th></tr></thead><tbody>
<tr><td>Village de Noël de Biarritz (Jardin public)</td><td><strong>À partir de 15 h</strong></td><td><strong>À partir de 15 h</strong></td></tr>
<tr><td>Projections sur les façades de Biarritz</td><td><strong>18 h 30-22 h, gratuit</strong></td><td><strong>18 h 30-22 h, gratuit</strong></td></tr>
<tr><td>Aquarium de Biarritz</td><td>Fermé</td><td><strong>9 h 30-19 h</strong></td></tr>
<tr><td>Cité de l’Océan (Biarritz)</td><td>Fermé</td><td>Non publié : appelez</td></tr>
<tr><td>Bain du jour de l’An (Anglet)</td><td>—</td><td><strong>À midi, gratuit</strong></td></tr>
<tr><td>Rocher de la Vierge, Grande Plage, Côte des Basques</td><td><strong>Accès libre</strong></td><td><strong>Accès libre</strong></td></tr>
<tr><td>Phare de Biarritz</td><td>Fermé</td><td>Fermé</td></tr>
<tr><td>Musée basque et musée Bonnat-Helleu (Bayonne)</td><td>Fermé</td><td>Fermé</td></tr>
<tr><td>Grottes de Sare</td><td>Fermé</td><td>Fermé</td></tr>
<tr><td>Petit train de la Rhune</td><td>Fermé (hiver)</td><td>Fermé (hiver)</td></tr>
</tbody></table>
<h2>Biarritz, la ville la plus animée ces deux jours</h2>
<ul><li><strong>Le village de Noël</strong>, au Jardin public, dure du 1er décembre au 3 janvier 2027. Pendant les vacances, il ouvre de 11 h 30 à 22 h ; le 25 décembre et le 1er janvier, il n’ouvre qu’à 15 h. Le 24 décembre, il ferme à 19 h.</li>
<li><strong>Biarritz en lumières</strong> : du 19 décembre au 3 janvier, de 18 h 30 à 22 h, des images sont projetées sur l’office de tourisme, l’Aquarium, l’église Sainte-Eugénie, le Casino, l’Hôtel du Palais, le Bellevue, la villa Larralde et l’hôtel de ville. C’est gratuit, et c’est la meilleure sortie du soir de Noël.</li>
<li><strong>L’Aquarium</strong> est fermé le 25 décembre, mais ouvert le 1er janvier, de 9 h 30 à 19 h (dernière entrée à 18 h). Entrée 17 €, 12 € de 4 à 12 ans.</li>
<li><strong>La Cité de l’Océan</strong> ouvre de 10 h à 19 h pendant les vacances, sauf le 25 décembre. Ses horaires du 1er janvier ne sont pas publiés, et elle ferme ensuite du 4 au 29 janvier 2027.</li>
<li><strong>Le phare</strong> (5 €, 3 € de 4 à 11 ans) ouvre les après-midi des vacances de 14 h à 17 h, mais il est fermé les 21, 24 et 25 décembre et le 1er janvier.</li></ul>
<p>Le reste se fait à pied : le Rocher de la Vierge (passerelle fermée par grosse mer), la Grande Plage et la Côte des Basques sont en accès libre. Plus d’idées sur <a href="../../pays-basque/biarritz/">notre page de Biarritz</a> et, s’il pleut, sur <a href="../que-faire-a-biarritz-quand-il-pleut/">que faire à Biarritz quand il pleut</a>.</p>
<h2>Le 1er janvier : le bain de midi à Anglet</h2>
<p>Le 1er janvier 2027, à midi pile, Anglet organise son bain du jour de l’An, autour d’un grand bûcher dressé sur la plage, avec un DJ. L’accès est libre et gratuit, et l’on vient « en maillot, peignoir et nœud papillon ». L’eau est froide en janvier : n’entrez que là où les organisateurs l’indiquent, et pas seul.</p>
<h2>Bayonne : les fêtes de Noël, musées fermés</h2>
<p>« Noël à Bayonne » dure du 27 novembre 2026 au 3 janvier 2027 : chalets et village gourmand place du Réduit, au bord de l’Adour, grande roue de 50 m, parades d’Olentzero et du Père Noël. Les horaires du 25 décembre et du 1er janvier ne sont pas publiés. Le Musée basque (fermé tous les jours fériés) et le musée Bonnat-Helleu sont fermés ces deux jours. Plus d’idées sur <a href="../../pays-basque/bayonne/">notre page de Bayonne</a>.</p>
<h2>Dans l’arrière-pays</h2>
<p>Les <a href="../../pays-basque/sare/">grottes de Sare</a> ferment les 24 et 25 décembre et le 1er janvier, mais ouvrent les autres après-midi jusqu’au 3 janvier 2027. Le petit train de <a href="../../pays-basque/la-rhune/">la Rhune</a> est fermé tout l’hiver (réouverture le 28 mars 2027). Les villages comme <a href="../../pays-basque/espelette/">Espelette</a> ou <a href="../../pays-basque/ainhoa/">Ainhoa</a> se visitent librement, mais la plupart des boutiques ferment ces deux jours.</p>
<h2>Bien préparer sa journée</h2>
<p>Les jours fériés, les bus Txik Txak roulent moins souvent : vérifiez l’horaire du jour avant de partir, surtout le dernier retour. Vous arrivez en avion ? Voir <a href="../../pays-basque/bayonne/">comment aller de l’aéroport de Biarritz à Bayonne</a>. Vous passez les fêtes à Bordeaux ? Voir <a href="../bordeaux-25-decembre-1er-janvier/">ce qui est ouvert à Bordeaux ces deux jours-là</a>.</p>
<p class="maj">Horaires relevés en décembre 2026 (le 18 décembre pour Biarritz et Anglet) sur les sites de l’office de tourisme Pays basque – Béarn (tourisme64.com), du Guide du Pays basque et de evous.fr ; ils peuvent changer, vérifiez avant de partir.</p>''')
E_='''<p>In the Basque Country, the Bayonne museums, the Sare caves and the Biarritz lighthouse close on 25 December and 1 January. But Biarritz stays lively: the Christmas village opens in the afternoon on both days, the façades light up in the evening, and the Aquarium opens on 1 January. And on New Year’s Day you can plunge into the sea at Anglet, at noon sharp. Here is what really opens.</p>
<h2>Open or closed: the holiday table</h2>
<table class="tbl"><thead><tr><th>Place</th><th>25 December 2026</th><th>1 January 2027</th></tr></thead><tbody>
<tr><td>Biarritz Christmas village (Jardin public)</td><td><strong>From 3 pm</strong></td><td><strong>From 3 pm</strong></td></tr>
<tr><td>Light projections on Biarritz façades</td><td><strong>6.30-10 pm, free</strong></td><td><strong>6.30-10 pm, free</strong></td></tr>
<tr><td>Biarritz Aquarium</td><td>Closed</td><td><strong>9.30 am-7 pm</strong></td></tr>
<tr><td>Cité de l’Océan (Biarritz)</td><td>Closed</td><td>Not published: call</td></tr>
<tr><td>New Year’s Day swim (Anglet)</td><td>—</td><td><strong>Noon, free</strong></td></tr>
<tr><td>Rocher de la Vierge, Grande Plage, Côte des Basques</td><td><strong>Free access</strong></td><td><strong>Free access</strong></td></tr>
<tr><td>Biarritz lighthouse</td><td>Closed</td><td>Closed</td></tr>
<tr><td>Basque Museum and Bonnat-Helleu Museum (Bayonne)</td><td>Closed</td><td>Closed</td></tr>
<tr><td>Sare caves</td><td>Closed</td><td>Closed</td></tr>
<tr><td>La Rhune rack railway</td><td>Closed (winter)</td><td>Closed (winter)</td></tr>
</tbody></table>
<h2>Biarritz, the liveliest town on both days</h2>
<ul><li><strong>The Christmas village</strong>, in the Jardin public, runs from 1 December to 3 January 2027. During the school holidays it opens 11.30 am to 10 pm; on 25 December and 1 January it only opens at 3 pm. On 24 December it closes at 7 pm.</li>
<li><strong>Biarritz en lumières</strong>: from 19 December to 3 January, 6.30 pm to 10 pm, images are projected onto the tourist office, the Aquarium, Sainte-Eugénie church, the Casino, the Hôtel du Palais, the Bellevue, Villa Larralde and the town hall. It is free, and the best Christmas evening outing.</li>
<li><strong>The Aquarium</strong> is closed on 25 December but open on 1 January, 9.30 am to 7 pm (last admission 6 pm). Tickets €17, €12 for ages 4 to 12.</li>
<li><strong>The Cité de l’Océan</strong> opens 10 am to 7 pm during the holidays, except 25 December. Its 1 January hours are not published, and it then closes from 4 to 29 January 2027.</li>
<li><strong>The lighthouse</strong> (€5, €3 for ages 4 to 11) opens holiday afternoons from 2 pm to 5 pm, but is closed on 21, 24 and 25 December and 1 January.</li></ul>
<p>The rest is on foot: the Rocher de la Vierge (footbridge closed in heavy seas), the Grande Plage and the Côte des Basques are freely accessible. More ideas on <a href="../../basque-country/biarritz/">our Biarritz page</a> and, if it rains, in <a href="../biarritz-rainy-day/">what to do in Biarritz on a rainy day</a>.</p>
<h2>1 January: the noon swim in Anglet</h2>
<p>On 1 January 2027, at noon sharp, Anglet holds its New Year’s Day swim, around a big bonfire on the beach, with a DJ. Access is free and open to all, and people come “in swimsuit, bathrobe and bow tie”. The sea is cold in January: only go in where the organisers say, and never alone.</p>
<h2>Bayonne: Christmas festivities, museums closed</h2>
<p>“Noël à Bayonne” runs from 27 November 2026 to 3 January 2027: chalets and a food village on Place du Réduit, by the Adour, a 50 m Ferris wheel, and Olentzero and Father Christmas parades. Hours for 25 December and 1 January are not published. The Basque Museum (closed on all public holidays) and the Bonnat-Helleu Museum are closed on both days. More ideas on <a href="../../basque-country/bayonne/">our Bayonne page</a>.</p>
<h2>Inland</h2>
<p>The <a href="../../basque-country/sare/">Sare caves</a> close on 24 and 25 December and 1 January, but open the other afternoons until 3 January 2027. The <a href="../../basque-country/la-rhune/">La Rhune</a> rack railway is closed all winter (reopening 28 March 2027). Villages such as <a href="../../basque-country/espelette/">Espelette</a> or <a href="../../basque-country/ainhoa/">Ainhoa</a> are free to wander, but most shops close on both days.</p>
<h2>Planning your day</h2>
<p>On public holidays, Txik Txak buses run less often: check the day’s timetable before you set off, especially the last one back. Arriving by plane? See <a href="../../basque-country/bayonne/">how to get from Biarritz airport to Bayonne</a>. Spending the holidays in Bordeaux? See <a href="../bordeaux-christmas-day-new-years-day/">what is open in Bordeaux on the same two days</a>.</p>
<p class="maj">Opening hours checked in December 2026 (on 18 December for Biarritz and Anglet) on the websites of the Pays basque – Béarn tourist office (tourisme64.com), the Guide du Pays basque and evous.fr; they may change, check before you go.</p>'''
P=dict(photo='biarritz', og='biarritz', date='2026-12-18',
 acts=[({'fr':N+'biarritz','en':NE+'biarritz'},0),({'fr':N+'bayonne','en':NE+'bayonne'},0),({'fr':N+'saint-jean-de-luz','en':NE+'saint-jean-de-luz'},0)],
 fr=dict(path='idees/pays-basque-25-decembre-1er-janvier', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='Pays basque le 25 décembre',
  title='Pays basque, 25 décembre et 1er janvier : ce qui ouvre',
  desc='Musées de Bayonne et phare de Biarritz fermés, mais village de Noël de Biarritz dès 15 h, façades illuminées le soir et Aquarium ouvert le 1er janvier.',
  h1='Pays basque : que faire le 25 décembre et le 1er janvier',
  lead='Musées fermés, mais un village de Noël ouvert l’après-midi, des façades illuminées et un bain du jour de l’An : ce qui ouvre vraiment à Biarritz, Bayonne et alentour pendant les deux jours fériés.',
  body=F, book_lead='À réserver pour les fêtes au Pays basque.',
  faq=[('Qu’est-ce qui est ouvert à Biarritz le 25 décembre ?','Le village de Noël du Jardin public, à partir de 15 h, et les projections sur les façades, gratuites, de 18 h 30 à 22 h. L’Aquarium, la Cité de l’Océan et le phare sont fermés. Le Rocher de la Vierge et les plages sont en accès libre.'),
       ('L’Aquarium de Biarritz est-il ouvert le 1er janvier ?','Oui, de 9 h 30 à 19 h (dernière entrée à 18 h). Il est fermé le 25 décembre seulement.'),
       ('Que faire au Pays basque le 1er janvier 2027 ?','Le bain de midi à Anglet (gratuit), l’Aquarium de Biarritz, le village de Noël de Biarritz à partir de 15 h et ses projections le soir, et les balades sur la côte. Musées de Bayonne, grottes de Sare et phare de Biarritz sont fermés.'),
       ('Les musées de Bayonne sont-ils ouverts à Noël ?','Non : le Musée basque et le musée Bonnat-Helleu sont fermés le 25 décembre et le 1er janvier.'),
       ('Jusqu’à quand durent les fêtes de Noël à Biarritz et Bayonne ?','Jusqu’au dimanche 3 janvier 2027 : village de Noël de Biarritz (fermeture à 19 h ce jour-là) et « Noël à Bayonne », avec sa grande roue place du Réduit.')],
  cards_t='Nos guides du Pays basque', cards=[dict(href=N+'biarritz/',photo='biarritz',name='Biarritz',txt='Le Rocher de la Vierge, l’Aquarium, la Grande Plage.'),dict(href=N+'bayonne/',photo='bayonne',name='Bayonne',txt='Le Petit Bayonne, la cathédrale, le chocolat.'),dict(href=N+'saint-jean-de-luz/',photo='saint-jean-de-luz',name='Saint-Jean-de-Luz',txt='La baie abritée et le vieux port.')]),
 en=dict(path='ideas/basque-country-christmas-day-new-years-day', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Basque Country on Christmas Day',
  title='Basque Country on Christmas Day and 1 January: What’s Open',
  desc='Bayonne museums and the Biarritz lighthouse are closed, but the Biarritz Christmas village opens at 3 pm, façades light up and the Aquarium opens on 1 January.',
  h1='Basque Country: what to do on Christmas Day and New Year’s Day',
  lead='Museums are closed, but there is a Christmas village open in the afternoon, lit-up façades and a New Year’s Day swim: what really opens in Biarritz, Bayonne and around on the two public holidays.',
  body=E_, book_lead='To book for the holidays in the Basque Country.',
  faq=[('What is open in Biarritz on Christmas Day?','The Christmas village in the Jardin public, from 3 pm, and the free light projections on the façades, 6.30 pm to 10 pm. The Aquarium, the Cité de l’Océan and the lighthouse are closed. The Rocher de la Vierge and the beaches are freely accessible.'),
       ('Is the Biarritz Aquarium open on 1 January?','Yes, 9.30 am to 7 pm (last admission 6 pm). It is closed on 25 December only.'),
       ('What to do in the Basque Country on 1 January 2027?','The noon swim in Anglet (free), the Biarritz Aquarium, the Biarritz Christmas village from 3 pm and its evening light show, and coastal walks. The Bayonne museums, the Sare caves and the Biarritz lighthouse are closed.'),
       ('Are the Bayonne museums open at Christmas?','No: the Basque Museum and the Bonnat-Helleu Museum are closed on 25 December and 1 January.'),
       ('How long do the Christmas festivities last in Biarritz and Bayonne?','Until Sunday 3 January 2027: the Biarritz Christmas village (closing at 7 pm that day) and “Noël à Bayonne”, with its Ferris wheel on Place du Réduit.')],
  cards_t='Our Basque Country guides', cards=[dict(href=NE+'biarritz/',photo='biarritz',name='Biarritz',txt='Rocher de la Vierge, the Aquarium, the Grande Plage.'),dict(href=NE+'bayonne/',photo='bayonne',name='Bayonne',txt='Petit Bayonne, the cathedral, chocolate.'),dict(href=NE+'saint-jean-de-luz/',photo='saint-jean-de-luz',name='Saint-Jean-de-Luz',txt='The sheltered bay and the old port.')]))
P['fr']['faq']=[(q,nb(a)) for q,a in P['fr']['faq']]
for l in ('fr','en'):
    assert len(P[l]['title'])<=58,(l,len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,len(P[l]['desc']))
for l in ('fr','en'): print(build(P,l))
