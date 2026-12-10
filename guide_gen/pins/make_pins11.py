import sys; sys.path.insert(0,'/tmp/ig')
src=open('/tmp/pin/make_pins2.py').read()
exec(src.split('PINS=[')[0])
PINS=[('35-nice-carnival-2027','carnaval-nice',.5,'9–28 FEBRUARY 2027','Nice Carnival\n2027','Flower parades, night parades\nand how to get a seat','Photo: Pierre Goiffon / Unsplash')]
exec('for slug'+src.split('for slug',1)[1].replace("'clicandsite.fr'","'clicandsite.com'"))
