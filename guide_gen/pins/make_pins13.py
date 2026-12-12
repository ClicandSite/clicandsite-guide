import sys; sys.path.insert(0,'/tmp/ig')
src=open('/tmp/pin/make_pins2.py').read()
exec(src.split('PINS=[')[0])
PINS=[('37-nice-airport','promenade-des-anglais',.5,'NICE AIRPORT · ARRIVALS','From Nice airport\nto the Riviera','Tram to Nice, express buses\nto Monaco, Antibes and Cannes','Photo: Antoine Gravier / Unsplash')]
exec('for slug'+src.split('for slug',1)[1].replace("'clicandsite.fr'","'clicandsite.com'"))
