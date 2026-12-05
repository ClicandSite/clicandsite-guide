# « Que faire à Paris quand il pleut » FR+EN (05/12/2026) — faits repris des pages du guide (déjà vérifiés : jours de fermeture, tarifs, nocturnes).
import sys; sys.path.insert(0,'/tmp/g')
from winter_gen import build
N=' '
def body(l):
    P='../../paris/'
    if l=='fr':
        r=lambda h,n:f'<a href="{P}{h}/">{n}</a>'
        return (
 f'<p>Il pleut sur Paris{N}? C’est le meilleur moment pour les musées, à condition de connaître leur jour de fermeture{N}: beaucoup ferment le lundi, d’autres le mardi. Voici quoi faire selon le jour, puis dix idées au sec.</p>'
 f'\n<h2>Le bon musée selon le jour</h2><table class="tbl"><thead><tr><th>Jour</th><th>Fermés</th><th>Ouverts, notre choix</th></tr></thead><tbody>'
 f'<tr><td>Lundi</td><td>Orsay, Picasso, Rodin, Catacombes</td><td>{r("louvre","Louvre")}, {r("musee-de-l-orangerie","Orangerie")}, {r("invalides","Invalides")}, {r("musee-grevin","Grévin")}</td></tr>'
 f'<tr><td>Mardi</td><td>Louvre, Orangerie, Fondation Louis Vuitton</td><td>{r("musee-d-orsay","Orsay")}, {r("musee-picasso","Picasso")}, {r("musee-rodin","Rodin")}, {r("catacombes","Catacombes")}</td></tr>'
 f'<tr><td>Mercredi et vendredi</td><td>—</td><td>Le Louvre en nocturne</td></tr>'
 f'<tr><td>Jeudi</td><td>—</td><td>Orsay en nocturne, 12{N}€, jusqu’à 21{N}h{N}45</td></tr>'
 f'<tr><td>Dimanche</td><td>—</td><td>{r("galeries-lafayette","Galeries Lafayette")} de 11{N}h à 20{N}h{N}; le premier dimanche du mois, musée Picasso gratuit</td></tr></tbody></table>'
 f'\n<h2>Dix idées au sec</h2><ul>'
 f'<li>{r("louvre","<strong>Le Louvre</strong>")}{N}: trois heures au minimum, créneau obligatoire, fermé le mardi.</li>'
 f'<li>{r("musee-d-orsay","<strong>Le musée d’Orsay</strong>")}{N}: 16{N}€ en ligne, fermé le lundi{N}; la nocturne du jeudi est moins chère.</li>'
 f'<li>{r("musee-de-l-orangerie","<strong>L’Orangerie</strong>")}{N}: les Nymphéas de Monet en 1{N}h{N}30, 12,50{N}€, de 9{N}h à 18{N}h sauf le mardi.</li>'
 f'<li>{r("sainte-chapelle","<strong>La Sainte-Chapelle</strong>")}{N}: 45{N}minutes sous les vitraux, créneau obligatoire.</li>'
 f'<li>{r("invalides","<strong>Les Invalides</strong>")}{N}: le tombeau de Napoléon et le musée de l’Armée, 17{N}€, ouverts tous les jours de 10{N}h à 18{N}h.</li>'
 f'<li>{r("musee-picasso","<strong>Le musée Picasso</strong>")}, dans le Marais{N}: 16{N}€, de 9{N}h{N}30 à 18{N}h sauf le lundi.</li>'
 f'<li>{r("catacombes","<strong>Les Catacombes</strong>")}{N}: une heure sous terre, réservation obligatoire, fermées le lundi.</li>'
 f'<li>{r("musee-grevin","<strong>Le musée Grévin</strong>")} avec des enfants{N}: 1{N}h{N}30, ouvert de 10{N}h à 18{N}h (9{N}h{N}30-19{N}h le week-end){N}; le billet daté en ligne est moins cher que les 28{N}€ du guichet.</li>'
 f'<li>{r("opera-garnier","<strong>L’Opéra Garnier</strong>")}{N}: le grand escalier et le plafond de Chagall, ouvert tous les jours en journée.</li>'
 f'<li>{r("galeries-lafayette","<strong>Les Galeries Lafayette</strong>")}{N}: la coupole, et le rooftop gratuit quand la pluie s’arrête.</li></ul>'
 f'\n<h2>Bon à savoir</h2><p>Les jours de pluie, tout le monde a la même idée{N}: réservez votre créneau en ligne le matin même, surtout pour le Louvre, l’Orangerie, la Sainte-Chapelle et les Catacombes, où il est obligatoire. Pour l’hiver, voir aussi <a href="../que-faire-a-paris-en-hiver/">que faire à Paris en hiver</a>, et notre <a href="{P}3-jours/">programme de 3 jours à Paris</a>.</p>'
 f'<p class="maj">Horaires et tarifs relevés en novembre 2026 sur les sites officiels des musées{N}; vérifiez avant de partir, ils changent les jours fériés.</p>')
    r=lambda h,n:f'<a href="{P}{h}/">{n}</a>'
    return (
 '<p>Rain in Paris? It is the best time for museums, as long as you know their closing day: many close on Mondays, others on Tuesdays. Here is what to do day by day, then ten dry ideas.</p>'
 '\n<h2>The right museum for each day</h2><table class="tbl"><thead><tr><th>Day</th><th>Closed</th><th>Open, our pick</th></tr></thead><tbody>'
 f'<tr><td>Monday</td><td>Orsay, Picasso, Rodin, Catacombs</td><td>{r("louvre","Louvre")}, {r("musee-de-l-orangerie","Orangerie")}, {r("invalides","Invalides")}, {r("musee-grevin","Grévin")}</td></tr>'
 f'<tr><td>Tuesday</td><td>Louvre, Orangerie, Fondation Louis Vuitton</td><td>{r("musee-d-orsay","Orsay")}, {r("musee-picasso","Picasso")}, {r("musee-rodin","Rodin")}, {r("catacombs","Catacombs")}</td></tr>'
 '<tr><td>Wednesday and Friday</td><td>—</td><td>The Louvre late opening</td></tr>'
 '<tr><td>Thursday</td><td>—</td><td>Orsay late opening, €12, until 9.45 pm</td></tr>'
 f'<tr><td>Sunday</td><td>—</td><td>{r("galeries-lafayette","Galeries Lafayette")} 11 am–8 pm; on the first Sunday of the month, the Picasso Museum is free</td></tr></tbody></table>'
 '\n<h2>Ten dry ideas</h2><ul>'
 f'<li>{r("louvre","<strong>The Louvre</strong>")}: at least three hours, time slot required, closed on Tuesdays.</li>'
 f'<li>{r("musee-d-orsay","<strong>Musée d’Orsay</strong>")}: €16 online, closed on Mondays; the Thursday late opening is cheaper.</li>'
 f'<li>{r("musee-de-l-orangerie","<strong>The Orangerie</strong>")}: Monet’s Water Lilies in 1.5 hours, €12.50, 9 am–6 pm except Tuesday.</li>'
 f'<li>{r("sainte-chapelle","<strong>Sainte-Chapelle</strong>")}: 45 minutes under the stained glass, time slot required.</li>'
 f'<li>{r("invalides","<strong>Les Invalides</strong>")}: Napoleon’s tomb and the Army Museum, €17, open daily 10 am–6 pm.</li>'
 f'<li>{r("musee-picasso","<strong>The Picasso Museum</strong>")} in the Marais: €16, 9.30 am–6 pm except Monday.</li>'
 f'<li>{r("catacombs","<strong>The Catacombs</strong>")}: an hour underground, booking required, closed on Mondays.</li>'
 f'<li>{r("musee-grevin","<strong>Musée Grévin</strong>")} with children: 1.5 hours, open 10 am–6 pm (9.30 am–7 pm at weekends); a dated ticket online is cheaper than €28 at the desk.</li>'
 f'<li>{r("palais-garnier","<strong>Opéra Garnier</strong>")}: the grand staircase and Chagall’s ceiling, open daily during the day.</li>'
 f'<li>{r("galeries-lafayette","<strong>Galeries Lafayette</strong>")}: the dome, and the free rooftop once the rain stops.</li></ul>'
 f'\n<h2>Good to know</h2><p>On rainy days everyone has the same idea: book your time slot online that morning, especially for the Louvre, the Orangerie, Sainte-Chapelle and the Catacombs, where it is required. For winter, see also <a href="../things-to-do-in-paris-in-winter/">things to do in Paris in winter</a>, and our <a href="{P}3-days/">3-day Paris itinerary</a>.</p>'
 '<p class="maj">Opening hours and prices checked in November 2026 on the museums’ official websites; check before you go, they change on public holidays.</p>')
PP=dict(photo='louvre', og='louvre', date='2026-12-05',
 acts=[({'fr':'paris/louvre','en':'paris/louvre'},0),({'fr':'paris/musee-d-orsay','en':'paris/musee-d-orsay'},0),({'fr':'paris/musee-grevin','en':'paris/musee-grevin'},0)],
 fr=dict(path='idees/que-faire-a-paris-quand-il-pleut', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='Paris quand il pleut',
  title='Que faire à Paris quand il pleut : le musée selon le jour',
  desc='Pluie à Paris : quels musées sont ouverts le lundi, le mardi, le dimanche ? Louvre, Orsay, Orangerie, Invalides, Catacombes, Grévin : horaires et prix.',
  h1='Que faire à Paris quand il pleut : le bon musée selon le jour',
  lead='Lundi, Orsay et Picasso ferment ; mardi, c’est le Louvre. Le tableau des musées ouverts jour par jour, et dix idées pour une journée de pluie à Paris.',
  body=body('fr'), book_lead='Billets et visites à réserver avant d’y aller.',
  faq=[('Que faire à Paris quand il pleut'+N+'?','Visiter un grand musée (Louvre, Orsay, Orangerie, Invalides), la Sainte-Chapelle ou les Catacombes, le musée Grévin avec des enfants, ou les Galeries Lafayette. Vérifiez le jour de fermeture : beaucoup de musées ferment le lundi ou le mardi.'),
       ('Quels musées sont ouverts le lundi à Paris'+N+'?','Le Louvre, l’Orangerie, les Invalides et le musée Grévin. Orsay, le musée Picasso, le musée Rodin et les Catacombes sont fermés le lundi.'),
       ('Quels musées sont fermés le mardi à Paris'+N+'?','Le Louvre, l’Orangerie et la Fondation Louis Vuitton. Orsay, Picasso, Rodin et les Catacombes sont ouverts.'),
       ('Que faire à Paris le soir quand il pleut'+N+'?','Le Louvre ouvre en nocturne le mercredi et le vendredi, Orsay le jeudi soir (12 €, jusqu’à 21 h 45).')],
  cards_t='Nos guides de Paris', cards=[dict(href='idees/que-faire-a-paris-en-hiver/',photo='louvre',name='Paris en hiver',txt='Agenda, expos et idées.'),dict(href='paris/musee-d-orsay/',photo='musee-d-orsay',name='Musée d’Orsay',txt='Nocturne du jeudi à 12 €.'),dict(href='paris/musee-grevin/',photo='musee-grevin',name='Musée Grévin',txt='En famille, 1 h 30.')]),
 en=dict(path='ideas/paris-rainy-day', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Paris on a rainy day',
  title='Things to Do in Paris When It Rains: Museums by Day',
  desc='Rain in Paris: which museums are open on Monday, Tuesday, Sunday? Louvre, Orsay, Orangerie, Invalides, Catacombs, Grévin: opening hours and prices.',
  h1='Things to do in Paris when it rains: the right museum for each day',
  lead='On Mondays Orsay and Picasso close; on Tuesdays it is the Louvre. Which museums are open day by day, and ten ideas for a rainy day in Paris.',
  body=body('en'), book_lead='Tickets and tours to book before you go.',
  faq=[('What can I do in Paris when it rains?','Visit a major museum (Louvre, Orsay, Orangerie, Invalides), Sainte-Chapelle or the Catacombs, Musée Grévin with children, or Galeries Lafayette. Check the closing day: many museums close on Monday or Tuesday.'),
       ('Which museums are open on Mondays in Paris?','The Louvre, the Orangerie, Les Invalides and Musée Grévin. Orsay, the Picasso Museum, the Rodin Museum and the Catacombs are closed on Mondays.'),
       ('Which museums are closed on Tuesdays in Paris?','The Louvre, the Orangerie and the Fondation Louis Vuitton. Orsay, Picasso, Rodin and the Catacombs are open.'),
       ('What can I do in Paris on a rainy evening?','The Louvre opens late on Wednesdays and Fridays, Orsay on Thursday evenings (€12, until 9.45 pm).')],
  cards_t='Our Paris guides', cards=[dict(href='ideas/things-to-do-in-paris-in-winter/',photo='louvre',name='Paris in winter',txt='Events, exhibitions and ideas.'),dict(href='paris/musee-d-orsay/',photo='musee-d-orsay',name='Musée d’Orsay',txt='Thursday late opening, €12.'),dict(href='paris/musee-grevin/',photo='musee-grevin',name='Musée Grévin',txt='With family, 1.5 hours.')]))
for l in ('fr','en'):
    assert len(PP[l]['title'])<=58,(l,len(PP[l]['title'])); assert len(PP[l]['desc'])<=160,(l,len(PP[l]['desc']))
for l in ('fr','en'): print(build(PP,l))
