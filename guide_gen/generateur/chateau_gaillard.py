import re, json, html, sys
FR = '/home/claude/clicandsite-guide'; EN = '/home/claude/clicandsite-guide-en'
DATE = '2026-12-20'
OFF = 'https://chateau-gaillard-amboise.fr/'

def fig(src, alt, cap, credit):
    return (f'<figure class="gl-fig"><picture><source type="image/webp" srcset="../../assets/photos/{src}.webp">'
            f'<img src="../../assets/photos/{src}.jpg" width="900" height="1200" alt="{html.escape(alt)}" loading="lazy" decoding="async"></picture>'
            f'<figcaption>{cap} <span class="gl-cr">{credit}</span></figcaption></figure>')

CSS = ('<style>.gl-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:12px;margin:1.2rem 0}'
       '.gl-fig{margin:0}.gl-fig img{width:100%;height:auto;border-radius:12px;display:block}'
       '.gl-fig figcaption{font-size:.88rem;margin-top:.35rem;opacity:.85}.gl-cr{opacity:.7}'
       '@media(max-width:560px){.gl-grid{grid-template-columns:1fr}}</style>')

L = {
 'fr': dict(root=FR, tpl='chateaux-de-la-loire/amboise/index.html', path='chateaux-de-la-loire/chateau-gaillard/',
   dom='https://clicandsite.fr', other='https://clicandsite.com/loire-valley/chateau-gaillard/', hub='chateaux-de-la-loire',
   title='Château Gaillard à Amboise : Noël, horaires et prix',
   desc='Le domaine royal de Château Gaillard, à Amboise : décors de Noël, ouvert tous les jours de 10 h à 18 h jusqu’au 3 janvier, 25 décembre compris. Entrée 17 €.',
   h1='Le Domaine royal de Château Gaillard, à Amboise',
   lead='Le palais de plaisance de Charles VIII et les « Jardins du Roy » de la Renaissance, au pied du château royal d’Amboise. À Noël, ses salons s’habillent de rouge et d’or.',
   crumb='Château Gaillard', alt_hero='La façade de Château Gaillard illuminée pour Noël, de nuit, au-dessus des jardins',
   credit='Photo : ADT Touraine – J.-C. Coutand', cg='Photo : Château Gaillard',
   updated='Mis à jour le 20 décembre 2026', stamp='Indre-et-Loire', cardtxt='Le palais de Charles VIII, ses jardins Renaissance et ses salons décorés pour Noël.',
 ),
 'en': dict(root=EN, tpl='loire-valley/amboise/index.html', path='loire-valley/chateau-gaillard/',
   dom='https://clicandsite.com', other='https://clicandsite.fr/chateaux-de-la-loire/chateau-gaillard/', hub='loire-valley',
   title='Château Gaillard, Amboise: Christmas, hours and prices',
   desc='The Royal Estate of Château Gaillard in Amboise: Christmas decorations, open daily 10 am to 6 pm until 3 January, Christmas Day included. Entry €17.',
   h1='The Royal Estate of Château Gaillard, Amboise',
   lead='Charles VIII’s pleasure palace and the Renaissance “King’s Gardens”, just below the royal château of Amboise. At Christmas its rooms are dressed in red and gold.',
   crumb='Château Gaillard', alt_hero='The façade of Château Gaillard lit up for Christmas at night, above the gardens',
   credit='Photo: ADT Touraine – J.-C. Coutand', cg='Photo: Château Gaillard',
   updated='Updated 20 December 2026', stamp='Indre-et-Loire', cardtxt='Charles VIII’s palace, its Renaissance gardens and rooms decorated for Christmas.',
 ),
}

BODY = {
'fr': lambda c: f'''
    <p>Au pied du château royal d’Amboise, Château Gaillard est le palais de plaisance que Charles VIII fit bâtir, avec ses jardins, par Dom Pacello et Fra Giocondo de Vérone. En 1500, Louis XII donne au domaine le titre de « Jardins du Roy ». Le Domaine se présente aujourd’hui comme « le plus italien des châteaux de la Loire ».</p>
    <p>Dom Pacello, jardinier italien au service de Charles VIII, Louis XII et François Ier, est mort à Amboise en 1534. Le Domaine le présente comme le moine qui introduisit l’orange en France, d’où son orangerie et ses agrumes.</p>
    <h2 id="noel">Noël à Château Gaillard</h2>
    <p>Du 12 décembre 2026 au 3 janvier 2027, le domaine ouvre tous les jours de 10 h à 18 h, dernière entrée à 17 h 15. Il est ouvert le 25 décembre et le 1er janvier, alors que le château royal d’Amboise et le Clos Lucé sont fermés ces deux jours-là.</p>
    <p>La salle à manger du cardinal, le Grand Salon à la Licorne et la chambre de Marie Stuart sont décorés. Les enfants ont une chasse aux énigmes et le goûter des ours, dans la cuisine historique.</p>
    {CSS}<div class="gl-grid">{fig('gaillard-salon','Un salon de Château Gaillard décoré pour Noël, avec un grand sapin et une cheminée en pierre','Un salon et son grand sapin.',c['cg'])}{fig('gaillard-chambre','Un lit à baldaquin sculpté orné de guirlandes et de nœuds rouges','Une chambre historique, décorée pour les fêtes.',c['cg'])}{fig('gaillard-table','Une table de Noël dressée aux chandelles, avec des rennes dorés','La table de Noël aux chandelles.',c['cg'])}{fig('gaillard-cuisine','La cuisine historique avec ses cuivres et ses décorations de Noël','La cuisine historique, où se tient le goûter des ours.',c['cg'])}</div>
    <h3>Une idée de cadeau : l’Écrin des Orangers</h3>
    <p>Le Domaine propose un bon cadeau à 85 € pour deux personnes : deux entrées, une heure de visite guidée privée et une heure de pause gourmande au Comptoir des Agrumes (part de gâteau, boisson de saison, dégustation des produits du Domaine). La visite se réserve au moins 15 jours à l’avance, par e-mail auprès du Domaine.</p>
    <h2>Que voir au Domaine</h2>
    <h3>Le château</h3><p>Les salons Renaissance et la chambre de Marie Stuart, l’une des onze figures historiques liées au domaine, avec Charles VIII, Anne de Bretagne, Louis XII, François Ier et Catherine de Médicis.</p>
    <h3>Les Jardins du Roy et les jardins pacelliens</h3><p>Dom Pacello y dessinait des parterres en broderies géométriques de laurier, de thym, de sauge, de lavande et de petit houx, plutôt qu’en buis.</p>
    <h3>L’orangerie et le parc</h3><p>L’orangerie rappelle les premiers agrumes cultivés en France ; le parc s’étage sur le coteau, au-dessus de la vallée de l’Amasse.</p>
    <h3>Le Comptoir des Agrumes</h3><p>Le salon gourmand du domaine, pour une pause pendant la visite.</p>
    <h2 id="horaires">Horaires et tarifs</h2>
    <div class="tbl"><table><thead><tr><th>Période</th><th>Horaires</th></tr></thead><tbody><tr><td>Du 12 décembre 2026 au 3 janvier 2027</td><td>10 h-18 h tous les jours, dernière entrée 17 h 15</td></tr><tr><td>25 décembre et 1er janvier</td><td><strong>Ouvert</strong>, 10 h-18 h</td></tr></tbody></table></div>
    <p>Entrée adulte : 17 €. Tarif réduit : 15 € (personnes à mobilité réduite, demandeurs d’emploi, sur justificatif). Billets sur la <a href="{OFF}billetterie/" rel="noopener">billetterie officielle du Domaine</a>.</p>
    <h2>Accès</h2>
    <ul><li><strong>À pied</strong> : entrée piétonne au 29, allée du Pont Moulin, à Amboise, au pied du château royal.</li><li><strong>En voiture</strong> : parking au 99, avenue Léonard de Vinci, gratuit du 1er mai au 30 septembre.</li><li><strong>En train</strong> : voir <a href="../../chateaux-de-la-loire/amboise/">notre guide d’Amboise</a>, à environ 2 h de Paris.</li></ul>
    <p class="maj">Horaires, tarifs et programme relevés le 20 décembre 2026 sur le <a href="{OFF}" rel="noopener">site officiel du Domaine royal de Château Gaillard</a> ; vérifiez avant de partir.</p>
    <h2>Nos conseils</h2>
    <ul><li>Le 25 décembre et le 1er janvier, c’est la visite à faire à Amboise : le château royal et le Clos Lucé sont fermés.</li><li>Les autres jours, combinez-le avec <a href="../../chateaux-de-la-loire/amboise/">le château royal et le Clos Lucé</a>, tout proches.</li><li>Voir aussi <a href="../../idees/chateaux-de-la-loire-25-decembre-1er-janvier/">les châteaux de la Loire ouverts le 25 décembre et le 1er janvier</a>.</li></ul>''',
'en': lambda c: f'''
    <p>Just below the royal château of Amboise, Château Gaillard is the pleasure palace that Charles VIII had built, together with its gardens, by Dom Pacello and Fra Giocondo of Verona. In 1500, Louis XII gave the estate the title of “King’s Gardens”. The estate calls itself “the most Italian of the Loire châteaux”.</p>
    <p>Dom Pacello, an Italian gardener who served Charles VIII, Louis XII and Francis I, died in Amboise in 1534. The estate presents him as the monk who brought the orange to France, hence its orangery and citrus trees.</p>
    <h2 id="christmas">Christmas at Château Gaillard</h2>
    <p>From 12 December 2026 to 3 January 2027, the estate opens every day from 10 am to 6 pm, last entry 5:15 pm. It is open on Christmas Day and New Year’s Day, when the royal château of Amboise and the Clos Lucé are both closed.</p>
    <p>The cardinal’s dining room, the Unicorn Grand Salon and Mary Stuart’s bedroom are decorated. Children get a riddle trail and the bears’ snack in the historic kitchen.</p>
    {CSS}<div class="gl-grid">{fig('gaillard-salon','A drawing room at Château Gaillard decorated for Christmas, with a tall tree and a stone fireplace','A drawing room and its tall tree.',c['cg'])}{fig('gaillard-chambre','A carved four-poster bed decorated with garlands and red bows','A historic bedroom, dressed for the holidays.',c['cg'])}{fig('gaillard-table','A candlelit Christmas table with golden reindeer','The candlelit Christmas table.',c['cg'])}{fig('gaillard-cuisine','The historic kitchen with its copper pans and Christmas decorations','The historic kitchen, home of the bears’ snack.',c['cg'])}</div>
    <h3>A gift idea: the Écrin des Orangers</h3>
    <p>The estate sells an €85 gift voucher for two: two entries, a one-hour private guided tour and an hour’s break at the Comptoir des Agrumes (cake, seasonal drink, tasting of the estate’s products). The visit must be booked at least 15 days ahead, by email with the estate.</p>
    <h2>What to see</h2>
    <h3>The château</h3><p>The Renaissance rooms and Mary Stuart’s bedroom; she is one of the eleven historic figures linked to the estate, with Charles VIII, Anne of Brittany, Louis XII, Francis I and Catherine de’ Medici.</p>
    <h3>The King’s Gardens and the Pacello gardens</h3><p>Dom Pacello laid out geometric embroidered beds of bay, thyme, sage, lavender and butcher’s broom rather than box.</p>
    <h3>The orangery and the park</h3><p>The orangery recalls the first citrus trees grown in France; the park climbs the hillside above the Amasse valley.</p>
    <h3>The Comptoir des Agrumes</h3><p>The estate’s tea room, for a break during your visit.</p>
    <h2 id="hours">Hours and prices</h2>
    <div class="tbl"><table><thead><tr><th>Period</th><th>Hours</th></tr></thead><tbody><tr><td>12 December 2026 to 3 January 2027</td><td>10 am-6 pm daily, last entry 5:15 pm</td></tr><tr><td>Christmas Day and New Year’s Day</td><td><strong>Open</strong>, 10 am-6 pm</td></tr></tbody></table></div>
    <p>Adults €17. Reduced rate €15 (people with reduced mobility, job seekers, with proof). Tickets on the <a href="{OFF}billetterie/" rel="noopener">estate’s official ticket page</a> (in French).</p>
    <h2>Getting there</h2>
    <ul><li><strong>On foot</strong>: pedestrian entrance at 29 allée du Pont Moulin, Amboise, below the royal château.</li><li><strong>By car</strong>: car park at 99 avenue Léonard de Vinci, free from 1 May to 30 September.</li><li><strong>By train</strong>: see <a href="../../loire-valley/amboise/">our Amboise guide</a>, about 2 hours from Paris.</li></ul>
    <p class="maj">Hours, prices and programme checked on 20 December 2026 on the <a href="{OFF}" rel="noopener">official website of the Royal Estate of Château Gaillard</a>; check before you go.</p>
    <h2>Our tips</h2>
    <ul><li>On Christmas Day and New Year’s Day this is the visit to make in Amboise: the royal château and the Clos Lucé are closed.</li><li>On other days, combine it with <a href="../../loire-valley/amboise/">the royal château and the Clos Lucé</a>, close by.</li><li>See also <a href="../../ideas/loire-chateaux-christmas-day-new-years-day/">Loire châteaux open on Christmas Day and New Year’s Day</a>.</li></ul>'''
}

FAQ = {
'fr': [('Château Gaillard est-il ouvert le 25 décembre ?','Oui : de 10 h à 18 h, dernière entrée à 17 h 15, comme tous les jours du 12 décembre 2026 au 3 janvier 2027. Il est aussi ouvert le 1er janvier.'),
       ('Combien coûte la visite de Château Gaillard ?','17 € pour un adulte, 15 € en tarif réduit (personnes à mobilité réduite, demandeurs d’emploi, sur justificatif).'),
       ('Où se garer pour visiter Château Gaillard ?','Le parking du domaine est au 99, avenue Léonard de Vinci, à Amboise ; il est gratuit du 1er mai au 30 septembre. L’entrée piétonne est au 29, allée du Pont Moulin.'),
       ('Qui a créé les jardins de Château Gaillard ?','Dom Pacello, jardinier italien au service de Charles VIII, Louis XII et François Ier. En 1500, Louis XII donna au domaine le titre de « Jardins du Roy ».')],
'en': [('Is Château Gaillard open on Christmas Day?','Yes: 10 am to 6 pm, last entry 5:15 pm, as every day from 12 December 2026 to 3 January 2027. It is also open on New Year’s Day.'),
       ('How much does Château Gaillard cost?','€17 for adults, €15 reduced rate (people with reduced mobility, job seekers, with proof).'),
       ('Where do I park for Château Gaillard?','The estate’s car park is at 99 avenue Léonard de Vinci, Amboise, free from 1 May to 30 September. The pedestrian entrance is at 29 allée du Pont Moulin.'),
       ('Who created the gardens of Château Gaillard?','Dom Pacello, an Italian gardener who served Charles VIII, Louis XII and Francis I. In 1500 Louis XII gave the estate the title of “King’s Gardens”.')]
}
FICHE = {'fr':'<dl><div><dt>Horaires</dt><dd>10 h – 18 h jusqu’au 3 janvier</dd></div><div><dt>25 déc. et 1er janv.</dt><dd>Ouvert</dd></div><div><dt>Prix</dt><dd>17 €, réduit 15 €</dd></div><div><dt>Pour qui</dt><dd>Familles, amateurs de jardins</dd></div></dl>',
         'en':'<dl><div><dt>Hours</dt><dd>10 am – 6 pm until 3 January</dd></div><div><dt>25 Dec and 1 Jan</dt><dd>Open</dd></div><div><dt>Price</dt><dd>€17, reduced €15</dd></div><div><dt>Best for</dt><dd>Families, garden lovers</dd></div></dl>'}

def build(lang):
    c = L[lang]; root = c['root']; s = open(f"{root}/{c['tpl']}").read()
    url = c['dom'] + '/' + c['path']; turl = re.search(r'<link rel="canonical" href="([^"]+)">', s).group(1)
    T = html.escape(c['title']) + ' | Clic&amp;Site'; D = html.escape(c['desc'])
    s = re.sub(r'<title>.*?</title>', f'<title>{T}</title>', s, 1)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{D}">', s, 1)
    s = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{T}">', s, 1)
    s = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{D}">', s, 1)
    s = s.replace(turl, url)
    # hreflang : remplacer l'URL de l'autre langue
    oth = re.search(r'hreflang="%s" href="([^"]+)"' % ('en' if lang == 'fr' else 'fr'), s).group(1)
    s = s.replace(oth, c['other'])
    s = s.replace('/assets/og/amboise.jpg', '/assets/og/gaillard.jpg')
    # JSON-LD : on garde Breadcrumb + Article, on retire le reste et on réécrit
    s = re.sub(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "(FAQPage|TouristAttraction|LandmarksOrHistoricalBuildings|Place)".*?</script>\n?', '', s, flags=re.S)
    home = c['dom'] + '/'; hubu = c['dom'] + '/' + c['hub'] + '/'
    hubn = 'Châteaux de la Loire' if lang == 'fr' else 'Loire Valley'
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Accueil" if lang == 'fr' else "Home", "item": home},
        {"@type": "ListItem", "position": 2, "name": hubn, "item": hubu},
        {"@type": "ListItem", "position": 3, "name": c['crumb'], "item": url}]}
    s = re.sub(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "BreadcrumbList".*?</script>', '<script type="application/ld+json">' + json.dumps(bc, ensure_ascii=False) + '</script>', s, 1, flags=re.S)
    art = {"@context": "https://schema.org", "@type": "Article", "headline": c['h1'], "description": c['desc'], "url": url, "mainEntityOfPage": url, "inLanguage": lang,
           "datePublished": DATE, "dateModified": DATE,
           "author": {"@type": "Organization", "name": "Clic&Site", "url": home, "logo": {"@type": "ImageObject", "url": home + "assets/favicon-192.png"}},
           "publisher": {"@type": "Organization", "name": "Clic&Site", "url": home, "logo": {"@type": "ImageObject", "url": home + "assets/favicon-192.png"}},
           "image": home + "assets/og/gaillard.jpg"}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ[lang]]}
    s = re.sub(r'<script type="application/ld\+json" id="ld-article">.*?</script>', '<script type="application/ld+json">' + json.dumps(faq, ensure_ascii=False) + '</script>\n<script type="application/ld+json" id="ld-article">' + json.dumps(art, ensure_ascii=False) + '</script>', s, 1, flags=re.S)
    # langues dans l'en-tête
    s = re.sub(r'(<div class="langs"[^>]*>.*?href=")[^"]+(")', lambda m: m.group(1) + c['other'] + m.group(2), s, 1, flags=re.S)
    # héros
    s = re.sub(r'<picture><source type="image/webp" srcset="[^"]*amboise[^"]*" sizes="100vw"><img class="post__img"[^>]*></picture>',
               f'<picture><source type="image/webp" srcset="../../assets/photos/gaillard-960.webp 960w, ../../assets/photos/gaillard-1280.webp 1280w, ../../assets/photos/gaillard.webp 1920w" sizes="100vw"><img class="post__img" src="../../assets/photos/gaillard.jpg" srcset="../../assets/photos/gaillard-960.jpg 960w, ../../assets/photos/gaillard-1280.jpg 1280w, ../../assets/photos/gaillard.jpg 1920w" sizes="100vw" alt="{html.escape(c["alt_hero"])}" fetchpriority="high"></picture>', s, 1)
    s = re.sub(r'<h1 class="post__title">.*?</h1>', f'<h1 class="post__title">{html.escape(c["h1"])}</h1>', s, 1)
    s = re.sub(r'<p class="post__lead">.*?</p>', f'<p class="post__lead">{html.escape(c["lead"])}</p>', s, 1)
    s = re.sub(r'<p class="post__cta">.*?</p>\n?', '', s, 1)
    s = re.sub(r'<p class="credit">.*?</p>', f'<p class="credit">{c["credit"]}</p>', s, 1)
    s = re.sub(r'(<li aria-current="page">).*?(</li>)', r'\g<1>' + c['crumb'] + r'\g<2>', s, 1)
    s = re.sub(r'(<p class="byline wrap">.*?·) [^<]*(</p>)', r'\1 ' + c['updated'] + r'\2', s, 1)
    # article : intro..avant la section réserver
    a0 = s.index('<article class="prose">') + len('<article class="prose">'); b0 = s.index('<section class="book"', a0)
    s = s[:a0] + BODY[lang](c) + '\n    ' + s[b0:]
    s = s.replace('Réserver Amboise', 'Réserver autour d’Amboise').replace('Book Amboise', 'Book around Amboise')
    # textes après la section réserver jusqu'à la FAQ : retirer
    e0 = s.index('</section>', s.index('<section class="book"')) + len('</section>'); f0 = s.index('<h2>', e0)
    s = s[:e0] + '\n' + s[f0:]
    faqh = ''.join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in FAQ[lang])
    s = re.sub(r'<div class="faq">.*?</div>\n  </article>', f'<div class="faq">{faqh}</div>\n  </article>', s, 1, flags=re.S)
    s = re.sub(r'(<aside class="fiche"[^>]*>\s*<h2[^>]*>[^<]*</h2>\s*)<dl>.*?</dl>', r'\1' + FICHE[lang], s, 1, flags=re.S)
    # barre collante : garder (lien partenaire Amboise existant). cmp
    out = f"{root}/{c['path']}index.html"; import os; os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w').write(s); print('écrit', out, len(c['title']), len(c['desc']))

for lg in ('fr', 'en'): build(lg)
