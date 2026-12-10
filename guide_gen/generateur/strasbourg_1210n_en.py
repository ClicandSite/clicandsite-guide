# EN version of strasbourg_1210n_fr.py (Strasbourg market 27/11 → Thu 24/12, 6 pm; closed 25/12)
import re,glob,sys
def rx(old): return re.compile(''.join('[ \xa0 ]' if c==' ' else re.escape(c) for c in old))
R=[
("<td>From 27 November to 27 December</td>", "<td>From 27 November to 24 December</td>"),
("In 2026 the Christmas market opens on Friday 27 November and runs until Sunday 27 December, with free entry. Stalls are usually open from 11.30am to 9pm, opening in the afternoon on the first day and closing at 6pm on 24 and 25 December (some stalls stay shut on the 25th).",
 "In 2026 the Christmas market opens on Friday 27 November and runs until Thursday 24 December, with free entry. Stalls are usually open from 11.30am to 9pm, opening in the afternoon on the first day and closing at 6pm on 24 December; no stall opens on 25 December (dates from the City of Strasbourg, checked 10 December 2026)."),
("On Friday 27 November 2026, until Sunday 27 December.", "On Friday 27 November 2026, until Thursday 24 December (closing at 6pm). It is closed on 25 December."),
("Usually 11.30am to 9pm; 2pm to 9pm on opening day 11.30am to 6pm on 24 and 25 December.", "Usually 11.30am to 9pm; 2pm to 9pm on opening day, and 11.30am to 6pm on 24 December, the last day."),
("The Christkindelsmärik on Place Broglie, until 27 December, from about 11.30am to 9pm.", "The Christkindelsmärik on Place Broglie, until 24 December, from about 11.30am to 9pm (6pm on the 24th)."),
("Colmar until 29 December and Strasbourg until 27 December.", "Colmar until 29 December; Strasbourg’s closes as early as 24 December."),
('<span class="ag__d">27 Dec</span><div class="ag__b"><strong><a href="../../alsace/strasbourg/">Last day of the Strasbourg market</a></strong><p>The Christkindelsmärik on Place Broglie closes at 9pm, after two short days (11.30am–6pm) on 24 and 25 December.</p>',
 '<span class="ag__d">24 Dec</span><div class="ag__b"><strong><a href="../../alsace/strasbourg/">Last day of the Strasbourg market</a></strong><p>The Christkindelsmärik on Place Broglie closes at 6pm; no stall opens on 25 December.</p>'),
("In 2026 it is open from 27 November to 27 December on Place Broglie.", "In 2026 it is open from 27 November to 24 December on Place Broglie."),
("The Christkindelsmärik on Place Broglie, France’s oldest, until 27 December 2026.", "The Christkindelsmärik on Place Broglie, France’s oldest, until 24 December 2026 (6pm)."),
("the Christmas market on Place Broglie, is open until 27 December:", "the Christmas market on Place Broglie, is open until 24 December (6pm):"),
("runs until Sunday 27 December, generally 11.30 am to 9 pm; it closes at 6 pm on 24 and 25 December.", "runs until Thursday 24 December, generally 11.30 am to 9 pm; it closes at 6 pm on the 24th and nothing opens on the 25th."),
("The Christmas market runs until 27 December; the stalls close at 6 pm on 24 and 25 December.", "The Christmas market runs until 24 December, closing at 6 pm that day; no stall opens on the 25th."),
]
root=sys.argv[1]; tot={}
for f in glob.glob(root+'/**/index.html',recursive=True):
    s=open(f).read(); o=s
    for a,b in R:
        s,n=rx(a).subn(lambda m:b,s)
        if n: tot[a[:40]]=tot.get(a[:40],0)+n
    if s!=o: open(f,'w').write(s)
for a,b in R: print(tot.get(a[:40],0), a[:70])
