# 19/12/2026 1 h 47 : enrichissement Bastia (FR + EN), aucune nouvelle adresse.
# Sources relevées le 19/12/2026 :
#  - musee.bastia.corsica : basse saison 1/10-30/04 9 h-12 h et 14 h-17 h, fermé dim. et lun. ; fermé 1/11, 11/11, 1/05, 8/05 et pendant les vacances scolaires de Noël ;
#    haute saison 2/05-30/09 10 h-18 h 30 (fermé lun. en mai, juin, sept.) ; tarifs 5 € / 2,50 € (10-18 ans, étudiants, 60 ans et +) / 1 € (demandeurs d'emploi, handicap) / gratuit < 10 ans.
#  - corsenetinfos.corsica (1/12/2026 et 10/12/2026) : Mercatu di Natale place Saint-Nicolas du 10 au 23/12/2026, 58 chalets, dès 10 h en semaine et 9 h le week-end jusqu'à 21 h, soirées musicales du samedi jusqu'à 23 h ; patinoire, grande roue, Casa di Babbu Natale (sans horaires ni prix publiés).
#  - Vacances scolaires de Noël 2026 : du 19/12/2026 au 4/01/2027 (calendrier officiel, déjà sur idees/vacances-de-noel-2026).
import sys; sys.path.insert(0,'/tmp/g')
src=open('/tmp/g/bretagne_marseille_1216a.py').read(); exec(src[:src.index('# ===== Saint-Malo =====')])
import retitle
def stamp(r,p):
    s=rd(r,p); s,a=re.subn(r'Mis à jour le \d+ \w+ 2026','Mis à jour le 19 décembre 2026',s); s,b=re.subn(r'Updated \d+ \w+ 2026','Updated 19 December 2026',s); assert a+b,p; wr(r,p,s)
P,Q='corse/bastia','corsica/bastia'
T='../../idees/train-corse-bastia-corte-ajaccio/'; U='../../ideas/corsica-train-bastia-corte-ajaccio/'
before(FR,P,I,typo('<h2 id="hiver">Bastia en hiver et à Noël : ce qui est ouvert</h2>'
+tbl(['Lieu','Quand','À savoir'],[
 ('Marché de Noël (Mercatu di Natale), place Saint-Nicolas','du 10 au 23 décembre 2026, dès 10 h en semaine et 9 h le week-end, jusqu’à 21 h','58 chalets d’artisans et de produits corses ; musique à midi et le soir, jusqu’à 23 h le samedi'),
 ('Musée de Bastia, palais des Gouverneurs','du 1er octobre au 30 avril : mardi au samedi, 9 h-12 h et 14 h-17 h','<strong>fermé pendant les vacances scolaires de Noël</strong> (du 19 décembre 2026 au 4 janvier 2027), le dimanche et le lundi'),
 ('Vieux port, citadelle, place Saint-Nicolas','toute l’année','en accès libre')])
+'<p><strong>Le musée</strong> coûte 5 € (2,50 € pour les 10-18 ans, les étudiants et les plus de 60 ans, gratuit avant 10 ans). Il rouvre après les fêtes, à partir du mardi 5 janvier 2027, aux horaires d’hiver ; de mai à septembre, il ouvre de 10 h à 18 h 30. Pendant les fêtes, la ville installe aussi une patinoire, une grande roue et la maison du père Noël (Casa di Babbu Natale) ; leurs horaires et prix n’étaient pas publiés à la date de notre relevé.</p>'
+f'<p><strong>Sans voiture</strong>, Bastia est le terminus du train corse : voir <a href="{T}">les horaires et les prix du train Bastia - Corte - Ajaccio</a>.</p>'
+'<p class="maj">Horaires et prix relevés le 19 décembre 2026 sur le site du musée de Bastia et dans Corse Net Infos (1er et 10 décembre 2026) ; ils peuvent changer, vérifiez avant de partir.</p>'))
before(EN,Q,I,'<h2 id="winter">Bastia in winter and at Christmas: what is open</h2>'
+tbl(['Place','When','Good to know'],[
 ('Christmas market (Mercatu di Natale), Place Saint-Nicolas','10 to 23 December 2026, from 10 am on weekdays and 9 am at weekends, until 9 pm','58 stalls of crafts and Corsican produce; music at lunchtime and in the evening, until 11 pm on Saturdays'),
 ('Bastia museum, Governors’ Palace','1 October to 30 April: Tuesday to Saturday, 9 am-12 pm and 2-5 pm','<strong>closed during the French Christmas school holidays</strong> (19 December 2026 to 4 January 2027), on Sundays and Mondays'),
 ('Old port, citadel, Place Saint-Nicolas','all year','free to wander')])
+'<p><strong>The museum</strong> costs €5 (€2.50 for ages 10-18, students and over-60s, free under 10). It reopens after the holidays, from Tuesday 5 January 2027, on winter hours; from May to September it opens 10 am to 6:30 pm. Over the holidays the town also sets up an ice rink, a big wheel and Father Christmas’s house (Casa di Babbu Natale); their hours and prices had not been published when we checked.</p>'
+f'<p><strong>Without a car</strong>, Bastia is the end of the Corsican railway: see <a href="{U}">times and fares for the Bastia - Corte - Ajaccio train</a>.</p>'
+'<p class="maj">Hours and prices checked on 19 December 2026 on the Bastia museum website and in Corse Net Infos (1 and 10 December 2026); they may change, check before you go.</p>')
retitle.add_faq(FR,P,'Le musée de Bastia est-il ouvert pendant les vacances de Noël ?','Non : le musée de Bastia (palais des Gouverneurs) ferme pendant les vacances scolaires de Noël, du 19 décembre 2026 au 4 janvier 2027. Le reste de l’hiver, il ouvre du mardi au samedi, de 9 h à 12 h et de 14 h à 17 h ; l’entrée coûte 5 €.','fr')
retitle.add_faq(FR,P,'Quand a lieu le marché de Noël de Bastia en 2026 ?','Du 10 au 23 décembre 2026, place Saint-Nicolas : 58 chalets, ouverts dès 10 h en semaine et 9 h le week-end, jusqu’à 21 h (23 h le samedi soir, avec les soirées musicales).','fr')
retitle.add_faq(EN,Q,'Is the Bastia museum open during the Christmas holidays?','No: the Bastia museum (Governors’ Palace) closes for the French Christmas school holidays, 19 December 2026 to 4 January 2027. The rest of the winter it opens Tuesday to Saturday, 9 am-12 pm and 2-5 pm; admission is €5.','en')
retitle.add_faq(EN,Q,'When is the Bastia Christmas market in 2026?','From 10 to 23 December 2026 on Place Saint-Nicolas: 58 stalls, open from 10 am on weekdays and 9 am at weekends, until 9 pm (11 pm on Saturday evenings, with live music).','en')
retitle.apply(FR,P,'Visiter Bastia : citadelle, musée et marché de Noël','Le vieux port, la citadelle et la place Saint-Nicolas de Bastia ; marché de Noël du 10 au 23 décembre 2026, musée à 5 €, fermé pendant les vacances de Noël.','fr')
retitle.apply(EN,Q,'Visiting Bastia: Citadel, Museum and Christmas Market','Bastia’s old port, citadel and Place Saint-Nicolas; Christmas market 10-23 December 2026, €5 museum, closed over the Christmas school holidays.','en')
stamp(FR,P); stamp(EN,Q)
print('ok')
