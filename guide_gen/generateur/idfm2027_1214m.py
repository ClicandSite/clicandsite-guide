# 14/12/2026 7 h 47 : tarifs Île-de-France Mobilités au 1er janvier 2027 (FAQ, FR+EN)
# Source : iledefrance-mobilites.fr/en/tarifs-titres-de-transport-en-commun (publié le 9/12/2026) : Métro-Train-RER 2,60 € (réduit 1,30 €, 3,40 € par carte bancaire), Bus-Tram 2,10 € (1,05 €), Paris Région <> Aéroports 14,90 € (7,45 €), Navigo Jour 12,60 €, Navigo Semaine 33,40 €, Navigo Mois 93,40 € (toutes zones)
import sys; sys.path.insert(0,'/tmp/g'); import retitle as R
FR='/home/claude/clicandsite-guide'; EN='/home/claude/clicandsite-guide-en'
src_fr=" (grille publiée par Île-de-France Mobilités le 9 décembre 2026, relevée en décembre 2026)"
src_en=" (fares published by Île-de-France Mobilités on 9 December 2026, checked December 2026)"
qf="Les prix changent-ils au 1er janvier 2027 ?"; qe="Do the fares change on 1 January 2027?"
aero_fr="Oui. Le ticket Paris Région <> Aéroports passe de 14 € à 14,90 € (7,45 € en tarif réduit) ; le ticket Métro-Train-RER passe de 2,55 € à 2,60 € et le Navigo Jour de 12,30 € à 12,60 €"+src_fr+"."
aero_en="Yes. The Paris Region <> Airports ticket goes up from €14 to €14.90 (€7.45 reduced fare); the Metro-Train-RER ticket from €2.55 to €2.60 and the Navigo Day pass from €12.30 to €12.60"+src_en+"."
orly_fr="Oui. Le ticket Paris Région <> Aéroports passe de 14 € à 14,90 € (7,45 € en tarif réduit), le ticket Bus-Tram de 2,05 € à 2,10 € et le ticket Métro-Train-RER de 2,55 € à 2,60 €"+src_fr+"."
orly_en="Yes. The Paris Region <> Airports ticket goes up from €14 to €14.90 (€7.45 reduced fare), the Bus-Tram ticket from €2.05 to €2.10 and the Metro-Train-RER ticket from €2.55 to €2.60"+src_en+"."
rer_fr="Oui. Le ticket Métro-Train-RER passe de 2,55 € à 2,60 € (1,30 € en tarif réduit, inchangé), soit 5,20 € l’aller-retour ; payé directement par carte bancaire sans contact, il coûte 3,40 €. Le Navigo Jour passe de 12,30 € à 12,60 €"+src_fr+"."
rer_en="Yes. The Metro-Train-RER ticket goes up from €2.55 to €2.60 (reduced fare unchanged at €1.30), so €5.20 return; paid directly with a contactless bank card it costs €3.40. The Navigo Day pass goes up from €12.30 to €12.60"+src_en+"."
fb_fr="Oui. Le ticket Métro-Train-RER passe de 2,55 € à 2,60 € et le ticket Bus-Tram de 2,05 € à 2,10 €, soit 4,70 € par trajet train + bus ; le Navigo Jour passe de 12,30 € à 12,60 €"+src_fr+"."
fb_en="Yes. The Metro-Train-RER ticket goes up from €2.55 to €2.60 and the Bus-Tram ticket from €2.05 to €2.10, so €4.70 per train + bus journey; the Navigo Day pass goes up from €12.30 to €12.60"+src_en+"."
for p,a in [('idees/aeroport-cdg-roissy-paris',aero_fr),('idees/aeroport-d-orly-paris',orly_fr),('idees/paris-disneyland-rer-a',rer_fr),('idees/paris-versailles-train',rer_fr),('idees/paris-fontainebleau-train',fb_fr)]:
    print(p,R.add_faq(FR,p,qf,a,'fr'))
for p,a in [('ideas/cdg-airport-to-paris',aero_en),('ideas/orly-airport-to-paris',orly_en),('ideas/paris-to-disneyland-rer-a',rer_en),('ideas/paris-to-versailles-train',rer_en),('ideas/paris-to-fontainebleau-train',fb_en)]:
    print(p,R.add_faq(EN,p,qe,a,'en'))
