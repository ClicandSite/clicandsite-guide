import glob,subprocess,time
from playwright.sync_api import sync_playwright as P
for r,port in (('clicandsite-guide',8123),('clicandsite-guide-en',8124)):
    d='/home/claude/'+r; sv=subprocess.Popen(['python3','-m','http.server',str(port)],cwd=d,stdout=-3,stderr=-3); time.sleep(1)
    with P() as p:
        b=p.chromium.launch(); c=b.new_context(viewport={'width':390,'height':844}); c.route('**/*',lambda x: x.continue_() if 'localhost' in x.request.url and not x.request.url.endswith(('.jpg','.webp','.png')) else x.abort()); g=c.new_page(); bad=[]; n=0
        for f in sorted(glob.glob(d+'/**/index.html',recursive=True)):
            q=f[len(d)+1:-10]
            if q.startswith(('_','admin')): continue
            g.goto(f'http://localhost:{port}/{q}',wait_until='domcontentloaded'); n+=1
            w=g.evaluate('document.documentElement.scrollWidth')
            if w>391: bad.append((q,w,g.evaluate('[...document.querySelectorAll("table")].map(t=>t.scrollWidth).join()')))
        print(r,n,len(bad)); [print(' ',x) for x in bad]
    sv.terminate()
