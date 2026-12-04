# Page « Où skier à Noël 2026 » FR + EN (04/12/2026)
# Sources : pages du guide déjà vérifiées (altitudes, forfaits, dates) ; reports Saint-Lary (saintlary.com) et Grand Tourmalet (station via bergfex) relevés le 4/12 ;
# Font-Romeu ouverte le 4/12 avec une dizaine de pistes (France 3 Occitanie) ; Isola 2000 ouverture 5/12 (explorenicecotedazur) ; réveillon Isola 31/12 18 h (cotedazurfrance).
import sys; sys.path.insert(0,'/tmp/g')
from winter_gen import build
N=' '
def body(l):
    if l=='fr':
        A='../../alpes/'; Y='../../pyrenees/'
        return (
 f'<p>Les vacances de Noël 2026 vont du samedi 19{N}décembre au lundi 4{N}janvier 2027, pour toutes les zones. Début décembre, la neige manque encore dans les Pyrénées{N}: Saint-Lary et le Grand Tourmalet ont reporté leur ouverture. Pour réserver une semaine de ski à Noël sans croiser les doigts, mieux vaut viser l’altitude, un glacier ou un gros réseau de neige de culture.</p>'
 f'\n<h2>Les stations les plus sûres côté neige</h2><ul>'
 f'<li><a href="{A}val-thorens/"><strong>Val Thorens</strong></a>{N}: à 2{N}300 mètres, c’est la plus haute station d’Europe. Ouverte depuis le 21{N}novembre. Forfait Val Thorens-Orelle{N}: 73,50{N}€ la journée.</li>'
 f'<li><a href="{A}tignes/"><strong>Tignes</strong></a> et <a href="{A}val-d-isere/"><strong>Val d’Isère</strong></a>{N}: le glacier de la Grande Motte assure le début de saison. Ouvertes depuis le 21 et le 28{N}novembre. Forfait 70{N}€ par station, 78{N}€ pour tout le domaine.</li>'
 f'<li><a href="{A}les-2-alpes/"><strong>Les 2 Alpes</strong></a>{N}: un domaine avec glacier, ouvert depuis le 28{N}novembre. Forfait 68{N}€.</li>'
 f'<li><a href="{A}alpe-d-huez/"><strong>L’Alpe d’Huez</strong></a>{N}: pistes jusqu’à 3{N}330 mètres au Pic Blanc, ouverte depuis le 5{N}décembre.</li>'
 f'<li><a href="{A}courchevel/"><strong>Courchevel</strong></a> et <a href="{A}meribel/"><strong>Méribel</strong></a>{N}: le grand domaine des 3{N}Vallées, ouvert depuis les 4 et 5{N}décembre. Forfait 3{N}Vallées{N}: 84,20{N}€.</li></ul>'
 f'\n<h2>Moins cher et plus près de la mer</h2><p>Depuis Nice, <a href="{A}isola-2000/">Isola 2000</a> (pistes jusqu’à 2{N}610 mètres) et <a href="{A}auron/">Auron</a> sont à environ 1{N}h{N}30 de route, avec un forfait à 44{N}€ la journée, parmi les moins chers des grandes stations. Les deux ouvrent le 5{N}décembre. Le 31{N}décembre, Isola 2000 fête le Nouvel An dès 18{N}h, gratuitement, avec une descente aux flambeaux et un feu d’artifice.</p>'
 f'\n<h2>Et les Pyrénées{N}?</h2><p><a href="{Y}cauterets/">Cauterets</a> (cirque du Lys, jusqu’à 2{N}415 mètres, forfait 46{N}€) et <a href="{Y}font-romeu/">Font-Romeu</a> (plus de 500 enneigeurs, forfait 49,50{N}€) sont ouvertes. Font-Romeu a démarré le 4{N}décembre avec une dizaine de pistes. En revanche, <a href="{Y}saint-lary/">Saint-Lary</a> et <a href="{Y}grand-tourmalet/">le Grand Tourmalet</a> attendent la neige{N}: si vous visez ces stations à Noël, prenez une réservation annulable et suivez leurs annonces.</p>'
 f'\n<h2>Nos conseils pour réserver</h2><ul><li>Le samedi 19 et le samedi 26{N}décembre sont les jours de départ les plus chargés{N}: partez tôt ou un autre jour.</li><li>Achetez le forfait en ligne, à l’avance{N}: plusieurs stations le vendent moins cher qu’en caisse.</li><li>Choisissez un hébergement annulable tant que l’enneigement n’est pas sûr, surtout en moyenne montagne.</li></ul>'
 f'<p>Toutes les dates d’ouverture sont dans notre page <a href="../stations-de-ski-ouvertes/">stations de ski ouvertes</a>, et tous les prix dans le <a href="../prix-forfaits-ski-2026-2027/">comparatif des forfaits 2026-2027</a>. Pour le reste des vacances, voir nos <a href="../vacances-de-noel-2026/">idées pour les vacances de Noël</a>.</p>'
 f'<p class="maj">Informations relevées le 4{N}décembre 2026 sur les sites des stations et des offices de tourisme. L’enneigement change vite{N}: vérifiez l’ouverture des pistes avant de partir.</p>')
    A='../../french-alps/'; Y='../../pyrenees/'
    return (
 '<p>The 2026 Christmas school holidays run from Saturday 19 December to Monday 4 January 2027, for all zones. In early December, the Pyrenees are still short of snow: Saint-Lary and the Grand Tourmalet have postponed their opening. To book a Christmas ski week without crossing your fingers, aim for altitude, a glacier or a large snowmaking network.</p>'
 '\n<h2>The most snow-sure resorts</h2><ul>'
 f'<li><a href="{A}val-thorens/"><strong>Val Thorens</strong></a>: at 2,300 metres, it is Europe’s highest resort. Open since 21 November. Val Thorens-Orelle pass: €73.50 a day.</li>'
 f'<li><a href="{A}tignes/"><strong>Tignes</strong></a> and <a href="{A}val-d-isere/"><strong>Val d’Isère</strong></a>: the Grande Motte glacier secures the start of the season. Open since 21 and 28 November. €70 per resort, €78 for the whole area.</li>'
 f'<li><a href="{A}les-2-alpes/"><strong>Les 2 Alpes</strong></a>: a ski area with a glacier, open since 28 November. Pass €68.</li>'
 f'<li><a href="{A}alpe-d-huez/"><strong>Alpe d’Huez</strong></a>: runs up to 3,330 metres at the Pic Blanc, open since 5 December.</li>'
 f'<li><a href="{A}courchevel/"><strong>Courchevel</strong></a> and <a href="{A}meribel/"><strong>Méribel</strong></a>: the huge 3 Valleys area, open since 4 and 5 December. 3 Valleys pass: €84.20.</li></ul>'
 f'\n<h2>Cheaper and closer to the sea</h2><p>From Nice, <a href="{A}isola-2000/">Isola 2000</a> (runs up to 2,610 metres) and <a href="{A}auron/">Auron</a> are about 1 h 30 by road, with a €44 day pass, among the cheapest of the big resorts. Both open on 5 December. On 31 December, Isola 2000 celebrates New Year’s Eve from 6 pm, free, with a torchlight descent and fireworks.</p>'
 f'\n<h2>What about the Pyrenees?</h2><p><a href="{Y}cauterets/">Cauterets</a> (Cirque du Lys, up to 2,415 metres, €46 pass) and <a href="{Y}font-romeu/">Font-Romeu</a> (more than 500 snow cannons, €49.50 pass) are open. Font-Romeu started on 4 December with about ten runs. <a href="{Y}saint-lary/">Saint-Lary</a> and <a href="{Y}grand-tourmalet/">the Grand Tourmalet</a>, however, are waiting for snow: if you are aiming for them at Christmas, book a cancellable stay and follow their announcements.</p>'
 '\n<h2>Booking tips</h2><ul><li>Saturday 19 and Saturday 26 December are the busiest travel days: leave early or pick another day.</li><li>Buy your lift pass online in advance: several resorts sell it for less than at the ticket office.</li><li>Choose cancellable accommodation while the snow is not guaranteed, especially in lower resorts.</li></ul>'
 '<p>All opening dates are on our <a href="../ski-resort-opening-dates/">ski resorts open now</a> page, and all prices in our <a href="../ski-pass-prices-2026-2027/">2026-2027 lift pass comparison</a>. For the rest of the holidays, see our <a href="../christmas-holidays-2026/">Christmas holiday ideas</a>.</p>'
 '<p class="maj">Information checked on 4 December 2026 on the resort and tourist office websites. Snow conditions change fast: check which runs are open before you go.</p>')
P=dict(photo='val-thorens', og='val-thorens', date='2026-12-04',
 acts=[({'fr':'alpes/val-thorens','en':'french-alps/val-thorens'},0),({'fr':'alpes/alpe-d-huez','en':'french-alps/alpe-d-huez'},0),({'fr':'alpes/meribel','en':'french-alps/meribel'},0)],
 fr=dict(path='idees/ou-skier-a-noel-2026', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='Où skier à Noël 2026',
  title='Où skier à Noël 2026 : les stations où la neige est sûre',
  desc='Vacances de Noël 2026 au ski : Val Thorens, Tignes, Les 2 Alpes, Alpe d’Huez pour la neige, Isola 2000 dès 44 €. Pyrénées : Saint-Lary et Tourmalet reportés.',
  h1='Où skier à Noël 2026 : les stations où la neige est la plus sûre',
  lead='Altitude, glaciers et neige de culture : les stations à choisir pour les vacances du 19 décembre au 4 janvier, et celles qui attendent encore la neige.',
  body=body('fr'), book_lead='Quelques activités à réserver en station pendant les fêtes.',
  faq=[('Où est-on sûr d’avoir de la neige à Noël'+N+'?','Dans les stations d’altitude ou avec glacier : Val Thorens (2 300 m), Tignes et Val d’Isère (glacier de la Grande Motte), Les 2 Alpes et l’Alpe d’Huez, toutes ouvertes début décembre 2026.'),
       ('Quelles stations sont fermées pour Noël 2026'+N+'?','Au 4 décembre 2026, Saint-Lary et le Grand Tourmalet ont reporté leur ouverture faute de neige ; aucune nouvelle date n’est encore fixée.'),
       ('Quelle est la station de ski la moins chère pour Noël'+N+'?','Parmi les grandes stations, Isola 2000 et Auron, près de Nice, avec un forfait à 44 € la journée, puis Cauterets (46 €) et Font-Romeu (49,50 €).'),
       ('Quand sont les vacances de Noël 2026'+N+'?','Du samedi 19 décembre 2026 au lundi 4 janvier 2027, jour de la reprise des cours, pour toutes les zones.')],
  cards_t='Nos guides ski', cards=[dict(href='idees/stations-de-ski-ouvertes/',photo='val-thorens',name='Stations ouvertes',txt='Les ouvertures semaine par semaine.'),dict(href='idees/prix-forfaits-ski-2026-2027/',photo='tignes',name='Prix des forfaits',txt='Le comparatif 2026-2027.'),dict(href='idees/vacances-de-noel-2026/',photo='font-romeu',name='Vacances de Noël',txt='Du 19 décembre au 4 janvier.')]),
 en=dict(path='ideas/where-to-ski-christmas-2026', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Where to ski at Christmas 2026',
  title='Where to Ski at Christmas 2026: Snow-Sure Resorts',
  desc='Skiing over Christmas 2026: Val Thorens, Tignes, Les 2 Alpes, Alpe d’Huez for snow, Isola 2000 from €44. Pyrenees: Saint-Lary and Tourmalet delayed.',
  h1='Where to ski at Christmas 2026: the most snow-sure resorts',
  lead='Altitude, glaciers and snowmaking: the resorts to choose for the 19 December to 4 January holidays, and those still waiting for snow.',
  body=body('en'), book_lead='A few activities to book in the resorts over the holidays.',
  faq=[('Where is snow guaranteed at Christmas?','In high-altitude or glacier resorts: Val Thorens (2,300 m), Tignes and Val d’Isère (Grande Motte glacier), Les 2 Alpes and Alpe d’Huez, all open in early December 2026.'),
       ('Which ski resorts are closed for Christmas 2026?','On 4 December 2026, Saint-Lary and the Grand Tourmalet have postponed their opening for lack of snow; no new date has been set yet.'),
       ('What is the cheapest ski resort for Christmas?','Among the big resorts, Isola 2000 and Auron, near Nice, with a €44 day pass, then Cauterets (€46) and Font-Romeu (€49.50).'),
       ('When are the 2026 Christmas holidays in France?','From Saturday 19 December 2026 to Monday 4 January 2027, when school restarts, for all zones.')],
  cards_t='Our ski guides', cards=[dict(href='ideas/ski-resort-opening-dates/',photo='val-thorens',name='Resorts open now',txt='Openings week by week.'),dict(href='ideas/ski-pass-prices-2026-2027/',photo='tignes',name='Lift pass prices',txt='The 2026-2027 comparison.'),dict(href='ideas/christmas-holidays-2026/',photo='font-romeu',name='Christmas holidays',txt='19 December to 4 January.')]))
for l in ('fr','en'):
    assert len(P[l]['title'])<=58,(l,len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,len(P[l]['desc']))
    print(build(P,l))
