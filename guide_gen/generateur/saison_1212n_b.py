import re
NB='[   \n]+'
def sub(f, pat, rep, n=1):
    t=open(f).read(); t2,k=re.subn(pat, rep, t)
    print(k, f.split('/')[-2], pat[:50]); open(f,'w').write(t2)
F='/home/claude/clicandsite-guide/'; E='/home/claude/clicandsite-guide-en/'
sub(F+'pyrenees/peyragudes/index.html', r'annulée faute de neige'+NB+r':'+NB+r'la station visait', 'annulée faute de neige ; la station visait'.replace(' ;',' ;'))
sub(E+'pyrenees/peyragudes/index.html', r'cancelled for lack of snow: the resort then aimed', 'cancelled for lack of snow; the resort then aimed')
sub(F+'idees/stations-de-ski-ouvertes/index.html', r'Cauterets'+NB+':'+NB+'aucune'+NB+'nouvelle'+NB+'date'+NB+'annoncée'+NB+';', 'Cauterets : aucune nouvelle date annoncée ; <a href="../../pyrenees/peyragudes/">Peyragudes</a>, qui visait le 12 décembre, repousse au 19 décembre ;'.replace('annoncée ;','annoncée ;'))
sub(F+'idees/stations-de-ski-ouvertes/index.html', r'Relevé'+NB+'le'+NB+'11'+NB+'décembre'+NB+'2026'+NB+':'+NB+'le'+NB+'nombre', 'Relevé le 12 décembre 2026 : le nombre')
sub(E+'ideas/ski-resort-opening-dates/index.html', r'Cauterets: no new date announced;', 'Cauterets: no new date announced; <a href="../../pyrenees/peyragudes/">Peyragudes</a>, which was aiming for 12 December, moves to 19 December;')
sub(E+'ideas/ski-resort-opening-dates/index.html', r'Checked 11 December 2026: the number', 'Checked 12 December 2026: the number')
sub(F+'idees/stations-de-ski-ouvertes/index.html', r'(<strong>Cauterets</strong></a>'+NB+':'+NB+'aucune'+NB+'nouvelle'+NB+'date'+NB+'annoncée'+NB+';)', r'\1 <a href="../../pyrenees/peyragudes/"><strong>Peyragudes</strong></a>, qui visait le 12 décembre, repousse au 19 décembre ;')
sub(E+'ideas/ski-resort-opening-dates/index.html', r'(<strong>Cauterets</strong></a>: no new date announced;)', r'\1 <a href="../../pyrenees/peyragudes/"><strong>Peyragudes</strong></a>, which was aiming for 12 December, moves to 19 December;')
