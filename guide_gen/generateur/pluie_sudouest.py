# « Que faire quand il pleut » Bordeaux, Biarritz, Bayonne FR+EN (06/12/2026, passage de 13 h 47) — objectif « sur place », lot 4.
# Sources relevées le 6/12/2026 :
#  Bordeaux : bordeaux.fr fiches musée d'Aquitaine (20 cours Pasteur, mar.-dim. 11-18 h, fermé lundi et jours fériés sauf 14/07 et 15/08, 9 €/5 € avec expo, 7 €/4 € sans),
#   CAPC (7 rue Ferrère, mar.-dim. 11-18 h, fermé lundi et jours fériés, 7 €/4 € ou 9 €/5 € selon expos), MusBA (20 cours d'Albret, 11-18 h sauf mardi, fermé certains jours fériés,
#   7 €/4 €, 9 €/5 € avec la Galerie), gratuité des musées municipaux le 1er dimanche (page « les musées de Bordeaux »). Cité du Vin : page aquitaine/bordeaux du guide (relevé nov. 2026).
#   Bassins des Lumières : adresse seulement (bassins-lumieres.com), dates d'expo non datées → non écrites.
#  Biarritz : tourisme64.com fiches Aquarium (ouvert toute l'année, hors saison 9 h 30-19 h, dernières entrées 18 h, fermé le 25/12, 17 €/12 € 4-12 ans/15 € réduit),
#   Cité de l'Océan (début nov. → vacances de déc. 14-19 h, pendant les vacances 10-19 h, fermé le 25/12, 15 €/11 € 6-12 ans, gratuit < 6 ans), Halles (tous les jours 7 h 30-14 h,
#   24 et 31/12 7 h 30-17 h, fermées 25/12 et 1/01).
#  Bayonne : tourisme64.com fiches Musée basque (Maison Dagourette 37 quai des Corsaires, mar.-dim. 10-18 h, jeudi 13-20 h gratuit 18-20 h, fermé lundi, jeudi matin et
#   jours fériés sauf 15/08, 11 €/8 €, gratuit < 26 ans et 1er dimanche), Musée Bonnat-Helleu (rouvert le 27/11/2025, 5 rue Jacques-Laffitte, 1/11-31/12/2026 lun., mer., jeu.,
#   sam., dim. 10-18 h, ven. 12-20 h, fermé mardi, 25/12, 1/01, 14 €/10 €, gratuit ≤ 17 ans, fiche màj 10/11/2026), Atelier du chocolat - musée du chocolat
#   (7 allée de Gibéléou, lun.-sam. 9 h 30-11 h et 14-16 h, fermé dimanche, 8 € adulte / 6 € 3-10 ans avec dégustation, 1 h 30).
import sys,re; sys.path.insert(0,'/tmp/g')
from winter_gen import build
N=' '
SVG='<svg class="bk__i" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 8a2 2 0 0 0 2-2h14a2 2 0 0 0 2 2v2a2 2 0 0 0 0 4v2a2 2 0 0 0-2 2H5a2 2 0 0 0-2-2v-2a2 2 0 0 0 0-4z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="M14 7v10" stroke="currentColor" stroke-width="2" stroke-dasharray="2 2"/></svg>'
def bdx_acts(l):
    src=open(('/home/claude/clicandsite-guide/' if l=='fr' else '/home/claude/clicandsite-guide-en/')+'aquitaine/bordeaux/index.html').read()
    links=sorted(set(re.findall(r'href="(https://www\.(?:viator|getyourguide)\.[^"]+)"',src)))
    g=[x for x in links if 'bordeaux-l287' in x][0]; v=[x for x in links if 'd468-ttd' in x][0]
    f1=[x for x in links if '425941P1' in x][0]; f2=[x for x in links if '188552P5' in x][0]
    tag='clicandsite-%s-%s'%(l,'idees-que-faire-a-bordeaux-quand-il-pleut' if l=='fr' else 'ideas-bordeaux-rainy-day')
    fix=lambda u: re.sub(r'(cmp|campaign)=clicandsite-(fr|en)-[a-z0-9-]+',lambda m:m.group(1)+'='+tag,u)
    a=lambda u,cls,t: f'<a class="bk bk--{cls}" href="{fix(u)}" rel="sponsored nofollow noopener" target="_blank">{SVG if cls=="gyg" else ""}{t}</a>'
    li=lambda t,d,b: f'<li class="act">\n  <h3 class="act__t">{t}</h3><p class="act__d">{d}</p>\n  <p class="act__btns">{b}</p>\n</li>'
    if l=='fr':
        return (li('Visites et dégustations à Bordeaux','Visites guidées, Cité du Vin et sorties dans les vignobles.',a(g,'gyg','Billets')+a(v,'via','Autres billets'))
               +li('Balade gourmande et vins dans le vieux Bordeaux','À pied, avec dégustations : une bonne sortie par temps gris.',a(f1,'via','Voir l’offre'))
               +li('Bordeaux Food Tour','Un vrai repas français, de halte en halte.',a(f2,'via','Voir l’offre')))
    return (li('Tours and tastings in Bordeaux','Guided tours, the Cité du Vin and vineyard trips.',a(g,'gyg','Tickets')+a(v,'via','More tickets'))
           +li('Bordeaux old town food and wine tour','On foot, with tastings: a good outing on a grey day.',a(f1,'via','See the offer'))
           +li('Bordeaux food tour','A full French meal, stop by stop.',a(f2,'via','See the offer')))
NOTE_FR='<p class="maj">Horaires et tarifs relevés le 6{N}décembre 2026 sur les sites officiels ({src}){N}; ils peuvent changer, vérifiez avant de partir.</p>'
NOTE_EN='<p class="maj">Opening hours and prices checked on 6 December 2026 on the official websites ({src}); they may change, check before you go.</p>'
# ---------------- BORDEAUX
def bdx(l):
    A='../../aquitaine/'
    if l=='fr': return (
 f'<p>À Bordeaux, un jour de pluie se passe très bien entre la Cité du Vin et les musées de la Ville, tous ouverts de 11{N}h à 18{N}h. Le seul piège{N}: ils ne ferment pas tous le même jour. Le musée des Beaux-Arts ferme le mardi, le musée d’Aquitaine et le CAPC le lundi.</p>'
 f'\n<h2>Les visites à l’abri</h2><ul>'
 f'<li><strong>La Cité du Vin</strong>, au bord de la Garonne{N}: le musée des cultures du vin, avec un verre au belvédère compris dans le billet. Jusqu’au 3{N}janvier 2027, ouverte tous les jours de 10{N}h à 18{N}h, jusqu’à 19{N}h le samedi (tram B). Voir notre <a href="{A}bordeaux/">guide de Bordeaux</a>.</li>'
 f'<li><strong>Le musée d’Aquitaine</strong>, 20 cours Pasteur{N}: 400{N}000 ans d’histoire de Bordeaux et de la région, de la préhistoire au port négrier et au commerce colonial. Du mardi au dimanche, 11{N}h-18{N}h.</li>'
 f'<li><strong>Le musée des Beaux-Arts (MusBA)</strong>, 20 cours d’Albret, près de la cathédrale{N}: peinture européenne du XVe au XXe{N}siècle. Ouvert tous les jours sauf le mardi, 11{N}h-18{N}h.</li>'
 f'<li><strong>Le CAPC</strong>, 7 rue Ferrère, aux Chartrons{N}: l’art contemporain dans un ancien entrepôt de denrées coloniales, à la grande nef spectaculaire. Du mardi au dimanche, 11{N}h-18{N}h.</li>'
 f'<li><strong>Les Bassins des Lumières</strong>, dans l’ancienne base sous-marine (impasse Brown-de-Colstoun){N}: des expositions numériques projetées sur les murs et l’eau des bassins. Programme et billets sur le site du lieu.</li>'
 f'<li><strong>Le vieux Bordeaux</strong>{N}: la rue Sainte-Catherine, longue rue piétonne commerçante, puis un chocolat chaud dans le quartier Saint-Pierre.</li></ul>'
 f'\n<h2>Horaires et prix des musées de la Ville</h2>'
 f'<table class="tbl"><thead><tr><th>Musée</th><th>Fermé</th><th>Prix</th></tr></thead><tbody>'
 f'<tr><td>Musée d’Aquitaine (11{N}h-18{N}h)</td><td>le lundi et les jours fériés</td><td>7{N}€ (4{N}€ réduit), 9{N}€ (5{N}€) avec l’exposition temporaire</td></tr>'
 f'<tr><td>CAPC (11{N}h-18{N}h)</td><td>le lundi et les jours fériés</td><td>7{N}€ (4{N}€ réduit), 9{N}€ (5{N}€) avec plus de deux expositions</td></tr>'
 f'<tr><td>Musée des Beaux-Arts (11{N}h-18{N}h)</td><td>le mardi et certains jours fériés</td><td>7{N}€ (4{N}€ réduit), 9{N}€ (5{N}€) avec la Galerie</td></tr></tbody></table>'
 f'<p>Bon plan{N}: les musées de la Ville sont <strong>gratuits le premier dimanche du mois</strong> (le 3{N}janvier 2027 pour le prochain après Noël), collections et expositions comprises. Les étudiants de moins de 26 ans paient 2,50{N}€.</p>'
 f'\n<h2>Pendant les fêtes</h2><p>Le musée d’Aquitaine et le CAPC sont fermés les jours fériés, donc le 25{N}décembre et le 1er{N}janvier. La Cité du Vin ferme à 16{N}h le 24{N}décembre et reste fermée le 25. Plan de la journée pluvieuse{N}: le musée d’Aquitaine ou les Beaux-Arts le matin (selon le jour), déjeuner dans le vieux Bordeaux, puis le tram B jusqu’au CAPC et à la Cité du Vin l’après-midi. Pour la suite du voyage, voir <a href="{A}saint-emilion/">Saint-Émilion</a>, à 40{N}minutes.</p>'
 +NOTE_FR.format(N=N,src='Ville de Bordeaux, Cité du Vin'))
    return (
 '<p>In Bordeaux, a rainy day goes very well between the Cité du Vin and the city museums, all open from 11 am to 6 pm. The one catch: they do not all close on the same day. The Fine Arts Museum closes on Tuesdays, the Musée d’Aquitaine and the CAPC on Mondays.</p>'
 '\n<h2>Indoor visits</h2><ul>'
 f'<li><strong>The Cité du Vin</strong>, on the Garonne: the museum of wine cultures, with a glass at the belvedere included in the ticket. Until 3 January 2027, open daily 10 am to 6 pm, until 7 pm on Saturdays (tram B). See our <a href="{A}bordeaux/">Bordeaux guide</a>.</li>'
 '<li><strong>The Musée d’Aquitaine</strong>, 20 Cours Pasteur: 400,000 years of history of Bordeaux and the region, from prehistory to the slave trade and colonial commerce. Tuesday to Sunday, 11 am-6 pm.</li>'
 '<li><strong>The Fine Arts Museum (MusBA)</strong>, 20 Cours d’Albret, near the cathedral: European painting from the 15th to the 20th century. Open daily except Tuesdays, 11 am-6 pm.</li>'
 '<li><strong>The CAPC</strong>, 7 Rue Ferrère, in the Chartrons: contemporary art in a former colonial goods warehouse with a spectacular nave. Tuesday to Sunday, 11 am-6 pm.</li>'
 '<li><strong>The Bassins des Lumières</strong>, in the former submarine base (Impasse Brown-de-Colstoun): digital exhibitions projected on the walls and water of the basins. Programme and tickets on the venue’s website.</li>'
 '<li><strong>Old Bordeaux</strong>: Rue Sainte-Catherine, a long pedestrian shopping street, then a hot chocolate in the Saint-Pierre quarter.</li></ul>'
 '\n<h2>City museum hours and prices</h2>'
 '<table class="tbl"><thead><tr><th>Museum</th><th>Closed</th><th>Price</th></tr></thead><tbody>'
 '<tr><td>Musée d’Aquitaine (11 am-6 pm)</td><td>Mondays and public holidays</td><td>€7 (€4 reduced), €9 (€5) with the temporary exhibition</td></tr>'
 '<tr><td>CAPC (11 am-6 pm)</td><td>Mondays and public holidays</td><td>€7 (€4 reduced), €9 (€5) with more than two exhibitions</td></tr>'
 '<tr><td>Fine Arts Museum (11 am-6 pm)</td><td>Tuesdays and some public holidays</td><td>€7 (€4 reduced), €9 (€5) with the Galerie</td></tr></tbody></table>'
 '<p>Good to know: the city museums are <strong>free on the first Sunday of the month</strong> (3 January 2027 is the next one after Christmas), collections and exhibitions included. Students under 26 pay €2.50.</p>'
 f'\n<h2>Over the holidays</h2><p>The Musée d’Aquitaine and the CAPC are closed on public holidays, so on 25 December and 1 January. The Cité du Vin closes at 4 pm on 24 December and stays closed on the 25th. A rainy-day plan: the Musée d’Aquitaine or the Fine Arts Museum in the morning (depending on the day), lunch in old Bordeaux, then tram B to the CAPC and the Cité du Vin in the afternoon. For the rest of your trip, see <a href="{A}saint-emilion/">Saint-Émilion</a>, 40 minutes away.</p>'
 +NOTE_EN.format(src='City of Bordeaux, Cité du Vin'))
PB=dict(photo='bordeaux', og='bordeaux', date='2026-12-06', acts=[],
 fr=dict(path='idees/que-faire-a-bordeaux-quand-il-pleut', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='Bordeaux quand il pleut',
  title='Que faire à Bordeaux quand il pleut : musées, horaires',
  desc='Bordeaux sous la pluie : Cité du Vin, musées de la Ville de 11 h à 18 h (7 €, gratuits le 1er dimanche), Beaux-Arts fermé le mardi, CAPC le lundi.',
  h1='Que faire à Bordeaux quand il pleut',
  lead='La Cité du Vin, le musée d’Aquitaine, les Beaux-Arts et le CAPC : à Bordeaux, la pluie se passe au musée. Voici les horaires d’hiver et les jours de fermeture à connaître.',
  body=bdx('fr'), book_lead='À réserver pour une journée pluvieuse à Bordeaux.',
  faq=[('Que faire à Bordeaux quand il pleut'+N+'?','Visiter la Cité du Vin (verre au belvédère compris), puis les musées de la Ville : le musée d’Aquitaine pour l’histoire, le musée des Beaux-Arts pour la peinture et le CAPC pour l’art contemporain. Les Bassins des Lumières, dans l’ancienne base sous-marine, proposent aussi des expositions numériques.'),
       ('Quels musées de Bordeaux sont ouverts le lundi'+N+'?','Le musée des Beaux-Arts (fermé le mardi) et la Cité du Vin. Le musée d’Aquitaine et le CAPC sont fermés le lundi.'),
       ('Combien coûtent les musées de Bordeaux'+N+'?','7 € en plein tarif et 4 € en tarif réduit, 9 € et 5 € avec les expositions temporaires. Ils sont gratuits pour tous le premier dimanche du mois.'),
       ('Les musées de Bordeaux sont-ils ouverts à Noël'+N+'?','Le musée d’Aquitaine et le CAPC sont fermés les jours fériés, donc le 25 décembre et le 1er janvier. La Cité du Vin ferme à 16 h le 24 décembre et reste fermée le 25.')],
  cards_t='Nos guides de Bordeaux et de l’Aquitaine', cards=[dict(href='aquitaine/bordeaux/',photo='bordeaux',name='Bordeaux',txt='Place de la Bourse, miroir d’eau et Cité du Vin.'),dict(href='aquitaine/saint-emilion/',photo='saint-emilion',name='Saint-Émilion',txt='Le village du vin, à 40 minutes.'),dict(href='aquitaine/dune-du-pilat/',photo='dune-du-pilat',name='Dune du Pilat',txt='La plus haute dune d’Europe.')]),
 en=dict(path='ideas/bordeaux-rainy-day', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Bordeaux on a rainy day',
  title='Things to Do in Bordeaux When It Rains: Museums',
  desc='Bordeaux in the rain: the Cité du Vin, city museums open 11 am-6 pm (€7, free on the first Sunday), Fine Arts closed Tuesdays, CAPC Mondays.',
  h1='Things to do in Bordeaux when it rains',
  lead='The Cité du Vin, the Musée d’Aquitaine, the Fine Arts Museum and the CAPC: in Bordeaux, rainy days are museum days. Here are the winter hours and the closing days to know.',
  body=bdx('en'), book_lead='To book for a rainy day in Bordeaux.',
  faq=[('What to do in Bordeaux when it rains?','Visit the Cité du Vin (a glass at the belvedere included), then the city museums: the Musée d’Aquitaine for history, the Fine Arts Museum for painting and the CAPC for contemporary art. The Bassins des Lumières, in the former submarine base, also show digital exhibitions.'),
       ('Which Bordeaux museums are open on Mondays?','The Fine Arts Museum (closed on Tuesdays) and the Cité du Vin. The Musée d’Aquitaine and the CAPC are closed on Mondays.'),
       ('How much are the Bordeaux museums?','€7 full price and €4 reduced, €9 and €5 with the temporary exhibitions. They are free for everyone on the first Sunday of the month.'),
       ('Are the Bordeaux museums open at Christmas?','The Musée d’Aquitaine and the CAPC are closed on public holidays, so on 25 December and 1 January. The Cité du Vin closes at 4 pm on 24 December and stays closed on the 25th.')],
  cards_t='Our Bordeaux and Aquitaine guides', cards=[dict(href='aquitaine/bordeaux/',photo='bordeaux',name='Bordeaux',txt='Place de la Bourse, the water mirror and the Cité du Vin.'),dict(href='aquitaine/saint-emilion/',photo='saint-emilion',name='Saint-Émilion',txt='The wine village, 40 minutes away.'),dict(href='aquitaine/dune-du-pilat/',photo='dune-du-pilat',name='Dune du Pilat',txt='Europe’s highest dune.')]))
# ---------------- BIARRITZ
def bz(l):
    if l=='fr': return (
 f'<p>Quand l’océan se déchaîne, Biarritz garde deux grandes visites à l’abri, toutes deux consacrées à la mer{N}: l’Aquarium, face au Rocher de la Vierge, et la Cité de l’Océan, au-dessus de la plage de la Milady. Ajoutez les halles le matin et Bayonne à un quart d’heure, et la journée est pleine.</p>'
 f'\n<h2>Les visites à l’abri</h2><ul>'
 f'<li><strong>L’Aquarium de Biarritz</strong>, esplanade du Rocher de la Vierge{N}: les poissons du golfe de Gascogne, les phoques et les requins, dans un bâtiment Art déco. Ouvert toute l’année, jours fériés compris, de 9{N}h{N}30 à 19{N}h hors saison (dernière entrée à 18{N}h){N}; fermé le 25{N}décembre.</li>'
 f'<li><strong>La Cité de l’Océan</strong>, 1 avenue de la Plage{N}: un musée ludique sur l’océan, les vagues et le surf, très bien pour les enfants. De début novembre jusqu’aux vacances de Noël, ouverte seulement l’après-midi, de 14{N}h à 19{N}h{N}; pendant les vacances, de 10{N}h à 19{N}h{N}; fermée le 25{N}décembre.</li>'
 f'<li><strong>Les halles</strong>, rue des Halles{N}: le marché couvert, ouvert tous les jours de 7{N}h{N}30 à 14{N}h, dimanche compris. On y déjeune de tapas au comptoir des petits bars.</li>'
 f'<li><strong>Le spectacle des vagues</strong>{N}: par gros temps, la passerelle du Rocher de la Vierge est fermée, mais la vue depuis l’esplanade de l’Aquarium ou le phare reste impressionnante (restez à distance du bord).</li>'
 f'<li><strong>Bayonne, à un quart d’heure</strong>{N}: le Musée basque, le musée Bonnat-Helleu et les chocolatiers. Voir <a href="../que-faire-a-bayonne-quand-il-pleut/">que faire à Bayonne quand il pleut</a>.</li></ul>'
 f'\n<h2>Horaires et prix (hiver 2026-2027)</h2>'
 f'<table class="tbl"><thead><tr><th>Lieu</th><th>Horaires</th><th>Prix</th></tr></thead><tbody>'
 f'<tr><td>Aquarium</td><td>9{N}h{N}30-19{N}h (dernière entrée 18{N}h), tous les jours sauf le 25{N}décembre</td><td>17{N}€, 12{N}€ de 4 à 12{N}ans, 15{N}€ de 13 à 17{N}ans et étudiants</td></tr>'
 f'<tr><td>Cité de l’Océan</td><td>14{N}h-19{N}h jusqu’aux vacances de Noël, puis 10{N}h-19{N}h{N}; fermée le 25{N}décembre</td><td>15{N}€, 11{N}€ de 6 à 12{N}ans, gratuit avant 6{N}ans</td></tr>'
 f'<tr><td>Halles</td><td>7{N}h{N}30-14{N}h tous les jours{N}; 7{N}h{N}30-17{N}h les 24 et 31{N}décembre{N}; fermées le 25{N}décembre et le 1er{N}janvier</td><td>entrée libre</td></tr></tbody></table>'
 f'<p>Un billet combiné Aquarium + Cité de l’Océan existe{N}: pratique si vous enchaînez les deux. Les vacances de Noël commencent le samedi 19{N}décembre 2026{N}: c’est là que la Cité de l’Océan repasse en journée complète.</p>'
 f'\n<h2>Le 24, le 25 et le 31 décembre</h2><p>Le 24 et le 31{N}décembre, les halles restent ouvertes en continu jusqu’à 17{N}h, pratique pour les courses du réveillon. Le 25{N}décembre, l’Aquarium, la Cité de l’Océan et les halles sont fermés{N}: c’est le jour de la promenade sur la Grande Plage et la Côte des Basques. Voir aussi notre <a href="../../pays-basque/biarritz/">guide de Biarritz</a>.</p>'
 +NOTE_FR.format(N=N,src='fiches de l’Office de tourisme Pays basque – Béarn, tourisme64.com'))
    return (
 '<p>When the ocean rages, Biarritz keeps two big indoor visits, both about the sea: the Aquarium, facing the Rocher de la Vierge, and the Cité de l’Océan, above Milady beach. Add the covered market in the morning and Bayonne a quarter of an hour away, and the day is full.</p>'
 '\n<h2>Indoor visits</h2><ul>'
 '<li><strong>The Biarritz Aquarium</strong>, Esplanade du Rocher de la Vierge: the fish of the Bay of Biscay, seals and sharks, in an Art Deco building. Open all year, public holidays included, 9.30 am to 7 pm out of season (last entry 6 pm); closed on 25 December.</li>'
 '<li><strong>The Cité de l’Océan</strong>, 1 Avenue de la Plage: a hands-on museum about the ocean, waves and surfing, great with children. From early November until the Christmas holidays, open afternoons only, 2 pm to 7 pm; during the holidays, 10 am to 7 pm; closed on 25 December.</li>'
 '<li><strong>Les Halles</strong>, Rue des Halles: the covered market, open daily 7.30 am to 2 pm, Sundays included. Have tapas for lunch at the counters of the small bars.</li>'
 '<li><strong>Watching the waves</strong>: in rough weather the Rocher de la Vierge footbridge is closed, but the view from the Aquarium esplanade or the lighthouse is still impressive (keep away from the edge).</li>'
 '<li><strong>Bayonne, a quarter of an hour away</strong>: the Basque Museum, the Bonnat-Helleu Museum and the chocolate makers. See <a href="../bayonne-rainy-day/">things to do in Bayonne when it rains</a>.</li></ul>'
 '\n<h2>Hours and prices (winter 2026-2027)</h2>'
 '<table class="tbl"><thead><tr><th>Place</th><th>Hours</th><th>Price</th></tr></thead><tbody>'
 '<tr><td>Aquarium</td><td>9.30 am-7 pm (last entry 6 pm), daily except 25 December</td><td>€17, €12 for ages 4-12, €15 for ages 13-17 and students</td></tr>'
 '<tr><td>Cité de l’Océan</td><td>2-7 pm until the Christmas holidays, then 10 am-7 pm; closed on 25 December</td><td>€15, €11 for ages 6-12, free under 6</td></tr>'
 '<tr><td>Les Halles</td><td>7.30 am-2 pm daily; 7.30 am-5 pm on 24 and 31 December; closed on 25 December and 1 January</td><td>free entry</td></tr></tbody></table>'
 '<p>A combined Aquarium + Cité de l’Océan ticket exists: handy if you do both. The French Christmas school holidays start on Saturday 19 December 2026: that is when the Cité de l’Océan goes back to full days.</p>'
 '\n<h2>24, 25 and 31 December</h2><p>On 24 and 31 December, the market stays open until 5 pm, handy for Christmas Eve shopping. On 25 December, the Aquarium, the Cité de l’Océan and the market are closed: it is a day for a walk on the Grande Plage and the Côte des Basques. See also our <a href="../../basque-country/biarritz/">Biarritz guide</a>.</p>'
 +NOTE_EN.format(src='Pays basque – Béarn tourist board listings, tourisme64.com'))
PZ=dict(photo='biarritz', og='biarritz', date='2026-12-06',
 acts=[({'fr':'pays-basque/biarritz','en':'basque-country/biarritz'},0),({'fr':'pays-basque/bayonne','en':'basque-country/bayonne'},0)],
 fr=dict(path='idees/que-faire-a-biarritz-quand-il-pleut', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='Biarritz quand il pleut',
  title='Que faire à Biarritz quand il pleut : horaires, prix',
  desc='Biarritz sous la pluie : Aquarium (17 €, tous les jours sauf le 25 décembre), Cité de l’Océan (15 €), halles ouvertes tous les jours, Bayonne à 15 minutes.',
  h1='Que faire à Biarritz quand il pleut',
  lead='L’Aquarium, la Cité de l’Océan et les halles : à Biarritz, les jours de pluie se passent face à l’océan, mais à l’abri. Voici les horaires et les prix de l’hiver.',
  body=bz('fr'), book_lead='À réserver pour une journée pluvieuse au Pays basque.',
  faq=[('Que faire à Biarritz quand il pleut'+N+'?','Visiter l’Aquarium, face au Rocher de la Vierge, puis la Cité de l’Océan, consacrée à l’océan et au surf. Le matin, les halles sont ouvertes tous les jours de 7 h 30 à 14 h. Bayonne et ses musées sont à un quart d’heure.'),
       ('Quels sont les horaires de l’Aquarium de Biarritz en hiver'+N+'?','De 9 h 30 à 19 h, dernière entrée à 18 h, tous les jours, jours fériés compris, sauf le 25 décembre.'),
       ('Combien coûte l’Aquarium de Biarritz'+N+'?','17 € pour un adulte, 12 € de 4 à 12 ans et 15 € de 13 à 17 ans et pour les étudiants.'),
       ('La Cité de l’Océan est-elle ouverte le matin en décembre'+N+'?','Pas avant les vacances de Noël : de début novembre jusqu’aux vacances, elle ouvre seulement de 14 h à 19 h. Pendant les vacances, elle ouvre de 10 h à 19 h. Elle est fermée le 25 décembre.')],
  cards_t='Nos guides du Pays basque', cards=[dict(href='pays-basque/biarritz/',photo='biarritz',name='Biarritz',txt='Rocher de la Vierge, phare et Côte des Basques.'),dict(href='pays-basque/bayonne/',photo='bayonne',name='Bayonne',txt='Quais de la Nive, cathédrale et chocolat.'),dict(href='pays-basque/saint-jean-de-luz/',photo='saint-jean-de-luz',name='Saint-Jean-de-Luz',txt='Le port et la baie, à vingt minutes.')]),
 en=dict(path='ideas/biarritz-rainy-day', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Biarritz on a rainy day',
  title='Things to Do in Biarritz When It Rains: Hours, Prices',
  desc='Biarritz in the rain: the Aquarium (€17, daily except 25 December), the Cité de l’Océan (€15), the covered market open daily, Bayonne 15 minutes away.',
  h1='Things to do in Biarritz when it rains',
  lead='The Aquarium, the Cité de l’Océan and the covered market: in Biarritz, rainy days are spent facing the ocean, but indoors. Here are the winter hours and prices.',
  body=bz('en'), book_lead='To book for a rainy day in the Basque Country.',
  faq=[('What to do in Biarritz when it rains?','Visit the Aquarium, facing the Rocher de la Vierge, then the Cité de l’Océan, about the ocean and surfing. In the morning, the covered market is open daily from 7.30 am to 2 pm. Bayonne and its museums are a quarter of an hour away.'),
       ('What are the Biarritz Aquarium’s winter opening hours?','9.30 am to 7 pm, last entry 6 pm, every day including public holidays, except 25 December.'),
       ('How much is the Biarritz Aquarium?','€17 for adults, €12 for ages 4 to 12 and €15 for ages 13 to 17 and students.'),
       ('Is the Cité de l’Océan open in the mornings in December?','Not before the Christmas holidays: from early November until then, it opens only from 2 pm to 7 pm. During the holidays, it opens from 10 am to 7 pm. It is closed on 25 December.')],
  cards_t='Our Basque Country guides', cards=[dict(href='basque-country/biarritz/',photo='biarritz',name='Biarritz',txt='Rocher de la Vierge, lighthouse and Côte des Basques.'),dict(href='basque-country/bayonne/',photo='bayonne',name='Bayonne',txt='The Nive quays, cathedral and chocolate.'),dict(href='basque-country/saint-jean-de-luz/',photo='saint-jean-de-luz',name='Saint-Jean-de-Luz',txt='The harbour and bay, twenty minutes away.')]))
# ---------------- BAYONNE
def bay(l):
    if l=='fr': return (
 f'<p>Bayonne est la ville du Pays basque où la pluie gêne le moins{N}: deux grands musées à deux pas l’un de l’autre, une cathédrale gothique, des chocolatiers installés depuis le XVIIe{N}siècle et des halles au bord de la Nive. Attention aux jours de fermeture{N}: le Musée basque ferme le lundi, le musée Bonnat-Helleu le mardi.</p>'
 f'\n<h2>Les visites à l’abri</h2><ul>'
 f'<li><strong>Le Musée basque et de l’histoire de Bayonne</strong>, maison Dagourette, 37 quai des Corsaires (Petit Bayonne){N}: la culture basque, la pelote, la mer et l’histoire de la ville. Du mardi au dimanche, 10{N}h-18{N}h{N}; le jeudi seulement de 13{N}h à 20{N}h, <strong>gratuit de 18{N}h à 20{N}h</strong>.</li>'
 f'<li><strong>Le musée Bonnat-Helleu</strong>, 5 rue Jacques-Laffitte{N}: le musée des beaux-arts de Bayonne, rouvert le 27{N}novembre 2025 après de longs travaux. Jusqu’au 31{N}décembre 2026, ouvert tous les jours sauf le mardi de 10{N}h à 18{N}h, et le vendredi de 12{N}h à 20{N}h (nocturne){N}; dernière entrée 30{N}minutes avant la fermeture.</li>'
 f'<li><strong>La <a href="../../pays-basque/bayonne/">cathédrale Sainte-Marie</a></strong>{N}: gothique, avec son cloître, sur le chemin de Compostelle.</li>'
 f'<li><strong>L’Atelier du chocolat</strong>, 7 allée de Gibéléou{N}: une visite d’1{N}h{N}30 sur la fabrication du chocolat, avec dégustation (8{N}€, 6{N}€ de 3 à 10{N}ans). Du lundi au samedi, 9{N}h{N}30-11{N}h et 14{N}h-16{N}h{N}; fermé le dimanche.</li>'
 f'<li><strong>Un chocolat chaud rue du Port-Neuf</strong>{N}: les maisons historiques, sous les arcades, servent un chocolat chaud mousseux.</li>'
 f'<li><strong>Les halles</strong>, au bord de la Nive{N}: jambon, fromage de brebis et produits basques.</li></ul>'
 f'\n<h2>Horaires et prix des musées</h2>'
 f'<table class="tbl"><thead><tr><th>Musée</th><th>Fermé</th><th>Prix</th></tr></thead><tbody>'
 f'<tr><td>Musée basque (10{N}h-18{N}h{N}; jeudi 13{N}h-20{N}h)</td><td>le lundi, le jeudi matin et les jours fériés</td><td>11{N}€, 8{N}€ réduit{N}; gratuit moins de 26{N}ans, le 1er{N}dimanche du mois et le jeudi 18{N}h-20{N}h</td></tr>'
 f'<tr><td>Musée Bonnat-Helleu (10{N}h-18{N}h{N}; vendredi 12{N}h-20{N}h)</td><td>le mardi, le 25{N}décembre et le 1er{N}janvier</td><td>14{N}€, 10{N}€ jusqu’à 25{N}ans{N}; gratuit jusqu’à 17{N}ans</td></tr></tbody></table>'
 f'<p>Le programme idéal{N}: le Musée basque le matin, déjeuner dans le Petit Bayonne, puis le musée Bonnat-Helleu l’après-midi, de l’autre côté de la Nive. Le premier dimanche du mois (le 3{N}janvier 2027), le Musée basque est gratuit pour tous.</p>'
 f'\n<h2>Pendant les fêtes</h2><p>Les deux musées sont fermés le 25{N}décembre et le 1er{N}janvier (le Musée basque ferme tous les jours fériés). La cathédrale et les chocolatiers restent le meilleur abri ces jours-là. Biarritz est à un quart d’heure{N}: voir <a href="../que-faire-a-biarritz-quand-il-pleut/">que faire à Biarritz quand il pleut</a>.</p>'
 +NOTE_FR.format(N=N,src='fiches de l’Office de tourisme Pays basque – Béarn, tourisme64.com'))
    return (
 '<p>Bayonne is the Basque town where rain matters least: two big museums a short walk apart, a Gothic cathedral, chocolate makers established since the 17th century and a covered market on the Nive. Watch the closing days: the Basque Museum closes on Mondays, the Bonnat-Helleu Museum on Tuesdays.</p>'
 '\n<h2>Indoor visits</h2><ul>'
 '<li><strong>The Basque Museum and History of Bayonne</strong>, Maison Dagourette, 37 Quai des Corsaires (Petit Bayonne): Basque culture, pelota, the sea and the town’s history. Tuesday to Sunday, 10 am-6 pm; on Thursdays only 1 pm to 8 pm, <strong>free from 6 to 8 pm</strong>.</li>'
 '<li><strong>The Bonnat-Helleu Museum</strong>, 5 Rue Jacques-Laffitte: Bayonne’s fine arts museum, reopened on 27 November 2025 after long works. Until 31 December 2026, open daily except Tuesdays from 10 am to 6 pm, and on Fridays from 12 noon to 8 pm (late opening); last entry 30 minutes before closing.</li>'
 '<li><strong><a href="../../basque-country/bayonne/">Sainte-Marie Cathedral</a></strong>: Gothic, with its cloister, on the Way of St James.</li>'
 '<li><strong>L’Atelier du chocolat</strong>, 7 Allée de Gibéléou: a 1.5-hour visit about chocolate making, with tasting (€8, €6 for ages 3-10). Monday to Saturday, 9.30-11 am and 2-4 pm; closed on Sundays.</li>'
 '<li><strong>A hot chocolate on Rue du Port-Neuf</strong>: the historic houses, under the arcades, serve a frothy hot chocolate.</li>'
 '<li><strong>Les Halles</strong>, on the Nive: ham, sheep’s cheese and Basque produce.</li></ul>'
 '\n<h2>Museum hours and prices</h2>'
 '<table class="tbl"><thead><tr><th>Museum</th><th>Closed</th><th>Price</th></tr></thead><tbody>'
 '<tr><td>Basque Museum (10 am-6 pm; Thursday 1-8 pm)</td><td>Mondays, Thursday mornings and public holidays</td><td>€11, €8 reduced; free under 26, on the first Sunday of the month and on Thursdays 6-8 pm</td></tr>'
 '<tr><td>Bonnat-Helleu Museum (10 am-6 pm; Friday 12 noon-8 pm)</td><td>Tuesdays, 25 December and 1 January</td><td>€14, €10 up to age 25; free up to age 17</td></tr></tbody></table>'
 '<p>The ideal plan: the Basque Museum in the morning, lunch in Petit Bayonne, then the Bonnat-Helleu Museum in the afternoon, across the Nive. On the first Sunday of the month (3 January 2027), the Basque Museum is free for everyone.</p>'
 '\n<h2>Over the holidays</h2><p>Both museums are closed on 25 December and 1 January (the Basque Museum closes on all public holidays). The cathedral and the chocolate makers are the best shelter on those days. Biarritz is a quarter of an hour away: see <a href="../biarritz-rainy-day/">things to do in Biarritz when it rains</a>.</p>'
 +NOTE_EN.format(src='Pays basque – Béarn tourist board listings, tourisme64.com'))
PY=dict(photo='bayonne', og='bayonne', date='2026-12-06',
 acts=[({'fr':'pays-basque/bayonne','en':'basque-country/bayonne'},0),({'fr':'pays-basque/biarritz','en':'basque-country/biarritz'},0)],
 fr=dict(path='idees/que-faire-a-bayonne-quand-il-pleut', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='Bayonne quand il pleut',
  title='Que faire à Bayonne quand il pleut : musées, horaires',
  desc='Bayonne sous la pluie : Musée basque (fermé le lundi, gratuit moins de 26 ans), musée Bonnat-Helleu (fermé le mardi), cathédrale et atelier du chocolat.',
  h1='Que faire à Bayonne quand il pleut',
  lead='Le Musée basque, le musée Bonnat-Helleu, la cathédrale et les chocolatiers : à Bayonne, un jour de pluie a de quoi se remplir. Voici les horaires et les jours de fermeture.',
  body=bay('fr'), book_lead='À réserver pour une journée pluvieuse à Bayonne.',
  faq=[('Que faire à Bayonne quand il pleut'+N+'?','Visiter le Musée basque, dans le Petit Bayonne, et le musée Bonnat-Helleu, rouvert en novembre 2025, puis la cathédrale Sainte-Marie. Pour une sortie gourmande, l’Atelier du chocolat propose une visite avec dégustation, et les chocolatiers de la rue du Port-Neuf servent un chocolat chaud.'),
       ('Le musée Bonnat-Helleu est-il ouvert'+N+'?','Oui, il a rouvert le 27 novembre 2025. Jusqu’au 31 décembre 2026, il ouvre tous les jours sauf le mardi de 10 h à 18 h, et le vendredi de 12 h à 20 h. Entrée 14 €, gratuite jusqu’à 17 ans.'),
       ('Quand le Musée basque de Bayonne est-il gratuit'+N+'?','Pour les moins de 26 ans, pour tous le premier dimanche du mois, et le jeudi de 18 h à 20 h.'),
       ('Les musées de Bayonne sont-ils ouverts à Noël'+N+'?','Non, le Musée basque et le musée Bonnat-Helleu sont fermés le 25 décembre et le 1er janvier.')],
  cards_t='Nos guides du Pays basque', cards=[dict(href='pays-basque/bayonne/',photo='bayonne',name='Bayonne',txt='Quais de la Nive, cathédrale et chocolat.'),dict(href='pays-basque/biarritz/',photo='biarritz',name='Biarritz',txt='L’océan à un quart d’heure.'),dict(href='pays-basque/espelette/',photo='espelette',name='Espelette',txt='Le village du piment, à une demi-heure.')]),
 en=dict(path='ideas/bayonne-rainy-day', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Bayonne on a rainy day',
  title='Things to Do in Bayonne When It Rains: Museums',
  desc='Bayonne in the rain: the Basque Museum (closed Mondays, free under 26), the Bonnat-Helleu Museum (closed Tuesdays), the cathedral and a chocolate workshop.',
  h1='Things to do in Bayonne when it rains',
  lead='The Basque Museum, the Bonnat-Helleu Museum, the cathedral and the chocolate makers: in Bayonne, a rainy day fills up nicely. Here are the opening hours and closing days.',
  body=bay('en'), book_lead='To book for a rainy day in Bayonne.',
  faq=[('What to do in Bayonne when it rains?','Visit the Basque Museum, in Petit Bayonne, and the Bonnat-Helleu Museum, reopened in November 2025, then Sainte-Marie Cathedral. For a sweet outing, L’Atelier du chocolat offers a visit with tasting, and the chocolate makers on Rue du Port-Neuf serve hot chocolate.'),
       ('Is the Bonnat-Helleu Museum open?','Yes, it reopened on 27 November 2025. Until 31 December 2026, it opens daily except Tuesdays from 10 am to 6 pm, and on Fridays from 12 noon to 8 pm. Admission €14, free up to age 17.'),
       ('When is the Bayonne Basque Museum free?','For under-26s, for everyone on the first Sunday of the month, and on Thursdays from 6 to 8 pm.'),
       ('Are the Bayonne museums open at Christmas?','No, the Basque Museum and the Bonnat-Helleu Museum are closed on 25 December and 1 January.')],
  cards_t='Our Basque Country guides', cards=[dict(href='basque-country/bayonne/',photo='bayonne',name='Bayonne',txt='The Nive quays, cathedral and chocolate.'),dict(href='basque-country/biarritz/',photo='biarritz',name='Biarritz',txt='The ocean, a quarter of an hour away.'),dict(href='basque-country/espelette/',photo='espelette',name='Espelette',txt='The chilli village, half an hour away.')]))
for P in (PB,PZ,PY):
    for l in ('fr','en'):
        assert len(P[l]['title'])<=58,(l,P[l]['title'],len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,P[l]['desc'],len(P[l]['desc']))
for P in (PB,PZ,PY):
    for l in ('fr','en'):
        out=build(P,l); print(out)
        if P is PB:
            s=open(out).read(); assert '<ul class="acts"></ul>' in s; s=s.replace('<ul class="acts"></ul>','<ul class="acts">'+bdx_acts(l)+'</ul>',1); open(out,'w').write(s)
