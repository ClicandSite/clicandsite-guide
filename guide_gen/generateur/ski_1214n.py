# Passe 14/12/2026 1 h 47 : « Ouvertes ce week-end » 19-20/12 + Saint-Lary (bulletin officiel altiservice 13/12 19 h 30)
import re,sys
FR='/home/claude/clicandsite-guide/'; EN='/home/claude/clicandsite-guide-en/'
def pat(old): return re.compile(''.join('[ \u00a0\u202f]' if c in ' \u00a0\u202f' else re.escape(c) for c in old))
def typo(t):
    if '/idees/' in CUR or '/clicandsite-guide/' in CUR and '-en/' not in CUR:
        t=re.sub(r' ([:;?!])','\u00a0\\1',t)
        t=re.sub(r'(\d) (janvier|février|mars|avril|mai|juin|juillet|août|septembre|octobre|novembre|décembre|déc\.)',lambda m:m.group(1)+'\u00a0'+m.group(2),t)
    else:
        t=re.sub(r'(\d) (January|December|Dec)\b',lambda m:m.group(1)+'\u00a0'+m.group(2),t)
    return t
CUR=''
def sub(path,old,new,count=1):
    global CUR; CUR=path
    s=open(path,encoding='utf-8').read()
    P=pat(old); n=len(P.findall(s))
    assert n>=1, (path,old[:80])
    s=P.sub(lambda m:typo(new),s,count=0 if count==0 else count)
    open(path,'w',encoding='utf-8').write(s); print('ok',path,n)
NB=' '

def subre(path,rx,new):
    global CUR; CUR=path
    s=open(path,encoding='utf-8').read()
    s2,n=re.subn(rx,lambda m:typo(new),s,count=1,flags=re.S)
    assert n==1,(path,rx[:60]); open(path,'w',encoding='utf-8').write(s2); print('ok re',path)
# ---- FR stations
p=FR+'idees/stations-de-ski-ouvertes/index.html'
sub(p,'Ouvertes ce week-end des 12 et 13 décembre 2026','Ouvertes ce week-end des 19 et 20 décembre 2026')
sub(p,'à Chamonix, le Brévent et Vallorcine.</li></ul>','à Chamonix, le Brévent et Vallorcine.</li><li>Samedi 19 décembre (annoncé, sous réserve d’enneigement) : ouverture générale de <a href="../../alpes/megeve/"><strong>Megève</strong></a> et de <a href="../../alpes/la-grave/"><strong>La Grave</strong></a> ; Espace Diamant (Les Saisies), Morillon et Sixt-Fer-à-Cheval (Grand Massif), Pralognan-la-Vanoise ; extension prévue aux Gets et aux Contamines-Montjoie.</li></ul>')
subre(p,r'<p><strong>Reportées faute de neige.{0,3}:</strong>.*?</p>','<p><strong>Pyrénées, encore peu de neige :</strong> <a href="../../pyrenees/peyragudes/"><strong>Peyragudes</strong></a> et <a href="../../pyrenees/grand-tourmalet/"><strong>le Grand Tourmalet</strong></a> visent le samedi 19 décembre, après deux reports ; <a href="../../pyrenees/saint-lary/"><strong>Saint-Lary</strong></a> annonce une ouverture progressive depuis le dimanche 13 décembre, d’abord sur trois pistes du secteur du Vallon (Combe Sabourès, Isard, Baby Merlans), mais au soir du 13 décembre le bulletin officiel n’affichait encore aucune piste ouverte ; à <a href="../../pyrenees/cauterets/"><strong>Cauterets</strong></a>, le Cirque du Lys n’a toujours pas de date, le secteur du Pont d’Espagne vise le 19 décembre. Relevé le 14 décembre 2026 : ces dates restent prévisionnelles et le nombre de pistes ouvertes change chaque jour, consultez la page « ouvertures en temps réel » de la station avant de partir.</p>')
subre(p,r'<span class="ag__d">Reporté</span><div class="ag__b"><strong><a href="\.\./\.\./pyrenees/saint-lary/">Saint-Lary</a></strong><p>.*?</p>','<span class="ag__d">13 déc.</span><div class="ag__b"><strong><a href="../../pyrenees/saint-lary/">Saint-Lary</a></strong><p>Ouverture du 4 décembre reportée faute de neige ; ouverture progressive annoncée à partir du 13 décembre, sur quelques pistes.</p>')
# ---- EN stations
p=EN+'ideas/ski-resort-opening-dates/index.html'
sub(p,'Open this weekend, 12 and 13 December 2026','Open this weekend, 19 and 20 December 2026')
sub(p,'in Chamonix, Le Brévent and Vallorcine.</li></ul>','in Chamonix, Le Brévent and Vallorcine.</li><li>Saturday 19 December (announced, snow permitting): full opening of <a href="../../french-alps/megeve/"><strong>Megève</strong></a> and <a href="../../french-alps/la-grave/"><strong>La Grave</strong></a>; Espace Diamant (Les Saisies), Morillon and Sixt-Fer-à-Cheval (Grand Massif), Pralognan-la-Vanoise; more runs planned at Les Gets and Les Contamines-Montjoie.</li></ul>')
subre(p,r'<p><strong>Postponed for lack of snow:</strong>.*?</p>','<p><strong>Pyrenees, still short of snow:</strong> <a href="../../pyrenees/peyragudes/"><strong>Peyragudes</strong></a> and <a href="../../pyrenees/grand-tourmalet/"><strong>the Grand Tourmalet</strong></a> are aiming for Saturday 19 December, after two postponements; <a href="../../pyrenees/saint-lary/"><strong>Saint-Lary</strong></a> announces a gradual opening from Sunday 13 December, first on three runs in the Vallon area (Combe Sabourès, Isard, Baby Merlans), but on the evening of 13 December the official report still showed no runs open; in <a href="../../pyrenees/cauterets/"><strong>Cauterets</strong></a>, the Cirque du Lys still has no date, while the Pont d’Espagne area is aiming for 19 December. Checked 14 December 2026: these dates are provisional and the number of open runs changes daily, so check the resort’s live opening page before you go.</p>')
subre(p,r'<span class="ag__d">Postponed</span><div class="ag__b"><strong><a href="\.\./\.\./pyrenees/saint-lary/">Saint-Lary</a></strong><p>.*?</p>','<span class="ag__d">13 Dec</span><div class="ag__b"><strong><a href="../../pyrenees/saint-lary/">Saint-Lary</a></strong><p>Opening on 4 December postponed for lack of snow; gradual opening announced from 13 December, on a few runs.</p>')
# ---- Saint-Lary
p=FR+'pyrenees/saint-lary/index.html'
sub(p,'la station annoncera la nouvelle date sur saintlary.com (relevé le 4 décembre 2026).',
 'la station annonce une ouverture progressive à partir du dimanche 13 décembre 2026, d’abord sur trois pistes du secteur du Vallon (Combe Sabourès, Isard, Baby Merlans), accessibles par le téléphérique Pic Lumière ou la télécabine d’Espiaube ; au soir du 13 décembre, le bulletin officiel n’affichait encore aucune piste ouverte (relevé le 14 décembre 2026, à vérifier sur saintlary.com avant de partir).')
sub(p,'une ouverture partielle est annoncée à partir du dimanche 13 décembre 2026 (relevé le 11 décembre), à confirmer sur saintlary.com.',
 'une ouverture progressive est annoncée à partir du dimanche 13 décembre 2026 sur trois pistes du secteur du Vallon ; au soir du 13 décembre, le bulletin officiel n’affichait encore aucune piste ouverte (relevé le 14 décembre), à vérifier sur saintlary.com.',0)
p=EN+'pyrenees/saint-lary/index.html'
sub(p,'a partial opening is announced from Sunday 13 December 2026 (checked 11 December), to be confirmed on saintlary.com.',
 'a gradual opening is announced from Sunday 13 December 2026 on three runs in the Vallon area (Combe Sabourès, Isard, Baby Merlans), reached by the Pic Lumière cable car or the Espiaube gondola; on the evening of 13 December the official report still showed no runs open (checked 14 December), so check saintlary.com before you go.',0)
