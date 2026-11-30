import sys,re,html
s=open(sys.argv[1]).read(); s=re.sub(r'(?s)<script.*?</script>|<style.*?</style>|<header.*?</header>|<footer.*?</footer>','',s)
m=re.search(r'(?s)<main.*?</main>',s); s=m.group(0) if m else s
s=re.sub(r'</(p|li|h\d|dd|dt|tr|details|summary)>','\n',s); t=html.unescape(re.sub(r'<[^>]+>','',s))
print(re.sub(r'\n\s*\n+','\n',t))
