# « Strasbourg et Colmar le 25 décembre : ce qui est ouvert » FR+EN (10/12/2026, passage de 1 h 47) — objectif « sur place » + saison Noël.
# Sources relevées le 10/12/2026 :
#  - strasbourg.eu/web/noel + noel.strasbourg.eu/en : marché « Du 27 novembre au 24 décembre 2026 », 11 h 30-21 h ;
#    jds.fr (màj 12/11/2026) : 24/12 de 11 h 30 à 18 h ; thewomtravel (15/11/2026) : « Aucun chalet ne restera ouvert le 25 décembre ».
#  - strasbourg.eu « Grand sapin et illuminations » : illuminé du 27/11 au 3/01/2027, avec musique 16 h-21 h, sans musique 22 h-minuit.
#  - Musées de la Ville de Strasbourg (repris de la page pluie, relevé 6/12 sur musees.strasbourg.eu) : 24 et 31/12 10-13 h et 14-16 h (Musée historique fermé le 31), fermés 25/12 et 1/01.
#  - Office de tourisme de Colmar, document « Noël 2026 » (NOEL26P) : marchés du 23/11 au 29/12/2026 ; lun.-jeu. 11-19 h, ven.-dim. 10-20 h ; 24/12 11-17 h ; 25/12 10-20 h ; 26/12 10-20 h ;
#    marché gourmand, grande roue et place Rapp jusqu'au 3/01/2027, 11-22 h, le 31/12 11-17 h ; parking-relais + navette seulement les week-ends jusqu'au 20/12.
#  - musee-unterlinden.com (infos pratiques + tarifs màj 17/11/2026) : mer.-lun. 9-18 h, 24 et 31/12 9-16 h, fermé mardi, 1/01, 25/12 ; 14 €.
#  - Musée du Jouet (museumspass.com + fiche OT Colmar) : décembre tous les jours 10-18 h, fermé 1/01 et 25/12.
import sys; sys.path.insert(0,'/tmp/g')
from winter_gen import build, FR, EN
N=' '
def body(l):
    if l=='fr':
        S='../../alsace/'
        return (
 f'<p>À Noël, l’Alsace ne vit pas au même rythme partout. À <a href="{S}strasbourg/">Strasbourg</a>, le marché de Noël se termine le <strong>jeudi 24{N}décembre à 18{N}h</strong> et aucun chalet n’ouvre le 25. À <a href="{S}colmar/">Colmar</a>, au contraire, les marchés de la vieille ville restent ouverts <strong>le jour de Noël, de 10{N}h à 20{N}h</strong>, et jusqu’au 29{N}décembre. Voici ce qui est ouvert, jour par jour, du 24{N}décembre au 1er{N}janvier.</p>'
 f'\n<h2>Le tableau des fêtes</h2>'
 f'<table class="tbl"><thead><tr><th>Lieu</th><th>24{N}déc.</th><th>25{N}déc.</th><th>31{N}déc.</th><th>1er{N}janv.</th></tr></thead><tbody>'
 f'<tr><td>Marché de Noël de Strasbourg</td><td>11{N}h{N}30-18{N}h (dernier jour)</td><td>fermé</td><td>terminé</td><td>terminé</td></tr>'
 f'<tr><td>Musées de la Ville de Strasbourg</td><td>10-13{N}h et 14-16{N}h</td><td>fermés</td><td>10-13{N}h et 14-16{N}h</td><td>fermés</td></tr>'
 f'<tr><td>Marchés de la vieille ville de Colmar</td><td>11{N}h-17{N}h</td><td>10{N}h-20{N}h</td><td>terminés (fin le 29)</td><td>terminés</td></tr>'
 f'<tr><td>Marché gourmand et grande roue de Colmar</td><td>11{N}h-22{N}h</td><td>11{N}h-22{N}h</td><td>11{N}h-17{N}h</td><td>voir plus bas</td></tr>'
 f'<tr><td>Musée Unterlinden (Colmar)</td><td>9{N}h-16{N}h</td><td>fermé</td><td>9{N}h-16{N}h</td><td>fermé</td></tr></tbody></table>'
 f'\n<h2>Le 24 décembre</h2><ul>'
 f'<li><strong>Strasbourg</strong>{N}: dernier jour du Christkindelsmärik, de 11{N}h{N}30 à 18{N}h. Les musées de la Ville ouvrent de 10{N}h à 13{N}h et de 14{N}h à 16{N}h.</li>'
 f'<li><strong>Colmar</strong>{N}: les marchés de la vieille ville ferment plus tôt, à 17{N}h (ouverture à 11{N}h){N}; le marché gourmand et la grande roue restent ouverts jusqu’à 22{N}h. Le musée Unterlinden ouvre de 9{N}h à 16{N}h.</li></ul>'
 f'\n<h2>Le 25 décembre, jour de Noël</h2><ul>'
 f'<li><strong>Strasbourg</strong>{N}: aucun chalet n’est ouvert et les musées de la Ville sont fermés. Le grand sapin de la place Kléber reste illuminé, avec musique de 16{N}h à 21{N}h, puis sans musique de 22{N}h à minuit.</li>'
 f'<li><strong>Colmar</strong>{N}: les marchés de la vieille ville ouvrent de 10{N}h à 20{N}h, et le marché gourmand avec la grande roue de 11{N}h à 22{N}h. Le musée Unterlinden et le musée du Jouet sont fermés.</li>'
 f'<li><strong>Notre conseil</strong>{N}: si vous êtes à Strasbourg le 25, passez la journée à Colmar, à une demi-heure de train (voir <a href="../strasbourg-colmar-train/">le train de Strasbourg à Colmar</a>). Les trains circulent moins un jour férié{N}: vérifiez les horaires du jour sur SNCF Connect.</li></ul>'
 f'\n<h2>Du 26 au 30 décembre</h2><ul>'
 f'<li><strong>Colmar</strong>{N}: les marchés de la vieille ville ouvrent le samedi 26 et le dimanche 27 de 10{N}h à 20{N}h, puis le lundi 28 et le mardi 29 décembre de 11{N}h à 19{N}h, leur dernier jour. Le parking-relais et sa navette gratuite ne fonctionnent plus après le 20{N}décembre{N}: venez en train si vous le pouvez.</li>'
 f'<li><strong>Strasbourg</strong>{N}: le marché est terminé, mais les musées de la Ville rouvrent à leurs horaires habituels (fermés le lundi, ou le mardi pour le palais Rohan) et le grand sapin brille jusqu’au 3{N}janvier. Voir <a href="../que-faire-a-strasbourg-quand-il-pleut/">que faire à Strasbourg quand il pleut</a> pour les horaires et les prix.</li></ul>'
 f'\n<h2>Le 31 décembre et le 1er janvier</h2><ul>'
 f'<li><strong>Le 31</strong>{N}: à Strasbourg, les musées ouvrent de 10{N}h à 13{N}h et de 14{N}h à 16{N}h (le Musée historique est fermé){N}; à Colmar, le musée Unterlinden ouvre de 9{N}h à 16{N}h et le marché gourmand de 11{N}h à 17{N}h.</li>'
 f'<li><strong>Le 1er janvier</strong>{N}: les musées de la Ville de Strasbourg, le musée Unterlinden et le musée du Jouet sont fermés. Le marché gourmand et la grande roue de Colmar restent installés jusqu’au 3{N}janvier 2027, mais le programme ne donne pas d’horaires pour le 1er{N}janvier{N}: renseignez-vous sur place.</li></ul>'
 f'\n<h2>Pour la soirée du réveillon</h2><p>Voir nos idées pour <a href="../reveillon-nouvel-an/">le réveillon du Nouvel An en France</a>, et le calendrier complet des <a href="../marches-de-noel-alsace/">marchés de Noël d’Alsace</a>, avec les <a href="../marches-de-noel-colmar-horaires/">horaires des marchés de Colmar</a>.</p>'
 f'<p class="maj">Horaires relevés le 10{N}décembre 2026 (Ville de Strasbourg, programme de Noël 2026 de l’office de tourisme de Colmar, musée Unterlinden{N}; horaires des musées de Strasbourg relevés le 6{N}décembre){N}; ils peuvent changer, vérifiez avant de partir.</p>')
    S='../../alsace/'
    return (
 f'<p>At Christmas, Alsace does not keep the same hours everywhere. In <a href="{S}strasbourg/">Strasbourg</a>, the Christmas market ends on <strong>Thursday 24 December at 6pm</strong> and no stall opens on the 25th. In <a href="{S}colmar/">Colmar</a>, by contrast, the old-town markets stay open <strong>on Christmas Day, from 10am to 8pm</strong>, and until 29 December. Here is what is open, day by day, from 24 December to 1 January.</p>'
 '\n<h2>The holiday table</h2>'
 '<table class="tbl"><thead><tr><th>Place</th><th>24 Dec</th><th>25 Dec</th><th>31 Dec</th><th>1 Jan</th></tr></thead><tbody>'
 '<tr><td>Strasbourg Christmas market</td><td>11.30am-6pm (last day)</td><td>closed</td><td>over</td><td>over</td></tr>'
 '<tr><td>Strasbourg city museums</td><td>10am-1pm and 2-4pm</td><td>closed</td><td>10am-1pm and 2-4pm</td><td>closed</td></tr>'
 '<tr><td>Colmar old-town markets</td><td>11am-5pm</td><td>10am-8pm</td><td>over (end on the 29th)</td><td>over</td></tr>'
 '<tr><td>Colmar food market and big wheel</td><td>11am-10pm</td><td>11am-10pm</td><td>11am-5pm</td><td>see below</td></tr>'
 '<tr><td>Unterlinden Museum (Colmar)</td><td>9am-4pm</td><td>closed</td><td>9am-4pm</td><td>closed</td></tr></tbody></table>'
 '\n<h2>24 December</h2><ul>'
 '<li><strong>Strasbourg</strong>: last day of the Christkindelsmärik, from 11.30am to 6pm. The city museums open from 10am to 1pm and from 2 to 4pm.</li>'
 '<li><strong>Colmar</strong>: the old-town markets close earlier, at 5pm (opening at 11am); the food market and the big wheel stay open until 10pm. The Unterlinden Museum opens from 9am to 4pm.</li></ul>'
 '\n<h2>25 December, Christmas Day</h2><ul>'
 '<li><strong>Strasbourg</strong>: no stall is open and the city museums are closed. The big Christmas tree on Place Kléber stays lit, with music from 4pm to 9pm, then without music from 10pm to midnight.</li>'
 '<li><strong>Colmar</strong>: the old-town markets open from 10am to 8pm, and the food market with the big wheel from 11am to 10pm. The Unterlinden Museum and the Toy Museum are closed.</li>'
 '<li><strong>Our tip</strong>: if you are in Strasbourg on the 25th, spend the day in Colmar, half an hour away by train (see <a href="../strasbourg-to-colmar-train/">the train from Strasbourg to Colmar</a>). Fewer trains run on a public holiday: check the day’s times on SNCF Connect.</li></ul>'
 '\n<h2>26 to 30 December</h2><ul>'
 '<li><strong>Colmar</strong>: the old-town markets open on Saturday 26 and Sunday 27 from 10am to 8pm, then on Monday 28 and Tuesday 29 December from 11am to 7pm, their last day. The park-and-ride and its free shuttle no longer run after 20 December: come by train if you can.</li>'
 '<li><strong>Strasbourg</strong>: the market is over, but the city museums reopen at their usual hours (closed on Mondays, or Tuesdays for the Palais Rohan) and the big tree shines until 3 January. See <a href="../strasbourg-rainy-day/">things to do in Strasbourg when it rains</a> for hours and prices.</li></ul>'
 '\n<h2>31 December and 1 January</h2><ul>'
 '<li><strong>On the 31st</strong>: in Strasbourg, the museums open from 10am to 1pm and from 2 to 4pm (the Historical Museum is closed); in Colmar, the Unterlinden Museum opens from 9am to 4pm and the food market from 11am to 5pm.</li>'
 '<li><strong>On 1 January</strong>: the Strasbourg city museums, the Unterlinden Museum and the Toy Museum are closed. Colmar’s food market and big wheel stay until 3 January 2027, but the programme gives no hours for 1 January: ask on the spot.</li></ul>'
 '\n<h2>For New Year’s Eve</h2><p>See our ideas for <a href="../new-years-eve-france/">New Year’s Eve in France</a>, and the full calendar of <a href="../alsace-christmas-markets/">Alsace Christmas markets</a>, with the <a href="../colmar-christmas-market-hours/">Colmar market hours</a>.</p>'
 '<p class="maj">Hours checked on 10 December 2026 (City of Strasbourg, Colmar tourist office Christmas 2026 programme, Unterlinden Museum; Strasbourg museum hours checked on 6 December); they may change, check before you go.</p>')
P=dict(photo='colmar', og='colmar', date='2026-12-10',
 acts=[({'fr':'alsace/strasbourg','en':'alsace/strasbourg'},0),({'fr':'alsace/colmar','en':'alsace/colmar'},0)],
 fr=dict(path='idees/strasbourg-colmar-25-decembre', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='Strasbourg et Colmar le 25 décembre',
  title='Strasbourg et Colmar le 25 décembre : ce qui est ouvert',
  desc='Le 25 décembre 2026, le marché de Strasbourg est fermé, ceux de Colmar ouvrent de 10 h à 20 h. Musées, grand sapin et horaires du 24 décembre au 1er janvier.',
  h1='Strasbourg et Colmar à Noël : ce qui est ouvert du 24 décembre au 1er janvier',
  lead='Le marché de Strasbourg ferme le 24 décembre à 18 h, ceux de Colmar restent ouverts le jour de Noël : les horaires des marchés et des musées, jour par jour.',
  body=body('fr'), book_lead='À réserver pour les fêtes en Alsace.',
  faq=[('Le marché de Noël de Strasbourg est-il ouvert le 25 décembre'+N+'?','Non : en 2026, il se termine le jeudi 24 décembre à 18 h, et aucun chalet n’ouvre le 25 décembre.'),
       ('Le marché de Noël de Colmar est-il ouvert le 25 décembre'+N+'?','Oui : les marchés de la vieille ville ouvrent le 25 décembre 2026 de 10 h à 20 h, et le marché gourmand avec la grande roue de 11 h à 22 h.'),
       ('Jusqu’à quand sont ouverts les marchés de Noël de Colmar'+N+'?','Jusqu’au mardi 29 décembre 2026 pour les marchés de la vieille ville ; le marché gourmand et la grande roue restent jusqu’au 3 janvier 2027.'),
       ('Les musées sont-ils ouverts le 25 décembre à Strasbourg et Colmar'+N+'?','Non : les musées de la Ville de Strasbourg, le musée Unterlinden et le musée du Jouet de Colmar sont fermés le 25 décembre et le 1er janvier.'),
       ('Jusqu’à quand le grand sapin de Strasbourg est-il illuminé'+N+'?','Jusqu’au 3 janvier 2027 : avec musique de 16 h à 21 h, puis sans musique de 22 h à minuit.')],
  cards_t='Nos guides d’Alsace', cards=[dict(href='alsace/strasbourg/',photo='strasbourg',name='Strasbourg',txt='Le plus ancien marché de Noël de France.'),dict(href='idees/marches-de-noel-colmar-horaires/',photo='colmar',name='Horaires des marchés de Colmar',txt='Jour par jour, jusqu’au 29 décembre.'),dict(href='alsace/riquewihr/',photo='riquewihr',name='Riquewihr',txt='Le village du vignoble.')]),
 en=dict(path='ideas/strasbourg-colmar-christmas-day', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Strasbourg and Colmar on Christmas Day',
  title='Strasbourg and Colmar on Christmas Day: What’s Open',
  desc='On 25 December 2026 the Strasbourg market is closed, while Colmar’s open from 10am to 8pm. Museums, the big tree and hours from 24 December to 1 January.',
  h1='Strasbourg and Colmar at Christmas: what is open from 24 December to 1 January',
  lead='The Strasbourg market closes on 24 December at 6pm, while Colmar’s stay open on Christmas Day: market and museum hours, day by day.',
  body=body('en'), book_lead='To book for the holidays in Alsace.',
  faq=[('Is the Strasbourg Christmas market open on 25 December?','No: in 2026 it ends on Thursday 24 December at 6pm, and no stall opens on 25 December.'),
       ('Is the Colmar Christmas market open on 25 December?','Yes: the old-town markets open on 25 December 2026 from 10am to 8pm, and the food market with the big wheel from 11am to 10pm.'),
       ('Until when are the Colmar Christmas markets open?','Until Tuesday 29 December 2026 for the old-town markets; the food market and the big wheel stay until 3 January 2027.'),
       ('Are museums open on 25 December in Strasbourg and Colmar?','No: the Strasbourg city museums, the Unterlinden Museum and the Colmar Toy Museum are closed on 25 December and 1 January.'),
       ('Until when is the big Christmas tree in Strasbourg lit?','Until 3 January 2027: with music from 4pm to 9pm, then without music from 10pm to midnight.')],
  cards_t='Our Alsace guides', cards=[dict(href='alsace/strasbourg/',photo='strasbourg',name='Strasbourg',txt='France’s oldest Christmas market.'),dict(href='ideas/colmar-christmas-market-hours/',photo='colmar',name='Colmar market hours',txt='Day by day, until 29 December.'),dict(href='alsace/riquewihr/',photo='riquewihr',name='Riquewihr',txt='The wine village.')]))
for l in ('fr','en'):
    assert len(P[l]['title'])<=58,(l,len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,len(P[l]['desc']))
for l in ('fr','en'): print(build(P,l))
