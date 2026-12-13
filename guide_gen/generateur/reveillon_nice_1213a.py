# Réveillon Côte d'Azur : ajout des soirées du 31/12/2026 à Nice (13/12/2026 13 h 47)
import sys; sys.path.insert(0,'/tmp/g'); import retitle as R
FR='/home/claude/clicandsite-guide'; EN='/home/claude/clicandsite-guide-en'
def ins(f,anchor,add):
    s=open(f).read(); assert s.count(anchor)==1 and add not in s; open(f,'w').write(s.replace(anchor,anchor+add))
NB=' '
ins(f'{FR}/idees/reveillon-cote-d-azur/index.html','réservez dès début décembre.</p>',
 '<p>À Nice, l’office de tourisme annonce deux soirées à thème le jeudi 31 décembre 2026 : « La Compil New Year’s Eve Mascarade » au Palais de la Méditerranée, sur la promenade des Anglais (20 h à 2 h, réservée aux majeurs, une boisson comprise), et « Le Nouvel An des Frenchy » dans les salons de l’Allianz Riviera (19 h 30 à 1 h 30, chanson française et karaoké, tarif enfant 20 €). Pour les deux, le billet coûte 25 € en prévente, 35 € puis 45 € à la dernière minute. <span class="maj">Relevé le 13 décembre 2026 sur explorenicecotedazur.com.</span></p>')
R.add_faq(FR,'idees/reveillon-cote-d-azur','Que faire à Nice le soir du 31 décembre 2026 ?',
 'Deux soirées à thème sont annoncées : « La Compil New Year’s Eve Mascarade » au Palais de la Méditerranée (20 h à 2 h, majeurs uniquement) et « Le Nouvel An des Frenchy » à l’Allianz Riviera (19 h 30 à 1 h 30). Billets de 25 € (prévente) à 45 € (dernière minute) ; 20 € pour les moins de 18 ans à l’Allianz Riviera.','fr')
ins(f'{EN}/ideas/new-years-eve-french-riviera/index.html','so book in early December.</p>',
 '<p>In Nice, the tourist office lists two themed parties on Thursday 31 December 2026: “La Compil New Year’s Eve Mascarade” at the Palais de la Méditerranée on the Promenade des Anglais (8 pm to 2 am, adults only, one drink included) and “Le Nouvel An des Frenchy” in the lounges of the Allianz Riviera stadium (7.30 pm to 1.30 am, French pop and karaoke, under-18s €20). For both, tickets cost €25 early bird, €35, then €45 at the last minute. <span class="maj">Checked on 13 December 2026 on explorenicecotedazur.com.</span></p>')
R.add_faq(EN,'ideas/new-years-eve-french-riviera','What is on in Nice on New Year’s Eve 2026?',
 'Two themed parties are listed: “La Compil New Year’s Eve Mascarade” at the Palais de la Méditerranée (8 pm to 2 am, adults only) and “Le Nouvel An des Frenchy” at the Allianz Riviera (7.30 pm to 1.30 am). Tickets from €25 (early bird) to €45 (last minute); €20 for under-18s at the Allianz Riviera.','en')
print('ok')
