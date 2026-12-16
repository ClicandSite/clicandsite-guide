# 16/12/2026 19 h 47 : liens entrants (Rennes, Cancale, Camargue, Gordes) + Cauterets le 19/12 partout (n-py.com, 16/12).
src=open('/tmp/g/hiver_lieux_1216s.py').read(); exec(src[:src.index('# ===== Rennes =====')])
def agi(d,h,t,x): return f'<li class="ag"><span class="ag__d">{d}</span><div class="ag__b"><strong><a href="{h}">{t}</a></strong><p>{x}</p></div></li>'
def sub(r,p,pat,new,n=1):
    s=rd(r,p); s,k=re.subn(pat,lambda m:new,s,flags=re.S); assert (k==n if n else k>0),(p,k,pat[:60]); wr(r,p,s)
# marchés de Noël
P,Q='idees/marches-de-noel-france','ideas/christmas-markets-france'
for r,p,pr,d in ((FR,P,'provence/marseille/#noel-2026',0),(EN,Q,'provence/marseille/#christmas-2026',1)):
    s=rd(r,p); i=s.index(pr); j=s.index('</li>',i)+5
    B=('brittany/rennes/#christmas-2026','provence/gordes/#winter-2026','provence/camargue/#christmas-2026') if d else ('bretagne/rennes/#noel-2026','provence/gordes/#hiver-2026','provence/camargue/#noel-2026')
    h=(agi('20-28 Nov','../../'+B[0],'Rennes','Mail François-Mitterrand until 31 December, Place du Parlement until 3 January 2027. Free metro and buses on Saturday 19 December.')
      +agi('19 Dec','../../'+B[1],'Gordes','At the castle, Saturday 19 and Sunday 20 December only, 10 am to 6 pm.')+agi('19 Dec','../../'+B[2],'Saintes-Maries-de-la-Mer','Stalls until 3 January 2027, closed on the 25th, with horses, bulls and fireworks on 31 December at 7 pm.')) if d else typo(
      agi('20-28 nov.','../../'+B[0],'Rennes','Mail François-Mitterrand jusqu’au 31 décembre, place du Parlement jusqu’au 3 janvier 2027. Métro et bus gratuits le samedi 19 décembre.')
      +agi('19 déc.','../../'+B[1],'Gordes','Au château, les samedi 19 et dimanche 20 décembre seulement, de 10 h à 18 h.')+agi('19 déc.','../../'+B[2],'Les Saintes-Maries-de-la-Mer','Chalets jusqu’au 3 janvier 2027, fermés le 25, avec chevaux, taureaux et feu d’artifice le 31 décembre à 19 h.'))
    # Rennes tout de suite après Marseille (28 nov.), les deux autres à la fin de l'agenda
    a=h.index('</li>')+5; s=s[:j]+h[:a]+s[j:]; e=re.compile(r'\s*</(ol|ul)>').search(s,j).start(); s=s[:e]+h[a:]+s[e:]; wr(r,p,s)
# Provence fêtes
P,Q='idees/provence-25-decembre-1er-janvier','ideas/provence-christmas-day-new-years-day'
s=rd(FR,P); m=re.search(r'<h2>Quel programme pour le 25 décembre[^<]*</h2>',s); assert m
wr(FR,P,s.replace(m[0],typo('<h2>Le 1er janvier en Camargue</h2><p>Aux <a href="../../provence/camargue/#noel-2026">Saintes-Maries-de-la-Mer</a>, le jour de l’An se fête avec les chevaux et les taureaux : abrivado à 11 h 30, lâcher de chevaux à 12 h, spectacle de 14 h à 16 h, et des chalets ouverts jusqu’à 23 h. La veille, le feu d’artifice est tiré dès 19 h sur la plage. Le 25 décembre, les chalets et le parc ornithologique sont fermés. Venez en voiture : le bus d’Arles ne circule ni le 25 décembre ni le 1er janvier.</p>')+'\n    '+m[0],1))
s=rd(EN,Q); hs=re.findall(r'<h2>[^<]*</h2>',s); c=[h for h in hs if 'plan' in h.lower() or 'What to do on 25' in h or 'itinerary' in h.lower()]; print(hs); assert len(c)==1,c
wr(EN,Q,s.replace(c[0],'<h2>1 January in the Camargue</h2><p>In <a href="../../provence/camargue/#christmas-2026">Saintes-Maries-de-la-Mer</a>, New Year’s Day is celebrated with horses and bulls: an abrivado at 11.30 am, horses running through the village at noon, a show from 2 to 4 pm, and Christmas stalls open until 11 pm. The evening before, the fireworks on the beach start at 7 pm. On 25 December the stalls and the bird park are closed. Come by car: the bus from Arles does not run on 25 December or 1 January.</p>\n    '+c[0],1))
# Avignon-Arles : bus A50
P,Q='idees/avignon-arles-train','ideas/avignon-to-arles-train'
rep(FR,P,'Sans voiture, une excursion organisée au départ d’Avignon est le plus simple.',typo('Sans voiture, le <a href="../../provence/camargue/">bus A50</a> part de la gare d’Arles vers le parc aux flamants roses et les Saintes-Maries-de-la-Mer, du lundi au samedi en hiver ; pour les Baux, une excursion organisée au départ d’Avignon est le plus simple.'))
s=rd(EN,Q); m=re.search(r'Without a car, [^.]*Avignon[^.]*\.',s); print(m and m[0]); assert m
wr(EN,Q,s.replace(m[0],'Without a car, <a href="../../provence/camargue/">bus A50</a> runs from Arles station to the flamingo park and Saintes-Maries-de-la-Mer, Monday to Saturday in winter; for Les Baux, an organised day trip from Avignon is the easiest option.',1))
# Saint-Malo → Cancale
rep(FR,'bretagne/saint-malo','<span class="near__d">à 15 km</span>',typo('<span class="near__d">à 15 km, une demi-heure avec le bus 5</span>'))
s=rd(EN,'brittany/saint-malo'); m=re.search(r'cancale/">Cancale</a> <span class="near__d">([^<]*)</span>',s); wr(EN,'brittany/saint-malo',s.replace(m[0],m[0].replace(m[1],m[1]+', half an hour on bus 5'),1))
# ===== Cauterets =====
c='pyrenees/cauterets'
for a,b in (('au 15 décembre 2026, aucune nouvelle date n’est annoncée. Le Pont d’Espagne doit ouvrir le 19 décembre.','la station annonce désormais le samedi 19 décembre 2026, comme au Pont d’Espagne, si la neige le permet.'),):
    rep(FR,c,a,typo(b),2)
rep(FR,c,'au 15 décembre 2026, aucune nouvelle date n’est annoncée (relevé sur le site de N’PY). Le secteur du Pont d’Espagne doit ouvrir le 19 décembre.',typo('la station annonce désormais le samedi 19 décembre (relevé le 16 décembre 2026 sur le site de N’PY), comme pour le secteur du Pont d’Espagne.'))
rep(FR,c,'ouverture du Cirque du Lys reportée faute de neige (pas de nouvelle date au 15 décembre 2026)',typo('ouverture du Cirque du Lys reportée au 19 décembre 2026 faute de neige'))
rep(FR,c,'Reportée (pas de date au 15 décembre)','19 décembre (reportée)')
rep(EN,c,'as of 15 December 2026, no new date has been announced. The Pont d’Espagne is due to open on 19 December.','the resort now plans to open on Saturday 19 December 2026, as does the Pont d’Espagne, snow permitting.',2)
rep(EN,c,'as of 15 December 2026, no new date has been announced (checked on the N’PY website). The Pont d’Espagne area is due to open on 19 December.','the resort now plans to open on Saturday 19 December (checked on 16 December 2026 on the N’PY website), as does the Pont d’Espagne area.')
rep(EN,c,'opening of the Cirque du Lys postponed for lack of snow (no new date as of 15 December 2026)','opening of the Cirque du Lys postponed to 19 December 2026 for lack of snow')
rep(EN,c,'Postponed (no date as of 15 December)','19 December (postponed)')
retitle.apply(FR,c,'Cauterets 2026-2027 : ouverture le 19 décembre, forfait','Cauterets : ouverture du Cirque du Lys reportée au 19 décembre 2026, saison jusqu’au 18 avril 2027. Forfait 46 € la journée, accès depuis Lourdes.')
retitle.apply(EN,c,'Cauterets Ski 2026-2027: Opening on 19 December','Cauterets: the Cirque du Lys now plans to open on 19 December 2026, until 18 April 2027. Day pass €46, the Pont d’Espagne and getting there from Lourdes.','en')
stamp(FR,c); stamp(EN,c); n=0
for r,a,b in ((FR,'Cauterets a reporté son ouverture, faute de neige.','Cauterets vise désormais le 19 décembre 2026.'),(EN,'Cauterets has postponed its opening for lack of snow.','Cauterets now plans to open on 19 December 2026.')):
    for f in glob.glob(r+'/**/index.html',recursive=True):
        s=open(f).read()
        if a in s: n+=s.count(a); open(f,'w').write(s.replace(a,b))
print('cartes Cauterets',n)
# hub Pyrénées
p='pyrenees'
rep(FR,p,'Saint-Lary partiel dès le 13, Cauterets reporté.','Saint-Lary partiel, Cauterets le 19 aussi.',0)
rep(EN,p,'Saint-Lary partly from 13, Cauterets postponed.','Saint-Lary partly open, Cauterets on the 19th too.',0)
rep(FR,p,'Peyragudes et le Grand Tourmalet visent le 19 décembre, après des reports faute de neige ; Saint-Lary ouvre partiellement à partir du 13 décembre et Cauterets n’a pas encore de nouvelle date (relevé le 12 décembre 2026).',typo('Peyragudes, le Grand Tourmalet et Cauterets visent le 19 décembre, après des reports faute de neige ; Saint-Lary ouvre partiellement depuis le 13 décembre (relevé le 16 décembre 2026).'))
s=rd(EN,p); m=re.search(r'Saint-Lary opens partly from 13 December and Cauterets has no new date yet \(checked 12 December 2026\)',s); wr(EN,p,s.replace(m[0],'Cauterets has now set the same date, and Saint-Lary has been partly open since 13 December (checked 16 December 2026)',1))
rep(FR,p,'(ouverture 2026 reportée faute de neige)',typo('(ouverture 2026 reportée au 19 décembre)')); rep(EN,p,'(its 2026 opening was postponed for lack of snow)','(its 2026 opening was pushed back to 19 December)')
# calendrier des stations
P,Q='idees/stations-de-ski-ouvertes','ideas/ski-resort-opening-dates'
rep(FR,P,'Au 15 décembre 2026','Au 16 décembre 2026',0); rep(EN,Q,'On 15 December 2026, Val Thorens','On 16 December 2026, Val Thorens',2)
rep(FR,P,'Peyragudes et le Grand Tourmalet visent le 19 décembre ; Cauterets n’a pas de nouvelle date pour le Cirque du Lys.','Peyragudes, le Grand Tourmalet et Cauterets visent le 19 décembre.',2)
rep(EN,Q,'Peyragudes and the Grand Tourmalet are aiming for 19 December; Cauterets has no new date for the Cirque du Lys.','Peyragudes, the Grand Tourmalet and Cauterets are aiming for 19 December.',2)
rep(FR,P,'Cauterets a aussi reporté son ouverture, sans nouvelle date au 15 décembre pour le Cirque du Lys.','Cauterets a aussi reporté son ouverture au 19 décembre.',2)
rep(EN,Q,'Cauterets has also postponed its opening, with no new date as of 15 December for the Cirque du Lys.','Cauterets has also postponed its opening to 19 December.',2)
rep(FR,P,'le Cirque du Lys n’a toujours pas de date, le secteur du Pont d’Espagne vise le 19 décembre.','le Cirque du Lys et le Pont d’Espagne sont maintenant annoncés pour le 19 décembre.')
rep(EN,Q,'the Cirque du Lys still has no date, while the Pont d’Espagne area is aiming for 19 December.','the Cirque du Lys and the Pont d’Espagne area are both now due to open on 19 December.')
rep(FR,P,'Gourette avait annoncé un accès pour les piétons les 12 et 13 décembre ; pour le ski, regardez son bulletin du jour.','Gourette est confirmée pour le 19 par N’PY, et Luz-Ardiden annonce sa réouverture le même jour après les dernières chutes de neige.')
rep(EN,Q,'Gourette had announced access for walkers on 12 and 13 December; for skiing, check its daily report.','Gourette is confirmed for the 19th by N’PY, and Luz-Ardiden says it will reopen the same day after the recent snowfall.')
rep(FR,P,'Luz-Ardiden est ouverte depuis le 28 novembre sur quelques pistes','Luz-Ardiden a ouvert quelques pistes le 28 novembre'); rep(EN,Q,'Luz-Ardiden has been open since 28 November on a few runs','Luz-Ardiden opened a few runs on 28 November')
for r,p_,a,b in ((FR,P,'Reporté','19 déc.'),(EN,Q,'Postponed','19 Dec')):
    s=rd(r,p_); pat=re.compile(r'<span class="ag__d">'+a+r'</span>(<div class="ag__b"><strong><a href="../../pyrenees/cauterets/">)'); s,k=pat.subn(lambda m:f'<span class="ag__d">{b}</span>'+m[1],s); assert k==1
    s,k=re.subn(r'<span class="ag__d">'+a+r'</span>(<div class="ag__b"><strong><a href="../../pyrenees/grand-tourmalet/">)',lambda m:f'<span class="ag__d">{b}</span>'+m[1],s); print('tourmalet',k); wr(r,p_,s)
rep(FR,P,'ouverture reportée faute de neige, saison jusqu’au 18 avril 2027.','ouverture reportée au 19 décembre faute de neige, saison jusqu’au 18 avril 2027.')
rep(EN,Q,'opening postponed for lack of snow, season until 18 April 2027.','opening postponed to 19 December for lack of snow, season until 18 April 2027.')
# où skier à Noël
P,Q='idees/ou-skier-a-noel-2026','ideas/where-to-ski-christmas-2026'
rep(FR,P,'Au 9 décembre 2026, Saint-Lary et Cauterets ont reporté leur ouverture faute de neige, sans nouvelle date ; le Grand Tourmalet annonce une ouverture le 19 décembre, premier jour des vacances.',typo('Au 16 décembre 2026, les stations que nous suivons sont ouvertes ou annoncées pour les vacances. Dans les Pyrénées, Peyragudes, le Grand Tourmalet et Cauterets ont reporté leur ouverture au 19 décembre faute de neige, et Saint-Lary n’ouvre que quelques pistes depuis le 13.'),2)
s=rd(EN,Q); m=re.findall(r'As of 9 December 2026, Saint-Lary and Cauterets have postponed[^<"]*',s); print(m); assert len(m)==2 and m[0]==m[1]
s=s.replace(m[0],'As of 16 December 2026, the resorts we follow are open or due to open for the holidays. In the Pyrenees, Peyragudes, the Grand Tourmalet and Cauterets have pushed their opening back to 19 December for lack of snow, and Saint-Lary has only had a few runs open since the 13th.')
wr(EN,Q,s)
rep(FR,P,'Début décembre, la neige manque encore dans les Pyrénées : Saint-Lary et Cauterets ont reporté leur ouverture, et le Grand Tourmalet l’a repoussée au 19 décembre.',typo('À la mi-décembre, la neige manque encore dans les Pyrénées : Cauterets, Peyragudes et le Grand Tourmalet ont repoussé leur ouverture au 19 décembre, et Saint-Lary n’a ouvert que quelques pistes.'))
rep(EN,Q,'In early December, the Pyrenees are still short of snow: Saint-Lary and Cauterets have postponed their opening, and the Grand Tourmalet has pushed it back to 19 December.','In mid-December, the Pyrenees are still short of snow: Cauterets, Peyragudes and the Grand Tourmalet have pushed their opening back to 19 December, and Saint-Lary has only opened a few runs.')
N_='\xa0'
for r,p,a,b in ((FR,P,'Pyrénées : Saint-Lary et Tourmalet reportés.','Pyrénées : ouvertures visées le 19.'),(EN,Q,'Pyrenees: Saint-Lary and Tourmalet delayed.','Pyrenees: most aim for 19 December.')): rep(r,p,a,typo(b) if r==FR else b,0)
for r,p,a,b in ((FR,'pyrenees','Peyragudes et Tourmalet le 19 décembre, Saint-Lary partiel, Cauterets le 19 aussi.','Peyragudes, Tourmalet et Cauterets le 19 décembre, Saint-Lary partiel.'),(EN,'pyrenees','Peyragudes and Tourmalet on 19 December, Saint-Lary partly open, Cauterets on the 19th too.','Peyragudes, Tourmalet and Cauterets on 19 December, Saint-Lary partly open.')): rep(r,p,a,b,0)
