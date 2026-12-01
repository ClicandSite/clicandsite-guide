"""Nuit du 1/12/2026 : pages proches de la 1re page (gsc_cibles.md).
Sources lues le 1/12 : piment d'Espelette = pimentdespelette.com (AOC 2000, AOP 2002, 10 communes, récolte manuelle de fin août
aux premières gelées, au plus tard le 1er décembre ; vendu en poudre ou en cordes de 20 à 100 piments) + Wikipédia EN.
Office de tourisme de Bergerac = fiches pays-bergerac-tourisme.com et dordogne-perigord-tourisme.fr (Quai Cyrano, 1 rue des
Récollets ; +33 5 53 57 03 11 ; 2/11-18/12/2026 mer.-sam. 10 h-13 h et 14 h-18 h ; 19/12/2026-3/01/2027 lun.-sam. mêmes horaires ;
fermé 25/12 et 1/01, fermeture 16 h les 24 et 31/12). Pyrénées : faits du tableau « en un coup d'œil » déjà vérifiés."""
import sys; sys.path.insert(0,'/tmp/g'); import retitle as R
FR='/home/claude/clicandsite-guide'; EN='/home/claude/clicandsite-guide-en'
def rep(root, path, a, b):
    f=f'{root}/{path}/index.html'; s=open(f).read(); assert a in s, (root,path,a); open(f,'w').write(s.replace(a,b))

# 1. Espelette (« piment pays basque » pos 18)
P='pays-basque/espelette'; PE='basque-country/espelette'
R.apply(FR,P,"Espelette : que voir en 2 heures, piment AOP et marché",
 "Que voir à Espelette, village du piment AOP du Pays basque : façades aux piments, château des Barons, église. Comptez 2 heures ; marché le mercredi matin.",'fr')
R.add_faq(FR,P,"Qu’est-ce que le piment d’Espelette AOP ?",
 "C’est le piment du Pays basque, protégé par une AOC depuis 2000 et une AOP depuis 2002. Il est cultivé dans dix communes autour d’Espelette (dont Ainhoa, Cambo-les-Bains, Itxassou, Ustaritz et Souraïde) et cueilli à la main de la fin août aux premières gelées, au plus tard le 1er décembre. On l’achète en poudre ou en cordes de 20 à 100 piments séchés, dans les boutiques du village et au marché du mercredi matin (relevé en décembre 2026).",'fr')
R.apply(EN,PE,"Espelette: What to See in 2 Hours, AOP Pepper, Market",
 "What to see in Espelette, home of the Basque AOP pepper: pepper-hung house fronts, the Château des Barons, the church. Allow 2 hours; Wednesday morning market.",'en')
R.add_faq(EN,PE,"What is AOP Espelette pepper?",
 "It is the pepper of the French Basque Country, protected as an AOC since 2000 and an AOP (PDO) since 2002. It is grown in ten villages around Espelette, including Ainhoa, Cambo-les-Bains, Itxassou, Ustaritz and Souraïde, and picked by hand from late August until the first frost, by 1 December at the latest. You can buy it as powder or as strings of 20 to 100 dried peppers in the village shops and at the Wednesday morning market (checked in December 2026).",'en')
rep(FR,P,'Mis à jour le 12 novembre 2026','Mis à jour le 1er décembre 2026')
rep(EN,PE,'Updated 12 November 2026','Updated 1 December 2026')

# 2. Bergerac (EN « bergerac tourist information » pos 13)
P='aquitaine/bergerac'
R.apply(EN,P,"Visiting Bergerac: Old Town, Cyrano, Tourist Information",
 "Visiting Bergerac: the half-timbered old town, the Cyrano statues, gabarre boat trips, Monbazillac, and the Quai Cyrano tourist office with its winter hours.",'en')
R.add_faq(EN,P,"Where is the tourist information office in Bergerac?",
 "At Quai Cyrano, 1 rue des Récollets, by the Dordogne in the old town (phone +33 5 53 57 03 11). It also houses a wine showroom for the Bergerac Duras wine route, a shop and the Récollets cloister. Winter hours: 10 am to 1 pm and 2 pm to 6 pm, Wednesday to Saturday until 18 December 2026, then Monday to Saturday from 19 December to 3 January 2027; it closes at 4 pm on 24 and 31 December and is closed on 25 December and 1 January (checked in December 2026).",'en')
R.apply(FR,P,"Bergerac : vieille ville, Cyrano et office de tourisme",
 "Visiter Bergerac : vieille ville à colombages, statues de Cyrano, gabares sur la Dordogne, Monbazillac, et l’office de tourisme du Quai Cyrano et ses horaires.",'fr')
R.add_faq(FR,P,"Où se trouve l’office de tourisme de Bergerac ?",
 "Au Quai Cyrano, 1 rue des Récollets, au bord de la Dordogne dans la vieille ville (05 53 57 03 11). On y trouve aussi un espace dédié aux vins de la route Bergerac Duras, une boutique et le cloître des Récollets. Horaires d’hiver : 10 h-13 h et 14 h-18 h, du mercredi au samedi jusqu’au 18 décembre 2026, puis du lundi au samedi du 19 décembre au 3 janvier 2027 ; fermeture à 16 h les 24 et 31 décembre, fermé le 25 décembre et le 1er janvier (relevé en décembre 2026).",'fr')
rep(FR,P,'Mis à jour le 13 novembre 2026','Mis à jour le 1er décembre 2026')
rep(EN,P,'Updated 13 November 2026','Updated 1 December 2026')

# 3. Pyrénées hub (« station de ski sud ouest » pos 6 ; « ouverture stations pyrenees » 14,4)
P='pyrenees'
R.apply(FR,P,"Stations de ski des Pyrénées : ouvertures 2026-2027",
 "Stations de ski des Pyrénées : Cauterets dès le 27 novembre, Font-Romeu et Saint-Lary le 4 décembre, Tourmalet le 5, Peyragudes le 12. Forfaits et Collioure.",'fr')
R.apply(EN,P,"Pyrenees Ski Resorts: 2026-2027 Opening Dates",
 "Pyrenees ski resorts: Cauterets from 27 November, Font-Romeu and Saint-Lary on 4 December, Grand Tourmalet on 5, Peyragudes on 12. Lift passes and Collioure.",'en')
print('ok')
