import re,sys; sys.path.insert(0,'/tmp/g'); import retitle as R
FR='/home/claude/clicandsite-guide'; EN='/home/claude/clicandsite-guide-en'
fr=FR+'/idees/stations-de-ski-ouvertes/index.html'; en=EN+'/ideas/ski-resort-opening-dates/index.html'
secfr=('<h2 id="deja-ouvertes">Déjà ouvertes au 30 novembre 2026</h2><ul>'
 '<li><a href="../../alpes/val-thorens/"><strong>Val Thorens</strong></a> et <a href="../../alpes/tignes/"><strong>Tignes</strong></a> : ouvertes en continu depuis le 21 novembre, jusqu’au 2 mai 2027.</li>'
 '<li><strong>Val d’Isère</strong>, <strong>Les 2 Alpes</strong>, <a href="../../alpes/montgenevre/"><strong>Montgenèvre</strong></a> et <a href="../../alpes/chamonix/"><strong>Chamonix</strong></a> (domaine de la Flégère) : ouvertes depuis le samedi 28 novembre. Montgenèvre est ouverte tous les jours, avec un forfait d’ouverture à 38 € (33 € pour les 6-14 ans).</li>'
 '<li><a href="../../pyrenees/cauterets/"><strong>Cauterets</strong></a> et Les Angles : ouverture annoncée le 27 novembre, les premières des Pyrénées.</li>'
 '<li><strong>Avoriaz</strong> : pré-ouverture les 28 et 29 novembre, puis ouverture en continu le 11 décembre.</li></ul>'
 '<p>Cette semaine, Isola 2000 (3 décembre), Courchevel, Font-Romeu et Saint-Lary (4 décembre), puis Méribel, l’Alpe d’Huez, Serre Chevalier, Vars, Risoul, Les Orres, le Grand Tourmalet et Auron (5 décembre) ouvrent à leur tour. Le nombre de pistes ouvertes change chaque jour selon la neige : consultez la page « ouvertures en temps réel » de la station avant de partir.</p>')
secen=('<h2 id="deja-ouvertes">Already open on 30 November 2026</h2><ul>'
 '<li><a href="../../french-alps/val-thorens/"><strong>Val Thorens</strong></a> and <a href="../../french-alps/tignes/"><strong>Tignes</strong></a>: open daily since 21 November, until 2 May 2027.</li>'
 '<li><strong>Val d’Isère</strong>, <strong>Les 2 Alpes</strong>, <a href="../../french-alps/montgenevre/"><strong>Montgenèvre</strong></a> and <a href="../../french-alps/chamonix/"><strong>Chamonix</strong></a> (La Flégère area): open since Saturday 28 November. Montgenèvre is open every day, with an opening lift pass at €38 (€33 for ages 6 to 14).</li>'
 '<li><a href="../../pyrenees/cauterets/"><strong>Cauterets</strong></a> and Les Angles: opening announced for 27 November, the first in the Pyrenees.</li>'
 '<li><strong>Avoriaz</strong>: pre-opening on 28 and 29 November, then open daily from 11 December.</li></ul>'
 '<p>This week, Isola 2000 (3 December), Courchevel, Font-Romeu and Saint-Lary (4 December), then Méribel, Alpe d’Huez, Serre Chevalier, Vars, Risoul, Les Orres, Grand Tourmalet and Auron (5 December) follow. The number of open runs changes daily with the snow: check the resort’s live opening page before you go.</p>')
for f,sec,end in [(fr,secfr,'« ouvertures en temps réel » de la station avant de partir.</p>'),(en,secen,'live opening page before you go.</p>')]:
    s=open(f).read(); i=s.index('<h2 id="deja-ouvertes">'); j=s.index(end,i)+len(end); s=s[:i]+sec+s[j:]; open(f,'w').write(s)
R.apply(FR,'idees/stations-de-ski-ouvertes',"Stations de ski ouvertes : Val d’Isère, Tignes, dates 2026","Déjà ouvertes au 30 novembre : Val Thorens, Tignes, Val d’Isère, Les 2 Alpes, Montgenèvre, Chamonix, Cauterets. Ouvertures de la semaine et calendrier 2026-2027.")
R.apply(EN,'ideas/ski-resort-opening-dates',"Ski Resorts Open Now: Val d’Isère, Tignes, 2026 Dates","Open on 30 November: Val Thorens, Tignes, Val d’Isère, Les 2 Alpes, Montgenèvre, Chamonix, Cauterets. This week’s openings and the 2026-2027 calendar.",lang='en')
for f,q,a in [(fr,'Quelles stations de ski sont déjà ouvertes ?','Au 30 novembre 2026, Val Thorens et Tignes sont ouvertes depuis le 21 novembre, et Val d’Isère, Les 2 Alpes, Montgenèvre et Chamonix (la Flégère) depuis le 28 novembre ; dans les Pyrénées, Cauterets et Les Angles ont annoncé leur ouverture le 27 novembre.'),
 (en,'Which ski resorts are already open?','On 30 November 2026, Val Thorens and Tignes have been open since 21 November, and Val d’Isère, Les 2 Alpes, Montgenèvre and Chamonix (La Flégère) since 28 November; in the Pyrenees, Cauterets and Les Angles announced their opening for 27 November.')]:
    s=open(f).read()
    s=re.sub(r'(<summary>'+re.escape(q)+r'</summary>\s*<div[^>]*>\s*<p>)[^<]*',lambda m:m.group(1)+a,s,count=1)
    s=re.sub(r'("name":\s*"'+re.escape(q)+r'",\s*"acceptedAnswer":\s*\{"@type":\s*"Answer",\s*"text":\s*")[^"]*',lambda m:m.group(1)+a,s,count=1)
    open(f,'w').write(s); print(f.count if False else 'faq', a[:40] in s)
