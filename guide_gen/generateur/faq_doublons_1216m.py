# 16/12/2026 : FAQ presque identiques (« Que voir à X ? » / « près de X ? ») : question reformulée ; 2 doublons de durée fusionnés.
src=open('/tmp/g/hiver_riviera_1216m.py').read(); exec(src[:src.index('# ---------- 1.')])
nz=lambda x:re.sub('[\xa0 ]',' ',x)
def ren(r,p,q,new,lang):
    new=typo(new) if lang=='fr' else new; s=rd(r,p); s,k=re.subn('<summary>'+rx(q)+'</summary>',f'<summary>{new}</summary>',s); assert k==1,(p,q)
    def fn(n):
        h=[e for e in n['mainEntity'] if nz(e['name'])==nz(q)]; assert len(h)==1,(p,q); h[0]['name']=new
    wr(r,p,ld(s,fn))
def drop(r,p,q):
    s=rd(r,p); s,k=re.subn('<details><summary>'+rx(q)+'</summary><p>.*?</p></details>','',s); assert k==1,(p,q)
    def fn(n): n['mainEntity']=[e for e in n['mainEntity'] if nz(e['name'])!=nz(q)]
    wr(r,p,ld(s,fn))
for p,a,b in [('chatelet-les-halles','Que voir près de Châtelet-Les Halles ?','Où aller ensuite à pied depuis Châtelet-Les Halles ?'),('saint-michel','Que voir près de Saint-Michel ?','Où aller ensuite à pied depuis Saint-Michel ?'),('bastille','Que voir près de la Bastille ?','Où aller ensuite à pied depuis la Bastille ?'),('saint-germain-des-pres','Que voir près de Saint-Germain-des-Prés ?','Où aller ensuite à pied depuis Saint-Germain-des-Prés ?')]: ren(FR,'paris/'+p,a,b,'fr')
for p,n in [('paris/chatelet-les-halles','Châtelet-Les Halles'),('paris/buttes-chaumont','the Buttes-Chaumont'),('paris/batignolles','Batignolles'),('french-riviera/vieil-antibes','Old Antibes'),('paris/bastille','the Bastille'),('paris/saint-michel','Saint-Michel'),('paris/saint-germain-des-pres','Saint-Germain-des-Prés'),('paris/bercy','Bercy')]: ren(EN,p,f'What is there to see near {n}?',f'Where can you go next from {n}?','en')
drop(FR,'paris/champs-elysees','Combien de temps passer sur les Champs-Élysées ?')
faq(FR,'paris/champs-elysees','Combien de temps pour parcourir les Champs-Élysées ?','Environ 30 à 45 minutes à pied entre la Concorde et l’Arc de Triomphe ; comptez 1 à 2 heures en vous arrêtant.','fr')
drop(EN,'paris/louvre','How long should you spend at the Louvre?')
rep(EN,'ideas/ski-resort-opening-dates','weekends), Valloire, Les Orres and Villard-de-Lans;','weekends), Valloire, <a href="../../french-alps/la-clusaz/">La Clusaz</a>, Le Grand-Bornand, Les Orres and Villard-de-Lans;')
