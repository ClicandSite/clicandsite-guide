# « Aéroport CDG → Paris » et « Aéroport d'Orly → Paris » FR+EN (07/12/2026, passage de 1 h 47) — objectif « sur place », programme 8.
# Sources relevées le 7/12/2026 :
#  - RATP (ratp.fr, Ticket Paris Région <> Aéroports) : 14 € plein tarif depuis le 1/01/2026, 7 € réduit, valable 2 h en métro, RER, train et Orlyval, correspondances comprises,
#    entre toute gare d'Île-de-France et Orly ou CDG. Concordant : IDFM « fin du RoissyBus » (RER B 14 € tarif aéroport), paris-mobilites.fr (màj 13/10/2026).
#  - IDFM « RoissyBus s'arrête » : fin définitive le 1/03/2026 ; RER B toutes les 6-15 min, ~4 h 50-minuit, compris dans Navigo mois/annuel toutes zones ;
#    bus 350 (Porte de la Chapelle, 15-35 min, 60-80 min de trajet), 351 (Nation, 15-30 min, 70-90 min), ticket Bus-Tram ou abonnement.
#  - cdgfacile.com (màj 17/11/2026) : RER B ~35 min jusqu'à Gare du Nord ; gares CDG 1 (T1, T3, Roissypole) et CDG 2 (T2 + gare TGV) ; certains trains terminus Mitry-Claye ;
#    ticket Métro-Train-RER ordinaire non valable ; la nuit, Noctilien vers Gare de l'Est. Euronews (28/04/2026) : 34 min jusqu'à Gare du Nord.
#  - CDG Express : mise en service annoncée le 28/03/2027 (euronews 28/04/2026, ulysse 30/05/2026), Gare de l'Est ↔ CDG T2, ~20 min. Prix : une seule source → non écrit.
#  - IDFM « La ligne 14 remplace Orlybus » : Orlybus fermé le 3/03/2025 ; ligne 14 Orly ↔ Châtelet-Les Halles ~25 min.
#  - SNCF Connect (fiche T7) : T7 Villejuif-Louis Aragon (métro 7) ↔ Athis-Mons, arrêt « Aéroport d'Orly - Terminal 4 », ticket Bus-Tram 2,05 € (1,05 € réduit).
#    Ticket Métro-Train-RER 2,55 € (paris-mobilites.fr + parisbytrain, tarifs au 1/01/2026). Durée T7 + métro 7 ~65 min (parisbytrain) → « plus d'une heure ».
#  - service-public.gouv.fr (vérifié le 13/08/2026) : forfaits taxi CDG 56 € rive droite / 65 € rive gauche ; Orly 45 € rive droite / 36 € rive gauche.
import sys, re; sys.path.insert(0,'/tmp/g')
from winter_gen import build, FR, EN
N=' '
NOTE_FR='<p class="maj">Prix et horaires relevés le 7{N}décembre 2026 (RATP, Île-de-France Mobilités, Service-Public.fr){N}; ils peuvent changer, vérifiez avant de partir.</p>'.format(N=N)
NOTE_EN='<p class="maj">Fares and times checked on 7 December 2026 (RATP, Île-de-France Mobilités, Service-Public.fr); they may change, check before you go.</p>'
def cdg(l):
    P='../../paris/'
    if l=='fr': return (
 f'<p>Depuis l’aéroport Paris-Charles-de-Gaulle (Roissy), le plus simple pour rejoindre le centre de Paris reste le <strong>RER B</strong>{N}: environ 35 minutes jusqu’à la gare du Nord, pour 14{N}€. Attention, le <strong>Roissybus</strong> n’existe plus{N}: il s’est arrêté définitivement le 1er{N}mars 2026. Voici les autres solutions, avec leurs prix.</p>'
 f'\n<h2>Les solutions en un coup d’œil</h2>'
 f'<table class="tbl"><thead><tr><th>Transport</th><th>Jusqu’à</th><th>Durée</th><th>Prix</th></tr></thead><tbody>'
 f'<tr><td>RER B</td><td>Gare du Nord, Châtelet-Les Halles, Saint-Michel</td><td>environ 35{N}min jusqu’à la gare du Nord</td><td>14{N}€ (ticket Paris Région &lt;&gt; Aéroports), 7{N}€ en tarif réduit</td></tr>'
 f'<tr><td>Bus 350</td><td>Porte de la Chapelle</td><td>60 à 80{N}min</td><td>ticket Bus-Tram, 2,05{N}€</td></tr>'
 f'<tr><td>Bus 351</td><td>Nation</td><td>70 à 90{N}min</td><td>ticket Bus-Tram, 2,05{N}€</td></tr>'
 f'<tr><td>Taxi</td><td>votre adresse à Paris</td><td>selon la circulation</td><td>forfait 56{N}€ rive droite, 65{N}€ rive gauche</td></tr></tbody></table>'
 f'\n<h2>Le RER B, la solution la plus rapide</h2><ul>'
 f'<li><strong>Deux gares à l’aéroport</strong>{N}: «{N}Aéroport Charles de Gaulle 1{N}» pour les terminaux 1 et 3, et «{N}Aéroport Charles de Gaulle 2{N}» pour le terminal 2 et la gare TGV.</li>'
 f'<li><strong>Fréquence</strong>{N}: un train toutes les 6 à 15 minutes, d’environ 5{N}h à minuit.</li>'
 f'<li><strong>Le bon ticket</strong>{N}: le ticket Paris Région &lt;&gt; Aéroports, 14{N}€, valable deux heures, correspondances en métro et RER comprises. Le ticket de métro ordinaire n’est <strong>pas</strong> accepté à l’aéroport. Le passe Navigo mensuel ou annuel toutes zones, lui, est valable.</li>'
 f'<li><strong>Vers l’aéroport</strong>, vérifiez la destination sur les écrans du quai{N}: certains RER B finissent à Mitry-Claye et ne vont pas à l’aéroport.</li></ul>'
 f'\n<h2>Moins cher{N}: les bus 350 et 351</h2><p>Avec un simple ticket Bus-Tram à 2,05{N}€, le bus 350 rejoint la porte de la Chapelle et le bus 351 la place de la Nation. C’est beaucoup plus long (une heure à une heure et demie) et peu pratique avec de grosses valises, mais c’est la solution la moins chère. La nuit, quand le RER ne circule plus, des bus Noctilien relient l’aéroport à la gare de l’Est.</p>'
 f'\n<h2>Le taxi{N}: un prix fixe</h2><p>Entre Roissy-CDG et Paris, le taxi applique un forfait{N}: 56{N}€ pour la rive droite, 65{N}€ pour la rive gauche, quel que soit le compteur. Prenez les taxis à la file officielle, à la sortie des terminaux.</p>'
 f'\n<h2>Bientôt{N}: le CDG Express</h2><p>Un train direct entre la gare de l’Est et le terminal 2, en une vingtaine de minutes, doit entrer en service le 28{N}mars 2027. D’ici là, le RER B reste la solution la plus rapide.</p>'
 f'\n<h2>Une fois à Paris</h2><p>Le RER B s’arrête à <a href="{P}chatelet-les-halles/">Châtelet-Les Halles</a>, au cœur de Paris, puis à Saint-Michel, à deux pas de <a href="{P}notre-dame/">Notre-Dame</a>. Pour la suite du séjour, voir <a href="{P}3-jours/">Paris en 3 jours</a>, et pour un vol vers le sud de Paris, <a href="../aeroport-d-orly-paris/">comment aller de l’aéroport d’Orly à Paris</a>.</p>'
 +NOTE_FR)
    return (
 '<p>From Paris-Charles de Gaulle airport (Roissy), the easiest way into central Paris is still the <strong>RER B</strong> train: about 35 minutes to Gare du Nord, for €14. Note that the <strong>Roissybus</strong> no longer exists: it stopped for good on 1 March 2026. Here are the other options, with their fares.</p>'
 '\n<h2>The options at a glance</h2>'
 '<table class="tbl"><thead><tr><th>Transport</th><th>To</th><th>Time</th><th>Fare</th></tr></thead><tbody>'
 '<tr><td>RER B</td><td>Gare du Nord, Châtelet-Les Halles, Saint-Michel</td><td>about 35 min to Gare du Nord</td><td>€14 (Paris Region &lt;&gt; Airports ticket), €7 reduced</td></tr>'
 '<tr><td>Bus 350</td><td>Porte de la Chapelle</td><td>60 to 80 min</td><td>Bus-Tram ticket, €2.05</td></tr>'
 '<tr><td>Bus 351</td><td>Nation</td><td>70 to 90 min</td><td>Bus-Tram ticket, €2.05</td></tr>'
 '<tr><td>Taxi</td><td>your address in Paris</td><td>depends on traffic</td><td>flat fare €56 Right Bank, €65 Left Bank</td></tr></tbody></table>'
 '\n<h2>The RER B, the fastest option</h2><ul>'
 '<li><strong>Two stations at the airport</strong>: “Aéroport Charles de Gaulle 1” for Terminals 1 and 3, and “Aéroport Charles de Gaulle 2” for Terminal 2 and the TGV station.</li>'
 '<li><strong>Frequency</strong>: a train every 6 to 15 minutes, from about 5 am to midnight.</li>'
 '<li><strong>The right ticket</strong>: the Paris Region &lt;&gt; Airports ticket, €14, valid for two hours, metro and RER connections included. The ordinary metro ticket is <strong>not</strong> accepted at the airport. A monthly or annual all-zone Navigo pass is valid.</li>'
 '<li><strong>Going to the airport</strong>, check the destination on the platform screens: some RER B trains end at Mitry-Claye and do not go to the airport.</li></ul>'
 '\n<h2>Cheaper: buses 350 and 351</h2><p>With a simple €2.05 Bus-Tram ticket, bus 350 runs to Porte de la Chapelle and bus 351 to Place de la Nation. It is much slower (one hour to an hour and a half) and awkward with big suitcases, but it is the cheapest option. At night, when the RER has stopped, Noctilien buses link the airport with Gare de l’Est.</p>'
 '\n<h2>Taxis: a fixed price</h2><p>Between Roissy-CDG and Paris, taxis charge a flat fare: €56 to the Right Bank, €65 to the Left Bank, whatever the meter says. Take a taxi from the official rank outside the terminals.</p>'
 '\n<h2>Coming soon: CDG Express</h2><p>A direct train between Gare de l’Est and Terminal 2, taking about twenty minutes, is due to start on 28 March 2027. Until then, the RER B remains the fastest option.</p>'
 f'\n<h2>Once in Paris</h2><p>The RER B stops at <a href="{P}chatelet-les-halles/">Châtelet-Les Halles</a>, in the heart of Paris, then at Saint-Michel, a short walk from <a href="{P}notre-dame/">Notre-Dame</a>. For the rest of your stay, see <a href="{P}3-days/">Paris in 3 days</a>, and if you fly into the south of Paris, <a href="../orly-airport-to-paris/">how to get from Orly airport to Paris</a>.</p>'
 +NOTE_EN)
def orly(l):
    P='../../paris/'
    if l=='fr': return (
 f'<p>Depuis l’aéroport d’Orly, la <strong>ligne 14 du métro</strong> rejoint Châtelet-Les Halles en 25 minutes environ, sans changement, pour 14{N}€. L’Orlybus, lui, n’existe plus depuis le 3{N}mars 2025. Voici toutes les solutions pour aller dans Paris, avec leurs prix.</p>'
 f'\n<h2>Les solutions en un coup d’œil</h2>'
 f'<table class="tbl"><thead><tr><th>Transport</th><th>Jusqu’à</th><th>Durée</th><th>Prix</th></tr></thead><tbody>'
 f'<tr><td>Métro ligne 14</td><td>Châtelet-Les Halles, puis Pyramides, Madeleine, Saint-Lazare</td><td>environ 25{N}min jusqu’à Châtelet</td><td>14{N}€ (ticket Paris Région &lt;&gt; Aéroports), 7{N}€ en tarif réduit</td></tr>'
 f'<tr><td>Orlyval + RER B</td><td>Antony, puis Denfert-Rochereau, Saint-Michel, Châtelet</td><td>un peu plus long que la ligne 14</td><td>même ticket à 14{N}€</td></tr>'
 f'<tr><td>Tram T7 + métro 7</td><td>Villejuif-Louis Aragon, puis le centre</td><td>plus d’une heure</td><td>ticket Bus-Tram 2,05{N}€ + ticket métro 2,55{N}€</td></tr>'
 f'<tr><td>Taxi</td><td>votre adresse à Paris</td><td>selon la circulation</td><td>forfait 36{N}€ rive gauche, 45{N}€ rive droite</td></tr></tbody></table>'
 f'\n<h2>La ligne 14, la plus simple</h2><ul>'
 f'<li><strong>Directe et fréquente</strong>{N}: un métro toutes les deux minutes environ, jusqu’à Châtelet-Les Halles en 25 minutes, puis Pyramides (le Louvre et l’Opéra), Madeleine et Saint-Lazare.</li>'
 f'<li><strong>Le bon ticket</strong>{N}: le ticket Paris Région &lt;&gt; Aéroports, 14{N}€, valable deux heures avec les correspondances en métro et RER. Le ticket de métro ordinaire ne suffit pas pour la station de l’aéroport.</li>'
 f'<li><strong>Le même ticket</strong> vaut aussi pour l’Orlyval, le petit métro automatique qui relie l’aéroport à la gare RER d’Antony (RER B).</li></ul>'
 f'\n<h2>Moins cher{N}: le tram T7</h2><p>Le tramway T7 s’arrête à l’aéroport (arrêt «{N}Aéroport d’Orly - Terminal 4{N}») et rejoint Villejuif-Louis Aragon, terminus de la ligne 7 du métro. Il faut un ticket Bus-Tram (2,05{N}€) pour le tram, puis un ticket de métro (2,55{N}€). Comptez plus d’une heure jusqu’au centre de Paris{N}: c’est la solution des petits budgets, pas des voyageurs pressés.</p>'
 f'\n<h2>Le taxi{N}: un prix fixe</h2><p>Entre Orly et Paris, le taxi applique un forfait{N}: 36{N}€ pour la rive gauche, 45{N}€ pour la rive droite. Prenez-le à la file officielle, à la sortie des terminaux.</p>'
 f'\n<h2>Une fois à Paris</h2><p>Depuis <a href="{P}chatelet-les-halles/">Châtelet-Les Halles</a>, tout le centre est à portée de métro, et le <a href="{P}quartier-latin/">Quartier latin</a> à quelques minutes à pied. Pour organiser le séjour, voir <a href="{P}3-jours/">Paris en 3 jours</a>. Vous atterrissez plutôt au nord{N}? Voir <a href="../aeroport-cdg-roissy-paris/">comment aller de l’aéroport CDG à Paris</a>.</p>'
 +NOTE_FR)
    return (
 '<p>From Orly airport, <strong>metro line 14</strong> reaches Châtelet-Les Halles in about 25 minutes, with no change, for €14. The Orlybus no longer exists: it stopped on 3 March 2025. Here are all the ways into Paris, with their fares.</p>'
 '\n<h2>The options at a glance</h2>'
 '<table class="tbl"><thead><tr><th>Transport</th><th>To</th><th>Time</th><th>Fare</th></tr></thead><tbody>'
 '<tr><td>Metro line 14</td><td>Châtelet-Les Halles, then Pyramides, Madeleine, Saint-Lazare</td><td>about 25 min to Châtelet</td><td>€14 (Paris Region &lt;&gt; Airports ticket), €7 reduced</td></tr>'
 '<tr><td>Orlyval + RER B</td><td>Antony, then Denfert-Rochereau, Saint-Michel, Châtelet</td><td>a little longer than line 14</td><td>same €14 ticket</td></tr>'
 '<tr><td>Tram T7 + metro 7</td><td>Villejuif-Louis Aragon, then the centre</td><td>over an hour</td><td>€2.05 Bus-Tram ticket + €2.55 metro ticket</td></tr>'
 '<tr><td>Taxi</td><td>your address in Paris</td><td>depends on traffic</td><td>flat fare €36 Left Bank, €45 Right Bank</td></tr></tbody></table>'
 '\n<h2>Line 14, the easiest option</h2><ul>'
 '<li><strong>Direct and frequent</strong>: a train roughly every two minutes, to Châtelet-Les Halles in 25 minutes, then Pyramides (for the Louvre and the Opéra), Madeleine and Saint-Lazare.</li>'
 '<li><strong>The right ticket</strong>: the Paris Region &lt;&gt; Airports ticket, €14, valid for two hours including metro and RER connections. An ordinary metro ticket is not enough for the airport station.</li>'
 '<li><strong>The same ticket</strong> also covers Orlyval, the small driverless shuttle train between the airport and Antony RER station (RER B).</li></ul>'
 '\n<h2>Cheaper: tram T7</h2><p>Tram T7 stops at the airport (“Aéroport d’Orly - Terminal 4” stop) and runs to Villejuif-Louis Aragon, the end of metro line 7. You need a Bus-Tram ticket (€2.05) for the tram, then a metro ticket (€2.55). Allow over an hour to central Paris: an option for tight budgets, not for travellers in a hurry.</p>'
 '\n<h2>Taxis: a fixed price</h2><p>Between Orly and Paris, taxis charge a flat fare: €36 to the Left Bank, €45 to the Right Bank. Take one from the official rank outside the terminals.</p>'
 f'\n<h2>Once in Paris</h2><p>From <a href="{P}chatelet-les-halles/">Châtelet-Les Halles</a>, the whole centre is a short metro ride away, and the <a href="{P}latin-quarter/">Latin Quarter</a> a few minutes’ walk. To plan your stay, see <a href="{P}3-days/">Paris in 3 days</a>. Landing north of Paris instead? See <a href="../cdg-airport-to-paris/">how to get from CDG airport to Paris</a>.</p>'
 +NOTE_EN)
ACTS=[({'fr':'paris/tour-eiffel','en':'paris/eiffel-tower'},0),({'fr':'paris/louvre','en':'paris/louvre'},0)]
PC=dict(photo='arc-de-triomphe', og='arc-de-triomphe', date='2026-12-07', acts=ACTS,
 fr=dict(path='idees/aeroport-cdg-roissy-paris', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De l’aéroport CDG à Paris',
  title='Aéroport CDG - Paris : RER B, bus, taxi et prix',
  desc='De Roissy-CDG à Paris : RER B 14 € (35 min jusqu’à la gare du Nord), bus 350 et 351 à 2,05 €, taxi 56 ou 65 €. Le Roissybus n’existe plus.',
  h1='Comment aller de l’aéroport Charles-de-Gaulle à Paris',
  lead='RER B, bus ou taxi : les trois façons de rejoindre Paris depuis Roissy-CDG, avec la durée, le prix et le bon ticket. Le Roissybus s’est arrêté le 1er mars 2026.',
  body=cdg('fr'), book_lead='Une fois à Paris, les visites à réserver.',
  faq=[('Comment aller de l’aéroport CDG à Paris'+N+'?','Le plus simple est le RER B, depuis les gares « Aéroport Charles de Gaulle 1 » (terminaux 1 et 3) ou « 2 » (terminal 2) : environ 35 minutes jusqu’à la gare du Nord, puis Châtelet et Saint-Michel. Le billet coûte 14 €.'),
       ('Combien coûte le RER B entre Roissy et Paris'+N+'?','14 € avec le ticket Paris Région <> Aéroports (7 € en tarif réduit), valable deux heures avec les correspondances. Le ticket de métro ordinaire n’est pas accepté à l’aéroport.'),
       ('Le Roissybus existe-t-il encore'+N+'?','Non, le Roissybus s’est arrêté définitivement le 1er mars 2026. Les bus 350 (porte de la Chapelle) et 351 (Nation) restent, avec un ticket Bus-Tram à 2,05 €.'),
       ('Quel est le prix du taxi entre CDG et Paris'+N+'?','Un forfait de 56 € pour la rive droite et de 65 € pour la rive gauche.'),
       ('Quand ouvre le CDG Express'+N+'?','Sa mise en service est annoncée pour le 28 mars 2027, entre la gare de l’Est et le terminal 2, en une vingtaine de minutes.')],
  cards_t='Nos guides de Paris', cards=[dict(href='paris/chatelet-les-halles/',photo='chatelet-les-halles',name='Châtelet-Les Halles',txt='Le cœur de Paris, sur le RER B.'),dict(href='paris/notre-dame/',photo='notre-dame',name='Notre-Dame',txt='À deux pas de Saint-Michel.'),dict(href='paris/tour-eiffel/',photo='tour-eiffel',name='La tour Eiffel',txt='Billets et horaires.')]),
 en=dict(path='ideas/cdg-airport-to-paris', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='CDG airport to Paris',
  title='CDG Airport to Paris: RER B, Bus, Taxi and Fares',
  desc='From Roissy-CDG to Paris: RER B €14 (35 min to Gare du Nord), buses 350 and 351 for €2.05, taxi €56 or €65. The Roissybus no longer runs.',
  h1='How to get from Charles de Gaulle airport to Paris',
  lead='RER B, bus or taxi: the three ways into Paris from Roissy-CDG, with journey time, fare and the right ticket. The Roissybus stopped on 1 March 2026.',
  body=cdg('en'), book_lead='Once in Paris, tours to book.',
  faq=[('How do I get from CDG airport to Paris?','The easiest way is the RER B, from the “Aéroport Charles de Gaulle 1” (Terminals 1 and 3) or “2” (Terminal 2) stations: about 35 minutes to Gare du Nord, then Châtelet and Saint-Michel. The ticket costs €14.'),
       ('How much is the RER B from Roissy to Paris?','€14 with the Paris Region <> Airports ticket (€7 reduced), valid for two hours including connections. The ordinary metro ticket is not accepted at the airport.'),
       ('Does the Roissybus still run?','No, the Roissybus stopped for good on 1 March 2026. Buses 350 (Porte de la Chapelle) and 351 (Nation) still run, with a €2.05 Bus-Tram ticket.'),
       ('How much is a taxi from CDG to Paris?','A flat fare of €56 to the Right Bank and €65 to the Left Bank.'),
       ('When does CDG Express open?','It is due to start on 28 March 2027, between Gare de l’Est and Terminal 2, in about twenty minutes.')],
  cards_t='Our Paris guides', cards=[dict(href='paris/chatelet-les-halles/',photo='chatelet-les-halles',name='Châtelet-Les Halles',txt='The heart of Paris, on the RER B.'),dict(href='paris/notre-dame/',photo='notre-dame',name='Notre-Dame',txt='A short walk from Saint-Michel.'),dict(href='paris/eiffel-tower/',photo='tour-eiffel',name='The Eiffel Tower',txt='Tickets and opening hours.')]))
PO=dict(photo='chatelet-les-halles', og='chatelet-les-halles', date='2026-12-07', acts=ACTS,
 fr=dict(path='idees/aeroport-d-orly-paris', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De l’aéroport d’Orly à Paris',
  title='Aéroport d’Orly - Paris : métro 14, tram, taxi et prix',
  desc='D’Orly à Paris : métro 14 jusqu’à Châtelet en 25 min (14 €), Orlyval + RER B, tram T7 moins cher, taxi 36 ou 45 €. L’Orlybus n’existe plus.',
  h1='Comment aller de l’aéroport d’Orly à Paris',
  lead='Métro 14, Orlyval, tram ou taxi : toutes les façons de rejoindre Paris depuis Orly, avec la durée, le prix et le bon ticket.',
  body=orly('fr'), book_lead='Une fois à Paris, les visites à réserver.',
  faq=[('Comment aller de l’aéroport d’Orly à Paris'+N+'?','Le plus simple est la ligne 14 du métro, directe jusqu’à Châtelet-Les Halles en 25 minutes environ, puis Pyramides, Madeleine et Saint-Lazare. Le billet coûte 14 €.'),
       ('Quel ticket pour la ligne 14 à Orly'+N+'?','Le ticket Paris Région <> Aéroports, à 14 € (7 € en tarif réduit), valable deux heures avec les correspondances. Il vaut aussi pour l’Orlyval.'),
       ('L’Orlybus existe-t-il encore'+N+'?','Non, l’Orlybus a fermé le 3 mars 2025 : la ligne 14 l’a remplacé.'),
       ('Quel est le prix du taxi entre Orly et Paris'+N+'?','Un forfait de 36 € pour la rive gauche et de 45 € pour la rive droite.'),
       ('Quelle est la solution la moins chère depuis Orly'+N+'?','Le tram T7 jusqu’à Villejuif-Louis Aragon (ticket Bus-Tram à 2,05 €), puis la ligne 7 du métro (ticket à 2,55 €). Comptez plus d’une heure.')],
  cards_t='Nos guides de Paris', cards=[dict(href='paris/chatelet-les-halles/',photo='chatelet-les-halles',name='Châtelet-Les Halles',txt='Le terminus de la ligne 14.'),dict(href='paris/quartier-latin/',photo='quartier-latin',name='Le Quartier latin',txt='Rive gauche, près du centre.'),dict(href='paris/louvre/',photo='louvre',name='Le Louvre',txt='Station Pyramides, sur la ligne 14.')]),
 en=dict(path='ideas/orly-airport-to-paris', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Orly airport to Paris',
  title='Orly Airport to Paris: Metro 14, Tram, Taxi and Fares',
  desc='From Orly to Paris: metro 14 to Châtelet in 25 min (€14), Orlyval + RER B, the cheaper tram T7, taxi €36 or €45. The Orlybus no longer runs.',
  h1='How to get from Orly airport to Paris',
  lead='Metro 14, Orlyval, tram or taxi: every way into Paris from Orly, with journey time, fare and the right ticket.',
  body=orly('en'), book_lead='Once in Paris, tours to book.',
  faq=[('How do I get from Orly airport to Paris?','The easiest way is metro line 14, direct to Châtelet-Les Halles in about 25 minutes, then Pyramides, Madeleine and Saint-Lazare. The ticket costs €14.'),
       ('Which ticket do I need for line 14 at Orly?','The Paris Region <> Airports ticket, €14 (€7 reduced), valid for two hours including connections. It also covers Orlyval.'),
       ('Does the Orlybus still run?','No, the Orlybus closed on 3 March 2025: metro line 14 replaced it.'),
       ('How much is a taxi from Orly to Paris?','A flat fare of €36 to the Left Bank and €45 to the Right Bank.'),
       ('What is the cheapest way from Orly to Paris?','Tram T7 to Villejuif-Louis Aragon (€2.05 Bus-Tram ticket), then metro line 7 (€2.55 ticket). Allow over an hour.')],
  cards_t='Our Paris guides', cards=[dict(href='paris/chatelet-les-halles/',photo='chatelet-les-halles',name='Châtelet-Les Halles',txt='The end of line 14.'),dict(href='paris/latin-quarter/',photo='quartier-latin',name='The Latin Quarter',txt='Left Bank, near the centre.'),dict(href='paris/louvre/',photo='louvre',name='The Louvre',txt='Pyramides station, on line 14.')]))
for P in (PC,PO):
    for l in ('fr','en'):
        assert len(P[l]['title'])<=58,(l,P[l]['title'],len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,P[l]['desc'],len(P[l]['desc']))
sys.path.insert(0,'/tmp/g'); import importlib.util
spec=importlib.util.spec_from_file_location('eps','/tmp/g/eps_paris.py')
# carte chauffeur privé (eps_paris.card) en tête du bloc activités, comme sur les pages Paris
src=open('/tmp/g/eps_paris.py').read(); src=src[:src.index('for root,l in')]; ns={}; exec(src,ns)
for P in (PC,PO):
    for l in ('fr','en'):
        print(build(P,l))
        f=(FR if l=='fr' else EN)+P[l]['path']+'/index.html'; s=open(f).read()
        if 'act--eps' not in s:
            li=re.search(r'<li class="act act--eps">.*?</li>',ns['card']('aeroport',l),re.S).group(0)
            i=s.index('<ul class="acts">')+len('<ul class="acts">'); s=s[:i]+li+s[i:]; open(f,'w').write(s); print('eps',f)
