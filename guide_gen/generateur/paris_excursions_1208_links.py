# Liens entrants « De Paris à Versailles / Disneyland / Fontainebleau » (08/12/2026, 13 h 47).
import sys; sys.path.insert(0,'/tmp/g')
from liens_util import add
N=' '
F='../../idees/paris-versailles-train/'; E='../../ideas/paris-to-versailles-train/'
tf='Pour y aller sans voiture'+N+': voir <a href="{u}">comment aller de Paris à Versailles</a> (RER C, lignes L et N, prix du ticket, travaux du soir en décembre).'
te='Getting there without a car: see <a href="{u}">how to get from Paris to Versailles</a> (RER C, lines L and N, ticket price, December evening works).'
add({'fr':('idees/paris-versailles-train','De Paris à Versailles','RER C, lignes L et N, ticket à 2,55 €.','versailles'),
     'en':('ideas/paris-to-versailles-train','Paris to Versailles','RER C, lines L and N, a €2.55 ticket.','versailles')},
    {'fr':[('paris/versailles',F,tf),('paris/tour-eiffel',F,tf),('paris/musee-d-orsay',F,tf),('paris/invalides',F,tf),('idees/que-faire-a-paris-en-hiver','../paris-versailles-train/',tf)],
     'en':[('paris/versailles',E,te),('paris/eiffel-tower',E,te),('paris/musee-d-orsay',E,te),('paris/invalides',E,te),('ideas/things-to-do-in-paris-in-winter','../paris-to-versailles-train/',te)]},'2026-12-08')
F='../../idees/paris-disneyland-rer-a/'; E='../../ideas/paris-to-disneyland-rer-a/'
tf='Pour Disneyland'+N+': voir <a href="{u}">comment aller de Paris à Disneyland en RER A</a> (gares de départ, 2,55 €, le train à ne pas prendre).'
te='Heading to Disneyland? See <a href="{u}">how to get from Paris to Disneyland by RER A</a> (where to board, €2.55, the train not to take).'
add({'fr':('idees/paris-disneyland-rer-a','De Paris à Disneyland','RER A, 40 minutes, 2,55 €.','disneyland-paris'),
     'en':('ideas/paris-to-disneyland-rer-a','Paris to Disneyland','RER A, 40 minutes, €2.55.','disneyland-paris')},
    {'fr':[('paris/disneyland-paris',F,tf),('paris/chatelet-les-halles',F,tf),('paris/noel-a-paris',F,tf),('idees/aeroport-cdg-roissy-paris','../paris-disneyland-rer-a/',tf),('idees/que-faire-a-paris-en-hiver','../paris-disneyland-rer-a/',tf)],
     'en':[('paris/disneyland-paris',E,te),('paris/chatelet-les-halles',E,te),('paris/christmas-in-paris',E,te),('ideas/cdg-airport-to-paris','../paris-to-disneyland-rer-a/',te),('ideas/things-to-do-in-paris-in-winter','../paris-to-disneyland-rer-a/',te)]},'2026-12-08')
F='../../idees/paris-fontainebleau-train/'; E='../../ideas/paris-to-fontainebleau-train/'
tf='En train depuis Paris'+N+': voir <a href="{u}">comment aller de Paris à Fontainebleau</a> (ligne R, bus 1, tickets, horaires d’hiver).'
te='By train from Paris: see <a href="{u}">how to get from Paris to Fontainebleau</a> (line R, bus 1, tickets, winter hours).'
add({'fr':('idees/paris-fontainebleau-train','De Paris à Fontainebleau','Ligne R et bus 1, 4,60 € le trajet.','fontainebleau'),
     'en':('ideas/paris-to-fontainebleau-train','Paris to Fontainebleau','Line R and bus 1, €4.60 each way.','fontainebleau')},
    {'fr':[('paris/fontainebleau',F,tf),('paris/bercy',F,tf),('paris/versailles',F,tf),('idees/paris-versailles-train','../paris-fontainebleau-train/',tf)],
     'en':[('paris/fontainebleau',E,te),('paris/bercy',E,te),('paris/versailles',E,te),('ideas/paris-to-versailles-train','../paris-to-fontainebleau-train/',te)]},'2026-12-08')
