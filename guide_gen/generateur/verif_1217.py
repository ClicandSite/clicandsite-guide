import re,json,glob,subprocess,html
for r in ('clicandsite-guide','clicandsite-guide-en'):
    fs=subprocess.run(['git','-C','/home/claude/'+r,'diff','--name-only'],capture_output=True,text=True).stdout.split()
    for f in fs:
        if not f.endswith('index.html'): continue
        s=open(f'/home/claude/{r}/{f}').read()
        vis=[(html.unescape(q),html.unescape(re.sub('<[^>]+>','',a))) for q,a in re.findall(r'<summary>(.*?)</summary>(.*?)</details>',s,re.S)]
        ld=[]
        for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>',s,re.S):
            d=json.loads(m)
            for n in (d if isinstance(d,list) else d.get('@graph',[d])):
                if n.get('@type')=='FAQPage': ld=[(e['name'],html.unescape(re.sub('<[^>]+>','',e['acceptedAnswer']['text']))) for e in n['mainEntity']]
        z=lambda l:[tuple(re.sub(r'\s+',' ',x).strip() for x in t) for t in l]
        if z(vis)!=z(ld): print('FAQ diff',r,f,len(vis),len(ld))
        ids=re.findall(r'\bid="([^"]+)"',s)
        if len(ids)!=len(set(ids)): print('ids doubles',f)
print('verif ok')
