# 15/12/2026 19 h 47 : titre et description encore au « 12 décembre » → 19 décembre ; phrases au passé ; petites stations des Pyrénées visant le 19 (quoifaireabordeaux.com 11/12, Europe 1/AFP 11/12).
import sys,re; sys.path.insert(0,'/tmp/g')
import retitle
FR='/home/claude/clicandsite-guide'; EN=FR+'-en'; N='\xa0'
print(retitle.apply(FR,'idees/stations-de-ski-ouvertes','Stations de ski ouvertes les 19 et 20 décembre 2026','Megève, La Grave et Les Saisies ouvrent le 19 décembre ; Peyragudes et Tourmalet le visent aussi. Les stations déjà ouvertes et le calendrier 2026-27.','fr'))
print(retitle.apply(EN,'ideas/ski-resort-opening-dates','Ski Resorts Open This Weekend: 19 December 2026','Megève, La Grave and Les Saisies open on 19 December; Peyragudes and Tourmalet are aiming for it too. Resorts already open and the 2026-27 calendar.','en'))
def rep(f,pairs):
    s=open(f).read()
    for a,b in pairs:
        rx=re.sub(r'(\\ |\\?\xa0| )','[ \xa0 ]',re.escape(a)); s,n=re.subn(rx,lambda m:b,s); assert n==1,(n,a)
    open(f,'w').write(s)
rep(FR+'/idees/stations-de-ski-ouvertes/index.html',[
 (' est ouverte (voir plus bas) ; <a href="../../pyrenees/cauterets/"><strong>Cauterets</strong></a> a reporté son ouverture faute de neige, sans nouvelle date au 9 décembre.',f' est ouverte en partie{N}; le point sur les autres stations est plus bas.'),
 ('</strong></a> ouvre en continu le vendredi 11 décembre.','</strong></a>'+N+f': ouverte en continu depuis le vendredi 11{N}décembre.'),
 ('<li>Samedi 12 décembre : La Plagne (en continu,',f'<li>Depuis le samedi 12{N}décembre{N}: La Plagne (en continu,'),
 ('<li>Samedi 5 décembre : <a',f'<li>Depuis le samedi 5{N}décembre{N}: <a'),
 ('et Le Mourtis le 18 ; Gourette',f'et Le Mourtis le 18{N}; Gavarnie-Gèdre, Val Louron, Hautacam, Artouste, Guzet, Porté-Puymorens, Formiguères et Cambre d’Aze visent aussi le 19. Gourette')])
rep(EN+'/ideas/ski-resort-opening-dates/index.html',[
 (' is open (see below); <a href="../../pyrenees/cauterets/"><strong>Cauterets</strong></a> has postponed its opening for lack of snow, with no new date as of 9 December.',' is partly open; see below for the other resorts.'),
 ('</strong></a> opens daily from Friday 11 December.','</strong></a>: open daily since Friday 11 December.'),
 ('<li>Saturday 12 December: La Plagne','<li>Since Saturday 12 December: La Plagne'),
 ('<li>Saturday 5 December: <a','<li>Since Saturday 5 December: <a'),
 ('and Le Mourtis on the 18th; Gourette','and Le Mourtis on the 18th; Gavarnie-Gèdre, Val Louron, Hautacam, Artouste, Guzet, Porté-Puymorens, Formiguères and Cambre d’Aze are also aiming for the 19th. Gourette')])
