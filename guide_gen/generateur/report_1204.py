import re,glob
FR='/home/claude/clicandsite-guide'; EN='/home/claude/clicandsite-guide-en'
def rep(f,pairs,need=True):
    t=open(f).read()
    nb=lambda x:x.replace(' :','\u00a0:').replace(' ;','\u00a0;').replace(' ?','\u00a0?')
    for a,b in pairs:
        if a not in t and nb(a) in t: a,b=nb(a),nb(b)
        if a not in t:
            if b in t or nb(b) in t: continue
            if need: raise SystemExit(f"MANQUE {f} :: {a}")
            continue
        t=t.replace(a,b)
    open(f,'w').write(t)
# site-wide card sentences
G={FR:[('Saint-Lary ouvre le 4 décembre 2026.','Saint-Lary a reporté son ouverture, faute de neige.'),
       ('Le Grand Tourmalet ouvre le 5 décembre 2026.','Le Grand Tourmalet reporte son ouverture après le 12 décembre.'),
       ('Isola 2000 ouvre le 3 décembre 2026','Isola 2000 ouvre le 5 décembre 2026')],
   EN:[('Saint-Lary opens on 4 December 2026.','Saint-Lary has postponed its opening for lack of snow.'),
       ('The Grand Tourmalet opens on 5 December 2026.','The Grand Tourmalet has postponed its opening until after 12 December.'),
       ('Isola 2000 opens on 3 December 2026','Isola 2000 opens on 5 December 2026')]}
for root,pairs in G.items():
    for f in glob.glob(root+'/**/*.html',recursive=True): rep(f,pairs,need=False)
P=lambda r,p:f'{r}/{p}/index.html'
# Saint-Lary
rep(P(FR,'pyrenees/saint-lary'),[
 ('Saint-Lary 2026-2027 : ouverture le 4 décembre, forfait','Saint-Lary 2026-2027 : ouverture reportée, forfait'),
 ('Saint-Lary ouvre le 4 décembre 2026, jusqu’au 29 mars 2027.','Saint-Lary reporte son ouverture 2026-2027 faute de neige ; fermeture prévue le 29 mars 2027.'),
 ('l’ouverture est prévue le 4 décembre 2026, jusqu’au 29 mars 2027, selon l’enneigement.','l’ouverture, d’abord prévue le 4 décembre 2026, est reportée faute de neige suffisante : la station annoncera la nouvelle date sur saintlary.com (relevé le 4 décembre 2026). Fermeture prévue le 29 mars 2027.'),
 ('domaine ouvert du 4 décembre 2026 au 29 mars 2027, sous réserve d’enneigement.','ouverture reportée faute de neige (d’abord prévue le 4 décembre 2026), fermeture prévue le 29 mars 2027.'),
 ('L’ouverture est prévue le 4 décembre 2026, sous réserve d’enneigement.','Elle était prévue le 4 décembre 2026, mais la station l’a reportée faute de neige suffisante ; la nouvelle date sera annoncée sur saintlary.com.'),
 ('<dt>Ouverture 2026-2027</dt><dd>4 décembre 2026</dd>','<dt>Ouverture 2026-2027</dt><dd>Reportée (prévue le 4 décembre)</dd>')])
rep(P(EN,'pyrenees/saint-lary'),[
 ('opening is planned for 4 December 2026, until 29 March 2027, depending on snow.','opening, first planned for 4 December 2026, has been postponed for lack of snow: the resort will announce the new date on saintlary.com (checked 4 December 2026). Closing is planned for 29 March 2027.'),
 ('the ski area is open from 4 December 2026 to 29 March 2027, snow permitting.','opening postponed for lack of snow (first planned for 4 December 2026), closing planned for 29 March 2027.'),
 ('Opening is planned for 4 December 2026, depending on snow.','It was planned for 4 December 2026, but the resort has postponed it for lack of snow; the new date will be announced on saintlary.com.'),
 ('<dt>2026-2027 opening</dt><dd>4 December 2026</dd>','<dt>2026-2027 opening</dt><dd>Postponed (planned for 4 December)</dd>')])
# Grand Tourmalet
rep(P(FR,'pyrenees/grand-tourmalet'),[
 ('La Mongie et Barèges 2026-2027 : ouverture le 5 décembre','La Mongie et Barèges 2026-2027 : ouverture reportée'),
 ('Le Grand Tourmalet (La Mongie, Barèges) ouvre le 5 décembre 2026, jusqu’au 29 mars 2027.','Le Grand Tourmalet (La Mongie, Barèges) reporte son ouverture après le 12 décembre 2026, faute de neige ; fermeture le 29 mars 2027.'),
 ('qui ouvre le 5 décembre 2026 et ferme le 29 mars 2027, sous réserve d’enneigement.','dont l’ouverture, prévue le 5 décembre 2026, est reportée après le 12 décembre faute de neige ; fermeture prévue le 29 mars 2027.'),
 ('Le 5 décembre 2026, jusqu’au 29 mars 2027, sous réserve d’enneigement.','L’ouverture, prévue le 5 décembre 2026, est reportée après le 12 décembre faute de neige ; aucune nouvelle date n’est encore annoncée. Fermeture prévue le 29 mars 2027.'),
 ('il ouvre du 5 décembre 2026 au 29 mars 2027.','l’ouverture prévue le 5 décembre 2026 est reportée après le 12 décembre, faute de neige (relevé le 4 décembre 2026) ; fermeture prévue le 29 mars 2027.'),
 ('domaine de Barèges et La Mongie ouvert du 5 décembre 2026 au 29 mars 2027.','ouverture de Barèges et La Mongie reportée après le 12 décembre 2026, faute de neige ; fermeture prévue le 29 mars 2027.'),
 ('<dt>Ouverture 2026-2027</dt><dd>5 décembre 2026</dd>','<dt>Ouverture 2026-2027</dt><dd>Reportée après le 12 décembre</dd>')])
rep(P(EN,'pyrenees/grand-tourmalet'),[
 ('On 5 December 2026, until 29 March 2027, depending on snow.','Opening, planned for 5 December 2026, has been postponed until after 12 December for lack of snow; no new date has been announced yet. Closing is planned for 29 March 2027.'),
 ('For 2026-2027 it is open from 5 December 2026 to 29 March 2027.','For 2026-2027, the opening planned for 5 December 2026 has been postponed until after 12 December for lack of snow (checked 4 December 2026); closing is planned for 29 March 2027.'),
 ('the Barèges and La Mongie ski area is open from 5 December 2026 to 29 March 2027.','opening of Barèges and La Mongie postponed until after 12 December 2026 for lack of snow; closing planned for 29 March 2027.'),
 ('<dt>2026-2027 opening</dt><dd>5 December 2026</dd>','<dt>2026-2027 opening</dt><dd>Postponed until after 12 December</dd>')])
# Isola
rep(P(FR,'alpes/isola-2000'),[
 ('Le domaine est annoncé ouvert du 3 décembre 2026 au 19 avril 2027, sous réserve d’enneigement.','Le domaine ouvre le samedi 5 décembre 2026, avec un week-end d’ouverture gratuit les 5 et 6 décembre, jusqu’au 19 avril 2027, sous réserve d’enneigement.'),
 ('l’office de tourisme annonce le domaine ouvert du 3 décembre 2026 au 19 avril 2027','l’office de tourisme annonce l’ouverture du domaine le samedi 5 décembre 2026 (week-end d’ouverture les 5 et 6 décembre, avec DJ), jusqu’au 19 avril 2027'),
 ('domaine ouvert du 3 décembre 2026 au 19 avril 2027','domaine ouvert du 5 décembre 2026 au 19 avril 2027'),
 ('<dd>3 décembre 2026</dd>','<dd>5 décembre 2026</dd>')])
rep(P(EN,'french-alps/isola-2000'),[
 ('The ski area is announced open from 3 December 2026 to 19 April 2027, depending on snow.','The ski area opens on Saturday 5 December 2026, with a free opening weekend on 5 and 6 December, until 19 April 2027, depending on snow.'),
 ('the tourist office announces the ski area open from 3 December 2026 to 19 April 2027','the tourist office announces the ski area opening on Saturday 5 December 2026 (opening weekend on 5 and 6 December, with a DJ), until 19 April 2027'),
 ('the ski area is open from 3 December 2026 to 19 April 2027','the ski area is open from 5 December 2026 to 19 April 2027'),
 ('<dd>3 December 2026</dd>','<dd>5 December 2026</dd>')])
# Pyrenees hub
rep(P(FR,'pyrenees'),[
 ('Font-Romeu et Saint-Lary le 4 décembre, Tourmalet le 5, Peyragudes le 12.','Font-Romeu le 4 décembre, Peyragudes le 12 ; Saint-Lary et Tourmalet reportés.'),
 ('puis Font-Romeu et Saint-Lary le 4 décembre, le Grand Tourmalet le 5 décembre et Peyragudes le 12 décembre.','puis Font-Romeu le 4 décembre et Peyragudes le 12 décembre ; Saint-Lary et le Grand Tourmalet ont reporté leur ouverture, faute de neige (relevé le 4 décembre 2026).'),
 ('saint-lary/">Saint-Lary</a></td><td>4 déc. – 29 mars','saint-lary/">Saint-Lary</a></td><td>Reportée – 29 mars'),
 ('grand-tourmalet/">Grand Tourmalet</a></td><td>5 déc. – 29 mars','grand-tourmalet/">Grand Tourmalet</a></td><td>Après le 12 déc. – 29 mars')])
rep(P(EN,'pyrenees'),[
 ('Font-Romeu and Saint-Lary on 4 December, Grand Tourmalet on 5, Peyragudes on 12.','Font-Romeu on 4 December, Peyragudes on 12; Saint-Lary and Tourmalet postponed.'),
 ('followed by Font-Romeu and Saint-Lary on 4 December, the Grand Tourmalet on 5 December and Peyragudes on 12 December.','followed by Font-Romeu on 4 December and Peyragudes on 12 December; Saint-Lary and the Grand Tourmalet have postponed their opening for lack of snow (checked 4 December 2026).'),
 ('saint-lary/">Saint-Lary</a></td><td>4 Dec – 29 Mar','saint-lary/">Saint-Lary</a></td><td>Postponed – 29 Mar'),
 ('grand-tourmalet/">Grand Tourmalet</a></td><td>5 Dec – 29 Mar','grand-tourmalet/">Grand Tourmalet</a></td><td>After 12 Dec – 29 Mar')])
# price tables
rep(P(FR,'idees/prix-forfaits-ski-2026-2027'),[('<strong>44 €</strong></td><td>3 déc.','<strong>44 €</strong></td><td>5 déc.'),('<strong>54,70 €</strong></td><td>4 déc.','<strong>54,70 €</strong></td><td>Reportée'),('<strong>55 €</strong></td><td>5 déc.','<strong>55 €</strong></td><td>Après le 12 déc.')])
rep(P(EN,'ideas/ski-pass-prices-2026-2027'),[('<strong>€44</strong></td><td>3 Dec','<strong>€44</strong></td><td>5 Dec'),('<strong>€54.70</strong></td><td>4 Dec','<strong>€54.70</strong></td><td>Postponed'),('<strong>€55</strong></td><td>5 Dec','<strong>€55</strong></td><td>After 12 Dec')])
print('ok')
