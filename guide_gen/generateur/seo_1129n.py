"""Nuit du 29/11/2026 : pages proches de la 1re page (gsc_cibles.md).
Sources : haussmann.galerieslafayette.com (horaires, terrasse, patinoire, Noël) ; cite-sciences.fr (horaires, tarifs, maj 10-11/2026) ;
mairie.mc (Village de Noël 4/12/2026-3/01/2027) + règlement intérieur 2026 de la Mairie (quai Albert-Ier, horaires)."""
import sys, re; sys.path.insert(0,'/tmp/g'); import retitle as R
FR='/home/claude/clicandsite-guide'; EN='/home/claude/clicandsite-guide-en'

def rep(root, path, pairs, n_min=1):
    f=f'{root}/{path}/index.html'; s=open(f).read()
    for a,b in pairs:
        rx='[   ]+'.join(map(re.escape, re.split('[   ]', a)))
        if root==FR: b=R.fr_typo(b)
        s,c=re.subn(rx, lambda m: b, s); assert c>=n_min, (path, a[:60], c)
    open(f,'w').write(s)

def maj(root, path, lang):
    if lang=='fr': rep(root,path,[('Mis à jour le 12 novembre 2026','Mis à jour le 29 novembre 2026')])
    else: rep(root,path,[('Updated 12 November 2026','Updated 29 November 2026')])

# ---------- 1. Galeries Lafayette (« galerie lafayette paris » 21,7 ; « visites galeries lafayette paris haussmann » 13,7)
# Corrections : Noël jusqu'au 3/01/2027 (et non 5/01) ; terrasse fermée au public du 20/11 au 6/01 (accès réservé aux billets patinoire).
GL='paris/galeries-lafayette'
rep(FR,GL,[
 ('du 12 novembre 2026 au 5 janvier 2027','du 12 novembre 2026 au 3 janvier 2027'),
 ('Tout en haut, la terrasse offre une vue gratuite sur',
  'Tout en haut, la terrasse offre le reste de l’année une vue gratuite sur'),
 ('La terrasse panoramique gratuite au sommet du magasin, avec vue sur l’Opéra et la tour Eiffel.',
  'La terrasse panoramique gratuite au sommet du magasin, avec vue sur l’Opéra et la tour Eiffel. Du 20 novembre 2026 au 6 janvier 2027, elle est réservée aux détenteurs d’un billet pour la patinoire.'),
 ('La patinoire du rooftop est ouverte du 24 novembre 2026 au 3 janvier 2027.',
  'La patinoire du rooftop est ouverte du 24 novembre 2026 au 3 janvier 2027 : 16 € dès 15 ans, 7,50 € de 4 à 14 ans, patins compris, billets en ligne (relevé en novembre 2026).'),
 ('Oui, la terrasse panoramique est en accès libre aux heures d’ouverture du magasin.',
  'Oui, la terrasse panoramique est en accès libre aux heures d’ouverture du magasin, sauf du 20 novembre 2026 au 6 janvier 2027 : pendant la patinoire de Noël, seuls les détenteurs d’un billet patinoire (16 € adulte, 7,50 € enfant) y accèdent.'),
 ('<dd>Entrée et rooftop gratuits</dd>','<dd>Entrée gratuite ; rooftop gratuit hors période de la patinoire</dd>'),
])
R.apply(FR,GL,"Galeries Lafayette Haussmann : horaires et Noël 2026",
 "Galeries Lafayette Haussmann : ouvert de 10 h à 20 h 30 (dimanche 11 h-20 h), entrée libre, coupole de 1912, Noël jusqu’au 3 janvier 2027, patinoire du rooftop.",'fr')
R.add_faq(FR,GL,"Comment visiter les Galeries Lafayette Haussmann ?",
 "L’entrée est libre aux heures d’ouverture, de 10 h à 20 h 30 du lundi au samedi et de 11 h à 20 h le dimanche : la coupole se voit depuis les balcons et la passerelle de verre. En période de Noël, le magasin propose aussi des visites guidées patrimoniales payantes (18 € adulte, 8 € enfant) en dehors des heures d’ouverture. Relevé en novembre 2026.",'fr',after_first=False)
maj(FR,GL,'fr')

rep(EN,GL,[
 ('from 12 November 2026 to 5 January 2027','from 12 November 2026 to 3 January 2027'),
 ('Right at the top, the terrace offers a free view of','Right at the top, the terrace usually offers a free view of'),
 ('The free panoramic terrace at the top of the store, with views of the Opéra and the',
  'The free panoramic terrace at the top of the store (reserved for ice-rink ticket holders from 20 November 2026 to 6 January 2027), with views of the Opéra and the'),
 ('The rooftop ice rink is open from 24 November 2026 to 3 January 2027.',
  'The rooftop ice rink is open from 24 November 2026 to 3 January 2027: €16 from age 15, €7.50 for ages 4 to 14, skates included, tickets online (checked in November 2026).'),
 ('Yes, the panoramic terrace is free to visit during store opening hours.',
  'Yes, the panoramic terrace is free to visit during store opening hours, except from 20 November 2026 to 6 January 2027: while the Christmas ice rink is on, only rink ticket holders (€16 adult, €7.50 child) can go up.'),
 ('<dd>Free entry and rooftop</dd>','<dd>Free entry; rooftop free outside the ice-rink season</dd>'),
])
R.apply(EN,GL,"Galeries Lafayette Haussmann: Hours, Dome, Christmas 2026",
 "Galeries Lafayette Haussmann: open 10am to 8.30pm (Sunday 11am-8pm), free entry, the 1912 glass dome, Christmas until 3 January 2027 and the rooftop ice rink.",'en')
R.add_faq(EN,GL,"How do you visit Galeries Lafayette Haussmann?",
 "Entry is free during opening hours, 10am to 8.30pm Monday to Saturday and 11am to 8pm on Sunday: see the dome from the balconies and the glass walkway. Over Christmas the store also runs paid heritage tours (€18 adult, €8 child) outside opening hours. Checked in November 2026.",'en',after_first=False)
maj(EN,GL,'en')

# ---------- 2. La Villette (« la villette » 22 imp, pos 29,1)
LV='paris/la-villette'
rep(FR,LV,[('<li><strong>Belvédère de la Philharmonie</strong>',
 '<li><strong>Horaires et tarifs de la Cité des sciences</strong> : du mardi au samedi de 9 h 15 à 18 h, le dimanche jusqu’à 19 h (expositions dès 10 h) ; billet expositions 15 € (12 € de 6 à 25 ans, 4 € de 2 à 5 ans, gratuit avant 2 ans), Cité des enfants 15 €, billet combiné 19 €.</li><li><strong>Belvédère de la Philharmonie</strong>')])
R.apply(FR,LV,"La Villette : Cité des sciences, horaires et tarifs 2026",
 "La Villette à Paris : Cité des sciences ouverte du mardi au dimanche dès 9 h 15, fermée le lundi, billet 15 € ; Géode, Philharmonie et parc gratuit.",'fr')
R.add_faq(FR,LV,"Quels sont les horaires et les tarifs de la Cité des sciences ?",
 "Elle ouvre du mardi au samedi de 9 h 15 à 18 h et le dimanche jusqu’à 19 h ; elle est fermée le lundi, le 1er janvier, le 1er mai et le 25 décembre. Le billet expositions coûte 15 € (12 € de 6 à 25 ans, 4 € de 2 à 5 ans), la Cité des enfants 15 € et le billet combiné 19 €. Relevé en novembre 2026 sur le site officiel.",'fr',after_first=False)
maj(FR,LV,'fr')
rep(EN,LV,[('<li><strong>Philharmonie rooftop</strong>',
 '<li><strong>Cité des Sciences hours and prices</strong>: Tuesday to Saturday 9.15am to 6pm, Sunday until 7pm (exhibitions from 10am); exhibitions ticket €15 (€12 for ages 6 to 25, €4 for ages 2 to 5, free under 2), Cité des Enfants €15, combined ticket €19.</li><li><strong>Philharmonie rooftop</strong>')])
R.apply(EN,LV,"La Villette, Paris: Cité des Sciences Hours and Prices",
 "La Villette in Paris: the Cité des Sciences is open Tuesday to Sunday from 9.15am, closed on Mondays, tickets €15; the Géode, Philharmonie and free park.",'en')
R.add_faq(EN,LV,"What are the Cité des Sciences opening hours and prices?",
 "It opens Tuesday to Saturday from 9.15am to 6pm and on Sunday until 7pm; it is closed on Mondays, 1 January, 1 May and 25 December. The exhibitions ticket costs €15 (€12 for ages 6 to 25, €4 for ages 2 to 5), the Cité des Enfants €15 and a combined ticket €19. Checked in November 2026 on the official website.",'en',after_first=False)
maj(EN,LV,'en')

# ---------- 3. Port Hercule (« port hercules » pos 15,5) — village de Noël 2026 (mairie.mc + règlement intérieur 2026)
PH_FR='cote-d-azur/port-hercule'; PH_EN='french-riviera/port-hercule'
rep(FR,PH_FR,[('<li><strong>Grand Prix et Yacht Show</strong>',
 '<li><strong>Village de Noël 2026</strong> : du vendredi 4 décembre 2026 au dimanche 3 janvier 2027 sur le quai Albert-Ier, thème « La Forêt enchantée » ; de 11 h à 22 h 30 (23 h le vendredi et le samedi), jusqu’à 19 h 30 le 24 décembre et jusqu’à 2 h 30 dans la nuit du 31 décembre (Mairie de Monaco).</li><li><strong>Grand Prix et Yacht Show</strong>')])
R.apply(FR,PH_FR,"Port Hercule, Monaco : yachts, Grand Prix, village de Noël",
 "Port Hercule à Monaco : yachts au pied du Rocher, circuit du Grand Prix, la piscine Rainier-III et le village de Noël du 4 décembre 2026 au 3 janvier 2027.",'fr')
R.add_faq(FR,PH_FR,"Quand a lieu le village de Noël du port Hercule ?",
 "Du vendredi 4 décembre 2026 au dimanche 3 janvier 2027, sur le quai Albert-Ier. Il ouvre de 11 h à 22 h 30 (23 h le vendredi et le samedi), ferme à 19 h 30 le 24 décembre et reste ouvert jusqu’à 2 h 30 la nuit du 31 décembre, avant le feu d’artifice du Nouvel An au-dessus du port. Source : Mairie de Monaco, relevé en novembre 2026.",'fr',after_first=False)
maj(FR,PH_FR,'fr')
rep(EN,PH_EN,[('<li><strong>Grand Prix and Yacht Show</strong>',
 '<li><strong>Christmas village 2026</strong>: from Friday 4 December 2026 to Sunday 3 January 2027 on Quai Albert-Ier, theme “La Forêt enchantée”; 11am to 10.30pm (11pm on Fridays and Saturdays), until 7.30pm on 24 December and until 2.30am on New Year’s Eve (Mairie de Monaco).</li><li><strong>Grand Prix and Yacht Show</strong>')])
R.apply(EN,PH_EN,"Port Hercule, Monaco: Yachts, Grand Prix, Christmas Market",
 "Port Hercule in Monaco: yachts below the Rock, the F1 Grand Prix circuit, the Rainier III pool and the Christmas village from 4 December 2026 to 3 January 2027.",'en')
R.add_faq(EN,PH_EN,"When is the Christmas village at Port Hercule?",
 "From Friday 4 December 2026 to Sunday 3 January 2027, on Quai Albert-Ier. It opens 11am to 10.30pm (11pm on Fridays and Saturdays), closes at 7.30pm on 24 December and stays open until 2.30am on New Year’s Eve, before the New Year fireworks over the harbour. Source: Mairie de Monaco, checked in November 2026.",'en',after_first=False)
maj(EN,PH_EN,'en')

# ---------- 4. Où partir en hiver (« ou aller en hiver en france » 25,2 ; « idée vacances hiver france » 23,8) — faits déjà dans la page
OH='idees/ou-partir-en-hiver'
R.apply(FR,OH,"Où aller en hiver en France : idées et dates 2026-2027",
 "Où aller en hiver en France : ski dès le 21 novembre à Val Thorens et Tignes, Noël à Paris et Megève, soleil à Nice et Menton, carnaval en février 2027.",'fr')
R.add_faq(FR,OH,"Où aller en hiver en France ?",
 "Pour skier dès novembre, visez les stations de haute altitude comme Val Thorens et Tignes ; pour l’ambiance de Noël, Paris illuminé, Megève ou Disneyland Paris ; pour le soleil d’hiver, la Côte d’Azur, avec le carnaval de Nice et la fête du Citron à Menton en février 2027.",'fr',after_first=False)
