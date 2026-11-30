"""Nuit du 30/11/2026 : pages proches de la 1re page (gsc_cibles.md).
Faits repris des pages (déjà vérifiés) + Lascaux IV reconfirmé (fiches Dordogne-Périgord Tourisme / OT Sarlat lues le 30/11 :
23 € / 22 € / 15 €, ouvert du 2/11/2026 au 3/01/2027, tarifs 2027 non publiés) ; expo « Venise, la Sérénissime » aux
Carrières des Lumières = 4/03/2022-2/01/2023 (frequence-sud.fr, article du 3/03/2022)."""
import sys, re; sys.path.insert(0,'/tmp/g'); import retitle as R
FR='/home/claude/clicandsite-guide'; EN='/home/claude/clicandsite-guide-en'

def rep(root, path, pairs):
    f=f'{root}/{path}/index.html'; s=open(f).read()
    for a,b in pairs:
        s=s.replace(a,b)
    open(f,'w').write(s)

def maj(path, old_fr, old_en):
    rep(FR,path,[(f'Mis à jour le {old_fr} 2026','Mis à jour le 30 novembre 2026')])
    rep(EN,path,[(f'Updated {old_en} 2026','Updated 30 November 2026')])

# 1. Lascaux (EN « lascaux iv tickets » pos 27)
P='aquitaine/lascaux'
R.apply(FR,P,"Lascaux IV : billets 23 €, réservation et horaires 2026",
 "Lascaux IV à Montignac : billet 23 € dès 13 ans, 15 € de 5 à 12 ans, visite de 2 h sur créneau à réserver, billets jumelés avec Lascaux II et le Thot.",'fr')
R.add_faq(FR,P,"Comment réserver un billet pour Lascaux IV ?",
 "La visite se fait sur créneau horaire : réservez en ligne avant de venir, surtout en été et pendant les vacances scolaires. Le billet coûte 23 € dès 13 ans, 22 € en tarif réduit et 15 € de 5 à 12 ans ; les billets jumelés avec le Thot (26,50 €) ou Lascaux II (29 €) se prennent au même endroit. Lascaux IV reste ouvert pendant les fêtes, sauf le 25 décembre et le 1er janvier ; les tarifs 2027 ne sont pas encore publiés (relevé en novembre 2026).",'fr',after_first=False)
R.apply(EN,P,"Lascaux IV Tickets: €23, Booking and 2026 Opening Hours",
 "Lascaux IV in Montignac: tickets €23 from age 13, €15 for ages 5 to 12, a 2-hour visit on a timed slot to book ahead, joint tickets with Lascaux II and Thot.",'en')
R.add_faq(EN,P,"How do I get Lascaux IV tickets?",
 "Visits run on timed slots, so book online before you go, especially in summer and during French school holidays. Tickets cost €23 from age 13, €22 reduced and €15 for ages 5 to 12; joint tickets with Thot (€26.50) or Lascaux II (€29) are sold in the same place. Lascaux IV stays open over the holidays except 25 December and 1 January; 2027 prices are not published yet (checked in November 2026).",'en',after_first=False)
maj(P,'13 novembre','13 November')

# 2. Baux-de-Provence (EN « expo venise baux de provence » pos 9)
P='provence/baux-de-provence'
R.apply(FR,P,"Les Baux : Carrières des Lumières, Picasso et Frida Kahlo",
 "Les Baux-de-Provence : village perché, château et Carrières des Lumières, avec Picasso et Frida Kahlo jusqu’au 3 janvier 2027, plein tarif 16,50 €.",'fr')
R.add_faq(FR,P,"L’exposition Venise est-elle encore aux Carrières des Lumières ?",
 "Non. « Venise, la Sérénissime » a été présentée aux Carrières des Lumières du 4 mars 2022 au 2 janvier 2023. L’exposition à l’affiche est consacrée à Picasso et Frida Kahlo, jusqu’au 3 janvier 2027 (relevé en novembre 2026).",'fr')
R.apply(EN,P,"Les Baux: Carrières des Lumières, Picasso and Kahlo 2026",
 "Les Baux-de-Provence: the hilltop village, the castle and the Carrières des Lumières, showing Picasso and Frida Kahlo until 3 January 2027, from €16.50.",'en')
R.add_faq(EN,P,"Is the Venice exhibition still on at the Carrières des Lumières?",
 "No. “Venice, the Serenissima” was shown at the Carrières des Lumières from 4 March 2022 to 2 January 2023. The current show is devoted to Picasso and Frida Kahlo, until 3 January 2027 (checked in November 2026).",'en')
maj(P,'12 novembre','12 November')

# 3. Auvers-sur-Oise (EN « is a day trip to auvers-sur-oise from paris worth it » pos 9,5)
P='paris/auvers-sur-oise'
R.apply(FR,P,"Auvers-sur-Oise depuis Paris : la journée Van Gogh",
 "Auvers-sur-Oise à une heure de Paris en train : l’auberge Ravoux et la chambre de Van Gogh, l’église qu’il a peinte, la tombe de Vincent et Théo.",'fr')
R.add_faq(FR,P,"Une excursion à Auvers-sur-Oise depuis Paris vaut-elle le coup ?",
 "Oui, si vous aimez Van Gogh : en une demi-journée, à une heure de Paris en train, vous voyez l’église qu’il a peinte, les champs de blé, la tombe de Vincent et Théo et, de mars à novembre, sa chambre à l’auberge Ravoux. En hiver, l’auberge est fermée mais le village, l’église et le cimetière restent accessibles.",'fr')
R.apply(EN,P,"Auvers-sur-Oise Day Trip from Paris: Van Gogh’s Village",
 "Auvers-sur-Oise, one hour from Paris by train: the Auberge Ravoux and Van Gogh’s room, the church he painted, the grave of Vincent and Theo.",'en')
R.add_faq(EN,P,"Is a day trip to Auvers-sur-Oise from Paris worth it?",
 "Yes, if you love Van Gogh: in half a day, one hour from Paris by train, you see the church he painted, the wheat fields, the grave of Vincent and Theo and, from March to November, his room at the Auberge Ravoux. In winter the inn is closed, but the village, the church and the cemetery are still open.",'en',after_first=False)
maj(P,'12 novembre','12 November')

# 4. Canal Saint-Martin (FR « canal saint martin terrasse » 23,5 ; EN « best walking tour of canal saint-martin in english » 9,5)
P='paris/canal-saint-martin'
R.apply(FR,P,"Canal Saint-Martin : écluses, terrasses et croisière",
 "Le canal Saint-Martin à Paris : 9 écluses et passerelles, terrasses des quais de Valmy et Jemmapes, l’Hôtel du Nord et la croisière de 2 h 30 sous la Bastille.",'fr')
R.add_faq(FR,P,"Où boire un verre en terrasse au bord du canal Saint-Martin ?",
 "Sur les quais de Valmy et de Jemmapes, bordés de cafés entre les écluses, et plus au nord autour du bassin de la Villette, avec ses bars au bord de l’eau. L’Hôtel du Nord, quai de Jemmapes, est aujourd’hui un restaurant. Les terrasses s’animent surtout en fin de journée et le dimanche après-midi, quand les quais sont piétons.",'fr',after_first=False)
R.apply(EN,P,"Canal Saint-Martin Walk, Paris: Locks, Cafés and Cruise",
 "Walking the Canal Saint-Martin in Paris: 9 locks and footbridges, cafés on the Quai de Valmy and Quai de Jemmapes, the Hôtel du Nord and the 2.5-hour cruise.",'en')
R.add_faq(EN,P,"How do you walk the Canal Saint-Martin?",
 "Allow two hours on foot. Start from République metro station or the Bassin de la Villette and follow the Quai de Valmy and Quai de Jemmapes past the nine locks and green iron footbridges, the Hôtel du Nord and the cafés. Go on a Sunday afternoon, when the quays are largely pedestrianised.",'en',after_first=False)
maj(P,'12 novembre','12 November')
print('ok')
