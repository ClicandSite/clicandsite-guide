# Peyragudes reporte au 19/12 (n-py.com maj 11/12 10h25 ; OT Aure-Louron 10/12) ; Saint-Lary partiel 13/12
import glob,sys
FR='/home/claude/clicandsite-guide'; EN='/home/claude/clicandsite-guide-en'
import re
MOIS='janvier|février|mars|avril|mai|juin|juillet|août|septembre|octobre|novembre|décembre|déc\\.'
def fix(b):
    b=re.sub(r' ([;:?!])','\u00a0\\1',b)
    b=re.sub(r'(\\d) ('+MOIS+')','\\1\u00a0\\2',b)
    return b
def rep(root, pairs, files=None):
    if root==FR:
        fs = files or glob.glob(root+'/**/index.html', recursive=True)
        for f in fs:
            t=open(f).read(); o=t
            for a,b in pairs:
                pat=re.escape(a).replace('\\ ', '[ \u00a0\u202f\\n]+')
                pat=re.sub(r'(?<!\\)\\ ', '[ \u00a0\u202f\\n]+', pat)
                t,n=re.subn(pat, lambda m: fix(b), t)
                if n: print(n,'|',f.split('/',4)[-1][:50],'|',a[:50])
            if t!=o: open(f,'w').write(t)
        return
    fs = files or glob.glob(root+'/**/index.html', recursive=True)
    tot={}
    for f in fs:
        t=open(f).read(); o=t
        for a,b in pairs:
            if a in t: tot[a]=tot.get(a,0)+t.count(a); t=t.replace(a,b)
        if t!=o: open(f,'w').write(t)
    for a,_ in pairs: print(tot.get(a,0), '|', a[:80])
rep(FR,[
 ('Peyragudes ouvre le 12 décembre 2026.','Peyragudes ouvre le 19 décembre 2026.'),
 ('Peyragudes vise le 12 décembre et le Grand Tourmalet le 19 décembre, après des reports faute de neige ; Cauterets et Saint-Lary n’ont pas encore de nouvelle date (relevé le 10 décembre 2026)',
  'Peyragudes et le Grand Tourmalet visent le 19 décembre, après des reports faute de neige ; Saint-Lary ouvre partiellement à partir du 13 décembre et Cauterets n’a pas encore de nouvelle date (relevé le 12 décembre 2026)'),
 ('Font-Romeu ouvert, Peyragudes le 12 décembre, Tourmalet le 19 ; Cauterets et Saint-Lary reportés.','Font-Romeu ouvert, Peyragudes et Tourmalet le 19 décembre, Saint-Lary partiel dès le 13, Cauterets reporté.'),
 ('<td>12 déc. – 29 mars</td><td>51 €</td>','<td>19 déc. – 29 mars</td><td>51 €</td>'),
 ('<td><strong>51 €</strong></td><td>12 déc.</td>','<td><strong>51 €</strong></td><td>19 déc.</td>'),
 # page Peyragudes
 ('Peyragudes 2026-2027 : ouverture le 12 décembre, forfait','Peyragudes 2026-2027 : ouverture le 19 décembre, forfait'),
 ('Peyragudes : ouverture reportée au 12 décembre 2026','Peyragudes : ouverture reportée au 19 décembre 2026'),
 ('ouverture reportée au 12 décembre 2026 faute de neige','ouverture reportée au 19 décembre 2026 faute de neige'),
 ('Le 12 décembre 2026 (ouverture reportée faute de neige)','Le 19 décembre 2026 (ouverture reportée deux fois faute de neige)'),
 ('Peyragudes vise désormais le 12 décembre 2026, jusqu’au 29 mars 2027, selon l’enneigement (relevé le 9 décembre 2026).',
  'la station visait ensuite le 12 décembre, puis a de nouveau reporté : Peyragudes ouvre désormais le 19 décembre 2026, jusqu’au 29 mars 2027, selon l’enneigement (relevé le 12 décembre 2026).'),
 # page stations
 ('Week-end du 12 décembre : Avoriaz, La Plagne, Les Orres et Peyragudes ouvrent. Saint-Lary et Tourmalet reportés. Calendrier 2026-27.',
  'Week-end du 12 décembre : Avoriaz, La Plagne et Les Orres ouvrent, Saint-Lary en partie. Peyragudes et Tourmalet le 19. Calendrier 2026-27.'),
 ('Valloire, Les Orres, Villard-de-Lans et <a href="../../pyrenees/peyragudes/"><strong>Peyragudes</strong></a> ;','Valloire, Les Orres et Villard-de-Lans ;'),
 ('<span class="ag__d">12 déc.</span><div class="ag__b"><strong><a href="../../pyrenees/peyragudes/">Peyragudes</a></strong><p>Ouverture reportée à cette date faute de neige.</p>',
  '<span class="ag__d">19 déc.</span><div class="ag__b"><strong><a href="../../pyrenees/peyragudes/">Peyragudes</a></strong><p>Ouverture reportée deux fois faute de neige (prévue d’abord début décembre, puis le 12).</p>'),
 ('Cauterets a aussi reporté son ouverture, sans nouvelle date au 9 décembre. Peyragudes et Les Orres visent le 12 décembre.',
  'Cauterets a aussi reporté son ouverture, sans nouvelle date au 12 décembre. Peyragudes, qui visait le 12 décembre, a reporté au 19 décembre ; Saint-Lary ouvre partiellement à partir du 13 décembre.'),
 ('La Plagne, Valloire, Les Orres et Peyragudes le 12 décembre ; le Grand Tourmalet le 19 décembre. Saint-Lary et Cauterets ont reporté leur ouverture sans nouvelle date.',
  'La Plagne, Valloire et Les Orres le 12 décembre ; Saint-Lary en partie le 13 ; Peyragudes et le Grand Tourmalet le 19 décembre. Cauterets a reporté son ouverture sans nouvelle date.'),
])
if 0: rep(EN,[
 ('Peyragudes opens on 12 December 2026.','Peyragudes opens on 19 December 2026.'),
 ('Peyragudes is aiming for 12 December and the Grand Tourmalet for 19 December, after delays for lack of snow; Cauterets and Saint-Lary have no new date yet (checked 10 December 2026)',
  'Peyragudes and the Grand Tourmalet are aiming for 19 December, after delays for lack of snow; Saint-Lary opens partly from 13 December and Cauterets has no new date yet (checked 12 December 2026)'),
 ('Font-Romeu open, Peyragudes on 12 December, Tourmalet on 19; Cauterets and Saint-Lary postponed.','Font-Romeu open, Peyragudes and Tourmalet on 19 December, Saint-Lary partly from 13, Cauterets postponed.'),
 ('<td>12 Dec – 29 Mar</td><td>€51</td>','<td>19 Dec – 29 Mar</td><td>€51</td>'),
 ('<td><strong>€51</strong></td><td>12 Dec</td>','<td><strong>€51</strong></td><td>19 Dec</td>'),
 ('opening postponed to 12 December 2026 for lack of snow','opening postponed to 19 December 2026 for lack of snow'),
 ('On 12 December 2026 (opening postponed for lack of snow)','On 19 December 2026 (opening postponed twice for lack of snow)'),
 ('Peyragudes now aims to open on 12 December 2026, until 29 March 2027, depending on snow (checked 9 December 2026).',
  'the resort then aimed for 12 December before postponing again: Peyragudes now opens on 19 December 2026, until 29 March 2027, depending on snow (checked 12 December 2026).'),
 ('Weekend of 12 December: Avoriaz, La Plagne, Les Orres and Peyragudes open. Saint-Lary and Tourmalet delayed. 2026-27 calendar.',
  'Weekend of 12 December: Avoriaz, La Plagne and Les Orres open, Saint-Lary partly. Peyragudes and Tourmalet on the 19th. 2026-27 calendar.'),
 ('Valloire, Les Orres, Villard-de-Lans and <a href="../../pyrenees/peyragudes/"><strong>Peyragudes</strong></a>;','Valloire, Les Orres and Villard-de-Lans;'),
 ('<span class="ag__d">12 Dec</span><div class="ag__b"><strong><a href="../../pyrenees/peyragudes/">Peyragudes</a></strong><p>Opening postponed to this date for lack of snow.</p>',
  '<span class="ag__d">19 Dec</span><div class="ag__b"><strong><a href="../../pyrenees/peyragudes/">Peyragudes</a></strong><p>Opening postponed twice for lack of snow (first early December, then the 12th).</p>'),
 ('Cauterets has also postponed its opening, with no new date as of 9 December. Peyragudes and Les Orres are aiming for 12 December.',
  'Cauterets has also postponed its opening, with no new date as of 12 December. Peyragudes, which was aiming for 12 December, has moved to 19 December; Saint-Lary opens partly from 13 December.'),
 ('La Plagne, Valloire, Les Orres and Peyragudes on 12 December; the Grand Tourmalet on 19 December. Saint-Lary and Cauterets have postponed their opening with no new date.',
  'La Plagne, Valloire and Les Orres on 12 December; Saint-Lary partly on the 13th; Peyragudes and the Grand Tourmalet on 19 December. Cauterets has postponed its opening with no new date.'),
])
