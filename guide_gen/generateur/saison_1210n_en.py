# Season 10/12/2026 — EN version of saison_1210n_fr.py (N'PY 9/12)
import re,glob,sys
def rx(old):
    return re.compile(''.join('[ \xa0 ]' if c==' ' else re.escape(c) for c in old))
R=[
("The Grand Tourmalet has postponed its opening until after 12 December.", "The Grand Tourmalet opens on 19 December 2026."),
("Cauterets opens as early as 27 November 2026.", "Cauterets has postponed its opening for lack of snow."),
("Pyrenees ski resorts: Cauterets from 27 November, Font-Romeu on 4 December, Peyragudes on 12; Saint-Lary and Tourmalet postponed.", "Pyrenees ski resorts: Font-Romeu open, Peyragudes on 12 December, Tourmalet on 19; Cauterets and Saint-Lary postponed."),
("For the 2026-2027 season, Cauterets is among the first to open, on 27 November, followed by Font-Romeu on 4 December and Peyragudes on 12 December; Saint-Lary and the Grand Tourmalet have postponed their opening for lack of snow (checked 4 December 2026).",
 "For the 2026-2027 season, Font-Romeu opened on 4 December; Peyragudes is aiming for 12 December and the Grand Tourmalet for 19 December, after delays for lack of snow; Cauterets and Saint-Lary have no new date yet (checked 10 December 2026)."),
("To ski as early as possible, Cauterets opens on 27 November and stays open until 18 April.", "For late-season skiing, Cauterets stays open until 18 April (its 2026 opening was postponed for lack of snow)."),
("<td>27 Nov – 18 Apr</td><td>€46</td><td>Earliest opening, snowy Cirque du Lys</td>", "<td>Postponed – 18 Apr</td><td>€46</td><td>Snowy Cirque du Lys, long season</td>"),
("<td>After 12 Dec – 29 Mar</td>", "<td>19 Dec – 29 Mar</td>"),
("<td>27 Nov</td>", "<td>Postponed</td>"),
("<td>After 12 Dec</td>", "<td>19 Dec</td>"),
# Cauterets
("The Cirque du Lys opens on 27 November 2026, depending on snow, until 18 April 2027.", "The opening of the Cirque du Lys has been postponed for lack of snow; as of 9 December 2026, no new date has been announced. Closing is planned for 18 April 2027."),
("For 2026-2027, the Cirque du Lys opens as early as 27 November 2026, just after Luz-Ardiden, with the season planned until 18 April 2027.", "For 2026-2027, the opening of the Cirque du Lys has been postponed for lack of snow: as of 9 December 2026, no new date has been announced (checked on the N’PY website). The season is planned until 18 April 2027."),
("the Cirque du Lys is open from 27 November 2026 to 18 April 2027, snow permitting.", "opening of the Cirque du Lys postponed for lack of snow (no new date as of 9 December 2026), closing planned for 18 April 2027."),
("Make the most of the early opening in late November to ski before everyone else.", "Before you go in December, check the opening date on the resort’s website: it has been postponed for lack of snow."),
("<dd>27 November 2026</dd>", "<dd>Postponed (no date as of 9 December)</dd>"),
("<dd>Early-season skiers, families, car-free trips</dd>", "<dd>Families, late-season skiers, car-free trips</dd>"),
# Peyragudes
("Early opening from 5 to 9 December 2026, then open from 12 December 2026 to 29 March 2027, depending on snow.", "On 12 December 2026 (opening postponed for lack of snow), until 29 March 2027, depending on snow."),
("For 2026-2027, Peyragudes plans an early opening from 5 to 9 December 2026, then full opening from 12 December 2026 to 29 March 2027, depending on snow.", "For 2026-2027, the early opening planned for early December was cancelled for lack of snow: Peyragudes now aims to open on 12 December 2026, until 29 March 2027, depending on snow (checked 9 December 2026)."),
("early opening from 5 to 9 December 2026, then open from 12 December 2026 to 29 March 2027, 9am to 5pm.", "opening postponed to 12 December 2026 for lack of snow, until 29 March 2027, 9am to 5pm."),
("12 December 2026 (early opening 5-9 December)", "12 December 2026 (after a delay)"),
("Full opening after an early opening from 5 to 9 December.", "Opening postponed to this date for lack of snow."),
# Tourmalet
("Opening, planned for 5 December 2026, has been postponed until after 12 December for lack of snow; no new date has been announced yet. Closing is planned for 29 March 2027.", "On 19 December 2026: the opening planned for 5 December was postponed for lack of snow (date confirmed by N’PY on 9 December). Closing is planned for 29 March 2027."),
("For 2026-2027, the opening planned for 5 December 2026 has been postponed until after 12 December for lack of snow (checked 4 December 2026);", "For 2026-2027, the opening planned for 5 December 2026 has been postponed to 19 December for lack of snow (checked 9 December 2026);"),
("opening of Barèges and La Mongie postponed until after 12 December 2026 for lack of snow;", "opening of Barèges and La Mongie postponed to 19 December 2026 for lack of snow;"),
("<dd>Postponed until after 12 December</dd>", "<dd>19 December 2026 (after a delay)</dd>"),
# ski-resort-opening-dates
('<a href="../../pyrenees/cauterets/"><strong>Cauterets</strong></a> and Les Angles: the first in the Pyrenees, open since 27 November.', 'In the Pyrenees, <a href="../../pyrenees/font-romeu/"><strong>Font-Romeu</strong></a> is open (see below); <a href="../../pyrenees/cauterets/"><strong>Cauterets</strong></a> has postponed its opening for lack of snow, with no new date as of 9 December.'),
("as are Cauterets, Les Angles and Font-Romeu in the Pyrenees. Avoriaz opens on 11 December; La Plagne, Valloire, Les Orres and Peyragudes on 12 December. Saint-Lary and the Grand Tourmalet have postponed their opening.",
 "as is Font-Romeu in the Pyrenees. Avoriaz opens on 11 December; La Plagne, Valloire, Les Orres and Peyragudes on 12 December; the Grand Tourmalet on 19 December. Saint-Lary and Cauterets have postponed their opening with no new date."),
("the one planned for 5 December, to no earlier than 13 December. Les Orres is aiming for 12 December.", "the one planned for 5 December, now set for 19 December. Cauterets has also postponed its opening, with no new date as of 9 December. Peyragudes and Les Orres are aiming for 12 December."),
("Opening on 5 December postponed, not before 13 December.", "Opening on 5 December postponed to 19 December."),
('(new date to come) and <a href="../../pyrenees/grand-tourmalet/"><strong>the Grand Tourmalet</strong></a> (not before 13 December): no new date announced as of 8 December. Checked 8 December 2026',
 'and <a href="../../pyrenees/cauterets/"><strong>Cauterets</strong></a>: no new date announced as of 9 December; <a href="../../pyrenees/grand-tourmalet/"><strong>the Grand Tourmalet</strong></a> will open on 19 December (N’PY). Checked 10 December 2026'),
('<span class="ag__d">27 Nov</span><div class="ag__b"><strong><a href="../../pyrenees/cauterets/">Cauterets</a></strong><p>Cirque du Lys, until 18 April 2027.', '<span class="ag__d">Postponed</span><div class="ag__b"><strong><a href="../../pyrenees/cauterets/">Cauterets</a></strong><p>Cirque du Lys: opening postponed for lack of snow, season until 18 April 2027.'),
# where-to-ski
("On 4 December 2026, Saint-Lary and the Grand Tourmalet have postponed their opening for lack of snow; no new date has been set yet.", "As of 9 December 2026, Saint-Lary and Cauterets have postponed their opening for lack of snow, with no new date; the Grand Tourmalet plans to open on 19 December, the first day of the holidays."),
("In early December, the Pyrenees are still short of snow: Saint-Lary and the Grand Tourmalet have postponed their opening.", "In early December, the Pyrenees are still short of snow: Saint-Lary and Cauterets have postponed their opening, and the Grand Tourmalet has pushed it back to 19 December."),
]
root=sys.argv[1]
tot={}
for f in glob.glob(root+'/**/index.html',recursive=True):
    s=open(f).read(); o=s
    for a,b in R:
        s,n=rx(a).subn(lambda m:b,s)
        if n: tot[a[:50]]=tot.get(a[:50],0)+n
    if s!=o: open(f,'w').write(s)
for a,b in R: print(tot.get(a[:50],0), a[:70])
