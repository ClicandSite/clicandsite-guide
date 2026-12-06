# « Que faire à Antibes le dimanche » FR+EN (06/12/2026, passage de 1 h 47) — objectif « sur place », lot Antibes.
# Sources relevées le 6/12/2026 : cotedazurfrance.fr, fiche OT Antibes màj 13/11/2026 (marché provençal, halle du cours Masséna : tous les matins sauf le lundi
# du 1/09 au 31/05, jusqu'à 13 h) ; antibesjuanlespins.com (marché des artisans ven.-sam.-dim. 15h30-19h d'octobre à mi-juin ; marché du dimanche
# esplanade Championnet 7h30-13h). Repris des pages du guide (relevés nov. 2026) : musée Picasso (fermé lundi, 10-13/14-18, 12 €, expo Claude Picasso
# jusqu'au 10/01/2027), Fort Carré (fermé lundi, 10-17 h, 5 €, pass 15 €), sentier de Tire-Poil (~5 km, ~2 h), villa Eilenroc (samedi seulement),
# musée Fernand Léger à Biot (fermé mardi, 10-17 h en hiver, 8 €/10 €).
import sys; sys.path.insert(0,'/tmp/g')
from winter_gen import build
N=' '
def body(l):
    if l=='fr':
        C='../../cote-d-azur/'
        return (
 f'<p>Bonne nouvelle{N}: à Antibes, le dimanche est un vrai jour de visite. Le marché provençal, le musée Picasso et le Fort Carré sont ouverts, c’est le lundi qu’ils ferment. Voici une journée complète, avec les horaires d’hiver.</p>'
 f'\n<h2>Le programme d’un dimanche à Antibes</h2><ul>'
 f'<li><strong>Le matin, le marché provençal</strong>, sous la halle du cours Masséna, dans le <a href="{C}vieil-antibes/">Vieil Antibes</a>{N}: ouvert tous les matins sauf le lundi de septembre à mai, dimanche compris, jusqu’à 13{N}h. Le dimanche matin, un autre marché se tient aussi esplanade Championnet, de 7{N}h{N}30 à 13{N}h.</li>'
 f'<li><strong>Le <a href="{C}musee-picasso-antibes/">musée Picasso</a></strong>, au château Grimaldi, juste à côté{N}: ouvert le dimanche de 10{N}h à 13{N}h et de 14{N}h à 18{N}h (12{N}€, gratuit pour les moins de 18{N}ans). Exposition «{N}Claude Picasso – Une vie en marges{N}» jusqu’au 10{N}janvier 2027.</li>'
 f'<li><strong>Le <a href="{C}fort-carre/">Fort Carré</a></strong>, au bout du <a href="{C}port-vauban/">port Vauban</a>, à une vingtaine de minutes à pied{N}: ouvert le dimanche de 10{N}h à 17{N}h, 5{N}€. Le pass musées à 15{N}€ couvre le fort et le musée Picasso pendant 7{N}jours. Il ferme par mauvais temps.</li>'
 f'<li><strong>L’après-midi, le marché des artisans</strong>, cours Masséna, de 15{N}h{N}30 à 19{N}h le vendredi, le samedi et le dimanche, d’octobre à mi-juin.</li>'
 f'<li><strong>Ou le sentier du <a href="{C}cap-d-antibes/">Cap d’Antibes</a></strong>{N}: la boucle de Tire-Poil, environ 5{N}km et 2{N}heures, au départ de la plage de la Garoupe. Gratuit, mais fermé par gros temps. La villa Eilenroc, elle, n’ouvre que le samedi.</li></ul>'
 f'\n<h2>Bon à savoir</h2><p>Évitez le lundi{N}: le marché provençal, le musée Picasso et le Fort Carré sont fermés ce jour-là. Si vous avez une voiture, le musée national Fernand Léger, à <a href="{C}biot/">Biot</a>, est ouvert le dimanche (fermé le mardi), de 10{N}h à 17{N}h en hiver. Les jours fériés, le musée Picasso et le Fort Carré ferment les 1er{N}janvier, 1er{N}mai, 1er{N}novembre et 25{N}décembre{N}: voir <a href="../cote-d-azur-25-decembre-1er-janvier/">ce qui est ouvert pendant les fêtes</a>. S’il pleut, voir <a href="../que-faire-a-cannes-quand-il-pleut/">que faire à Cannes quand il pleut</a>, à quelques minutes de train.</p>'
 f'<p class="maj">Horaires relevés en novembre et décembre 2026 auprès de l’office de tourisme d’Antibes Juan-les-Pins, de Côte d’Azur France et des sites de chaque lieu{N}; ils peuvent changer, vérifiez avant de partir.</p>')
    C='../../french-riviera/'
    return (
 '<p>Good news: in Antibes, Sunday is a proper sightseeing day. The Provençal market, the Picasso Museum and Fort Carré are all open; it is on Mondays that they close. Here is a full day, with winter opening hours.</p>'
 '\n<h2>A Sunday in Antibes</h2><ul>'
 f'<li><strong>In the morning, the Provençal market</strong> under the covered hall on Cours Masséna, in <a href="{C}vieil-antibes/">Old Antibes</a>: open every morning except Monday from September to May, Sundays included, until 1 pm. On Sunday mornings another market is held on Esplanade Championnet, 7.30 am to 1 pm.</li>'
 f'<li><strong>The <a href="{C}musee-picasso-antibes/">Picasso Museum</a></strong> in the Château Grimaldi, next door: open on Sundays 10 am to 1 pm and 2 pm to 6 pm (€12, free for under-18s). Exhibition “Claude Picasso – Une vie en marges” until 10 January 2027.</li>'
 f'<li><strong><a href="{C}fort-carre/">Fort Carré</a></strong>, at the end of <a href="{C}port-vauban/">Port Vauban</a>, about twenty minutes’ walk: open on Sundays 10 am to 5 pm, €5. The €15 museum pass covers the fort and the Picasso Museum for 7 days. It closes in bad weather.</li>'
 '<li><strong>In the afternoon, the craft market</strong> on Cours Masséna, 3.30 pm to 7 pm on Friday, Saturday and Sunday, from October to mid-June.</li>'
 f'<li><strong>Or the <a href="{C}cap-d-antibes/">Cap d’Antibes</a> coastal path</strong>: the Tire-Poil loop, about 5 km and 2 hours, from Garoupe beach. Free, but closed in rough seas. Villa Eilenroc only opens on Saturdays.</li></ul>'
 f'\n<h2>Good to know</h2><p>Avoid Mondays: the Provençal market, the Picasso Museum and Fort Carré are closed that day. If you have a car, the Musée national Fernand Léger in <a href="{C}biot/">Biot</a> is open on Sundays (closed on Tuesdays), 10 am to 5 pm in winter. On public holidays, the Picasso Museum and Fort Carré close on 1 January, 1 May, 1 November and 25 December: see <a href="../french-riviera-christmas-day-new-years-day/">what is open over the holidays</a>. If it rains, see <a href="../cannes-rainy-day/">things to do in Cannes when it rains</a>, a few minutes away by train.</p>'
 '<p class="maj">Opening hours checked in November and December 2026 with the Antibes Juan-les-Pins tourist office, Côte d’Azur France and the website of each place; they may change, check before you go.</p>')
P=dict(photo='vieil-antibes', og='vieil-antibes', date='2026-12-06',
 acts=[({'fr':'cote-d-azur/vieil-antibes','en':'french-riviera/vieil-antibes'},0),({'fr':'cote-d-azur/vieil-antibes','en':'french-riviera/vieil-antibes'},1),({'fr':'cote-d-azur/musee-picasso-antibes','en':'french-riviera/musee-picasso-antibes'},0)],
 fr=dict(path='idees/que-faire-a-antibes-le-dimanche', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='Antibes le dimanche',
  title='Que faire à Antibes le dimanche : marché, Picasso, fort',
  desc='Antibes le dimanche : marché provençal jusqu’à 13 h, musée Picasso (12 €), Fort Carré (5 €), marché des artisans l’après-midi. Fermés le lundi.',
  h1='Que faire à Antibes le dimanche',
  lead='Le marché provençal le matin, le musée Picasso, le Fort Carré et le sentier du Cap : à Antibes, tout est ouvert le dimanche. C’est le lundi qu’il faut éviter.',
  body=body('fr'), book_lead='Quelques visites à réserver à Antibes.',
  faq=[('Le marché d’Antibes est-il ouvert le dimanche'+N+'?','Oui : le marché provençal du cours Masséna est ouvert tous les matins sauf le lundi de septembre à mai, dimanche compris, jusqu’à 13 h.'),
       ('Le musée Picasso d’Antibes est-il ouvert le dimanche'+N+'?','Oui, de 10 h à 13 h et de 14 h à 18 h (hors été). Il est fermé le lundi et les 1er janvier, 1er mai, 1er novembre et 25 décembre.'),
       ('Que faire à Antibes le lundi'+N+'?','Le marché provençal, le musée Picasso et le Fort Carré sont fermés : préférez le sentier du Cap d’Antibes, les remparts du Vieil Antibes ou le port Vauban.'),
       ('Le Fort Carré se visite-t-il le dimanche'+N+'?','Oui, de 10 h à 17 h (18 h en juillet et août), 5 €. Il est fermé le lundi et par mauvais temps.')],
  cards_t='Nos guides d’Antibes', cards=[dict(href='cote-d-azur/antibes/',photo='antibes',name='Antibes',txt='Vieille ville, Picasso et Cap.'),dict(href='cote-d-azur/musee-picasso-antibes/',photo='musee-picasso-antibes',name='Musée Picasso',txt='Au château Grimaldi.'),dict(href='cote-d-azur/fort-carre/',photo='fort-carre',name='Fort Carré',txt='La forteresse de Vauban.')]),
 en=dict(path='ideas/antibes-on-a-sunday', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Antibes on a Sunday',
  title='Things to Do in Antibes on a Sunday: Markets and Fort',
  desc='Antibes on a Sunday: Provençal market until 1 pm, Picasso Museum (€12), Fort Carré (€5), craft market in the afternoon. Closed on Mondays.',
  h1='Things to do in Antibes on a Sunday',
  lead='The Provençal market in the morning, the Picasso Museum, Fort Carré and the Cap path: in Antibes, everything is open on Sundays. Monday is the day to avoid.',
  body=body('en'), book_lead='A few tours to book in Antibes.',
  faq=[('Is the Antibes market open on Sundays?','Yes: the Provençal market on Cours Masséna is open every morning except Monday from September to May, Sundays included, until 1 pm.'),
       ('Is the Picasso Museum in Antibes open on Sundays?','Yes, 10 am to 1 pm and 2 pm to 6 pm (outside summer). It is closed on Mondays and on 1 January, 1 May, 1 November and 25 December.'),
       ('What to do in Antibes on a Monday?','The Provençal market, the Picasso Museum and Fort Carré are closed: go for the Cap d’Antibes path, the ramparts of Old Antibes or Port Vauban.'),
       ('Can you visit Fort Carré on a Sunday?','Yes, 10 am to 5 pm (6 pm in July and August), €5. It is closed on Mondays and in bad weather.')],
  cards_t='Our Antibes guides', cards=[dict(href='french-riviera/antibes/',photo='antibes',name='Antibes',txt='Old town, Picasso and the Cap.'),dict(href='french-riviera/musee-picasso-antibes/',photo='musee-picasso-antibes',name='Picasso Museum',txt='In the Château Grimaldi.'),dict(href='french-riviera/fort-carre/',photo='fort-carre',name='Fort Carré',txt='Vauban’s fortress.')]))
for l in ('fr','en'):
    assert len(P[l]['title'])<=58,(l,len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,len(P[l]['desc']))
for l in ('fr','en'): print(build(P,l))
