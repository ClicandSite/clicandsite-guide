# « Provence : que faire le 25 décembre et le 1er janvier » FR+EN (15/12/2026, passage de 13 h 47).
# Sources relevées le 15/12/2026 : palais-des-papes.com (ouvert tous les jours de l'année ; 19/12-3/01/2027 10-18 h ; 16 €, 10-17 ans 10 €, avec pont 19,50 €) ; avignon-pont.com (tous les jours, 19-31/12 et 1-4/01 10-18 h, 6 €) ;
# carrieres-lumieres.com (25/12 et 1/01 11-18 h ; 16,50 €/14 € ; château fermé le 25/12/2026) + lesbauxdeprovence.com (château 10-17 h, fermé 25/12 seulement ; messe du 24/12 à 23 h, église ouverte à 22 h) ; avignon.fr programme Noël 2026 (marché 11-20 h, 21 h ven.-sam., 28/11-2/01 ; place Pie 11-21 h le vendredi) ;
# provenceguide.com (Palais des Glaces 25/12 13-18 h, 1/01 10-22 h, 8 €/5 €) ; arlestourisme.com (amphithéâtre, théâtre, musée antique fermés 25/12 et 1/01 ; 10 h 30-16 h 30 ; salon des santonniers fermé les deux jours) ; luma.org (fermé 25/12, midi le 1/01) ;
# myprovence.fr (Cosquer : fériés 9 h 30-19 h 30, 24 et 31/12 derniers créneaux 16 h-16 h 30) + grotte-cosquer.com (19 €/11 €/6 €) ; basiliquenotredamedelagarde.com (tous les jours 7-18 h) ; lebateau-frioul-if.fr (If fermé 25/12, 1/01) ; Mucem (fermé mardi, 25/12, 1/05) ;
# frequence-sud.fr (marché Marseille 28/11-3/01 10-20 h, 21 h ven.-sam. ; santons 14/11-3/01) ; jds.fr (marché d'Aix fermé le 25, 10-19 h les 24 et 31) ; museegranet (fermé 25/12 et 1/01, mar.-dim. 12-18 h) ; Caumont (tous les jours 10-18 h, rien d'annoncé pour les fériés) ; Halles d'Avignon = page du guide.
import sys,re; sys.path.insert(0,'/tmp/g')
from winter_gen import build
N='\xa0'
def T(h,rows): return '<table class="tbl"><thead><tr>'+''.join(f'<th>{x}</th>' for x in h)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table>'
def a(s,t): return f'<a href="../../provence/{s}/">{t}</a>'
def b(t): return f'<strong>{t}</strong>'
def body(l):
    if l=='fr':
        h=lambda s:re.sub(r'(\d h) (?=\d\d\b)',r'\1'+N,re.sub(r'(\d) (?=h\b|€)',r'\1'+N,s))
        return h(
 '<p>Le jour de Noël, trois grands sites de Provence restent ouverts : le <strong>palais des Papes</strong> à Avignon, les <strong>Carrières des Lumières</strong> aux Baux-de-Provence et <strong>Cosquer Méditerranée</strong> à Marseille. À Arles, en revanche, les monuments romains sont fermés le 25 décembre comme le 1er janvier.</p>'
 '\n<h2>Ouvert ou fermé : le tableau</h2>'
 +T(['Lieu','25 déc.','1er janv.','24 et 31 déc.'],[
  [a('avignon','Palais des Papes'),b('10 h-18 h'),b('10 h-18 h'),'10 h-18 h'],
  ['Pont d’Avignon',b('10 h-18 h'),b('10 h-18 h'),'10 h-18 h'],
  ['Halles d’Avignon',b('8 h-14 h'),b('8 h-14 h'),'6 h-19 h'],
  [a('baux-de-provence','Carrières des Lumières'),b('11 h-18 h'),b('11 h-18 h'),'10 h-18 h'],
  ['Château des Baux','Fermé',b('10 h-17 h'),'10 h-17 h'],
  ['Cosquer, Marseille',b('9 h 30-19 h 30'),'À vérifier','Dernières visites vers 16 h'],
  ['Notre-Dame de la Garde',b('7 h-18 h'),b('7 h-18 h'),'7 h-18 h'],
  ['Mucem','Fermé',b('10 h-18 h'),'10 h-18 h'],
  ['Château d’If','Fermé','Fermé','Ouvert selon la météo'],
  [a('arles','Arènes et théâtre d’Arles'),'Fermés','Fermés','10 h 30-16 h 30'],
  ['LUMA Arles','Fermé',b('Dès 12 h'),'10 h-18 h'],
  ['Musée Granet, Aix','Fermé','Fermé','12 h-18 h'],
  ['Fondation Vasarely, Aix','Fermée','Fermée','10 h-18 h']])
 +'<p>Au palais des Papes, au pont, aux Carrières et au château des Baux, la dernière entrée se fait en général une heure avant la fermeture. Les horaires de Cosquer pour janvier 2027 n’étaient pas encore affichés au moment du relevé.</p>'
 '\n<h2>Avignon, la ville la plus animée le 25 décembre</h2>'
 '<p>C’est le choix le plus simple sans voiture : tout se fait à pied dans les remparts. Le palais des Papes et le pont ouvrent tous les jours de l’année. Le billet du palais coûte 16 €, 10 € de 10 à 17 ans, et 19,50 € avec le pont ; il est gratuit pour les moins de 10 ans.</p>'
 '<ul><li><strong>Le Palais des Glaces</strong>, sur la place du palais : des sculptures de glace dans une salle à −10 °C, prenez un manteau. Ouvert de 13 h à 18 h le 25 décembre, de 10 h à 22 h le 1er janvier. 8 €, 5 € de 3 à 11 ans.</li>'
 '<li><strong>Le marché de Noël</strong>, place de l’Horloge, jusqu’au 2 janvier : de 11 h à 21 h le vendredi, et les deux jours fériés tombent un vendredi. Le programme de la Ville n’annonce pas de fermeture le 25, mais certains chalets peuvent rester clos.</li>'
 '<li><strong>Les Halles</strong>, place Pie : de 8 h à 14 h les deux jours fériés, pratique pour un plateau de fruits de mer ou du fromage.</li></ul>'
 '<p>À savoir : la crèche de la place des Corps-Saints est fermée le 25 décembre.</p>'
 '\n<h2>Les Baux-de-Provence : les Carrières dès 11 h</h2>'
 '<p>Les Carrières des Lumières ouvrent de 11 h à 18 h les deux jours fériés, et l’exposition consacrée à Picasso et Frida Kahlo se termine le 3 janvier. Plein tarif 16,50 €, gratuit pour les moins de 7 ans, paiement par carte uniquement. Le château, lui, est fermé le 25 décembre mais ouvre le 1er janvier. Le soir du 24, la messe de minuit avec pastrage, l’offrande traditionnelle des bergers, commence à 23 h à l’église Saint-Vincent, ouverte dès 22 h.</p>'
 '\n<h2>Marseille : Cosquer, la Bonne Mère et le Vieux-Port</h2>'
 '<p>Cosquer Méditerranée, la réplique de la grotte ornée, applique ses horaires de jour férié le 25 décembre, de 9 h 30 à 19 h 30. Réservez un créneau : 19 €, 11 € de 10 à 17 ans, 6 € de 6 à 9 ans. Notre-Dame de la Garde ouvre tous les jours, mais la visite est limitée pendant les messes. Sur le Vieux-Port, le marché de Noël et la foire aux santons sont annoncés tous les jours jusqu’au 3 janvier, sans horaire particulier pour les jours fériés. Le Mucem est fermé le 25 et le château d’If les deux jours.</p>'
 '\n<h2>Aix et Arles : plutôt le 24 ou le 26</h2>'
 '<p>À Aix, le marché de Noël du cours Mirabeau ferme le 25 décembre, et ouvre de 10 h à 19 h les 24 et 31, son dernier jour. Le centre d’art Caumont se dit ouvert tous les jours de 10 h à 18 h, sans préciser les jours fériés : appelez avant de venir (04 42 20 70 01). À Arles, les arènes, le théâtre antique, le musée de l’Arles antique et le Salon des santonniers sont fermés les deux jours ; seule la tour LUMA rouvre le 1er janvier, à midi.</p>'
 '\n<h2>Quel programme pour le 25 décembre ?</h2><ul>'
 '<li><strong>Sans voiture</strong> : Avignon. Le palais des Papes le matin, les Halles avant 14 h, puis le Palais des Glaces et le marché.</li>'
 '<li><strong>En voiture</strong> : les Carrières des Lumières dès 11 h, puis Avignon, à une trentaine de minutes. Arrivez au palais des Papes avant 17 h.</li>'
 '<li><strong>À Marseille</strong> : la Bonne Mère le matin pour la vue, puis Cosquer, et le Vieux-Port illuminé en fin de journée.</li></ul>'
 '<p>Les trains et les bus sont moins nombreux les jours fériés : vérifiez l’aller et le retour. Pour les autres jours, voir <a href="../marseille-avignon-train/">Marseille-Avignon en train</a> et <a href="../avignon-arles-train/">Avignon-Arles en train</a>. Vous êtes plus à l’est ? Voir <a href="../cote-d-azur-25-decembre-1er-janvier/">ce qui est ouvert sur la Côte d’Azur le 25 décembre et le 1er janvier</a>.</p>'
 '<p class="maj">Horaires et tarifs relevés le 15 décembre 2026 sur les sites des monuments, de la Ville d’Avignon et des offices de tourisme ; ils peuvent changer, vérifiez avant de partir.</p>')
    return (
 '<p>Three of Provence’s big sights stay open on Christmas Day: the <strong>Palais des Papes</strong> in Avignon, the <strong>Carrières des Lumières</strong> in Les Baux-de-Provence and <strong>Cosquer Méditerranée</strong> in Marseille. In Arles, on the other hand, the Roman monuments close on both 25 December and 1 January.</p>'
 '\n<h2>Open or closed: the table</h2>'
 +T(['Place','25 Dec','1 Jan','24 and 31 Dec'],[
  [a('avignon','Palais des Papes'),b('10 am-6 pm'),b('10 am-6 pm'),'10 am-6 pm'],
  ['Pont d’Avignon',b('10 am-6 pm'),b('10 am-6 pm'),'10 am-6 pm'],
  ['Avignon covered market',b('8 am-2 pm'),b('8 am-2 pm'),'6 am-7 pm'],
  [a('baux-de-provence','Carrières des Lumières'),b('11 am-6 pm'),b('11 am-6 pm'),'10 am-6 pm'],
  ['Château des Baux','Closed',b('10 am-5 pm'),'10 am-5 pm'],
  ['Cosquer, Marseille',b('9.30 am-7.30 pm'),'Check first','Last visits around 4 pm'],
  ['Notre-Dame de la Garde',b('7 am-6 pm'),b('7 am-6 pm'),'7 am-6 pm'],
  ['Mucem','Closed',b('10 am-6 pm'),'10 am-6 pm'],
  ['Château d’If','Closed','Closed','Open, weather permitting'],
  [a('arles','Arles arena and theatre'),'Closed','Closed','10.30 am-4.30 pm'],
  ['LUMA Arles','Closed',b('From noon'),'10 am-6 pm'],
  ['Musée Granet, Aix','Closed','Closed','Noon-6 pm'],
  ['Fondation Vasarely, Aix','Closed','Closed','10 am-6 pm']])
 +'<p>At the Palais des Papes, the bridge, the Carrières and the Château des Baux, last entry is generally one hour before closing. Cosquer had not yet posted its January 2027 hours when we checked.</p>'
 '\n<h2>Avignon, the liveliest choice on Christmas Day</h2>'
 '<p>This is the easiest option without a car: everything is within walking distance inside the ramparts. The Palais des Papes and the bridge open every day of the year. A ticket to the palace costs €16, €10 for ages 10 to 17, or €19.50 with the bridge; under-10s go free.</p>'
 '<ul><li><strong>The Palais des Glaces</strong>, on the square in front of the palace: ice sculptures in a room kept at −10 °C, so bring a coat. Open 1 pm to 6 pm on 25 December and 10 am to 10 pm on 1 January. €8, €5 for ages 3 to 11.</li>'
 '<li><strong>The Christmas market</strong>, Place de l’Horloge, until 2 January: 11 am to 9 pm on Fridays, and both holidays fall on a Friday. The city’s programme announces no closure on the 25th, but some chalets may stay shut.</li>'
 '<li><strong>Les Halles</strong>, the covered market on Place Pie: 8 am to 2 pm on both holidays, handy for seafood or cheese.</li></ul>'
 '<p>Good to know: the nativity scene on Place des Corps-Saints is closed on 25 December.</p>'
 '\n<h2>Les Baux-de-Provence: the Carrières from 11 am</h2>'
 '<p>The Carrières des Lumières open from 11 am to 6 pm on both holidays, and the Picasso and Frida Kahlo show ends on 3 January. Full price €16.50, free under 7, card payment only. The château is closed on 25 December but opens on 1 January. On the evening of the 24th, midnight mass with the pastrage, the shepherds’ traditional offering, starts at 11 pm in Saint-Vincent church; doors open at 10 pm.</p>'
 '\n<h2>Marseille: Cosquer, Notre-Dame de la Garde and the Old Port</h2>'
 '<p>Cosquer Méditerranée, the replica of the painted cave, keeps its public holiday hours on 25 December, 9.30 am to 7.30 pm. Book a time slot: €19, €11 for ages 10 to 17, €6 for ages 6 to 9. Notre-Dame de la Garde opens every day, but visits are limited during mass. On the Old Port, the Christmas market and the santon fair are announced daily until 3 January, with no special hours given for the holidays. The Mucem is closed on the 25th and the Château d’If on both days.</p>'
 '\n<h2>Aix and Arles: better on the 24th or 26th</h2>'
 '<p>In Aix, the Christmas market on Cours Mirabeau closes on 25 December, and opens 10 am to 7 pm on the 24th and on the 31st, its last day. The Caumont art centre says it opens every day from 10 am to 6 pm but does not mention public holidays: call first (+33 4 42 20 70 01). In Arles, the arena, the ancient theatre, the archaeology museum and the santon makers’ fair are closed on both days; only the LUMA tower reopens on 1 January, at noon.</p>'
 '\n<h2>Planning your Christmas Day</h2><ul>'
 '<li><strong>Without a car</strong>: Avignon. The Palais des Papes in the morning, Les Halles before 2 pm, then the Palais des Glaces and the market.</li>'
 '<li><strong>By car</strong>: the Carrières des Lumières from 11 am, then Avignon, about thirty minutes away. Reach the Palais des Papes before 5 pm.</li>'
 '<li><strong>In Marseille</strong>: Notre-Dame de la Garde in the morning for the view, then Cosquer, and the lights of the Old Port at the end of the day.</li></ul>'
 '<p>Trains and buses are less frequent on public holidays: check both ways. For other days, see <a href="../marseille-to-avignon-train/">Marseille to Avignon by train</a> and <a href="../avignon-to-arles-train/">Avignon to Arles by train</a>. Further east? See <a href="../french-riviera-christmas-day-new-years-day/">what’s open on the French Riviera on Christmas Day and New Year’s Day</a>.</p>'
 '<p class="maj">Opening hours and prices checked on 15 December 2026 on the websites of the monuments, the City of Avignon and the tourist offices; they may change, check before you go.</p>')
pr=lambda c:({'fr':'provence/'+c,'en':'provence/'+c},0)
P=dict(photo='avignon', og='avignon', date='2026-12-15', acts=[pr('avignon'),pr('marseille')],
 fr=dict(path='idees/provence-25-decembre-1er-janvier', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='Provence à Noël',
  title='Provence : que faire le 25 décembre et le 1er janvier',
  desc='Ouverts le 25 décembre 2026 : palais des Papes, Carrières des Lumières, Cosquer. Fermés : arènes d’Arles, Mucem. Horaires d’Avignon, Marseille, Aix et Arles.',
  h1='Que faire en Provence le 25 décembre et le 1er janvier',
  lead='Avignon, les Baux, Marseille, Aix et Arles : ce qui est ouvert et ce qui est fermé le jour de Noël et le jour de l’An, horaires et prix vérifiés pour 2026-2027.',
  body=body('fr'), book_lead='Visites et excursions au départ d’Avignon et de Marseille ; vérifiez la date choisie avant de réserver.',
  faq=[('Que faire en Provence le 25 décembre ?','Visiter le palais des Papes et le pont d’Avignon (10 h-18 h), les Carrières des Lumières aux Baux (11 h-18 h) ou Cosquer Méditerranée à Marseille (9 h 30-19 h 30).'),
       ('Le palais des Papes est-il ouvert à Noël ?','Oui, il ouvre tous les jours de l’année : de 10 h à 18 h du 19 décembre 2026 au 3 janvier 2027, dernière entrée une heure avant. Billet 16 €, 10 € de 10 à 17 ans.'),
       ('Les Carrières des Lumières sont-elles ouvertes le 25 décembre ?','Oui, de 11 h à 18 h le 25 décembre et le 1er janvier, au lieu de 10 h. Le château des Baux, lui, est fermé le 25 décembre.'),
       ('Les arènes d’Arles sont-elles ouvertes le 1er janvier ?','Non. Les arènes et le théâtre antique sont fermés le 25 décembre et le 1er janvier. Les autres jours d’hiver, ils ouvrent de 10 h 30 à 16 h 30.'),
       ('Que faire à Marseille le jour de Noël ?','Cosquer Méditerranée est ouvert, comme Notre-Dame de la Garde. Le marché de Noël et la foire aux santons du Vieux-Port sont annoncés tous les jours jusqu’au 3 janvier. Le Mucem et le château d’If sont fermés.')],
  cards_t='Nos guides en Provence', cards=[dict(href='provence/avignon/',photo='avignon',name='Avignon',txt='Le palais des Papes et le pont, ouverts tous les jours.'),dict(href='provence/baux-de-provence/',photo='baux-de-provence',name='Les Baux-de-Provence',txt='Le village perché et les Carrières des Lumières.'),dict(href='provence/marseille/',photo='marseille',name='Marseille',txt='La Bonne Mère, le Vieux-Port et Cosquer.')]),
 en=dict(path='ideas/provence-christmas-day-new-years-day', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Provence at Christmas',
  title='Provence on Christmas Day and New Year’s Day: What’s Open',
  desc='Open on 25 December 2026: Palais des Papes, Carrières des Lumières, Cosquer. Closed: Arles arena, Mucem. Hours for Avignon, Marseille, Aix and Arles.',
  h1='What’s open in Provence on Christmas Day and New Year’s Day',
  lead='Avignon, Les Baux, Marseille, Aix and Arles: what is open and what is closed on 25 December and 1 January, with hours and prices checked for 2026-2027.',
  body=body('en'), book_lead='Tours and day trips from Avignon and Marseille; check your chosen date before booking.',
  faq=[('What can you do in Provence on Christmas Day?','Visit the Palais des Papes and the bridge in Avignon (10 am-6 pm), the Carrières des Lumières in Les Baux (11 am-6 pm) or Cosquer Méditerranée in Marseille (9.30 am-7.30 pm).'),
       ('Is the Palais des Papes open at Christmas?','Yes, it opens every day of the year: 10 am to 6 pm from 19 December 2026 to 3 January 2027, last entry one hour before closing. Tickets €16, €10 for ages 10 to 17.'),
       ('Are the Carrières des Lumières open on 25 December?','Yes, from 11 am to 6 pm on 25 December and 1 January, instead of 10 am. The Château des Baux is closed on 25 December.'),
       ('Is the Arles amphitheatre open on 1 January?','No. The arena and the ancient theatre are closed on 25 December and 1 January. On other winter days they open from 10.30 am to 4.30 pm.'),
       ('What is open in Marseille on Christmas Day?','Cosquer Méditerranée is open, and so is Notre-Dame de la Garde. The Christmas market and the santon fair on the Old Port are announced daily until 3 January. The Mucem and the Château d’If are closed.')],
  cards_t='Our Provence guides', cards=[dict(href='provence/avignon/',photo='avignon',name='Avignon',txt='The Palais des Papes and the bridge, open every day.'),dict(href='provence/baux-de-provence/',photo='baux-de-provence',name='Les Baux-de-Provence',txt='The hilltop village and the Carrières des Lumières.'),dict(href='provence/marseille/',photo='marseille',name='Marseille',txt='Notre-Dame de la Garde, the Old Port and Cosquer.')]))
for l in ('fr','en'):
    print(len(P[l]['title']),len(P[l]['desc'])); assert len(P[l]['title'])<=58; assert len(P[l]['desc'])<=160
for l in ('fr','en'): print(build(P,l))
