# Enrichissement du hub Châteaux de la Loire FR + EN (13/12/2026, 7 h 47) : « environ 2 h » → chiffres relevés le 11/12 sur SNCF Connect (pages Paris-Amboise / Paris-Blois) ; tableau train + liens.
N='\xa0'
R={'/home/claude/clicandsite-guide/chateaux-de-la-loire/index.html':(
 'Amboise est à environ 2 h de Paris en train, et la gare de Chenonceaux est à quelques minutes à pied du château ; pour Chambord, il faut une voiture ou la navette depuis Blois.</p>',
 'Amboise est à 1'+N+'h'+N+'17 de Paris au plus vite en train, et la gare de Chenonceaux est à quelques minutes à pied du château ; pour Chambord, il faut une voiture ou la navette depuis Blois.</p>'
 '<h3>Y aller en train depuis Paris</h3><div class="tbl"><table><thead><tr><th>Trajet</th><th>Le plus rapide</th><th>Trains directs</th><th>Dernier retour</th></tr></thead><tbody>'
 '<tr><td><a href="../idees/paris-amboise-train/">Paris – Amboise</a></td><td>1'+N+'h'+N+'17</td><td>7 TER depuis Paris-Austerlitz</td><td>20'+N+'h'+N+'00 au départ d’Amboise</td></tr>'
 '<tr><td><a href="../idees/paris-blois-train/">Paris – Blois</a></td><td>1'+N+'h'+N+'23</td><td>10 (TER et OUIGO) depuis Paris-Austerlitz</td><td>21'+N+'h'+N+'01 en direct au départ de Blois</td></tr></tbody></table></div>'
 '<p>Horaires relevés le 11'+N+'décembre 2026 sur SNCF Connect (trains du 12'+N+'décembre) ; ils changent avec le service annuel du 13'+N+'décembre, vérifiez votre train le jour même.</p>'),
 '/home/claude/clicandsite-guide-en/loire-valley/index.html':(
 'Amboise is about 2 hours from Paris by train, and Chenonceaux station is a few minutes’ walk from the château; Chambord needs a car or the shuttle from Blois.</p>',
 'Amboise is 1 hr 17 min from Paris by the fastest train, and Chenonceaux station is a few minutes’ walk from the château; Chambord needs a car or the shuttle from Blois.</p>'
 '<h3>Getting there by train from Paris</h3><div class="tbl"><table><thead><tr><th>Route</th><th>Fastest</th><th>Direct trains</th><th>Last return</th></tr></thead><tbody>'
 '<tr><td><a href="../ideas/paris-to-amboise-train/">Paris – Amboise</a></td><td>1 hr 17 min</td><td>7 TER from Paris-Austerlitz</td><td>8.00 pm from Amboise</td></tr>'
 '<tr><td><a href="../ideas/paris-to-blois-train/">Paris – Blois</a></td><td>1 hr 23 min</td><td>10 (TER and OUIGO) from Paris-Austerlitz</td><td>9.01 pm direct from Blois</td></tr></tbody></table></div>'
 '<p>Times checked on 11 December 2026 on SNCF Connect (trains for 12 December); they change with the new annual timetable on 13 December, so check your train on the day.</p>')}
for p,(a,b) in R.items():
    t=open(p).read(); assert a in t,p; open(p,'w').write(t.replace(a,b)); print('ok',p)
