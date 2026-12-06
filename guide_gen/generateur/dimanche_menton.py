# « Que faire à Menton le dimanche » FR+EN (06/12/2026, passage de 1 h 47) — objectif « sur place », lot Menton.
# Sources relevées le 6/12/2026 sur cotedazurfrance.fr (fiches OT Menton, Riviera & Merveilles) : musée Jean Cocteau – Le Bastion (màj 1/12/2026 :
# hiver 10h-12h30/14h-18h, fermé le mardi, périodes 12-24/12, 26-31/12 et dès le 2/01 → pas d'ouverture annoncée les 25/12 et 1/01 ; 5 €, réduit 3,75 €,
# gratuit le 1er dimanche du mois) ; marché des Halles (quai de Monléon, 8h-13h tous les jours, peu d'étals le lundi) ; « Un Noël à Menton, concerts au
# marché » (màj 2/12 : 5/12/2026-3/01/2027, gratuit) ; jardin Val Rahmeh (màj 31/08 : 1/11/2026-31/03/2027, 10h-17h sauf mardi) ;
# Serre de la Madone (màj 11/09 : fermé novembre et décembre ; du 2/01/2027 mar.-dim. 10h-17h, fermé lundi). Fête du Citron : page du guide.
import sys; sys.path.insert(0,'/tmp/g')
from winter_gen import build
N=' '
def body(l):
    if l=='fr':
        C='../../cote-d-azur/'
        return (
 f'<p>À Menton, le dimanche est un bon jour de visite{N}: le marché des Halles, le musée Jean Cocteau et le jardin botanique du Val Rahmeh sont ouverts. Le jour à éviter, c’est le mardi, quand le musée et le jardin ferment. Voici une journée complète, avec les horaires d’hiver.</p>'
 f'\n<h2>Le programme d’un dimanche à Menton</h2><ul>'
 f'<li><strong>Le matin, le marché des Halles</strong>, quai de Monléon, au pied de la vieille ville{N}: ouvert tous les jours de 8{N}h à 13{N}h (peu d’étals le lundi). Jusqu’au 3{N}janvier 2027, des concerts gratuits y sont donnés pour «{N}Un Noël à Menton{N}».</li>'
 f'<li><strong>La <a href="{C}menton/">vieille ville</a></strong>{N}: les ruelles en escaliers montent jusqu’à la basilique Saint-Michel-Archange, avec la vue sur le port et l’Italie.</li>'
 f'<li><strong>Le musée Jean Cocteau – Le Bastion</strong>, quai Napoléon-III, dans un petit fort au bord de l’eau{N}: ouvert le dimanche de 10{N}h à 12{N}h{N}30 et de 14{N}h à 18{N}h, 5{N}€ (3,75{N}€ en tarif réduit). Gratuit le premier dimanche du mois{N}: le 3{N}janvier 2027. Fermé le mardi.</li>'
 f'<li><strong>L’après-midi, le jardin botanique du Val Rahmeh</strong>, avenue Saint-Jacques{N}: plantes tropicales et subtropicales, ouvert de 10{N}h à 17{N}h tous les jours sauf le mardi, jusqu’au 31{N}mars.</li>'
 f'<li><strong>À partir du 2{N}janvier 2027, le jardin Serre de la Madone</strong>, route du Val de Gorbio{N}: fermé en novembre et en décembre, il rouvre du mardi au dimanche, de 10{N}h à 17{N}h (fermé le lundi).</li></ul>'
 f'\n<h2>Bon à savoir</h2><p>Évitez le mardi pour les visites{N}: le musée Cocteau et le Val Rahmeh sont fermés. Pendant les fêtes, le musée Cocteau n’annonce pas d’ouverture le 25{N}décembre ni le 1er{N}janvier. En février, la <a href="{C}fete-du-citron-menton/">Fête du Citron</a> (du 13 au 28{N}février 2027) a lieu le dimanche{N}: corsos des fruits d’or les 14, 21 et 28{N}février. Le train Nice–Vintimille relie Menton à <a href="{C}monaco/">Monaco</a> en quelques minutes{N}; s’il pleut, voir <a href="../que-faire-a-monaco-quand-il-pleut/">que faire à Monaco quand il pleut</a>.</p>'
 f'<p class="maj">Horaires et tarifs relevés le 6{N}décembre 2026 sur les fiches de l’office de tourisme de Menton, Riviera & Merveilles (Côte d’Azur France){N}; ils peuvent changer, vérifiez avant de partir.</p>')
    C='../../french-riviera/'
    return (
 '<p>In Menton, Sunday is a good day for sightseeing: the covered market, the Jean Cocteau museum and the Val Rahmeh botanical garden are all open. The day to avoid is Tuesday, when the museum and the garden close. Here is a full day, with winter opening hours.</p>'
 '\n<h2>A Sunday in Menton</h2><ul>'
 '<li><strong>In the morning, the covered market (Marché des Halles)</strong> on Quai de Monléon, below the old town: open daily 8 am to 1 pm (few stalls on Mondays). Until 3 January 2027, free concerts are held there for “Un Noël à Menton”.</li>'
 f'<li><strong>The <a href="{C}menton/">old town</a></strong>: stepped lanes climb to the Basilica of Saint-Michel-Archange, with views over the port and Italy.</li>'
 '<li><strong>The Jean Cocteau Museum – Le Bastion</strong> on Quai Napoléon-III, in a small fort by the water: open on Sundays 10 am to 12.30 pm and 2 pm to 6 pm, €5 (€3.75 reduced). Free on the first Sunday of the month: 3 January 2027. Closed on Tuesdays.</li>'
 '<li><strong>In the afternoon, the Val Rahmeh botanical garden</strong> on Avenue Saint-Jacques: tropical and subtropical plants, open 10 am to 5 pm every day except Tuesday, until 31 March.</li>'
 '<li><strong>From 2 January 2027, the Serre de la Madone garden</strong> on Route du Val de Gorbio: closed in November and December, it reopens Tuesday to Sunday, 10 am to 5 pm (closed on Mondays).</li></ul>'
 f'\n<h2>Good to know</h2><p>Avoid Tuesdays for visits: the Cocteau museum and Val Rahmeh are closed. Over the holidays, the Cocteau museum lists no opening on 25 December or 1 January. In February, the <a href="{C}lemon-festival-menton/">Lemon Festival</a> (13 to 28 February 2027) happens on Sundays: golden-fruit parades on 14, 21 and 28 February. The Nice–Ventimiglia train links Menton to <a href="{C}monaco/">Monaco</a> in a few minutes; if it rains, see <a href="../monaco-rainy-day/">things to do in Monaco when it rains</a>.</p>'
 '<p class="maj">Opening hours and prices checked on 6 December 2026 on the listings of the Menton, Riviera & Merveilles tourist office (Côte d’Azur France); they may change, check before you go.</p>')
P=dict(photo='menton', og='menton', date='2026-12-06',
 acts=[({'fr':'cote-d-azur/menton','en':'french-riviera/menton'},0),({'fr':'cote-d-azur/noel-cote-d-azur','en':'french-riviera/christmas-french-riviera'},0)],
 fr=dict(path='idees/que-faire-a-menton-le-dimanche', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='Menton le dimanche',
  title='Que faire à Menton le dimanche : marché, Cocteau, jardins',
  desc='Menton le dimanche : marché des Halles (8 h-13 h), musée Cocteau (5 €, gratuit le 1er dimanche du mois), jardin du Val Rahmeh. Évitez le mardi.',
  h1='Que faire à Menton le dimanche',
  lead='Le marché des Halles le matin, la vieille ville, le musée Cocteau et un jardin botanique : à Menton, tout est ouvert le dimanche. C’est le mardi qu’il faut éviter.',
  body=body('fr'), book_lead='Quelques excursions à réserver depuis Menton.',
  faq=[('Le marché de Menton est-il ouvert le dimanche'+N+'?','Oui : le marché des Halles, quai de Monléon, est ouvert tous les jours de 8 h à 13 h, dimanche compris (peu d’étals le lundi).'),
       ('Le musée Cocteau de Menton est-il ouvert le dimanche'+N+'?','Oui, le musée Jean Cocteau – Le Bastion ouvre le dimanche de 10 h à 12 h 30 et de 14 h à 18 h en hiver (5 €). Il est gratuit le premier dimanche du mois et fermé le mardi.'),
       ('Quel jour éviter à Menton'+N+'?','Le mardi : le musée Cocteau et le jardin du Val Rahmeh sont fermés ce jour-là. Le jardin Serre de la Madone, lui, ferme le lundi.'),
       ('Le jardin Serre de la Madone est-il ouvert en hiver'+N+'?','Il est fermé en novembre et en décembre, puis rouvre le 2 janvier 2027, du mardi au dimanche de 10 h à 17 h.')],
  cards_t='Nos guides de Menton', cards=[dict(href='cote-d-azur/menton/',photo='menton',name='Menton',txt='Vieille ville, jardins et citrons.'),dict(href='cote-d-azur/fete-du-citron-menton/',photo='fete-du-citron',name='Fête du Citron 2027',txt='Du 13 au 28 février.'),dict(href='cote-d-azur/roquebrune-cap-martin/',photo='roquebrune-cap-martin',name='Roquebrune-Cap-Martin',txt='Le village voisin.')]),
 en=dict(path='ideas/menton-on-a-sunday', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Menton on a Sunday',
  title='Things to Do in Menton on a Sunday: Market, Cocteau',
  desc='Menton on a Sunday: covered market (8 am–1 pm), Cocteau museum (€5, free on the first Sunday of the month), Val Rahmeh garden. Avoid Tuesdays.',
  h1='Things to do in Menton on a Sunday',
  lead='The covered market in the morning, the old town, the Cocteau museum and a botanical garden: in Menton, everything is open on Sundays. Tuesday is the day to avoid.',
  body=body('en'), book_lead='A few day trips to book from Menton.',
  faq=[('Is the Menton market open on Sundays?','Yes: the covered market (Marché des Halles) on Quai de Monléon is open daily 8 am to 1 pm, Sundays included (few stalls on Mondays).'),
       ('Is the Cocteau museum in Menton open on Sundays?','Yes, the Jean Cocteau Museum – Le Bastion opens on Sundays 10 am to 12.30 pm and 2 pm to 6 pm in winter (€5). It is free on the first Sunday of the month and closed on Tuesdays.'),
       ('Which day to avoid in Menton?','Tuesday: the Cocteau museum and the Val Rahmeh garden are closed that day. The Serre de la Madone garden closes on Mondays.'),
       ('Is the Serre de la Madone garden open in winter?','It is closed in November and December, then reopens on 2 January 2027, Tuesday to Sunday, 10 am to 5 pm.')],
  cards_t='Our Menton guides', cards=[dict(href='french-riviera/menton/',photo='menton',name='Menton',txt='Old town, gardens and lemons.'),dict(href='french-riviera/lemon-festival-menton/',photo='fete-du-citron',name='Lemon Festival 2027',txt='13 to 28 February.'),dict(href='french-riviera/roquebrune-cap-martin/',photo='roquebrune-cap-martin',name='Roquebrune-Cap-Martin',txt='The neighbouring village.')]))
for l in ('fr','en'):
    assert len(P[l]['title'])<=58,(l,len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,len(P[l]['desc']))
for l in ('fr','en'): print(build(P,l))
