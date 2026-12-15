# 15/12/2026 13 h 47 : Pyrénées, compléments (quoifaireabordeaux.com 11/12 ; guide-ski.fr 12/12).
import re
N='\xa0'
for f,a,b in (('/home/claude/clicandsite-guide/idees/stations-de-ski-ouvertes/index.html',' Relevé le 14 décembre 2026'+N+': ces dates',' Ailleurs dans le massif, Luz-Ardiden est ouverte depuis le 28 novembre sur quelques pistes, La Pierre Saint-Martin annonce une ouverture quotidienne à partir du 19 décembre et Le Mourtis le 18'+N+'; Gourette et Piau-Engaly avaient reporté leur ouverture sans nouvelle date confirmée au 11 décembre. Relevé le 15 décembre 2026'+N+': ces dates'),
 ('/home/claude/clicandsite-guide-en/ideas/ski-resort-opening-dates/index.html',' Checked 14 December 2026: these dates',' Elsewhere in the range, Luz-Ardiden has been open since 28 November on a few runs, La Pierre Saint-Martin plans to open daily from 19 December and Le Mourtis on the 18th; Gourette and Piau-Engaly had postponed with no confirmed new date as of 11 December. Checked 15 December 2026: these dates')):
    s=open(f).read(); rx=re.sub(r'(\\ |\\?\xa0| )','[ \xa0\u202f]',re.escape(a))
    s,n=re.subn(rx,lambda m:b,s); assert n==1,(f,n); open(f,'w').write(s)
