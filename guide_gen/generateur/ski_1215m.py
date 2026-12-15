# 15/12/2026 7 h 47 : stations ouvertes au 12/12 (FAQ) + Valloire-Galibier-Thabor le 19/12 (valloire.net, skipass.valloire.com) ;
# La Plagne, Les Arcs, La Rosière, Avoriaz, Châtel (mistertravel 12/12) ; Les Orres (CAES CNRS 11/12) ; guide-ski.fr 12/12.
import re
S='[ \xa0 ]'
def rx(a): return re.escape(a).replace('\\ ',S)
def go(f,prs,fr):
    s=open(f).read()
    for a,b in prs:
        if fr: b=re.sub(r' (?=[;:?!])|(?<=\d) (?=décembre)','\xa0',b)
        s,n=re.subn(rx(a),lambda m:b,s); print(n,a[:60]); assert n
    open(f,'w').write(s)
go('/home/claude/clicandsite-guide/idees/stations-de-ski-ouvertes/index.html',[
 ('Au 8 décembre 2026, Val Thorens','Au 14 décembre 2026, Val Thorens'),
 ('Isola 2000 et Auron sont ouvertes, ainsi que Font-Romeu dans les Pyrénées. Avoriaz ouvre le 11 décembre ; La Plagne, Valloire et Les Orres le 12 décembre ; Saint-Lary en partie le 13 ; Peyragudes et le Grand Tourmalet le 19 décembre. Cauterets a reporté son ouverture sans nouvelle date.',
  'Isola 2000 et Auron sont ouvertes, ainsi que Font-Romeu dans les Pyrénées. Se sont ajoutées Avoriaz et Châtel (en partie) le 11 décembre, puis La Plagne, Les Arcs, La Rosière et Les Orres le 12. Peyragudes et le Grand Tourmalet visent le 19 décembre ; Cauterets n’a pas de nouvelle date pour le Cirque du Lys.'),
 ('Pralognan-la-Vanoise ; extension prévue','Pralognan-la-Vanoise ; Valloire et Valmeinier réunies dans le domaine Galibier-Thabor (160 km de pistes), après l’ouverture de Valloire seule du 12 au 18 ; extension prévue')],True)
go('/home/claude/clicandsite-guide-en/ideas/ski-resort-opening-dates/index.html',[
 ('On 8 December 2026, Val Thorens','On 14 December 2026, Val Thorens'),
 ('as is Font-Romeu in the Pyrenees. Avoriaz opens on 11 December; La Plagne, Valloire and Les Orres on 12 December; Saint-Lary partly on the 13th; Peyragudes and the Grand Tourmalet on 19 December. Cauterets has postponed its opening with no new date.',
  'as is Font-Romeu in the Pyrenees. Avoriaz and part of Châtel joined them on 11 December, then La Plagne, Les Arcs, La Rosière and Les Orres on the 12th. Peyragudes and the Grand Tourmalet are aiming for 19 December; Cauterets has no new date for the Cirque du Lys.'),
 ('Pralognan-la-Vanoise; more runs','Pralognan-la-Vanoise; Valloire and Valmeinier joined as the Galibier-Thabor area (160 km of runs), after Valloire alone from 12 to 18 December; more runs')],False)
for r in ('clicandsite-guide','clicandsite-guide-en'):
    f=f'/home/claude/{r}/assets/style.css'; s=open(f).read()
    if 'article.prose{min-width:0}' not in s: s=s.rstrip('\n')+'\narticle.prose{min-width:0}\n'; open(f,'w').write(s)
