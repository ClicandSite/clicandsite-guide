# « Châteaux de la Loire ouverts le 25 décembre et le 1er janvier » FR+EN (15/12/2026, passage de 7 h 47).
# Sources relevées le 15/12/2026 : chenonceau.com (opening-times 2026 : 19-25/12 9 h 30-18 h, 26-31/12 9 h 30-18 h 30, « open everyday, all year long » ; tarifs 2026 :
# 19 €/24 € audioguide, 7-18 ans 15 €/20 €, gratuit < 7 ans ; agenda Noël : nocturnes 23 et 30/12 jusqu'à 22 h) + onivapp.com màj 1/12 (heures = dernier accès) ;
# chateau-cheverny.fr (365 j/an, Noël 28/11-10/01, spectacle équestre 15 h les 25/12 et 1/01, 8 € ; 15,50 €, 16 € en 2027) ;
# tourainevaldeloire.com fiche Langeais (25/12 et 1/01 14 h-17 h, dernière entrée 1 h avant, 12 €/7 €) + chateau-de-langeais.com (gare à 5 min) ;
# chateauvillandry.fr (fermé 25/12 ; château + jardins 1-3/01 9 h 30-17 h 30, château fermé dès le 4/01) ; chambord.org (fermé 25/12 et 1/01, 16 h les 24 et 31) ;
# chateau-amboise.com (19-24, 26-31/12, 2-3/01 9-17 h) ; vinci-closluce.com (9-18 h, janv. 10-18 h) ; domaine-chaumont.fr (10 h-17 h 30, 16 €) ;
# azay-le-rideau.fr (16 h 15 les 24 et 31) ; citeroyaleloches.fr ; forteressechinon.fr ; Blois : page du guide (relevé déc. 2026).
import sys,re; sys.path.insert(0,'/tmp/g')
from winter_gen import build
N='\xa0'
def T(h,rows):
    # 24 et 31 regroupés en dernière colonne (tient sur mobile)
    h=[h[0],h[2],h[4],h[1]+(' / ' )+h[3]]; h={'24 décembre / 31 décembre':['Château','25 déc.','1er janv.','24 et 31 déc.'],'24 December / 31 December':['Château','25 Dec','1 Jan','24 and 31 Dec']}[h[3]]
    X={'9 h 30-18 h 30':'9 h 30-18 h (18 h 30 le 31)','9.30 am-6.30 pm':'9.30 am-6 pm (6.30 pm on the 31st)'}
    rows=[[r[0],r[2],r[4],X.get(r[3],r[3])] for r in rows]
    return '<table class="tbl"><thead><tr>'+''.join(f'<th>{x}</th>' for x in h)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table>'
U={'fr':'../../chateaux-de-la-loire/','en':'../../loire-valley/'}
def a(l,s,t): return f'<a href="{U[l]}{s}/">{t}</a>'
def body(l):
    if l=='fr':
        h=lambda s:re.sub(r'(\d h) (?=\d\d\b)',r'\1'+N,re.sub(r'(\d) (?=h\b|€)',r'\1'+N,s))
        return h(
 '<p>La plupart des châteaux de la Loire ferment le jour de Noël et le jour de l’An, Chambord et Amboise compris. Mais trois grands châteaux ouvrent le <strong>25 décembre</strong> : Chenonceau, Cheverny et Langeais. Le <strong>1er janvier</strong>, Villandry s’ajoute à la liste.</p>'
 '\n<h2>Ouvert ou fermé : le tableau</h2>'
 +T(['Château','24 décembre','25 décembre','31 décembre','1er janvier'],[
  [a(l,'chenonceau','Chenonceau'),'9 h 30-18 h','<strong>9 h 30-18 h</strong>','9 h 30-18 h 30','<strong>Ouvert</strong>'],
  [a(l,'cheverny','Cheverny'),'Ouvert dès 10 h','<strong>Ouvert dès 10 h</strong>','Ouvert dès 10 h','<strong>Ouvert dès 10 h</strong>'],
  ['Langeais','Ouvert','<strong>14 h-17 h</strong>','Ouvert','<strong>14 h-17 h</strong>'],
  [a(l,'villandry','Villandry'),'9 h 30-17 h 30','Fermé','9 h 30-17 h 30','<strong>9 h 30-17 h 30</strong>'],
  [a(l,'chambord','Chambord'),'Ferme à 16 h','Fermé','Ferme à 16 h','Fermé'],
  [a(l,'amboise','Amboise, château royal'),'9 h-17 h','Fermé','9 h-17 h','Fermé'],
  [a(l,'amboise','Clos Lucé'),'9 h-18 h','Fermé','9 h-18 h','Fermé'],
  [a(l,'chaumont-sur-loire','Chaumont-sur-Loire'),'10 h-17 h 30','Fermé','10 h-17 h 30','Fermé'],
  [a(l,'blois','Blois'),'Ouvert','Fermé','Ouvert','Fermé'],
  ['Azay-le-Rideau','Ferme à 16 h 15','Fermé','Ferme à 16 h 15','Fermé'],
  ['Loches et Chinon','Ouverts','Fermés','Ouverts','Fermés']])
 +'<p>À Chenonceau, l’heure de fin est celle du dernier accès ; au château royal d’Amboise, celle de la billetterie. « Ouvert » sans horaire : le château n’annonce pas d’heure particulière pour ce jour-là, vérifiez la veille.</p>'
 '\n<h2>Les trois châteaux ouverts le 25 décembre</h2>'
 '<h3>Chenonceau</h3><p>Le château sur le Cher est ouvert tous les jours de l’année. Du 19 au 25 décembre, on y entre de 9 h 30 à 18 h, et les salles sont décorées pour Noël jusqu’au 3 janvier. Billet 2026 : 19 € avec le dépliant de visite, 15 € de 7 à 18 ans, gratuit pour les moins de 7 ans. Deux nocturnes sont prévues, les mercredis 23 et 30 décembre, jusqu’à 22 h.</p>'
 '<h3>Cheverny</h3><p>Le modèle du château de Moulinsart ouvre 365 jours par an. Les 25 décembre et 1er janvier, un spectacle équestre de 45 minutes est donné à 15 h (8 € par personne dès 3 ans, en plus de l’entrée). Les décors de Noël, dont un sapin de 30 mètres sur la pelouse, restent jusqu’au 10 janvier, et la façade s’illumine à la tombée de la nuit. Château et jardins : 15,50 €, 16 € en 2027.</p>'
 '<h3>Langeais</h3><p>Cette forteresse au cœur de la ville, entre Tours et Saumur, ouvre seulement l’après-midi, de 14 h à 17 h, dernière entrée une heure avant la fermeture. Adulte 12 €, 7 € de 6 à 17 ans, gratuit pour les moins de 6 ans. La gare est à 5 minutes à pied, mais vérifiez les trains : ils sont moins nombreux les jours fériés.</p>'
 '\n<h2>Le 1er janvier : Villandry en plus</h2><p>Le château et les jardins de Villandry ouvrent du 1er au 3 janvier, de 9 h 30 à 17 h 30. C’est la dernière occasion avant la pause d’hiver : le château ferme le 4 janvier, seuls les jardins restent ouverts. À Chenonceau, ouvert lui aussi, les horaires de 2027 ne sont pas encore publiés.</p>'
 '\n<h2>Quel programme pour Noël ?</h2><ul>'
 '<li><strong>Autour d’Amboise et de Tours, le 25</strong> : Chenonceau le matin, dès 9 h 30. Langeais peut suivre l’après-midi, de l’autre côté de Tours.</li>'
 '<li><strong>Autour de Blois, le 25</strong> : Cheverny, avec le spectacle de 15 h et les illuminations. Chambord est fermé, mais sa forêt et les abords du château sont en accès libre à toute heure : la photo reste possible.</li>'
 '<li><strong>Le 24 et le 31</strong> : visitez le matin. Chambord ferme à 16 h, dernière entrée 30 minutes avant, et Azay-le-Rideau à 16 h 15, dernière entrée une heure avant.</li></ul>'
 '<p>Sans voiture, les bus et les trains sont rares le 25 décembre : organisez le trajet avant de partir. Les autres jours, voir <a href="../paris-amboise-train/">Paris-Amboise en train</a> et <a href="../paris-blois-train/">Paris-Blois en train</a>. Vous restez à Paris ? Voir <a href="../paris-25-decembre-1er-janvier/">ce qui est ouvert à Paris le 25 décembre et le 1er janvier</a>.</p>'
 '<p class="maj">Horaires et tarifs relevés le 15 décembre 2026 sur les sites des châteaux et de Touraine Val de Loire ; ils peuvent changer, vérifiez avant de partir.</p>')
    return (
 '<p>Most Loire Valley châteaux close on Christmas Day and New Year’s Day, Chambord and Amboise included. But three major châteaux open on <strong>25 December</strong>: Chenonceau, Cheverny and Langeais. On <strong>1 January</strong>, Villandry joins the list.</p>'
 '\n<h2>Open or closed: the table</h2>'
 +T(['Château','24 December','25 December','31 December','1 January'],[
  [a(l,'chenonceau','Chenonceau'),'9.30 am-6 pm','<strong>9.30 am-6 pm</strong>','9.30 am-6.30 pm','<strong>Open</strong>'],
  [a(l,'cheverny','Cheverny'),'Open from 10 am','<strong>Open from 10 am</strong>','Open from 10 am','<strong>Open from 10 am</strong>'],
  ['Langeais','Open','<strong>2-5 pm</strong>','Open','<strong>2-5 pm</strong>'],
  [a(l,'villandry','Villandry'),'9.30 am-5.30 pm','Closed','9.30 am-5.30 pm','<strong>9.30 am-5.30 pm</strong>'],
  [a(l,'chambord','Chambord'),'Closes at 4 pm','Closed','Closes at 4 pm','Closed'],
  [a(l,'amboise','Amboise, royal château'),'9 am-5 pm','Closed','9 am-5 pm','Closed'],
  [a(l,'amboise','Clos Lucé'),'9 am-6 pm','Closed','9 am-6 pm','Closed'],
  [a(l,'chaumont-sur-loire','Chaumont-sur-Loire'),'10 am-5.30 pm','Closed','10 am-5.30 pm','Closed'],
  [a(l,'blois','Blois'),'Open','Closed','Open','Closed'],
  ['Azay-le-Rideau','Closes at 4.15 pm','Closed','Closes at 4.15 pm','Closed'],
  ['Loches and Chinon','Open','Closed','Open','Closed']])
 +'<p>At Chenonceau the closing time shown is last entry; at the royal château of Amboise it is the ticket office. “Open” without times means the château has announced no special hours for that day: check the day before.</p>'
 '\n<h2>The three châteaux open on Christmas Day</h2>'
 '<h3>Chenonceau</h3><p>The château across the Cher opens every day of the year. From 19 to 25 December you can enter from 9.30 am to 6 pm, and the rooms are decorated for Christmas until 3 January. 2026 tickets: €19 with the visitor leaflet, €15 for ages 7 to 18, free under 7. There are two evening openings, on Wednesdays 23 and 30 December, until 10 pm.</p>'
 '<h3>Cheverny</h3><p>The model for Tintin’s Marlinspike Hall opens 365 days a year. On 25 December and 1 January there is a 45-minute equestrian show at 3 pm (€8 per person from age 3, on top of admission). The Christmas decorations, including a 30-metre tree on the lawn, stay up until 10 January, and the façade is lit up after dark. Château and gardens: €15.50, €16 in 2027.</p>'
 '<h3>Langeais</h3><p>This fortress in the middle of town, between Tours and Saumur, opens in the afternoon only, 2 pm to 5 pm, with last entry one hour before closing. Adults €12, ages 6 to 17 €7, free under 6. The station is a 5-minute walk away, but check the trains: there are fewer on public holidays.</p>'
 '\n<h2>On 1 January: Villandry too</h2><p>The château and gardens of Villandry open from 1 to 3 January, 9.30 am to 5.30 pm. It is your last chance before the winter break: the château closes on 4 January and only the gardens stay open. Chenonceau is open too, but its 2027 hours are not published yet.</p>'
 '\n<h2>Planning Christmas in the Loire</h2><ul>'
 '<li><strong>Around Amboise and Tours, on the 25th</strong>: Chenonceau in the morning, from 9.30 am. Langeais can follow in the afternoon, on the other side of Tours.</li>'
 '<li><strong>Around Blois, on the 25th</strong>: Cheverny, with the 3 pm show and the lights. Chambord is closed, but its forest and the area around the château are free to enter at any time, so you can still get the photo.</li>'
 '<li><strong>On the 24th and 31st</strong>: visit in the morning. Chambord closes at 4 pm, last entry 30 minutes earlier, and Azay-le-Rideau at 4.15 pm, last entry one hour earlier.</li></ul>'
 '<p>Without a car, buses and trains are scarce on 25 December: sort out your transport before you go. For other days, see <a href="../paris-to-amboise-train/">Paris to Amboise by train</a> and <a href="../paris-to-blois-train/">Paris to Blois by train</a>. Staying in Paris? See <a href="../paris-christmas-day-new-years-day/">what’s open in Paris on Christmas Day and New Year’s Day</a>.</p>'
 '<p class="maj">Opening hours and prices checked on 15 December 2026 on the websites of the châteaux and of Touraine Val de Loire; they may change, check before you go.</p>')
G={'fr':'chateaux-de-la-loire','en':'loire-valley'}
P=dict(photo='chenonceau', og='chenonceau', date='2026-12-15',
 acts=[({'fr':G['fr']+'/chenonceau','en':G['en']+'/chenonceau'},0),({'fr':G['fr']+'/amboise','en':G['en']+'/amboise'},0)],
 fr=dict(path='idees/chateaux-de-la-loire-25-decembre-1er-janvier', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='Châteaux de la Loire à Noël',
  title='Châteaux de la Loire ouverts le 25 décembre et 1er janvier',
  desc='Le 25 décembre 2026 : Chenonceau, Cheverny et Langeais sont ouverts, Chambord et Amboise fermés. Horaires des 24, 25, 31 décembre et 1er janvier.',
  h1='Châteaux de la Loire : ouverts le 25 décembre et le 1er janvier',
  lead='Chenonceau, Cheverny et Langeais ouvrent le jour de Noël, Villandry le jour de l’An. Horaires, prix et châteaux fermés, vérifiés pour les fêtes 2026-2027.',
  body=body('fr'), book_lead='Excursions et billets dans la vallée de la Loire ; vérifiez la date choisie avant de réserver.',
  faq=[('Quels châteaux de la Loire sont ouverts le 25 décembre ?','Chenonceau (de 9 h 30 à 18 h), Cheverny (dès 10 h) et Langeais (de 14 h à 17 h). Chambord, Amboise, le Clos Lucé, Blois, Chaumont, Villandry, Azay-le-Rideau, Loches et Chinon sont fermés.'),
       ('Quels châteaux de la Loire sont ouverts le 1er janvier ?','Chenonceau, Cheverny, Langeais (de 14 h à 17 h) et Villandry (de 9 h 30 à 17 h 30). Chambord, Amboise, le Clos Lucé, Blois, Chaumont et Azay-le-Rideau sont fermés.'),
       ('Chambord est-il ouvert à Noël ?','Pas le 25 décembre ni le 1er janvier. Il ouvre les 24 et 31 décembre jusqu’à 16 h, dernière entrée 30 minutes avant. La forêt et les abords du château restent accessibles gratuitement tous les jours.'),
       ('Peut-on visiter Chenonceau le jour de Noël ?','Oui, Chenonceau ouvre tous les jours de l’année. Le 25 décembre 2026, on y entre de 9 h 30 à 18 h. Billet adulte 19 €, 15 € de 7 à 18 ans.'),
       ('Que se passe-t-il à Cheverny le 25 décembre ?','Le château est ouvert dès 10 h, avec un spectacle équestre à 15 h (8 € en plus de l’entrée) et des illuminations sur la façade à la tombée de la nuit.')],
  cards_t='Nos guides des châteaux ouverts', cards=[dict(href=G['fr']+'/chenonceau/',photo='chenonceau',name='Chenonceau',txt='Le château bâti en arches sur le Cher.'),dict(href=G['fr']+'/cheverny/',photo='cheverny',name='Cheverny',txt='Le modèle de Moulinsart, ouvert 365 jours par an.'),dict(href=G['fr']+'/villandry/',photo='villandry',name='Villandry',txt='Les plus beaux jardins de la Loire.')]),
 en=dict(path='ideas/loire-chateaux-christmas-day-new-years-day', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Loire châteaux at Christmas',
  title='Loire Châteaux Open on Christmas Day and New Year’s Day',
  desc='On 25 December 2026, Chenonceau, Cheverny and Langeais are open; Chambord and Amboise are closed. Hours for 24, 25, 31 December and 1 January.',
  h1='Loire Valley châteaux open on Christmas Day and New Year’s Day',
  lead='Chenonceau, Cheverny and Langeais open on Christmas Day, Villandry on New Year’s Day. Hours, prices and closed châteaux, checked for the 2026-2027 holidays.',
  body=body('en'), book_lead='Day trips and tickets in the Loire Valley; check your chosen date before booking.',
  faq=[('Which Loire châteaux are open on Christmas Day?','Chenonceau (9.30 am to 6 pm), Cheverny (from 10 am) and Langeais (2 pm to 5 pm). Chambord, Amboise, Clos Lucé, Blois, Chaumont, Villandry, Azay-le-Rideau, Loches and Chinon are closed.'),
       ('Which Loire châteaux are open on 1 January?','Chenonceau, Cheverny, Langeais (2 pm to 5 pm) and Villandry (9.30 am to 5.30 pm). Chambord, Amboise, Clos Lucé, Blois, Chaumont and Azay-le-Rideau are closed.'),
       ('Is Chambord open at Christmas?','Not on 25 December or 1 January. It opens on 24 and 31 December until 4 pm, last entry 30 minutes earlier. The forest and the area around the château are free to enter every day.'),
       ('Can you visit Chenonceau on Christmas Day?','Yes, Chenonceau opens every day of the year. On 25 December 2026 you can enter from 9.30 am to 6 pm. Adult ticket €19, €15 for ages 7 to 18.'),
       ('What’s on at Cheverny on 25 December?','The château opens from 10 am, with an equestrian show at 3 pm (€8 on top of admission) and lights on the façade after dark.')],
  cards_t='Our guides to the open châteaux', cards=[dict(href=G['en']+'/chenonceau/',photo='chenonceau',name='Chenonceau',txt='The château built on arches over the Cher.'),dict(href=G['en']+'/cheverny/',photo='cheverny',name='Cheverny',txt='The model for Marlinspike Hall, open 365 days a year.'),dict(href=G['en']+'/villandry/',photo='villandry',name='Villandry',txt='The finest gardens in the Loire.')]))
for l in ('fr','en'):
    print(len(P[l]['title']),len(P[l]['desc'])); assert len(P[l]['title'])<=58; assert len(P[l]['desc'])<=160
for l in ('fr','en'): print(build(P,l))
