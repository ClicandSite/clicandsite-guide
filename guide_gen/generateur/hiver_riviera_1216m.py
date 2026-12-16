# 16/12/2026 7 h 47 : enrichissement (aucune nouvelle adresse) des pages saison « Côte d'Azur en hiver », « vacances de février 2027 »,
# « Route du Mimosa », « Mandelieu » (FR + EN) + ouvertures de ski remises au passé.
# Sources relevées le 16/12/2026 :
#  - Fête du Mimosa 2027 jour par jour, tarifs, navettes : routedumimosa.com (fiche Mandelieu 615658) ; 12 chars, 2 corsos : mandelieu-tourisme.com
#  - Mimosalia 30-31/01 (gratuit) et corso de Bormes 20-21/02 (5 €) : en.bormeslesmimosas.com (office de tourisme)
#  - Corse = zone A pour l'hiver 2027 (13/02-1/03) : corsenetinfos.corsica
#  - Bus 100% Neige Nice → Auron / Isola 2000 (10 € / 14 €, réservation la veille avant midi) : lignesdazur.com
#  - Climat Nice (max 12-13 °C, min 5-6 °C ; ~5 jours de pluie par mois) : fiche Météo-France 06088007 (Nice-Rimiez)
#  - Soldes 6/01-2/02/2027 : mediaterranee.com ; Prom'Classic 10/01 : explorenicecotedazur.com ; Festival des Jeux 26-28/02 : cotedazurfrance.fr
#  - Ski : n-py.com (tableau du 15/12), skipass.com (La Clusaz ouverte, bulletin 15/12), tourisme-haute-savoie.com (11/12), lignesdazur.com (Auron, Isola)
#  - Horaires d'hiver des lieux = pages du guide (relevés de novembre et décembre 2026)
import re,sys,json,glob; sys.path.insert(0,'/tmp/g')
import retitle
FR='/home/claude/clicandsite-guide'; EN=FR+'-en'; N='\xa0'
def typo(s):
    s=retitle.fr_typo(s); return s.replace('« ','«'+N).replace(' »',N+'»').replace(' €',N+'€')
def rd(r,p): return open(f'{r}/{p}/index.html').read()
def wr(r,p,s): open(f'{r}/{p}/index.html','w').write(s)
def rx(a): return re.sub(r'(\\ |\\?\xa0| )','[ \xa0 ]',re.escape(a))
def rep(r,p,a,b,n=1):
    s=rd(r,p); s,k=re.subn(rx(a),lambda m:b,s); assert (k==n if n else k>0),(p,k,a[:70]); wr(r,p,s)
def faq(r,p,q,a,lang):
    """remplace la réponse (visible + JSON-LD)"""
    s=rd(r,p); a=typo(a) if lang=='fr' else a
    s,k=re.subn(r'(<summary>'+rx(q)+r'</summary><p>).*?(</p>)',lambda m:m[1]+a+m[2],s); assert k==1,(p,q,k)
    nz=lambda x:re.sub('[\xa0\u202f]',' ',x)
    def fn(n):
        h=[e for e in n['mainEntity'] if nz(e['name'])==nz(q)]; assert len(h)==1,(p,q,'json'); h[0]['acceptedAnswer']['text']=a
    s=ld(s,fn)
    wr(r,p,s)
def ld(s,fn):
    """applique fn(objet FAQPage) au bloc JSON-LD, quel que soit son format"""
    for m in re.finditer(r'(<script type="application/ld\+json">)(.*?)(</script>)',s,re.S):
        try: d=json.loads(m[2])
        except Exception: continue
        nodes=d if isinstance(d,list) else d.get('@graph',[d])
        for n in nodes:
            if n.get('@type')=='FAQPage': fn(n); return s[:m.start(2)]+json.dumps(d,ensure_ascii=False)+s[m.end(2):]
    raise SystemExit('pas de FAQPage')
def add(r,p,q,a,lang):
    if lang=='fr': q,a=typo(q),typo(a)
    s=rd(r,p); assert q not in s,(p,q)
    i=s.index('<div class="faq">'); i=s.index('</details>',i)+10
    s=s[:i]+f'<details><summary>{q}</summary><p>{a}</p></details>'+s[i:]
    s=ld(s,lambda n:n['mainEntity'].insert(1,{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}})); wr(r,p,s)
def before(r,p,anchor,html): rep(r,p,anchor,html+anchor)
def tbl(head,rows): return '<div class="tbl"><table><thead><tr>'+''.join(f'<th>{h}</th>' for h in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in x)+'</tr>' for x in rows)+'</tbody></table></div>'
def ag(rows): return ''.join(f'<li class="ag"><span class="ag__d">{d}</span><div class="ag__b"><strong>{t}</strong><p>{x}</p></div></li>' for d,t,x in rows)

# ---------- 1. Côte d'Azur en hiver
P='idees/cote-d-azur-en-hiver'; c='../../cote-d-azur/'
s=rd(FR,P); i=s.index('<h2>L’agenda à retenir</h2>'); j=s.index('</ol>',i)+5
s=s[:i]+typo('<h2>L’agenda à retenir</h2>\n  <ol class="agenda">'+ag([
('26 nov.-3 janv.',f'<a href="{c}noel-cote-d-azur/">Marchés de Noël de Nice, Cannes et Monaco</a>','Villages de Noël au jardin Albert-Ier, sur les allées de la Liberté et sur le port Hercule.'),
('6 janv.-2 févr.','Soldes d’hiver','Dates nationales, valables à Nice, Cannes et Antibes.'),
('10 janv.','Prom’Classic à Nice','Course de 10 km sur la promenade des Anglais, un dimanche : prévoyez le tram plutôt que la voiture.'),
('21-24 janv.',f'<a href="{c}rallye-monte-carlo/">Rallye Monte-Carlo</a>','Arrivée sur le port Hercule le dimanche 24 ; le Rallye Historique suit du 27 janvier au 3 février.'),
('22-31 janv.',f'<a href="{c}monaco/">Festival international du cirque de Monte-Carlo</a>','La 49e édition sous le chapiteau de Fontvieille ; réservation indispensable.'),
('30-31 janv.','Mimosalia à Bormes-les-Mimosas','Le rendez-vous des plantes et du mimosa à La Favière, entrée gratuite.'),
('7 févr.',f'<a href="{c}route-du-mimosa/">Corso du mimosa de Sainte-Maxime</a>','Dimanche à 14 h 30, gratuit debout.'),
('9-28 févr.',f'<a href="{c}carnaval-de-nice/">Carnaval de Nice « Vive l’Amour »</a>','Corsos illuminés le soir, batailles de fleurs l’après-midi ; les places debout sont gratuites sur réservation.'),
('10-14 févr.',f'<a href="{c}route-du-mimosa/">Fête du Mimosa à Mandelieu-La Napoule</a>','Parade de nuit le samedi 13 à 18 h 30, grand corso le dimanche 14 à 14 h 30.'),
('13-28 févr.',f'<a href="{c}fete-du-citron-menton/">Fête du Citron à Menton</a>','Sculptures d’agrumes dans les jardins Biovès et corsos les dimanches 14, 21 et 28 février.'),
('20-21 févr.',f'<a href="{c}route-du-mimosa/">Corso fleuri de Bormes-les-Mimosas</a>','Marché du mimosa le samedi, chars fleuris le dimanche (5 €).'),
('26-28 févr.',f'<a href="{c}cannes/">Festival international des jeux à Cannes</a>','Au palais des Festivals ; vérifiez les conditions d’entrée avant de venir.'),
])+'</ol>\n  <h2>Quel temps fait-il de décembre à mars ?</h2><p>L’après-midi, il fait en moyenne 12 à 13 °C à Nice de décembre à février, et près de 15 °C en mars. Les matins descendent à 5 ou 6 °C. Il pleut surtout par épisodes : environ six jours par mois en décembre, cinq en janvier et en février (moyennes de la station Météo-France de Nice-Rimiez). On déjeune donc souvent dehors au soleil, mais il faut un vrai manteau dès que le soleil se couche. S’il pleut, voyez nos idées à <a href="../que-faire-a-nice-quand-il-pleut/">Nice</a>, à <a href="../que-faire-a-cannes-quand-il-pleut/">Cannes</a> et à <a href="../que-faire-a-monaco-quand-il-pleut/">Monaco</a>.</p>\n  <h2>Ce qui est ouvert en hiver, et ce qui ferme</h2><p>La plupart des musées restent ouverts, avec des horaires plus courts. Les jours de fermeture hebdomadaire comptent plus que la saison.</p>'
+tbl(['Lieu','En hiver','À savoir'],[
[f'<a href="{c}musee-oceanographique/">Musée océanographique</a>, Monaco','<strong>10 h-18 h</strong>','Tous les jours, fermé le 25 décembre'],
[f'<a href="{c}eze/">Jardin exotique d’Èze</a>','<strong>9 h-16 h 30</strong>','Tous les jours, 10 €'],
[f'<a href="{c}villa-ephrussi-de-rothschild/">Villa Ephrussi</a>','<strong>10 h-16 h 30</strong>','Jusqu’au 31 janvier ; 18 h le week-end, pendant les vacances et dès le 1er février'],
[f'<a href="{c}saint-paul-de-vence/">Fondation Maeght</a>','<strong>10 h-18 h</strong>','Tous les jours, 18 €'],
[f'<a href="{c}musee-matisse/">Musée Matisse</a>, Nice','<strong>10 h-17 h</strong>','Fermé le mardi, 12 €'],
[f'<a href="{c}musee-chagall/">Musée Chagall</a>, Nice','<strong>10 h-13 h, 14 h 30-17 h</strong>','Fermé le mardi'],
[f'<a href="{c}musee-picasso-antibes/">Musée Picasso</a>, Antibes','<strong>10 h-13 h, 14 h-18 h</strong>','Fermé le lundi, 12 €'],
[f'<a href="{c}iles-de-lerins/">Île Sainte-Marguerite</a>','Bateaux toute l’année','Derniers retours vers Cannes à 17 h'],
[f'<a href="{c}palais-princier/">Grands Appartements</a>, Monaco','Fermés','D’avril à octobre seulement ; la relève de la garde a lieu tous les jours à 11 h 55'],
[f'<a href="{c}mandelieu-la-napoule/">Château de la Napoule</a>','Fermé','Rouvre pendant la Fête du Mimosa, puis en avril'],
])+'<p class="maj">Horaires relevés en novembre et décembre 2026 ; vérifiez avant de partir, surtout les 25 décembre et 1er janvier (voir <a href="../cote-d-azur-25-decembre-1er-janvier/">ce qui est ouvert ces jours-là</a>).</p>')+s[j:]
wr(FR,P,s)
rep(FR,P,'les stations des Alpes-Maritimes, ouvrent début décembre : une journée de ski depuis Nice ou Cannes.',typo('les stations des Alpes-Maritimes, sont ouvertes depuis le 5 décembre. Sans voiture, les bus 100% Neige partent tous les jours de Nice Vauban : 10 € l’aller, 14 € l’aller-retour, à réserver en ligne au plus tard la veille à midi.'))
add(FR,P,'Comment aller skier depuis Nice sans voiture ?','Avec les bus 100% Neige de Lignes d’Azur, tous les jours entre Nice Vauban et Auron ou Isola 2000 : 10 € l’aller simple, 14 € l’aller-retour, skis compris. La réservation en ligne est obligatoire, au plus tard la veille à midi (relevé en décembre 2026).','fr')
add(FR,P,'Que faire sur la Côte d’Azur en janvier ?','Le Rallye Monte-Carlo du 21 au 24 janvier 2027, le festival du cirque de Monte-Carlo du 22 au 31, les soldes dès le 6 janvier, les musées de Nice et d’Antibes sans la foule, et le ski à Auron ou Isola 2000.','fr')
faq(FR,P,'Fait-il beau sur la Côte d’Azur en hiver ?','Les après-midi sont doux : 12 à 13 °C en moyenne à Nice de décembre à février, pour 5 à 6 °C le matin. Il pleut environ cinq à six jours par mois. Prévoyez un manteau pour le soir.','fr')
retitle.apply(FR,P,'Côte d’Azur en hiver 2027 : que faire, fêtes et météo','Côte d’Azur en hiver : dates des fêtes de janvier et février 2027, températures, musées ouverts et leurs horaires, ski en bus depuis Nice dès 10 €.','fr')

P='ideas/french-riviera-in-winter'; c='../../french-riviera/'
s=rd(EN,P); i=s.index('<h2>Dates for your diary</h2>'); j=s.index('</ol>',i)+5
s=s[:i]+'<h2>Dates for your diary</h2>\n  <ol class="agenda">'+ag([
('26 Nov-3 Jan',f'<a href="{c}christmas-french-riviera/">Christmas markets in Nice, Cannes and Monaco</a>','Christmas villages in the Jardin Albert-Ier, on the Allées de la Liberté and at Port Hercule.'),
('6 Jan-2 Feb','Winter sales','The national dates, which apply in Nice, Cannes and Antibes.'),
('10 Jan','Prom’Classic in Nice','A 10 km race along the Promenade des Anglais on a Sunday: take the tram rather than the car.'),
('21-24 Jan',f'<a href="{c}monte-carlo-rally/">Monte-Carlo Rally</a>','Finish at Port Hercule on Sunday 24; the Historic Rally follows from 27 January to 3 February.'),
('22-31 Jan',f'<a href="{c}monaco/">Monte-Carlo International Circus Festival</a>','The 49th edition under the Fontvieille big top; booking essential.'),
('30-31 Jan','Mimosalia in Bormes-les-Mimosas','A plant and mimosa weekend at La Favière, free entry.'),
('7 Feb',f'<a href="{c}mimosa-route/">Sainte-Maxime mimosa parade</a>','Sunday at 2.30pm, free if you stand.'),
('9-28 Feb',f'<a href="{c}nice-carnival/">Nice Carnival “Long Live Love”</a>','Illuminated parades in the evening, flower battles in the afternoon; standing places are free but must be booked.'),
('10-14 Feb',f'<a href="{c}mimosa-route/">Mimosa Festival in Mandelieu-La Napoule</a>','Night parade on Saturday 13 at 6.30pm, main flower parade on Sunday 14 at 2.30pm.'),
('13-28 Feb',f'<a href="{c}lemon-festival-menton/">Menton Lemon Festival</a>','Citrus sculptures in the Biovès gardens and parades on Sundays 14, 21 and 28 February.'),
('20-21 Feb',f'<a href="{c}mimosa-route/">Bormes-les-Mimosas flower parade</a>','Mimosa market on Saturday, flower floats on Sunday (€5).'),
('26-28 Feb',f'<a href="{c}cannes/">International Games Festival in Cannes</a>','At the Palais des Festivals; check the entry conditions before you come.'),
])+'</ol>\n  <h2>What is the weather like from December to March?</h2><p>Afternoons in Nice average 12 to 13°C from December to February, and close to 15°C in March. Mornings drop to 5 or 6°C. Rain comes in spells: about six days a month in December, five in January and February (averages from the Météo-France station at Nice-Rimiez). You can often have lunch outside in the sun, but you need a proper coat once it sets. If it rains, see our ideas for <a href="../nice-rainy-day/">Nice</a>, <a href="../cannes-rainy-day/">Cannes</a> and <a href="../monaco-rainy-day/">Monaco</a>.</p>\n  <h2>What is open in winter, and what closes</h2><p>Most museums stay open with shorter hours. The weekly closing day matters more than the season.</p>'+tbl(['Place','In winter','Good to know'],[
[f'<a href="{c}musee-oceanographique/">Oceanographic Museum</a>, Monaco','<strong>10am-6pm</strong>','Every day, closed on 25 December'],
[f'<a href="{c}eze/">Èze exotic garden</a>','<strong>9am-4.30pm</strong>','Every day, €10'],
[f'<a href="{c}villa-ephrussi-de-rothschild/">Villa Ephrussi</a>','<strong>10am-4.30pm</strong>','Until 31 January; 6pm at weekends, in school holidays and from 1 February'],
[f'<a href="{c}saint-paul-de-vence/">Fondation Maeght</a>','<strong>10am-6pm</strong>','Every day, €18'],
[f'<a href="{c}musee-matisse/">Musée Matisse</a>, Nice','<strong>10am-5pm</strong>','Closed on Tuesdays, €12'],
[f'<a href="{c}musee-chagall/">Musée Chagall</a>, Nice','<strong>10am-1pm, 2.30-5pm</strong>','Closed on Tuesdays'],
[f'<a href="{c}musee-picasso-antibes/">Musée Picasso</a>, Antibes','<strong>10am-1pm, 2-6pm</strong>','Closed on Mondays, €12'],
[f'<a href="{c}lerins-islands/">Île Sainte-Marguerite</a>','Boats all year','Last boats back to Cannes at 5pm'],
[f'<a href="{c}palais-princier/">State Apartments</a>, Monaco','Closed','Open April to October only; the changing of the guard is every day at 11.55am'],
[f'<a href="{c}mandelieu-la-napoule/">Château de la Napoule</a>','Closed','Reopens for the Mimosa Festival, then in April'],
])+'<p class="maj">Opening hours checked in November and December 2026; check before you go, especially on 25 December and 1 January (see <a href="../french-riviera-christmas-day-new-years-day/">what is open on those days</a>).</p>'+s[j:]
wr(EN,P,s)
rep(EN,P,'the Alpes-Maritimes resorts, open in early December: a ski day out from Nice or Cannes.','the Alpes-Maritimes resorts, have been open since 5 December. Without a car, the 100% Neige buses leave Nice Vauban every day: €10 one way, €14 return, booked online by noon the day before.')
add(EN,P,'How do you go skiing from Nice without a car?','Take the Lignes d’Azur 100% Neige buses, every day between Nice Vauban and Auron or Isola 2000: €10 one way, €14 return, skis included. You must book online by noon the day before (checked in December 2026).','en')
add(EN,P,'What is there to do on the French Riviera in January?','The Monte-Carlo Rally from 21 to 24 January 2027, the Monte-Carlo circus festival from 22 to 31 January, the sales from 6 January, the museums of Nice and Antibes without the crowds, and skiing at Auron or Isola 2000.','en')
faq(EN,P,'Is the weather good on the French Riviera in winter?','Afternoons are mild: 12 to 13°C on average in Nice from December to February, and 5 to 6°C in the morning. It rains about five or six days a month. Bring a coat for the evening.','en')
retitle.apply(EN,P,'French Riviera in Winter 2027: Events, Weather, Hours','The French Riviera in winter: January and February 2027 festival dates, average temperatures, museum hours, and the €10 ski bus from Nice.','en')

# ---------- 2. Route du Mimosa
P='cote-d-azur/route-du-mimosa'
rep(FR,P,'défilé des chars le dimanche (entrée payante, billets sur place).</p>',typo('défilé des chars le dimanche (5 €, billets sur place). Trois semaines plus tôt, Mimosalia réunit les amateurs de plantes à La Favière, les 30 et 31 janvier (gratuit).</p>'))
rep(FR,P,'Au programme : défilés, animations, distributions de mimosa et feu d’artifice. Le temps fort est le grand corso fleuri du dimanche après-midi, avec des chars couverts de mimosa, entre les plages, le port et le château de La Napoule. La fête existe depuis 1931.</p>',typo('Douze chars défilent deux fois : de nuit le samedi, puis en plein jour le dimanche, entre les plages, le port et le château de La Napoule. La fête existe depuis 1931.</p>'+tbl(['Jour','Programme'],[
['<strong>Mercredi 10</strong>','Distribution de mimosa à 9 h, carnaval des enfants à 15 h place de France, élection de Miss Mandelieu à 20 h (5 €)'],
['<strong>Jeudi 11</strong>','Distribution de mimosa à 9 h au marché de La Napoule, concert inaugural à 19 h (10 €)'],
['<strong>Vendredi 12</strong>','Grand banquet dès 18 h avenue Henry-Clews, feu d’artifice à 20 h'],
['<strong>Samedi 13</strong>','Distribution de mimosa à 9 h au marché de Capitou, village de la fête dès midi place de France, <strong>parade de nuit à 18 h 30</strong>'],
['<strong>Dimanche 14</strong>','Animations de rue dès 11 h, <strong>grand corso et bataille de fleurs à 14 h 30</strong> avenue Henry-Clews'],
])+'<ul><li><strong>Prix du grand corso</strong> : 19 €, ou 16 € de 3 à 17 ans. La réservation est obligatoire, au 04 93 93 64 64 ou auprès de l’office de tourisme.</li><li><strong>Navettes</strong> : gratuites, toutes les 10 minutes environ, sur trois lignes (jaune, verte et bleue), dans la limite des places.</li><li><strong>En train</strong> : la gare de Mandelieu-la-Napoule, sur la ligne Cannes – Saint-Raphaël, est à deux pas du château.</li></ul><p class="maj">Programme relevé le 16 décembre 2026 sur le site de la Route du Mimosa ; certains lieux et le concert du samedi restent à confirmer.</p>'))
faq(FR,P,'Quand a lieu la Fête du Mimosa 2027 à Mandelieu ?','Du mercredi 10 au dimanche 14 février 2027. La parade de nuit part le samedi 13 à 18 h 30 et le grand corso fleuri le dimanche 14 à 14 h 30.','fr')
add(FR,P,'Combien coûte le corso de la Fête du Mimosa à Mandelieu ?','Le grand corso du dimanche 14 février 2027 coûte 19 €, et 16 € de 3 à 17 ans. La réservation est obligatoire. Les distributions de mimosa du matin se font sur les marchés, à 9 h.','fr')
faq(FR,P,'Quand a lieu la fête du mimosa de Bormes en 2027 ?','Le corso fleuri de Bormes-les-Mimosas a lieu les 20 et 21 février 2027 : marché du mimosa le samedi (gratuit), défilé des chars fleuris le dimanche (5 €). Mimosalia se tient avant, les 30 et 31 janvier, à La Favière (gratuit). Dates relevées en décembre 2026 auprès de l’office de tourisme.','fr')
P='french-riviera/mimosa-route'
rep(EN,P,'float parade on Sunday (paid entry, tickets sold on site).</p></div>','float parade on Sunday (€5, tickets sold on site). Three weeks earlier, the Mimosalia plant weekend takes place at La Favière on 30 and 31 January (free).</p></div>')
rep(EN,P,'The programme includes parades, street entertainment, mimosa giveaways and fireworks. The highlight is the big flower parade on Sunday afternoon, with floats covered in mimosa, between the beaches, the port and the Château de La Napoule. The festival dates back to 1931.</p>','Twelve floats parade twice: by night on Saturday, then in daylight on Sunday, between the beaches, the port and the Château de La Napoule. The festival dates back to 1931.</p>'+tbl(['Day','Programme'],[
['<strong>Wednesday 10</strong>','Mimosa giveaway at 9am, children’s carnival at 3pm on Place de France, Miss Mandelieu at 8pm (€5)'],
['<strong>Thursday 11</strong>','Mimosa giveaway at 9am at La Napoule market, opening concert at 7pm (€10)'],
['<strong>Friday 12</strong>','Banquet from 6pm on Avenue Henry-Clews, fireworks at 8pm'],
['<strong>Saturday 13</strong>','Mimosa giveaway at 9am at Capitou market, festival village from noon on Place de France, <strong>night parade at 6.30pm</strong>'],
['<strong>Sunday 14</strong>','Street entertainment from 11am, <strong>main parade and flower battle at 2.30pm</strong> on Avenue Henry-Clews'],
])+'<ul><li><strong>Main parade tickets</strong>: €19, or €16 for ages 3 to 17. Booking is compulsory, on +33 4 93 93 64 64 or through the tourist office.</li><li><strong>Shuttles</strong>: free, about every 10 minutes, on three lines (yellow, green and blue), while seats last.</li><li><strong>By train</strong>: Mandelieu-la-Napoule station, on the Cannes – Saint-Raphaël line, is a short walk from the château.</li></ul><p class="maj">Programme checked on 16 December 2026 on the Mimosa Route website; some venues and the Saturday concert are still to be confirmed.</p>')
faq(EN,P,'When is the 2027 Mimosa Festival in Mandelieu?','From Wednesday 10 to Sunday 14 February 2027. The night parade starts on Saturday 13 at 6.30pm and the main flower parade on Sunday 14 at 2.30pm.','en')
add(EN,P,'How much is the Mandelieu mimosa parade?','The main parade on Sunday 14 February 2027 costs €19, or €16 for ages 3 to 17, and booking is compulsory. The morning mimosa giveaways take place at the markets, at 9am.','en')
faq(EN,P,'When is the Bormes-les-Mimosas mimosa festival in 2027?','The Bormes-les-Mimosas flower parade weekend is 20-21 February 2027: mimosa market on Saturday (free), float parade on Sunday (€5). Mimosalia comes first, on 30 and 31 January, at La Favière (free). Dates checked in December 2026 with the tourist office.','en')

# Mandelieu
P='cote-d-azur/mandelieu-la-napoule'
rep(FR,P,'<p>Chaque mois de février, la ville célèbre le mimosa avec corsos fleuris et animations.</p>',typo('<p>En 2027, elle a lieu du 10 au 14 février : parade de nuit le samedi 13 à 18 h 30, grand corso le dimanche 14 à 14 h 30 (19 €, réservation obligatoire).</p>'))
faq(FR,P,'Quand a lieu la fête du Mimosa à Mandelieu ?','Du mercredi 10 au dimanche 14 février 2027, avec la parade de nuit le samedi à 18 h 30 et le grand corso fleuri le dimanche à 14 h 30 (19 €, 16 € de 3 à 17 ans).','fr')
P='french-riviera/mandelieu-la-napoule'
rep(EN,P,'<p>Every February the town celebrates the mimosa with flower parades and events.</p>','<p>In 2027 it runs from 10 to 14 February: night parade on Saturday 13 at 6.30pm, main flower parade on Sunday 14 at 2.30pm (€19, booking compulsory).</p>')
faq(EN,P,'When is the Mimosa Festival in Mandelieu?','From Wednesday 10 to Sunday 14 February 2027, with the night parade on Saturday at 6.30pm and the main flower parade on Sunday at 2.30pm (€19, or €16 for ages 3 to 17).','en')

# ---------- 3. Vacances de février
P='idees/vacances-de-fevrier-2027'; c='../../cote-d-azur/'
s=rd(FR,P); i=s.index('<h2>La semaine la plus chargée</h2>'); j=s.index('<h2>Où partir au ski</h2>')
s=s[:i]+typo('<h2>Semaine par semaine : qui est en vacances, et quoi faire</h2><p>Les zones C et A se croisent du 13 au 21 février, puis les zones A et B du 20 au 28. Le week-end des 20 et 21 février, les trois zones sont en congé en même temps.</p>'+tbl(['Semaine','Vacances et ski','Sur la Côte d’Azur'],[
['<strong>6-13 février</strong>','Zone C. Plutôt calme.',f'<a href="{c}route-du-mimosa/">Corso de Sainte-Maxime</a> le 7, début du Carnaval de Nice le 9, Fête du Mimosa dès le 10'],
['<strong>13-20 février</strong>','Zones C et A. La plus chargée et la plus chère.',f'Corsos de <a href="{c}carnaval-de-nice/">Nice</a> les 13, 16 et 20, <a href="{c}fete-du-citron-menton/">corsos de Menton</a> le 14 et le 18'],
['<strong>20-27 février</strong>','Zones A et B (la C finit le 21). Encore très fréquentée.','Corso fleuri de Bormes les 20 et 21, corsos de Menton le 21 et le 25, batailles de fleurs à Nice les 24 et 27'],
['<strong>27 février-6 mars</strong>','Zone B. Plus calme, journées plus longues.','Dernier corso de Menton le dimanche 28'],
])+'<p>Si vous avez le choix, visez donc la première semaine de la zone C ou la dernière de la zone B. Autre solution : arriver un dimanche plutôt qu’un samedi, pour éviter les bouchons vers les Alpes.</p>\n')+s[j:]
wr(FR,P,s)
rep(FR,P,'<p>La Corse suit le calendrier de la zone A.</p>','<p>La Corse suit le calendrier de la zone A : du 13 février au 1er mars 2027.</p>'.replace(' :',N+':'))
rep(FR,P,'sont souvent moins chargées que les grandes stations de Savoie.</p>',typo('sont souvent moins chargées que les grandes stations de Savoie. Pour choisir selon l’altitude et l’ambiance, voyez nos guides de <a href="../../alpes/">toutes les stations des Alpes</a> et des <a href="../../pyrenees/">Pyrénées</a>.</p><h3>Skier à la journée depuis Nice</h3><p>Auron et Isola 2000 sont à environ 1 h 30 de Nice. Les bus 100% Neige y montent tous les jours depuis Nice Vauban : 10 € l’aller, 14 € l’aller-retour. La réservation en ligne est obligatoire, au plus tard la veille à midi ; pendant les vacances, n’attendez pas le dernier jour. On peut ainsi loger sur la Côte, voir un corso un jour et skier le lendemain.</p>'))
rep(FR,P,'peut tout voir.</p>',typo('peut tout voir. Le grand corso de Mandelieu (dimanche 14 à 14 h 30, 19 €) et celui de Menton tombent le même après-midi : choisissez l’un, et gardez Menton pour le 21 ou le 28.</p>'))
add(FR,P,'Peut-on skier près de Nice pendant les vacances de février ?','Oui, à Auron et Isola 2000, à environ 1 h 30 de route. Des bus 100% Neige partent tous les jours de Nice Vauban : 14 € l’aller-retour, à réserver en ligne au plus tard la veille à midi.','fr')
add(FR,P,'Quelles sont les vacances de février 2027 en Corse ?','Du samedi 13 février au lundi 1er mars 2027, comme la zone A.','fr')
faq(FR,P,'Quelle est la semaine la plus chargée au ski en février 2027 ?','Du 13 au 20 février 2027, quand les zones C et A sont en vacances en même temps. Le week-end des 20 et 21 février, les trois zones sont en congé.','fr')
retitle.apply(FR,P,'Vacances de février 2027 : dates par zone, où partir','Vacances de février 2027 : zone C le 6, zone A et Corse le 13, zone B le 20. Semaines calmes ou chargées, ski depuis Nice en bus, fêtes de la Côte d’Azur.','fr')
P='ideas/february-school-holidays-2027'; c='../../french-riviera/'
s=rd(EN,P); i=s.index('<h2>The busiest week</h2>'); j=s.index('<h2>Where to go skiing</h2>')
s=s[:i]+'<h2>Week by week: who is on holiday, and what to do</h2><p>Zones C and A overlap from 13 to 21 February, then zones A and B from 20 to 28 February. On the weekend of 20 and 21 February, all three zones are off at once.</p>'+tbl(['Week','Holidays and skiing','On the French Riviera'],[
['<strong>6-13 February</strong>','Zone C. Fairly quiet.',f'<a href="{c}mimosa-route/">Sainte-Maxime parade</a> on the 7th, Nice Carnival from the 9th, Mimosa Festival from the 10th'],
['<strong>13-20 February</strong>','Zones C and A. The busiest and most expensive.',f'<a href="{c}nice-carnival/">Nice</a> parades on the 13th, 16th and 20th, <a href="{c}lemon-festival-menton/">Menton parades</a> on the 14th and 18th'],
['<strong>20-27 February</strong>','Zones A and B (C ends on the 21st). Still very busy.','Bormes flower parade on the 20th and 21st, Menton parades on the 21st and 25th, Nice flower battles on the 24th and 27th'],
['<strong>27 February-6 March</strong>','Zone B. Quieter, with longer days.','Last Menton parade on Sunday 28'],
])+'<p>If you can choose, go for the first week of zone C or the last week of zone B. Another option is to arrive on a Sunday rather than a Saturday, to avoid the traffic jams towards the Alps.</p>\n'+s[j:]
wr(EN,P,s)
rep(EN,P,'<p>Corsica follows the zone A calendar.</p>','<p>Corsica follows the zone A calendar: 13 February to 1 March 2027.</p>')
rep(EN,P,'are often less crowded than the big Savoie resorts.</p>','are often less crowded than the big Savoie resorts. To choose by altitude and atmosphere, see our guides to <a href="../../french-alps/">all the resorts in the Alps</a> and the <a href="../../pyrenees/">Pyrenees</a>.</p><h3>Day skiing from Nice</h3><p>Auron and Isola 2000 are about 90 minutes from Nice. The 100% Neige buses go up every day from Nice Vauban: €10 one way, €14 return. Online booking is compulsory, by noon the day before at the latest; in the holidays, do not leave it to the last day. You can stay on the coast, watch a parade one day and ski the next.</p>')
rep(EN,P,'can see them all.</p>','can see them all. The main Mandelieu parade (Sunday 14 at 2.30pm, €19) and the Menton one fall on the same afternoon: pick one, and keep Menton for the 21st or the 28th.</p>')
add(EN,P,'Can you ski near Nice in the February holidays?','Yes, at Auron and Isola 2000, about 90 minutes by road. The 100% Neige buses leave Nice Vauban every day: €14 return, booked online by noon the day before.','en')
add(EN,P,'When are the February 2027 holidays in Corsica?','From Saturday 13 February to Monday 1 March 2027, like zone A.','en')
faq(EN,P,'Which is the busiest ski week in February 2027?','13 to 20 February 2027, when zones C and A are on holiday at the same time. On the weekend of 20 and 21 February, all three zones are off.','en')
retitle.apply(EN,P,'France February Holidays 2027: Dates and Quiet Weeks','French February holidays 2027: zone C from the 6th, zone A from the 13th, zone B from the 20th. Busy and quiet weeks, ski buses from Nice, Riviera festivals.','en')

# ---------- 4. Ski : cartes et pages au passé
D={'Isola 2000 ouvre le 5 décembre 2026.':'Isola 2000 est ouverte depuis le 5 décembre 2026.','Auron ouvre le 5 décembre 2026 et fête ses 90 ans.':'Auron est ouverte depuis le 5 décembre 2026 et fête ses 90 ans.',
'Les Menuires ouvre le 5 décembre 2026.':'Station ouverte depuis le 5 décembre 2026.','Les Arcs ouvre le 12 décembre 2026.':'Station ouverte depuis le 12 décembre 2026.','La Plagne ouvre le 12 décembre 2026.':'La Plagne est ouverte depuis le 12 décembre 2026.',
'Avoriaz ouvre le 11 décembre 2026.':'Avoriaz est ouverte depuis le 11 décembre 2026.','La Clusaz ouvre le 12 décembre 2026.':'La Clusaz est ouverte depuis le 12 décembre 2026.','Montgenèvre ouvre dès le 28 novembre 2026.':'Montgenèvre est ouverte depuis le 28 novembre 2026.',
'SuperDévoluy ouvre le 12 décembre 2026.':'Saison annoncée du 12 décembre 2026 au 11 avril 2027.','Saint-Lary a reporté son ouverture, faute de neige.':'Saint-Lary ouvre peu à peu depuis le 13 décembre 2026, sur quelques pistes.'}
E_={'Isola 2000 opens on 5 December 2026.':'Isola 2000 has been open since 5 December 2026.','Auron opens on 5 December 2026 and turns 90.':'Auron has been open since 5 December 2026 and turns 90.',
'Les Menuires opens on 5 December 2026.':'Open since 5 December 2026.','Les Arcs opens on 12 December 2026.':'Open since 12 December 2026.','La Plagne opens on 12 December 2026.':'La Plagne has been open since 12 December 2026.',
'Avoriaz opens on 11 December 2026.':'Avoriaz has been open since 11 December 2026.','La Clusaz opens on 12 December 2026.':'La Clusaz has been open since 12 December 2026.','Montgenèvre opens on 28 November 2026.':'Montgenèvre has been open since 28 November 2026.',
'SuperDévoluy opens on 12 December 2026.':'Season announced from 12 December 2026 to 11 April 2027.','Saint-Lary has postponed its opening for lack of snow.':'Saint-Lary has been opening gradually since 13 December 2026, on a few runs.'}
for r,d in ((FR,D),(EN,E_)):
    t=0
    for f in glob.glob(r+'/**/index.html',recursive=True):
        s=o=open(f).read()
        def card(m):
            global t
            x=m[0]
            for a,b in d.items(): x,k=re.subn(r'(?<=[ \xa0>])'+rx(a),b,x); t+=k
            return x
        s=re.sub(r'<p class="card__txt">.*?</p>',card,s)
        if s!=o: open(f,'w').write(s)
    print('cartes',r[-5:],t)
A='alpes/auron'
rep(FR,A,'le domaine skiable ouvrira le 5 décembre 2026, sous réserve d’enneigement, jusqu’à la mi-avril 2027.','le domaine skiable est ouvert depuis le 5 décembre 2026, jusqu’à la mi-avril 2027.')
rep(FR,A,': prévue le 5 décembre 2026, sous réserve d’enneigement, sur 135 km de pistes.',N+': depuis le 5 décembre 2026, sur un domaine de 135 km de pistes ; le nombre de pistes ouvertes dépend de la neige.'.replace(' ;',N+';'))
faq(FR,A,'Quand ouvre Auron en 2026 ?','Auron est ouverte depuis le 5 décembre 2026, jusqu’à la mi-avril 2027. Le nombre de pistes ouvertes dépend de l’enneigement.','fr')
faq(FR,A,'Peut-on aller à Auron en bus depuis Nice ?','Oui. Le bus 100% Neige relie tous les jours Nice Vauban à Auron, du 5 décembre 2026 au 11 avril 2027 : 10 € l’aller, 14 € l’aller-retour, réservation en ligne obligatoire au plus tard la veille à midi. La ligne régulière 91 monte aussi à la station.','fr')
rep(FR,A,'En saison, un bus relie Nice à Auron.',typo('En saison, le bus 100% Neige part tous les jours de Nice Vauban (14 € l’aller-retour, à réserver la veille avant midi).'))
retitle.apply(FR,A,'Auron 2026-2027 : station ouverte, forfait, bus de Nice','Auron est ouverte depuis le 5 décembre 2026, jusqu’à mi-avril 2027. Forfait 44 € la journée, 135 km de pistes, bus depuis Nice à 14 € l’aller-retour.','fr')
I='alpes/isola-2000'
rep(FR,I,'l’office de tourisme annonce l’ouverture du domaine le samedi 5 décembre 2026 (fête d’ouverture gratuite avec DJ les 5 et 6 décembre), jusqu’au 19 avril 2027, sous réserve d’enneigement.','le domaine est ouvert depuis le samedi 5 décembre 2026, jusqu’au 19 avril 2027 ; le nombre de pistes ouvertes dépend de l’enneigement.'.replace(' ;',N+';'))
faq(FR,I,'Quand ouvre Isola 2000 en 2026 ?','Isola 2000 est ouverte depuis le samedi 5 décembre 2026, jusqu’au 19 avril 2027, selon l’enneigement.','fr')
faq(FR,I,'Peut-on aller à Isola 2000 en bus depuis Nice ?','Oui. Le bus 100% Neige relie tous les jours Nice Vauban à Isola 2000, du 5 décembre 2026 au 18 avril 2027 : 10 € l’aller, 14 € l’aller-retour, réservation en ligne obligatoire au plus tard la veille à midi. La ligne régulière 92 monte aussi à la station.','fr')
rep(FR,I,'Des bus réguliers relient Nice aux stations en saison.',typo('Le bus 100% Neige part tous les jours de Nice Vauban (14 € l’aller-retour, à réserver la veille avant midi).'))
retitle.apply(FR,I,'Isola 2000 : station ouverte, forfait, bus depuis Nice','Isola 2000 est ouverte depuis le 5 décembre 2026, jusqu’au 19 avril 2027. Forfait 44 € la journée, bus depuis Nice à 14 € l’aller-retour, accès.','fr')
A='french-alps/auron'
rep(EN,A,'the ski area will open on 5 December 2026, depending on snow, until mid-April 2027','the ski area has been open since 5 December 2026, until mid-April 2027')
rep(EN,A,': planned for 5 December 2026, snow permitting, across 135 km of runs',': since 5 December 2026, on a ski area with 135 km of runs; the number of open runs depends on snow')
s=rd(EN,A); print([q for q in re.findall(r'<summary>(.*?)</summary>',s)],[q for q in re.findall(r'<summary>(.*?)</summary>',rd(EN,'french-alps/isola-2000'))]); print(re.findall(r'[^<>.]*\bbus[^<>.]*\.',s),re.findall(r'[^<>.]*\bbus[^<>.]*\.',rd(EN,'french-alps/isola-2000')))
