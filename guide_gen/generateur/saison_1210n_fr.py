# Saison 10/12/2026 (1 h 47) : N'PY (màj 9/12 8 h 10) — Grand Tourmalet ouvre le 19/12, Peyragudes reportée au 12/12, Cauterets reportée sans date ; Les Angles : pas d'ouverture du ski établie (guide-ski 9/12, site forfait : luge + télécabine seulement 5-7/12)
import re,glob,sys
N='\xa0'
def rx(old):
    return re.compile(''.join('[ \xa0 ]' if c==' ' else re.escape(c) for c in old))
R=[
("Le Grand Tourmalet reporte son ouverture après le 12 décembre.", f"Le Grand Tourmalet ouvre le 19{N}décembre 2026."),
("Cauterets ouvre dès le 27 novembre 2026.", "Cauterets a reporté son ouverture, faute de neige."),
("Cauterets dès le 27 novembre, Font-Romeu le 4 décembre, Peyragudes le 12 ; Saint-Lary et Tourmalet reportés.", f"Font-Romeu ouvert, Peyragudes le 12{N}décembre, Tourmalet le 19{N}; Cauterets et Saint-Lary reportés."),
("Pour la saison 2026-2027, Cauterets ouvre parmi les premières, dès le 27 novembre, puis Font-Romeu le 4 décembre et Peyragudes le 12 décembre ; Saint-Lary et le Grand Tourmalet ont reporté leur ouverture, faute de neige (relevé le 4 décembre 2026).",
 f"Pour la saison 2026-2027, Font-Romeu a ouvert le 4{N}décembre ; Peyragudes vise le 12{N}décembre et le Grand Tourmalet le 19{N}décembre, après des reports faute de neige ; Cauterets et Saint-Lary n’ont pas encore de nouvelle date (relevé le 10{N}décembre 2026)."),
("Pour skier le plus tôt possible, Cauterets ouvre dès le 27 novembre et reste ouvert jusqu’au 18 avril.", f"Pour skier tard en saison, Cauterets reste ouvert jusqu’au 18{N}avril (ouverture 2026 reportée faute de neige)."),
("<td>27 nov. – 18 avr.</td>", "<td>Reportée – 18 avr.</td>"),
("<td>27 nov.</td>", "<td>Reportée</td>"),
# Cauterets
("Le Cirque du Lys à Cauterets ouvre le 27 novembre 2026, jusqu’au 18 avril 2027.", f"Cauterets : ouverture du Cirque du Lys reportée faute de neige, saison jusqu’au 18{N}avril 2027."),
("Le Cirque du Lys ouvre le 27 novembre 2026, sous réserve d’enneigement, jusqu’au 18 avril 2027.", f"L’ouverture du Cirque du Lys est reportée faute de neige ; au 9{N}décembre 2026, aucune nouvelle date n’est annoncée. Fermeture prévue le 18{N}avril 2027."),
("Pour 2026-2027, le Cirque du Lys ouvre dès le 27 novembre 2026, juste après Luz-Ardiden, et la saison est prévue jusqu’au 18 avril 2027.", f"Pour 2026-2027, l’ouverture du Cirque du Lys est reportée faute de neige : au 9{N}décembre 2026, la station n’annonce pas de nouvelle date (relevé sur le site de N’PY). La saison est prévue jusqu’au 18{N}avril 2027."),
("Cirque du Lys ouvert du 27 novembre 2026 au 18 avril 2027, sous réserve d’enneigement.", f"ouverture du Cirque du Lys reportée faute de neige (pas de nouvelle date au 9{N}décembre 2026), fermeture prévue le 18{N}avril 2027."),
("Profitez de l’ouverture précoce fin novembre pour skier avant tout le monde.", "Avant de partir en décembre, vérifiez la date d’ouverture sur le site de la station : elle a été reportée faute de neige."),
# Peyragudes
("Peyragudes ouvre le 12 décembre 2026 (préouverture du 5 au 9) jusqu’au 29 mars 2027.", f"Peyragudes : ouverture reportée au 12{N}décembre 2026, jusqu’au 29{N}mars 2027."),
("Pour 2026-2027, Peyragudes prévoit une préouverture du 5 au 9 décembre 2026, puis l’ouverture complète du 12 décembre 2026 au 29 mars 2027, selon l’enneigement.", f"Pour 2026-2027, la préouverture prévue début décembre a été annulée faute de neige : Peyragudes vise désormais le 12{N}décembre 2026, jusqu’au 29{N}mars 2027, selon l’enneigement (relevé le 9{N}décembre 2026)."),
("préouverture du 5 au 9 décembre 2026, puis ouverture du 12 décembre 2026 au 29 mars 2027, de 9 h à 17 h.", f"ouverture reportée au 12{N}décembre 2026 faute de neige, jusqu’au 29{N}mars 2027, de 9{N}h à 17{N}h."),
("Préouverture du 5 au 9 décembre 2026, puis ouverture du 12 décembre 2026 au 29 mars 2027, sous réserve d’enneigement.", f"Le 12{N}décembre 2026 (ouverture reportée faute de neige), jusqu’au 29{N}mars 2027, sous réserve d’enneigement."),
("12 décembre 2026 (préouverture 5-9 décembre)", f"12{N}décembre 2026 (après report)"),
# Tourmalet
("Grand Tourmalet (La Mongie, Barèges) : ouverture reportée après le 12 décembre 2026, faute de neige.", f"Grand Tourmalet (La Mongie, Barèges) : ouverture le 19{N}décembre 2026, après un report faute de neige."),
("La Mongie fait partie du Grand Tourmalet, dont l’ouverture, prévue le 5 décembre 2026, est reportée après le 12 décembre faute de neige ; fermeture prévue le 29 mars 2027.", f"La Mongie fait partie du Grand Tourmalet, dont l’ouverture, prévue le 5{N}décembre 2026, est reportée au 19{N}décembre faute de neige ; fermeture prévue le 29{N}mars 2027."),
("L’ouverture, prévue le 5 décembre 2026, est reportée après le 12 décembre faute de neige ; aucune nouvelle date n’est encore annoncée. Fermeture prévue le 29 mars 2027.", f"Le 19{N}décembre 2026 : l’ouverture, prévue le 5{N}décembre, a été reportée faute de neige (date confirmée par N’PY au 9{N}décembre). Fermeture prévue le 29{N}mars 2027."),
("Pour 2026-2027, l’ouverture prévue le 5 décembre 2026 est reportée après le 12 décembre, faute de neige (relevé le 4 décembre 2026) ;", f"Pour 2026-2027, l’ouverture prévue le 5{N}décembre 2026 est reportée au 19{N}décembre, faute de neige (relevé le 9{N}décembre 2026) ;"),
("Reportée après le 12 décembre", f"19{N}décembre 2026 (après report)"),
("ouverture de Barèges et La Mongie reportée après le 12 décembre 2026, faute de neige ;", f"ouverture de Barèges et La Mongie reportée au 19{N}décembre 2026, faute de neige ;"),
# stations-de-ski-ouvertes
('<a href="../../pyrenees/cauterets/"><strong>Cauterets</strong></a> et Les Angles : les premières des Pyrénées, depuis le 27 novembre.', f'Dans les Pyrénées, <a href="../../pyrenees/font-romeu/"><strong>Font-Romeu</strong></a> est ouverte (voir plus bas) ; <a href="../../pyrenees/cauterets/"><strong>Cauterets</strong></a> a reporté son ouverture faute de neige, sans nouvelle date au 9{N}décembre.'),
("ainsi que Cauterets, Les Angles et Font-Romeu dans les Pyrénées. Avoriaz ouvre le 11 décembre ; La Plagne, Valloire, Les Orres et Peyragudes le 12 décembre. Saint-Lary et le Grand Tourmalet ont reporté leur ouverture.",
 f"ainsi que Font-Romeu dans les Pyrénées. Avoriaz ouvre le 11{N}décembre ; La Plagne, Valloire, Les Orres et Peyragudes le 12{N}décembre ; le Grand Tourmalet le 19{N}décembre. Saint-Lary et Cauterets ont reporté leur ouverture sans nouvelle date."),
("et le Grand Tourmalet (La Mongie, Barèges) celle du 5 décembre, pas avant le 13 décembre. Les Orres visent le 12 décembre.", f"et le Grand Tourmalet (La Mongie, Barèges) celle du 5{N}décembre, désormais prévue le 19{N}décembre. Cauterets a aussi reporté son ouverture, sans nouvelle date au 9{N}décembre. Peyragudes et Les Orres visent le 12{N}décembre."),
("Ouverture complète après une préouverture du 5 au 9 décembre.", "Ouverture reportée à cette date faute de neige."),
("Ouverture du 5 décembre reportée, pas avant le 13 décembre.", f"Ouverture du 5{N}décembre reportée au 19{N}décembre."),
('(nouvelle date à venir) et <a href="../../pyrenees/grand-tourmalet/"><strong>le Grand Tourmalet</strong></a> (pas avant le 13 décembre) : aucune nouvelle date annoncée au 8 décembre. Relevé le 8 décembre 2026',
 f'et <a href="../../pyrenees/cauterets/"><strong>Cauterets</strong></a> : aucune nouvelle date annoncée au 9{N}décembre ; <a href="../../pyrenees/grand-tourmalet/"><strong>le Grand Tourmalet</strong></a> ouvrira le 19{N}décembre (N’PY). Relevé le 10{N}décembre 2026'),
# ou-skier-a-noel
("Au 4 décembre 2026, Saint-Lary et le Grand Tourmalet ont reporté leur ouverture faute de neige ; aucune nouvelle date n’est encore fixée.", f"Au 9{N}décembre 2026, Saint-Lary et Cauterets ont reporté leur ouverture faute de neige, sans nouvelle date ; le Grand Tourmalet annonce une ouverture le 19{N}décembre, premier jour des vacances."),
("Début décembre, la neige manque encore dans les Pyrénées : Saint-Lary et le Grand Tourmalet ont reporté leur ouverture.", f"Début décembre, la neige manque encore dans les Pyrénées : Saint-Lary et Cauterets ont reporté leur ouverture, et le Grand Tourmalet l’a repoussée au 19{N}décembre."),
]
root=sys.argv[1]
tot={}
for f in glob.glob(root+'/**/index.html',recursive=True):
    if 'node_modules' in f: continue
    s=open(f).read(); o=s
    for a,b in R:
        s,n=rx(a).subn(lambda m:b,s)
        if n: tot[a[:50]]=tot.get(a[:50],0)+n
    if s!=o: open(f,'w').write(s)
for a,b in R:
    print(tot.get(a[:50],0), a[:70])
