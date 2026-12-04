import sys,re; sys.path.insert(0,'/tmp/g'); import retitle
FR='/home/claude/clicandsite-guide'; EN='/home/claude/clicandsite-guide-en'
N=' '
def sect(f,new_h2_and_ul_and_p):
    t=open(f).read()
    i=t.find('<h2 id="deja-ouvertes">'); j=t.find('</p>',t.find('<p>',t.find('</ul>',i)))+4
    assert i>0 and j>i
    t=t[:i]+new_h2_and_ul_and_p+t[j:]
    open(f,'w').write(t)
def agenda(f,lab_isola,isola_href,ml_href,sl_href,gt_href,post,sl_txt,gt_txt):
    t=open(f).read()
    li=lambda href:re.search(r'<li class="ag">(?:(?!</li>).)*'+re.escape(href)+r'(?:(?!</li>).)*</li>',t)
    m=li(isola_href); iso=m.group(0); t=t.replace(iso,'')
    iso=re.sub(r'<span class="ag__d">[^<]*</span>',f'<span class="ag__d">{lab_isola}</span>',iso)
    m=li(ml_href); t=t.replace(m.group(0),iso+m.group(0))
    out=[]
    for href,txt in ((sl_href,sl_txt),(gt_href,gt_txt)):
        m=li(href); x=m.group(0); t=t.replace(x,'')
        x=re.sub(r'<span class="ag__d">[^<]*</span>',f'<span class="ag__d">{post}</span>',x)
        x=re.sub(r'<p>[^<]*</p>',f'<p>{txt}</p>',x); out.append(x)
    k=t.find('</ol>',t.find('class="agenda"'))
    t=t[:k]+''.join(out)+t[k:]
    open(f,'w').write(t)

a=lambda h,n:f'<a href="{h}"><strong>{n}</strong></a>'
# ---------- FR
f=FR+'/idees/stations-de-ski-ouvertes/index.html'
R='../../alpes/'; Y='../../pyrenees/'
sect(f,f'''<h2 id="deja-ouvertes">Ouvertes ce week-end des 5 et 6 décembre 2026</h2><ul><li>{a(R+'val-thorens/','Val Thorens')} et {a(R+'tignes/','Tignes')}{N}: ouvertes en continu depuis le 21{N}novembre, jusqu’au 2{N}mai 2027.</li><li>{a(R+'val-d-isere/','Val d’Isère')}, {a(R+'les-2-alpes/','Les 2 Alpes')}, {a(R+'montgenevre/','Montgenèvre')} et {a(R+'chamonix/','Chamonix')} (domaine de la Flégère){N}: ouvertes depuis le samedi 28{N}novembre.</li><li>{a(Y+'cauterets/','Cauterets')} et Les Angles{N}: les premières des Pyrénées, depuis le 27{N}novembre.</li><li>{a(R+'courchevel/','Courchevel')} et {a(Y+'font-romeu/','Font-Romeu')}{N}: ouvertes depuis le vendredi 4{N}décembre. Font-Romeu démarre avec une dizaine de pistes, grâce à la neige de culture.</li><li>Samedi 5{N}décembre{N}: {a(R+'meribel/','Méribel')}, Les Menuires et les liaisons des 3{N}Vallées, {a(R+'alpe-d-huez/','l’Alpe d’Huez')}, {a(R+'serre-chevalier/','Serre Chevalier')}, Flaine, Vars et Risoul, {a(R+'isola-2000/','Isola 2000')} (week-end d’ouverture gratuit, avec DJ) et {a(R+'auron/','Auron')}.</li><li>Pré-ouvertures les 5 et 6{N}décembre{N}: La Plagne (avant l’ouverture en continu du 12{N}décembre) et Valloire. {a(R+'avoriaz/','Avoriaz')} ouvre en continu le 11{N}décembre.</li></ul><p><strong>Reportées faute de neige{N}:</strong> {a(Y+'saint-lary/','Saint-Lary')} (nouvelle date à venir) et {a(Y+'grand-tourmalet/','le Grand Tourmalet')} (pas avant le 13{N}décembre). Les Orres visent désormais le 12{N}décembre. Relevé le 4{N}décembre 2026{N}: le nombre de pistes ouvertes change chaque jour selon la neige, consultez la page «{N}ouvertures en temps réel{N}» de la station avant de partir.</p>''')
agenda(f,'5 déc.','alpes/isola-2000/','alpes/meribel/','pyrenees/saint-lary/','pyrenees/grand-tourmalet/','Reporté',
 'Ouverture du 4{N}décembre reportée faute de neige{N}; nouvelle date annoncée par la station.'.replace('{N}',N),
 'Ouverture du 5{N}décembre reportée, pas avant le 13{N}décembre.'.replace('{N}',N))
retitle.apply(FR,'idees/stations-de-ski-ouvertes','Stations de ski ouvertes : week-end du 5 décembre 2026',
 'Ouvertes au 5 décembre : Val Thorens, Tignes, Val d’Isère, Courchevel, Méribel, Alpe d’Huez, Isola 2000. Saint-Lary et Tourmalet reportés. Calendrier 2026-27.','fr')
t=open(f).read()
for a0,b0 in [('Au 30 novembre 2026, Val Thorens et Tignes sont ouvertes depuis le 21'+N+'novembre, et Val d’Isère, Les 2 Alpes, Montgenèvre et Chamonix (la Flégère) depuis le 28'+N+'novembre'+N+'; dans les Pyrénées, Cauterets et Les Angles ont annoncé leur ouverture le 27'+N+'novembre.',
  'Au 5 décembre 2026, Val Thorens, Tignes, Val d’Isère, Les 2 Alpes, Montgenèvre, Chamonix, Courchevel, Méribel, l’Alpe d’Huez, Serre Chevalier, Isola 2000 et Auron sont ouvertes, ainsi que Cauterets, Les Angles et Font-Romeu dans les Pyrénées. Saint-Lary et le Grand Tourmalet ont reporté leur ouverture.'),
 ('Courchevel le 4 décembre et Méribel le 5 décembre 2026, sous réserve d’enneigement.','Courchevel a ouvert le vendredi 4 décembre 2026 et Méribel le samedi 5 décembre, avec les liaisons des 3 Vallées.')]:
    assert t.count(a0)>=2,a0[:40]; t=t.replace(a0,b0)
open(f,'w').write(t)
retitle.add_faq(FR,'idees/stations-de-ski-ouvertes','Quelles stations ont reporté leur ouverture'+N+'?','Faute de neige, Saint-Lary a reporté son ouverture prévue le 4 décembre 2026 et le Grand Tourmalet (La Mongie, Barèges) celle du 5 décembre, pas avant le 13 décembre. Les Orres visent le 12 décembre.','fr')
# ---------- EN
f=EN+'/ideas/ski-resort-opening-dates/index.html'
R='../../french-alps/'
sect(f,f'''<h2 id="deja-ouvertes">Open this weekend, 5 and 6 December 2026</h2><ul><li>{a(R+'val-thorens/','Val Thorens')} and {a(R+'tignes/','Tignes')}: open daily since 21 November, until 2 May 2027.</li><li>{a(R+'val-d-isere/','Val d’Isère')}, {a(R+'les-2-alpes/','Les 2 Alpes')}, {a(R+'montgenevre/','Montgenèvre')} and {a(R+'chamonix/','Chamonix')} (La Flégère area): open since Saturday 28 November.</li><li>{a(Y+'cauterets/','Cauterets')} and Les Angles: the first in the Pyrenees, open since 27 November.</li><li>{a(R+'courchevel/','Courchevel')} and {a(Y+'font-romeu/','Font-Romeu')}: open since Friday 4 December. Font-Romeu starts with about ten runs, thanks to snowmaking.</li><li>Saturday 5 December: {a(R+'meribel/','Méribel')}, Les Menuires and the 3 Valleys links, {a(R+'alpe-d-huez/','Alpe d’Huez')}, {a(R+'serre-chevalier/','Serre Chevalier')}, Flaine, Vars and Risoul, {a(R+'isola-2000/','Isola 2000')} (free opening weekend with a DJ) and {a(R+'auron/','Auron')}.</li><li>Pre-openings on 5 and 6 December: La Plagne (before opening daily on 12 December) and Valloire. {a(R+'avoriaz/','Avoriaz')} opens daily from 11 December.</li></ul><p><strong>Postponed for lack of snow:</strong> {a(Y+'saint-lary/','Saint-Lary')} (new date to come) and {a(Y+'grand-tourmalet/','the Grand Tourmalet')} (not before 13 December). Les Orres now aims for 12 December. Checked 4 December 2026: the number of open runs changes daily with the snow, so check the resort’s live opening page before you go.</p>''')
agenda(f,'5 Dec','french-alps/isola-2000/','french-alps/meribel/','pyrenees/saint-lary/','pyrenees/grand-tourmalet/','Postponed',
 'Opening on 4 December postponed for lack of snow; the resort will announce a new date.','Opening on 5 December postponed, not before 13 December.')
retitle.apply(EN,'ideas/ski-resort-opening-dates','Ski Resorts Open This Weekend: 5 December 2026',
 'Open on 5 December: Val Thorens, Tignes, Val d’Isère, Courchevel, Méribel, Alpe d’Huez, Isola 2000. Saint-Lary and Tourmalet delayed. 2026-27 calendar.','en')
t=open(f).read()
for a0,b0 in [('On 30 November 2026, Val Thorens and Tignes have been open since 21 November, and Val d’Isère, Les 2 Alpes, Montgenèvre and Chamonix (La Flégère) since 28 November; in the Pyrenees, Cauterets and Les Angles announced their opening for 27 November.',
  'On 5 December 2026, Val Thorens, Tignes, Val d’Isère, Les 2 Alpes, Montgenèvre, Chamonix, Courchevel, Méribel, Alpe d’Huez, Serre Chevalier, Isola 2000 and Auron are open, as are Cauterets, Les Angles and Font-Romeu in the Pyrenees. Saint-Lary and the Grand Tourmalet have postponed their opening.'),
 ('Courchevel on 4 December and Méribel on 5 December 2026, depending on snow.','Courchevel opened on Friday 4 December 2026 and Méribel on Saturday 5 December, with the 3 Valleys links.')]:
    assert t.count(a0)>=2,a0[:40]; t=t.replace(a0,b0)
open(f,'w').write(t)
retitle.add_faq(EN,'ideas/ski-resort-opening-dates','Which ski resorts have postponed their opening?','For lack of snow, Saint-Lary has postponed the opening planned for 4 December 2026, and the Grand Tourmalet (La Mongie, Barèges) the one planned for 5 December, to no earlier than 13 December. Les Orres is aiming for 12 December.','en')
print('ok')
