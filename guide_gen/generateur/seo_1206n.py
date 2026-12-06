# 06/12/2026 (1 h 47) — gsc_cibles : « visites colline du château » (pos 17,2). Faits repris de la page (parc et ascenseur gratuits, 18 h l'hiver, visites guidées 2 h 15 / 3 h déjà proposées).
import sys; sys.path.insert(0,'/tmp/g'); import retitle
FR='/home/claude/clicandsite-guide'; EN='/home/claude/clicandsite-guide-en'
print(retitle.apply(FR,'cote-d-azur/colline-du-chateau','Colline du Château à Nice : visite libre ou guidée',
 'Colline du Château à Nice : parc et ascenseur gratuits, vue sur la baie des Anges, ou visite guidée avec le Vieux-Nice (2 h 15). Ouvert jusqu’à 18 h l’hiver.','fr'))
retitle.add_faq(FR,'cote-d-azur/colline-du-chateau','Peut-on faire une visite guidée de la colline du Château ?',
 'Oui : des visites guidées à pied associent le Vieux-Nice et la colline du Château, en 2 h 15 ou en 3 h en petit groupe. La colline se visite aussi librement : le parc et l’ascenseur sont gratuits.','fr',after_first=False)
print(retitle.apply(EN,'french-riviera/colline-du-chateau','Castle Hill in Nice: Free Visit or Guided Tour',
 'Castle Hill in Nice: free park and lift, views over the Baie des Anges, or a guided tour with Old Nice (2 h 15). Open until 6 pm in winter.','en'))
retitle.add_faq(EN,'french-riviera/colline-du-chateau','Can you take a guided tour of Castle Hill?',
 'Yes: guided walking tours combine Old Nice and Castle Hill, in 2 h 15 or 3 hours in a small group. You can also visit on your own: the park and the lift are free.','en',after_first=False)
