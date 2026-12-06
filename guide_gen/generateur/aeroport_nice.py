# « Aéroport de Nice : bus et tram vers Nice, Monaco, Antibes, Cannes » FR+EN (06/12/2026, passage de 7 h 47) — objectif « sur place », programme 8.
# Sources relevées le 6/12/2026 : nice.aeroport.fr « Transports en commun » (tram ligne 2 T1/T2 → Jean-Médecin < 30 min, toutes les 7-8 min en semaine ;
# navette gratuite T2-T1-Grand Arénas ; ZOU! quais T2 niveau arrivées sorties A1/A3 : 80 Monaco>Menton quai 1, 81 Cannes quai 2, 82 Antibes>Vallauris
# quai 3 ; T1 arrêt sortie A0 « Navette Parkings » ; billet avant de monter, Centre de services T2 (CB), ligne 80 sans contact à bord ; +0,40 € à bord) ;
# fiches horaires ZOU! (valables depuis le 2/06/2026) : ligne 80 21,40 € en agence / 21,80 € à bord, 4-11 ans 10,70/11,10 €, arrêts Monaco Place d'Armes,
# Casino, Office de tourisme, Larvotto ; ligne 82 11 € / 11,40 €, Antibes pôle d'échanges ~47 min, 7h30-21h55 environ toutes les heures, gratuit < 4 ans,
# -50 % 4-11 ans. Ligne 81 : terminus gare SNCF de Cannes (webzine.voyage) ; tarif non relevé → non écrit.
import sys; sys.path.insert(0,'/tmp/g')
from winter_gen import build
N=' '
def body(l):
    if l=='fr':
        C='../../cote-d-azur/'
        return (
 f'<p>En sortant de l’aéroport Nice Côte d’Azur, pas besoin de taxi pour rejoindre <a href="{C}nice/">Nice</a>, <a href="{C}monaco/">Monaco</a>, <a href="{C}antibes/">Antibes</a> ou <a href="{C}cannes/">Cannes</a>{N}: un tram et trois bus express partent du terminal 2. Voici lequel prendre, où le trouver et combien il coûte.</p>'
 f'\n<h2>Quel transport pour quelle ville</h2>'
 f'<table class="tbl"><thead><tr><th>Destination</th><th>Ligne</th><th>Départ (terminal 2)</th><th>Prix</th></tr></thead><tbody>'
 f'<tr><td>Nice centre et port</td><td>Tram ligne 2</td><td>Station du tram, terminaux 1 et 2</td><td>Tarif Lignes d’Azur</td></tr>'
 f'<tr><td>Monaco, puis Menton</td><td>Bus ZOU{N}! 80 Express</td><td>Quai 1</td><td>21,40{N}€ (21,80{N}€ à bord)</td></tr>'
 f'<tr><td>Cannes (gare SNCF)</td><td>Bus ZOU{N}! 81</td><td>Quai 2</td><td>voir la fiche ZOU{N}!</td></tr>'
 f'<tr><td>Antibes, puis Vallauris</td><td>Bus ZOU{N}! 82</td><td>Quai 3</td><td>11{N}€ (11,40{N}€ à bord)</td></tr></tbody></table>'
 f'\n<h2>Vers le centre de Nice{N}: le tram</h2><p>La ligne 2 du tramway dessert les terminaux 1 et 2 et rejoint l’avenue Jean-Médecin en moins de 30 minutes, puis le port. En semaine, il passe environ toutes les 7 à 8 minutes. Une navette gratuite relie le terminal 2, le terminal 1 et la station Grand Arénas.</p>'
 f'\n<h2>Vers Monaco, Antibes et Cannes{N}: les bus express</h2><ul>'
 f'<li><strong>Où{N}?</strong> Au terminal 2, au niveau des arrivées, sorties A1 ou A3 (quais 1, 2 et 3). Au terminal 1, les bus s’arrêtent à la demande à la sortie A0, arrêt «{N}Navette Parkings{N}», après leur départ du terminal 2.</li>'
 f'<li><strong>Le billet</strong> s’achète avant de monter, au Centre de services du terminal 2 (carte bancaire). Dans le bus, il coûte 0,40{N}€ de plus. Sur la ligne 80, on peut aussi payer par carte sans contact au valideur.</li>'
 f'<li><strong>Ligne 80 pour Monaco</strong>{N}: arrêts place d’Armes, Casino, office de tourisme et Larvotto, puis Menton. 10,70{N}€ pour les 4-11 ans.</li>'
 f'<li><strong>Ligne 82 pour Antibes</strong>{N}: environ 47 minutes jusqu’au pôle d’échanges d’Antibes, un bus à peu près toutes les heures de 7{N}h{N}30 à 21{N}h{N}55 (grille en vigueur depuis juin 2026).</li>'
 f'<li><strong>Enfants</strong>{N}: gratuit pour les moins de 4 ans, moitié prix de 4 à 11 ans sur un aller simple des lignes express.</li></ul>'
 f'\n<h2>Bon à savoir</h2><p>Les horaires des bus varient selon la saison{N}: consultez la fiche de la ligne sur le site ZOU{N}! de la Région Sud avant un vol tôt le matin ou tard le soir. Le tram ne circule pas le 1er{N}mai. Une fois sur place, voir <a href="../que-faire-a-nice-quand-il-pleut/">que faire à Nice quand il pleut</a> ou <a href="../cote-d-azur-25-decembre-1er-janvier/">ce qui est ouvert le 25{N}décembre et le 1er{N}janvier</a>.</p>'
 f'<p class="maj">Lignes, quais et tarifs relevés le 6{N}décembre 2026 sur le site de l’aéroport Nice Côte d’Azur et sur les fiches horaires ZOU{N}! (Région Sud){N}; ils peuvent changer, vérifiez avant de partir.</p>')
    C='../../french-riviera/'
    return (
 f'<p>Leaving Nice Côte d’Azur airport, you don’t need a taxi to reach <a href="{C}nice/">Nice</a>, <a href="{C}monaco/">Monaco</a>, <a href="{C}antibes/">Antibes</a> or <a href="{C}cannes/">Cannes</a>: a tram and three express buses leave from Terminal 2. Here is which one to take, where to find it and what it costs.</p>'
 '\n<h2>Which transport for which town</h2>'
 '<table class="tbl"><thead><tr><th>Destination</th><th>Line</th><th>Departure (Terminal 2)</th><th>Price</th></tr></thead><tbody>'
 '<tr><td>Nice centre and port</td><td>Tram line 2</td><td>Tram stop, Terminals 1 and 2</td><td>Lignes d’Azur fare</td></tr>'
 '<tr><td>Monaco, then Menton</td><td>ZOU! bus 80 Express</td><td>Bay 1</td><td>€21.40 (€21.80 on board)</td></tr>'
 '<tr><td>Cannes (train station)</td><td>ZOU! bus 81</td><td>Bay 2</td><td>see the ZOU! timetable</td></tr>'
 '<tr><td>Antibes, then Vallauris</td><td>ZOU! bus 82</td><td>Bay 3</td><td>€11 (€11.40 on board)</td></tr></tbody></table>'
 '\n<h2>To central Nice: the tram</h2><p>Tram line 2 serves Terminals 1 and 2 and reaches Avenue Jean-Médecin in under 30 minutes, then the port. On weekdays it runs about every 7 to 8 minutes. A free shuttle links Terminal 2, Terminal 1 and the Grand Arénas stop.</p>'
 '\n<h2>To Monaco, Antibes and Cannes: the express buses</h2><ul>'
 '<li><strong>Where?</strong> At Terminal 2, on the arrivals level, exits A1 or A3 (bays 1, 2 and 3). At Terminal 1, buses stop on request at exit A0, “Navette Parkings” stop, after leaving Terminal 2.</li>'
 '<li><strong>Tickets</strong> are bought before boarding, at the Terminal 2 Service Centre (bank card). On board they cost €0.40 more. On line 80 you can also pay by contactless card at the validator.</li>'
 '<li><strong>Line 80 to Monaco</strong>: stops at Place d’Armes, Casino, the tourist office and Larvotto, then Menton. €10.70 for ages 4-11.</li>'
 '<li><strong>Line 82 to Antibes</strong>: about 47 minutes to the Antibes bus and rail hub, roughly one bus an hour from 7.30 am to 9.55 pm (timetable in force since June 2026).</li>'
 '<li><strong>Children</strong>: free under 4, half price for ages 4 to 11 on a single ticket on the express lines.</li></ul>'
 '\n<h2>Good to know</h2><p>Bus times vary with the season: check the line timetable on the Région Sud ZOU! website before an early or late flight. The tram does not run on 1 May. Once there, see <a href="../nice-rainy-day/">things to do in Nice when it rains</a> or <a href="../french-riviera-christmas-day-new-years-day/">what is open on 25 December and 1 January</a>.</p>'
 '<p class="maj">Lines, bays and fares checked on 6 December 2026 on the Nice Côte d’Azur airport website and the ZOU! (Région Sud) timetables; they may change, check before you go.</p>')
P=dict(photo='promenade-des-anglais', og='promenade-des-anglais', date='2026-12-06',
 acts=[({'fr':'cote-d-azur/nice','en':'french-riviera/nice'},0),({'fr':'idees/que-faire-a-monaco-quand-il-pleut','en':'ideas/monaco-rainy-day'},0)],
 fr=dict(path='idees/aeroport-de-nice-monaco-antibes-cannes', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='Depuis l’aéroport de Nice',
  title='Aéroport de Nice : bus pour Monaco, Antibes et Cannes',
  desc='Depuis l’aéroport de Nice : tram 2 pour le centre (moins de 30 min), bus 80 pour Monaco (21,40 €), 82 pour Antibes (11 €), 81 pour Cannes. Quais et billets.',
  h1='Aéroport de Nice : comment aller à Nice, Monaco, Antibes ou Cannes',
  lead='Un tram pour le centre de Nice, trois bus express pour Monaco, Antibes et Cannes : les quais, les prix et où acheter son billet en sortant de l’avion.',
  body=body('fr'), book_lead='Une fois arrivé, quelques visites à réserver.',
  faq=[('Comment aller de l’aéroport de Nice à Monaco'+N+'?','Avec le bus ZOU ! 80 Express, quai 1 du terminal 2 (sorties A1 ou A3) : 21,40 € le billet acheté avant de monter, 21,80 € à bord. Il s’arrête place d’Armes, au Casino, à l’office de tourisme et au Larvotto.'),
       ('Comment aller de l’aéroport de Nice à Antibes'+N+'?','Avec le bus ZOU ! 82, quai 3 du terminal 2 : 11 € (11,40 € à bord), environ 47 minutes jusqu’au pôle d’échanges d’Antibes, à peu près un bus par heure de 7 h 30 à 21 h 55.'),
       ('Comment aller de l’aéroport de Nice à Cannes'+N+'?','Avec le bus ZOU ! 81, quai 2 du terminal 2, jusqu’à la gare SNCF de Cannes. Achetez le billet avant de monter.'),
       ('Comment aller de l’aéroport au centre de Nice'+N+'?','Avec la ligne 2 du tramway, depuis les terminaux 1 et 2 : moins de 30 minutes jusqu’à l’avenue Jean-Médecin, un tram toutes les 7 à 8 minutes en semaine.')],
  cards_t='Nos guides de la Côte d’Azur', cards=[dict(href='cote-d-azur/nice/',photo='nice',name='Nice',txt='Vieux-Nice, Promenade et marchés.'),dict(href='cote-d-azur/monaco/',photo='jardin-exotique-monaco',name='Monaco',txt='Le Rocher et Monte-Carlo.'),dict(href='cote-d-azur/antibes/',photo='antibes',name='Antibes',txt='Remparts, Picasso et port Vauban.')]),
 en=dict(path='ideas/nice-airport-to-monaco-antibes-cannes', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='From Nice airport',
  title='Nice Airport to Monaco, Antibes and Cannes by Bus',
  desc='From Nice airport: tram 2 to the centre (under 30 min), bus 80 to Monaco (€21.40), 82 to Antibes (€11), 81 to Cannes. Bays and tickets.',
  h1='Nice airport: how to get to Nice, Monaco, Antibes or Cannes',
  lead='A tram to central Nice, three express buses to Monaco, Antibes and Cannes: the bays, the fares and where to buy your ticket as you leave the plane.',
  body=body('en'), book_lead='Once you arrive, a few tours to book.',
  faq=[('How do I get from Nice airport to Monaco?','Take the ZOU! bus 80 Express from bay 1 at Terminal 2 (exits A1 or A3): €21.40 if you buy before boarding, €21.80 on board. It stops at Place d’Armes, the Casino, the tourist office and Larvotto.'),
       ('How do I get from Nice airport to Antibes?','Take the ZOU! bus 82 from bay 3 at Terminal 2: €11 (€11.40 on board), about 47 minutes to the Antibes bus and rail hub, roughly one bus an hour from 7.30 am to 9.55 pm.'),
       ('How do I get from Nice airport to Cannes?','Take the ZOU! bus 81 from bay 2 at Terminal 2, to Cannes train station. Buy your ticket before boarding.'),
       ('How do I get from the airport to central Nice?','Take tram line 2 from Terminals 1 and 2: under 30 minutes to Avenue Jean-Médecin, a tram every 7 to 8 minutes on weekdays.')],
  cards_t='Our French Riviera guides', cards=[dict(href='french-riviera/nice/',photo='nice',name='Nice',txt='Old Nice, the Promenade and markets.'),dict(href='french-riviera/monaco/',photo='jardin-exotique-monaco',name='Monaco',txt='The Rock and Monte-Carlo.'),dict(href='french-riviera/antibes/',photo='antibes',name='Antibes',txt='Ramparts, Picasso and Port Vauban.')]))
for l in ('fr','en'):
    assert len(P[l]['title'])<=58,(l,len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,len(P[l]['desc']))
for l in ('fr','en'): print(build(P,l))
