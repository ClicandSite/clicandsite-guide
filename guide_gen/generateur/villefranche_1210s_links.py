# Liens entrants « Nice → Villefranche et Cap-Ferrat » + fermeture exceptionnelle de la villa Ephrussi le 14/12/2026 (10/12/2026, 19 h 47).
import sys,re; sys.path.insert(0,'/tmp/g')
from liens_util import add
N='\xa0'
F='../../idees/nice-villefranche-cap-ferrat/'; E='../../ideas/nice-to-villefranche-cap-ferrat/'
tf='Sans voiture'+N+': voir <a href="{u}">comment aller de Nice à Villefranche-sur-Mer et au Cap-Ferrat</a> (train en 5 minutes à 3,60'+N+'€, bus 15 pour la villa Ephrussi, horaires d’hiver).'
te='Without a car: see <a href="{u}">how to get from Nice to Villefranche-sur-Mer and Cap-Ferrat</a> (5-minute train for €3.60, bus 15 to the Villa Ephrussi, winter hours).'
add({'fr':('idees/nice-villefranche-cap-ferrat','De Nice à Villefranche et au Cap-Ferrat','Train en 5 minutes, bus 15 pour la villa Ephrussi.','villefranche-sur-mer'),
     'en':('ideas/nice-to-villefranche-cap-ferrat','Nice to Villefranche and Cap-Ferrat','5-minute train, bus 15 to the Villa Ephrussi.','villefranche-sur-mer')},
    {'fr':[('cote-d-azur/villefranche-sur-mer',F,tf),('cote-d-azur/saint-jean-cap-ferrat',F,tf),('cote-d-azur/villa-ephrussi-de-rothschild',F,tf),('cote-d-azur/beaulieu-sur-mer',F,tf),('cote-d-azur/sentier-du-cap-ferrat',F,tf),('idees/nice-monaco-train-bus','../nice-villefranche-cap-ferrat/',tf)],
     'en':[('french-riviera/villefranche-sur-mer',E,te),('french-riviera/saint-jean-cap-ferrat',E,te),('french-riviera/villa-ephrussi-de-rothschild',E,te),('french-riviera/beaulieu-sur-mer',E,te),('french-riviera/sentier-du-cap-ferrat',E,te),('ideas/nice-to-monaco-train-bus','../nice-to-villefranche-cap-ferrat/',te)]},'2026-12-10')
# Fermeture exceptionnelle du 14/12/2026 (villa-ephrussi.com, relevé le 10/12/2026)
def fix(path, pairs):
    s=open(path).read(); o=s
    for a,b in pairs:
        n=len(re.findall(a,s)); assert n==1,(path,a,n); s=re.sub(a,b,s)
    if s!=o: open(path,'w').write(s); print('corrigé',path)
FR='/home/claude/clicandsite-guide/'; EN='/home/claude/clicandsite-guide-en/'
S='[ \xa0]'
fix(FR+'cote-d-azur/saint-jean-cap-ferrat/index.html',[(r'Fermé le 25'+S+'décembre\.', 'Fermé le 25'+N+'décembre et, exceptionnellement, le lundi 14'+N+'décembre 2026.')])
fix(EN+'french-riviera/saint-jean-cap-ferrat/index.html',[(r'Closed on 25 December\.', 'Closed on 25 December and, exceptionally, on Monday 14 December 2026.')])
fix(FR+'cote-d-azur/villa-ephrussi-de-rothschild/index.html',[(r'de novembre à janvier, de 10'+S+'h à 16'+S+'h'+S+'30\.', 'du 2'+N+'novembre au 31'+N+'janvier, de 10'+N+'h à 16'+N+'h'+N+'30 en semaine et de 10'+N+'h à 18'+N+'h le week-end et pendant les vacances scolaires. Fermée le 25'+N+'décembre et, exceptionnellement, le lundi 14'+N+'décembre 2026.')])
fix(EN+'french-riviera/villa-ephrussi-de-rothschild/index.html',[(r'November to January, 10 am to 4\.30 pm\.', '2 November to 31 January, 10 am to 4.30 pm on weekdays and 10 am to 6 pm at weekends and during school holidays. Closed on 25 December and, exceptionally, on Monday 14 December 2026.')])
