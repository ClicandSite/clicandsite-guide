# 18/12/2026 19 h 47 : NOUVELLE PAGE « Que faire à Ajaccio quand il pleut » FR+EN (objectif 2, programme 7 : Ajaccio).
# Sources relevées le 18/12/2026 :
#  musee-fesch.com/infos-pratiques : 1/11-30/04 tous les jours 9 h-17 h ; fermeture annuelle 1-15 janvier ; fermé 25/12 et 1/01 ; 9 € / 6 € ;
#   chapelle impériale seulement l'été. (Fiche de l'office de tourisme ajaccio-tourisme.com, copie du 1/11/2026 : 10 €, gratuit jusqu'à 18 ans, 9 h-17 h du 16/01 au 31/12 → prix divergent signalé.)
#  musees-nationaux-malmaison.fr/musee-maisonbonaparte (FR + EN infos pratiques) : fermé le lundi (ouvert les lundis fériés) ; 1/10-31/03 10 h 30-12 h 30 (dernière entrée 12 h)
#   et 13 h 15-16 h 30 (dernière entrée 16 h) ; 10 €, 8 € réduit ; gratuit UE < 26 ans et pour tous le 1er dimanche du mois. 25/12 et 1/01 : non publié.
#  ajaccio-tourisme.com « le marché » : mardi-dimanche le matin jusqu'à 13 h, Halle gourmande jusqu'à 14 h, fermé lundi, 1/01, 1/05, 25/12, place Campinchi
#   (heure d'ouverture contradictoire 7 h / 9 h → non écrite).
#  ajaccio-tourisme.com « marché de Noël » : 4-24/12/2026 place Campinchi, dim.-jeu. 10 h-21 h, ven.-sam. 10 h-22 h, 24/12 fermeture 18 h, nocturne 20/12 jusqu'à minuit,
#   patinoire 300 m² 10 h-20 h ; concerts église Saint-Roch 23/12 (A Capella) et 30/12 (Spartimu) 19 h 30, 10 €.
#  Naporama : seule source de 2025 (corsicalovers) → cité sans horaires. Cathédrale : citée sans horaires.
import sys; sys.path.insert(0,'/tmp/g')
import re
src=open('/tmp/g/bretagne_marseille_1216a.py').read(); exec(src[:src.index('# ===== Saint-Malo =====')])
from winter_gen import build
from liens_util import add as liens
N='\xa0'
bf=typo(
 '<p>Ajaccio n’a que quelques grandes visites couvertes, mais elles sont toutes dans le centre, à cinq minutes à pied les unes des autres{N}: le palais Fesch, la maison natale de Napoléon et le marché, avec sa halle gourmande. <strong>Le piège, ce sont les horaires d’hiver{N}:</strong> la maison Bonaparte ferme le lundi et à l’heure du déjeuner, le marché ne tient que le matin, et le palais Fesch ferme du 1er au 15{N}janvier.</p>'
 '\n<h2 id="visites">Les visites à l’abri</h2>'
 +li('<strong>Le palais Fesch, musée des Beaux-Arts</strong>, rue du Cardinal-Fesch{N}: la collection de peintures italiennes réunie par le cardinal Fesch, oncle de Napoléon, l’une des plus importantes de France après le Louvre. Du 1er{N}novembre au 30{N}avril, <strong>tous les jours de 9 h à 17 h</strong>. Fermé le 25{N}décembre, le 1er{N}janvier et <strong>du 1er au 15{N}janvier</strong> (fermeture annuelle). Plein tarif 9{N}€ et tarif réduit 6{N}€ sur le site du musée (la fiche de l’office de tourisme indique 10{N}€). La chapelle impériale n’ouvre que l’été.',
     '<strong>La maison Bonaparte</strong>, rue Saint-Charles{N}: la maison natale de Napoléon, devenue musée national. D’octobre à mars, du mardi au dimanche de 10 h 30 à 12 h 30 (dernière entrée à 12 h) et de 13 h 15 à 16 h 30 (dernière entrée à 16 h){N}; <strong>fermée le lundi</strong>, sauf les lundis fériés. 10{N}€, 8{N}€ en tarif réduit, <strong>gratuit pour les moins de 26 ans résidents de l’Union européenne</strong> et pour tous le premier dimanche du mois. Ouverture le 25{N}décembre et le 1er{N}janvier{N}: non publiée, appelez avant.',
     '<strong>Le marché et la halle gourmande</strong>, place Campinchi{N}: charcuterie, fromages, poisson, pâtisseries et vins corses, avec une partie couverte, la halle gourmande, ouverte jusqu’à 14 h. Le marché tient du mardi au dimanche, le matin jusqu’à 13 h. <strong>Fermé le lundi</strong>, le 25{N}décembre et le 1er{N}janvier.',
     'La <strong>cathédrale Notre-Dame-de-l’Assomption</strong>, où Napoléon a été baptisé, est à deux pas de la maison Bonaparte. Tout près, le petit musée <strong>Naporama</strong> raconte l’épopée de Napoléon en dioramas de figurines{N}: ses horaires d’hiver ne sont pas publiés de façon fiable, vérifiez sur place.')
 +'\n<h2 id="jour">Quelle visite selon le jour{N}?</h2>'
 +tbl(['Jour','Ouverts','Fermés'],[
     ['Lundi','Palais Fesch (9 h-17 h)','Maison Bonaparte, marché'],
     ['Du mardi au samedi','Palais Fesch, maison Bonaparte (sauf 12 h 30-13 h 15), marché le matin','—'],
     ['Dimanche','Palais Fesch, maison Bonaparte (gratuite le premier dimanche du mois), marché le matin','—'],
     ['25 décembre et 1er janvier','À confirmer pour la maison Bonaparte','Palais Fesch, marché'],
     ['Du 2 au 15 janvier','Maison Bonaparte (sauf le lundi), marché (sauf le lundi)','Palais Fesch (fermeture annuelle)']])
 +'\n<h2 id="noel">Pendant les fêtes</h2>'
 +'<p>Le <strong>marché de Noël</strong> occupe la place Campinchi jusqu’au 24{N}décembre 2026{N}: de 10 h à 21 h du dimanche au jeudi, jusqu’à 22 h le vendredi et le samedi, nocturne jusqu’à minuit le dimanche 20{N}décembre, fermeture à 18 h le 24. Entrée libre. Sa patinoire de 300{N}m² ouvre de 10 h à 20 h.</p>'
 +'<p>Deux <strong>concerts de Noël</strong> se tiennent à l’abri, en l’église Saint-Roch, à 19 h 30{N}: un concert a cappella le mercredi 23{N}décembre et le groupe Spartimu le mercredi 30{N}décembre (10{N}€).</p>'
 +'\n<h2 id="journee">Une journée pluvieuse à Ajaccio</h2>'
 +'<p>Le matin, le marché et la halle gourmande (sauf le lundi), puis la maison Bonaparte avant sa pause de midi. Déjeuner dans la vieille ville. L’après-midi, le palais Fesch, ouvert jusqu’à 17 h tous les jours sauf du 1er au 15{N}janvier. Le lundi, faites l’inverse{N}: palais Fesch le matin, cathédrale et vieille ville ensuite. Pas de voiture{N}? Voir <a href="../train-corse-bastia-corte-ajaccio/">le train de Bastia et Corte à Ajaccio</a>. Pour la ville par beau temps, voir notre <a href="../../corse/ajaccio/">guide d’Ajaccio</a>.</p>'
 +'<p class="maj">Horaires et tarifs relevés en décembre 2026 sur les sites du palais Fesch, de la maison Bonaparte (musées nationaux de Malmaison) et d’Ajaccio Tourisme{N}; ils peuvent changer, vérifiez avant de partir.</p>').replace('{N}',N)
be=('<p>Ajaccio has only a few major indoor sights, but they are all in the centre, five minutes’ walk from each other: the Palais Fesch, Napoleon’s birthplace and the market with its food hall. <strong>The catch is the winter hours:</strong> the Maison Bonaparte closes on Mondays and over lunch, the market only runs in the morning, and the Palais Fesch closes from 1 to 15 January.</p>'
 '\n<h2 id="sights">Indoor sights</h2>'
 +li('<strong>Palais Fesch, Museum of Fine Arts</strong>, Rue du Cardinal-Fesch: the collection of Italian paintings gathered by Cardinal Fesch, Napoleon’s uncle, one of the largest in France after the Louvre. From 1 November to 30 April, <strong>daily, 9 am to 5 pm</strong>. Closed on 25 December, 1 January and <strong>from 1 to 15 January</strong> (annual closure). Full price €9 and reduced €6 on the museum’s website (the tourist office listing says €10). The Imperial Chapel only opens in summer.',
     '<strong>Maison Bonaparte</strong>, Rue Saint-Charles: Napoleon’s birthplace, now a national museum. October to March, Tuesday to Sunday, 10.30 am to 12.30 pm (last entry noon) and 1.15 pm to 4.30 pm (last entry 4 pm); <strong>closed on Mondays</strong>, except public-holiday Mondays. €10, €8 reduced, <strong>free for EU residents under 26</strong> and for everyone on the first Sunday of the month. Opening on 25 December and 1 January: not published, call ahead.',
     '<strong>The market and the food hall</strong>, Place Campinchi: Corsican charcuterie, cheese, fish, pastries and wine, with a covered part, the Halle Gourmande, open until 2 pm. The market runs Tuesday to Sunday, mornings until 1 pm. <strong>Closed on Mondays</strong>, 25 December and 1 January.',
     '<strong>Notre-Dame-de-l’Assomption Cathedral</strong>, where Napoleon was baptised, is a short walk from the Maison Bonaparte. Close by, the small <strong>Naporama</strong> museum tells Napoleon’s story in figurine dioramas: its winter hours are not reliably published, so check on the spot.')
 +'\n<h2 id="day">Which visit on which day?</h2>'
 +tbl(['Day','Open','Closed'],[
     ['Monday','Palais Fesch (9 am-5 pm)','Maison Bonaparte, market'],
     ['Tuesday to Saturday','Palais Fesch, Maison Bonaparte (except 12.30-1.15 pm), market in the morning','—'],
     ['Sunday','Palais Fesch, Maison Bonaparte (free on the first Sunday of the month), market in the morning','—'],
     ['25 December and 1 January','Maison Bonaparte to be confirmed','Palais Fesch, market'],
     ['2 to 15 January','Maison Bonaparte (not Mondays), market (not Mondays)','Palais Fesch (annual closure)']])
 +'\n<h2 id="christmas">Over the holidays</h2>'
 +'<p>The <strong>Christmas market</strong> fills Place Campinchi until 24 December 2026: 10 am to 9 pm Sunday to Thursday, until 10 pm on Friday and Saturday, late opening until midnight on Sunday 20 December, closing at 6 pm on the 24th. Free entry. Its 300 m² ice rink opens 10 am to 8 pm.</p>'
 +'<p>Two <strong>Christmas concerts</strong> take place indoors, in the Church of Saint-Roch, at 7.30 pm: an a cappella concert on Wednesday 23 December and the group Spartimu on Wednesday 30 December (€10).</p>'
 +'\n<h2 id="rainy-day">A rainy day in Ajaccio</h2>'
 +'<p>In the morning, the market and food hall (not on Mondays), then the Maison Bonaparte before its lunch break. Lunch in the old town. In the afternoon, the Palais Fesch, open until 5 pm every day except 1 to 15 January. On a Monday, do it the other way round: Palais Fesch in the morning, then the cathedral and the old town. No car? See <a href="../corsica-train-bastia-corte-ajaccio/">the train from Bastia and Corte to Ajaccio</a>. For the town in fine weather, see our <a href="../../corsica/ajaccio/">Ajaccio guide</a>.</p>'
 +'<p class="maj">Opening hours and prices checked in December 2026 on the websites of the Palais Fesch, the Maison Bonaparte (Malmaison national museums) and Ajaccio Tourisme; they may change, so check before you go.</p>')
P=dict(photo='ajaccio',og='ajaccio',date='2026-12-18',acts=[],
 fr=dict(path='idees/que-faire-a-ajaccio-quand-il-pleut',home='Accueil',crumbs=[('Idées','idees/')],crumb_last='Ajaccio quand il pleut',
  title='Que faire à Ajaccio quand il pleut : musées, horaires',
  desc='Ajaccio sous la pluie : palais Fesch tous les jours 9 h-17 h (fermé 1-15 janvier), maison Bonaparte fermée le lundi, marché le matin, Noël.',
  h1='Que faire à Ajaccio quand il pleut',
  lead='Les peintures italiennes du palais Fesch, la maison natale de Napoléon, la halle du marché : à Ajaccio, les visites à l’abri tiennent dans le centre. Il suffit de connaître leurs horaires d’hiver.',
  body=bf,book_lead='Des activités à réserver à Ajaccio.',
  faq=[(typo(q),typo(a)) for q,a in [
   ('Que faire à Ajaccio quand il pleut ?','Visiter le palais Fesch (tous les jours de 9 h à 17 h en hiver, fermé du 1er au 15 janvier), la maison Bonaparte (fermée le lundi), le marché et sa halle gourmande le matin (fermés le lundi), et la cathédrale où Napoléon a été baptisé.'),
   ('Que visiter à Ajaccio le lundi ?','Le palais Fesch, ouvert tous les jours de 9 h à 17 h de novembre à avril (sauf du 1er au 15 janvier). La maison Bonaparte et le marché sont fermés le lundi.'),
   ('Quels sont les horaires de la maison Bonaparte en hiver ?','D’octobre à mars, du mardi au dimanche de 10 h 30 à 12 h 30 et de 13 h 15 à 16 h 30, dernière entrée à 16 h. Fermée le lundi, sauf les lundis fériés. 10 €, gratuit pour les moins de 26 ans résidents de l’UE et pour tous le premier dimanche du mois.'),
   ('Le palais Fesch est-il ouvert en janvier ?','Non du 1er au 15 janvier, fermeture annuelle. Il rouvre ensuite tous les jours de 9 h à 17 h. Il est aussi fermé le 25 décembre.'),
   ('Jusqu’à quand dure le marché de Noël d’Ajaccio ?','Jusqu’au 24 décembre 2026, place Campinchi : de 10 h à 21 h du dimanche au jeudi, jusqu’à 22 h le vendredi et le samedi, fermeture à 18 h le 24. Patinoire de 10 h à 20 h.')]],
  cards_t='Nos guides de la Corse',cards=[dict(href='corse/ajaccio/',photo='ajaccio',name='Ajaccio',txt='La cité impériale, la Parata et les îles Sanguinaires.'),dict(href='idees/train-corse-bastia-corte-ajaccio/',photo='corte',name='Train en Corse',txt='Horaires et prix entre Bastia, Corte et Ajaccio.'),dict(href='corse/piana/',photo='piana',name='Piana',txt='Les calanques au nord d’Ajaccio.')]),
 en=dict(path='ideas/ajaccio-rainy-day',home='Home',crumbs=[('Ideas','ideas/')],crumb_last='Ajaccio on a rainy day',
  title='Things to Do in Ajaccio When It Rains: Museums',
  desc='Ajaccio in the rain: Palais Fesch daily 9 am-5 pm (closed 1-15 January), Maison Bonaparte closed Mondays, morning market, Christmas events.',
  h1='Things to do in Ajaccio when it rains',
  lead='The Italian paintings of the Palais Fesch, Napoleon’s birthplace, the market hall: in Ajaccio, the indoor sights are all in the centre. You just need to know their winter hours.',
  body=be,book_lead='Things to book in Ajaccio.',
  faq=[('What to do in Ajaccio when it rains?','Visit the Palais Fesch (daily 9 am to 5 pm in winter, closed 1 to 15 January), the Maison Bonaparte (closed Mondays), the market and its food hall in the morning (closed Mondays), and the cathedral where Napoleon was baptised.'),
   ('What to visit in Ajaccio on a Monday?','The Palais Fesch, open daily 9 am to 5 pm from November to April (except 1 to 15 January). The Maison Bonaparte and the market are closed on Mondays.'),
   ('What are the Maison Bonaparte winter opening hours?','October to March, Tuesday to Sunday, 10.30 am to 12.30 pm and 1.15 pm to 4.30 pm, last entry 4 pm. Closed on Mondays, except public-holiday Mondays. €10, free for EU residents under 26 and for everyone on the first Sunday of the month.'),
   ('Is the Palais Fesch open in January?','Not from 1 to 15 January (annual closure). It then reopens daily, 9 am to 5 pm. It is also closed on 25 December.'),
   ('How long does the Ajaccio Christmas market run?','Until 24 December 2026, on Place Campinchi: 10 am to 9 pm Sunday to Thursday, until 10 pm on Friday and Saturday, closing at 6 pm on the 24th. Ice rink 10 am to 8 pm.')],
  cards_t='Our Corsica guides',cards=[dict(href='corsica/ajaccio/',photo='ajaccio',name='Ajaccio',txt='The imperial city, La Parata and the Sanguinaires islands.'),dict(href='ideas/corsica-train-bastia-corte-ajaccio/',photo='corte',name='Corsica by train',txt='Times and fares between Bastia, Corte and Ajaccio.'),dict(href='corsica/piana/',photo='piana',name='Piana',txt='The calanques north of Ajaccio.')]))
T={'fr':[('ajaccio','Activités à Ajaccio','La ville de Napoléon et les sorties en mer.')],'en':[('ajaccio','Things to do in Ajaccio','Napoleon’s home town and boat trips.')]}
VI={'fr':('Activités à Ajaccio','La ville de Napoléon et les sorties en mer, dont une visite d’une heure sur la vie de Napoléon.'),'en':('Things to do in Ajaccio','Napoleon’s home town and boat trips, including a one-hour tour on Napoleon’s life.')}
for l,root,d in (('fr',FR,'corse'),('en',EN,'corsica')):
    assert len(P[l]['title'])<=58,len(P[l]['title']); assert len(P[l]['desc'])<=160,(l,len(P[l]['desc']))
    out=build(P,l); tpl=re.findall(r'<li class="act">.*?</li>',open(f'{root.rstrip("/")}/{d}/calvi/index.html').read(),re.S)[0]; cards=''
    tag='clicandsite-%s-%s'%(l,P[l]['path'].replace('/','-'))
    src_city=open(f'{root.rstrip("/")}/{d}/ajaccio/index.html').read()
    u=re.search(r'href="(https://www\.getyourguide[^"]*ajaccio-l1535[^"]*)"',src_city).group(1); u=re.sub(r'cmp=[a-z0-9-]+','cmp='+tag,u)
    v=re.search(r'href="(https://www\.viator\.com/[^"]*d4192-152641P1[^"]*)"',src_city).group(1); v=re.sub(r'campaign=[a-z0-9-]+','campaign='+tag,v)
    k=re.sub(r'href="[^"]*"',lambda m:'href="'+u+'"',tpl,1); k=re.sub(r'(<h3 class="act__t">).*?(</h3>)',lambda m:m[1]+VI[l][0]+m[2],k); k=re.sub(r'(<p class="act__d">).*?(</p>)',lambda m:m[1]+VI[l][1]+m[2],k)
    vb='<a class="bk bk--via" href="'+v+'" rel="sponsored nofollow noopener" target="_blank">'+('Visite guidée' if l=='fr' else 'Guided tour')+'</a>'
    k=k.replace('</a></p>','</a>'+vb+'</p>',1); assert vb in k; cards=k
    s=open(out).read(); assert '<ul class="acts"></ul>' in s; s=s.replace('<ul class="acts"></ul>','<ul class="acts">'+cards+'</ul>')
    s,k=re.subn(r'<p>(?:(?!</p>).)*(?:ou-skier-a-noel|where-to-ski-christmas)(?:(?!</p>).)*</p>\s*','',s,flags=re.S); print('ski retiré',k)
    open(out,'w').write(s); print(out,len(re.sub('<[^>]+>',' ',P[l]['body']).split()))
