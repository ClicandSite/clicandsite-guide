# Liens vers les sections Noël de Normandie + Saint-Lary au 15/12 au soir (altiservice, bulletin du 15/12 19 h 30 : 0 piste ouverte, 3 en prévision). 16/12/2026
import sys,re; sys.path.insert(0,'/tmp/g')
FR='/home/claude/clicandsite-guide'; EN=FR+'-en'; N='\xa0'
def add(root,p,html,mark):
    f=f'{root}/{p}/index.html'; s=open(f).read()
    if mark in s: print('déjà',p); return
    m=re.search(r'<h2[^>]*>(Questions fréquentes|Frequently asked questions|FAQ)</h2>',s); assert m,p
    open(f,'w').write(s[:m.start()]+f'<p>{html}</p>\n'+s[m.start():]); print('lien',p)
h=f'En Normandie, les marchés de Noël de Honfleur et de Trouville restent ouverts le 25{N}décembre et le 1er{N}janvier{N}: voir <a href="../../normandie/#noel-2026">ce qui est ouvert en Normandie ces jours-là</a>.'
e='In Normandy, the Honfleur and Trouville Christmas markets stay open on 25 December and 1 January: see <a href="../../normandy/#christmas-2026">what is open in Normandy on those days</a>.'
for p in ('vacances-de-noel-2026','marches-de-noel-france','paris-deauville-train'): add(FR,'idees/'+p,h,'#noel-2026')
for p in ('christmas-holidays-2026','christmas-markets-france','paris-to-deauville-train'): add(EN,'ideas/'+p,e,'#christmas-2026')
add(FR,'idees/paris-mont-saint-michel-train',f'Vous y allez pendant les fêtes{N}? Voir <a href="../../normandie/mont-saint-michel/#noel-2026">le Mont-Saint-Michel à Noël</a>{N}: parcours lumineux gratuit, jours de fermeture de l’abbaye et grandes marées du 25 au 27{N}décembre.','#noel-2026')
add(EN,'ideas/paris-to-mont-saint-michel-train','Going over the holidays? See <a href="../../normandy/mont-saint-michel/#christmas-2026">Mont-Saint-Michel at Christmas</a>: free light trail, abbey closing days and the high tides of 25 to 27 December.','#christmas-2026')
for p in ('paris-bayeux-train','paris-caen-train'): add(FR,'idees/'+p,f'Pour les autres musées, voir <a href="../../normandie/plages-du-debarquement/#musees-hiver">les musées du Débarquement ouverts en décembre et en janvier</a>.','#musees-hiver')
for p in ('paris-to-bayeux-train','paris-to-caen-train'): add(EN,'ideas/'+p,'For the other museums, see <a href="../../normandy/plages-du-debarquement/#museums-winter">which D-Day museums are open in December and January</a>.','#museums-winter')
# Saint-Lary
for root,ps in ((FR,('pyrenees/saint-lary','idees/stations-de-ski-ouvertes')),(EN,('pyrenees/saint-lary','ideas/ski-resort-opening-dates'))):
    for p in ps:
        f=f'{root}/{p}/index.html'; s=open(f).read()
        for m in re.finditer(r'[^.;]{0,60}(?:soir du 13|evening of 13|13 December, the official)[^.;]{0,170}',s): print(p,'|',m.group(0))
# Le bulletin est édité le soir, station fermée : « 0 ouverte » ne veut pas dire « pas ouverte » ; on écrit donc les pistes en prévision (3 sur 59).
for root,ps in ((FR,('pyrenees/saint-lary','idees/stations-de-ski-ouvertes')),(EN,('pyrenees/saint-lary','ideas/ski-resort-opening-dates'))):
    for p in ps:
        f=f'{root}/{p}/index.html'; s=open(f).read()
        s,a=re.subn(r'(mais )?au soir du 13\sdécembre,?\sle bulletin officiel n’affichait encore aucune piste ouverte',f'le bulletin officiel du 15{N}décembre au soir prévoyait trois pistes ouvertes sur 59',s)
        s,b=re.subn(r'(but\s)?on\sthe\sevening\sof\s13\sDecember,?\sthe\sofficial\s(?:snow\s)?report\sstill\sshowed\sno\sruns\sopen','the official report on the evening of 15 December planned three open runs out of 59',s)
        s=re.sub(r'\(relevé le 14\sdécembre( 2026)?',lambda m:f'(relevé le 16{N}décembre'+(m.group(1) or ''),s) if a else s
        s=re.sub(r'\(checked\s14\sDecember','(checked 16 December',s) if b else s
        print(p,a,b); open(f,'w').write(s)
