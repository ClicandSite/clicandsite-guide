# Mise à jour « Ouvertes ce week-end » 12-13/12/2026 (sources : actumontagne 3/12/2026 ; headtopics 30/11 Tourmalet ; titrespresse 1/12 Saint-Lary)
import re,sys
sys.path.insert(0,'/tmp/g')
FR='/home/claude/clicandsite-guide/idees/stations-de-ski-ouvertes/index.html'
EN='/home/claude/clicandsite-guide-en/ideas/ski-resort-opening-dates/index.html'
def rep(p,pairs):
    t=open(p).read()
    for a,b in pairs:
        rx=re.escape(a).replace(r'\ ','[ \xa0]')
        m=re.findall(rx,t)
        assert m,(p,a[:60])
        if '/idees/' in p:
            b=re.sub(r'(\d) (décembre|novembre)',lambda x:x.group(1)+'\xa0'+x.group(2),b)
            b=re.sub(r' ([:;?!])',lambda x:'\xa0'+x.group(1),b)
        t=re.sub(rx,lambda x:b,t)
    open(p,'w').write(t)
rep(FR,[
 ('Stations de ski ouvertes : week-end du 5 décembre 2026','Stations de ski ouvertes : week-end du 12 décembre 2026'),
 ('<h2 id="deja-ouvertes">Ouvertes ce week-end des 5 et 6 décembre 2026</h2>','<h2 id="deja-ouvertes">Ouvertes ce week-end des 12 et 13 décembre 2026</h2>'),
 ('<li>Pré-ouvertures les 5 et 6 décembre : La Plagne (avant l’ouverture en continu du 12 décembre) et Valloire. <a href="../../alpes/avoriaz/"><strong>Avoriaz</strong></a> ouvre en continu le 11 décembre.</li>',
  '<li><a href="../../alpes/avoriaz/"><strong>Avoriaz</strong></a> ouvre en continu le vendredi 11 décembre.</li><li>Samedi 12 décembre : La Plagne (en continu, après deux week-ends de pré-ouverture), Valloire, Les Orres, Villard-de-Lans et <a href="../../pyrenees/peyragudes/"><strong>Peyragudes</strong></a> ; à Flaine, les liaisons avec Les Carroz et Samoëns ; à Chamonix, le Brévent et Vallorcine.</li>'),
 ('(pas avant le 13 décembre). Les Orres visent désormais le 12 décembre. Relevé le 4 décembre 2026 :','(pas avant le 13 décembre) : aucune nouvelle date annoncée au 8 décembre. Relevé le 8 décembre 2026 :'),
 ('Au 5 décembre 2026, Val Thorens','Au 8 décembre 2026, Val Thorens'),
 ('sont ouvertes, ainsi que Cauterets, Les Angles et Font-Romeu dans les Pyrénées. Saint-Lary et le Grand Tourmalet ont reporté leur ouverture.','sont ouvertes, ainsi que Cauterets, Les Angles et Font-Romeu dans les Pyrénées. Avoriaz ouvre le 11 décembre ; La Plagne, Valloire, Les Orres et Peyragudes le 12 décembre. Saint-Lary et le Grand Tourmalet ont reporté leur ouverture.'),
 ('Ouvertes au 5 décembre : Val Thorens, Tignes, Val d’Isère, Courchevel, Méribel, Alpe d’Huez, Isola 2000. Saint-Lary et Tourmalet reportés. Calendrier 2026-27.','Week-end du 12 décembre : Avoriaz, La Plagne, Les Orres et Peyragudes ouvrent. Saint-Lary et Tourmalet reportés. Calendrier 2026-27.'),
])
rep(EN,[
 ('Ski Resorts Open This Weekend: 5 December 2026','Ski Resorts Open This Weekend: 12 December 2026'),
 ('<h2 id="deja-ouvertes">Open this weekend, 5 and 6 December 2026</h2>','<h2 id="deja-ouvertes">Open this weekend, 12 and 13 December 2026</h2>'),
 ('<li>Pre-openings on 5 and 6 December: La Plagne (before opening daily on 12 December) and Valloire. <a href="../../french-alps/avoriaz/"><strong>Avoriaz</strong></a> opens daily from 11 December.</li>',
  '<li><a href="../../french-alps/avoriaz/"><strong>Avoriaz</strong></a> opens daily from Friday 11 December.</li><li>Saturday 12 December: La Plagne (daily, after two pre-opening weekends), Valloire, Les Orres, Villard-de-Lans and <a href="../../pyrenees/peyragudes/"><strong>Peyragudes</strong></a>; in Flaine, the links to Les Carroz and Samoëns; in Chamonix, Le Brévent and Vallorcine.</li>'),
 ('(not before 13 December). Les Orres now aims for 12 December. Checked 4 December 2026:','(not before 13 December): no new date announced as of 8 December. Checked 8 December 2026:'),
 ('On 5 December 2026, Val Thorens','On 8 December 2026, Val Thorens'),
 ('as are Cauterets, Les Angles and Font-Romeu in the Pyrenees. Saint-Lary and the Grand Tourmalet have postponed their opening.','as are Cauterets, Les Angles and Font-Romeu in the Pyrenees. Avoriaz opens on 11 December; La Plagne, Valloire, Les Orres and Peyragudes on 12 December. Saint-Lary and the Grand Tourmalet have postponed their opening.'),
 ('Open on 5 December: Val Thorens, Tignes, Val d’Isère, Courchevel, Méribel, Alpe d’Huez, Isola 2000. Saint-Lary and Tourmalet delayed. 2026-27 calendar.','Weekend of 12 December: Avoriaz, La Plagne, Les Orres and Peyragudes open. Saint-Lary and Tourmalet delayed. 2026-27 calendar.'),
])
print('ok')
