# Liens entrants de la page Provence fêtes + Arles enrichie + prix Cosquer + Pyrénées/Vosges au 19/12 (15/12/2026, 13 h 47).
import sys,re; sys.path.insert(0,'/tmp/g')
from liens_util import add,R
import retitle
sf,se='provence-25-decembre-1er-janvier','provence-christmas-day-new-years-day'
tf='Vous êtes en Provence pendant les fêtes\xa0? Voir <a href="{u}">ce qui est ouvert en Provence le 25 décembre et le 1er janvier</a> (palais des Papes, Carrières des Lumières, Marseille, Aix, Arles).'
te='In Provence over the holidays? See <a href="{u}">what’s open in Provence on Christmas Day and New Year’s Day</a> (Palais des Papes, Carrières des Lumières, Marseille, Aix, Arles).'
C=('avignon','baux-de-provence','marseille','arles','aix-en-provence')
L={'fr':[(f'provence/{c}',f'../../idees/{sf}/',tf) for c in C]+[(f'idees/{c}',f'../{sf}/',tf) for c in ('que-faire-a-avignon-quand-il-pleut','que-faire-a-marseille-le-dimanche','vacances-de-noel-2026','cote-d-azur-25-decembre-1er-janvier')],
   'en':[(f'provence/{c}',f'../../ideas/{se}/',te) for c in C]+[(f'ideas/{c}',f'../{se}/',te) for c in ('avignon-rainy-day','marseille-on-a-sunday','christmas-holidays-2026','french-riviera-christmas-day-new-years-day')]}
add({'fr':(f'idees/{sf}','Provence à Noël','Ouvert ou fermé les 25 décembre et 1er janvier.','avignon'),
     'en':(f'ideas/{se}','Provence at Christmas','Open or closed on 25 December and 1 January.','avignon')},L,'2026-12-15')
miss=[]
def rep(l,p,*prs):
    f=R[l]+p+'/index.html'; s=open(f).read()
    for a,b in prs:
        n=s.count(a); s=s.replace(a,b); print(l,p,n,a[:50]); 
        if not n: miss.append((p,a[:60]))
    open(f,'w').write(s)
N='\xa0'
def nb(s): return re.sub(r'(\d h) (?=\d\d\b)',r'\1'+N,re.sub(r' (?=€|[;:?!](?:\s|<|$)|h\b)',N,s))
# Arles : horaires d'hiver, prix et fermetures (la page n'en avait aucun)
li_fr=nb('<li><strong>Arènes et théâtre antique</strong> : tous les jours de 10 h 30 à 16 h 30 du 2 novembre au 28 février, dernière entrée à 16 h ; fermés le 25 décembre et le 1er janvier. Plein tarif 11 €, réduit 9 €, gratuit pour les moins de 18 ans.</li><li><strong>Musée départemental Arles antique</strong> : de 9 h 30 à 18 h, fermé le mardi, le 25 décembre et le 1er janvier.</li><li><strong>LUMA</strong> : la tour et ses terrasses sont gratuites, les expositions payantes. Du mercredi au dimanche, de 10 h à 18 h ; fermé le 25 décembre, ouvert dès midi le 1er janvier. Le parc est ouvert tous les jours, de 7 h à 18 h 30.</li><li><strong>Pass Liberté</strong> : quatre monuments au choix, le musée Réattu et un autre musée, valable un mois.</li><li><strong>Salon des santonniers</strong> : jusqu’au 10 janvier 2027, tous les jours de 10 h à 18 h, sauf le 25 décembre et le 1er janvier.</li>')
li_en='<li><strong>Arena and ancient theatre</strong>: daily 10.30 am to 4.30 pm from 2 November to 28 February, last entry at 4 pm; closed on 25 December and 1 January. Full price €11, reduced €9, free under 18.</li><li><strong>Arles antique museum</strong>: 9.30 am to 6 pm, closed on Tuesdays, 25 December and 1 January.</li><li><strong>LUMA</strong>: the tower and its terraces are free, exhibitions are ticketed. Wednesday to Sunday, 10 am to 6 pm; closed on 25 December, open from noon on 1 January. The park opens every day, 7 am to 6.30 pm.</li><li><strong>Pass Liberté</strong>: four monuments of your choice, the Musée Réattu and one other museum, valid for one month.</li><li><strong>Santon makers’ fair</strong>: until 10 January 2027, daily 10 am to 6 pm, except 25 December and 1 January.</li>'
for l,li,old,new in (('fr',li_fr,'relevés en novembre 2026','relevés en décembre 2026'),('en',li_en,'checked in November 2026','checked in December 2026')):
    f=R[l]+'provence/arles/index.html'; s=open(f).read(); i=s.index('id="infos-2026"'); j=s.index('<li>',i) if '<li>' in s[i:i+400] else s.index('<li',i); k=s.index('</li>',j)+5
    s=s[:j]+li+s[k:]; assert old in s; s=s.replace(old,new,1); open(f,'w').write(s)
retitle.apply(R['fr'].rstrip('/'),'provence/arles','Visiter Arles : arènes, horaires, prix et Van Gogh','Visiter Arles : arènes et théâtre antique de 10 h 30 à 16 h 30 l’hiver, 11 €, gratuit avant 18 ans. LUMA, Alyscamps et lieux de Van Gogh.','fr')
retitle.apply(R['en'].rstrip('/'),'provence/arles','Visiting Arles: Arena Hours, Prices and Van Gogh','Visiting Arles: the arena and ancient theatre open 10.30 am to 4.30 pm in winter, €11, free under 18. LUMA tower, Alyscamps and Van Gogh’s places.','en')
for l,q,a in (('fr','Combien coûte l’entrée des arènes d’Arles ?','11 € en plein tarif, 9 € en tarif réduit, gratuit pour les moins de 18 ans. Un billet couplé avec le théâtre antique existe. Relevé en décembre 2026.'),
              ('fr','Quels sont les horaires des arènes d’Arles en hiver ?','Tous les jours de 10 h 30 à 16 h 30 du 2 novembre 2026 au 28 février 2027, dernière entrée à 16 h. Les arènes sont fermées le 25 décembre et le 1er janvier.'),
              ('en','How much is a ticket to the Arles arena?','€11 full price, €9 reduced, free under 18. A combined ticket with the ancient theatre is available. Checked in December 2026.'),
              ('en','What are the Arles arena’s winter opening hours?','Daily from 10.30 am to 4.30 pm from 2 November 2026 to 28 February 2027, last entry at 4 pm. The arena is closed on 25 December and 1 January.')):
    print(retitle.add_faq(R[l].rstrip('/'),'provence/arles',q,a,l))
# Les Baux : jours fériés
for l,q,a in (('fr','Les Carrières des Lumières sont-elles ouvertes à Noël ?','Oui, tous les jours, jours fériés compris : de 11 h à 18 h le 25 décembre et le 1er janvier, de 10 h à 18 h les autres jours de décembre. Le château des Baux est fermé le 25 décembre.'),
              ('en','Are the Carrières des Lumières open at Christmas?','Yes, every day including public holidays: 11 am to 6 pm on 25 December and 1 January, 10 am to 6 pm on other December days. The Château des Baux is closed on 25 December.')):
    print(retitle.add_faq(R[l].rstrip('/'),'provence/baux-de-provence',q,a,l))
# Cosquer : 19 € sur grotte-cosquer.com (15/12/2026)
for p in ('idees/que-faire-a-marseille-le-dimanche','idees/que-faire-a-marseille-quand-il-pleut'):
    f=R['fr']+p+'/index.html'; s=open(f).read(); s,n=re.subn(r'18([ \xa0 ]€, (?:réservez un créneau|11))',r'19\1',s); print(p,n); open(f,'w').write(s); n or miss.append(p)
for p in ('ideas/marseille-on-a-sunday','ideas/marseille-rainy-day'):
    f=R['en']+p+'/index.html'; s=open(f).read(); s,n=re.subn(r'€18(, (?:book a time slot|€11))',r'€19\1',s); print(p,n); open(f,'w').write(s); n or miss.append(p)
print('MANQUANTS',miss)
