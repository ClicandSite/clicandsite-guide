# 17/12/2026 19 h 47 : NOUVELLE PAGE « Train en Corse : Bastia, Corte, Ajaccio, Calvi » FR+EN (programme 7 et 8 : aller de A à B, Ajaccio et Bastia).
# Sources relevées le 17/12/2026 : fiches « Grandes lignes » des Chemins de fer de la Corse (cf-corse.corsica, 2/11/26-3/01/27 et 4/01-21/03/27 : mêmes départs de Bastia et d'Ajaccio),
#  jours de circulation et durées recoupés sur developmentvoyage.org (4/12/2026) ; tarifs cf-corse.corsica/tarifs et train-corse.com/en/prices (Pass Libertà 50 €, -50 % 4-12 ans, billet 2 jours / 7 jours) ;
#  musée de la Corse : museudiacorsica.corsica + isula.corsica (basse saison, fermeture 31/12-14/01). Vélo : une seule source, non repris.
import sys; sys.path.insert(0,'/tmp/g')
import glob,re
src=open('/tmp/g/bretagne_marseille_1216a.py').read(); exec(src[:src.index('# ===== Saint-Malo =====')])
from winter_gen import build
from liens_util import add as liens
c='../../corse/'; e='../../corsica/'
bf=typo('<p>Le petit train corse, <em>u Trinighellu</em>, relie Bastia, Corte et Ajaccio par la montagne, tous les jours. <strong>De Bastia à Ajaccio, comptez 3 h 45 environ et 21,60 €.</strong> Une seconde ligne part vers L’Île-Rousse et Calvi. Pas besoin de réserver : on achète son billet en gare ou à bord.</p>'
'<h2 id="bastia-ajaccio">Horaires du train de Bastia à Corte et Ajaccio</h2>'
+tbl(['Départ de Bastia','Corte','Ajaccio','Jours'],[('6 h 05','7 h 45','9 h 58','lundi à vendredi'),('<strong>7 h 50</strong>','9 h 45','11 h 39','<strong>tous les jours</strong>'),('11 h 32','13 h 21','15 h 14','sauf dimanche et fériés'),('<strong>15 h 48</strong>','17 h 36','19 h 32','<strong>tous les jours</strong>'),('<strong>17 h 26</strong>','19 h 19','21 h 10','<strong>tous les jours</strong>'),('18 h 48','20 h 31','terminus Corte','sauf samedi')])
+'<h2 id="ajaccio-bastia">Horaires du train d’Ajaccio à Corte et Bastia</h2>'
+tbl(['Départ d’Ajaccio','Corte','Bastia','Jours'],[('6 h 00','8 h 01','9 h 48','en semaine'),('<strong>7 h 41</strong>','9 h 45','11 h 39','<strong>tous les jours</strong>'),('11 h 15','13 h 20','15 h 04','sauf dimanche et fériés'),('<strong>15 h 34</strong>','17 h 35','19 h 22','<strong>tous les jours</strong>'),('<strong>17 h 17</strong>','19 h 19','21 h 00','<strong>tous les jours</strong>')])
+'<p>Ces horaires valent jusqu’au 3 janvier 2027. La fiche suivante, du 4 janvier au 21 mars, garde les mêmes heures de départ à Bastia et à Ajaccio.</p>'
'<p><strong>Dimanches et jours fériés</strong>, dont le 25 décembre et le 1er janvier : ne comptez que sur les trois trains « tous les jours » dans chaque sens. Le 18 h 48 de Bastia est supprimé ces deux jours de fête.</p>'
'<h2 id="calvi">Aller à Calvi et L’Île-Rousse en train</h2>'
+li('<strong>Bastia → Calvi</strong> : départs à 9 h 15 et 17 h 26, arrivées à 12 h 25 et 20 h 35. Changement de train à Ponte-Leccia.','<strong>Calvi → Bastia</strong> : départs à 7 h 05 (6 h 40 le lundi) et 16 h 10, arrivées à 10 h 24 (9 h 48 le lundi) et 19 h 22.','<strong>Ajaccio → Calvi</strong> : départs à 7 h 41 et 15 h 34, environ 5 heures avec le changement à Ponte-Leccia.')
+f'<p>Sur la journée depuis Bastia, vous avez donc 3 h 45 à <a href="{c}calvi/">Calvi</a> : assez pour la citadelle et le port. Entre L’Île-Rousse et Calvi, la voie longe les plages.</p>'
'<h2 id="prix">Prix des billets de train en Corse</h2>'
+tbl(['Trajet','Aller simple'],[('Bastia – Ajaccio','21,60 €'),('Bastia – Corte','10,10 €'),('Ajaccio – Corte','11,50 €'),('Bastia – Calvi','16,40 €'),('Ajaccio – Calvi','25,10 €'),('Corte – Calvi','13,70 €'),('<strong>Pass Libertà, 7 jours illimités</strong>','<strong>50 €</strong>')])
+li('<strong>Enfants</strong> : gratuit avant 4 ans, moitié prix de 4 à 12 ans avec un justificatif.','<strong>Le Pass Libertà</strong> devient intéressant dès que vous faites plus qu’un aller-retour Bastia – Ajaccio (43,20 €). Pour la seule journée à Corte, prenez des billets simples.','<strong>Validité</strong> : deux jours pour un aller simple, sept jours pour un aller-retour.')
+'<h2 id="corte-journee">Une journée à Corte en train</h2>'
+li(f'<strong>Depuis Bastia</strong> : départ à 7 h 50, arrivée à <a href="{c}corte/">Corte</a> à 9 h 45. Retour à 17 h 35 (Bastia 19 h 22), ou à 13 h 20 en semaine et le samedi.',f'<strong>Depuis Ajaccio</strong> : départ à 7 h 41, arrivée à 9 h 45. Retour à 17 h 36 (Ajaccio 19 h 32), ou à 13 h 21 en semaine et le samedi.','<strong>Budget train</strong> : 20,20 € l’aller-retour depuis Bastia, 23 € depuis Ajaccio.')
+'<p><strong>Choisissez un jour du mardi au samedi.</strong> Jusqu’au 30 avril, le musée de la Corse et la citadelle sont fermés le dimanche, le lundi et les jours fériés, ainsi que du 31 décembre au 14 janvier. Dernier train du soir vers Ajaccio à 19 h 19 ; vers Bastia, à la même heure.</p>'
'<h2 id="plus-beau">Quelle est la plus belle partie du trajet ?</h2>'
f'<p>Le tronçon de montagne entre Corte et Ajaccio, par Vizzavona et sa forêt. Si vous logez à <a href="{c}ajaccio/">Ajaccio</a>, vous pouvez ne faire que cette partie : départ à 7 h 41, Vizzavona à 8 h 50, retour à 14 h 09 (du lundi au samedi) ou 18 h 26. En hiver, il peut y avoir de la neige au village et peu de commerces ouverts : emportez de quoi manger.</p>'
'<p>En décembre, la nuit tombe vers 17 h. Pour voir le paysage, prenez le train du matin ou celui de 11 h ; ceux de fin d’après-midi roulent dans le noir.</p>'
'<h2 id="conseils">Bon à savoir avant de partir</h2>'
+li('Beaucoup de petites haltes sont à arrêt facultatif : faites signe au conducteur, ou prévenez-le avant de descendre.','Pas de train vers Porto-Vecchio, Bonifacio ou Propriano : il faut un car ou une voiture.',f'À <a href="{c}bastia/">Bastia</a>, la gare est en centre-ville, et la navette de l’aéroport s’y arrête.','Les travaux et les grèves sont annoncés sur le site des Chemins de fer de la Corse : un coup d’œil la veille évite les mauvaises surprises.')
+'<p class="maj">Horaires et prix relevés le 17 décembre 2026 sur les fiches des Chemins de fer de la Corse (cf-corse.corsica) et le site du musée de la Corse ; ils peuvent changer, vérifiez avant de partir.</p>')
be=('<p>Corsica’s little train, <em>u Trinighellu</em>, links Bastia, Corte and Ajaccio through the mountains every day. <strong>From Bastia to Ajaccio, allow about 3 h 45 and €21.60.</strong> A second line runs to L’Île-Rousse and Calvi. There is no need to book: buy your ticket at the station or on board.</p>'
'<h2 id="bastia-ajaccio">Train times from Bastia to Corte and Ajaccio</h2>'
+tbl(['Leaves Bastia','Corte','Ajaccio','Days'],[('06:05','07:45','09:58','Monday to Friday'),('<strong>07:50</strong>','09:45','11:39','<strong>every day</strong>'),('11:32','13:21','15:14','not Sundays or public holidays'),('<strong>15:48</strong>','17:36','19:32','<strong>every day</strong>'),('<strong>17:26</strong>','19:19','21:10','<strong>every day</strong>'),('18:48','20:31','ends in Corte','not Saturdays')])
+'<h2 id="ajaccio-bastia">Train times from Ajaccio to Corte and Bastia</h2>'
+tbl(['Leaves Ajaccio','Corte','Bastia','Days'],[('06:00','08:01','09:48','weekdays'),('<strong>07:41</strong>','09:45','11:39','<strong>every day</strong>'),('11:15','13:20','15:04','not Sundays or public holidays'),('<strong>15:34</strong>','17:35','19:22','<strong>every day</strong>'),('<strong>17:17</strong>','19:19','21:00','<strong>every day</strong>')])
+'<p>These times run until 3 January 2027. The next timetable, from 4 January to 21 March, keeps the same departure times from Bastia and Ajaccio.</p>'
'<p><strong>On Sundays and public holidays</strong>, including 25 December and 1 January, count only on the three “every day” trains in each direction. The 18:48 from Bastia does not run on those two holidays.</p>'
'<h2 id="calvi">Getting to Calvi and L’Île-Rousse by train</h2>'
+li('<strong>Bastia → Calvi</strong>: leaves at 09:15 and 17:26, arrives at 12:25 and 20:35. Change trains at Ponte-Leccia.','<strong>Calvi → Bastia</strong>: leaves at 07:05 (06:40 on Mondays) and 16:10, arrives at 10:24 (09:48 on Mondays) and 19:22.','<strong>Ajaccio → Calvi</strong>: leaves at 07:41 and 15:34, about 5 hours with the change at Ponte-Leccia.')
+f'<p>On a day trip from Bastia you therefore get 3 h 45 in <a href="{e}calvi/">Calvi</a>: enough for the citadel and the harbour. Between L’Île-Rousse and Calvi the track runs beside the beaches.</p>'
'<h2 id="fares">Corsican train fares</h2>'
+tbl(['Journey','One way'],[('Bastia – Ajaccio','€21.60'),('Bastia – Corte','€10.10'),('Ajaccio – Corte','€11.50'),('Bastia – Calvi','€16.40'),('Ajaccio – Calvi','€25.10'),('Corte – Calvi','€13.70'),('<strong>Pass Libertà, 7 days unlimited</strong>','<strong>€50</strong>')])
+li('<strong>Children</strong>: free under 4, half price from 4 to 12 with proof of age.','<strong>The Pass Libertà</strong> pays off as soon as you do more than a Bastia – Ajaccio return (€43.20). For a single day in Corte, buy ordinary tickets.','<strong>Validity</strong>: two days for a single, seven days for a return.')
+'<h2 id="corte-day-trip">A day trip to Corte by train</h2>'
+li(f'<strong>From Bastia</strong>: leave at 07:50, reach <a href="{e}corte/">Corte</a> at 09:45. Back at 17:35 (Bastia 19:22), or at 13:20 from Monday to Saturday.','<strong>From Ajaccio</strong>: leave at 07:41, arrive at 09:45. Back at 17:36 (Ajaccio 19:32), or at 13:21 from Monday to Saturday.','<strong>Train budget</strong>: €20.20 return from Bastia, €23 from Ajaccio.')
+'<p><strong>Pick a day from Tuesday to Saturday.</strong> Until 30 April, the Museum of Corsica and the citadel are closed on Sundays, Mondays and public holidays, and from 31 December to 14 January. The last evening trains leave Corte at 19:19 in both directions.</p>'
'<h2 id="best-part">Which part of the ride is the most scenic?</h2>'
f'<p>The mountain section between Corte and Ajaccio, through Vizzavona and its forest. If you are staying in <a href="{e}ajaccio/">Ajaccio</a>, you can ride just that part: leave at 07:41, reach Vizzavona at 08:50, and return at 14:09 (Monday to Saturday) or 18:26. In winter there may be snow in the village and few places open, so bring food.</p>'
'<p>In December it gets dark at about 5 pm. To see the scenery, take a morning train or the one at around 11 am; the late-afternoon trains run in the dark.</p>'
'<h2 id="tips">Good to know before you go</h2>'
+li('Many small halts are request stops: wave to the driver, or tell them before you want to get off.','There is no train to Porto-Vecchio, Bonifacio or Propriano: you need a coach or a car.',f'In <a href="{e}bastia/">Bastia</a> the station is in the town centre, and the airport shuttle stops there.','Engineering works and strikes are announced on the Chemins de fer de la Corse website: a quick look the day before avoids surprises.')
+'<p class="maj">Times and fares checked on 17 December 2026 on the Chemins de fer de la Corse timetables (cf-corse.corsica) and the Museum of Corsica website; they may change, so check before you go.</p>')
P=dict(photo='corte',og='corte',date='2026-12-17',acts=[],
 fr=dict(path='idees/train-corse-bastia-corte-ajaccio',home='Accueil',crumbs=[('Idées','idees/')],crumb_last='Train en Corse',
 title='Train Bastia, Corte, Ajaccio : horaires et prix 2026-2027',desc='Horaires du train corse entre Bastia, Corte, Ajaccio et Calvi jusqu’en mars 2027 : départs, durées, prix dès 10,10 €, pass 7 jours à 50 €, journée à Corte.',
 h1='Train en Corse : Bastia, Corte, Ajaccio et Calvi',lead='Horaires de l’hiver 2026-2027, prix des billets, pass 7 jours et idée de journée à Corte sans voiture.',body=bf,book_lead='Des activités à réserver dans les villes desservies par le train.',
 faq=[(typo(q),typo(a)) for q,a in [
 ('Combien de temps dure le train entre Bastia et Ajaccio ?','Entre 3 h 42 et 3 h 53 de Bastia à Ajaccio, sans changement. Il faut environ 1 h 50 de Bastia à Corte, et 2 heures d’Ajaccio à Corte.'),
 ('Quel est le prix du train Ajaccio – Bastia ?','21,60 € l’aller simple en plein tarif, moitié prix de 4 à 12 ans. Le Pass Libertà donne 7 jours de trajets illimités pour 50 €.'),
 ('Combien de trains par jour entre Ajaccio et Bastia ?','Cinq trains par jour en semaine dans chaque sens pendant l’hiver 2026-2027, et trois le dimanche et les jours fériés.'),
 ('Faut-il réserver le train en Corse ?','Non, sauf pour les groupes de dix personnes ou plus. Le billet s’achète en gare ou à bord le jour du départ.'),
 ('Peut-on aller à Bonifacio ou à Porto-Vecchio en train ?','Non, le réseau dessert Bastia, Corte, Ajaccio, L’Île-Rousse et Calvi. Pour le sud de l’île, il faut un car ou une voiture.')]]),
 en=dict(path='ideas/corsica-train-bastia-corte-ajaccio',home='Home',crumbs=[('Ideas','ideas/')],crumb_last='Corsica by train',
 title='Corsica Train: Bastia, Corte, Ajaccio Times and Fares',desc='Corsican train times between Bastia, Corte, Ajaccio and Calvi until March 2027: departures, journey times, fares from €10.10, €50 7-day pass, Corte day trip.',
 h1='Corsica by train: Bastia, Corte, Ajaccio and Calvi',lead='Winter 2026-2027 train times, ticket prices, the 7-day pass and a car-free day trip to Corte.',body=be,book_lead='Things to book in the towns served by the train.',
 faq=[('How long is the train from Bastia to Ajaccio?','Between 3 h 42 and 3 h 53, with no change. Allow about 1 h 50 from Bastia to Corte and 2 hours from Ajaccio to Corte.'),
 ('How much is the train from Ajaccio to Bastia?','€21.60 one way at full fare, half price for ages 4 to 12. The Pass Libertà gives 7 days of unlimited travel for €50.'),
 ('How many trains a day run between Ajaccio and Bastia?','Five a day each way on weekdays in winter 2026-2027, and three on Sundays and public holidays.'),
 ('Do you need to book trains in Corsica?','No, except for groups of ten or more. Buy your ticket at the station or on board on the day.'),
 ('Can you get to Bonifacio or Porto-Vecchio by train?','No. The network serves Bastia, Corte, Ajaccio, L’Île-Rousse and Calvi. For the south of the island you need a coach or a car.')]))
T={'fr':[('corte','Activités à Corte','Citadelle, vieille ville et vallée de la Restonica.'),('ajaccio','Activités à Ajaccio','La ville de Napoléon et les sorties en mer.'),('bastia','Activités à Bastia','Vieux port, citadelle et excursions.')],
 'en':[('corte','Things to do in Corte','The citadel, the old town and the Restonica valley.'),('ajaccio','Things to do in Ajaccio','Napoleon’s home town and boat trips.'),('bastia','Things to do in Bastia','The old port, the citadel and day trips.')]}
for l,root,d in (('fr',FR,'corse'),('en',EN,'corsica')):
    assert len(P[l]['title'])<=58,len(P[l]['title']); assert len(P[l]['desc'])<=160,(l,len(P[l]['desc']))
    out=build(P,l); tpl=re.findall(r'<li class="act">.*?</li>',open(f'{root.rstrip("/")}/{d}/calvi/index.html').read(),re.S)[0]; cards=''
    for p,t,x in T[l]:
        u=re.search(r'href="(https://www\.getyourguide[^"]*)"',open(f'{root.rstrip("/")}/{d}/{p}/index.html').read()).group(1)
        u=re.sub(r'cmp=[a-z0-9-]+','cmp=clicandsite-%s-%s'%(l,P[l]['path'].replace('/','-')),u)
        k=re.sub(r'href="[^"]*"',lambda m:'href="'+u+'"',tpl); k=re.sub(r'(<h3 class="act__t">).*?(</h3>)',lambda m:m[1]+t+m[2],k); k=re.sub(r'(<p class="act__d">).*?(</p>)',lambda m:m[1]+x+m[2],k); cards+=k
    s=open(out).read(); assert '<ul class="acts"></ul>' in s; open(out,'w').write(s.replace('<ul class="acts"></ul>','<ul class="acts">'+cards+'</ul>'))
    print(out,len(re.sub('<[^>]+>',' ',P[l]['body']).split()))
F='../../idees/train-corse-bastia-corte-ajaccio/'; G='../../ideas/corsica-train-bastia-corte-ajaccio/'
tf='Sans voiture : voir <a href="{u}">les horaires et les prix du train corse</a> entre Bastia, Corte, Ajaccio et Calvi.'; te='Without a car: see <a href="{u}">Corsican train times and fares</a> between Bastia, Corte, Ajaccio and Calvi.'
liens({'fr':(P['fr']['path'],'Train en Corse : Bastia, Corte, Ajaccio','Horaires, prix et pass 7 jours, journée à Corte.','corte'),'en':(P['en']['path'],'Corsica by train','Times, fares, the 7-day pass and a Corte day trip.','corte')},
 {'fr':[('corse/'+p,F,typo(tf)) for p in ('ajaccio','bastia','calvi','corte','cap-corse')],'en':[('corsica/'+p,G,te) for p in ('ajaccio','bastia','calvi','corte','cap-corse')]},'2026-12-17')
# retire le paragraphe « ski » hérité du modèle
for root,l in ((FR,'fr'),(EN,'en')):
    f=f"{root}/{P[l]['path']}/index.html"; s=open(f).read(); s,k=re.subn(r'<p>(?:(?!</p>).)*(?:ou-skier-a-noel|where-to-ski-christmas)(?:(?!</p>).)*</p>\s*','',s,flags=re.S); print('ski retiré',k); open(f,'w').write(s)
