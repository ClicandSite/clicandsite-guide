# Sources (relevé 18/12/2026) : grenoblemag.com art. 3901 (Villard-de-Lans, Corrençon : 12/12 reporté au 19/12, MAJ 16/12) ;
# grenoblemag.com art. 3940 (17/12 : Lans-en-Vercors reporte, sans nouvelle date ; Alpe du Grand Serre reporte aussi) ;
# strasinfo.fr 17/12 (Ballon d'Alsace : pas d'ouverture le 19/12, pas de nouvelle date).
import sys
R='/home/claude/'
def rep(p,a,b):
    h=open(R+p).read(); assert h.count(a)==1,(p,a); open(R+p,'w').write(h.replace(a,b))
fr='clicandsite-guide/idees/stations-de-ski-ouvertes/index.html'
en='clicandsite-guide-en/ideas/ski-resort-opening-dates/index.html'
if 'fr' in sys.argv:
    rep(fr,', Le Grand-Bornand, Les Orres et Villard-de-Lans, ainsi que ',', Le Grand-Bornand et Les Orres, ainsi que ')
    rep(fr,'extension prévue aux Gets et aux Contamines-Montjoie.</li>','extension prévue aux Gets et aux Contamines-Montjoie ; dans le Vercors, Villard-de-Lans et Corrençon, dont l’ouverture du 12 décembre a été reportée faute de neige en bas des pistes.</li><li>Reportées sans nouvelle date (relevé le 18 décembre 2026) : Lans-en-Vercors et l’Alpe du Grand Serre en Isère, ainsi que le Ballon d’Alsace dans les Vosges, qui n’ouvriront pas le 19 décembre faute de neige.</li>')
if 'en' in sys.argv:
    rep(en,', Le Grand-Bornand, Les Orres, Villard-de-Lans and ',', Le Grand-Bornand, Les Orres and ')
    rep(en,'more runs planned at Les Gets and Les Contamines-Montjoie.</li>','more runs planned at Les Gets and Les Contamines-Montjoie; in the Vercors, Villard-de-Lans and Corrençon, whose 12 December opening was postponed for lack of snow at the bottom of the runs.</li><li>Postponed with no new date (checked 18 December 2026): Lans-en-Vercors and Alpe du Grand Serre in Isère, and Ballon d’Alsace in the Vosges, which will not open on 19 December for lack of snow.</li>')
