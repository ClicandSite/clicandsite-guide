# 1 page « comment aller de A à B » FR+EN (11/12/2026, passage de 7 h 47) : Strasbourg → Obernai en train.
# Sources relevées le 11/12/2026 :
#  sncf-connect.com horaires strasbourg/obernai (sam. 12/12/2026 : 21 trajets/j, tous TER directs, 31 min moy., 28 min mini, 5 h 30-22 h 35 ;
#   arrêts Entzheim-Aéroport, Molsheim, (Dorlisheim), Rosheim, (Bischoffsheim) ; le 22 h 35 arrive à 23 h 29 à Obernai Freppel-Gare (54 min)).
#  sncf-connect.com horaires obernai/strasbourg (sam. 12/12 : 21/j, 35 min moy., 29 mini, 5 h 31-21 h 59 ; 21 h 01 et 21 h 59 avec changement à Sélestat, 1 h 10 et 1 h 40).
#  Prix : non affiché → non écrit.
#  tourisme-obernai.fr « Christmas in Obernai » (2026) : marché de Noël 27/11-31/12/2026, dim.-jeu. 10-20 h, ven.-sam. 10-21 h, 24 et 31/12 10-16 h, fermé 25/12 ;
#   45 chalets sur 5 places ; video-mapping « Fenêtres de l'Avent » place du Marché 1-24/12 à 18 h et 19 h ; village de Noël miniature, salle du Beffroi
#   10-19 h (24 et 31/12 10-16 h, fermé 25/12) ; crèches à l'église Saints-Pierre-et-Paul 9-12 h et 14-18 h ; petit train de Noël mer.-dim. 14 h 30-18 h 30,
#   départ église, pas le 25/12 ; commerces ouverts les dimanches 13 et 20/12.
#  garesetconnexions.sncf : gare place de la Gare, quais accessibles du premier au dernier train, 2 ascenseurs.
#  Service annuel SNCF : les horaires changent le dimanche 13/12/2026.
import sys,re; sys.path.insert(0,'/tmp/g')
from winter_gen import build
N='\xa0'
SVG='<svg class="bk__i" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 8a2 2 0 0 0 2-2h14a2 2 0 0 0 2 2v2a2 2 0 0 0 0 4v2a2 2 0 0 0-2 2H5a2 2 0 0 0-2-2v-2a2 2 0 0 0 0-4z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="M14 7v10" stroke="currentColor" stroke-width="2" stroke-dasharray="2 2"/></svg>'
def card_from(l, page, keys, tag, title, desc, labels):
    """Carte construite avec des liens partenaires DÉJÀ présents sur la page du lieu."""
    root=('/home/claude/clicandsite-guide/' if l=='fr' else '/home/claude/clicandsite-guide-en/')
    src=open(root+page+'/index.html').read()
    links=sorted(set(re.findall(r'href="(https://www\.(?:viator|getyourguide)\.[^"]+)"',src)))
    us=[[x for x in links if k in x][0] for k in keys]
    fix=lambda u: re.sub(r'(cmp|campaign)=clicandsite-(fr|en)-[a-z0-9-]+',lambda m:m.group(1)+'=clicandsite-%s-%s'%(l,tag),u)
    btn=''
    for u,lab in zip(us,labels):
        cls='gyg' if 'getyourguide' in u else 'via'
        btn+=f'<a class="bk bk--{cls}" href="{fix(u)}" rel="sponsored nofollow noopener" target="_blank">{SVG if cls=="gyg" else ""}{lab}</a>'
    return f'<li class="act">\n  <h3 class="act__t">{title}</h3><p class="act__d">{desc}</p>\n  <p class="act__btns">{btn}</p>\n</li>'
def T(s):  # typographie FR : espace insécable avant : ; ? !
    return re.sub(r' ([:;?!])(?=[\s<]|$)', N+r'\1', s)

def body(l):
    if l=='fr':
        O='../../alsace/obernai/'; S='../../alsace/strasbourg/'
        return T(
 f'<p><a href="{O}">Obernai</a> est à une demi-heure de <a href="{S}">Strasbourg</a> en TER direct. En décembre, c’est l’échappée idéale pour voir un marché de Noël plus calme que celui de Strasbourg, ouvert jusqu’au 31{N}décembre. Voici les trains, les derniers retours et les horaires du Noël d’Obernai.</p>'
 f'\n<h2>Les trains en un coup d’œil</h2><table class="tbl"><thead><tr><th>Sens</th><th>Trajets par jour</th><th>Durée</th><th>Premier / dernier départ</th></tr></thead><tbody>'
 f'<tr><td>Strasbourg → Obernai</td><td>21, tous directs</td><td>28{N}min au plus vite, 31 en moyenne</td><td>5{N}h{N}30 / 22{N}h{N}35</td></tr>'
 f'<tr><td>Obernai → Strasbourg</td><td>21</td><td>29{N}min au plus vite, 35 en moyenne</td><td>5{N}h{N}31 / 21{N}h{N}59</td></tr></tbody></table>'
 f'<p>Horaires du samedi 12 décembre 2026 sur SNCF Connect. Ce sont des TER qui s’arrêtent notamment à Entzheim-Aéroport, Molsheim et Rosheim.</p>'
 f'\n<h2>Bon à savoir avant de partir</h2><ul>'
 f'<li><strong>Le retour du soir{N}:</strong> le dernier train direct d’Obernai vers Strasbourg part avant 21{N}h. Les départs de 21{N}h{N}01 et 21{N}h{N}59 demandent un changement à Sélestat et mettent 1{N}h{N}10 et 1{N}h{N}40. Pour profiter du marché illuminé sans rentrer trop tard, visez un retour vers 20{N}h.</li>'
 f'<li><strong>Le dernier départ de Strasbourg</strong> (22{N}h{N}35) est plus lent{N}: 54{N}minutes, arrivée à 23{N}h{N}29.</li>'
 f'<li><strong>Prix{N}:</strong> SNCF Connect n’affiche pas de tarif fixe pour ce trajet{N}; regardez le prix du jour au moment de réserver, ou achetez votre billet TER au distributeur.</li>'
 f'<li><strong>Le 13{N}décembre, les horaires changent</strong> avec le nouveau service annuel de la SNCF{N}: vérifiez votre train le jour même.</li>'
 f'<li><strong>Vous arrivez en avion{N}?</strong> Les mêmes TER s’arrêtent à la gare d’Entzheim-Aéroport (voir <a href="../aeroport-de-strasbourg-centre-ville/">comment aller de l’aéroport de Strasbourg au centre</a>).</li></ul>'
 f'\n<h2>Le marché de Noël d’Obernai 2026</h2><table class="tbl"><tbody>'
 f'<tr><td>Dates</td><td>du vendredi 27{N}novembre au jeudi 31{N}décembre 2026</td></tr>'
 f'<tr><td>Horaires</td><td>de 10{N}h à 20{N}h du dimanche au jeudi, de 10{N}h à 21{N}h le vendredi et le samedi{N}; de 10{N}h à 16{N}h le 24 et le 31{N}décembre</td></tr>'
 f'<tr><td>Fermeture</td><td>le 25{N}décembre</td></tr>'
 f'<tr><td>Où</td><td>45 chalets répartis sur cinq places du centre historique</td></tr></tbody></table>'
 f'<p>Contrairement à celui de Strasbourg, qui ferme le 24{N}décembre, le marché d’Obernai reste ouvert entre Noël et le Nouvel An.</p>'
 f'\n<h2>Les autres rendez-vous de Noël</h2><ul>'
 f'<li><strong>Les Fenêtres de l’Avent{N}:</strong> un video-mapping sur la place du Marché, tous les soirs du 1er au 24{N}décembre, à 18{N}h et à 19{N}h.</li>'
 f'<li><strong>Le village de Noël miniature{N}:</strong> salle d’exposition du Beffroi, de 10{N}h à 19{N}h (10{N}h-16{N}h le 24 et le 31{N}décembre, fermé le 25).</li>'
 f'<li><strong>Les crèches de Noël{N}:</strong> église Saints-Pierre-et-Paul, de 9{N}h à 12{N}h et de 14{N}h à 18{N}h, hors offices.</li>'
 f'<li><strong>Le petit train de Noël{N}:</strong> du mercredi au dimanche, départs de 14{N}h{N}30 à 18{N}h{N}30 devant l’église, sauf le 25{N}décembre.</li>'
 f'<li><strong>Les commerces</strong> sont ouverts les dimanches 13 et 20{N}décembre.</li></ul>'
 f'\n<h2>Une demi-journée à Obernai</h2><ul>'
 f'<li><strong>L’après-midi{N}:</strong> la place du Marché, la halle aux blés, le beffroi (la Kapellturm) et la promenade des remparts.</li>'
 f'<li><strong>À la tombée de la nuit{N}:</strong> le video-mapping de 18{N}h sur la place du Marché, puis les chalets illuminés.</li>'
 f'<li><strong>Vers 20{N}h{N}:</strong> retour à Strasbourg en TER direct.</li></ul>'
 f'<p>Vous voulez enchaîner les marchés{N}? Voir <a href="../strasbourg-colmar-train/">comment aller de Strasbourg à Colmar en train</a> et tout le calendrier des <a href="../marches-de-noel-alsace/">marchés de Noël en Alsace</a>. Un jour de pluie{N}? Voir <a href="../que-faire-a-strasbourg-quand-il-pleut/">que faire à Strasbourg quand il pleut</a>.</p>'
 f'\n<p class="maj">Trains relevés le 11{N}décembre 2026 sur SNCF Connect (horaires du 12{N}décembre){N}; les horaires changent avec le service annuel du 13{N}décembre, vérifiez votre train le jour même. Dates et horaires du Noël d’Obernai relevés le 11{N}décembre 2026 sur le site de l’office de tourisme d’Obernai.</p>')
    O='../../alsace/obernai/'; S='../../alsace/strasbourg/'
    return (
 f'<p><a href="{O}">Obernai</a> is half an hour from <a href="{S}">Strasbourg</a> on a direct TER train. In December it makes the perfect escape to a Christmas market calmer than Strasbourg’s, open until 31 December. Here are the trains, the last trains back and the times of Christmas in Obernai.</p>'
 '\n<h2>Trains at a glance</h2><table class="tbl"><thead><tr><th>Direction</th><th>Journeys a day</th><th>Journey time</th><th>First / last departure</th></tr></thead><tbody>'
 '<tr><td>Strasbourg → Obernai</td><td>21, all direct</td><td>28 min at the fastest, 31 on average</td><td>5.30 am / 10.35 pm</td></tr>'
 '<tr><td>Obernai → Strasbourg</td><td>21</td><td>29 min at the fastest, 35 on average</td><td>5.31 am / 9.59 pm</td></tr></tbody></table>'
 '<p>Timetable for Saturday 12 December 2026 on SNCF Connect. These are TER trains stopping at Entzheim-Airport, Molsheim and Rosheim, among others.</p>'
 '\n<h2>Good to know before you go</h2><ul>'
 '<li><strong>Coming back in the evening:</strong> the last direct train from Obernai to Strasbourg leaves before 9 pm. The 9.01 pm and 9.59 pm departures involve a change at Sélestat and take 1 h 10 and 1 h 40. To enjoy the lit-up market without getting back too late, aim for a train around 8 pm.</li>'
 '<li><strong>The last departure from Strasbourg</strong> (10.35 pm) is slower: 54 minutes, arriving at 11.29 pm.</li>'
 '<li><strong>Fares:</strong> SNCF Connect shows no fixed fare for this route; check the price of the day when you book, or buy your TER ticket from the machine.</li>'
 '<li><strong>Times change on 13 December</strong> with the new SNCF timetable: check your train on the day.</li>'
 '<li><strong>Arriving by plane?</strong> The same TER trains stop at Entzheim-Airport station (see <a href="../strasbourg-airport-to-city-centre/">how to get from Strasbourg airport to the city centre</a>).</li></ul>'
 '\n<h2>Obernai Christmas market 2026</h2><table class="tbl"><tbody>'
 '<tr><td>Dates</td><td>Friday 27 November to Thursday 31 December 2026</td></tr>'
 '<tr><td>Hours</td><td>10 am to 8 pm Sunday to Thursday, 10 am to 9 pm Friday and Saturday; 10 am to 4 pm on 24 and 31 December</td></tr>'
 '<tr><td>Closed</td><td>25 December</td></tr>'
 '<tr><td>Where</td><td>45 chalets spread over five squares in the old town</td></tr></tbody></table>'
 '<p>Unlike Strasbourg’s market, which closes on 24 December, Obernai’s stays open between Christmas and New Year.</p>'
 '\n<h2>More Christmas events</h2><ul>'
 '<li><strong>The Advent Windows:</strong> a video-mapping show on Place du Marché, every evening from 1 to 24 December, at 6 pm and 7 pm.</li>'
 '<li><strong>Miniature Christmas village:</strong> Belfry exhibition hall, 10 am to 7 pm (10 am-4 pm on 24 and 31 December, closed on the 25th).</li>'
 '<li><strong>Nativity scenes:</strong> Saints Peter and Paul church, 9 am to noon and 2 to 6 pm, except during services.</li>'
 '<li><strong>Christmas tourist train:</strong> Wednesday to Sunday, departures from 2.30 to 6.30 pm in front of the church, except on 25 December.</li>'
 '<li><strong>Shops</strong> are open on Sundays 13 and 20 December.</li></ul>'
 '\n<h2>Half a day in Obernai</h2><ul>'
 '<li><strong>Afternoon:</strong> Place du Marché, the old corn exchange, the belfry (the Kapellturm) and the walk along the ramparts.</li>'
 '<li><strong>At nightfall:</strong> the 6 pm video-mapping on Place du Marché, then the lit-up chalets.</li>'
 '<li><strong>Around 8 pm:</strong> direct TER back to Strasbourg.</li></ul>'
 '<p>Want to see more markets? See <a href="../strasbourg-to-colmar-train/">how to get from Strasbourg to Colmar by train</a>. Rainy day? See <a href="../strasbourg-rainy-day/">what to do in Strasbourg when it rains</a>.</p>'
 '\n<p class="maj">Trains checked on 11 December 2026 on SNCF Connect (timetable for 12 December); times change with the new SNCF timetable on 13 December, so check your train on the day. Obernai Christmas dates and hours checked on 11 December 2026 on the Obernai tourist office website.</p>')

P=dict(photo='obernai', og='obernai', date='2026-12-11', acts=[({'fr':'alsace/strasbourg','en':'alsace/strasbourg'},0)],
 fr=dict(path='idees/strasbourg-obernai-train', home='Accueil', crumbs=[('Idées','idees/')], crumb_last='De Strasbourg à Obernai en train',
  title='De Strasbourg à Obernai en train : horaires et Noël',
  desc='Strasbourg-Obernai en 28 min, 21 TER par jour. Marché de Noël d’Obernai jusqu’au 31 décembre, 10 h-20 h (21 h ven. et sam.), fermé le 25.',
  h1='Comment aller de Strasbourg à Obernai en train',
  lead='Les TER directs, les derniers retours et les horaires du marché de Noël d’Obernai.',
  body=body('fr'), book_lead='Visites d’Obernai, du mont Sainte-Odile et de la route des vins.',
  faq=[('Combien de temps faut-il pour aller de Strasbourg à Obernai en train ?','28 minutes pour le plus rapide, 31 en moyenne. Les 21 trajets du jour sont des TER directs (horaires du 12 décembre 2026).'),
       ('À quelle heure part le dernier train d’Obernai pour Strasbourg ?','Le dernier départ est à 21 h 59, avec un changement à Sélestat (1 h 40 de trajet). Les derniers trains directs partent avant 21 h, d’après SNCF Connect pour le 12 décembre 2026. Les horaires changent le 13 décembre : vérifiez le jour même.'),
       ('Quand a lieu le marché de Noël d’Obernai ?','Du 27 novembre au 31 décembre 2026, de 10 h à 20 h du dimanche au jeudi et de 10 h à 21 h le vendredi et le samedi ; de 10 h à 16 h le 24 et le 31 décembre. Il est fermé le 25 décembre.'),
       ('Le marché de Noël d’Obernai est-il ouvert après Noël ?','Oui, jusqu’au 31 décembre, sauf le 25. C’est l’un des marchés à voir entre Noël et le Nouvel An, quand celui de Strasbourg est fermé.')],
  cards_t='Nos guides d’Alsace', cards=[dict(href='alsace/obernai/',photo='obernai',name='Obernai',txt='La place du Marché et le mont Sainte-Odile.'),dict(href='alsace/strasbourg/',photo='strasbourg',name='Strasbourg',txt='Le plus ancien marché de Noël de France.'),dict(href='alsace/colmar/',photo='colmar',name='Colmar',txt='La Petite Venise et ses marchés de Noël.')]),
 en=dict(path='ideas/strasbourg-to-obernai-train', home='Home', crumbs=[('Ideas','ideas/')], crumb_last='Strasbourg to Obernai by train',
  title='Strasbourg to Obernai by Train: Times and Christmas',
  desc='Strasbourg-Obernai in 28 min, 21 TER trains a day. Obernai Christmas market until 31 December, 10 am-8 pm (9 pm Fri and Sat), closed on the 25th.',
  h1='How to get from Strasbourg to Obernai by train',
  lead='Direct TER trains, the last trains back and the Obernai Christmas market hours.',
  body=body('en'), book_lead='Tours of Obernai, Mont Sainte-Odile and the Wine Route.',
  faq=[('How long is the train from Strasbourg to Obernai?','28 minutes on the fastest, 31 on average. All 21 daily journeys are direct TER trains (timetable for 12 December 2026).'),
       ('What time is the last train from Obernai to Strasbourg?','The last departure is at 9.59 pm, with a change at Sélestat (1 h 40). The last direct trains leave before 9 pm, according to SNCF Connect for 12 December 2026. Times change on 13 December: check on the day.'),
       ('When is the Obernai Christmas market?','From 27 November to 31 December 2026, 10 am to 8 pm Sunday to Thursday and 10 am to 9 pm Friday and Saturday; 10 am to 4 pm on 24 and 31 December. It is closed on 25 December.'),
       ('Is the Obernai Christmas market open after Christmas?','Yes, until 31 December, except on the 25th. It is one of the markets to see between Christmas and New Year, when Strasbourg’s is closed.')],
  cards_t='Our Alsace guides', cards=[dict(href='alsace/obernai/',photo='obernai',name='Obernai',txt='Place du Marché and Mont Sainte-Odile.'),dict(href='alsace/strasbourg/',photo='strasbourg',name='Strasbourg',txt='France’s oldest Christmas market.'),dict(href='alsace/colmar/',photo='colmar',name='Colmar',txt='Little Venice and its Christmas markets.')]))

if __name__=='__main__':
    for l in ('fr','en'):
        P[l]['faq']=[(T(q),T(a)) if l=='fr' else (q,a) for q,a in P[l]['faq']]
        P[l]['title']=T(P[l]['title']) if l=='fr' else P[l]['title']; P[l]['desc']=T(P[l]['desc']) if l=='fr' else P[l]['desc']
        assert len(P[l]['title'])<=58,(l,len(P[l]['title'])); assert len(P[l]['desc'])<=160,(l,len(P[l]['desc']))
        out=build(P,l); print(out)
        c=card_from(l,'alsace/obernai',['d51227-ttd','obernai-l102201'],
            'idees-strasbourg-obernai-train' if l=='fr' else 'ideas-strasbourg-to-obernai-train',
            'Activités à Obernai' if l=='fr' else 'Things to do in Obernai',
            'Visites et excursions autour d’Obernai et du mont Sainte-Odile.' if l=='fr' else 'Tours and trips around Obernai and Mont Sainte-Odile.',
            ['Voir les activités','Billets'] if l=='fr' else ['See activities','Tickets'])
        t=open(out).read(); t=re.sub(r'(<ul class="acts">)(.*?)(</ul>)',lambda m:m.group(1)+c+m.group(2)+m.group(3),t,count=1,flags=re.S); open(out,'w').write(t)
