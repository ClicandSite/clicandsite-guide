# Liens entrants « Nice → Saint-Paul-de-Vence sans voiture » + correction ligne 400 / Fondation Maeght (13/12/2026, 1 h 47).
import sys; sys.path.insert(0,'/tmp/g')
from liens_util import add
N='\xa0'
F='../../idees/nice-saint-paul-de-vence-bus/'; E='../../ideas/nice-to-saint-paul-de-vence-bus/'
tf='Sans voiture'+N+': voir <a href="{u}">comment aller de Nice à Saint-Paul-de-Vence</a> (train jusqu’à Cagnes-sur-Mer, puis bus ZOU'+N+'! 655 jusqu’au village).'
te='Without a car: see <a href="{u}">how to get from Nice to Saint-Paul-de-Vence</a> (train to Cagnes-sur-Mer, then ZOU! bus 655 to the village).'
add({'fr':('idees/nice-saint-paul-de-vence-bus','De Nice à Saint-Paul-de-Vence','Train jusqu’à Cagnes, puis bus 655 jusqu’au village.','saint-paul-de-vence'),
     'en':('ideas/nice-to-saint-paul-de-vence-bus','Nice to Saint-Paul-de-Vence','Train to Cagnes, then bus 655 to the village.','saint-paul-de-vence')},
    {'fr':[('cote-d-azur/saint-paul-de-vence',F,tf),('cote-d-azur/nice',F,tf),('idees/nice-eze-bus-train','../nice-saint-paul-de-vence-bus/',tf),('idees/nice-antibes-train','../nice-saint-paul-de-vence-bus/',tf),('idees/aeroport-de-nice-monaco-antibes-cannes','../nice-saint-paul-de-vence-bus/',tf)],
     'en':[('french-riviera/saint-paul-de-vence',E,te),('french-riviera/nice',E,te),('ideas/nice-to-eze-bus-train','../nice-to-saint-paul-de-vence-bus/',te),('ideas/nice-to-antibes-train','../nice-to-saint-paul-de-vence-bus/',te),('ideas/nice-airport-to-monaco-antibes-cannes','../nice-to-saint-paul-de-vence-bus/',te)]},'2026-12-13')
# Correction de la fiche Saint-Paul (ligne 400 supprimée ; Fondation Maeght gratuite < 16 ans)
R={'/home/claude/clicandsite-guide/cote-d-azur/saint-paul-de-vence/index.html':[
  ('<h3>En car depuis Nice</h3><p>Des cars régionaux relient <a href="../../cote-d-azur/nice/">Nice</a> à Saint-Paul-de-Vence, avec un arrêt au pied du village. Comptez environ une heure.</p>',
   '<h3>En train et en bus depuis Nice</h3><p>Il n’y a plus de bus direct depuis <a href="../../cote-d-azur/nice/">Nice</a>. Prenez le train jusqu’à Cagnes-sur-Mer (8 minutes en moyenne), puis le bus ZOU'+N+'! 655 jusqu’à l’arrêt Saint-Paul Village, en une demi-heure environ. Comptez trois quarts d’heure à une heure en tout.</p>'),
  ('ouverte tous les jours, de 10 h à 18 h d’octobre à juin ; comptez environ 18 € en plein tarif, gratuit pour les moins de 10 ans.','ouverte tous les jours, de 10 h à 18 h (19 h en juillet et août) ; 18 € en plein tarif, 14 € en tarif réduit, gratuit pour les moins de 16 ans (relevé en décembre 2026).'),
  ('ligne 400 Nice–Vence, arrêt « Fondation Maeght » ou Saint-Paul village.','train jusqu’à Cagnes-sur-Mer puis bus ZOU ! 655 (Cagnes – Saint-Paul – Vence), arrêt « Saint-Paul Village » ou « Fondation Maeght » ; environ toutes les 30 minutes en semaine (relevé en décembre 2026).')],
 '/home/claude/clicandsite-guide-en/french-riviera/saint-paul-de-vence/index.html':[
  ('<h3>By bus from Nice</h3><p>Regional buses link <a href="../../french-riviera/nice/">Nice</a> and Saint-Paul-de-Vence, stopping at the foot of the village. Allow about an hour.</p>',
   '<h3>By train and bus from Nice</h3><p>There is no longer a direct bus from <a href="../../french-riviera/nice/">Nice</a>. Take the train to Cagnes-sur-Mer (8 minutes on average), then ZOU! bus 655 to the Saint-Paul Village stop, about half an hour. Allow 45 minutes to an hour in all.</p>'),
  ('open daily, 10am to 6pm from October to June; allow about €18 full price, free for under-10s.','open daily, 10am to 6pm (7pm in July and August); €18 full price, €14 reduced, free for under-16s (checked in December 2026).'),
  ('line 400 Nice–Vence, “Fondation Maeght” or Saint-Paul village stop.','train to Cagnes-sur-Mer, then ZOU! bus 655 (Cagnes – Saint-Paul – Vence), “Saint-Paul Village” or “Fondation Maeght” stop; roughly every 30 minutes on weekdays (checked in December 2026).')]}
for p,subs in R.items():
    t=open(p).read()
    for a,b in subs:
        if a not in t: print('ABSENT',p,a[:50]); continue
        t=t.replace(a,b)
    open(p,'w').write(t)
