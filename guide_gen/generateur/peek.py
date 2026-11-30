import sys,re,html
for f in sys.argv[1:]:
    s=open(f).read()
    t=html.unescape(re.search(r'<title>(.*?)</title>',s).group(1)); d=html.unescape(re.search(r'name="description" content="([^"]*)"',s).group(1))
    print('==',f,'\n T:',t,'\n D:',d)
    for q in re.findall(r'<summary>(.*?)</summary>',s): print('  Q:',html.unescape(q))
    txt=re.sub(r'<[^>]+>',' ',re.sub(r'(?s)<script.*?</script>|<style.*?</style>','',s)); print('  mots:',len(txt.split()))
