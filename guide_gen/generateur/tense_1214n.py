# 14/12/2026 : les horaires SNCF ont changé le 13/12 → passé composé
import re,glob
R=[('clicandsite-guide',[(r'([Ll])es horaires changent le 13([  ])décembre',r'\1es horaires ont changé le 13\2décembre')]),
   ('clicandsite-guide-en',[(r'as times change on 13([  ])December',r'as timetables changed on 13\1December'),(r'Times change on 13([  ])December',r'Timetables changed on 13\1December')])]
for repo,rules in R:
    for f in glob.glob(f'/home/claude/{repo}/**/index.html',recursive=True):
        s=open(f,encoding='utf-8').read(); t=s
        for a,b in rules: t=re.sub(a,b,t)
        if t!=s: open(f,'w',encoding='utf-8').write(t); print(f)
