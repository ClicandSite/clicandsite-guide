# 14/12/2026 1 h 47 : FAQ « aéroport de Biarritz → ville » sur Bayonne, Saint-Jean-de-Luz, Biarritz (FR+EN)
# Sources : biarritz.aeroport.fr (accès bus Txik Txak, lignes 3/8/11) ; transitapp ligne 3 (14/12/2026 : Bayonne Gare-Parvis 5 h 38 → Aéroport 5 h 57 → Saint-Jean-de-Luz Halte routière 6 h 28) ; txiktxak.fr titres (màj 27/11/2026 : 1 voyage 1,40 € valable 90 min, pass 1 jour 3,80 €, sans contact plafonné 3,80 €/jour)
import sys; sys.path.insert(0,'/tmp/g'); import retitle as R
FR='/home/claude/clicandsite-guide'; EN='/home/claude/clicandsite-guide-en'
T_FR="Le ticket 1 voyage coûte 1,40 € (valable 1 h 30, correspondances comprises), le pass 1 jour 3,80 € ; on peut aussi payer par carte bancaire sans contact dans le bus, plafonné à 3,80 € par jour (tarifs Txik Txak relevés en décembre 2026)."
T_EN="A single ticket costs €1.40 (valid 90 minutes, transfers included) and a 1-day pass €3.80; you can also tap a contactless bank card on the bus, capped at €3.80 a day (Txik Txak fares checked December 2026)."
print(R.add_faq(FR,'pays-basque/bayonne',"Comment aller de l’aéroport de Biarritz à Bayonne en bus ?",
 "Prenez la ligne 3 du réseau Txik Txak, arrêt « Aéroport de Biarritz » : elle va jusqu’à la gare de Bayonne en une vingtaine de minutes (19 min sur le premier bus du lundi 14 décembre 2026, d’après l’horaire relevé ce jour-là), tous les jours, plus espacée le samedi et le dimanche. "+T_FR,'fr'))
print(R.add_faq(FR,'pays-basque/saint-jean-de-luz',"Comment aller de l’aéroport de Biarritz à Saint-Jean-de-Luz en bus ?",
 "La ligne 3 du réseau Txik Txak relie l’arrêt « Aéroport de Biarritz » à la halte routière de Saint-Jean-de-Luz en une demi-heure environ (31 min sur le premier bus du lundi 14 décembre 2026), tous les jours, plus espacée le samedi et le dimanche. "+T_FR,'fr'))
print(R.add_faq(FR,'pays-basque/biarritz',"Comment aller de l’aéroport de Biarritz au centre en bus ?",
 "Selon le site de l’aéroport, la ligne 8 du réseau Txik Txak relie l’aéroport à la gare de Biarritz du lundi au vendredi (6 h 30-20 h 30, toutes les 15 à 30 min) ; la ligne 3, tous les jours, dessert Anglet, Bayonne et Saint-Jean-de-Luz mais pas le centre de Biarritz. Vérifiez votre trajet sur txiktxak.fr avant de partir. "+T_FR,'fr'))
print(R.add_faq(EN,'basque-country/bayonne',"How do I get from Biarritz airport to Bayonne by bus?",
 "Take Txik Txak bus line 3 from the “Aéroport de Biarritz” stop: it runs to Bayonne station in about 20 minutes (19 minutes on the first bus of Monday 14 December 2026, per the timetable checked that day), every day, less often on Saturdays and Sundays. "+T_EN,'en'))
print(R.add_faq(EN,'basque-country/saint-jean-de-luz',"How do I get from Biarritz airport to Saint-Jean-de-Luz by bus?",
 "Txik Txak bus line 3 links the “Aéroport de Biarritz” stop with Saint-Jean-de-Luz bus station in about half an hour (31 minutes on the first bus of Monday 14 December 2026), every day, less often on Saturdays and Sundays. "+T_EN,'en'))
print(R.add_faq(EN,'basque-country/biarritz',"How do I get from Biarritz airport to the town centre by bus?",
 "According to the airport’s website, Txik Txak line 8 links the airport with Biarritz station on weekdays (6.30am-8.30pm, every 15 to 30 minutes); line 3 runs every day to Anglet, Bayonne and Saint-Jean-de-Luz but not to central Biarritz. Check your journey on txiktxak.fr before you go. "+T_EN,'en'))
