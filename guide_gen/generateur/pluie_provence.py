# « Que faire quand il pleut » Avignon, Aix-en-Provence, Marseille FR+EN (06/12/2026, passage de 19 h 47) — objectif « sur place », lot 5.
# Sources relevées le 6/12/2026 :
#  Avignon : fiches Vaucluse Provence Attractivité (provenceguide.com) — Petit Palais (place du Palais, déc. 2026 mar.-ven. 11-18 h, week-end 10-18 h, fermé 25/12 et 1/01, collections gratuites),
#   musée Calvet (65 rue Joseph-Vernet, fermé jusqu'au 7/12 inclus, puis mêmes horaires, gratuit, fermé 25/12), musée Lapidaire (27 rue de la République, 20/11-31/12 mêmes horaires,
#   fermé lundi, 25/12, 1/01, gratuit), Collection Lambert (5 rue Violette, jusqu'au 23/12 mer.-ven. 14-18 h, week-end 11-18 h ; 24/12 14-17 h ; 31/12 jusqu'à 17 h ; 12 €/8 €/5 € étudiants),
#   Halles (place Pie, mar.-dim., mar.-jeu. 6-14 h, ven.-dim. 6-15 h, 23-24/12 et 31/12 6-19 h, 25/12 et 1/01 8-14 h). Palais des Papes : page provence/avignon (relevé nov. 2026).
#  Aix : fiches OT Aix / CRT — Caumont centre d'art (3 rue Joseph-Cabassol, tous les jours 10-18 h, expo Henri Cartier-Bresson 5/11/2026-21/03/2027, 16,50 €/13,50 €/12 € 7-25 ans,
#   gratuit < 7 ans) ; Fondation Vasarely (fondationvasarely.org : tous les jours 10-18 h, fermée 25/12 et 1/01, 15 €/12 €, 8 € 10-15 ans, 5 € 5-9 ans) ; musée Granet (place Saint-Jean-de-Malte,
#   fermé le lundi, gratuit le 1er dimanche hors expos, gratuit < 18 ans et étudiants < 26 ans ; horaires d'hiver non publiés → non écrits) ; atelier de Cézanne fermé pour restauration,
#   réouverture prévue au printemps 2027 (cezanne-en-provence.com). Marché de Noël cours Mirabeau 13/11-31/12, fermé 25/12 : page provence/aix-en-provence.
#  Marseille : fiches Ville de Marseille (marseille-tourisme.com, màj 18-27/11/2026) — Vieille Charité (2 rue de la Charité, MAM + MAAOA gratuits, fermé lundi, 9-18 h),
#   Musée d'Histoire (Centre Bourse, 2 rue Henri-Barbusse, mar.-dim. 9-18 h, collections gratuites, expos 6/9/12 €) ; Mucem (fermé mardi, 25/12 et 1/05, 10-18 h en hiver, 11 €/7,50 €,
#   fort Saint-Jean et jardins gratuits — marseille-tourisme + mucem.org) ; Cosquer Méditerranée (esplanade du J4, ouvert tous les jours y compris fériés, 9 h 30-18 h en semaine,
#   9 h 30-19 h 30 week-ends, fériés et vacances, 18 €/11 € 10-17 ans/6 € 6-9 ans — fiche OT màj 9/06/2026 + grotte-cosquer.com). Notre-Dame de la Garde et foire aux santons : page provence/marseille.
import sys; sys.path.insert(0,'/tmp/g')
from winter_gen import build
N=' '
NOTE_FR='<p class="maj">Horaires et tarifs relevés le 6{N}décembre 2026 sur les sites officiels ({src}){N}; ils peuvent changer, vérifiez avant de partir.</p>'
NOTE_EN='<p class="maj">Opening hours and prices checked on 6 December 2026 on the official websites ({src}); they may change, check before you go.</p>'
# ---------------- AVIGNON
def avi(l):
    A='../../provence/'
    if l=='fr': return (
 f'<p>À Avignon, la pluie n’empêche rien{N}: le palais des Papes se visite à couvert, et les musées de la Ville sont <strong>gratuits</strong>. Seule précaution{N}: ils sont fermés le lundi, et la Collection Lambert ouvre seulement du mercredi au dimanche.</p>'
 f'\n<h2>Les visites à l’abri</h2><ul>'
 f'<li><strong>Le palais des Papes</strong>{N}: les grandes salles, la chapelle et les appartements des papes, avec la tablette HistoPad. Ouvert tous les jours, de 10{N}h à 17{N}h jusqu’au 18{N}décembre, puis de 10{N}h à 18{N}h pendant les vacances de Noël. Voir notre <a href="{A}avignon/">guide d’Avignon</a>.</li>'
 f'<li><strong>Le musée du Petit Palais</strong>, place du Palais, juste à côté{N}: les primitifs italiens et la peinture d’Avignon du Moyen Âge, dont une Vierge de Botticelli. Entrée gratuite.</li>'
 f'<li><strong>Le musée Calvet</strong>, 65 rue Joseph-Vernet{N}: beaux-arts et antiquités dans un hôtel particulier du XVIIIe{N}siècle. Entrée gratuite. Attention, il est fermé jusqu’au 7{N}décembre inclus.</li>'
 f'<li><strong>Le musée Lapidaire</strong>, 27 rue de la République{N}: sculptures grecques, romaines et gauloises dans la chapelle d’un ancien collège des jésuites. Entrée gratuite.</li>'
 f'<li><strong>La Collection Lambert</strong>, 5 rue Violette{N}: l’art contemporain dans deux hôtels particuliers. Du mercredi au vendredi de 14{N}h à 18{N}h, le week-end de 11{N}h à 18{N}h{N}; 12{N}€, 8{N}€ en tarif réduit.</li>'
 f'<li><strong>Les Halles</strong>, place Pie{N}: le marché couvert, ouvert du mardi au dimanche dès 6{N}h, avec son mur végétal en façade. On y déjeune au comptoir.</li></ul>'
 f'\n<h2>Horaires et prix</h2>'
 f'<table class="tbl"><thead><tr><th>Lieu</th><th>Horaires (décembre 2026)</th><th>Prix</th></tr></thead><tbody>'
 f'<tr><td>Petit Palais, Calvet, Lapidaire</td><td>mardi-vendredi 11{N}h-18{N}h, week-end 10{N}h-18{N}h{N}; fermés le lundi, le 25{N}décembre et le 1er{N}janvier</td><td>gratuit</td></tr>'
 f'<tr><td>Collection Lambert</td><td>mercredi-vendredi 14{N}h-18{N}h, week-end 11{N}h-18{N}h{N}; le 24{N}décembre 14{N}h-17{N}h, le 31 jusqu’à 17{N}h</td><td>12{N}€, 8{N}€ réduit, 5{N}€ étudiants</td></tr>'
 f'<tr><td>Les Halles</td><td>mardi-jeudi 6{N}h-14{N}h, vendredi-dimanche 6{N}h-15{N}h{N}; 6{N}h-19{N}h les 23, 24 et 31{N}décembre{N}; 8{N}h-14{N}h le 25{N}décembre et le 1er{N}janvier</td><td>entrée libre</td></tr></tbody></table>'
 f'\n<h2>Une journée de pluie à Avignon</h2><p>Le matin, le palais des Papes (comptez deux heures), puis le Petit Palais, sur la même place. Déjeuner aux Halles (sauf le lundi). L’après-midi, le musée Calvet ou la Collection Lambert, à deux rues l’une de l’autre. Le lundi, quand les musées de la Ville sont fermés, le palais des Papes reste ouvert. Si le ciel se dégage, voir <a href="{A}isle-sur-la-sorgue/">L’Isle-sur-la-Sorgue</a> et <a href="{A}fontaine-de-vaucluse/">Fontaine-de-Vaucluse</a>, à une demi-heure.</p>'
 +NOTE_FR.format(N=N,src='Vaucluse Provence, Ville d’Avignon'))
    return (
 '<p>In Avignon, rain stops nothing: the Palais des Papes is an indoor visit, and the city museums are <strong>free</strong>. Just one thing to watch: they close on Mondays, and the Collection Lambert only opens Wednesday to Sunday.</p>'
 '\n<h2>Indoor visits</h2><ul>'
 f'<li><strong>The Palais des Papes</strong>: the great halls, the chapel and the popes’ apartments, with the HistoPad tablet. Open daily, 10 am to 5 pm until 18 December, then 10 am to 6 pm during the Christmas holidays. See our <a href="{A}avignon/">Avignon guide</a>.</li>'
 '<li><strong>The Petit Palais Museum</strong>, Place du Palais, right next door: Italian primitives and medieval Avignon painting, including a Botticelli Virgin. Free admission.</li>'
 '<li><strong>The Musée Calvet</strong>, 65 Rue Joseph-Vernet: fine arts and antiquities in an 18th-century mansion. Free admission. Note: it is closed until 7 December inclusive.</li>'
 '<li><strong>The Musée Lapidaire</strong>, 27 Rue de la République: Greek, Roman and Gallic sculpture in the chapel of a former Jesuit college. Free admission.</li>'
 '<li><strong>The Collection Lambert</strong>, 5 Rue Violette: contemporary art in two mansions. Wednesday to Friday 2 pm to 6 pm, weekends 11 am to 6 pm; €12, €8 reduced.</li>'
 '<li><strong>Les Halles</strong>, Place Pie: the covered market, open Tuesday to Sunday from 6 am, behind its green plant wall. Have lunch at a counter.</li></ul>'
 '\n<h2>Hours and prices</h2>'
 '<table class="tbl"><thead><tr><th>Place</th><th>Hours (December 2026)</th><th>Price</th></tr></thead><tbody>'
 '<tr><td>Petit Palais, Calvet, Lapidaire</td><td>Tuesday-Friday 11 am-6 pm, weekends 10 am-6 pm; closed Mondays, 25 December and 1 January</td><td>free</td></tr>'
 '<tr><td>Collection Lambert</td><td>Wednesday-Friday 2-6 pm, weekends 11 am-6 pm; 24 December 2-5 pm, 31 December until 5 pm</td><td>€12, €8 reduced, €5 students</td></tr>'
 '<tr><td>Les Halles</td><td>Tuesday-Thursday 6 am-2 pm, Friday-Sunday 6 am-3 pm; 6 am-7 pm on 23, 24 and 31 December; 8 am-2 pm on 25 December and 1 January</td><td>free entry</td></tr></tbody></table>'
 f'\n<h2>A rainy day in Avignon</h2><p>In the morning, the Palais des Papes (allow two hours), then the Petit Palais on the same square. Lunch at Les Halles (except Mondays). In the afternoon, the Musée Calvet or the Collection Lambert, two streets apart. On Mondays, when the city museums are closed, the Palais des Papes stays open. If the sky clears, see <a href="{A}isle-sur-la-sorgue/">L’Isle-sur-la-Sorgue</a> and <a href="{A}fontaine-de-vaucluse/">Fontaine-de-Vaucluse</a>, half an hour away.</p>'
 +NOTE_EN.format(src='Vaucluse Provence, City of Avignon'))
PA=dict(photo='avignon', og='avignon', date='2026-12-06', acts=[({'fr':'provence/avignon','en':'provence/avignon'},0)],
 fr=dict(path='idees/que-faire-a-avignon-quand-il-pleut', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='Avignon quand il pleut',
  title='Que faire à Avignon quand il pleut : musées gratuits',
  desc='Avignon sous la pluie : palais des Papes, musées de la Ville gratuits (Petit Palais, Calvet, Lapidaire, fermés le lundi), Collection Lambert et Halles.',
  h1='Que faire à Avignon quand il pleut',
  lead='Le palais des Papes, trois musées gratuits, la Collection Lambert et les Halles : à Avignon, un jour de pluie se remplit facilement. Voici les horaires de décembre et les jours de fermeture.',
  body=avi('fr'), book_lead='À réserver pour une journée pluvieuse à Avignon.',
  faq=[('Que faire à Avignon quand il pleut'+N+'?','Visiter le palais des Papes, puis les musées de la Ville, gratuits : le Petit Palais, le musée Calvet et le musée Lapidaire. La Collection Lambert présente l’art contemporain, et les Halles de la place Pie sont idéales pour déjeuner à l’abri.'),
       ('Les musées d’Avignon sont-ils gratuits'+N+'?','Oui, les collections permanentes des musées de la Ville (Petit Palais, Calvet, Lapidaire) sont gratuites. Le palais des Papes et la Collection Lambert sont payants.'),
       ('Quels musées sont ouverts le lundi à Avignon'+N+'?','Le palais des Papes, ouvert tous les jours. Les musées de la Ville sont fermés le lundi, et la Collection Lambert le lundi et le mardi.'),
       ('Les Halles d’Avignon sont-elles ouvertes à Noël'+N+'?','Oui, de 8 h à 14 h le 25 décembre et le 1er janvier, et de 6 h à 19 h les 23, 24 et 31 décembre. Elles sont fermées le lundi.')],
  cards_t='Nos guides du Vaucluse', cards=[dict(href='provence/avignon/',photo='avignon',name='Avignon',txt='Le palais des Papes et le pont.'),dict(href='provence/isle-sur-la-sorgue/',photo='isle-sur-la-sorgue',name='L’Isle-sur-la-Sorgue',txt='Antiquaires et roues à aubes.'),dict(href='provence/fontaine-de-vaucluse/',photo='fontaine-de-vaucluse',name='Fontaine-de-Vaucluse',txt='La source de la Sorgue.')]),
 en=dict(path='ideas/avignon-rainy-day', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Avignon on a rainy day',
  title='Things to Do in Avignon When It Rains: Free Museums',
  desc='Avignon in the rain: the Palais des Papes, free city museums (Petit Palais, Calvet, Lapidaire, closed Mondays), the Collection Lambert and Les Halles.',
  h1='Things to do in Avignon when it rains',
  lead='The Palais des Papes, three free museums, the Collection Lambert and Les Halles: in Avignon, a rainy day fills up easily. Here are the December hours and closing days.',
  body=avi('en'), book_lead='To book for a rainy day in Avignon.',
  faq=[('What to do in Avignon when it rains?','Visit the Palais des Papes, then the free city museums: the Petit Palais, the Musée Calvet and the Musée Lapidaire. The Collection Lambert shows contemporary art, and Les Halles on Place Pie is perfect for a sheltered lunch.'),
       ('Are the Avignon museums free?','Yes, the permanent collections of the city museums (Petit Palais, Calvet, Lapidaire) are free. The Palais des Papes and the Collection Lambert charge admission.'),
       ('Which museums are open on Mondays in Avignon?','The Palais des Papes, open daily. The city museums are closed on Mondays, and the Collection Lambert on Mondays and Tuesdays.'),
       ('Is Les Halles in Avignon open at Christmas?','Yes, from 8 am to 2 pm on 25 December and 1 January, and from 6 am to 7 pm on 23, 24 and 31 December. It is closed on Mondays.')],
  cards_t='Our Vaucluse guides', cards=[dict(href='provence/avignon/',photo='avignon',name='Avignon',txt='The Palais des Papes and the bridge.'),dict(href='provence/isle-sur-la-sorgue/',photo='isle-sur-la-sorgue',name='L’Isle-sur-la-Sorgue',txt='Antique dealers and water wheels.'),dict(href='provence/fontaine-de-vaucluse/',photo='fontaine-de-vaucluse',name='Fontaine-de-Vaucluse',txt='The source of the Sorgue.')]))
# ---------------- AIX
def aix(l):
    A='../../provence/'
    if l=='fr': return (
 f'<p>À Aix-en-Provence, un jour de pluie se passe au musée et sous les chalets du marché de Noël. Deux lieux ouvrent tous les jours, de 10{N}h à 18{N}h{N}: le centre d’art Caumont et la Fondation Vasarely. Une mauvaise nouvelle à connaître avant de partir{N}: l’atelier de Cézanne est fermé pour restauration, avec une réouverture prévue au printemps 2027.</p>'
 f'\n<h2>Les visites à l’abri</h2><ul>'
 f'<li><strong>Caumont centre d’art</strong>, 3 rue Joseph-Cabassol, dans le quartier Mazarin{N}: un hôtel particulier du XVIIIe{N}siècle et ses salons. Jusqu’au 21{N}mars 2027, une exposition consacrée au photographe Henri Cartier-Bresson. Tous les jours, 10{N}h-18{N}h.</li>'
 f'<li><strong>La Fondation Vasarely</strong>, au Jas de Bouffan{N}: le bâtiment-œuvre de Victor Vasarely et ses 44 «{N}intégrations{N}» monumentales, un choc visuel pour petits et grands. Tous les jours, 10{N}h-18{N}h, sauf le 25{N}décembre et le 1er{N}janvier.</li>'
 f'<li><strong>Le musée Granet</strong>, place Saint-Jean-de-Malte{N}: peinture et sculpture du XVIe au XXe{N}siècle, avec des toiles de Cézanne. Fermé le lundi. Gratuit pour les moins de 18{N}ans, les étudiants de moins de 26{N}ans et pour tous le premier dimanche du mois (hors expositions).</li>'
 f'<li><strong>La cathédrale Saint-Sauveur</strong>{N}: un baptistère du Ve{N}siècle, un cloître roman et le triptyque du Buisson ardent.</li>'
 f'<li><strong>Le marché de Noël du cours Mirabeau</strong>{N}: jusqu’au 31{N}décembre 2026 (fermé le 25), avec la foire aux santons. Voir notre <a href="{A}aix-en-provence/">guide d’Aix-en-Provence</a>.</li></ul>'
 f'\n<h2>Horaires et prix</h2>'
 f'<table class="tbl"><thead><tr><th>Lieu</th><th>Horaires</th><th>Prix</th></tr></thead><tbody>'
 f'<tr><td>Caumont centre d’art (exposition Cartier-Bresson)</td><td>tous les jours 10{N}h-18{N}h, dernière entrée 30{N}min avant</td><td>16,50{N}€, 13,50{N}€ réduit, 12{N}€ de 7 à 25{N}ans, gratuit avant 7{N}ans</td></tr>'
 f'<tr><td>Fondation Vasarely</td><td>tous les jours 10{N}h-18{N}h{N}; fermée le 25{N}décembre et le 1er{N}janvier</td><td>15{N}€, 12{N}€ réduit, 8{N}€ de 10 à 15{N}ans, 5{N}€ de 5 à 9{N}ans</td></tr>'
 f'<tr><td>Musée Granet</td><td>fermé le lundi</td><td>gratuit le 1er{N}dimanche du mois (collections)</td></tr>'
 f'<tr><td>Atelier de Cézanne</td><td>fermé pour restauration, réouverture prévue au printemps 2027</td><td>—</td></tr></tbody></table>'
 f'\n<h2>Une journée de pluie à Aix</h2><p>Le matin, Caumont et l’exposition Cartier-Bresson, puis un tour au marché de Noël entre deux averses. L’après-midi, la Fondation Vasarely (bus depuis le centre, ou dix minutes en voiture), ou le musée Granet du mardi au dimanche. Marseille est à 40{N}minutes en car{N}: voir <a href="../que-faire-a-marseille-quand-il-pleut/">que faire à Marseille quand il pleut</a>.</p>'
 +NOTE_FR.format(N=N,src='Office de tourisme d’Aix-en-Provence, Fondation Vasarely, Société Paul Cézanne'))
    return (
 '<p>In Aix-en-Provence, a rainy day is spent in museums and among the Christmas market chalets. Two venues open daily, 10 am to 6 pm: the Caumont art centre and the Fondation Vasarely. One piece of bad news to know before you go: Cézanne’s studio is closed for restoration, with reopening planned for spring 2027.</p>'
 '\n<h2>Indoor visits</h2><ul>'
 '<li><strong>Caumont centre d’art</strong>, 3 Rue Joseph-Cabassol, in the Mazarin quarter: an 18th-century mansion and its salons. Until 21 March 2027, an exhibition on the photographer Henri Cartier-Bresson. Daily, 10 am-6 pm.</li>'
 '<li><strong>The Fondation Vasarely</strong>, at Jas de Bouffan: Victor Vasarely’s building-as-artwork and its 44 monumental “integrations”, a visual shock for all ages. Daily, 10 am-6 pm, except 25 December and 1 January.</li>'
 '<li><strong>The Musée Granet</strong>, Place Saint-Jean-de-Malte: painting and sculpture from the 16th to the 20th century, with paintings by Cézanne. Closed on Mondays. Free for under-18s, students under 26, and for everyone on the first Sunday of the month (exhibitions excluded).</li>'
 '<li><strong>Saint-Sauveur Cathedral</strong>: a 5th-century baptistery, a Romanesque cloister and the Burning Bush triptych.</li>'
 f'<li><strong>The Cours Mirabeau Christmas market</strong>: until 31 December 2026 (closed on the 25th), with the santons fair. See our <a href="{A}aix-en-provence/">Aix-en-Provence guide</a>.</li></ul>'
 '\n<h2>Hours and prices</h2>'
 '<table class="tbl"><thead><tr><th>Place</th><th>Hours</th><th>Price</th></tr></thead><tbody>'
 '<tr><td>Caumont centre d’art (Cartier-Bresson exhibition)</td><td>daily 10 am-6 pm, last entry 30 min before</td><td>€16.50, €13.50 reduced, €12 ages 7-25, free under 7</td></tr>'
 '<tr><td>Fondation Vasarely</td><td>daily 10 am-6 pm; closed 25 December and 1 January</td><td>€15, €12 reduced, €8 ages 10-15, €5 ages 5-9</td></tr>'
 '<tr><td>Musée Granet</td><td>closed Mondays</td><td>free on the first Sunday of the month (collections)</td></tr>'
 '<tr><td>Cézanne’s studio</td><td>closed for restoration, reopening planned for spring 2027</td><td>—</td></tr></tbody></table>'
 '\n<h2>A rainy day in Aix</h2><p>In the morning, Caumont and the Cartier-Bresson exhibition, then a stroll through the Christmas market between showers. In the afternoon, the Fondation Vasarely (bus from the centre, or ten minutes by car), or the Musée Granet from Tuesday to Sunday. Marseille is 40 minutes away by coach: see <a href="../marseille-rainy-day/">things to do in Marseille when it rains</a>.</p>'
 +NOTE_EN.format(src='Aix-en-Provence tourist office, Fondation Vasarely, Société Paul Cézanne'))
PX=dict(photo='aix-en-provence', og='aix-en-provence', date='2026-12-06', acts=[({'fr':'provence/aix-en-provence','en':'provence/aix-en-provence'},0)],
 fr=dict(path='idees/que-faire-a-aix-en-provence-quand-il-pleut', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='Aix-en-Provence quand il pleut',
  title='Que faire à Aix-en-Provence quand il pleut : musées',
  desc='Aix sous la pluie : Caumont (Cartier-Bresson jusqu’au 21 mars 2027), Fondation Vasarely, musée Granet, marché de Noël. L’atelier de Cézanne est fermé.',
  h1='Que faire à Aix-en-Provence quand il pleut',
  lead='Caumont et l’exposition Cartier-Bresson, la Fondation Vasarely, le musée Granet et le marché de Noël : voici où aller à Aix un jour de pluie, avec les horaires et les fermetures de l’hiver.',
  body=aix('fr'), book_lead='À réserver pour une journée pluvieuse à Aix-en-Provence.',
  faq=[('Que faire à Aix-en-Provence quand il pleut'+N+'?','Voir l’exposition Henri Cartier-Bresson au centre d’art Caumont (jusqu’au 21 mars 2027), la Fondation Vasarely et le musée Granet, puis la cathédrale Saint-Sauveur. Jusqu’au 31 décembre, le marché de Noël du cours Mirabeau complète la journée.'),
       ('L’atelier de Cézanne est-il ouvert'+N+'?','Non, l’atelier des Lauves est fermé pour des travaux de restauration. Sa réouverture est prévue au printemps 2027. Les tableaux de Cézanne se voient au musée Granet.'),
       ('Quels musées d’Aix sont ouverts le lundi'+N+'?','Le centre d’art Caumont et la Fondation Vasarely, ouverts tous les jours de 10 h à 18 h. Le musée Granet est fermé le lundi.'),
       ('Combien coûte la Fondation Vasarely'+N+'?','15 € en plein tarif, 12 € en tarif réduit, 8 € de 10 à 15 ans et 5 € de 5 à 9 ans. Elle est fermée le 25 décembre et le 1er janvier.')],
  cards_t='Nos guides de Provence', cards=[dict(href='provence/aix-en-provence/',photo='aix-en-provence',name='Aix-en-Provence',txt='Le cours Mirabeau et la ville de Cézanne.'),dict(href='provence/marseille/',photo='marseille',name='Marseille',txt='Le Vieux-Port, à 40 minutes.'),dict(href='provence/baux-de-provence/',photo='baux-de-provence',name='Les Baux-de-Provence',txt='Le village perché des Alpilles.')]),
 en=dict(path='ideas/aix-en-provence-rainy-day', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Aix-en-Provence on a rainy day',
  title='Things to Do in Aix-en-Provence When It Rains',
  desc='Aix in the rain: Caumont (Cartier-Bresson until 21 March 2027), the Fondation Vasarely, the Musée Granet, the Christmas market. Cézanne’s studio is closed.',
  h1='Things to do in Aix-en-Provence when it rains',
  lead='Caumont and the Cartier-Bresson exhibition, the Fondation Vasarely, the Musée Granet and the Christmas market: here is where to go in Aix on a rainy day, with winter hours and closures.',
  body=aix('en'), book_lead='To book for a rainy day in Aix-en-Provence.',
  faq=[('What to do in Aix-en-Provence when it rains?','See the Henri Cartier-Bresson exhibition at the Caumont art centre (until 21 March 2027), the Fondation Vasarely and the Musée Granet, then Saint-Sauveur Cathedral. Until 31 December, the Cours Mirabeau Christmas market rounds off the day.'),
       ('Is Cézanne’s studio open?','No, the Atelier des Lauves is closed for restoration work. Reopening is planned for spring 2027. Cézanne’s paintings can be seen at the Musée Granet.'),
       ('Which Aix museums are open on Mondays?','The Caumont art centre and the Fondation Vasarely, open daily from 10 am to 6 pm. The Musée Granet is closed on Mondays.'),
       ('How much is the Fondation Vasarely?','€15 full price, €12 reduced, €8 for ages 10-15 and €5 for ages 5-9. It is closed on 25 December and 1 January.')],
  cards_t='Our Provence guides', cards=[dict(href='provence/aix-en-provence/',photo='aix-en-provence',name='Aix-en-Provence',txt='The Cours Mirabeau and Cézanne’s town.'),dict(href='provence/marseille/',photo='marseille',name='Marseille',txt='The Old Port, 40 minutes away.'),dict(href='provence/baux-de-provence/',photo='baux-de-provence',name='Les Baux-de-Provence',txt='The hilltop village of the Alpilles.')]))
# ---------------- MARSEILLE
def mrs(l):
    A='../../provence/'
    if l=='fr': return (
 f'<p>Il pleut rarement à Marseille, mais quand c’est le cas, la ville a de quoi faire à l’abri, et souvent gratuitement{N}: les collections permanentes des musées de la Ville sont gratuites. Retenez deux jours de fermeture{N}: le lundi pour les musées de la Ville, le mardi pour le Mucem. Cosquer Méditerranée, lui, ouvre tous les jours, jours fériés compris.</p>'
 f'\n<h2>Les visites à l’abri</h2><ul>'
 f'<li><strong>Cosquer Méditerranée</strong>, esplanade du J4{N}: la réplique de la grotte Cosquer, dont les plus anciennes œuvres ont plus de 30{N}000 ans et dont l’entrée est aujourd’hui sous la mer, visitée à bord de petites nacelles. Tous les jours, dès 9{N}h{N}30.</li>'
 f'<li><strong>Le Mucem</strong>, à côté{N}: le musée des civilisations de l’Europe et de la Méditerranée. Billet de 11{N}€ pour les expositions{N}; le fort Saint-Jean et ses jardins, reliés par une passerelle, sont gratuits. Fermé le mardi et le 25{N}décembre.</li>'
 f'<li><strong>La Vieille Charité</strong>, 2 rue de la Charité, dans le Panier{N}: un ancien hospice du XVIIe{N}siècle autour d’une chapelle de Pierre Puget{N}; il abrite le musée d’Archéologie méditerranéenne et le musée d’Arts africains, océaniens et amérindiens, tous deux gratuits.</li>'
 f'<li><strong>Le musée d’Histoire de Marseille</strong>, Centre Bourse (2 rue Henri-Barbusse){N}: 2{N}600 ans d’histoire, avec une vraie épave de bateau antique, au-dessus du port grec. Collections gratuites.</li>'
 f'<li><strong>Notre-Dame de la Garde</strong>{N}: ses mosaïques se visitent à l’abri, gratuitement, tous les jours. Et jusqu’au 3{N}janvier 2027, la foire aux santons sur le Vieux-Port. Voir notre <a href="{A}marseille/">guide de Marseille</a>.</li></ul>'
 f'\n<h2>Horaires et prix</h2>'
 f'<table class="tbl"><thead><tr><th>Lieu</th><th>Horaires</th><th>Prix</th></tr></thead><tbody>'
 f'<tr><td>Cosquer Méditerranée</td><td>tous les jours, fériés compris{N}: 9{N}h{N}30-18{N}h en semaine, 9{N}h{N}30-19{N}h{N}30 le week-end, les jours fériés et pendant les vacances</td><td>18{N}€, 11{N}€ de 10 à 17{N}ans, 6{N}€ de 6 à 9{N}ans</td></tr>'
 f'<tr><td>Mucem</td><td>10{N}h-18{N}h{N}; fermé le mardi, le 25{N}décembre et le 1er{N}mai</td><td>11{N}€, 7,50{N}€ réduit{N}; fort Saint-Jean et jardins gratuits</td></tr>'
 f'<tr><td>Vieille Charité, musée d’Histoire</td><td>mardi-dimanche 9{N}h-18{N}h{N}; fermés le lundi</td><td>collections gratuites{N}; expositions de 6 à 12{N}€, gratuites le 1er{N}dimanche du mois</td></tr></tbody></table>'
 f'\n<h2>Une journée de pluie à Marseille</h2><p>Le matin, Cosquer Méditerranée (réservez un créneau), puis le Mucem par l’esplanade du J4 (sauf le mardi). Déjeuner dans le Panier, puis la Vieille Charité. Le lundi, quand les musées de la Ville sont fermés, Cosquer et le Mucem restent ouverts. Aix-en-Provence est à 40{N}minutes en car{N}: voir <a href="../que-faire-a-aix-en-provence-quand-il-pleut/">que faire à Aix quand il pleut</a>.</p>'
 +NOTE_FR.format(N=N,src='Ville de Marseille, Office de tourisme de Marseille, Mucem, Cosquer Méditerranée'))
    return (
 '<p>It rarely rains in Marseille, but when it does, the city has plenty to do indoors, often for free: the permanent collections of the city museums are free. Remember two closing days: Monday for the city museums, Tuesday for the Mucem. Cosquer Méditerranée opens every day, public holidays included.</p>'
 '\n<h2>Indoor visits</h2><ul>'
 '<li><strong>Cosquer Méditerranée</strong>, Esplanade du J4: the replica of the Cosquer cave, whose oldest artworks are over 30,000 years old and whose entrance now lies under the sea, visited aboard small pods. Daily, from 9:30 am.</li>'
 '<li><strong>The Mucem</strong>, next door: the museum of European and Mediterranean civilisations. €11 ticket for the exhibitions; Fort Saint-Jean and its gardens, linked by a footbridge, are free. Closed on Tuesdays and 25 December.</li>'
 '<li><strong>La Vieille Charité</strong>, 2 Rue de la Charité, in Le Panier: a 17th-century former almshouse around a chapel by Pierre Puget; it houses the Museum of Mediterranean Archaeology and the Museum of African, Oceanic and Amerindian Arts, both free.</li>'
 '<li><strong>The Marseille History Museum</strong>, Centre Bourse (2 Rue Henri-Barbusse): 2,600 years of history, with a real ancient shipwreck, above the Greek port. Free collections.</li>'
 f'<li><strong>Notre-Dame de la Garde</strong>: its mosaics can be visited indoors, free, every day. And until 3 January 2027, the santons fair on the Old Port. See our <a href="{A}marseille/">Marseille guide</a>.</li></ul>'
 '\n<h2>Hours and prices</h2>'
 '<table class="tbl"><thead><tr><th>Place</th><th>Hours</th><th>Price</th></tr></thead><tbody>'
 '<tr><td>Cosquer Méditerranée</td><td>daily, public holidays included: 9:30 am-6 pm on weekdays, 9:30 am-7:30 pm at weekends, on public holidays and during school holidays</td><td>€18, €11 ages 10-17, €6 ages 6-9</td></tr>'
 '<tr><td>Mucem</td><td>10 am-6 pm; closed Tuesdays, 25 December and 1 May</td><td>€11, €7.50 reduced; Fort Saint-Jean and gardens free</td></tr>'
 '<tr><td>Vieille Charité, History Museum</td><td>Tuesday-Sunday 9 am-6 pm; closed Mondays</td><td>free collections; exhibitions €6 to €12, free on the first Sunday of the month</td></tr></tbody></table>'
 '\n<h2>A rainy day in Marseille</h2><p>In the morning, Cosquer Méditerranée (book a time slot), then the Mucem across the J4 esplanade (except Tuesdays). Lunch in Le Panier, then the Vieille Charité. On Mondays, when the city museums are closed, Cosquer and the Mucem stay open. Aix-en-Provence is 40 minutes away by coach: see <a href="../aix-en-provence-rainy-day/">things to do in Aix when it rains</a>.</p>'
 +NOTE_EN.format(src='City of Marseille, Marseille tourist office, Mucem, Cosquer Méditerranée'))
PM=dict(photo='marseille', og='marseille', date='2026-12-06', acts=[({'fr':'provence/marseille','en':'provence/marseille'},0)],
 fr=dict(path='idees/que-faire-a-marseille-quand-il-pleut', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='Marseille quand il pleut',
  title='Que faire à Marseille quand il pleut : musées, horaires',
  desc='Marseille sous la pluie : Cosquer Méditerranée ouvert tous les jours, Mucem (fermé le mardi), Vieille Charité et musée d’Histoire gratuits (fermés le lundi).',
  h1='Que faire à Marseille quand il pleut',
  lead='Cosquer Méditerranée, le Mucem, la Vieille Charité et le musée d’Histoire : à Marseille, la pluie se passe au musée, souvent gratuitement. Voici les horaires et les jours de fermeture.',
  body=mrs('fr'), book_lead='À réserver pour une journée pluvieuse à Marseille.',
  faq=[('Que faire à Marseille quand il pleut'+N+'?','Visiter Cosquer Méditerranée, la réplique de la grotte ornée, puis le Mucem et le fort Saint-Jean. Les musées de la Ville, comme la Vieille Charité et le musée d’Histoire, ont des collections gratuites. Notre-Dame de la Garde se visite aussi à l’abri.'),
       ('Quels musées de Marseille sont gratuits'+N+'?','Les collections permanentes des musées de la Ville : Vieille Charité (archéologie méditerranéenne, arts africains, océaniens et amérindiens), et le musée d’Histoire. Les expositions temporaires sont gratuites le premier dimanche du mois. Au Mucem, le fort Saint-Jean et les jardins sont gratuits.'),
       ('Quel jour le Mucem est-il fermé'+N+'?','Le mardi, ainsi que le 25 décembre et le 1er mai. Les musées de la Ville, eux, sont fermés le lundi.'),
       ('Cosquer Méditerranée est-il ouvert les jours fériés'+N+'?','Oui, le site est ouvert tous les jours, jours fériés compris, de 9 h 30 à 19 h 30 ces jours-là. Mieux vaut réserver un créneau.')],
  cards_t='Nos guides de Provence', cards=[dict(href='provence/marseille/',photo='marseille',name='Marseille',txt='Le Vieux-Port et la Bonne Mère.'),dict(href='provence/calanques/',photo='calanques',name='Les calanques',txt='Quand le soleil revient.'),dict(href='provence/aix-en-provence/',photo='aix-en-provence',name='Aix-en-Provence',txt='La ville de Cézanne, à 40 minutes.')]),
 en=dict(path='ideas/marseille-rainy-day', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Marseille on a rainy day',
  title='Things to Do in Marseille When It Rains: Museums',
  desc='Marseille in the rain: Cosquer Méditerranée open daily, the Mucem (closed Tuesdays), the free Vieille Charité and History Museum (closed Mondays).',
  h1='Things to do in Marseille when it rains',
  lead='Cosquer Méditerranée, the Mucem, the Vieille Charité and the History Museum: in Marseille, rainy days are museum days, often free. Here are the opening hours and closing days.',
  body=mrs('en'), book_lead='To book for a rainy day in Marseille.',
  faq=[('What to do in Marseille when it rains?','Visit Cosquer Méditerranée, the replica of the painted cave, then the Mucem and Fort Saint-Jean. The city museums, such as the Vieille Charité and the History Museum, have free collections. Notre-Dame de la Garde can also be visited indoors.'),
       ('Which Marseille museums are free?','The permanent collections of the city museums: the Vieille Charité (Mediterranean archaeology; African, Oceanic and Amerindian arts), and the History Museum. Temporary exhibitions are free on the first Sunday of the month. At the Mucem, Fort Saint-Jean and the gardens are free.'),
       ('Which day is the Mucem closed?','Tuesdays, as well as 25 December and 1 May. The city museums are closed on Mondays.'),
       ('Is Cosquer Méditerranée open on public holidays?','Yes, the site opens every day, public holidays included, from 9:30 am to 7:30 pm on those days. Booking a time slot is recommended.')],
  cards_t='Our Provence guides', cards=[dict(href='provence/marseille/',photo='marseille',name='Marseille',txt='The Old Port and the Bonne Mère.'),dict(href='provence/calanques/',photo='calanques',name='The Calanques',txt='For when the sun returns.'),dict(href='provence/aix-en-provence/',photo='aix-en-provence',name='Aix-en-Provence',txt='Cézanne’s town, 40 minutes away.')]))
for P in (PA,PX,PM):
    for l in ('fr','en'):
        assert len(P[l]['title'])<=58,(l,P[l]['title'],len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,P[l]['desc'],len(P[l]['desc']))
for P in (PA,PX,PM):
    for l in ('fr','en'):
        print(build(P,l))
