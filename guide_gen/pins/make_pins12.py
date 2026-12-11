import sys; sys.path.insert(0,'/tmp/ig')
src=open('/tmp/pin/make_pins2.py').read()
exec(src.split('PINS=[')[0])
PINS=[('36-paris-rainy-day','louvre',.5,'PARIS · RAINY DAY','Paris\nin the rain','The right museum for each day:\nLouvre shut Tuesdays, Orsay Mondays','Photo: Hongbin / Unsplash')]
exec('for slug'+src.split('for slug',1)[1].replace("'clicandsite.fr'","'clicandsite.com'"))
