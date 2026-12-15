# Liens entrants + corrections Val de Loire (15/12/2026, 7 h 47).
import sys,re; sys.path.insert(0,'/tmp/g')
from liens_util import add,R
import retitle
sf,se='chateaux-de-la-loire-25-decembre-1er-janvier','loire-chateaux-christmas-day-new-years-day'
tf='Vous visitez pendant les fêtes\xa0? Voir <a href="{u}">les châteaux de la Loire ouverts le 25 décembre et le 1er janvier</a> (Chenonceau, Cheverny, Langeais…).'
te='Visiting over the holidays? See <a href="{u}">which Loire châteaux are open on Christmas Day and New Year’s Day</a> (Chenonceau, Cheverny, Langeais…).'
L={'fr':[(f'chateaux-de-la-loire/{c}',f'../../idees/{sf}/',tf) for c in ('chenonceau','cheverny','chambord','amboise','villandry','blois','chaumont-sur-loire')]+[(f'idees/{c}',f'../{sf}/',tf) for c in ('paris-amboise-train','paris-blois-train','vacances-de-noel-2026','paris-25-decembre-1er-janvier')],
   'en':[(f'loire-valley/{c}',f'../../ideas/{se}/',te) for c in ('chenonceau','cheverny','chambord','amboise','villandry','blois','chaumont-sur-loire')]+[(f'ideas/{c}',f'../{se}/',te) for c in ('paris-to-amboise-train','paris-to-blois-train','christmas-holidays-2026','paris-christmas-day-new-years-day')]}
add({'fr':(f'idees/{sf}','Châteaux de la Loire à Noël','Ouverts ou fermés les 25 décembre et 1er janvier.','chenonceau'),
     'en':(f'ideas/{se}','Loire châteaux at Christmas','Open or closed on 25 December and 1 January.','chenonceau')},L,'2026-12-15')
miss=[]
def rep(l,p,*prs):
    f=R[l]+p+'/index.html'; s=open(f).read()
    for a,b in prs:
        rx=re.escape(a).replace('\\ ','[ \xa0\u202f]').replace('’','[’\']'); b=re.sub(r' (?=€|[;:?!](?:\s|$)|h\b)','\xa0',b) if l=='fr' else b
        s,n=re.subn(rx,lambda m:b,s); print(l,p,n,a[:50]); miss.append((p,a)) if not n else None
    open(f,'w').write(s)
rep('fr','chateaux-de-la-loire/chenonceau',
 ('Comptez 15 € avec le dépliant de visite, ou 19 € avec l’audioguide, pour le château, les jardins et les galeries.','En 2026, 19 € avec le dépliant de visite ou 24 € avec l’audioguide, pour le château, les jardins et les galeries ; 15 € ou 20 € de 7 à 18 ans, gratuit pour les moins de 7 ans (relevé en décembre 2026).'),
 ('<dd>15 € (19 € avec audioguide)</dd>','<dd>19 € (24 € avec audioguide)</dd>'),
 ('de mi-novembre à décembre, de 9 h 30 à 17 h. Du 28','pendant les vacances de Noël, on y entre de 9 h 30 à 18 h du 19 au 25 décembre, et jusqu’à 18 h 30 du 26 au 31. Du 28'),
 ('avec une soirée nocturne le 23 décembre','avec deux nocturnes jusqu’à 22 h, les 23 et 30 décembre'),
 ('De mi-novembre à décembre, de 9 h 30 à 17 h.','Du 19 au 25 décembre 2026, on y entre de 9 h 30 à 18 h ; du 26 au 31 décembre, de 9 h 30 à 18 h 30. Il est ouvert le jour de Noël.'),
 ('<dd>9 h 30 – 17 h l’hiver</dd>','<dd>Dès 9 h 30, tous les jours</dd>'))
rep('en','loire-valley/chenonceau',
 ('Allow €15 with the visitor leaflet, or €19 with the audio guide, for the château, gardens and galleries.','In 2026, €19 with the visitor leaflet or €24 with the audio guide, for the château, gardens and galleries; €15 or €20 for ages 7 to 18, free under 7 (checked in December 2026).'),
 ('<dd>€15 (€19 with audio guide)</dd>','<dd>€19 (€24 with audio guide)</dd>'),
 ('from mid-November to December, 9.30 am to 5 pm. From 28','over the Christmas holidays you can enter from 9.30 am to 6 pm from 19 to 25 December, and until 6.30 pm from 26 to 31 December. From 28'),
 ('with an evening opening on 23 December','with two evening openings until 10 pm, on 23 and 30 December'),
 ('From mid-November to December, 9.30 am to 5 pm.','From 19 to 25 December 2026 you can enter from 9.30 am to 6 pm; from 26 to 31 December, 9.30 am to 6.30 pm. It is open on Christmas Day.'),
 ('<dd>9.30 am – 5 pm in winter</dd>','<dd>From 9.30 am, every day</dd>'))
rep('fr','chateaux-de-la-loire',('15 € (19 € avec audioguide)','19 € (24 € avec audioguide)'),('17,50 € ; Clos','17,30 € ; Clos'),('décors de Noël de fin novembre à début janvier.',f'décors de Noël de fin novembre à début janvier. Le jour de Noël, Chenonceau, Cheverny et Langeais sont ouverts : voir <a href="../idees/{sf}/">les châteaux ouverts le 25 décembre et le 1er janvier</a>.'))
rep('en','loire-valley',('€15 (€19 with audio guide)','€19 (€24 with audio guide)'),('€17.50; Clos','€17.30; Clos'),('Christmas decorations from late November to early January.',f'Christmas decorations from late November to early January. On Christmas Day, Chenonceau, Cheverny and Langeais are open: see <a href="../ideas/{se}/">which châteaux open on 25 December and 1 January</a>.'))
rep('fr','chateaux-de-la-loire/amboise',('En hiver, le château royal ferme à l’heure du déjeuner ; le','En hiver, le château royal ferme à l’heure du déjeuner, sauf pendant les vacances de Noël (jusqu’au 3 janvier, billetterie de 9 h à 17 h sans interruption) ; le'))
rep('en','loire-valley/amboise',('In winter the royal château closes over lunch; Clos','In winter the royal château closes over lunch, except during the Christmas holidays (until 3 January the ticket office is open 9 am to 5 pm without a break); Clos'))
rep('fr','chateaux-de-la-loire/chaumont-sur-loire',('c’est moins cher hors saison.','en hiver, 16 €, 9 € de 12 à 18 ans et 4 € de 6 à 11 ans.'))
rep('en','loire-valley/chaumont-sur-loire',('it is cheaper out of season.','in winter, €16, €9 for ages 12 to 18 and €4 for ages 6 to 11.'))
rep('fr','chateaux-de-la-loire/villandry',(' au 3 janvier, avec une soirée nocturne le 6 décembre.',' au 3 janvier.'))
rep('en','loire-valley/villandry',(' to 3 January, with an evening opening on 6 December.',' to 3 January.'))
for l,p,q,a in (('fr','chateaux-de-la-loire/cheverny','Que faire à Cheverny à Noël ?','Du 28 novembre 2026 au 10 janvier 2027, le château est décoré, avec un sapin de 30 mètres sur la pelouse et des projections sur la façade à la tombée de la nuit. Les 25 décembre et 1er janvier, un spectacle équestre est donné à 15 h (8 € dès 3 ans, en plus de l’entrée).'),
 ('fr','chateaux-de-la-loire/cheverny','Combien coûte l’entrée de Cheverny ?','15,50 € pour le château et les jardins, 20,50 € avec l’exposition Moulinsart (11,50 € et 16 € en tarif réduit), gratuit pour les moins de 7 ans. En 2027 : 16 € et 21 €. Relevé en décembre 2026.'),
 ('en','loire-valley/cheverny','What’s on at Cheverny at Christmas?','From 28 November 2026 to 10 January 2027 the château is decorated, with a 30-metre tree on the lawn and projections on the façade after dark. On 25 December and 1 January there is an equestrian show at 3 pm (€8 from age 3, on top of admission).'),
 ('en','loire-valley/cheverny','How much is a ticket to Cheverny?','€15.50 for the château and gardens, €20.50 with the Marlinspike Hall exhibition (€11.50 and €16 reduced), free under 7. In 2027: €16 and €21. Checked in December 2026.')):
    print(retitle.add_faq(R[l].rstrip('/'),p,q,a,l))
# Chambord 24 et 31 décembre
rep('fr','chateaux-de-la-loire/chambord',('du 19 décembre au 2 janvier, de 9 h à 18 h.','du 19 décembre au 2 janvier, de 9 h à 18 h (16 h les 24 et 31 décembre).'))
rep('en','loire-valley/chambord',('from 19 December to 2 January, 9 am to 6 pm.','from 19 December to 2 January, 9 am to 6 pm (4 pm on 24 and 31 December).'))
# Section Noël de Villandry écrite après </html> : remise dans la page
f=R['fr']+'chateaux-de-la-loire/villandry/index.html'; s=open(f).read(); i=s.index('</html>')+7; x=s[i:].strip()
if x: s=s[:i]+'\n'; s=s.replace('<h2>Comment aller à Villandry</h2>',x+'<h2>Comment aller à Villandry</h2>',1); open(f,'w').write(s)
print('MANQUANTS',miss)
