FR='/home/claude/clicandsite-guide/'; EN='/home/claude/clicandsite-guide-en/'
N=' '
def tbl(head,rows):
    return '<div class="tbl"><table><thead><tr>'+''.join(f'<th>{h}</th>' for h in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table></div>'
def ins(f,before,html_,sid):
    s=open(f).read()
    if f'id="{sid}"' in s: return print('déjà')
    i=s.index(before); j=s.rfind('<h2',0,i+1); s=s[:j]+html_+s[j:]; open(f,'w').write(s); print('ok',f.split('guide')[-1])
ins(FR+'cote-d-azur/noel-cote-d-azur/index.html','Comment circuler entre les marchés',
 '<h2 id="horaires">Horaires 2026 des villages de Nice et Cannes</h2><h3>Nice : village de Noël et patinoire</h3>'+tbl(['','Village (jardin Albert-Ier)','Patinoire (espace Jacques-Médecin)'],[
  ['Lundi à mercredi','12 h – 21 h','11 h – 22 h (dimanche aussi)'],['Jeudi et vendredi','12 h – 23 h','11 h – 23 h (samedi aussi)'],['Samedi','11 h – 23 h','11 h – 23 h'],['Dimanche','11 h – 21 h','11 h – 22 h'],
  ['24 et 31 décembre','12 h – 19 h','11 h – 19 h'],['25 décembre','14 h – 23 h','—'],['1er janvier','12 h – 23 h','11 h – 23 h']])+
 f'<p>Le « Miroir des Glaces », patinoire de 300{N}m² en glace synthétique avec une piste de luge pour les enfants, coûte 8{N}€ pour un adulte et 6{N}€ pour un enfant de 3 à 12 ans, patins compris ; le pass famille (deux adultes, deux enfants) est à 24{N}€, la luge à 5{N}€ les deux descentes. Les accès au village ferment une demi-heure avant l’heure de fermeture. Le Père Noël reçoit dans son chalet de 14 h à 19 h les mercredis, les week-ends et tous les jours du 21 au 25 décembre.</p>'
 f'<h3>Cannes : village de Noël et patinoire</h3><p>Une soixantaine de chalets et la patinoire sur les allées de la Liberté et le cours Félix-Faure, du vendredi 27 novembre 2026 au dimanche 3 janvier 2027 : de 11 h à 21 h du dimanche au jeudi, jusqu’à 22 h le vendredi et le samedi. Le Palm Beach, au bout de la Croisette, accueille aussi un village de Noël en entrée libre du 3 décembre au 3 janvier, et la place Roubaud de La Bocca un marché du 19 au 24 décembre.</p>'
 '<p class="maj">Horaires et tarifs publiés par la Ville de Nice et la Ville de Cannes (office de tourisme), relevés le 28 novembre 2026.</p>','horaires')
ins(EN+'french-riviera/christmas-french-riviera/index.html','Getting between the Christmas markets',
 '<h2 id="horaires">2026 opening hours of the Nice and Cannes villages</h2><h3>Nice: Christmas village and ice rink</h3>'+tbl(['','Village (Jardin Albert-Ier)','Ice rink (Espace Jacques-Médecin)'],[
  ['Monday to Wednesday','12 pm – 9 pm','11 am – 10 pm (Sunday too)'],['Thursday and Friday','12 pm – 11 pm','11 am – 11 pm (Saturday too)'],['Saturday','11 am – 11 pm','11 am – 11 pm'],['Sunday','11 am – 9 pm','11 am – 10 pm'],
  ['24 and 31 December','12 pm – 7 pm','11 am – 7 pm'],['25 December','2 pm – 11 pm','—'],['1 January','12 pm – 11 pm','11 am – 11 pm']])+
 '<p>The “Miroir des Glaces”, a 300 m² synthetic ice rink with a sledge run for children, costs €8 for adults and €6 for children aged 3 to 12, skates included; the family pass (two adults, two children) is €24 and the sledge run €5 for two goes. Entry to the village closes half an hour before closing time. Father Christmas is in his chalet from 2 pm to 7 pm on Wednesdays, at weekends and every day from 21 to 25 December.</p>'
 '<h3>Cannes: Christmas village and ice rink</h3><p>About sixty chalets and the ice rink on the Allées de la Liberté and Cours Félix-Faure, from Friday 27 November 2026 to Sunday 3 January 2027: 11 am to 9 pm Sunday to Thursday, until 10 pm on Friday and Saturday. The Palm Beach, at the end of the Croisette, also hosts a free Christmas village from 3 December to 3 January, and Place Roubaud in La Bocca a market from 19 to 24 December.</p>'
 '<p class="maj">Opening hours and prices published by the City of Nice and the City of Cannes (tourist office), checked on 28 November 2026.</p>','horaires')
