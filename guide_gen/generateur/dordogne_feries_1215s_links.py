# Liens entrants + corrections Dordogne (15/12/2026, 19 h 47).
import sys,re,json; sys.path.insert(0,'/tmp/g')
from liens_util import add
import retitle
FR='/home/claude/clicandsite-guide'; EN=FR+'-en'; N='\xa0'
tf='Vous êtes en Dordogne pendant les fêtes'+N+'? Voir <a href="{u}">ce qui est ouvert le 25'+N+'décembre et le 1er'+N+'janvier</a> (Castelnaud, Marqueyssac, Reignac…, horaires et prix).'
te='In the Dordogne over the holidays? See <a href="{u}">what is open on Christmas Day and New Year’s Day</a> (Castelnaud, Marqueyssac, Reignac…, hours and prices).'
sf='dordogne-25-decembre-1er-janvier'; se='dordogne-christmas-day-new-years-day'
A=['chateau-de-castelnaud','jardins-de-marqueyssac','chateau-des-milandes','chateau-de-beynac','lascaux','sarlat-la-caneda','la-roque-gageac','perigueux']
add({'fr':('idees/'+sf,'Dordogne le 25 décembre','Châteaux et grottes ouverts à Noël et au 1er janvier.','chateau-de-castelnaud'),'en':('ideas/'+se,'Dordogne on Christmas Day','Castles and caves open on 25 December and 1 January.','chateau-de-castelnaud')},
 {'fr':[('aquitaine/'+a,'../../idees/'+sf+'/',tf) for a in A]+[('idees/'+x,'../'+sf+'/',tf) for x in ('bordeaux-sarlat-train','vacances-de-noel-2026','bordeaux-25-decembre-1er-janvier')],
  'en':[('aquitaine/'+a,'../../ideas/'+se+'/',te) for a in A]+[('ideas/'+x,'../'+se+'/',te) for x in ('bordeaux-to-sarlat-train','christmas-holidays-2026','bordeaux-christmas-day-new-years-day')]},'2026-12-15')
def rep(root,p,pairs):
    f=f'{root}/{p}/index.html'; s=open(f).read()
    for a,b in pairs:
        n=len(re.findall(a,s)); print(n,p,a[:50]); s=re.sub(a,b,s)
    open(f,'w').write(s)
S=r'[ \xa0]'
# billet jumelé Castelnaud-Marqueyssac 2026 : 24,50 / 12,30 €, du 7/02 au 11/11/2026 (castelnaud.com)
rep(FR,'aquitaine',[(f'jumelé avec Castelnaud 24{S}€',f'jumelé avec Castelnaud 24,50{N}€, février à novembre')])
rep(EN,'aquitaine',[('€24 combined with Castelnaud','€24.50 combined with Castelnaud, February to November')])
rep(FR,'aquitaine/jardins-de-marqueyssac',[(f'24{S}€ par adulte et 12{S}€ de 10 à 17 ans',f'24,50{N}€ par adulte et 12,30{N}€ de 10 à 17 ans, du 7{N}février au 11{N}novembre 2026')])
rep(EN,'aquitaine/jardins-de-marqueyssac',[('€24 per adult and €12 for ages 10 to 17','€24.50 per adult and €12.30 for ages 10 to 17, from 7 February to 11 November 2026')])
# marché de Sarlat 24, 25 et 31/12
rep(FR,'idees/bordeaux-sarlat-train',[(r'<p>Les horaires des 24, 25 et 31.*?</p>',f'<p>Le marché et la patinoire ferment à 18{N}h les 24 et 31{N}décembre et restent <strong>fermés toute la journée du 25{N}décembre</strong> (programme officiel 2026). Patinoire{N}: 5{N}€ la séance d’une heure.</p>')])
rep(EN,'ideas/bordeaux-to-sarlat-train',[(r'<p>The tourist office does not give separate hours.*?</p>','<p>The market and the ice rink close at 6 pm on 24 and 31 December and stay <strong>closed all day on 25 December</strong> (official 2026 programme). Ice rink: €5 for a one-hour session.</p>')])
F=[('chateau-de-castelnaud','Le château de Castelnaud est-il ouvert à Noël ?','Oui, même le 25 décembre, de 14 h à 17 h. Les autres jours des vacances de Noël, 1er janvier compris, il ouvre de 10 h à 17 h, avec une dernière entrée une heure avant la fermeture (relevé en décembre 2026).',
 'Is the Château de Castelnaud open at Christmas?','Yes, even on 25 December, from 2 pm to 5 pm. On the other days of the Christmas holidays, 1 January included, it opens 10 am to 5 pm, with last admission one hour before closing (checked in December 2026).'),
('jardins-de-marqueyssac','Les jardins de Marqueyssac sont-ils ouverts à Noël ?','Oui. Le 25 décembre, ils ouvrent de 14 h à 17 h. Du 20 décembre au 3 janvier, les autres jours, de 11 h à 17 h (relevé en décembre 2026).',
 'Are the Marqueyssac gardens open at Christmas?','Yes. On 25 December they open 2 pm to 5 pm. On the other days from 20 December to 3 January, 11 am to 5 pm (checked in December 2026).'),
('chateau-des-milandes','Le château des Milandes est-il ouvert pendant les vacances de Noël ?','Oui, de 10 h à 19 h jusqu’au 3 janvier 2027, sauf le 25 décembre et le 1er janvier. Le Père Noël est au château du 19 au 24 décembre, de 11 h 30 à 18 h 30.',
 'Is the Château des Milandes open over the Christmas holidays?','Yes, 10 am to 7 pm until 3 January 2027, except 25 December and 1 January. Father Christmas is at the château from 19 to 24 December, 11.30 am to 6.30 pm.'),
('sarlat-la-caneda','Quels sont les horaires du marché de Noël de Sarlat ?','Jusqu’au 31 décembre 2026, tous les jours de 10 h à 20 h, jusqu’à 22 h le vendredi et le samedi. Il ferme à 18 h les 24 et 31 décembre et reste fermé le 25. Patinoire : 5 € la séance d’une heure.',
 'What are the Sarlat Christmas market opening hours?','Until 31 December 2026, every day 10 am to 8 pm, until 10 pm on Fridays and Saturdays. It closes at 6 pm on 24 and 31 December and stays closed on the 25th. Ice rink: €5 for a one-hour session.'),
('perigueux','Quels sont les horaires du marché de Noël de Périgueux ?','Le village de Noël 2026 est ouvert du 4 décembre au 2 janvier, de 11 h à 20 h 30, et jusqu’à 22 h 30 le vendredi, le samedi et du 21 au 23 décembre. Il ferme à 16 h le 24, à 18 h le 31, et reste fermé le 25 décembre et le 1er janvier. Patinoire place de la Clautre : 6 €, 4 € en tarif réduit. La fête foraine, elle, est annoncée ouverte le 25 décembre et le 1er janvier, dès 14 h.',
 'What are the Périgueux Christmas market opening hours?','The 2026 Christmas village runs from 4 December to 2 January, 11 am to 8.30 pm, and until 10.30 pm on Fridays, Saturdays and from 21 to 23 December. It closes at 4 pm on the 24th, 6 pm on the 31st, and stays closed on 25 December and 1 January. Ice rink on Place de la Clautre: €6, €4 reduced. The funfair is announced as open on 25 December and 1 January, from 2 pm.'),
('bergerac','Quand a lieu le marché de Noël de Bergerac en 2026 ?','Du 4 au 27 décembre 2026, place Gambetta et dans le centre-ville. Il ouvre à 12 h (10 h le mercredi et le samedi) et ferme à 19 h 30, ou 20 h 30 le vendredi et le samedi. Il est fermé le 25 décembre.',
 'When is the Bergerac Christmas market in 2026?','From 4 to 27 December 2026, on Place Gambetta and in the town centre. It opens at 12 noon (10 am on Wednesdays and Saturdays) and closes at 7.30 pm, or 8.30 pm on Fridays and Saturdays. It is closed on 25 December.'),
('lascaux','Quand Lascaux IV ferme-t-il cet hiver ?','Lascaux IV ouvre de 10 h à 18 h jusqu’au 3 janvier 2027, sauf le 25 décembre et le 1er janvier. Il ferme ensuite à partir du 4 janvier, avec une réouverture annoncée le 7 février 2027.',
 'When does Lascaux IV close this winter?','Lascaux IV opens 10 am to 6 pm until 3 January 2027, except 25 December and 1 January. It then closes from 4 January, with reopening announced for 7 February 2027.')]
for p,q,a,qe,ae in F:
    print(p,retitle.add_faq(FR,'aquitaine/'+p,q,a,'fr'),retitle.add_faq(EN,'aquitaine/'+p,qe,ae,'en'))
