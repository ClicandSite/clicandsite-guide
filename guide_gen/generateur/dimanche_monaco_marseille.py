# « Que faire à Monaco le dimanche » + « Que faire à Marseille le dimanche » FR+EN (10/12/2026, passage de 7 h 47) — objectif « sur place ».
# Sources relevées le 10/12/2026 : cotedazurfrance.fr fiche « Village de Noël à Monaco – La Forêt enchantée » (4/12/2026-3/01/2027, port Hercule, entrée libre,
# tous les jours 11 h-22 h 30, ven.-sam. 23 h, 24/12 11 h-19 h 30, 31/12 11 h-2 h 30) ; jardin-exotique.mc « préparer ma visite » (janv., nov., déc. 9 h-17 h ;
# adulte 12 €, 4-17 ans et étudiants 6 €, 65 ans et + 9 €, < 4 ans gratuit ; fermé GP, 19/11, 25/12) ; marseille-tourisme.com fiche marché aux poissons (màj 29/10/2026 :
# tous les jours, quai de la Fraternité) ; fiche RTM Le Bateau Frioul If (màj 26/11/2026 : départs tous les jours selon la météo ; A/R 1 île 17,70 €, 2 îles 26 €) ;
# mediaterranee.com 13/11/2026 (foire aux santons 14/11/2026-3/01/2027, quai du Port, entrée libre, 10 h-19 h, ven.-sam. jusqu'à 20 h selon l'OT).
# Repris des pages du guide (relevés nov.-déc. 2026) : Musée océanographique, voitures du Prince, casino, relève de la garde, Villa Paloma (gratuite le dimanche),
# Grands Appartements fermés l'hiver ; Marseille : Notre-Dame de la Garde (gratuite, tous les jours, ~7 h-18 h 15), Mucem (fermé mardi), musées de la Ville
# (mar.-dim. 9-18 h, fermés lundi, expos gratuites le 1er dimanche), Cosquer (tous les jours, 9 h 30-19 h 30 le week-end).
import sys; sys.path.insert(0,'/tmp/g')
from winter_gen import build
N=' '
def bmc(l):
    if l=='fr':
        C='../../cote-d-azur/'
        return (
 f'<p>À Monaco, le dimanche ressemble à un jour de semaine{N}: le Musée océanographique, le Jardin exotique, la Collection de voitures du Prince et le village de Noël sont ouverts, et le Nouveau Musée National est même gratuit. Voici une journée complète, avec les horaires d’hiver.</p>'
 f'\n<h2>Le programme d’un dimanche à Monaco</h2><ul>'
 f'<li><strong>Le matin, les salons du casino de Monte-Carlo</strong>{N}: ils se visitent de 10{N}h à 13{N}h (dernière entrée à 12{N}h{N}15), sans condition d’âge. Voir notre guide de <a href="{C}monte-carlo/">Monte-Carlo</a>.</li>'
 f'<li><strong>La relève de la garde</strong>, chaque jour à 11{N}h{N}55 devant le <a href="{C}palais-princier/">palais princier</a>, sur le <a href="{C}rocher-de-monaco/">Rocher</a>. Les Grands Appartements, eux, sont fermés en hiver et rouvrent au printemps 2027.</li>'
 f'<li><strong>Le <a href="{C}musee-oceanographique/">Musée océanographique</a></strong>, à quelques minutes à pied{N}: ouvert tous les jours de 10{N}h à 18{N}h en décembre (sauf le 25), environ 19 à 22{N}€ selon la saison. Comptez 2{N}heures.</li>'
 f'<li><strong>L’après-midi, le <a href="{C}jardin-exotique-monaco/">Jardin exotique</a></strong>, rouvert le 30{N}mars 2026 après six ans de travaux{N}: de 9{N}h à 17{N}h en décembre, 12{N}€ (6{N}€ de 4 à 17{N}ans et pour les étudiants, 9{N}€ dès 65{N}ans). Fermé le 25{N}décembre. Juste à côté, la Villa Paloma (Nouveau Musée National de Monaco) est gratuite le dimanche.</li>'
 f'<li><strong>Le soir, le village de Noël</strong>, sur le <a href="{C}port-hercule/">port Hercule</a>, jusqu’au 3{N}janvier 2027{N}: entrée libre, ouvert le dimanche de 11{N}h à 22{N}h{N}30. Le 24{N}décembre, il ferme à 19{N}h{N}30{N}; le 31, il reste ouvert jusqu’à 2{N}h{N}30. La Collection de voitures du Prince, sur le même port, ouvre de 10{N}h à 18{N}h (fermée le 25{N}décembre).</li></ul>'
 f'\n<h2>Bon à savoir</h2><p>Monaco est petit{N}: les bus relient le Rocher, le port, le Jardin exotique et Monte-Carlo en quelques minutes. Depuis Nice ou Menton, le train arrive en gare de Monaco-Monte-Carlo{N}: voir <a href="../nice-monaco-train-bus/">comment aller de Nice à Monaco</a>. Attention, aucune course Uber ne peut être commandée depuis Monaco pour en repartir. Les 25{N}décembre et 1er{N}janvier, voir <a href="../cote-d-azur-25-decembre-1er-janvier/">ce qui est ouvert pendant les fêtes</a>. S’il pleut, voir <a href="../que-faire-a-monaco-quand-il-pleut/">que faire à Monaco quand il pleut</a>.</p>'
 f'<p class="maj">Horaires et tarifs relevés en novembre et décembre 2026 sur les sites du Jardin exotique, du casino et du Nouveau Musée National de Monaco, et auprès de Côte d’Azur France{N}; ils peuvent changer, vérifiez avant de partir.</p>')
    C='../../french-riviera/'
    return (
 '<p>In Monaco, Sunday feels like any weekday: the Oceanographic Museum, the Exotic Garden, the Prince’s car collection and the Christmas village are open, and the Nouveau Musée National is even free. Here is a full day, with winter opening hours.</p>'
 '\n<h2>A Sunday in Monaco</h2><ul>'
 f'<li><strong>In the morning, the Monte-Carlo Casino rooms</strong>: open for visits 10 am to 1 pm (last entry 12.15 pm), no age limit. See our <a href="{C}monte-carlo/">Monte-Carlo</a> guide.</li>'
 f'<li><strong>The changing of the guard</strong>, every day at 11.55 am outside the <a href="{C}palais-princier/">Prince’s Palace</a> on <a href="{C}rocher-de-monaco/">the Rock</a>. The State Apartments are closed in winter and reopen in spring 2027.</li>'
 f'<li><strong>The <a href="{C}musee-oceanographique/">Oceanographic Museum</a></strong>, a few minutes’ walk away: open daily 10 am to 6 pm in December (except the 25th), about €19 to €22 depending on the season. Allow 2 hours.</li>'
 f'<li><strong>In the afternoon, the <a href="{C}jardin-exotique-monaco/">Exotic Garden</a></strong>, reopened on 30 March 2026 after six years of works: 9 am to 5 pm in December, €12 (€6 for ages 4 to 17 and students, €9 for over-65s). Closed on 25 December. Next door, Villa Paloma (Nouveau Musée National de Monaco) is free on Sundays.</li>'
 f'<li><strong>In the evening, the Christmas village</strong> on <a href="{C}port-hercule/">Port Hercule</a>, until 3 January 2027: free entry, open on Sundays 11 am to 10.30 pm. On 24 December it closes at 7.30 pm; on the 31st it stays open until 2.30 am. The Prince’s car collection, on the same harbour, opens 10 am to 6 pm (closed on 25 December).</li></ul>'
 '\n<h2>Good to know</h2><p>Monaco is small: buses link the Rock, the harbour, the Exotic Garden and Monte-Carlo in a few minutes. From Nice or Menton, the train arrives at Monaco-Monte-Carlo station: see <a href="../nice-to-monaco-train-bus/">how to get from Nice to Monaco</a>. Note that no Uber ride can be ordered from Monaco to leave it. On 25 December and 1 January, see <a href="../french-riviera-christmas-day-new-years-day/">what is open over the holidays</a>. If it rains, see <a href="../monaco-rainy-day/">things to do in Monaco when it rains</a>.</p>'
 '<p class="maj">Opening hours and prices checked in November and December 2026 on the websites of the Exotic Garden, the Casino and the Nouveau Musée National de Monaco, and with Côte d’Azur France; they may change, check before you go.</p>')
def bms(l):
    if l=='fr':
        C='../../provence/'
        return (
 f'<p>Le dimanche est un bon jour pour Marseille{N}: la Bonne Mère, le Mucem, Cosquer Méditerranée et les musées de la Ville sont ouverts, le marché aux poissons se tient sur le Vieux-Port et, jusqu’au 3{N}janvier, la foire aux santons aussi. Retenez surtout les jours à éviter{N}: le lundi pour les musées de la Ville, le mardi pour le Mucem.</p>'
 f'\n<h2>Le programme d’un dimanche à Marseille</h2><ul>'
 f'<li><strong>Tôt le matin, le marché aux poissons</strong>, quai de la Fraternité, sur le Vieux-Port{N}: les pêcheurs vendent leur prise du jour tous les jours, dimanche compris. Venez tôt.</li>'
 f'<li><strong>La foire aux santons</strong>, quai du Port, jusqu’au 3{N}janvier 2027{N}: entrée libre, de 10{N}h à 19{N}h le dimanche. La plus ancienne de France.</li>'
 f'<li><strong>Notre-Dame de la Garde</strong>, la «{N}Bonne Mère{N}», en bus 60 depuis le Vieux-Port ou en 30{N}minutes de montée à pied{N}: gratuite, ouverte tous les jours, environ de 7{N}h à 18{N}h{N}15 en basse saison. Voir notre guide de <a href="{C}marseille/">Marseille</a>.</li>'
 f'<li><strong>L’après-midi, le Mucem et le fort Saint-Jean</strong>{N}: ouvert le dimanche de 10{N}h à 18{N}h (fermé le mardi et le 25{N}décembre), 11{N}€ pour les expositions, fort et jardins gratuits. Juste à côté, Cosquer Méditerranée est ouvert de 9{N}h{N}30 à 19{N}h{N}30 le week-end (18{N}€, réservez un créneau).</li>'
 f'<li><strong>Ou les musées de la Ville</strong>, comme la Vieille Charité dans le Panier ou le musée d’Histoire{N}: du mardi au dimanche, de 9{N}h à 18{N}h, collections gratuites. Le premier dimanche du mois, les expositions sont gratuites aussi.</li>'
 f'<li><strong>Par beau temps, les îles</strong>{N}: le bateau pour le Frioul et le château d’If part du Vieux-Port tous les jours, selon la météo. Aller-retour 17,70{N}€ pour une île, 26{N}€ pour les deux. Pour les <a href="{C}calanques/">calanques</a>, voir <a href="../marseille-cassis-train/">comment aller à Cassis</a>.</li></ul>'
 f'\n<h2>Bon à savoir</h2><p>Évitez le lundi pour les musées de la Ville (la Vieille Charité, le musée d’Histoire), et le mardi pour le Mucem. Cosquer, lui, ouvre tous les jours, jours fériés compris. S’il pleut, voir <a href="../que-faire-a-marseille-quand-il-pleut/">que faire à Marseille quand il pleut</a>{N}; Aix est à 44{N}minutes en train{N}: voir <a href="../marseille-aix-en-provence-train/">comment aller à Aix-en-Provence</a>.</p>'
 f'<p class="maj">Horaires et tarifs relevés en novembre et décembre 2026 auprès de l’office de tourisme de Marseille, de la Ville de Marseille, du Mucem, de Cosquer Méditerranée et de la RTM{N}; ils peuvent changer, vérifiez avant de partir.</p>')
    C='../../provence/'
    return (
 '<p>Sunday is a good day for Marseille: the “Bonne Mère” basilica, the Mucem, Cosquer Méditerranée and the city museums are open, the fish market is held on the Old Port and, until 3 January, so is the santon fair. Above all, remember the days to avoid: Monday for the city museums, Tuesday for the Mucem.</p>'
 '\n<h2>A Sunday in Marseille</h2><ul>'
 '<li><strong>Early in the morning, the fish market</strong> on Quai de la Fraternité, on the Old Port: fishermen sell their catch of the day every day, Sundays included. Come early.</li>'
 '<li><strong>The santon fair</strong> on Quai du Port, until 3 January 2027: free entry, 10 am to 7 pm on Sundays. The oldest in France.</li>'
 f'<li><strong>Notre-Dame de la Garde</strong>, the “Bonne Mère”, by bus 60 from the Old Port or a 30-minute walk uphill: free, open daily, roughly 7 am to 6.15 pm in the low season. See our <a href="{C}marseille/">Marseille</a> guide.</li>'
 '<li><strong>In the afternoon, the Mucem and Fort Saint-Jean</strong>: open on Sundays 10 am to 6 pm (closed on Tuesdays and 25 December), €11 for the exhibitions, fort and gardens free. Next door, Cosquer Méditerranée opens 9.30 am to 7.30 pm at weekends (€18, book a time slot).</li>'
 '<li><strong>Or the city museums</strong>, such as the Vieille Charité in Le Panier or the History Museum: Tuesday to Sunday, 9 am to 6 pm, permanent collections free. On the first Sunday of the month, exhibitions are free too.</li>'
 f'<li><strong>In fine weather, the islands</strong>: the boat to Frioul and the Château d’If leaves the Old Port every day, weather permitting. Return trip €17.70 for one island, €26 for both. For the <a href="{C}calanques/">calanques</a>, see <a href="../marseille-to-cassis-train/">how to get to Cassis</a>.</li></ul>'
 '\n<h2>Good to know</h2><p>Avoid Mondays for the city museums (the Vieille Charité, the History Museum), and Tuesdays for the Mucem. Cosquer opens every day, public holidays included. If it rains, see <a href="../marseille-rainy-day/">things to do in Marseille when it rains</a>; Aix is 44 minutes away by train: see <a href="../marseille-to-aix-en-provence-train/">how to get to Aix-en-Provence</a>.</p>'
 '<p class="maj">Opening hours and prices checked in November and December 2026 with the Marseille tourist office, the City of Marseille, the Mucem, Cosquer Méditerranée and RTM; they may change, check before you go.</p>')
MC=dict(photo='port-hercule', og='port-hercule', date='2026-12-10',
 acts=[({'fr':'cote-d-azur/musee-oceanographique','en':'french-riviera/musee-oceanographique'},0),({'fr':'cote-d-azur/grand-prix-de-monaco','en':'french-riviera/grand-prix-de-monaco'},0)],
 fr=dict(path='idees/que-faire-a-monaco-le-dimanche', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='Monaco le dimanche',
  title='Que faire à Monaco le dimanche : musées et village de Noël',
  desc='Monaco le dimanche : casino le matin, relève de la garde à 11 h 55, Musée océanographique, Jardin exotique (12 €), Villa Paloma gratuite, village de Noël.',
  h1='Que faire à Monaco le dimanche',
  lead='Le casino le matin, la relève de la garde, l’aquarium, le Jardin exotique et le village de Noël le soir : à Monaco, presque tout est ouvert le dimanche.',
  body=bmc('fr'), book_lead='Quelques visites à réserver à Monaco.',
  faq=[('Le Musée océanographique est-il ouvert le dimanche'+N+'?','Oui, tous les jours de 10 h à 18 h en décembre, sauf le 25 décembre. Comptez environ 19 à 22 € selon la saison.'),
       ('Le Jardin exotique de Monaco est-il ouvert le dimanche'+N+'?','Oui : de 9 h à 17 h en décembre, 12 € pour un adulte. Il est fermé le 25 décembre.'),
       ('Quel musée est gratuit le dimanche à Monaco'+N+'?','Le Nouveau Musée National de Monaco (Villa Paloma) est gratuit le dimanche, et toute l’année pour les moins de 26 ans.'),
       ('Quels sont les horaires du village de Noël de Monaco le dimanche'+N+'?','De 11 h à 22 h 30, sur le port Hercule, jusqu’au 3 janvier 2027. L’entrée est libre.')],
  cards_t='Nos guides de Monaco', cards=[dict(href='cote-d-azur/monaco/',photo='monaco',name='Monaco',txt='Le Rocher, le port et Monte-Carlo.'),dict(href='cote-d-azur/musee-oceanographique/',photo='musee-oceanographique',name='Musée océanographique',txt='Environ 2 heures.'),dict(href='cote-d-azur/jardin-exotique-monaco/',photo='jardin-exotique-monaco',name='Jardin exotique',txt='Rouvert en mars 2026.')]),
 en=dict(path='ideas/monaco-on-a-sunday', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Monaco on a Sunday',
  title='Things to Do in Monaco on a Sunday: Museums and Christmas',
  desc='Monaco on a Sunday: Casino in the morning, changing of the guard at 11.55 am, Oceanographic Museum, Exotic Garden (€12), free Villa Paloma, Christmas village.',
  h1='Things to do in Monaco on a Sunday',
  lead='The Casino in the morning, the changing of the guard, the aquarium, the Exotic Garden and the Christmas village at night: in Monaco, almost everything is open on Sundays.',
  body=bmc('en'), book_lead='A few tours to book in Monaco.',
  faq=[('Is the Oceanographic Museum open on Sundays?','Yes, every day 10 am to 6 pm in December, except 25 December. It costs about €19 to €22 depending on the season.'),
       ('Is the Monaco Exotic Garden open on Sundays?','Yes: 9 am to 5 pm in December, €12 for an adult. It is closed on 25 December.'),
       ('Which museum is free on Sundays in Monaco?','The Nouveau Musée National de Monaco (Villa Paloma) is free on Sundays, and all year for under-26s.'),
       ('What are the Monaco Christmas village hours on Sundays?','11 am to 10.30 pm, on Port Hercule, until 3 January 2027. Entry is free.')],
  cards_t='Our Monaco guides', cards=[dict(href='french-riviera/monaco/',photo='monaco',name='Monaco',txt='The Rock, the harbour and Monte-Carlo.'),dict(href='french-riviera/musee-oceanographique/',photo='musee-oceanographique',name='Oceanographic Museum',txt='About 2 hours.'),dict(href='french-riviera/jardin-exotique-monaco/',photo='jardin-exotique-monaco',name='Exotic Garden',txt='Reopened in March 2026.')]))
MS=dict(photo='marseille', og='marseille', date='2026-12-10',
 acts=[({'fr':'provence/marseille','en':'provence/marseille'},0),({'fr':'provence/calanques','en':'provence/calanques'},0)],
 fr=dict(path='idees/que-faire-a-marseille-le-dimanche', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='Marseille le dimanche',
  title='Que faire à Marseille le dimanche : marché, Mucem, santons',
  desc='Marseille le dimanche : marché aux poissons, foire aux santons 10 h-19 h, Notre-Dame de la Garde gratuite, Mucem, bateau du Frioul (17,70 €). Lundi à éviter.',
  h1='Que faire à Marseille le dimanche',
  lead='Le marché aux poissons du Vieux-Port, la foire aux santons, la Bonne Mère, le Mucem et les îles : à Marseille, le dimanche est un vrai jour de visite.',
  body=bms('fr'), book_lead='Quelques visites à réserver à Marseille.',
  faq=[('Le marché aux poissons de Marseille est-il ouvert le dimanche'+N+'?','Oui : il se tient tous les jours, dimanche compris, quai de la Fraternité, sur le Vieux-Port. Venez tôt le matin.'),
       ('Le Mucem est-il ouvert le dimanche'+N+'?','Oui, de 10 h à 18 h. Il est fermé le mardi, le 25 décembre et le 1er mai.'),
       ('Quels musées sont gratuits le dimanche à Marseille'+N+'?','Les collections des musées de la Ville (Vieille Charité, musée d’Histoire) sont gratuites, et les expositions aussi le premier dimanche du mois. Le fort Saint-Jean du Mucem est gratuit.'),
       ('Peut-on aller au château d’If le dimanche'+N+'?','Le bateau pour le Frioul et If part du Vieux-Port tous les jours, selon la météo : 17,70 € l’aller-retour pour une île, 26 € pour les deux.')],
  cards_t='Nos guides de Provence', cards=[dict(href='provence/marseille/',photo='marseille',name='Marseille',txt='Le Vieux-Port et la Bonne Mère.'),dict(href='provence/calanques/',photo='calanques',name='Les calanques',txt='Par la mer ou à pied.'),dict(href='idees/que-faire-a-marseille-quand-il-pleut/',photo='marseille',name='Marseille quand il pleut',txt='Cosquer, Mucem, Vieille Charité.')]),
 en=dict(path='ideas/marseille-on-a-sunday', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Marseille on a Sunday',
  title='Things to Do in Marseille on a Sunday: Markets and Mucem',
  desc='Marseille on a Sunday: fish market, santon fair 10 am-7 pm, free Notre-Dame de la Garde, Mucem, Frioul boat (€17.70 return). Avoid Mondays for city museums.',
  h1='Things to do in Marseille on a Sunday',
  lead='The Old Port fish market, the santon fair, the “Bonne Mère”, the Mucem and the islands: in Marseille, Sunday is a proper sightseeing day.',
  body=bms('en'), book_lead='A few tours to book in Marseille.',
  faq=[('Is the Marseille fish market open on Sundays?','Yes: it is held every day, Sundays included, on Quai de la Fraternité on the Old Port. Come early in the morning.'),
       ('Is the Mucem open on Sundays?','Yes, 10 am to 6 pm. It is closed on Tuesdays, 25 December and 1 May.'),
       ('Which museums are free on Sundays in Marseille?','The permanent collections of the city museums (Vieille Charité, History Museum) are free, and so are the exhibitions on the first Sunday of the month. The Mucem’s Fort Saint-Jean is free.'),
       ('Can you visit the Château d’If on a Sunday?','The boat to Frioul and If leaves the Old Port every day, weather permitting: €17.70 return for one island, €26 for both.')],
  cards_t='Our Provence guides', cards=[dict(href='provence/marseille/',photo='marseille',name='Marseille',txt='The Old Port and the Bonne Mère.'),dict(href='provence/calanques/',photo='calanques',name='The calanques',txt='By sea or on foot.'),dict(href='ideas/marseille-rainy-day/',photo='marseille',name='Marseille when it rains',txt='Cosquer, Mucem, Vieille Charité.')]))
for P in (MC,MS):
    for l in ('fr','en'):
        assert len(P[l]['title'])<=58,(l,P[l]['title'],len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,len(P[l]['desc']))
for P in (MC,MS):
    for l in ('fr','en'): print(build(P,l))
