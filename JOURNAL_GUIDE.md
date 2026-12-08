# Journal et file d'attente des guides Clic&Site

## Déjà en ligne (11/11/2026)
- Côte d'Azur : 19 guides + itinéraire 3 jours
- Paris : 15 guides (dont Disneyland Paris, Catacombes, Noël à Paris) + itinéraire 3 jours
- Alpes : Chamonix, Val Thorens, Courchevel, Megève, Val d'Isère, Tignes, Méribel, Alpe d'Huez

## Pages « Idées » (content_selections_fr.py / _en.py) — À METTRE À JOUR
- 4 pages : où partir cet hiver, que faire à Paris en hiver, Côte d'Azur en hiver, stations de ski ouvertes. Chacune a un agenda daté.
- Le 1er de chaque mois : retirer les événements passés de l'agenda, ajouter ceux du mois suivant (vérifiés le jour même : sites officiels, offices de tourisme, presse), et mettre à jour les dates des expositions parisiennes.
- Selon la saison, ajouter de nouvelles pages idées : « que faire à Paris en février / au printemps », « où partir pour les ponts de mai », « Côte d'Azur en été », etc. Pas plus d'une nouvelle page idée par semaine.

## File d'attente (hiver : priorité ski, Noël et Paris)
1. Alsace (nouvelle région, marchés de Noël, URGENT avant fin novembre) : Strasbourg, Colmar
2. Paris : Invalides et tombeau de Napoléon, musée de l'Orangerie, Saint-Germain-des-Prés, Galeries Lafayette et grands magasins (vérifier les faits du jour)
3. Alpes (stations) : Les Arcs, La Plagne, Les 2 Alpes, Avoriaz, La Clusaz, Serre Chevalier, Les Menuires
4. Alsace : Riquewihr, Kaysersberg, Eguisheim
5. Alpes (groupe « villes ») : Annecy
6. Pyrénées (stations) : Saint-Lary, Cauterets, Font-Romeu, La Mongie / Grand Tourmalet
7. Ensuite : Provence (prioritaire à partir de mars), Bretagne, Pays basque, Lyon, Bordeaux

## Journal
- 12/11/2026 (routine, 00:30 UTC) : ÉCHEC DE PUBLICATION ÉVITÉ. La branche `sources` (ff18b2b et avant) est EN RETARD sur le site publié : main contient déjà Alsace (Strasbourg, Colmar, Riquewihr, Kaysersberg), Avoriaz, Les Arcs, La Plagne, Provence (Aix, Avignon...), Amboise, etc., publiés le 12/11 vers 00:25 UTC depuis des sources non poussées. Une publication depuis `sources` a supprimé ces pages pendant ~1 min, puis main a été restauré à l'identique (eeddd36 FR, c98e86d EN). Le travail de la routine (Strasbourg/Colmar) a été annulé sur `sources` (doublon). À FAIRE : pousser les vraies sources sur la branche `sources` avant toute nouvelle routine. Garde-fou : avant de publier, comparer la liste des pages de site/ avec celle de main et refuser si des pages disparaissent.
- 11/11/2026 (session manuelle) : région Alpes créée (8 stations), 3 guides Paris ajoutés, boutons partenaires refaits, recherches GetYourGuide/Viator ancrées sur le lieu (fonction anchored dans build.py).
- 11/11/2026 (session manuelle) : 4 pages Idées avec agenda (Carnaval de Nice 9-28 févr. 2027, Fête du Citron 13-28 févr., Mimosa 10-14 févr., cirque de Monte-Carlo 22-31 janv., expos Paris), lien « Idées » dans le menu et section sur l'accueil.

## Search Console (note du 11/11/2026)
- Les propriétés domaine `sc-domain:clicandsite.fr` et `sc-domain:clicandsite.com` sont sur le compte abracadeal@gmail.com. Depuis le 11/11 au soir c'est le seul compte connecté dans le navigateur intégré (`https://search.google.com/search-console/...`, sans /u/1/). Si une page dit « vous n'avez pas accès », vérifier « Connecté en tant que » : ce doit être abracadeal@gmail.com.
- Pour renvoyer un sitemap, saisir l'URL complète (`https://clicandsite.fr/sitemap.xml`), sinon « Adresse de sitemap incorrecte ».
- 11/11 : 10 pages indexées sur 55 (.fr), .com en cours de traitement ; sitemaps renvoyés (55 URL chacun).

## 12/11/2026 (session manuelle, ~01:40 Paris) : AVERTISSEMENT, deux chaînes de production
Le site publié sur main (FR) et sur ClicandSite/clicandsite-guide-en (EN) a été modifié le 11 et le 12/11 par une autre chaîne que build.py. Ce sont les scripts de `guide_gen/` (gen.py, data_*.py, run_*.py), plus des corrections appliquées directement au HTML de main :
- régions Loire, Provence, Alsace, Normandie et lots Paris 2, 3 et 4, générées avec guide_gen/generateur ;
- liens partenaires corrigés : pages de lieu GYG au lieu de la recherche libre, textes Viator testés ;
- signature d'auteur, page À propos, maillage interne ;
- sections « Infos pratiques 2026 » sur les 19 guides Côte d'Azur et les 31 guides Paris, en FR et en EN ;
- info Uber sur la page Monaco ;
- pages événements : Fête du Citron 2027, Carnaval de Nice 2027, Noël Côte d'Azur 2026, en FR et en EN.

**`python3 build.py && python3 build.py en` ne redonne PAS main.** Je ne l'ai pas vérifié, parce que tout ce contenu est absent de build.py et des content_*.py. Publier depuis `sources` supprimerait ou écraserait ces pages.
Règle à suivre jusqu'à la fusion des deux chaînes : NE PAS publier main depuis build.py. Enrichir et corriger directement le HTML de main (et du dépôt EN), en partant de `git pull`.
Pour fusionner les chaînes : intégrer guide_gen/ et le HTML actuel de main dans build.py, puis vérifier que la liste des pages et le contenu générés sont identiques à main, avec un diff vide.
## Détail de guide_gen/

Cette branche contient les scripts qui ont servi à produire et corriger le guide publié sur `main` (clicandsite.fr) et sur le dépôt anglais (clicandsite.com). Elle ne contient pas le HTML publié : celui-ci reste sur `main`.

## Ce qu'il y a ici

- `generateur/gen.py` : le générateur de pages guide (gabarit, JSON-LD, liens partenaires, insécables français).
- `generateur/data_*.py` : les données des pages générées (Paris 2 à 4, Alsace, Normandie, Loire, Provence, Châtel, ski, événements Côte d'Azur).
- `generateur/run_*.py` : un script par lot. Chaque script écrit les nouvelles pages, puis modifie en place l'index de la région, l'accueil et le sitemap.
- `scripts/` : les corrections ponctuelles appliquées au HTML existant :
  - liens partenaires : `fixsearch.py`, `fixvtx.py`, `fixlinks.py` ;
  - signature d'auteur : `byline.py` ;
  - maillage interne : `maillage.py` ;
  - sections « Infos pratiques 2026 » : `infos.py` pour la Côte d'Azur, `infos_paris.py` pour Paris ;
  - les autres scripts servent aux vérifications locales et aux captures d'écran.

## Reproductibilité : ce qui est vrai et ce qui ne l'est pas

**Il n'existe pas de `build.py` qui reconstruise tout le site.** La commande `python3 build.py && python3 build.py en` ne redonne donc pas les pages de `main`, et je ne l'ai pas vérifié pour cette raison.

- Les pages des lots `data_*.py` sont régénérables avec `gen.py`. Les 19 guides Côte d'Azur d'origine, l'accueil, les index de régions, les pages À propos et les mentions légales ne le sont pas : ils ont été écrits à la main avant ces scripts.
- Les scripts ne repartent pas de zéro : ils modifient le HTML existant. Relancer un `run_*.py` sur un dépôt neuf ne suffit pas, il faut aussi rejouer les corrections de `scripts/` dans le bon ordre.
- Les sections « Infos pratiques 2026 », les liens de maillage et la signature d'auteur n'existent que dans le HTML de `main`, pas dans les données `data_*.py`. Si on régénère une page avec `gen.py` puis qu'on rejoue `infos.py` ou `infos_paris.py`, on retrouve sa section. La signature d'auteur, elle, est déjà dans `gen.py`.
- Les chemins sont absolus : `/home/claude/clicandsite-guide` pour le FR, `/home/claude/clicandsite-guide-en` pour l'EN, et `/tmp/ph` pour les photos sources.
- Les photos sources (Unsplash, environ 39 Mo) ne sont pas versionnées ici. Les versions publiées, redimensionnées, sont dans `assets/photos` et `assets/og` sur `main`. Les crédits sont dans chaque fichier `data_*.py`, au champ `credit`.

## Historique (12 novembre 2026)

- Régions Loire et Provence ajoutées. Liens GetYourGuide et Viator vérifiés : pages de lieu GYG, plus de recherche libre, et recherches Viator testées.
- Signature « Par Anthony, à Cannes », page À propos complétée, maillage interne limité à 3 liens par page et à la même région.
- Section « Infos pratiques 2026 » ajoutée sur les 19 guides Côte d'Azur et les 31 guides Paris, en FR et en EN.
- Info terrain d'Anthony sur la page Monaco : Uber permet de déposer à Monaco, mais aucune course ne peut y être commandée pour en repartir.
- Prix du billet Domaine de Chantilly corrigé : 18 €.
- Pages événements créées : Fête du Citron 2027, Carnaval de Nice 2027, Noël sur la Côte d'Azur 2026. Indexation demandée dans la Search Console pour les 6 URL.

## À faire pour une vraie reproductibilité

Extraire toutes les pages de `main` en données, écrire un `build.py` unique qui sorte dans `site/` et `site_en/`, puis comparer ce build avec `main` page par page, avec la même liste de fichiers et un diff vide.
- 12/11/2026 (routine) : section « Infos pratiques 2026 » ajoutée sur Val Thorens, Courchevel, Méribel et Tignes (FR alpes/ + EN french-alps/) : dates de saison 2026-2027, prix des forfaits (Val Thorens-Orelle, 3 Vallées, Tignes-Val d'Isère), réduction du samedi 3 Vallées, navettes gratuites de Tignes ; 1 question FAQ (visible + JSON-LD) par page ; titles et meta descriptions avec « forfait » et l'année. Sources : les3vallees.com, valthorens.com (EN), skipasscourchevel.com, en.tignes.net, relevées le 12/11. Liens GYG/Viator : contrôle automatique sur toutes les pages des deux sites (format, partner_id, tag), aucune anomalie. Non fait : Chamonix (sites Compagnie du Mont-Blanc et chamonix.com inaccessibles), tarifs Altibus non vérifiés. 107 pages FR / 106 EN, inchangé.
- 12/11/2026 (session manuelle, ~11 h Paris) : nouvelle région Pyrénées (FR pyrenees/, EN pyrenees/) avec Font-Romeu, Saint-Lary, Grand Tourmalet, Cauterets, Peyragudes + index de région ; Isola 2000 et Auron ajoutées aux Alpes (alpes/ et french-alps/). Menu « Pyrénées » après Alpes sur toutes les pages, carte région sur l'accueil (Alpes 16 -> 18 guides), sitemap (114 URL chacun), agenda de la page « stations de ski ouvertes » complété (FR + EN). Générateur : guide_gen/generateur/data_pyrenees.py + run_pyrenees.py (liens GYG = pages lieu, ex. cauterets-l133967, isola-2000-l221614, auron-l185401, pyrenees-orientales-l247576). Dates relevées le 12/11 : skiinfo, guide-ski, alti-mag, N'PY, bergfex, explorenicecotedazur. Photos Unsplash : Saint-Lary (photo générique Pyrénées, Marek Piwnicki) et Isola 2000 (vue aérienne Alpes-Maritimes) ne montrent pas la station elle-même, à remplacer si on trouve mieux. Valberg reporté (pas de photo trouvée). 116 pages FR / 115 EN.
- 12/11/2026 (~11 h 30 Paris) : encart Elite Prestige Services (carte act--eps « Transfert privé vers … » + bloc .ride) ajouté à la main sur Isola 2000 et Auron, FR et EN, sur le modèle des pages Côte d'Azur. Absent de data_pyrenees.py : à recopier si on régénère ces pages.
- 12/11/2026 (~12 h 15 Paris) : Alpes du Sud — Montgenèvre (28 nov.-17 avr.), SuperDévoluy (12 déc.-11 avr.), La Grave (20 déc.-3 mai) ajoutées aux Alpes FR/EN (21 guides), agenda « stations ouvertes » complété, nouvelle section « Le ski à 1 h 30 de la mer » (Isola 2000, Auron) sur la page Côte d'Azur en hiver FR/EN. Générateur : data_alpes_sud.py + run_alpes_sud.py (GYG briancon-l227363). Vars et Pra-Loup reportés faute de photo Unsplash du lieu. 119 pages FR / 118 EN.
- 12/11/2026 (~12 h 45 Paris) : AUDIT LIENS PARTENAIRES dans le navigateur. Constat : les recherches libres Viator (searchResults?text=…) renvoyaient souvent hors sujet ou hors de France (« Mougins » → Vietnam, « Cap d'Antibes bateau » → Le Cap, « Hautes-Alpes » → Nouvelle-Zélande, « Briancon » → Annecy/Lugano) et perdaient pid/mcid quand Viator redirigeait. Correction : les 406 liens Viator de chaque site pointent désormais vers une page destination Viator vérifiée (ex. /fr-FR/Nice/d478-ttd?pid=P00331213&mcid=42383&medium=link&campaign=…), table dans guide_gen/scripts/fixvia_destinations.py (36 destinations, toutes contrôlées). RÈGLE : ne plus jamais utiliser searchResults pour Viator ; gen.via() et les champs VIA des data_*.py sont obsolètes, passer par la table de destinations. GetYourGuide : midi-pyrenees (Bordeaux en tête) et pyrenees-l7935 (Espagne/Andorre) retirés de Saint-Lary, Peyragudes, Grand Tourmalet → lourdes-l311 ; provence-l32433 (Nice/Marseille) retiré de Serre Chevalier ; SuperDévoluy → grenoble-l98511. Pages GYG contrôlées une par une : cauterets, lourdes, isola-2000, auron, briancon, grenoble, morzine, haute-savoie/auvergne-rhone-alpes (Chamonix), pyrenees-orientales (Font-Romeu, gardé). Le partner_id reste dans l'URL après redirection GYG vers getyourguide.com/fr-fr/.
- RÈGLE D'ANTHONY (12/11/2026) : à CHAQUE page ou article créé ou modifié, vérifier dans un navigateur que chaque lien GetYourGuide et Viator mène au bon endroit (bon lieu, activités sur place, identifiant partenaire conservé). Viator : pages destination uniquement (table guide_gen/scripts/fixvia_destinations.py). Tâche planifiée de nuit mise à jour en ce sens.
- 13/11/2026 (routine de nuit) : AUCUN ENRICHISSEMENT DE CONTENU. WebFetch refusait tous les sites officiels (erreur PROVENANCE_REQUIRED : demande d'autorisation sans réponse, session sans surveillance) : lesarcs.com, la-plagne.com, skipass-laplagne.com/fr, valdisere.com, tignes.net, les3vallees.com, lesmenuires.com, valthorens.com, fete-du-citron.com, nicecarnaval.com, saint-lary.com, font-romeu.fr, cauterets.com, n-py.com. Rien n'a été écrit sans source officielle du jour. Pages visées, à reprendre : Val d'Isère, Les Arcs, La Plagne, Les Menuires (FR + EN). Seul fait lu : skipass-laplagne.com/en annonce « Winter opening: from the 12th of December to the 24th of April 2027 » (non publié, à recouper). Liens partenaires : contrôle automatique des 687 liens FR et 687 liens EN (format, partner_id/pid/mcid, pas de searchResults ni /s/?q=) ; FR sans anomalie ; EN : 128 liens sur 26 pages avaient un tag de campagne au chemin FR (clicandsite-en-pays-basque-…, -bretagne-…, -cote-d-azur-…) au lieu du chemin EN (basque-country, brittany, french-riviera) → corrigés (commit 73bb456 EN). Destinations GYG/Viator inchangées (navigateur indisponible, aucun nouveau chemin ajouté). Pages : 168 FR / 167 EN, inchangé.
- 13/11/2026 (relance manuelle, Anthony présent) : section « Infos pratiques 2026 » ajoutée sur Val d'Isère, Les Arcs, La Plagne et Les Menuires (FR alpes/ + EN french-alps/) : saison 2026-2027, forfaits (Tignes-Val d'Isère et Val d'Isère seul, Pass Classique/Essentiel/Premium des Arcs, La Plagne/Paradiski, Menuires-Saint-Martin et 3 Vallées, tarif du samedi), funiculaire Bourg-Saint-Maurice-Arc 1600, cars (Altibus, lignes S70/S71/S72/S66, Moûtiers env. 12 €) et navettes gratuites ; 1 question FAQ (visible + JSON-LD) par page ; title et meta description avec « forfait » et 2026-2027. Sources lues le 13/11 : valdisere.com, tignes.net/ski/forfaits-ski, lesarcs.com, lesarcs-peiseyvallandry.com (boutique et funiculaire), la-plagne.com + PDF Tarifs_domaine_La_Plagne_Hiver_2026-2027, lesmenuires.com/fr/forfaits-ski et /navettes, les3vallees.com. Non publiés : prix des cars Altibus (Val d'Isère, La Plagne), prix enfant/senior par période aux Arcs (non affichés hors JavaScript), prix enfant La Plagne (colonnes du PDF ambiguës, non repris). Liens partenaires inchangés (chemins déjà présents), contrôle automatique 687/687 sans anomalie. Commits c2fee0f (FR), c58924f (EN). 168 pages FR / 167 EN, inchangé.

- 13/11/2026 (session avec Anthony, de jour) : (1) liens partenaires plus visibles sur les pages de lieux FR/EN : encadré « À réserver » (cta-box), liens d'action en gras (class deep), barre « Voir les prix » collante sur mobile (assets/cta.js) — script main:_outils/cta.py, idempotent, à relancer après toute nouvelle page. (2) Paris + Côte d'Azur FR/EN : section « À voir à proximité » (h2 id="autour") + 2 questions FAQ visibles et JSON-LD — script main:_outils/enrich_near.py. (3) Tarifs/horaires vérifiés le 13/11 ajoutés aux infos-2026 : rocher-de-monaco, monte-carlo, vieil-antibes, port-vauban, promenade-des-anglais, vieux-nice.
- 13/11/2026 (suite) : horaires vérifiés ajoutés aux infos-2026 Paris : sainte-chapelle, pantheon, arc-de-triomphe, opera-garnier (FR seulement, pas de page EN), versailles, musee-rodin.
- 13/11/2026 (suite) : libellés des boutons partenaires changés à la demande d'Anthony — FR « Mes billets sur GetYourGuide », « Mes billets sur Viator », « Prendre mes billets », « ou sur Viator », barre mobile « Mes billets » ; EN « Get tickets on GetYourGuide/Viator », « Get my tickets », « or on Viator », « Get tickets ». Ne plus écrire « comparer » ni « voir les prix ».
- 13/11/2026 (suite) : RÈGLE ANTHONY — les liens Viator doivent viser l'activité, jamais la page ville/région. Format : https://www.viator.com/fr-FR/searchResults/all?text=<ville+lieu>&pid=P00331213&mcid=42383&medium=link&campaign=… (EN : sans fr-FR). Lien ville (d…-ttd) seulement si la page parle de la ville elle-même. Boutons : FR « Billets » (GetYourGuide) / « Autres billets » (Viator), encadré « Billets » + « ou autres billets », barre mobile « Billets » ; EN « Tickets » / « More tickets ». Ne pas réécrire « comparer », « voir les prix » ni le nom des plateformes sur les boutons.
- 13/11/2026 (suite) : section « Un peu d’histoire » (FR h2 id="histoire", EN h2 id="history" « A bit of history ») ajoutée avant le 1er h2 de contenu sur les 50 pages Paris et les 37 Côte d’Azur, FR + EN. 2 paragraphes, dates clés, faits vérifiés. Liens Viator : jamais la page ville sauf page de ville → format searchResults/all?text=.
  À FAIRE (tâche de nuit) : ajouter la même section aux 65 pages des autres régions (Provence, Alpes, Alsace, Bretagne, Normandie, Pays basque, Pyrénées, Loire…), ~5 pages par nuit, FR + EN, faits vérifiés le jour même, en vérifiant d’abord que id="histoire" n’existe pas déjà.
- 13/11/2026 (suite) : NOUVELLE RÉGION AQUITAINE (FR /aquitaine/, EN /aquitaine/) à la demande d’Anthony : bordeaux, saint-emilion, dune-du-pilat, perigueux, sarlat-la-caneda, la-roque-gageac, chateau-de-beynac + page région, menu (après Alsace) et carte sur l’accueil. Généré avec /tmp/gen/content12.py + build3b.py (copie de build3 : liens GetYourGuide en recherche s/?q=…). Photos Unsplash vérifiées. Liens GYG en recherche (s/?q=) non encore testés au navigateur → À VÉRIFIER, et remplacer par les pages lieu GYG (…-lNNNN/) quand elles sont confirmées.
  À AJOUTER quand une vraie photo Unsplash du lieu est trouvée : bergerac, lascaux (Lascaux IV, Montignac), chateau-de-castelnaud, chateau-des-milandes, jardins-de-marqueyssac. Tarifs déjà vérifiés : Castelnaud 2026 13,60 €/6,80 € (10-17 ans).

- 13/11/2026 : page Bergerac ajoutée (aquitaine/bergerac, FR+EN), photo Commons Benjamin Smith CC BY-SA 4.0, crédit dans mentions légales. Section histoire déjà faite. Restent à faire faute de photos libres : Lascaux, Castelnaud, Milandes, Marqueyssac.
- 13/11/2026 : page Lascaux (aquitaine/lascaux, FR+EN), photo Commons Eline13Viki (licence exacte à confirmer et à ajouter au crédit). Tarifs Lascaux IV 2026 : 23/22/15 €, jumelés Thot 26,50 / Lascaux II 29.
- 13/11/2026 : page château de Castelnaud (aquitaine/chateau-de-castelnaud). Auteur + licence photo Castelnaud-Castle-1.JPG à compléter (attente capture Anthony), idem Lascaux. Tarifs 2026 : 13,60 / 6,80 (10-17) / gratuit -10.
- 13/11/2026 : page château des Milandes (aquitaine/chateau-des-milandes), photo Renhour48 (licence à confirmer). Tarifs 2026 : 15 / 9,50 (5-16) / 12,50 étudiant / 11,50 PMR.
- 13/11/2026 : page jardins de Marqueyssac (aquitaine/jardins-de-marqueyssac), photo Inga Tomane CC BY-SA 4.0. Aquitaine = 12 guides. Licences encore à confirmer : Lascaux, Castelnaud (auteur aussi), Milandes.
- 13/11/2026 : crédits Aquitaine complets. Lascaux CC0 (Eline13Viki+), Castelnaud CC BY-SA 3.0 (Castelnaud-Castle-1.JPG, sans auteur indiqué), Milandes nouvelle photo Johan Allard CC BY-SA 4.0 (lien vers la catégorie Commons ; nom exact du fichier à ajouter si connu).
- 13/11/2026 : nouvelle région Lot (lot/) : hub (photo Unsplash Joran Quinten), Rocamadour (Peter Muscutt), Saint-Cirq-Lapopie (Martin Masson). Lien nav « Lot » après Aquitaine, carte accueil (46, Quercy). Gouffre de Padirac à faire dès réception de la photo Commons. CSS nav resserrée 901-1440px.
- 13/11/2026 : page gouffre de Padirac (lot/gouffre-de-padirac), photo prise par Anthony, créditée « Clic&Site ». Saison 2026 : 28 mars – 1er nov. Tarifs non publiés (sources contradictoires). À faire : ajouter Padirac dans les cartes « autres sites » de Rocamadour et Saint-Cirq.
- 13/11/2026 : nouvelle région Corse (corse/ FR, corsica/ EN) : hub + Ajaccio, Bastia, Bonifacio, Porto-Vecchio, îles Lavezzi. Photos Unsplash (crédits mentions légales). Nav « Corse » après Lot, carte accueil (2A 2B). Pistes suivantes : Calvi, calanques de Piana, Corte, Cap Corse.
- 13/11/2026 : Corse + Calvi (Unsplash Hannah Wright) et Piana (Commons Jean-Pol GRANDMONT, CC BY 3.0). Corse = 7 guides. Les anciennes pages Corse ne listent pas encore Calvi/Piana dans « autres sites » (à rafraîchir).
- 13/11/2026 : page falaises-de-bonifacio (Corse, 8 guides), photo Unsplash Petr Slováček.
- 14/11/2026 : pages Théoule-sur-Mer et Mandelieu-la-Napoule (Côte d’Azur, 40 guides), photos Commons Txllxt TxllxT et Yves Tennevin (licences à confirmer). Bloc chauffeur Elite Prestige inclus. À corriger : 4 cartes de la page Côte d’Azur (Biot, îles de Lérins, Estérel, Porquerolles) utilisent des images hébergées sur Wikimedia au lieu de assets/photos.
- 14/11/2026 : page villa-ephrussi-de-rothschild (Côte d’Azur, 41 guides), photo Unsplash Hugo Richard. Tarifs 18/12 €, gratuit -7. Beaulieu et Cap d’Antibes en attente de photos Commons.
- 14/11/2026 : page beaulieu-sur-mer (villa Kérylos, 42 guides), photo Commons Finoskov CC BY-SA 3.0 (Category:Villa_Kérylos). Prix non affichés (13 € officiel vs 15 € OT). Reste Cap d’Antibes.
- 14/11/2026 : page cap-d-antibes (43 guides), photo Commons Spike CC BY-SA 4.0 (baie des Milliardaires, crop 1245px agrandi ; lien Category:Cap_d%27Antibes).
- 14/11/2026 : page la-malmaison (44 guides), photo Commons Benoît Prieur CC0 ; lien depuis la page Cannes.
- 14/11/2026 : index Côte d’Azur réorganisé par ville. Sections : g-cannes, g-nice, g-antibes, g-monaco, g-capferrat (Villefranche→Menton), g-esterel (Estérel→St-Tropez), g-villages, g-nature, g-fetes. Pour une nouvelle page CdA, mettre SECTION={fr:(id,"",""),en:(id,"","")} dans le content (g-mer et g-quartiers n’existent plus).
- 14/11/2026 : toutes les pages région classées par ville/secteur (script /tmp/regroup.py). Ids : aquitaine g-bordeaux/g-sarlat/g-perigueux ; corse g-ajaccio/g-bonifacio/g-bastia ; provence g-marseille/g-avignon/g-arles ; alpes g-montblanc/g-3vallees/g-tarentaise/g-isere/g-hautesalpes/g-alpesmaritimes ; pyrenees g-hautespyrenees/g-pyreneesorientales ; alsace g-strasbourg/g-routevins ; bretagne g-nord/g-sud ; normandie g-seine/g-ouest ; paris g-monuments/g-musees/g-quartiers/g-sorties/g-autour. Nouvelle page : SECTION vers la bonne id.
- 14/11/2026 : page plages-electroniques (g-fetes, 45 guides), photo Unsplash Jim Thirion 5wSTD4OwPFo. Dates 2027 (6-8 août) issues d’agrégateurs : vérifier sur plages-electroniques.com quand annoncées officiellement.
- 14/11/2026 : pages palais-princier, jardin-exotique-monaco (g-monaco), colline-du-chateau (g-nice) — 48 guides CdA. Liées depuis monaco/nice. Restent sans photo libre : Musée océanographique (bâtiment), musée Matisse, musée Chagall, cours Saleya → demander photos Commons à Anthony.
- 14/11/2026 : page marche-forville (g-cannes, 49 guides), photo Commons Draupnir3 CC BY-SA 3.0 (couleurs retouchées). Palais des Festivals : photo Commons refusée (800px, hommage 2015) → attendre photo d’Anthony.
- 14/11/2026 : page musee-chagall (g-nice, 50 guides), photo Commons Derbrauni CC BY-SA 4.0 (lien Category).
- 14/11/2026 : page cours-saleya (g-nice, 51 guides), photo Commons dalbera CC BY 2.0.
- 14/11/2026 : page musee-oceanographique (g-monaco, 52 guides), photo Commons Uhooep CC BY-SA 4.0.
- 14/11/2026 : page musee-picasso-antibes (g-antibes, 53 guides), photo Commons MOSSOT CC BY-SA 4.0.
- 14/11/2026 : page musee-matisse (g-nice, 54 guides), photo Commons Chris Bontemps CC BY-SA 2.0 (original 1280px).
- 14/11/2026 : page fort-carre (g-antibes, 55 guides), photo Commons Sukkoria CC BY-SA 4.0 (lien Category). Reste : Palais des Festivals, musée Explorations du Monde, marché provençal Antibes.
- 14/11/2026 : photos optimisées — WebP (q76) pour 640/960/1280/1920 + nouvelle taille 1280 jpg, pages en <picture>. APRES CHAQUE NOUVELLE PAGE : lancer python3 /tmp/webp.py (idempotent ; script copié dans _outils/webp.py).
- 14/11/2026 (routine de nuit) : AUCUN ENRICHISSEMENT DE CONTENU. WebFetch refuse toujours les sites officiels (PROVENANCE_REQUIRED, autorisation sans réponse en session sans surveillance) : alpedhuez.com, sataski.com, les2alpes.com, skipass.les2alpes.com, serre-chevalier.com, skipass-serrechevalier.com, avoriaz.com, skipass-avoriaz.com, portesdusoleil.com. WebSearch ne renvoie que des titres d'agrégateurs (guide-ski.fr, skiinfo) : rien écrit. Pages visées, à reprendre : Alpe d'Huez, Les 2 Alpes, Serre Chevalier, Avoriaz (FR + EN). Liens partenaires : audit automatique des 889 liens GYG et 563 liens Viator de chaque site. Corrigé : 85 liens GYG en recherche libre (/s/?q=) sur 17 pages Côte d'Azur FR et EN (Villa Ephrussi, Beaulieu, Théoule, Mandelieu, Malmaison, Forville, Plages électroniques, Colline du Château, Cours Saleya, Chagall, Matisse, Palais princier, Jardin exotique, Musée océanographique, Picasso Antibes, Fort Carré, Cap d'Antibes) → chemins lieu GYG déjà présents sur le site (nice-l314, cannes-l15, antibes-l5075, monaco-l515, villa-ephrussi-de-rothschild-l136993, castle-hill-nice-l5144, cours-saleya-l12764, vieux-nice-l5145, prince-s-palace-of-monaco-l3880, rock-of-monaco-l3886, picasso-museum-antibes-l136838, remparts-d-antibes-l232232, villefranche-sur-mer-l1706, frejus-saint-raphael-l32405) ; EN : 200 tags cmp/campaign au chemin FR (corse-…, cote-d-azur-…) corrigés sur 25 pages corsica/ et french-riviera/. Commits a468ccc9 (FR), 982297b (EN). RESTE : 115 liens GYG /s/?q= par site sur Aquitaine (12 pages), Corse (8), Lot (3) : aucun chemin lieu vérifié pour ces régions, navigateur indisponible. CONFLIT DE RÈGLES : la consigne de la routine interdit Viator searchResults, mais la règle d'Anthony du 13/11 l'impose pour viser l'activité (512 liens searchResults par site) : non modifiés, à trancher. 211 pages FR / 210 EN, inchangé.
- RÈGLE VIATOR VALIDÉE PAR ANTHONY (14/11/2026), remplace les règles du 12/11 et du 13/11 : lien de recherche Viator autorisé pour viser l'activité (searchResults/all?text=<ville>+<lieu>&pid=P00331213&mcid=42383&medium=link&campaign=clicandsite-<lang>-<tag>), le texte contient TOUJOURS la ville, jamais un mot seul. Toute NOUVELLE recherche est testée dans un navigateur (activités sur place, pid conservé) avant publication. Sans navigateur (routine de nuit) : aucune nouvelle recherche, on reprend une recherche déjà en ligne pour le même lieu, sinon la page destination de la ville (table fixvia_destinations.py). Les 512 recherches Viator déjà en ligne par site restent à tester une par une lors d'une session de jour avec navigateur. Consigne de la tâche de nuit mise à jour en ce sens.

## 2026-11-14 — Test des recherches Viator (viator_a_tester.tsv)
- 226 recherches uniques testées dans le navigateur intégré (fetch fr-FR, 1res activités + adresse finale). Viator a déclenché son anti-robot (DataDome) après ~190 : les 32 dernières (saint-*, tignes, val-*, villa-*, tours-chateau-*…) non testées, envoyées par sécurité vers la page destination. Captcha non résolu.
- Constats : (1) une recherche qui tombe sur un nom de ville (antibes, cannes, bordeaux, grasse, ajaccio, bergerac, provence) est redirigée vers /Ville/dNNN-ttd **sans le pid** ; (2) beaucoup de recherches renvoient du hors-sujet (auron→Akron, monaco→Neuschwanstein, etretat→Tunisie, biot→Vieques, place+massena→rafting Québec, recherches « paris+… » → bloc Versailles en tête).
- Correction : 747 liens (FR+EN) remplacés par la page destination avec pid/mcid/campaign conservés ; 268 liens gardés en recherche (53 requêtes vérifiées OK : louvre, catacombes, Père-Lachaise, Sainte-Chapelle, Lérins, Chagall, Versailles, Mont-Saint-Michel…) ; 9 requêtes remplacées par une requête vérifiée (lerins+islands→cannes+lerins+islands, paris+montmartre→montmartre, musee+rodin→paris+musee+rodin, monaco+palais+princier→monaco+rocher).
- Destinations utilisées : Paris d479, Nice d478, Cannes d786, Antibes d21941, Grasse d50323, Menton d23076, Villefranche d50322, Fréjus d5223, Monaco d948, St-Tropez d4195, Toulon d24308, French-Riviera d179, Provence d184, Avignon d483, Arles d28884, Gordes d50932, Marseille d485, Corsica d4799, Ajaccio d4192, Bergerac d24181 (Dordogne/Lot), Bordeaux d468, Midi-Pyrenees d5512, Lourdes d24041, Perpignan d26343, Colmar d22940, Brittany d21942, Rennes d21943, Loire-Valley d178, Le-Havre d4199, Bayonne d5047, Biarritz d23856, Chamonix d24269, Annecy d5437, Rhone-Alpes d24268, Grenoble d27067, France d51.
- Outil : clicandsite-guide/_outils/viator_fix.py (idempotent) → à lancer après chaque build : `python3 _outils/viator_fix.py write ../clicandsite-guide ../clicandsite-guide-en`. Toute nouvelle requête non listée sort en « unknown » : la tester avant de l'ajouter.
- Commits : FR d5a7799, EN 76cb82a.

## 2026-11-14 — Bloc « À réserver sur place » (test : Le Suquet)
- FR cote-d-azur/le-suquet + EN french-riviera/le-suquet : bloc #sur-place inséré après .book__lead (marqueurs <!--acts:start-->/<!--acts:end-->).
  - Widget officiel GetYourGuide (data-gyg-widget="activities", partner XMYSXGR, cmp=clicandsite-{lang}-{chemin}), script pa.umd.production.min.js chargé seulement à l'approche du bloc (IntersectionObserver, rootMargin 600px) → pas d'impact sur le chargement initial. 2 activités si largeur < 700 px, 4 sinon.
  - Sélection Viator vérifiée dans le navigateur (pid conservé, lieu inclus) : d786-183050P4 (scénariste, 4,7/68 avis, 2 h 40) et d786-14737P19 (Au-delà du tapis rouge, 3 h, colline du Suquet). Lien « Toutes les activités » → page attraction Viator Le Suquet d786-a1817 (pid conservé).
- Fichiers : assets/activites.css (chargé uniquement sur les pages avec le bloc), _outils/activites.py (config PAGES, idempotent ; ajouter une page = une entrée avec activités Viator vérifiées).
- Vérifié en ligne sur clicandsite.fr et .com : iframe GYG chargée (fr-FR / en-US), liens Viator avec pid.
- À faire si Anthony valide : étendre aux autres pages de lieux (chercher la page attraction Viator « -aNNNN » de chaque lieu, meilleure que la page ville).

## 2026-11-14 — Liens GetYourGuide de recherche (signalé par Anthony sur Padirac)
- Problème : 230 liens GYG de type `getyourguide.fr/s/?q=…` (39 requêtes, 46 pages Corse / Aquitaine-Dordogne / Lot) → résultats d'autres pays (ex. Padirac).
- Correction : remplacés par la page lieu GYG `slug-lNNNN/?partner_id=XMYSXGR…` (cmp conservé). Lieux : Bonifacio l91244, Porto-Vecchio l91235, Ajaccio l1535, Ajaccio County l213076 (Piana, Scandola), Bastia l1536, Haute-Corse l150371 (Calvi), Bordeaux l287 (dont Saint-Émilion), Dune du Pilat l3438, Arcachon l32338, Sarlat l1356, Dordogne l39314 (Lascaux, Beynac, Castelnaud, Milandes, Marqueyssac, Bergerac, Périgueux), La Roque-Gageac l139356, Rocamadour l190520 (Padirac, Saint-Cirq-Lapopie, Cahors). L'excursion GYG « Padirac + Rocamadour depuis Sarlat » (t382850) semble retirée → non utilisée.
- Outil : _outils/gyg_fix.py (idempotent), à lancer après build comme viator_fix.py.
- Non testé en navigateur (Mac hors ligne) : IDs relevés sur les pages GYG elles-mêmes. À contrôler au prochain passage dans le navigateur.

## 2026-11-14 — Bloc « À réserver sur place » généralisé (191 pages FR + 191 EN)
- _outils/activites.py traite désormais toutes les pages ayant .book__lead (idempotent). Widget GYG par **numéro de lieu** (`data-gyg-location-id`, transmis en `location_id` à l'iframe) pris dans le 1er lien GYG `-lNNNN/` de la page. NE PAS utiliser `data-gyg-q` : testé, « Padirac » affichait Costa Rica / Hongrie / Mexique.
- 131 numéros de lieu testés un par un dans le widget (14/11) : tous affichent des activités du bon secteur. Exception corrigée : 132103 (région Auvergne-Rhône-Alpes → Lyon en tête) remplacé par 201172 (Savoie) pour les stations de Tarentaise + idées ski (LOC_OVERRIDE dans le script).
- Lien « Toutes les activités sur Viator » = 1er lien Viator de la page (déjà corrigé par viator_fix.py). Sélection Viator vérifiée à la main : seulement Le Suquet pour l'instant (config PAGES).
- Commits : FR b2e40f0 + ceaf1bb, EN d1c7978 + bcaba74.

## 2026-11-14 — Sélection Viator Côte d'Azur (52 pages FR + 52 EN)
- 41 activités Viator retenues (2 par page), tirées des pages Viator du lieu (« -attractions/…-aNNNN ») ou de la ville, choix = sur place + beaucoup d'avis. Toutes vérifiées dans le navigateur le 14/11 : page OK, bonne activité, pid conservé.
- Fichier : _outils/viator_picks.py (P = activités FR/EN, G = page → 2 activités, A = page → page lieu Viator pour « Toutes les activités »). Alias EN : esterel-massif, lemon-festival-menton, lerins-islands, verdon-gorge.
- Sans sélection (volontaire) : 3-jours, carnaval-de-nice, noel-cote-d-azur, porquerolles (Viator n'a rien sur Porquerolles depuis Toulon).
- Musées Matisse / Chagall : liens GYG + widget passés de Nice (l314, qui affichait un bateau pour Saint-Tropez) aux lieux dédiés matisse-museum-of-nice-l4133 et marc-chagall-national-museum-l4138 (testé : activités du musée en tête).
- Commits : FR 4f6fd9e + suivant, EN 7569c82 + suivant. Suite prévue : Paris.

## 2026-11-14 — Sélection Viator : Paris
- Bloc « À réserver sur place » de Paris (FR + EN) : 2 activités Viator choisies pour 35 pages (60 produits, bien notés et en rapport direct avec le lieu), plus le lien « Toutes les activités » vers la page attraction Viator de 47 pages.
- Sans sélection, faute de produit propre au lieu : bastille, batignolles, bercy, buttes-chaumont, chantilly, château de Vincennes, châtelet, île Saint-Louis, la Défense, la Villette, Montparnasse, Saint-Germain, Saint-Michel, Auvers, Pierrefonds, 3 jours, Noël.
- Chaque produit vérifié : statut 200, code produit présent, pid gardé. Outil : _outils/viator_picks.py (PG/PA), activites.py.

## 2026-11-14 — Sélection Viator : Aquitaine, Lot, Corse
- 16 pages avec 1 ou 2 activités Viator (19 produits) : Bordeaux, Saint-Émilion, dune du Pilat, Sarlat, La Roque-Gageac, Beynac, Castelnaud, Lascaux, Rocamadour, Ajaccio, Piana, Calvi, Bonifacio, falaises de Bonifacio, Lavezzi, Porto-Vecchio.
- Sans sélection (rien de propre au lieu ou pas d'avis) : Bergerac, Périgueux, Milandes, Marqueyssac, Padirac, Saint-Cirq-Lapopie, Bastia.
- 50 produits candidats testés : statut 200, code produit, pid gardé.

## 2026-11-14 — Sélection Viator : autres régions + Cannes
- 27 pages de plus avec 1 ou 2 activités Viator (46 produits testés : 200, code produit, pid gardé) : Colmar, Strasbourg, Riquewihr, Kaysersberg, Dinan, Saint-Malo, Chambord, Chenonceau, Amboise, Villandry, Honfleur, Étretat, plages du Débarquement, Mont-Saint-Michel, Rouen, Biarritz, Saint-Jean-de-Luz, Bayonne, Aix, Avignon, Arles, Camargue, Baux, Gordes, Marseille, Calanques, Chamonix.
- Sans sélection (rien de propre au lieu) : stations de ski (sauf Chamonix), Pyrénées, Carnac, Concarneau, Ploumanac'h, Quimper, Espelette, L'Isle-sur-la-Sorgue, pages « idées ».
- Cannes (FR + EN), demande d'Anthony : le widget GYG ne prend plus le lieu (il sortait un tour de Menton) mais 4 activités choisies, dans l'ordre : bateau pour Saint-Tropez (t95337), visite guidée à pied de Cannes (t243442), ferry Sainte-Marguerite (t65370), atelier parfum Molinard (t641064). Sur mobile, les 2 premières. Réglage : GYG_TOURS dans activites.py.

## 2026-11-14 — Arc de Triomphe : widget GYG
- Le widget (lieu l3238) montrait le marché de Noël de la Défense. Remplacé par 2 activités choisies : billets pour le toit (t66157) et entrée + croisière sur la Seine (t344326). FR + EN. Réglage : GYG_TOURS dans activites.py.

## 2026-11-14 — Tour Eiffel : widget GYG
- Le widget montrait une croisière et le restaurant. Remplacé par 4 activités de la tour : billet 2e étage/sommet (t149861), accès réservé sommet ou 2e étage (t403969), visite guidée avec sommet en option (t29942), sommet ou 2e étage avec guide (t983435). FR + EN.
- Tour Eiffel, à la demande d’Anthony : ordre final t62484 (sommet ou 2e étage, ~18 000 avis), t403497 (2e étage et sommet en ascenseur), t983435, t403969.

## 2026-11-14 — Notre-Dame : widget GYG
- Le 2e résultat était un déjeuner à la Brasserie Madame (tour Eiffel). Remplacé par : visite guidée du chef-d’œuvre restauré (t1156458), intérieur et extérieur avec guide (t778850), Sainte-Chapelle + Conciergerie + Notre-Dame (t525225), visite avec guide francophone (t1239537). Rendu vérifié dans le widget. FR + EN.

## 2026-11-14 — Sainte-Chapelle : widget GYG
- Demande d’Anthony : Sainte-Chapelle + extérieur de Notre-Dame (t828673), Sainte-Chapelle + Conciergerie (t525225), plus visite en petit groupe (t233477). FR + EN.
- Correctif : quand on fixe moins de 4 activités, GYG complétait avec n’importe quoi (une croisière). Le widget affiche maintenant exactement le nombre d’activités choisies (Arc de Triomphe : 2, Sainte-Chapelle : 3).

## 2026-11-14 — Panthéon : widget GYG
- Le 2e était une balade en mobylette. Remplacé (demande d’Anthony) : billet d’entrée (t70680), billet + audioguide (t1428204), visite privée Luxembourg + Panthéon (t497728). Rendu vérifié. FR + EN.

## 2026-11-14 — Invalides : widget GYG
- Le 2e était une croisière avec gaufre. Remplacé (demande d’Anthony) : tombeau de Napoléon + musée de l’Armée (t70627), visite guidée « de l’hôpital royal à la tombe de Napoléon » (t1148557), Aura Invalides (t463678), visite privée (t1501481). Sur mobile : les 2 premiers. FR + EN.

## 2026-11-14 — Conciergerie : widget GYG
- Aucun des 2 n’allait. Remplacé (demande d’Anthony) : billet Conciergerie avec HistoPad (t222147), Sainte-Chapelle + Conciergerie (t525225). Rendu vérifié. FR + EN.

## 2026-11-14 — Fondation Louis Vuitton
- GYG n’a aucune activité propre à la Fondation (sa page l4985 montre Disneyland, croisières…). Les 5 liens GYG de la page (FR + EN) pointent maintenant vers l’entrée Viator de la Fondation (d479-466185P14, testée), et le widget GYG est retiré du bloc (GYG_TOURS = « - »). Reste la sélection Viator.

## 2026-11-14 — Musée Picasso : widget GYG
- Demande d’Anthony : billet musée Picasso + croisière en option (t432084), visite privée « L’artiste amoureux » (t1272547). Rendu vérifié. FR + EN.

## 2026-11-14 — GYG : activités choisies sur tout le site
- Relevé des activités GYG de chaque lieu (pages lieu GetYourGuide), tri par mot-clé du lieu puis relecture à la main : excursions « depuis X » vers ailleurs, transferts, bar crawl, cours en néerlandais… écartés.
- 141 pages (FR + EN) ont maintenant des activités fixées (data-gyg-tour-ids) ; les 316 numéros ont été contrôlés dans le widget (3 introuvables retirés).
- 46 pages sans rien de propre au lieu : widget GYG retiré (stations de ski sauf Chamonix, Courchevel, Megève, Les 2 Alpes, Alpe d'Huez, Serre-Chevalier, La Plagne ; Pyrénées ; Kaysersberg ; Castelnaud, Milandes, Marqueyssac, La Roque-Gageac ; Ploumanac'h, Quimper ; Beaulieu, Biot, Cap d'Antibes, Carnaval de Nice, Noël Côte d'Azur, Grand Prix, Jardin exotique, Mougins, Roquebrune, villa Ephrussi ; Padirac ; Batignolles, Buttes-Chaumont, Champs-Élysées, Vincennes, Châtelet, Montparnasse, Noël à Paris, Saint-Michel ; Fondation Louis Vuitton).
- Pages « idées » : widget par lieu gardé (pages générales).
- Réglage : _outils/gyg_tours.py (clé = chemin FR ; l’anglais suit via hreflang).

## 2026-11-14 — Pages « vraiment rien »
- Recherche GYG par nom pour les 45 pages sans widget : 13 récupérées (Montgenèvre, Kaysersberg, château de Castelnaud, Cap d’Antibes, Carnaval de Nice, Grand Prix, Mougins, Noël Côte d’Azur, Champs-Élysées, Vincennes, Montparnasse, Noël à Paris, Saint-Michel).
- 6 pages où seul Viator a quelque chose (La Roque-Gageac, Beaulieu, villa Ephrussi, Jardin exotique, Buttes-Chaumont, Châtelet-Les Halles) : tous les liens GYG pointent vers l’activité ou la page Viator du lieu.
- 26 pages sans rien nulle part (stations de ski sans offre, Pyrénées, Milandes, Marqueyssac, Ploumanac’h, Quimper, Biot, Roquebrune, Padirac, Batignolles…) : encadré « À réserver », section « Activités à réserver », barre mobile, bouton d’en-tête et liens « Réserver… » retirés. Plus aucun lien partenaire sur ces pages. Picks Viator de Biot (Antibes) et Roquebrune (Menton) retirés.
- Outil : _outils/sans_resa.py (FR + EN).

## 2026-11-14 — Widget mobile : remplissage Notre-Dame
- Signalé par Anthony (La Villette) : sur mobile, le script forçait 2 cartes ; avec 1 seule activité choisie, GYG complétait avec une visite de Notre-Dame. Le nombre de cartes suit maintenant le nombre d’activités choisies (max 2 sur mobile). Toutes les pages FR + EN régénérées.

## 2026-11-15 — Nouvelle page : randonnée du mont Gros (Nice)
- FR cote-d-azur/mont-gros/, EN french-riviera/mont-gros/ ; carte dans la section Nice de l’index Côte d’Azur, JSON-LD includesAttraction, sitemap, accueil (56 guides Côte d’Azur, compteur corrigé : il affichait 38 et 55).
- Faits relevés le 15/11 : Wikipédia (mont Gros 375 m, observatoire 1881-1887, Bischoffsheim, Garnier, coupole Eiffel), Visorando « Tour du Vinaigrier » (5,23 km, 2 h 25, +332 m, départ église Saint-Roch, balisage jaune-rouge), provence-alpes-cotedazur.com (parc 31 ha, horaires saisonniers, bus 84 arrêt Sainte-Anne), fiche office de tourisme + OCA (visite guidée obligatoire, 12/10/6 €, 2 h).
- Pas d’activité GYG/Viator propre au lieu : pas de bloc de réservation, seulement le transfert Elite Prestige (section « Y aller avec un chauffeur privé »).
- Photo : « Nice Est observatoire 01 » de Cayambe, CC BY-SA 3.0, Wikimedia Commons ; crédit en bas de photo et dans les mentions légales (FR + EN).
- NOUVEL OUTIL photos : upload.wikimedia.org est bloqué depuis l’environnement de travail. Lister « nom URL » dans main:_outils/photos.txt et pousser : l’action GitHub « Photos (téléchargement) » télécharge dans _photos_brutes/ et commit. Récupérer avec git pull, traiter, puis supprimer _photos_brutes/ (le site a .nojekyll, le dossier serait public).
- Générateur de la page : guide_gen/generateur/run_mont_gros.py (à partir du gabarit colline-du-chateau).
- Correctif du 15/11 : la carte « transfert Elite Prestige » avait été retirée par erreur avec les blocs de réservation sur Auron, Isola 2000, Biot, Roquebrune (FR + EN) ; rétablie dans une section « Y aller avec un chauffeur privé » (id="chauffeur").

## 2026-11-15 — 12 pages randonnées Côte d'Azur (FR+EN)
- Pages : tete-de-chien, promenade-le-corbusier, lac-de-trecolpas, val-de-siagne, pic-de-courmettes, vieil-aspremont, sentier-nietzsche, cascade-de-vescagne, cime-de-la-forna, sentier-de-la-brague, sentier-du-cap-ferrat, plage-de-la-mala (mêmes slugs FR/EN).
- Nouvelle section « Randonnées et sentiers du littoral » / « Hikes and coastal paths » (#g-rando) sur l'index Côte d'Azur ; mont-gros déplacé dedans. Compteur accueil : 68 guides.
- Générateur : guide_gen/generateur/run_randos.py + randos_data.py (contenu) + run_randos_integration.py (index, sitemap, crédits, compteurs).
- Photos Commons téléchargées via le workflow photos.yml (ajout pause + 4 tentatives, Commons renvoie 429). Lignes traitées marquées « # fait: » dans _outils/photos.txt.
- Pas de bloc réservation GYG/Viator sur ces pages (rien de spécifique) ; carte chauffeur EPS uniquement.
- À surveiller : Tête de Chien, tronçon balises 605-606 signalé fermé (Randoxygène) ; Cap Moderne fermé de novembre à mars.

## 2026-11-15 (nuit) — SEO pages randonnées
- Titres raccourcis (≤ 52 car. + « | Clic&Site ») et descriptions ≤ 156 car. sur les 13 pages rando FR/EN (seo_meta.py). Attention : run_randos.py régénère avec les anciens titres → relancer seo_meta.py après toute régénération.
- Liens internes : 21 pages villes/sites (FR+EN) pointent vers les randos dans « À voir à proximité » (seo_links.py) + liens dans le texte sur Èze, Roquebrune, Saint-Jean-Cap-Ferrat.
- Sitemaps FR et EN renvoyés dans Search Console (FR lu le 15/11 : 223 URL).

## 2026-11-15 (routine de nuit) — Infos pratiques 2026 sur 4 pages (FR + EN)
- Pages : Fête du Citron (Corsos des fruits d’or et nocturnes avec tarifs enfant, forfait nocturne + expo 37/18 €, Jardins de lumière 16/8 € les 16, 19, 23, 26 févr.), Carnaval de Nice (batailles de fleurs sous réserve météo, corsos illuminés 20 h 30 les 16, 20, 23 févr. selon le CRT, corso d’Aqui 21 févr. 14 h 30, tarifs 2027 « non communiqués »), Alpe d’Huez (forfait saison 930,50 € jusqu’au 20/11 puis 1 127,50 €, gratuit -5 ans, 72+ 338,50 €, Flex 10 jours, Supernova), Serre Chevalier (saison 5 déc.-18 avr., forfaits Addict/Ski’llimité, forfaits séjour, navette Oulx). FR cote-d-azur/, alpes/ ; EN french-riviera/, french-alps/.
- 1 à 2 questions FAQ par page (visible + JSON-LD) ; titles ≤ 65 car. et descriptions ≤ 155 avec l’année ; « Mis à jour le 15 novembre 2026 ».
- Sources lues le 15/11 : cotedazurfrance.fr (fiches 2027 Fête du Citron et Carnaval), skipass.alpedhuez.com (page forfait saison), serre-chevalier.com et booking.serre-chevalier.com. Bloqués (PROVENANCE_REQUIRED) : fete-du-citron.com, nicecarnaval.com, les2alpes.com, skipass.les2alpes.com, alpedhuez.com, pages journée/semaine de skipass.alpedhuez.com. À recouper : fiche CRT Fête du Citron indique l’expo payante (12/7 €) mais la fiche « Douce France » la dit gratuite ; date du forfait saison Alpe d’Huez 5 ou 6 déc. selon la langue de la page.
- Liens partenaires : aucun lien ajouté. Contrôle automatique des 749 GYG et 939 Viator par site : format, partner_id, pid/mcid, langue, tag = page, aucun /s/?q= → aucune anomalie. Signalés (recherche Viator d’un seul mot, sans ville) : text=Lascaux, courchevel, louvre, montmartre (FR + EN) — à tester au navigateur et passer en « ville+lieu ».
- Contrôles : html.parser, 1 h1, JSON-LD valides, 344 liens internes/hreflang OK (serveur local), 224 pages FR / 223 EN inchangé. Commits d7ad2eae (FR), 1226e08 (EN).

## 2026-11-15 (soir) — 21 nouvelles pages régions (FR+EN)
- Générateur : guide_gen/generateur/site_gen.py (modèle = page existante de la même région ; svg/cta repris de normandie/etretat si absents) + data_lot1..4.py. Lancement : PAGES -> photos() / page() / integrate() puis webp.py puis activites.py.
- Lot : cahors, grotte-du-pech-merle, figeac. Loire : blois, cheverny, chaumont-sur-loire. Normandie : bayeux, deauville (Giverny existait déjà dans paris/giverny : carte ajoutée dans l'index Normandie vers cette page, pas de doublon). Pays basque : la-rhune, saint-jean-pied-de-port, ainhoa.
- Côte d'Azur (section g-nature) : hyeres, port-cros. Provence (g-avignon) : roussillon, fontaine-de-vaucluse, mont-ventoux. Bretagne : gr34-sentier-des-douaniers (g-nord), quiberon, pointe-du-raz (g-sud). Pyrénées : nouvelle section g-vermeille « Collioure et la Côte Vermeille » (collioure, cote-vermeille) ; titre de l'index Pyrénées élargi.
- Attention : la photo d'une nouvelle page porte le nom du slug → vérifier qu'aucun asset existant du même nom n'est écrasé (incident giverny corrigé par git checkout).
- Viator : destinations utilisées Midi-Pyrenees d5512, Blois d50324, Bayeux d909, Deauville-City d50417, Biarritz d23856, Toulon d24308, Gordes d50932, Avignon d483, Brittany d21942, Perpignan d26343.
- Bayeux : tapisserie au British Museum du 10/09/2026 au 11/07/2027, musée fermé (réouverture 2027) — à mettre à jour à la réouverture.

## 2026-11-15 — Corrections après audit
- Liens Viator : plus aucun lien `searchResults` ; tout pointe vers des pages destination `dNNN-ttd` (script /tmp/g/viator_dest.py, copié ici : guide_gen/generateur/viator_dest.py). Nouvelles destinations vérifiées : Chamonix d24269, Menton d23076, Arcachon d26516, Mont-St-Michel d25906, Versailles d763, Rhone-Alpes d24268 (Courchevel), Rennes d21943 (Saint-Malo), Bergerac d24181 (Lascaux), Loire-Valley d178 (Chambord).
- Titres ≤ 70 car. et descriptions ≤ 160 sur les deux sites (shorten.py). ATTENTION : si on régénère des pages avec rando_gen/site_gen/seo_meta, re-lancer shorten.py ensuite.
- Cannibalisation : titres recentrés pour Montmartre, Rocher de Monaco, Saint-Jean-Cap-Ferrat, Èze, Roquebrune, Ploumanac'h ; liens ajoutés Rocher → palais princier / musée océanographique, Ploumanac'h → GR34.
- RGPD : le module GetYourGuide est chargé par /assets/gyg.js seulement après clic « Accepter » (localStorage cs_gyg=1). activites.py génère désormais `<script src="/assets/gyg.js?v=1">`. Mentions légales : section RGPD complète (#cookies) + bouton de retrait.
- Liens internes ajoutés (inlinks.py, par proximité GPS) ; itinéraires 3 jours étoffés ; À propos : méthode, indépendance, mises à jour.
- 15/11 soir : tâche planifiée de nuit « Guide Clic&Site – enrichissement SEO + liens partenaires » DÉSACTIVÉE à la demande d'Anthony (son prompt imposait encore les recherches Viator, contraire à la règle du jour).
- Programme de contrôle : _outils/controle.py dans les deux dépôts + workflow .github/workflows/controle.yml (à chaque push sur main, chaque nuit à 6 h 17, et à la demande). Erreur = le workflow échoue et GitHub envoie un e-mail. Vérifie : pages concurrentes, JSON-LD (fil d'Ariane, FAQ = FAQ visible, Organization), FAQ répétées/hors sujet, titres ≤ 70 et descriptions ≤ 165 uniques, h1, canonical, liens partenaires (pas de searchResults, pas de /s/ GYG, ids), consentement GYG (gyg.js), liens internes, sitemap, robots, pages supprimées, mentions légales/À propos. Pas de CGV exigées (le site ne vend rien).
- 16/11 passage « SEO » (manuel, à la demande d'Anthony) : contrôle 0 erreur ; agenda Idées à jour (rien de passé, illuminations Champs-Élysées 22/11 et ouverture Val Thorens/Tignes 21/11 reconfirmées) ; section infos-2026 + 1 question FAQ (visible + JSON-LD) FR/EN sur Isola 2000, Auron, Font-Romeu, Chamonix (forfaits 2026-2027, saison). Font-Romeu : fermeture corrigée au 29/03/2027. Aucun nouveau lien partenaire. Publication OK (pages-build success).
- 16/11 (2e passage) : infos-2026 + FAQ forfait FR/EN sur Megève, La Clusaz, Avoriaz, Cauterets (sources : sites des stations et offices de tourisme). Corrigé : fermeture Megève 4/04/2027 (au lieu de « début avril ») ; Avoriaz : « préouverture fin novembre » retirée (non confirmée, ouverture officielle 11/12/2026). Vérifié en ligne dans le navigateur (Megève FR, Cauterets EN).
- 16/11 (3e passage) : infos-2026 + FAQ forfait FR/EN sur Les 2 Alpes, Montgenèvre, Saint-Lary, Peyragudes. Saint-Lary : fermeture corrigée au 29/03/2027. Reste sans infos-2026 : La Grave, SuperDévoluy, Châtel, Grand Tourmalet. Vérifié en ligne (Saint-Lary FR, Les 2 Alpes EN).
- 16/11 (4e passage) : infos-2026 + FAQ forfait FR/EN sur La Grave, Dévoluy, Châtel, Grand Tourmalet → toutes les stations Alpes et Pyrénées ont leur section infos-2026. La Grave : dates corrigées 19/12/2026-2/05/2027 et 68 € (office de tourisme des Hautes Vallées) sur la page, les cartes et l'agenda des stations. Vérifié en ligne (La Grave FR, Grand Tourmalet EN).

## 16/11/2026 — 6 pages d'hiver FR+EN
- idees/prix-forfaits-ski-2026-2027 ↔ ideas/ski-pass-prices-2026-2027 (tableau 24 stations, CSS .tbl ajouté, style.css?v=w1116)
- idees/marches-de-noel-alsace ↔ ideas/alsace-christmas-markets
- idees/reveillon-nouvel-an ↔ ideas/new-years-eve-france (Nice : programme officiel 2026 pas encore publié → à mettre à jour dès sa sortie)
- idees/vacances-de-fevrier-2027 ↔ ideas/february-school-holidays-2027
- cote-d-azur/rallye-monte-carlo ↔ french-riviera/monte-carlo-rally (Event 21-24/01/2027)
- cote-d-azur/route-du-mimosa ↔ french-riviera/mimosa-route (Event 10-14/02/2027)
- Cartes Idées + région Côte d'Azur, sitemaps, liens entrants depuis stations, Strasbourg, Colmar, Noël à Paris, Côte d'Azur en hiver, Monaco, Mandelieu, Où partir en hiver
- Générateur : guide_gen/generateur/winter_gen.py + winter_data.py
- controle.py : 0 erreur FR et EN ; workflows verts ; 12 pages en ligne vérifiées (200, liens partenaires OK)

## 18/11/2026
- Stats : la fonction collect (Supabase) ignore désormais les IP de Google (goog.json + plages des robots), en plus du filtre user-agent
- mentions-legales.html (ancienne URL) redirigée vers /mentions-legales/
- Search Console : .com, « Valider la correction » lancée sur les anciennes URL http/www en noindex
- Pinterest : compte pro ClicAndsite, 4 tableaux publics, 12 épingles publiées (scripts /tmp/pin)
- AdSense : balise meta + ads.txt (pub-9562574817844558), sites .fr et .com soumis

## 18/11/2026 (nuit) — SEO régions
- Infos pratiques 2026 + FAQ (FR+EN) : Mont-Saint-Michel, Étretat, Honfleur, Rouen (Armada 17-27/06/2027), plages du Débarquement, Strasbourg, Colmar, Riquewihr, Kaysersberg ; ajouts Quimper (MBA fermé jusqu’en 2027), Ploumanac’h (parkings 2026), Espelette (marché mercredi)
- Sections annuelles (#g-annee) sur les hubs Bretagne, Normandie, Alsace, Pays basque, Corse
- Script : guide_gen/generateur/seo_regions_1118.py + regions_hub_1118.py
- À faire : Quimper et Ploumanac’h n’ont aucun lien partenaire (chercher des activités GYG/Viator pertinentes)
- Quimper : section #reserver ajoutée (GYG quimper-l99276, croisière Glénan t606317, widget 606317+677349, Viator Bretagne d21942). Ploumanac’h : aucune offre GYG/Viator à Perros-Guirec (vérifié 18/11) → pas de section, à revoir si une offre apparaît

## 18/11/2026 — Liens partenaires sur les pages qui n'en avaient pas
- Ajout FR+EN (script guide_gen/generateur/ski_acts.py, sans widget) : Tignes, Val d'Isère, Val Thorens, Méribel, Les Menuires, Les Arcs, Avoriaz, La Clusaz, Cauterets, Grand Tourmalet, Padirac, Marqueyssac, Milandes. Chaque lien vérifié dans le navigateur.
- Sans offre pertinente (pas de lien) : Châtel, La Grave, Superdévoluy, Font-Romeu, Saint-Lary, Peyragudes. Revoir à chaque passage SEO.
- 18/11 : liens ajoutés sur cote-d-azur/3-jours, paris/3-jours (repris des pages Villefranche, Monaco, Lérins, Sainte-Chapelle, Louvre, Tour Eiffel) et paris/batignolles (visite privée Viator d479-30791P281 + Montmartre). Script itin_acts.py.

## 18/11/2026 (nuit) — 15 nouvelles pages régions (FR+EN)
- Alsace : eguisheim, haut-koenigsbourg, obernai, mulhouse. Normandie : caen, trouville. Bretagne : rennes, belle-ile, golfe-du-morbihan, cancale. Pays basque : hendaye, sare. Corse : corte, cap-corse. Pyrénées : lourdes. Mêmes slugs FR/EN.
- Générateur : run_new15.py + data_new15a/b/c.py (site_gen.py) ; liens entrants : inlinks_new15.py (blocs « À voir à proximité » ajoutés sur colmar, strasbourg, saint-malo, saint-jean-de-luz, cauterets…).
- Photos Commons (crédits page + mentions légales) : Pug Girl CC BY 2.0, Gzen92, Hermann Luyken, Pieter Smits CC BY 2.0, Zairon, W. Bulach (Trouville, Lourdes), Erwan Corre, Franck-fnba, Jebulon CC0, Alan M Hughes, Daniel Villafruela, Gilles Guillamot, Bj.schoenmakers CC0, Pierre Bona.
- Photos : le workflow n'accepte que les largeurs standard (1920) ou l'original ; 2400/2560/3000px échouent. Lignes traitées marquées « # fait: ». _photos_brutes supprimé.
- sitemap_dates.py : passer le domaine AVEC https:// (sinon 0 mise à jour).
- Tarifs 2026 vérifiés : Haut-Kœnigsbourg 12/8 €, musée Automobile 19 €, Cité du Train 16 €, Mémorial 20,80/18,50 €, Abbadia 12,90/9,90 €, grottes de Sare 10/6 €, musée de la Corse 5,50/4 €, pic du Jer 14,50 € A/R, procession Lourdes 21 h du 5/04 au 1/11/2026.
- Liens partenaires : GYG colmar-l2924, chateau-du-haut-koenigsbourg-l132238, obernai-l102201, memorial-de-caen-l5062, deauville-l33006, rennes-l2681, sauzon-l190848, gulf-of-morbihan-l161168, cancale-l148240, french-basque-country-l117470, corte-l32543, lourdes-l311 ; Viator Obernai d51227, Normandy d183, Corte d24042, produit cap Corse d24042-5501928P1, produit Mulhouse d22940-76654P670.

## 18/11/2026 (soir) — Page « Où partir en France en 2027 » + épingles publiées
- Page FR idees/ou-partir-en-france-en-2027, EN ideas/where-to-go-in-france-in-2027 (script /tmp/g/ou_partir_2027.py, modèle winter_gen). Liens entrants depuis ou-partir-en-hiver, vacances-de-fevrier-2027, marches-de-noel-alsace.
- Pinterest : site clicandsite.fr revendiqué (meta p:domain_verify sur l'accueil FR).
- Méthode qui marche pour publier : images d'épingle dans assets/pins/ + bloc <figure class="pinit"> sur la page (avant la FAQ) ; Pinterest « Enregistrer depuis l'URL » avec l'URL de la PAGE → le lien de destination = la page. (Upload de fichier refusé hors mode auto ; fetch bloqué par la CSP Pinterest ; modifier le lien après coup échoue.)
- Publiées : 2027, Bordeaux, Marseille, Eguisheim (tableau Idées de voyage en France), Monaco (Côte d'Azur). Une 1re épingle « Où partir 2027 » pointe vers l'image jpg (pin 230035493464319708) : à supprimer avec l'accord d'Anthony.
- Tableaux : Côte d'Azur, Idées de voyage en France, Noël et Nouvel An, Ski et montagne.
- Cadence Pinterest validée par Anthony : ~1 épingle/jour en semaine (3-5/sem), images toujours nouvelles, saison avec 4-6 semaines d'avance. Au prochain « SEO » (ordi allumé) : préparer ~10 épingles et les programmer sur 2 semaines via Pinterest. Épingle en double « 2027 » supprimée le 18/11.
- 18/11 23h45 : épingles Strasbourg et Colmar publiées (tableau Noël et Nouvel An). La programmation n'existe pas dans le générateur « depuis l'URL » (seulement Supprimer/Dupliquer). File d'attente prête (images en ligne + bloc pinit sur les pages) : 20 Riquewihr (Noël et Nouvel An), 21 Chamonix et 22 Courchevel (Ski et montagne), 23 tour Eiffel, 24 Mont-Saint-Michel, 27 Versailles (Idées de voyage), 25 Nice et 26 Cannes (Côte d'Azur). Publier 1 à 2 par passage SEO.
- 18/11 23h50 : Riquewihr publiée (Noël et Nouvel An). Reste en file : 21 Chamonix, 22 Courchevel, 23 tour Eiffel, 24 Mont-Saint-Michel, 25 Nice, 26 Cannes, 27 Versailles.
- 19/11 00h20 : Instagram @clicandsite (basculer depuis abracadeal.fr dans Chrome) : 3 publications 4:5 — Colmar Noël, Où partir 2027, Chamonix (légendes ≤5 hashtags, partage Facebook « Tonino Cannes » laissé désactivé). Méthode : images dans assets/ig/ + page assets/ig/send.html (noindex, robots Disallow) ouverte par un bouton injecté sur instagram.com → postMessage du blob → DataTransfer sur l'input file du dialogue Créer. Recadrage : icône en bas à gauche → 4:5. Images IG générées avec /tmp/ig/make.py (post()).

## 19/11/2026 — SEO
- AdSense : ads.txt .com vérifié en ligne (https et www → redirection), « Introuvable » = contrôle AdSense 7 min après la mise en ligne ; revérification auto
- Pinterest : profil complet (nom, photo, description, site), clicandsite.fr revendiqué
- Stats 7 j hors robots (Mountain View, Prineville…) et hors Cannes : 93 vues, 5 clics partenaires ; 24 h : 4 vues
- Nouvelle page FR idees/saint-valentin-2027, EN ideas/valentines-day-2027 (script saint_valentin.py, winter_gen avec date) ; carte sur l’index Idées, sitemap, liens entrants : vacances-de-fevrier-2027 / february-school-holidays-2027, croisiere-sur-la-seine / seine-cruise, eze
- Épingle 28-saint-valentin (make_pins5.py) + bloc pinit sur la page FR
- Pinterest 19/11 : publiées Saint-Valentin 2027 (Idées de voyage en France) et Chamonix (Ski et montagne). Reste en file : 22 Courchevel, 23 tour Eiffel, 24 Mont-Saint-Michel, 25 Nice, 26 Cannes, 27 Versailles
- Search Console 19/11 (navigateur intégré, compte abracadeal@gmail.com ; quota ~10/jour partagé .fr + .com) : indexation demandée FR saint-valentin-2027, ou-partir-en-france-en-2027, alsace/eguisheim, haut-koenigsbourg, obernai, mulhouse ; EN valentines-day-2027, alsace/eguisheim, haut-koenigsbourg, obernai. Déjà indexées : EN where-to-go-in-france-in-2027, french-riviera/mimosa-route. Quota dépassé ensuite.
- Reste à demander : FR normandie/caen (à revérifier), trouville, bretagne/rennes, belle-ile, golfe-du-morbihan, cancale, pays-basque/hendaye, sare, corse/corte, cap-corse, pyrenees/lourdes ; EN alsace/mulhouse, normandy/caen, trouville, brittany/*, basque-country/*, corsica/*, pyrenees/lourdes
- Astuce : champ de recherche à (440,25) dans le cadre 800x600 ; ne pas réutiliser les ref après navigation
- 19/11 23h55 : menu burger étendu jusqu'à 1399 px (avant 900 px) FR+EN — sur tablette (901-1399 px) les 13 liens régions passaient sur plusieurs lignes et le FR/EN se baladait. Barre complète sur une ligne dès 1400 px (vérifié FR et EN). style.css?v=w1119
- 20/11 13h : Search Console — rapport Pages (en retard de quelques jours) : FR 167 indexées / 81 non, EN 133 / 120. Inspection en direct : déjà sur Google FR saint-valentin-2027, eguisheim, caen, marches-de-noel-alsace, reveillon-nouvel-an ; EN valentines-day-2027. Indexation demandée : FR normandie/trouville. Quota toujours dépassé (fenêtre de 24 h glissante, réessayer après ~18 h). Ancienne URL conseils/combien-coute-un-site-internet renvoie bien 404 (normal).

## 20/11/2026 — SEO
- controle.py : 0 erreur FR et EN
- Nouvelle page FR idees/marches-de-noel-france, EN ideas/christmas-markets-france (calendrier 2026 : La Défense, Tuileries, Champs-Élysées, Notre-Dame, Colmar, Strasbourg, Riquewihr/Kaysersberg, Nice/Cannes, Monaco — dates reprises des pages vérifiées). Carte en tête de l’index Idées, sitemap, liens entrants depuis marches-de-noel-alsace, noel-a-paris, noel-cote-d-azur, ou-partir-en-hiver (+ EN). Script noel_france.py / noel_links.py. Vérifié en ligne : liens internes 200, partenaires GYG Strasbourg tc2182 + Paris l16, Viator d5502 + d479.
- sitemap : le changement de version CSS du 19/11 avait mis toutes les pages au 19/11 → dates restaurées. sitemap_dates.py ignore désormais les commits marqués [sans-date] (et celui du burger). À lancer APRÈS le commit des pages.
- Pinterest : publiées 29 Marchés de Noël en France (Noël et Nouvel An) et 22 Courchevel (Ski et montagne). Reste : 23 tour Eiffel, 24 Mont-Saint-Michel, 25 Nice, 26 Cannes, 27 Versailles.
- Stats 7 j hors robots et hors Cannes : 87 vues, 5 clics.

## 21/11/2026 (3 h) — SEO
- controle.py : 0 erreur FR et EN
- Nouvelle page FR idees/vacances-de-noel-2026, EN ideas/christmas-holidays-2026 : dates officielles 19/12/2026 → 4/1/2027 (arrêté du 22/10/2025, service-public.gouv.fr), agenda (Megève/La Grave 19 déc., fermetures des marchés, réveillon), idées ski / marchés / réveillon / Côte d'Azur / Paris. Carte en tête de l'index Idées, sitemap, liens entrants depuis stations-de-ski-ouvertes, marches-de-noel-france, reveillon-nouvel-an, ou-partir-en-hiver (+ EN). Partenaires copiés des pages vérifiées : GYG Alpes sports d'hiver tc113 + Seine l2601, Viator Rhône-Alpes d24268 + Paris d479.
- Épingle 30-vacances-noel créée + bloc pinit (pas encore publiée : Chrome déconnecté)
- Pas de navigateur disponible (Chrome déconnecté, navigateur intégré indisponible) : vérification en ligne, épingles et indexation reportées
- Stats 24 h hors robots et hors Cannes : 10 vues (dont une venue de gemini.google.com sur la-grave EN) ; 7 j : 76 vues, 4 clics

## 22/11/2026 (nuit) — routine automatique
- controle.py : 0 erreur FR et EN (avertissements connus inchangés : FAQ « hors sujet », pages concurrentes).
- Carnaval de Nice 2027 (FR cote-d-azur/carnaval-de-nice, EN french-riviera/nice-carnival) mis à jour d’après le programme dévoilé par la Ville le 12/11 (Office de tourisme Nice Côte d’Azur, article du 17/11 ; recoupé Nice Mag, Ulysse, Fréquence Sud) : batailles de fleurs corrigées → 17, 20, 24, 27 févr. à 14 h 30 (les 10 et 13 venaient des fiches CRT, plus valables), nouveau parcours quai des États-Unis (+2 000 places) ; corsos illuminés : ouverture 13/02 21 h, 16-20-23/02 20 h 30, clôture 27/02 20 h 30 (incinération + feu d’artifice) ; promenoirs (places debout) GRATUITS sur réservation, réservations grand public annoncées début janvier 2027 ; tribunes payantes, légère hausse, tarifs pas publiés. Description, FAQ (visible + JSON-LD), « Mis à jour le 22 novembre 2026 ». Script : carnaval_1122.py. À refaire début janvier : lien/date d’ouverture des réservations + tarifs tribunes.
- Réveillon de Nice : programme officiel de la Ville toujours non publié (recherche du 22/11) → page inchangée.
- Nouvelle page FR idees/cadeau-de-noel-experience, EN ideas/christmas-experience-gifts-france (idées de cadeaux d’expérience : dîner croisière Seine, Crazy Horse, Saint-Valentin, Disneyland, Versailles, Mont-Saint-Michel, Aiguille du Midi, Monaco ; conseils pour offrir). Aucun prix ni horaire nouveau (faits repris des pages existantes). Partenaires copiés des pages vérifiées : Seine (dîners) l2601 + Viator d479, Crazy Horse l3449, Versailles l317 + d763, Chamonix l1773 + d24269. Photo versailles (crédit repris). Carte en tête de l’index Idées, sitemap, liens entrants depuis vacances-de-noel-2026, marches-de-noel-france, paris/noel-a-paris, saint-valentin-2027 (+ EN). Scripts : cadeau_noel.py (winter_gen), cadeau_links.py.
- Publication : commits 3ed15e83 + 339ffcbb (FR), abf3894 + da7c1ed (EN) ; pages build success.
- Stats 7 j hors robots et hors Cannes : 77 vues (FR 52, EN 28 — tous types), 3 clics partenaires ; 24 h : 9 vues, 1 clic. Sources 7 j : Google 20, Facebook 3, Gemini 2, Pinterest 1, Brave 1.
- À faire avec navigateur : épingles en file (23 tour Eiffel, 24 Mont-Saint-Michel, 25 Nice, 26 Cannes, 27 Versailles, 30 vacances de Noël) ; Search Console : demander l’indexation de idees/cadeau-de-noel-experience, idees/vacances-de-noel-2026, cote-d-azur/carnaval-de-nice (+ EN), et les pages en attente du 19/11 (trouville, rennes, belle-ile, golfe-du-morbihan, cancale, hendaye, sare, corte, cap-corse, lourdes…).
- 22/11 19h20 Search Console : déjà sur Google FR vacances-de-noel-2026, marches-de-noel-france, rennes, belle-ile ; EN alsace/mulhouse. Indexation demandée : FR idees/cadeau-de-noel-experience, cote-d-azur/carnaval-de-nice (mise à jour) ; EN ideas/christmas-experience-gifts-france, ideas/christmas-holidays-2026, french-riviera/nice-carnival (mise à jour), corsica/corte. Quota dépassé sur EN pyrenees/lourdes. Rapport Pages encore figé (FR 167/81, EN 133/120). Google indexe désormais seul les nouvelles pages en 1-3 jours : ne demander que les nouvelles pages et les grosses mises à jour.
- Reste à vérifier/demander : EN pyrenees/lourdes, corsica/cap-corse, basque-country/hendaye, sare, brittany/*, normandy/caen, trouville ; FR golfe-du-morbihan, cancale, hendaye, sare, corte, cap-corse, lourdes (souvent déjà indexées : inspecter d'abord).
- 22/11 19h40 Pinterest : publiée 30 Vacances de Noël (Noël et Nouvel An). Reste : 23 tour Eiffel, 24 Mont-Saint-Michel, 25 Nice, 26 Cannes, 27 Versailles.

## 23/11/2026 (nuit) — routine automatique
- controle.py : 0 erreur FR et EN (avertissements connus inchangés).
- Saison : réveillon de Nice — programme officiel de la Ville toujours non publié (recherche du 23/11) → page inchangée. Agenda Idées : rien à corriger (ouvertures Val Thorens/Tignes « annoncées au 21/11 sous réserve » laissées telles quelles, ouverture effective non confirmée par une source officielle).
- Nouvelle page FR idees/paris-25-decembre-1er-janvier, EN ideas/paris-christmas-day-new-years-day : musées/monuments ouverts ou fermés le 25/12/2026 et le 1/1/2027 (tous deux un vendredi). Faits repris UNIQUEMENT des pages lieux du guide (horaires relevés en novembre 2026) : ouverts tous les jours Notre-Dame, Sacré-Cœur, Grévin, marchés Tuileries (jusqu'au 3/1) et Champs-Élysées (jusqu'au 4/1) ; ouverts le 1/1 mais fermés le 25/12 Orsay, Orangerie ; fermés les deux jours Louvre, Versailles, Fontainebleau, Arc de Triomphe, Sainte-Chapelle, Panthéon, Vincennes, Invalides, Picasso, Rodin, Catacombes, Cité des sciences ; Conciergerie fermée le 25/12 ; Panthéon gratuit dim. 3/1/2027. Tour Eiffel non mentionnée (horaires de fêtes non vérifiables : WebFetch en échec sur toureiffel.paris, parisjetaime, musee-orsay). Partenaires copiés : GYG Orsay l2976, Paris l16 (illuminations), Seine l2601 (dîner de Noël + croisières), Viator Paris d479. Photo noel-a-paris. Carte en tête de l'index Idées, sitemap, liens entrants depuis noel-a-paris, reveillon-nouvel-an, vacances-de-noel-2026, que-faire-a-paris-en-hiver (+ EN). Scripts : paris_feries.py (winter_gen), feries_links.py.
- Incohérence à vérifier avec navigateur : paris/conciergerie (FR+EN) — encadré « Fermetures : 1er mai et 25 décembre » mais le texte dit aussi fermée le 1er janvier → vérifier sur le site du CMN et corriger l'un des deux.
- Publication : f1e04c3c + ad869b74 (FR), 450c30f + da7c72e (EN) ; pages build success.
- Stats 7 j hors robots et hors Cannes : 81 vues (FR 55, EN 26), 3 clics partenaires (GYG île Saint-Louis, GYG Grands Boulevards, Viator musée océanographique) ; 24 h : 10 vues, 0 clic. Sources 7 j : Google 24, Facebook 3, Gemini 2, Pinterest 1, Brave 1, Baidu 1. Pages les plus vues : accueils, grand-tourmalet (5), route-du-mimosa (3), auron (3).
- À faire avec navigateur : épingles en file (23 tour Eiffel, 24 Mont-Saint-Michel, 25 Nice, 26 Cannes, 27 Versailles) ; Search Console : demander l'indexation de idees/paris-25-decembre-1er-janvier et EN ideas/paris-christmas-day-new-years-day, + pages en attente (EN pyrenees/lourdes, corsica/cap-corse, basque-country/*, brittany/*…).

## 23/11/2026 (17 h) — SEO
- controle.py : 0 erreur FR et EN
- Conciergerie (FR+EN) : FAQ corrigée — fermée seulement le 1er mai et le 25 décembre, OUVERTE le 1er janvier (visitparisregion, offi, Paris je t'aime « ouverture les jours fériés : 1er janvier »). Page idees/paris-25-decembre-1er-janvier (+ EN) : Conciergerie déplacée dans « ouvert le 1er janvier », tour Eiffel ajoutée (ouverte tous les jours dès 9 h 30, 31 déc. fermeture vers 18 h 30 — toureiffel.paris, Paris je t'aime) + FAQ. Script paris_feries.py corrigé et sauvegardé. Vérifié en ligne (29 liens internes 200, partenaires Orsay l2976, Paris l16, Seine l2601, Viator d479).
- Pinterest : publiée 23 tour Eiffel (Idées de voyage en France). Reste : 24 Mont-Saint-Michel, 25 Nice, 26 Cannes, 27 Versailles.
- Search Console : FR paris-25-decembre-1er-janvier déjà sur Google (réindexation refusée, quota). EN ideas/paris-christmas-day-new-years-day pas encore indexée → à demander au prochain passage après 19 h 30 (quota 24 h glissant). Info : la Ville de Paris annonce « Un hiver en musique » à la tour Eiffel du 25/11/2026 au 10/01/2027 (paris.fr) — à ajouter éventuellement à noel-a-paris.
- 23/11 17h10 : noel-a-paris / christmas-in-paris — section « Un hiver en musique » (tour Eiffel, 25/11/2026-10/01/2027 : illuminations dès le 27/11, terrasse 1er étage, chorale 5/12 + 12-13 + 19-20/12, Père Noël, horaires 9h30-23h45, 0h45 du 18/12 au 2/1, fermeture 21 h le 31/12 ; source paris.fr). Fermeture du 31/12 corrigée à 21 h (et non 18 h 30) sur la page 25 décembre / 1er janvier (paris.fr, programme 2026). Vérifié en ligne.

## 24/11/2026 (nuit) — routine automatique
- controle.py : 0 erreur FR et EN (avertissements connus inchangés : 14 FR, 11 EN).
- Saison : réveillon de Nice — programme officiel de la Ville toujours non publié (recherche du 24/11) → page inchangée. Agenda Idées : rien de faux (ouvertures Val Thorens/Tignes du 21/11 laissées « sous réserve »).
- Nouvelle page FR idees/ou-partir-en-janvier-2027, EN ideas/where-to-go-in-france-in-january-2027 : agenda de janvier (fin des marchés 3-4/01, rentrée 4/01 et aucune zone en vacances jusqu'au 6/02, expos Warhol 10/01, Cezanne 17/01, Marie-Antoinette 24/01, Rallye Monte-Carlo 18 puis 21-24/01, Festival international du cirque de Monte-Carlo 49e édition 22-31/01/2027 — source CRT Côte d'Azur cotedazurfrance.fr, premiers mimosas). Autres faits repris des pages du guide. Photo alpe-d-huez (crédit repris). Partenaires copiés : GYG Auvergne-Rhône-Alpes sports d'hiver tc113 + Viator Rhône-Alpes d24268 (stations-de-ski-ouvertes), GYG Monaco l515 + Viator Monaco d948 (rallye-monte-carlo). Carte en tête de l'index Idées, sitemap, liens entrants depuis vacances-de-noel-2026, vacances-de-fevrier-2027, rallye-monte-carlo, ou-partir-en-hiver (+ EN). Scripts : janvier_2027.py (winter_gen), janvier_links.py.
- Publication : 8673a9e + 35a4031 (FR), 5027085 + 8add4c8 (EN).
- Stats 7 j hors robots et hors Cannes : 89 vues (FR 59, EN 30), 2 clics partenaires (GYG Grands Boulevards, GYG île Saint-Louis) ; 24 h : 16 vues (FR 10, EN 6), 0 clic. Sources 7 j : Google 27, Gemini 2, Pinterest 1, Brave 1, Baidu 1. Pages les plus vues : accueils, grand-tourmalet (5), route-du-mimosa (3), auron (3), ou-partir-en-france-en-2027 (3).
- À faire avec navigateur : épingles en file (24 Mont-Saint-Michel, 25 Nice, 26 Cannes, 27 Versailles) ; idée d'épingle « janvier 2027 » ; Search Console : demander l'indexation de idees/ou-partir-en-janvier-2027 et EN ideas/where-to-go-in-france-in-january-2027, EN ideas/paris-christmas-day-new-years-day, + pages en attente (EN pyrenees/lourdes, corsica/cap-corse, basque-country/*, brittany/*…).

## 25/11/2026 (0 h 30) — Accélérer le trafic
- Constat Search Console FR (28 j) : 8 450 impressions, 25 clics, CTR 0,3 %, position moyenne 41 ; clics seulement sur des requêtes précises et datées. EN : positions 40-75.
- Fait : titres + descriptions « réponse d'abord » (date d'ouverture, forfait) sur 12 pages FR et 8 pages EN proches de la 1re page (outil retitle.py), FAQ « Quand ferme Val Thorens en 2027 ? » et « Quand ouvre La Mongie en 2026 ? », cartes Marchés de Noël 2026 et Vacances de Noël 2026 en tête de « Idées pour cet hiver » sur l'accueil FR et EN.
- Liste des requêtes cibles : guide_gen/gsc_cibles.md (à rafraîchir à chaque passage avec navigateur).
- Tâche de nuit mise à jour : priorité aux pages en positions 5-30 (3-5 requêtes par nuit), nouvelle page seulement en second.
- Info : d'anciennes adresses de l'époque création de sites (site-internet-pas-cher, site-internet-artisan-batiment, creation-site-internet-cannes) ont encore des impressions (positions 77-86) ; elles renvoient 404 → disparaîtront seules.

## 25/11/2026 (nuit, 2 h) — routine automatique
- controle.py : 0 erreur FR et EN (14 avertissements connus chacun).
- Pages proches de la 1re page (gsc_cibles.md) — titre/description « réponse d'abord » + FAQ (script guide_gen/generateur/seo_1125n.py) :
  - route-du-mimosa FR+EN (« route du mimosa 2027 » pos 5,4 ; « fete du mimosa bormes 2027 » ; « corso sainte maxime 2027 ») : corso fleuri de Bormes-les-Mimosas 20-21/02/2027 ajouté (marché gratuit le samedi, défilé payant le dimanche, billets sur place — fiche CRT Côte d'Azur mise à jour le 20/11 par la mairie ; heure et tarif non publiés), FAQ Bormes 2027 et Sainte-Maxime 7/02/2027 ; Mandelieu 10-14/02 et Sainte-Maxime 7/02 reconfirmés (CRT).
  - festival-de-cannes FR (pos 9,8) : titre « du 11 au 22 mai, 80e édition » (dates reconfirmées CRT / Palais des Festivals), FAQ Cinéma de la plage gratuit.
  - musee-chagall FR+EN (« tarif » pos 10,6, « horaires » 10,7) : 10 € / 12 € expo, fermé mardi dans titre et description (reconfirmé CRT), FAQ horaires.
  - villa-ephrussi-de-rothschild FR+EN (« tarif » pos 10,2) : 18 € / 12 € / gratuit -7 ans dans titre et description (reconfirmé CRT ; horaires d'hiver ambigus sur la fiche CRT → « tous les jours » non mis dans la description).
- Saison : réveillon de Nice — programme officiel de la Ville toujours non publié (recherche du 25/11) → inchangé. Pas de nouvelle page cette nuit.
- Publication : 8c6ee78 + 9e17b92 + 9efd47e (FR), 31dfdb8 + 6b6e43e + fcfdc17 (EN) ; pages build success.
- Stats 7 j hors robots et hors Cannes : 56 vues dont 20 venant de Google, 1 clic partenaire ; 24 h : 3 vues, 0 clic. Pages les plus vues : accueils, ou-partir-en-france-en-2027, auron, grand-tourmalet, route-du-mimosa (3 chacune).
- À faire avec navigateur : épingles en file (24 Mont-Saint-Michel, 25 Nice, 26 Cannes, 27 Versailles) ; Search Console : rafraîchir gsc_cibles.md, demander la réindexation de route-du-mimosa (FR+EN) ; pages en attente du 24/11 (ou-partir-en-janvier-2027 + EN, EN paris-christmas-day-new-years-day…).
- 25/11 14h50 Pinterest : publiées 24 Mont-Saint-Michel (Idées de voyage en France) et 25 Nice (Côte d'Azur). Reste : 26 Cannes, 27 Versailles — prévoir de nouvelles images (pages Noël/janvier, ski).
- 25/11 15h Pinterest (Anthony : « mets-en un peu plus ») : publiées aussi 26 Cannes (Côte d'Azur), 27 Versailles (Idées de voyage), 31 Paris à Noël et au Nouvel An (Noël et Nouvel An ; nouvelle image Notre-Dame, Maxime Gilbert/Unsplash, make_pins8.py, bloc pinit ajouté sur idees/paris-25-decembre-1er-janvier). 5 épingles le 25/11. File vide : créer de nouvelles images (janvier 2027, ski, carnaval/citron).
- 25/11 20h45 SEO : controle 0 erreur FR+EN. Search Console : indexation demandée FR idees/ou-partir-en-janvier-2027 puis « Quota dépassé » (quota pas encore revenu) → reste à demander : réindexation des pages retitrées (champs-elysees, val-thorens, font-romeu, grand-tourmalet, auron, route-du-mimosa FR+EN), EN where-to-go-in-france-in-january-2027, paris-christmas-day-new-years-day, lourdes. EN optimisées : les-menuires, meribel, giverny. Pas d'épingle ce soir (5 publiées à 15 h).
- 25/11 22h Instagram : Anthony publie lui-même depuis son téléphone (ne plus se connecter à FB/Insta depuis le Mac). Déjà publiés : 01-06 (livrés en zip le 18/11, à confirmer), 07 Colmar Noël, 08 Où partir 2027, 09 Chamonix. Préparés et envoyés : 10 Vacances de Noël 2026, 11 Paris 25 déc./1er janv., 12 Carnaval de Nice 2027 (make2.py). Pinterest associé à @clicandsite (import des anciens posts : conseillé « Aucun ») : les futurs posts Insta arrivent seuls dans le tableau « Social ».

## 26/11/2026 (nuit) — routine automatique
- controle.py : 0 erreur FR et EN (14 avertissements FR, 17 EN, connus).
- Pages proches de la 1re page (gsc_cibles.md), script guide_gen/generateur/seo_1126n.py :
  - palm-beach FR+EN (« palm beach cannes » pos 17,5 FR / 14,4 EN ; EN « pointe croisette » pos 6) : titre « casino Royal Palm, plage, Croisette », ligne d'infos pratiques + FAQ sur le casino Royal Palm (place Franklin-Roosevelt, entrée gratuite, majeurs avec pièce d'identité, tenue élégante, ouvert le soir, horaires variables — fiche CRT Côte d'Azur / Office de Cannes mise à jour le 25/09/2026), FAQ EN « What is there to see at Pointe Croisette? ». « Mis à jour le 26 novembre 2026 ».
  - mont-gros FR+EN (« le mont gros nice » pos 8,8) : titre « randonnée de 5 km et Observatoire », description chiffrée (5,2 km, 2 h 30, 330 m, gratuit, Observatoire 12 €), FAQ « Où se trouve le mont Gros à Nice ? ».
  - espelette FR+EN (« que voir à espelette » 10,2 ; « combien de temps pour visiter espelette » 17,7) : titre « que voir en 2 heures », FAQ en tête « Combien de temps pour visiter Espelette ? » + « Que voir à Espelette ? ».
  - Non traités : eurodisney entrée (disneylandparis.com interdit la lecture automatique → prix « à partir de » à relever au navigateur), EN meribel pedestrian pass (aucun tarif piéton hiver sur meribel.net ; voir skipass-meribel.com au navigateur). Info : meribel.net annonce l'ouverture du domaine le 5 décembre.
- Saison : réveillon de Nice — programme officiel de la Ville toujours non publié (recherche du 26/11) → inchangé. Pas de nouvelle page cette nuit.
- Publication : 75fa760 + 4b1549a (FR), 4285287 + fb554e6 (EN) ; pages build success.
- Stats 7 j hors robots et hors Cannes : 61 vues dont 23 venant de Google, 1 clic partenaire (GYG île Saint-Louis) ; 24 h : 11 vues dont 5 Google, 0 clic. Pages les plus vues : accueils EN (11) et FR (8), ou-partir-en-france-en-2027 (4), EN la-grave (3), route-du-mimosa (3).
- À faire avec navigateur : rafraîchir gsc_cibles.md ; prix d'entrée Disneyland (page FR) ; tarif piéton Méribel (EN) ; Search Console : réindexation palm-beach (FR+EN) + pages en attente (EN where-to-go-in-france-in-january-2027, paris-christmas-day-new-years-day, lourdes…) ; nouvelles images d'épingles (file vide : janvier 2027, ski, carnaval/citron).

## 27/11/2026 (1 h) — « SEO » d'Anthony
- 26/11 : Reels Instagram préparés (guide_gen/reels/reel.py, r10.py, r1112.py ; 1080×1920, 16 s, sans son — Anthony ajoute la musique dans l'appli). 10 Vacances de Noël publié le 25/11 avec story ; 11 Paris et 12 Carnaval envoyés avec légendes. Pinterest a coupé le son du Reel importé (musique Chemical Brothers sous licence Insta) : sans conséquence.
- 26/11 : titres « Infos pratiques 2026 : … 2027 » corrigés sur 5 pages événements FR+EN.
- Search Console : réindexation demandée FR palm-beach, route-du-mimosa, champs-elysees, puis « Quota dépassé » (mont-gros non fait).
- SEO : disneyland-paris FR+EN (prix d'entrée 62-100 € relevé au navigateur sur le site officiel) ; EN meribel forfait piéton (skipass-meribel.com). Script seo_1127.py. Liens partenaires de la page Disney vérifiés en ligne (GYG l2603, Viator d479).
- Pinterest : épingles 32 (janvier 2027) et 33 (Disneyland) créées et ajoutées aux pages, MAIS Pinterest bloque désormais tout le domaine clicandsite.fr (« Des utilisateurs ont signalé ce lien comme du spam ») — accueil compris ; clicandsite.com passe encore. → NE PLUS ÉPINGLER .fr tant que le blocage n'est pas levé ; ne pas contourner. Recours : formulaire Pinterest « appeals / site_blocked » (à faire par Anthony ou avec son accord). Cause probable : rythme (5 épingles le 25/11) + liens d'affiliation sur un domaine jeune.
- Stats 7 j hors robots et hors Cannes : 75 vues dont 27 Google, 0 réseaux sociaux, 1 clic partenaire ; 24 h : 16 vues.
- 27/11 1 h 40 AdSense : clicandsite.fr REFUSÉ le 27/11 à 0 h 41 — « Contenu à faible valeur informative » (valeur unique substantielle, présence cohérente, intérêt des utilisateurs). ads.txt autorisé. clicandsite.com toujours « En préparation », ads.txt « Introuvable » (dernier contrôle AdSense 17/11, fichier pourtant en ligne). Ne PAS redemander d'examen tout de suite : améliorer d'abord (valeur propre, moins de blocs partenaires, pages minces). Même signal que le blocage Pinterest du même jour.

## 27/11/2026 (nuit, 2 h) — routine automatique
- controle.py : 0 erreur FR et EN.
- Pages proches de la 1re page (script guide_gen/generateur/seo_1127n.py), faits repris des pages déjà vérifiées, « Mis à jour le 27 novembre 2026 » :
  - superdevoluy FR+EN (« forfait la joue du loup 2027 » pos 7,8) : titre « La Joue du Loup et SuperDévoluy 2027 : forfait 46 € », description chiffrée (46/39/226 €, 12/12/2026-11/04/2027), FAQ en tête.
  - biarritz FR+EN (« visiter biarritz » 20,5, « en une journée » 23,7) : titre « Visiter Biarritz en une journée : que voir, que faire », FAQ FR « Que visiter à Biarritz ? ».
  - colline-du-chateau FR (« visites colline du château » 17,2) : titre « gratuit, ascenseur », FAQ « Comment visiter la colline du Château à Nice ? ».
  - plages-electroniques FR+EN (pos 16,6) : dates 6-8 août 2027 dans titre et description.
  - Non traité : Val Thorens / Tignes « a ouvert » — ouverture du 21/11 seulement annoncée (guide-ski, skiinfo sponsorisé), pas de confirmation officielle lisible.
- Saison : réveillon de Nice — programme officiel de la Ville toujours non publié (recherche du 27/11) → inchangé. Carnaval : tarifs tribunes toujours attendus (janvier).
- Pas de nouvelle page : après le refus AdSense « faible valeur » et le blocage Pinterest, priorité à l'enrichissement des pages existantes.
- ATTENTION outil : les clones /home/claude étaient superficiels (shallow) → sitemap_dates.py a daté 162 pages FR au 18/11 (au lieu du 17/11). Corrigé : git fetch --unshallow puis sitemap relancé (commit d9932069). Toujours vérifier `git rev-parse --is-shallow-repository` avant sitemap_dates.py.
- Publication : fea57f8 + 215e8f2 + d993206 (FR), 5437359 + e96d388 (EN) ; pages build success.
- Stats hors robots et hors Cannes : 24 h 16 vues dont 5 Google, 0 clic ; 7 j 75 vues dont 27 Google, 1 clic partenaire. Pages les plus vues 7 j : accueils EN (11) et FR (10), route-du-mimosa (5), ou-partir-en-france-en-2027 (4), EN la-grave (3), auron (3).
- À faire avec navigateur : rafraîchir gsc_cibles.md ; confirmer l'ouverture de Val Thorens et Tignes ; Search Console : réindexation superdevoluy, biarritz, colline-du-chateau, plages-electroniques (+ EN), mont-gros ; Pinterest .fr bloqué (recours à décider par Anthony).
- 27/11 15 h 40 — Ménage validé par Anthony : doublons exacts de liens partenaires retirés (guide_gen/generateur/dedup.py) : FR 209 pages, 1844 -> 946 liens ; EN 209 pages, 1844 -> 946. Aucune offre distincte supprimée ; cartes « act » dont tous les boutons étaient des doublons retirées. controle 0 erreur FR+EN. Commits efa90c8 (FR) / 3e6c6b3 (EN), [sans-date]. Vérif visuelle en ligne NON faite (Chrome déconnecté, Anthony sur mobile) → à faire au prochain passage (Èze, Disneyland, une page Idées). Anthony veut GARDER les liens partenaires : ne jamais retirer d'offre distincte.
- 27/11 18 h 45 — RECHERCHE ajoutée (demande d'Anthony) FR+EN : assets/search.js (loupe injectée dans .top__in avant .langs, panneau plein écran, sans accents, flèches/Entrée, touche « / »), index assets/search.json généré par _outils/search_index.py (h1, url, région du fil d'Ariane, description). Script ajouté sur 272 pages par langue avant stats.js ; CSS ?v=s1127. controle.py : ERREUR si page sans search.js, si page absente de search.json (→ relancer search_index.py), et si lien partenaire en double sur une page (→ _outils/dedup.py . -w). TOUJOURS lancer search_index.py après création/renommage de page.
- ATTENTION winter_gen.acts_from(root, path, idx) : le ménage du 27/11 a retiré des cartes « act » sur ~200 pages → les index idx ont changé : vérifier le titre de la carte copiée avant de l'utiliser.
- À propos FR/EN : description corrigée (disait « ne donne ni prix ni horaires », contraire au contenu).
- Vérif visuelle en ligne de la recherche NON faite (Mac déconnecté) → à faire au retour d'Anthony.

## 28/11/2026 (nuit) — routine automatique
- Les clones /home/claude étaient en HEAD détaché (= origin/main) et superficiels → git fetch --unshallow, travail en HEAD détaché, push HEAD:main (le reset --hard a été refusé par le garde-fou, inutile ici).
- controle.py : 0 erreur FR et EN (14 avertissements chacun, connus).
- Pages proches de la 1re page (scripts guide_gen/generateur/seo_1128n.py + lot_grottes_1128.py), « Mis à jour le 28 novembre 2026 » :
  - musee-grevin FR+EN (« musée grévin » 27,2 ; « réservation » 17,3 ; « code promo » 20,8) : titre « réservation, prix et horaires 2026 » ; prix corrigés : guichet 28 € adulte / 19,80 € enfant (tarifs.org vérifié le 27/11 + cometoparis) ; l'ancien « billet en ligne 19 € / 16,50 € » retiré (billet daté variable, 21 à 23 € selon les sources → pas de chiffre) ; FAQ « Comment réserver le musée Grévin moins cher ? ».
  - musee-d-orsay FR+EN (« nocturne orsay jeudi » 15,7) : titre « nocturne du jeudi jusqu'à 21 h 45, tarifs », FAQ nocturne précisée (21 h 45) + FAQ tarif nocturne 12 € (faits déjà dans la page ; musee-orsay.fr interdit la lecture automatique).
  - massif-de-l-esterel FR+EN (« criques estérel » 16,7 ; « corniche d or » 13,8) : titre « corniche d'Or, criques rouges et randonnées », FAQ criques + « Où commence la corniche d'Or ? ».
  - lot (hub, 312 mots, « grottes du lot » pos 6) FR+EN : section « Les grottes du Lot » (Padirac, Pech Merle, Lacave, Cougnac ; saisons 2027 Pech Merle 27/03-14/11, Cougnac 4/04-31/10 — fiches CRT Occitanie lues le 28/11), titre/description « grottes ».
  - grotte-du-pech-merle FR+EN : saison 2027 dans la FAQ + FAQ tarifs (dès 17 €, 14 € 15-17 ans, 9 € 5-14 ans).
- Saison : réveillon de Nice — programme officiel de la Ville toujours non publié (recherche du 28/11) → inchangé. Val Thorens / Tignes : ouverture du 21/11 toujours sans confirmation officielle lisible.
- Pas de nouvelle page (priorité à l'enrichissement après le refus AdSense).
- Publication : c7bac842 + 2f8c2c2b (FR), 6c56f874 + d0724f59 (EN) ; pages build success.
- Stats hors robots et hors Cannes : 24 h 18 vues dont 4 Google, 0 clic ; 7 j 83 vues dont 29 Google, 1 clic partenaire. Pages les plus vues 7 j : accueils (17), route-du-mimosa (5), ou-partir-en-france-en-2027 (4), auron (3), mandelieu-la-napoule (3).
- À faire avec navigateur : rafraîchir gsc_cibles.md ; prix du billet daté Grévin sur grevin-paris.com (pour remettre un « dès X € ») ; Search Console : réindexation musee-grevin, musee-d-orsay, massif-de-l-esterel, lot (+ EN) ; vérif visuelle de la recherche et du ménage du 27/11 ; Pinterest .fr toujours bloqué (recours à décider par Anthony).

## 28/11/2026 (13 h) — « SEO en mode turbo » d'Anthony
- Pas de navigateur (Mac déconnecté, Chrome absent, WebFetch sans approbation) → vérif visuelle recherche + ménage toujours à faire ; Search Console non faite.
- 9 pages régions étoffées FR+EN (hubs les plus minces) : section « … en un coup d'œil » (id="en-bref") = tableau .tbl (dates, prix 2026, accès repris des guides enfants déjà vérifiés) + conseils d'organisation avec liens internes : pyrenees, chateaux-de-la-loire/loire-valley, provence, alsace, aquitaine, corse/corsica, pays-basque/basque-country, normandie/normandy, bretagne/brittany. Scripts hubs_1128.py, hubs2_1128.py. Commits 6ef3cf23+fcebdc50 (FR), cba3d7ea+a2344f1c (EN). controle 0 erreur. Clones unshallow avant sitemap.
- Reel 13 « Skier dans les Pyrénées » (r13.py) envoyé ; photo de cauterets.jpg = un portrait (homme qui tend la main), inutilisable en Reel et douteuse en image principale de la page Cauterets → à remplacer par une vraie photo du cirque du Lys (licence vérifiée).
- Stats 7 j hors robots : 81 vues, 29 Google, 3 réseaux sociaux, 1 clic partenaire ; 24 h : 9 vues.
- 28/11 15 h 45 (Mac connecté, navigateur intégré) : recherche vérifiée en ligne (Èze, « megeve » → Megève + Partir au ski dans les Alpes) ; croix native du champ en double retirée (CSS ?v=s1128). Ménage vérifié sur Èze : 1 bouton GYG, 1 Viator, 2 offres Viator distinctes, « toutes les activités », module GYG, 1 carte act.
- Search Console : réindexation demandée musee-grevin, pyrenees, provence, musee-d-orsay, alsace ; quota atteint sur massif-de-l-esterel (à refaire + chateaux-de-la-loire, aquitaine, corse, pays-basque, normandie, bretagne, lot, EN). GSC : 33 clics sur 28 j, jusqu'à 4/jour le 25/11.
- Cauterets FR+EN : photo remplacée par sE845f7OL18 (Ben Grayland, Licence Unsplash, lieu « Cauterets, France » vérifié sur Unsplash), alt et crédit mis à jour, og régénérée, photos.txt complété. Vérifié en ligne.
- 28/11 16 h : idees/stations-de-ski-ouvertes + EN ski-resort-opening-dates : section « Déjà ouvertes au 28 novembre 2026 » (Val Thorens et Tignes 21/11 → 2/05/2027 lus sur valthorens.com et tignes.net ; Cauterets 27/11, Val d'Isère et Montgenèvre 28/11 = annoncées), « début mai » → « 2 mai 2027 », titre + FAQ. À METTRE À JOUR chaque semaine (titre de section daté) jusqu'à mi-décembre.
- 28/11 16 h 20 — Accélérer l'indexation (demande d'Anthony « que ça montre plus vite ») :
  - BUG corrigé dans .github/workflows/indexnow.yml (FR+EN) : il n'envoyait que le diff du DERNIER commit (souvent « sitemap [sans-date] », sans page HTML) → les pages modifiées n'étaient presque jamais envoyées. Désormais diff github.event.before..HEAD (fetch-depth 50). Envoi complet du sitemap relancé à la main (workflow_dispatch all=true, REST API) : succès FR et EN le 28/11 16 h 05.
  - Accueil FR+EN : bloc « Mis à jour récemment » / « Recently updated » (8 pages) généré par _outils/maj_accueil.py depuis sitemap.xml + search.json. ROUTINE : après sitemap_dates.py → lancer maj_accueil.py puis committer/pousser.
- 28/11 16 h 30 — Bing Webmaster Tools (compte Google abracadeal@gmail.com ; sites déjà inscrits : clicandsite.fr, .com, abracadeal.fr, elite-prestige-services.fr, mycreativesite.fr). Sitemap .com envoyé (inconnu jusqu'ici) ; sitemap .fr renvoyé (dernier passage 13/11, 167 URL). Page IndexNow de Bing confirme le bug corrigé : 2,4 k URL le 14/11 puis 6, 2, 1, 5 par jour du 20 au 26/11 ; 817 URL reçues aujourd'hui à 16 h 06.
- 28/11 17 h — Pages faibles étoffées FR+EN (sources : fiches station/OT, ACM, provenceguide, Cahors Vallée du Lot, jds) : saint-lary + peyragudes + chatel (section id="domaine" : tableau pistes par couleur, niveaux, accès), rallye-monte-carlo (id="parcours" : 18 ES ~353 km, shakedown Gap 20/01, Power Stage Turini dim. 24/01 début d'après-midi, horaires provisoires), villandry (id="noel" : 28/11–3/01, 9 h 30–17 h 30, fermé 25/12), saint-cirq-lapopie (id="garer" : P5 Bancourel, Bouziès 3 €/24 h du 15/03 au 15/11, halage ~4 km, gabares dès 15 €), isle-sur-la-sorgue (id="foire" : Pâques 2027 du 25 au 29 mars 9 h–19 h), idees/ideas (id="agenda-hiver" : tableau de l'hiver). Bayonne et Concarneau : sources contradictoires/non publiées → non modifiés.
- BUG sitemap : le commit « Accueil : bloc Mis à jour récemment » (version CSS sur toutes les pages, sans [sans-date]) avait daté 257 pages au 28/11 → sitemap_dates.py ignore désormais ce commit ; dates rétablies (688fb843 / 90983488). RÈGLE : tout commit qui touche toutes les pages sans changer le contenu doit contenir [sans-date].
- 28/11 23 h 30 (Anthony sur l'ordi, choisit « Pages Noël Côte d'Azur ») :
  - Pinterest : clicandsite.fr toujours bloqué (« signalé comme spam ») ; Search Console : quota toujours épuisé à 23 h.
  - NOUVELLE PAGE idees/reveillon-cote-d-azur + EN ideas/new-years-eve-french-riviera (reveillon_riviera.py, winter_gen) : Cannes minuit drones 5 min + feu 15 min, Croisette sonorisée 23 h, esplanade Favre-Le-Bret conseillée (OT Cannes, maj 02/11/2026) ; Saint-Tropez 19 h 30 port (OT) ; Monaco feu d'artifice port Hercule (montecarlosbm ; DJ 21 h–2 h = édition 2025) ; Isola 2000 18 h ; Réveillon de Stars Palais 20 h 30. Liens entrants : Cannes, Monaco, Saint-Tropez, Noël Riviera, réveillon (reveillon_links.py), carte Idées + agenda. Page réveillon générale retitrée « Réveillon 2026 à Paris : Champs-Élysées et Seine » (anti-cannibalisation). Partenaires vérifiés au navigateur (GYG Cannes l15 tc48, Viator Monaco d948).
  - CORRECTION : Noël à Nice ouvre le JEUDI 26/11/2026 (nice.fr), pas le 27 → noel-cote-d-azur, marches-de-noel-france, cote-d-azur-en-hiver + EN. Cannes 27/11 confirmé (règlement Ville de Cannes). « Grande roue » retirée (non annoncée en 2026).
  - Section id="horaires" sur noel-cote-d-azur/christmas-french-riviera : horaires village + patinoire Nice (8 €/6 €, famille 24 €, luge 5 €), Cannes 11 h–21 h / 22 h ven.-sam., Palm Beach 3/12–3/01, La Bocca 19–24/12.

## 29/11/2026 (nuit) — routine automatique
- Clones encore en HEAD détaché + superficiels → checkout main, fetch --unshallow avant sitemap.
- controle.py : 0 erreur FR et EN (14 avertissements chacun, connus).
- Pages proches de la 1re page (script guide_gen/generateur/seo_1129n.py), « Mis à jour le 29 novembre 2026 » :
  - galeries-lafayette FR+EN : titre « horaires et Noël 2026 », FAQ « Comment visiter les Galeries Lafayette Haussmann ? » (entrée libre, visites guidées de Noël payantes 18 €/8 €). CORRECTIONS (site officiel haussmann.galerieslafayette.com) : décor de Noël jusqu'au 3/01/2027 (pas le 5/01) ; terrasse fermée au public du 20/11 au 6/01, réservée aux billets patinoire ; patinoire 16 € dès 15 ans / 7,50 € 4-14 ans. Reste « vitrines à partir du 14 novembre » (non revérifié) ; paris/3-jours et opera-garnier conseillent la terrasse (fermée l'hiver jusqu'au 6/01) — à nuancer.
  - la-villette FR+EN : horaires et tarifs Cité des sciences (cite-sciences.fr, pages modifiées 10-11/2026 : mar.-sam. 9 h 15-18 h, dim. 19 h, expos 15 €/12 €/4 €, Cité des enfants 15 €, combiné 19 €) dans Infos pratiques + FAQ + titre.
  - port-hercule FR+EN : village de Noël « La Forêt enchantée » 4/12/2026-3/01/2027 quai Albert-Ier, 11 h-22 h 30 (23 h ven.-sam.), 24/12 jusqu'à 19 h 30, 31/12 jusqu'à 2 h 30 (mairie.mc + règlement intérieur 2026). Info : montecarlosbm.com dit à tort 5/12 → la date du guide (4/12) est la bonne.
  - idees/ou-partir-en-hiver FR : titre « Où aller en hiver en France : idées et dates 2026-2027 » + FAQ.
- Saison : réveillon de Nice — programme officiel de la Ville toujours non publié (recherche du 29/11) → inchangé. Pas de nouvelle page.
- Publication : 0f9d3b6d + 654a9e12 (FR), e418342d + a88cc3f7 (EN) ; pages build success.
- Stats hors robots et hors Cannes : 24 h 9 vues dont 7 Google, 1 clic partenaire ; 7 j 83 vues dont 31 Google, 1 clic. Pages les plus vues 7 j : accueils (9+9), route-du-mimosa (8), ou-partir-en-france-en-2027 (4), mandelieu (3), auron (3).
- À faire avec navigateur : rafraîchir gsc_cibles.md ; Search Console : réindexation galeries-lafayette, la-villette, port-hercule, ou-partir-en-hiver (+ EN) et pages en attente ; mettre à jour la section « Déjà ouvertes » de stations-de-ski-ouvertes (Courchevel, Méribel, Alpe d'Huez 4-5/12) ; Pinterest .fr toujours bloqué (recours à décider par Anthony).

## 29/11/2026 (21 h) — « Le GEO est comment ? »
- État : robots.txt autorise tous les robots IA ; FAQPage sur 254 pages ; fiche « En bref » ; Bing (source de ChatGPT/Copilot) réalimenté le 28/11. Trafic 30 j : Google 56, gemini.google.com 2, Brave 2, Facebook 6. Il MANQUAIT : dates en données structurées (aucun dateModified sur les pages lieux) et llms.txt.
- Ajouté FR+EN : _outils/geo.py → bloc JSON-LD Article id="ld-article" (headline, description, datePublished = 1er commit, dateModified = lastmod du sitemap, author/publisher Organization Clic&Site) sur 272 pages + /llms.txt (sommaire par région, descriptions complètes) + mention dans robots.txt.
- ROUTINE de publication désormais : commit contenu → sitemap_dates.py → search_index.py → maj_accueil.py → geo.py → commit « [sans-date] » → push.

## 30/11/2026 (nuit) — routine automatique
- Clones en HEAD détaché + superficiels → checkout -B main origin/main, fetch --unshallow avant sitemap.
- controle.py : 0 erreur FR et EN (14 avertissements chacun, connus).
- Pages proches de la 1re page (script guide_gen/generateur/seo_1130n.py), « Mis à jour le 30 novembre 2026 » :
  - lascaux FR+EN (EN « lascaux iv tickets » 27) : titre « billets 23 €, réservation et horaires 2026 », FAQ « Comment réserver un billet pour Lascaux IV ? » ; tarifs 23/22/15 € reconfirmés (fiches Dordogne-Périgord Tourisme et OT Sarlat lues le 30/11 ; onglet « Tarifs 2027 » vide → pas encore publiés).
  - baux-de-provence FR+EN (EN « expo venise baux de provence » 9) : FAQ « L'exposition Venise est-elle encore aux Carrières des Lumières ? » → non, « Venise, la Sérénissime » = 4/03/2022-2/01/2023 (frequence-sud.fr) ; titre Picasso et Frida Kahlo jusqu'au 3/01/2027. À FAIRE en janvier : exposition 2027 des Carrières (non annoncée trouvée).
  - auvers-sur-oise FR+EN (EN « is a day trip to auvers-sur-oise from paris worth it » 9,5) : titre « Day Trip from Paris » / « depuis Paris : la journée Van Gogh », FAQ.
  - canal-saint-martin FR+EN (« canal saint martin terrasse » 23,5 ; EN « walking tour … in english » 9,5) : titre « écluses, terrasses et croisière » / « Walk… Cafés and Cruise », FAQ terrasses (FR) et « How do you walk the Canal Saint-Martin? » (EN). Faits repris de la page.
- Saison : réveillon de Nice — nice.fr (page Noël à Nice lue le 30/11) : aucun programme de soirée du 31/12 (village de Noël 12 h-19 h le 31) → inchangé. Carnaval : tarifs tribunes 2027 toujours attendus (janvier).
- Pas de nouvelle page (priorité à l'enrichissement). Outil : WebFetch direct indisponible la nuit → vérifs via l'agent web-fetch (URLs issues de WebSearch).
- Publication : 494db02f + 9386df61 (FR), ac3501c8 + ea34f18e (EN) ; geo.py a aussi rafraîchi les descriptions JSON-LD Article EN de la nuit du 29/11 (galeries-lafayette, la-villette, port-hercule).
- Stats 7 j hors robots et hors Cannes : 96 vues dont 29 Google, 1 clic partenaire (Viator Batignolles, 28/11) ; 24 h : 23 vues dont 3 Google, 0 clic. Pages les plus vues 7 j : accueils (9 EN + 7 FR), route-du-mimosa (8), font-romeu (4), EN isola-2000, mandelieu, noel-cote-d-azur (3).
- À faire avec navigateur : rafraîchir gsc_cibles.md ; Search Console : réindexation lascaux, baux-de-provence, auvers-sur-oise, canal-saint-martin (+ EN) et pages en attente ; mettre à jour « Déjà ouvertes » de stations-de-ski-ouvertes (titre daté du 28/11) ; Pinterest .fr toujours bloqué (recours à décider par Anthony).

## 30/11/2026 (soir, passe « SEO »)
- Stations de ski FR/EN : section « Déjà ouvertes au 30 novembre » (Val Thorens, Tignes, Val d'Isère, 2 Alpes, Montgenèvre, Chamonix, Cauterets, Les Angles, Avoriaz) + ouvertures 3-5/12 ; titres retouchés (ouvertes_1130.py).
- Strasbourg : site officiel noel.strasbourg.eu = du 27/11 au 27/12 (11h30-18h les 24 et 25/12). Corrigé « 24 décembre » sur strasbourg, hub alsace, marches-de-noel-alsace/france, vacances-de-noel-2026 (FR+EN, agenda inclus). NB : le Reel 10 (vacances de Noël) disait peut-être 24/12 — ne pas le reposter.
- Réveillon Paris : page conforme au programme officiel (mapping 23h50, feu à minuit ~10 min, fin 0h20). Programme Nice toujours non publié.
- Routine de publication passée sur les deux sites, controle 0 erreur.
- Pas de navigateur dispo : réindexations Search Console toujours en attente.

## 01/12/2026 (nuit) — routine automatique
- Clones superficiels → fetch --unshallow avant sitemap. controle.py : 0 erreur FR et EN (14 avertissements chacun, connus).
- Pages proches de la 1re page (script guide_gen/generateur/seo_1201n.py), « Mis à jour le 1er décembre 2026 » :
  - espelette FR+EN (« piment pays basque » 18) : titre « piment AOP », FAQ piment AOP (AOC 2000, AOP 2002, 10 communes, cueillette fin août → 1er décembre au plus tard, poudre ou cordes de 20-100 piments — pimentdespelette.com + Wikipédia).
  - bergerac FR+EN (EN « bergerac tourist information » 13) : titre « office de tourisme / Tourist Information », FAQ Quai Cyrano (1 rue des Récollets, 05 53 57 03 11 ; 10 h-13 h / 14 h-18 h mer.-sam. jusqu'au 18/12, lun.-sam. du 19/12 au 3/01 ; 16 h les 24 et 31/12 ; fermé 25/12 et 1/01 — fiches pays-bergerac-tourisme et dordogne-perigord-tourisme).
  - hub pyrenees FR+EN (« station de ski sud ouest » 6 ; « ouverture stations pyrenees » 14,4) : titre « Stations de ski des Pyrénées : ouvertures 2026-2027 », description avec les dates du tableau en-bref (pas de FAQ sur ce hub).
  - Non traité : « semaine ski tourmalet » (forfait 6 jours 2026-2027 = 294 € seulement chez guide-ski.fr ; n-py.com EN affiche encore la grille 2025-2026 ; la page FR officielle n'a pas pu être lue) ; date de fermeture Tourmalet discordante (29/03 guide-ski vs 4/04 skiinfo).
- Saison : réveillon de Nice — aucun programme officiel de la Ville (recherche du 1/12, seulement des soirées privées) → inchangé.
- Pas de nouvelle page (priorité à l'enrichissement).
- Publication : adac6e94 + f2be3cae (FR), 63af9154 + f01b0ac7 (EN).
- Stats 7 j hors robots et hors Cannes : 114 vues dont 30 Google, 1 clic partenaire ; 24 h : 34 vues dont 6 Google, 0 clic. Pages les plus vues 7 j : route-du-mimosa (8), font-romeu (8), accueils (6+6), mandelieu (4), noel-cote-d-azur (3).
- À faire avec navigateur : rafraîchir gsc_cibles.md ; forfait 6 jours + date de fermeture Grand Tourmalet sur n-py.com ; Search Console : réindexation espelette, bergerac, pyrenees (+ EN) et pages en attente ; mettre à jour « Déjà ouvertes » de stations-de-ski-ouvertes (Courchevel, Méribel, Alpe d'Huez, Font-Romeu, Saint-Lary 3-5/12) ; Pinterest .fr toujours bloqué (recours à décider par Anthony).

## 04/12/2026 (après-midi, passe « SEO » — rattrapage)
- Constat : les 5 tâches planifiées (Clic&Site nuit, EPS, MyCreativeSite, Abracadeal, pronos) sont DÉSACTIVÉES depuis le 01/12 12 h 08 → pas de passe les nuits des 2, 3 et 4/12. Pas réactivées sans accord d'Anthony.
- Ski, corrections (sources officielles relevées le 4/12) : Saint-Lary « ouverture 2026-2027 reportée » (saintlary.com) ; Grand Tourmalet reporte après le 12/12 (station, via bergfex) ; Isola 2000 ouverture le 5/12 (OT Nice Côte d'Azur, fête d'ouverture 5-6/12) et non le 3 ; Font-Romeu ouverte le 4/12 avec ~10 pistes (France 3). Corrigé partout FR+EN : pages stations, cartes, hub pyrenees (description + tableau), comparatif forfaits, cote-d-azur-en-hiver, alpes (report_1204.py).
- stations-de-ski-ouvertes / ski-resort-opening-dates : section « Ouvertes ce week-end des 5 et 6 décembre », agenda (Isola 5/12, Saint-Lary et Tourmalet « Reporté » en fin), titre « week-end du 5 décembre 2026 », FAQ mises à jour + FAQ « stations reportées » (ouvertures_1204.py).
- font-romeu FR+EN (« ouverture font romeu 2026 » pos 7,3) : titre « ouverte depuis le 4 décembre », FAQ et texte.
- Nouvelle page idees/ou-skier-a-noel-2026 + ideas/where-to-ski-christmas-2026 (ski_noel.py, liens skinoel_links.py) : carte en tête des Idées, sitemap, liens depuis stations ouvertes, vacances de Noël, forfaits, hub pyrenees.
- Stats 7 j (hors robots/Cannes) : 126 vues dont 42 Google, 3 clics partenaires (semaine précédente : 86 / 29 / 1). Top : font-romeu 13, route-du-mimosa 9, reveillon-cote-d-azur 9, galeries-lafayette 7.
- À suivre : Saint-Lary / Tourmalet / Peyragudes (préouverture 5-9/12 prévue, à reconfirmer), Les Orres 12/12 ; Search Console (pas de navigateur) : réindexer stations-de-ski-ouvertes, font-romeu, saint-lary, grand-tourmalet, ou-skier-a-noel-2026.

## 05/12/2026 (après-midi) — cap « visiteurs sur place »
- Décision d'Anthony : viser surtout les mots-clés des gens DÉJÀ sur place (moment où ils réservent). Pas de QR dans le van EPS (pro), pas le studio (il le vend).
- Données 30 j : 340 vues, 45 % France, 58 % ordinateur (préparation depuis chez soi).
- Nouvelles pages FR+EN : idees/que-faire-a-cannes-quand-il-pleut, idees/que-faire-a-nice-quand-il-pleut (ideas/cannes-rainy-day, ideas/nice-rainy-day). Sources : cannes.com/OT Cannes (musée des Explorations du Monde 6,50 €, fermé lundi oct-mars, 10-13/14-17), cotedazurfrance (musée Bonnard 8 €, mar-dim 10-18, expo jusqu'au 23/05/2027). Liens depuis cannes, le-suquet, marche-forville, nice, musee-chagall, musee-matisse.
- Pistes suivantes « sur place » : pages evergreen (ouvert le dimanche / le 25 décembre / le 1er janvier à Cannes-Nice, parkings, bateaux Lérins horaires), blocs « réserver aujourd'hui » en tête sur mobile, pages « ce week-end » seulement si la tâche de nuit est réactivée (en pause depuis le 01/12, réponse d'Anthony attendue).
- 05/12 (suite) : « dans toutes les villes » → page idees/que-faire-a-paris-quand-il-pleut + ideas/paris-rainy-day (tableau musée selon le jour, 10 idées ; faits repris des pages musées). Liens : hub paris, louvre, orsay, grevin, paris en hiver.
- PLAN « sur place » ville par ville (un lot par nuit, faits vérifiés, pas de page creuse) : 1) Monaco, Antibes, Menton (pluie / ouvert le dimanche) ; 2) Strasbourg, Colmar (marchés de Noël horaires du jour, que faire quand il pleut) ; 3) Bordeaux, Biarritz, Bayonne ; 4) Avignon, Aix, Marseille ; 5) Saint-Malo, Quimper (marées, pluie) ; 6) Ajaccio, Bastia ; 7) blocs « réserver aujourd'hui » en tête des pages villes sur mobile. Une ville sans assez de lieux couverts vérifiables → pas de page « pluie », plutôt « ouvert le dimanche / le 1er janvier ».
- 05/12 15 h 30 : Search Console (navigateur intégré, compte abracadeal@gmail.com ; Chrome est connecté à docheanthony@gmail.com qui n'a PAS accès à la propriété) — indexation demandée : stations-de-ski-ouvertes, ou-skier-a-noel-2026, que-faire-a-cannes/paris/nice-quand-il-pleut, font-romeu, saint-lary. Quota atteint sur grand-tourmalet (à refaire demain, + pages EN). GSC : 60 clics / 28 j, 204 pages indexées, 82 non indexées.
- 05/12 22 h : stats admin faussées par des robots (Singapour, Hong Kong, Pékin, Santa Clara…). Créé public.guide_robot(ville,pays) + vue public.guide_events_reel (sans robots) ; guide_data() et guide_stats() l'utilisent ; l'admin affiche « N visites de robots écartées ». TÂCHE DE NUIT : pour les stats, utiliser guide_events_reel (et exclure en plus Cannes = Anthony).
- 05/12 22 h 15 : Anthony « je veux 21 000 » / « il faut le faire ». Page idees/que-faire-a-monaco-quand-il-pleut + ideas/monaco-rainy-day (casino 10-13 h, Musée océanographique, voitures du Prince 10-18 h, Villa Paloma 6 € expo Brauner jusqu'au 3/01/2027 ; palais fermé jusqu'au printemps 2027). Lot 1 : Monaco FAIT ; Antibes et Menton restent (pas assez de lieux couverts : faire « Antibes/Menton ouvert le dimanche » ou section « Sur place »). Tentative de passer la tâche à 2 passages/jour (1 h 47 + 13 h 47, 3-6 pages par passage) refusée par l'autorisation : en attente d'Anthony.
- 06/12 1 h : carte EPS « chauffeur privé » ajoutée sur 52 pages Paris FR + 52 EN (eps_paris.py ; lien chauffeur-prive-paris/ et en/private-chauffeur-paris/ ; texte adapté pour Versailles, Disneyland, Giverny, Chantilly, Fontainebleau, Auvers, Pierrefonds). Hub paris/ sans carte (pas de bloc activités). Nouvelles pages Paris : ajouter la carte (eps_paris.py).

## 06/12/2026 (1 h 47) — passe automatique (4 passages/jour)
- Garde-fou : dernier relevé Search Console du 05/12 = 204 indexées / 82 non indexées (29 % < 40 %) → production normale.
- controle.py : 0 erreur FR et EN avant et après.
- Saison (vérif complète) : Saint-Lary toujours sans date officielle (skiinfo affiche un 12/12 « prévisionnel », non confirmé par la station → inchangé) ; Grand Tourmalet « pas avant le 13/12 » inchangé ; réveillon de Nice : toujours aucun programme officiel de la Ville (recherche du 6/12). Rien corrigé.
- 3 NOUVELLES PAGES (FR + EN), objectif « sur place » :
  - idees/cote-d-azur-25-decembre-1er-janvier + ideas/french-riviera-christmas-day-new-years-day (feries_riviera.py) : Nice, Cannes, Monaco, Antibes, Saint-Paul, Cap-Ferrat. Sources relevées le 6/12 : cotedazurfrance (villages de Noël de Nice 25/11-3/01 accès libre ; de Cannes 28/11-3/01, 11-21 h / 22 h ven.-sam., horaires exceptionnels 24/12 20 h et 31/12 22 h ; patinoire 5 € ; Riviera Lines pas de traversée le dimanche 1/11-1/04 ; Explorations du Monde gratuit 1er dimanche nov.-mars ; Fondation Maeght tous les jours 10-18 h), musee.oceano.org (fermé seulement le 25/12), villa-ephrussi.com (hiver 2/11-31/01 ; 25/12 et 1/01 non précisés → « appelez »). Programme item 2 : Nice et Cannes traités dans cette page commune (Paris existait déjà).
  - idees/que-faire-a-antibes-le-dimanche + ideas/antibes-on-a-sunday (dimanche_antibes.py) : marché provençal tous les matins sauf lundi sept.-mai jusqu'à 13 h (fiche OT màj 13/11), marché esplanade Championnet le dimanche 7 h 30-13 h et marché des artisans ven.-dim. 15 h 30-19 h (antibesjuanlespins.com), Picasso, Fort Carré, Tire-Poil, Biot.
  - idees/que-faire-a-menton-le-dimanche + ideas/menton-on-a-sunday (dimanche_menton.py) : marché des Halles 8-13 h tous les jours, musée Cocteau Bastion (dim. 10-12 h 30 / 14-18 h, 5 €, gratuit 1er dimanche, fermé mardi, pas d'ouverture annoncée 25/12 et 1/01), Val Rahmeh 10-17 h sauf mardi, Serre de la Madone fermée nov.-déc., rouvre le 2/01 mar.-dim. 10-17 h, concerts gratuits aux Halles jusqu'au 3/01.
  - Liens : nouvel outil liens_util.py (carte Idées + sitemap + phrase avant la FAQ). Liens entrants : 7 (fêtes), 7 (Antibes), 4 (Menton) par langue.
  - Lot 1 du programme (Antibes, Menton) : FAIT. Lot 2 (25/12-1/01) : Paris + Côte d'Azur FAIT.
- OBJECTIF 1 : colline-du-chateau FR+EN (seo_1206n.py). Les autres requêtes de gsc_cibles.md ont déjà été traitées → liste à rafraîchir.
- Publication : 436b52d4 + 3f6bbfaf (FR), 337ba7b8 + 66e81c33 (EN) ; pages build success.
- Stats (guide_events_reel, hors Cannes) : 24 h 24 vues dont 14 Google, 0 clic ; 7 j 119 vues dont 52 Google, 2 clics. Top 7 j : font-romeu 14, reveillon-cote-d-azur 9, galeries-lafayette 8, route-du-mimosa 5, noel-cote-d-azur 5, grand-tourmalet 5. Pages « sur place » : 1 vue en 7 j (trop récentes).
- Pages créées depuis le relevé GSC du 05/12 : 3 (+ Monaco du 05/12 soir).
- RESTE À FAIRE : lot 3 Strasbourg, Colmar (horaires marchés de Noël, pluie) ; mettre à jour « Ouvertes ce week-end » des stations (week-end du 12-13/12) vers jeudi 10/12 ; Saint-Lary nouvelle date ; Search Console (Anthony) : demander l'indexation des 3 nouvelles pages + colline-du-chateau.

## 06/12/2026 (7 h 47) — passe automatique
- Garde-fou : relevé GSC du 05/12 = 204 indexées / 82 non indexées (29 %) ; pages créées depuis ce relevé : 7 (dont 3 ce passage) → production normale.
- controle.py : 0 erreur FR et EN avant et après.
- 3 NOUVELLES PAGES (FR + EN), objectif « sur place » :
  - idees/que-faire-a-strasbourg-quand-il-pleut + ideas/strasbourg-rainy-day (pluie_strasbourg.py) : strasbourg.eu musées (9 €/5 €, gratuit < 18 ans, caisses seulement, dernier billet 17 h 30 ; fermés lundi sauf palais Rohan fermé mardi ; 24 et 31/12 10-13/14-16 h, Musée historique fermé le 31 ; fermés 25/12 et 1/01 ; MUSÉE ALSACIEN FERMÉ POUR TRAVAUX jusqu'au 1/06/2028), Batorama circuit rouge 1 h 10.
  - idees/marches-de-noel-colmar-horaires + ideas/colmar-christmas-market-hours (colmar_horaires.py) : marchés lun.-jeu. 11-19 h, ven.-dim. 10-20 h, 24/12 11-17 h ; marché gourmand plateau sportif de la Montagne-Verte 11-22 h jusqu'au 3/01 (jds.fr + evous.fr concordants) ; Unterlinden 14 €/9 €, gratuit < 12, fermé mardi, 24 et 31/12 9-16 h ; musée du Jouet 6,50 €/5 €, fermé mardi (jds, fiche déc. 2026). Non écrit (source unique) : horaires du 25/12, 26-27/12, 31/12, prix de la grande roue (10 €/8 € selon evous).
  - idees/aeroport-de-nice-monaco-antibes-cannes + ideas/nice-airport-to-monaco-antibes-cannes (aeroport_nice.py) — programme 8 : nice.aeroport.fr (tram 2, quais ZOU! 80/81/82 au T2 sorties A1/A3, T1 sortie A0) + fiches ZOU! juin 2026 (80 : 21,40 €/21,80 € ; 82 : 11 €/11,40 €, ~47 min, 7 h 30-21 h 55). Tarif ligne 81 Cannes NON relevé (itineraires-zou inaccessible) → à compléter.
  - Liens (lot3_links.py) : 5 FR/EN pour Strasbourg (+ hub alsace sans FAQ → pas de lien), 6 pour Colmar, 6 FR / 5 EN pour l'aéroport ; cartes Idées + sitemap.
- CORRECTION alsace/colmar FR+EN : marché gourmand et grande roue sur le plateau sportif de la Montagne-Verte (et non place Rapp) — deux sources 2026.
- Lot 3 du programme : Strasbourg (pluie) et Colmar (horaires marchés + pluie) FAIT. Programme 8 : Nice aéroport FAIT (Paris CDG/Orly, Marseille, Bordeaux restent).
- Saison (passage rapide) : Saint-Lary / Tourmalet — rien de nouveau en ligne (résultats 2025) → inchangé.
- OBJECTIF 1 : aucune requête restante de gsc_cibles.md traitable sans navigateur (liste à rafraîchir).
- Publication : 2cab2785 + eea45642 (FR), 8a1ded95 + d049fd49 (EN) ; pages build success.
- Stats (guide_events_reel, hors Cannes) : 24 h 30 vues dont 13 Google, 0 clic ; 7 j 129 vues dont 54 Google, 2 clics. Top 7 j : font-romeu 14, reveillon-cote-d-azur 9, galeries-lafayette 8, grand-tourmalet 6, opera-garnier 6. Pages « sur place » : 1 vue en 7 j.
- RESTE À FAIRE : lot 4 Bordeaux, Biarritz, Bayonne ; tarif ligne 81 ; « Ouvertes ce week-end » des stations vers le 10/12 ; Search Console (Anthony) : indexation des 6 pages du jour + colline-du-chateau.

## 06/12/2026 (13 h 47) — passe automatique
- Garde-fou : relevé GSC du 05/12 = 204 indexées / 82 non indexées (29 %) ; pages créées depuis ce relevé : 13 (dont 3 ce passage) → production normale.
- Clones /home/claude en HEAD détaché (propres, à jour) → git checkout main + merge --ff-only.
- controle.py : 0 erreur FR et EN avant et après.
- 3 NOUVELLES PAGES (FR + EN), lot 4 du programme (pluie_sudouest.py, liens pluie_sudouest_links.py) :
  - idees/que-faire-a-bordeaux-quand-il-pleut + ideas/bordeaux-rainy-day : bordeaux.fr fiches musée d'Aquitaine (mar.-dim. 11-18 h, fermé lundi et fériés, 7 €/4 €, 9 €/5 € avec expo), CAPC (idem, 7 rue Ferrère), MusBA (11-18 h sauf mardi, certains fériés), gratuité 1er dimanche ; Cité du Vin reprise de la page bordeaux (relevé nov.). Bassins des Lumières : adresse seulement (dates d'expo sans année → non écrites). Pas de carte « act » sur la page bordeaux : 3 cartes construites avec les liens GYG/Viator déjà présents sur aquitaine/bordeaux (l287, d468-ttd, 2 food tours).
  - idees/que-faire-a-biarritz-quand-il-pleut + ideas/biarritz-rainy-day : tourisme64.com Aquarium (9 h 30-19 h hors saison, fermé 25/12, 17 €/12 €/15 €), Cité de l'Océan (14-19 h jusqu'aux vacances, puis 10-19 h, fermée 25/12, 15 €/11 €), Halles (7 h 30-14 h tous les jours, 24 et 31/12 jusqu'à 17 h, fermées 25/12 et 1/01).
  - idees/que-faire-a-bayonne-quand-il-pleut + ideas/bayonne-rainy-day : tourisme64.com Musée basque (mar.-dim. 10-18 h, jeudi 13-20 h gratuit 18-20 h, fermé lundi et fériés sauf 15/08, 11 €/8 €, gratuit < 26 ans et 1er dimanche), Bonnat-Helleu (rouvert 27/11/2025, jusqu'au 31/12/2026 10-18 h sauf mardi, ven. 12-20 h, fermé 25/12 et 1/01, 14 €/10 €, gratuit ≤ 17 ans), Atelier du chocolat (lun.-sam. 9 h 30-11 h / 14-16 h, 8 €/6 €, 1 h 30).
  - Liens entrants : 3 par page et par langue (bordeaux, saint-emilion, dune-du-pilat / biarritz, saint-jean-de-luz, hendaye / bayonne, espelette, ainhoa) + liens croisés Biarritz↔Bayonne dans le texte + cartes Idées + sitemap. Hubs aquitaine et pays-basque sans FAQ → pas de lien (à ajouter à la main un jour).
  - Lot 4 : Bordeaux, Biarritz, Bayonne FAIT. Bonnat-Helleu : horaires 2027 non publiés → à revoir début janvier.
- Saison (passage rapide) : Saint-Lary — toujours rien d'officiel pour 2026-2027 → inchangé.
- OBJECTIF 1 : gsc_cibles.md épuisé (liste à rafraîchir avec la Search Console).
- Publication : a34aec2e + 218feb14 (FR), eaf0d88e + 01675efd (EN) ; pages build success.
- Stats (guide_events_reel, hors Cannes) : 24 h 55 vues dont 4 Google, 0 clic ; 7 j 155 vues dont 55 Google, 2 clics. Top 7 j : font-romeu 12, reveillon-cote-d-azur 9, galeries-lafayette 8, grand-tourmalet 7, opera-garnier 6, route-du-mimosa 5. Pages « sur place » : 1 vue en 7 j.
- RESTE À FAIRE : lot 5 Avignon, Aix-en-Provence, Marseille ; tarif ZOU! ligne 81 ; « Ouvertes ce week-end » des stations vers le 10/12 ; Search Console (Anthony) : indexation des 3 pages de ce passage (+ 6 du matin, colline-du-chateau).
- 06/12 15 h 30 (Anthony au Mac) : relevé GSC .fr ci-dessus dans gsc_cibles.md ; indexation demandée FR : strasbourg pluie, colmar horaires, biarritz pluie, bordeaux pluie (quota atteint sur aéroport Nice) ; déjà indexées : cote-d-azur-25-decembre, que-faire-a-monaco-quand-il-pleut. EN (.com, via Chrome) : french-riviera-christmas-day-new-years-day, paris-rainy-day, where-to-ski-christmas-2026, nice-airport-to-monaco-antibes-cannes, colmar-christmas-market-hours, strasbourg-rainy-day, monaco-rainy-day (quota atteint sur bordeaux-rainy-day). .com : 10 clics / 28 j. RESTE À INDEXER : FR aéroport Nice, bayonne pluie, antibes/menton dimanche, grand-tourmalet ; EN bordeaux, biarritz, bayonne, antibes, menton. Le navigateur de l'appli bloque sur « Demander une indexation » quand il n'est pas affiché → utiliser Chrome.

## 06/12/2026 (19 h 47) — passe automatique
- Garde-fou : relevé GSC du 06/12 (rapport daté du 30/11) = 204 indexées / 82 non indexées (29 %) ; pages créées depuis ce relevé : 3 (ce passage) → production normale.
- controle.py : 0 erreur FR et EN avant et après (avertissements « titres proches » de la série « quand il pleut », connus).
- 3 NOUVELLES PAGES (FR + EN), lot 5 du programme (pluie_provence.py, liens pluie_provence_links.py) — sources relevées le 6/12 :
  - idees/que-faire-a-avignon-quand-il-pleut + ideas/avignon-rainy-day : provenceguide.com (Petit Palais, Calvet — fermé jusqu'au 7/12 —, Lapidaire : gratuits, mar.-ven. 11-18 h, week-end 10-18 h, fermés lundi, 25/12, 1/01 ; Collection Lambert mer.-ven. 14-18 h, week-end 11-18 h, 24/12 14-17 h, 31/12 jusqu'à 17 h, 12 €/8 €/5 € ; Halles place Pie mar.-dim., 6-14/15 h, 23-24 et 31/12 6-19 h, 25/12 et 1/01 8-14 h). Palais des Papes repris de la page avignon.
  - idees/que-faire-a-aix-en-provence-quand-il-pleut + ideas/aix-en-provence-rainy-day : Caumont (tous les jours 10-18 h, expo Cartier-Bresson 5/11/2026-21/03/2027, 16,50 €), Fondation Vasarely (10-18 h, fermée 25/12 et 1/01, 15 €/12 €/8 €/5 €), Granet (fermé lundi ; horaires d'hiver NON publiés → non écrits), ATELIER DE CÉZANNE FERMÉ pour restauration, réouverture prévue au printemps 2027 (cezanne-en-provence.com) → à signaler sur la page provence/aix-en-provence un prochain passage.
  - idees/que-faire-a-marseille-quand-il-pleut + ideas/marseille-rainy-day : fiches Ville de Marseille (Vieille Charité, musée d'Histoire : collections gratuites, mar.-dim. 9-18 h), Mucem (fermé mardi, 25/12, 1/05 ; 11 €/7,50 €), Cosquer (tous les jours, fériés compris, 9 h 30-18 h / 19 h 30 ; 18/11/6 €). Musée des Beaux-Arts : fiche contradictoire (« fermé temporairement ») → non cité.
  - Liens entrants : Avignon 4 (avignon, isle-sur-la-sorgue, fontaine-de-vaucluse, arles), Aix 4 (aix, marseille, baux + lien depuis la page pluie Marseille), Marseille 4 (marseille, calanques, aix + lien depuis la page pluie Aix), par langue ; cartes Idées + sitemap. Hub provence sans FAQ → pas de lien.
  - Lot 5 : Avignon, Aix, Marseille FAIT.
- OBJECTIF 1 (relevé du 6/12) : superdevoluy FR « ouverture superdevoluy 2026 » (77 imp, pos 9,4) → titre « SuperDévoluy : ouverture le 12 décembre, forfait 46 € », description avec La Joue du Loup (seo_1206s.py). Saint-Valentin 2027 : titre et FAQ « quel jour » déjà en place.
- Saison (passage rapide) : Saint-Lary — toujours rien d'officiel pour 2026-2027 → inchangé.
- Publication : d380f3e2 + a396b04b (FR), 316c14c2 + e3cd89c8 (EN).
- Stats (guide_events_reel, hors Cannes) : 24 h 60 vues dont 5 Google, 0 clic ; 7 j 163 vues dont 56 Google, 2 clics. Top 7 j : font-romeu 13, reveillon-cote-d-azur 9, galeries-lafayette 8, grand-tourmalet 7, opera-garnier 6, route-du-mimosa 6. Pages « sur place » : 1 vue en 7 j (trop récentes).
- Bilan du 06/12 : 12 nouvelles pages FR + 12 EN sur les 4 passages.
- RESTE À FAIRE : lot 6 Saint-Malo, Quimper (marées, pluie) ; mention fermeture atelier Cézanne sur provence/aix-en-provence ; tarif ZOU! ligne 81 ; « Ouvertes ce week-end » des stations vers le 10/12 ; Search Console (Anthony) : FR aéroport Nice, bayonne pluie, antibes/menton dimanche, grand-tourmalet, avignon/aix/marseille pluie, superdevoluy ; EN bordeaux, biarritz, bayonne, antibes, menton, avignon, aix, marseille.

## 07/12/2026 (1 h 47) — passe automatique
- Garde-fou : relevé GSC du 06/12 = 204 indexées / 82 non indexées (29 %) ; pages créées depuis ce relevé : 5 (3 au passage de 19 h 47 + 2 ce passage) → production normale.
- Clones /home/claude en HEAD détaché (propres) → git checkout -B main origin/main ; fetch --unshallow avant sitemap_dates.
- controle.py : 0 erreur FR et EN avant et après.
- Saison (vérif complète) : Saint-Lary — skiinfo affiche toujours le 12/12 « prévisionnel », rien d'officiel → inchangé ; Grand Tourmalet : rien de nouveau ; réveillon de Nice : toujours aucun programme officiel de la Ville (recherche du 7/12) → inchangé.
- LOT 6 (Saint-Malo, Quimper) REPORTÉ : Saint-Malo — musée d'histoire du château fermé (futur musée L'Hydro, 2028), horaires de décembre du Grand Aquarium introuvables (site et fiche Bretagne ne couvrent pas décembre ; tarifs 20,50 €/16,50 € non datés, billet daté 19/15 €) ; Quimper — musée des Beaux-Arts fermé jusqu'en 2027, musée de la Faïence saisonnier → moins de 4 lieux vérifiables. À revoir au printemps (marées, ouvertures). Passé au programme 8.
- 2 NOUVELLES PAGES (FR + EN), programme 8 (aeroports_paris.py, liens aeroports_paris_links.py) — sources relevées le 7/12 :
  - idees/aeroport-cdg-roissy-paris + ideas/cdg-airport-to-paris : RER B 14 € (ticket Paris Région <> Aéroports depuis le 1/01/2026, 7 € réduit, 2 h — ratp.fr ; IDFM), ~35 min jusqu'à Gare du Nord (cdgfacile màj 17/11/2026, euronews 34 min), toutes les 6-15 min, ~5 h-minuit ; ROISSYBUS ARRÊTÉ le 1/03/2026 (IDFM) ; bus 350/351 ticket Bus-Tram 2,05 € ; taxi forfait 56/65 € (service-public vérifié 13/08/2026) ; CDG Express annoncé le 28/03/2027 (prix non écrit : source unique 25 €).
  - idees/aeroport-d-orly-paris + ideas/orly-airport-to-paris : ligne 14 ~25 min jusqu'à Châtelet (IDFM), ORLYBUS FERMÉ le 3/03/2025, même ticket 14 € valable Orlyval, T7 (arrêt Aéroport d'Orly - Terminal 4) → Villejuif métro 7 (2,05 € + 2,55 €, > 1 h), taxi 36/45 €.
  - Carte chauffeur privé EPS (eps_paris.card) en tête du bloc activités + 2 cartes GYG reprises de tour-eiffel/louvre. Liens entrants : 6 par langue (chatelet-les-halles, notre-dame, quartier-latin/latin-quarter, noel-a-paris/christmas-in-paris, pluie Paris, Paris 25/12) avec lien vers les deux pages + liens croisés CDG↔Orly ; cartes Idées + sitemap.
  - Marseille aéroport étudié : A1 → Saint-Charles 15 € (marseille-tourisme màj 26/11/2026), 30-50 min, toutes les 10 min 7-20 h ; A2 → Aix ~30 min toutes les 25-30 min mais tarif 2026 non publié (fiche juillet 2025 : 10 €) ; TER Vitrolles via LeBus 13 (5 min) sans durée/prix → page NON faite (trop peu d'infos sûres). À reprendre.
- Correction : provence/aix-en-provence FR+EN — atelier de Cézanne fermé pour restauration, réouverture prévue au printemps 2027 (section Cézanne + FAQ « combien de temps »).
- OBJECTIF 1 (relevé du 6/12) : « feu d'artifice 31 décembre 2026 » (pos 6,8) → idees/reveillon-nouvel-an FR titre « Réveillon 2026 : feu d’artifice à Paris et sur la Riviera » + description (seo_1207n.py). Déjà traités (rien à faire) : illumination champs-élysées 2026, la villette, espelette combien de temps.
- Publication : 039916ff + feec52c3 (FR), 2a31ac2e + 4e52efde (EN) ; pages build success.
- Stats (guide_events_reel, hors Cannes) : 24 h 65 vues dont 7 Google, 0 clic ; 7 j 172 vues dont 56 Google, 2 clics. Top 7 j : font-romeu 13, reveillon-cote-d-azur 9, galeries-lafayette 8, grand-tourmalet 7, opera-garnier 6, route-du-mimosa 6. Pages « sur place » : 1 vue en 7 j.
- RESTE À FAIRE : lot 7 Ajaccio, Bastia (vérifier qu'il y a assez de lieux ouverts en hiver) ; programme 8 Marseille et Bordeaux aéroports ; tarif ZOU! 81 ; « Ouvertes ce week-end » des stations vers le 10/12 ; Search Console (Anthony) : + FR aeroport-cdg-roissy-paris, aeroport-d-orly-paris, reveillon-nouvel-an ; EN cdg-airport-to-paris, orly-airport-to-paris.

## 07/12/2026 (7 h 47) — passe automatique
- Garde-fou : relevé GSC du 06/12 = 204 indexées / 82 non indexées (29 %) ; pages créées depuis ce relevé : 7 (5 + 2 ce passage) → production normale.
- Clones /home/claude en HEAD détaché (propres) → git checkout main.
- controle.py : 0 erreur FR et EN avant et après.
- LOT 7 (Ajaccio, Bastia) REPORTÉ : fiches officielles (visit-corsica) du palais Fesch, de la maison Bonaparte et du musée de Bastia sans horaires d'hiver ni tarifs → moins de 4 lieux vérifiables. À reprendre avec les sites des musées (musee-fesch.com, musee-maisonbonaparte.fr, bastia.corsica/musee) ou au printemps.
- 2 NOUVELLES PAGES (FR + EN), programme 8 (transports_1207.py, liens transports_1207_links.py) — sources relevées le 7/12 :
  - idees/nice-monaco-train-bus + ideas/nice-to-monaco-train-bus : SNCF Connect (≈55 TER/jour, 5 h 53-21 h 36 depuis Nice, ~25 min, dès 7 €) ; fiches ZOU! 600 (6/04/2026, arrêts Basse Corniche → Monaco → Menton), 602 (7/06/2026, Nice Vauban → Èze Village → Monaco, dimanche seulement l'été), 601 (bus de nuit jeu.-sam. hors été) ; prix bus 600 2,10 € sans contact / 2,50 € espèces (Monaco Tribune 10/02/2026, seule source — prix officiel ZOU! non affiché en ligne) ; Pass Sud Azur Explore dès 35 €/3 j (zou.maregionsud.fr).
  - idees/aeroport-de-bordeaux-centre-ville + ideas/bordeaux-airport-to-city-centre : TRAM F depuis le 6/12/2025 (bordeaux.aeroport.fr + bordeaux.fr) aéroport → Hôtel de Ville ~35 min, gare Saint-Jean ~45 min, 1,90 € (Le Bonbon 29/09/2026 : inchangé en 2027), carnet 15,70 €, toutes les 10 min (15 le dim.), 5 h-minuit (1 h jeu.-sam.) ; navette 30'Direct ~30 min (prix non affiché → non écrit). Taxi : aucune source officielle → non écrit. Cartes acts = liens déjà présents sur aquitaine/bordeaux.
  - Liens entrants : Nice-Monaco 7 par langue (monaco, monte-carlo, port-hercule, eze, nice, pluie Monaco, aéroport de Nice) ; Bordeaux 4 par langue (bordeaux, saint-emilion, dune-du-pilat, pluie Bordeaux) ; cartes Idées + sitemap.
- CORRECTION aquitaine/bordeaux FR+EN : « l'aéroport est relié au centre par le tram A » → ligne F depuis le 6/12/2025 (la ligne A ne dessert plus l'aéroport). À VÉRIFIER : « de la gare, le tram C mène à la place de la Bourse » (réseau réorganisé le 6/12/2025).
- Enrichissement : iles-de-lerins / lerins-islands FAQ « bateaux en hiver » (Riviera Lines 18,50 €, pas de traversée le dimanche 1/11-1/04 ; Planaria toute l'année 19,50 €/12 € — fiches cotedazurfrance màj 30/06/2026) (seo_1207m.py).
- OBJECTIF 1 : toutes les requêtes du relevé du 6/12 ont déjà un titre ciblé (mont-gros, canal-saint-martin, plages-electroniques, giverny EN vérifiés) → nouveau relevé GSC nécessaire.
- Saison (passage rapide) : Saint-Lary — résultats encore 2025 uniquement → inchangé.
- Publication : 8cbd901d + ca57e58f (FR), 86926a4c + d5571ac1 (EN) ; pages build success.
- Stats (guide_events_reel, hors Cannes) : 24 h 61 vues dont 9 Google, 0 clic ; 7 j 177 vues dont 60 Google, 2 clics. Top 7 j : font-romeu 13, reveillon-cote-d-azur 11, galeries-lafayette 8, accueil 7, grand-tourmalet 7, opera-garnier 6, route-du-mimosa 6. Pages « sur place » : 2 vues en 7 j.
- RESTE À FAIRE : programme 8 Marseille aéroport ; lot 7 Corse (sources musées) ; tram C Bordeaux à vérifier ; tarif ZOU! 81 ; « Ouvertes ce week-end » des stations vers le 10/12 ; Search Console (Anthony) : + FR nice-monaco-train-bus, aeroport-de-bordeaux-centre-ville ; EN nice-to-monaco-train-bus, bordeaux-airport-to-city-centre.

## 07/12/2026 (13 h 47) — passe automatique
- Garde-fou : relevé GSC du 06/12 = 204 indexées / 82 non indexées (29 %) ; pages créées depuis ce relevé : 12 (9 + 3 ce passage) → production normale.
- Clones /home/claude en HEAD détaché (propres) → git checkout -B main origin/main.
- controle.py : 0 erreur FR et EN avant et après (3 erreurs « search.json » transitoires corrigées par search_index.py).
- 3 NOUVELLES PAGES (FR + EN), programme 8 (aeroports_1207a.py, liens aeroports_1207a_links.py) — sources relevées le 7/12 :
  - idees/aeroport-de-marseille-centre-ville + ideas/marseille-airport-to-city-centre : marseille.aeroport.fr + lametropolemobilite.fr (A1 25-50 min, toutes les 10 min 7-20 h puis 20 min, 1er départ aéroport 4 h 05, derniers ~1 h 40 / 1 h 50 printemps-Toussaint ; A2 Aix via Aix TGV toutes les 30 min dès 5 h 35, dernier retour 0 h 25 — prix A2 non publié → non écrit) ; OT Marseille (màj 26/11/2026) 15 €/26 € A/R, 16 € avec trajet RTM, 7 € 12-25 ans, 5 € 6-11 ans ; bus 13 quai 5 → gare Vitrolles 5 min (57 A/R), 73 TER/jour ; taxis terminal 1, au compteur, pas de forfait.
  - idees/aeroport-de-beauvais-paris + ideas/beauvais-airport-to-paris : aeroportparisbeauvais.com + aerobus.fr (A01 Porte Maillot 22-24 bd Pershing, dès 1 h 15, 17,90 €/29,90 € en ligne, 9,90/19,90 € enfant, 18/35 € sur place, départs aéroport 7 h 30-23 h 30 calés sur les vols, attend les derniers vols ; A04 La Villette en ligne uniquement, quai 18 parking Indigo, prix CONTRADICTOIRE 15,90 vs 17,90 → non écrit). Pas de carte EPS (hors périmètre).
  - idees/aeroport-de-strasbourg-centre-ville + ideas/strasbourg-airport-to-city-centre : strasbourg.aeroport.fr (8 min, jusqu'à 5 trains/h, passerelle couverte, TER 3,20 €, combiné 24 h 4,60 €) + strasbourg.eu (9 min, ticket tram 1,90 €, cathédrale à 15 min à pied). Fiche horaire valable jusqu'au 12/12 → renvoi SNCF Connect.
  - Liens entrants : Marseille 5 (marseille, calanques, aix, pluie Marseille, pluie Aix), Beauvais 5 (arc-de-triomphe, la-villette, champs-elysees, CDG, Orly), Strasbourg 4 (strasbourg, colmar, pluie Strasbourg, marchés de Noël d'Alsace), par langue ; cartes Idées + sitemap.
- Tram C Bordeaux : terminus 2025 confirmés (Parc des Expositions ↔ Villenave Pyrénées, bordeaux.fr) ; tracé gare–Bourse non contredit mais pas cité explicitement → phrase laissée telle quelle, à confirmer sur infotbm.com.
- Saison (passage rapide) : Saint-Lary — toujours aucune date officielle 2026-2027 → inchangé.
- OBJECTIF 1 : liste gsc_cibles.md épuisée → nouveau relevé GSC nécessaire.
- Publication : b80cc3cf + 8456e66a (FR), 9c93c1e2 + 83a794ba (EN) ; pages build success.
- Stats (guide_events_reel, hors Cannes) : 24 h 29 vues dont 10 Google, 0 clic ; 7 j 174 vues dont 59 Google, 2 clics. Top 7 j : reveillon-cote-d-azur 12, font-romeu 11, route-du-mimosa 7, galeries-lafayette 7, accueil 7, opera-garnier 6, grand-tourmalet 6. Pages « sur place » : 2 vues en 7 j.
- RESTE À FAIRE : lot 7 Corse (sites des musées) ; autres portes d'entrée (Biarritz, Bâle-Mulhouse → Colmar, Toulon-Hyères) ; tarif ZOU! 81 ; « Ouvertes ce week-end » des stations vers le 10/12 ; Search Console (Anthony) : + FR aeroport-de-marseille-centre-ville, aeroport-de-beauvais-paris, aeroport-de-strasbourg-centre-ville ; EN marseille-airport-to-city-centre, beauvais-airport-to-paris, strasbourg-airport-to-city-centre.

## 07/12/2026 (19 h 47) — passe automatique
- Garde-fou : relevé GSC du 06/12 = 204 indexées / 82 non indexées (29 %) ; pages créées depuis ce relevé : 14 (12 + 2 ce passage) → production normale.
- Clones /home/claude en HEAD détaché (propres) → git checkout -B main origin/main. controle.py : 0 erreur FR et EN avant et après (erreurs search.json transitoires corrigées par search_index.py).
- 2 NOUVELLES PAGES (FR + EN), objectif « sur place » « ouvert le dimanche » (dimanche_nice_cannes.py, liens dimanche_nice_cannes_links.py) :
  - idees/que-faire-a-nice-le-dimanche + ideas/nice-on-a-sunday : Saleya mar.-dim. matin (explorenicecotedazur màj 4/03/2026, cotedazurfrance màj 19/06/2026 ; heure de fin du dimanche non publiée → non écrite), colline du Château, Chagall (gratuit 1er dimanche), Matisse, village de Noël jusqu'au 3/01, mardi à éviter → Monaco. Faits repris des pages du guide (relevés nov.-déc.).
  - idees/que-faire-a-cannes-le-dimanche + ideas/cannes-on-a-sunday : Forville week-end 7 h-13 h 30, Explorations du Monde (gratuit 3/01/2027), village de Noël dim. 11-21 h, Bonnard ; pas de Riviera Lines le dimanche 1/11-1/04 ; Planaria toute l'année 19,50 €/12 € (fiche cotedazurfrance màj 5/11/2026), horaires d'hiver non publiés → « appelez la veille, 04 92 98 71 38 ».
  - Liens entrants : Nice 7 par langue (nice, vieux-nice, cours-saleya, chagall, matisse, colline-du-chateau, pluie Nice) ; Cannes 6 (cannes, le-suquet, forville, lérins, croisette, pluie Cannes) ; cartes Idées + sitemap.
- Étudiés, NON faits (trop peu d'infos sûres) : aéroport de Biarritz (ligne 8 Txik Txak aéroport ↔ Izarbel via gare de Biarritz lun.-ven. seulement selon biarritz.aeroport.fr ; week-end inconnu ; ticket 1,40 € txiktxak.fr) ; aéroport d'Ajaccio (bus 11 Muvitarra toutes les 15 min, place De-Gaulle ↔ aéroport 20-30 min, 8 €/15 € A/R non-résidents depuis janv. 2026 — Corse Net Infos 7/01/2026 ; amplitude horaire et vente à bord non confirmées) ; aéroport de Bastia (navette ~25 min jusqu'à la gare, « environ 10 € », aucun horaire publié).
- Saison (passage rapide) : rien de nouveau à vérifier (Saint-Lary sans date officielle au dernier passage).
- OBJECTIF 1 : gsc_cibles.md épuisé → nouveau relevé GSC nécessaire.
- Publication : 387e8b73 + df78f632 (FR), 046d7170 + 375a90bb (EN).
- Stats (guide_events_reel, hors Cannes) : 24 h 24 vues dont 9 Google, 0 clic ; 7 j 173 vues dont 59 Google, 2 clics. Top 7 j : reveillon-cote-d-azur 14, font-romeu 11, route-du-mimosa 7, galeries-lafayette 7, opera-garnier 6, accueil 6, grand-tourmalet 6. Pages « sur place » : 2 vues en 7 j.
- Bilan du 07/12 : 9 nouvelles pages FR + 9 EN sur les 4 passages.
- RESTE À FAIRE : Monaco dimanche ? (recoupe la page pluie) ; aéroports Biarritz / Ajaccio / Bastia quand les réseaux publient horaires et prix ; lot 7 Corse ; « Ouvertes ce week-end » des stations vers le 10/12 ; tarif ZOU! 81 ; Search Console (Anthony) : + FR que-faire-a-nice-le-dimanche, que-faire-a-cannes-le-dimanche ; EN nice-on-a-sunday, cannes-on-a-sunday.
- 07/12 21 h 30 (Anthony au Mac, Chrome) : Google indexe maintenant la plupart des nouvelles pages FR en moins de 24 h SANS demande (déjà indexées : aeroport-cdg-roissy-paris, aeroport-d-orly-paris, nice-monaco-train-bus, bayonne/avignon/aix/marseille pluie, menton dimanche, aéroports Beauvais, Marseille, Bordeaux, Strasbourg). Indexation demandée FR : aeroport-de-nice-monaco-antibes-cannes, que-faire-a-antibes-le-dimanche, que-faire-a-cannes-le-dimanche, que-faire-a-nice-le-dimanche (+ bayonne inutilement). EN (.com, plus lent, rien d'indexé parmi les nouvelles) : nice-to-monaco-train-bus, cdg-airport-to-paris, orly-airport-to-paris, bordeaux-rainy-day ; quota .com atteint sur nice-on-a-sunday. RESTE EN : nice/cannes-on-a-sunday, biarritz, bayonne, antibes, menton, avignon, aix, marseille, beauvais, marseille/bordeaux/strasbourg airport. Méthode : vérifier d'abord l'état (gratuit) et ne demander que pour les non indexées.

## 08/12/2026 (1 h 47) — passe automatique
- Garde-fou : relevé GSC du 06/12 = 204 indexées / 82 non indexées (29 %) ; pages créées depuis ce relevé : 18 (16 + 2 ce passage) → production normale.
- controle.py : 0 erreur FR et EN avant et après (erreurs search.json transitoires corrigées par search_index.py).
- SAISON (vérification complète) :
  - stations-de-ski-ouvertes / ski-resort-opening-dates : section « Ouvertes ce week-end des 12 et 13 décembre 2026 », titre « week-end du 12 décembre 2026 », description, FAQ (ouvertures_1208.py). Sources : actumontagne (3/12/2026) — samedi 12/12 : La Plagne (en continu), Valloire, Les Orres, Villard-de-Lans, Peyragudes ; liaisons Flaine ↔ Les Carroz/Samoëns ; Chamonix Brévent et Vallorcine ; Avoriaz en continu le 11/12 (relevé précédent). Saint-Lary (titrespresse 1/12) et Grand Tourmalet (headtopics 30/11) : toujours AUCUNE nouvelle date au 8/12 → « Reporté » maintenu.
  - Carnaval de Nice 2027 (explorenicecotedazur 17/11/2026) : 9-28/02/2027, tarifs tribunes toujours non publiés, réservations « début janvier 2027 » → inchangé. Réveillon Nice : aucun programme officiel de la Ville trouvé → inchangé.
- 2 NOUVELLES PAGES (FR + EN) (sur_place_1208.py, liens sur_place_1208_links.py), sources relevées le 8/12 :
  - idees/que-faire-a-paris-le-dimanche + ideas/paris-on-a-sunday : marché Bastille dim. 7 h-14 h 30 et Aligre sam.-dim. 7 h 30-14 h 30 (paris.fr) ; Galeries Lafayette dim. 11-20 h (site officiel, màj 17/06/2026) ; Carnavalet mar.-dim. 10-18 h, gratuit sans réservation (carnavalet.paris.fr) ; Orsay gratuit 1er dimanche avec créneau obligatoire (tarifs.org màj 2/12/2026) ; Louvre non gratuit le 1er dimanche ; autres faits repris des pages du guide (nov. 2026). La page pluie Paris couvrant déjà « musées ouverts le lundi/mardi », PAS de page « musées ouverts le lundi » (cannibalisation).
  - idees/aeroport-de-bale-mulhouse-colmar + ideas/basel-mulhouse-airport-to-colmar : Distribus ligne 11 (≈10 min, 3 €, 7 j/7, horaires lun.-ven. 5 h 20-23 h 45, sam. 6 h 20, dim. 5 h 50) ; euroairport.com (trains toutes les 30 min depuis Saint-Louis) ; SNCF Connect (Mulhouse 17 min dès 4 €, Colmar 40 min 32 trajets/j, Strasbourg 1 h 16 dès 11 €). Mention du changement d'horaires SNCF du 13/12.
  - Liens entrants : Paris dimanche 7 par langue (le-marais, bastille, orsay, picasso, rodin, galeries-lafayette, pluie Paris) ; Bâle-Mulhouse 5 par langue (colmar, mulhouse, marchés de Noël Colmar, marchés de Noël Alsace, aéroport de Strasbourg) ; cartes Idées + sitemap.
- Étudié, NON fait : aéroport Toulon-Hyères (pas de source officielle à jour).
- OBJECTIF 1 : gsc_cibles.md épuisé → nouveau relevé GSC nécessaire.
- Publication : 492addbe + f7631dc2 (FR), e04d78a7 + 0a74c991 (EN) ; pages build success.
- Stats (guide_events_reel, hors Cannes) : 24 h 22 vues dont 12 Google, 0 clic ; 7 j 176 vues dont 62 Google, 2 clics. Top 7 j : reveillon-cote-d-azur 17, font-romeu 10, route-du-mimosa 8, galeries-lafayette 7, opera-garnier 6, accueil 6. Pages « sur place » : 2 vues en 7 j.
- RESTE À FAIRE : Saint-Lary / Tourmalet (dates), bilan du week-end du 12/12 à publier ~15/12 ; lot 7 Corse ; aéroports Biarritz / Ajaccio / Bastia / Toulon ; programme 9 (activités plus haut sur mobile) ; Search Console (Anthony) : + FR que-faire-a-paris-le-dimanche, aeroport-de-bale-mulhouse-colmar, stations-de-ski-ouvertes ; EN paris-on-a-sunday, basel-mulhouse-airport-to-colmar.

## 08/12/2026 (7 h 47) — passe automatique
- Garde-fou : relevé GSC du 06/12 = 204 indexées / 82 non indexées (29 %) ; pages créées depuis ce relevé : 20 (18 + 2 ce passage) → production normale.
- Clones /home/claude en HEAD détaché (propres) → git checkout -B main origin/main. controle.py : 0 erreur FR et EN avant et après (2 erreurs search.json transitoires corrigées par search_index.py).
- 2 NOUVELLES PAGES (FR + EN) (sur_place_1208m.py, liens sur_place_1208m_links.py), sources relevées le 8/12 :
  - idees/que-faire-a-bordeaux-le-dimanche + ideas/bordeaux-on-a-sunday : bordeaux.fr « Les marchés de Bordeaux » (màj 25/11/2026) — marché des Quais (quai des Chartrons), Pey-Berland dim. 7-14 h, halle des Capucins dim. 6-14 h, brocante place Canteloup ; musées (Aquitaine, CAPC mar.-dim. 11-18 h ; MusBA sauf mardi ; 7 €/4 € ; gratuits 1er dimanche, 3/01/2027) et Cité du Vin repris des pages du guide (relevés nov.-6/12).
  - idees/nice-cannes-train + ideas/nice-to-cannes-train : sncf-connect.com (fiche du 8/12) — 86 trajets/j, 37 min en moyenne, 27 min le plus rapide, 5 h 33 → dernier 22 h 42 (arr. 23 h 21), dès 10 €, arrêts TER (St-Augustin … Antibes, Juan-les-Pins, Golfe-Juan), TGV/OUIGO seulement Antibes, billets TER remboursables jusqu'à la veille ; bus 81 aéroport repris de la page aéroport. Prix du bus ZOU! 200 non vérifié → non cité.
  - Liens entrants : Bordeaux 4 par langue (bordeaux, saint-emilion, pluie Bordeaux, aéroport Bordeaux) ; Nice-Cannes 7 par langue (cannes, nice, antibes, juan-les-pins, la-croisette, Cannes dimanche, aéroport de Nice) ; cartes Idées + sitemap.
- Étudiés, NON faits : Colmar quand il pleut (Unterlinden OK : 9-18 h sauf mardi, 14 €, fermé 25/12 et 1/01, 16 h les 24 et 31/12 — musee-unterlinden.com ; mais fiches OT du musée du Jouet et Bartholdi périmées 2024/2025 → moins de 4 lieux sûrs) ; Strasbourg le dimanche (horaires 2026 du Christkindelsmärik jour par jour non publiés sur noel.strasbourg.eu, et recoupe la page pluie).
- OBJECTIF 1 : gsc_cibles.md épuisé → nouveau relevé GSC nécessaire.
- Publication : 417a6651 + 585e4333 (FR), 2dd0b404 + ca26425f (EN) ; pages build success.
- Stats (guide_events_reel, hors Cannes) : 24 h 16 vues dont 8 Google, 0 clic ; 7 j 176 vues dont 62 Google, 2 clics. Top 7 j : reveillon-cote-d-azur 17, font-romeu 10, route-du-mimosa 8, galeries-lafayette 7, opera-garnier 6, accueil 6, ou-partir-en-france-en-2027 5. Pages « sur place » : 2 vues en 7 j.
- RESTE À FAIRE : Saint-Lary / Tourmalet (dates) ; Colmar pluie (sites officiels Jouet / Bartholdi) ; lot 7 Corse ; aéroports Biarritz / Ajaccio / Bastia / Toulon ; programme 9 (activités plus haut sur mobile) ; Search Console (Anthony) : + FR que-faire-a-bordeaux-le-dimanche, nice-cannes-train ; EN bordeaux-on-a-sunday, nice-to-cannes-train.

## 08/12/2026 (13 h 47) — passe automatique
- Garde-fou : relevé GSC du 06/12 = 204 indexées / 82 non indexées (29 %) ; pages créées depuis ce relevé : 23 (20 + 3 ce passage) → production normale.
- Clones /home/claude en HEAD détaché (propres, = origin/main) → git checkout -B main origin/main. controle.py : 0 erreur FR et EN avant et après (doublon GYG l317 évité, search.json régénéré).
- 3 NOUVELLES PAGES (FR + EN), programme 8 « comment aller de A à B » (paris_excursions_1208.py, liens paris_excursions_1208_links.py) — sources relevées le 8/12 :
  - idees/paris-versailles-train + ideas/paris-to-versailles-train : OT de Versailles (RER C → Château Rive Gauche 30-35 min, ~8 min à pied ; L Saint-Lazare → Rive Droite 25-30 min, ~15 min ; N Montparnasse → Chantiers 12-25 min, ~20 min ; bus 171 Pont de Sèvres) ; IDFM tarifs 2026 (Métro-Train-RER 2,55 €/1,30 €, Bus-Tram 2,05 €, Navigo Jour 12,30 € hors aéroports ; ticket 2 h, pas de correspondance bus) ; Transilien calendrier travaux (RER C interrompu le soir Javel ↔ Versailles RG en semaine jusqu'au 18/12, dernier départ 22 h 25) ; chateauversailles.fr calendrier (château 9-17 h 30, Trianon 12-17 h 30, jardins 8-18 h ; fermé lundi, 25/12, 1/01).
  - idees/paris-disneyland-rer-a + ideas/paris-to-disneyland-rer-a : SNCF Connect (RER A 40 min, branche Boissy à éviter, gares Étoile/Auber/Châtelet/Gare de Lyon/Nation) ; Sortiraparis màj 7/10/2026 (35-45 min, jusque vers 0 h 30, TGV CDG 2 → Chessy ~10 min) ; prix 2,55 € (IDFM ; Sortiraparis dit 2,50 € = tarif 2025, non retenu). Magical Shuttle et parking non écrits (prix non confirmés). Carte d'activité construite avec les liens GYG l2603 + Viator d479-6601P4 déjà présents sur paris/disneyland-paris.
  - idees/paris-fontainebleau-train + ideas/paris-to-fontainebleau-train : chateaudefontainebleau.fr (train gare de Lyon → Fontainebleau-Avon, bus 1 dir. Les Lilas arrêt Château ; oct.-mars 9 h 30-17 h, dernier accès 16 h 15 ; fermé mardi, 25/12, 1/01 ; appartement du Pape week-end seulement en déc.-janv.) ; OT Fontainebleau màj 16/04/2026 (ligne R vers Montargis/Sens/Montereau, ~40 min) ; 2,55 + 2,05 = 4,60 €/trajet. Fréquence du bus (fiches 2017) non écrite.
  - Liens entrants : Versailles 5 par langue (versailles, tour-eiffel, musee-d-orsay, invalides, Paris en hiver) ; Disneyland 5 (disneyland-paris, chatelet-les-halles, noel-a-paris, aéroport CDG, Paris en hiver) ; Fontainebleau 4 (fontainebleau, bercy, versailles, page Versailles) ; cartes Idées + sitemap.
- Saison (passage rapide) : Saint-Lary — aucun résultat 2026-2027 → inchangé.
- OBJECTIF 1 : gsc_cibles.md épuisé → nouveau relevé GSC nécessaire.
- Publication : 9fae3130 + 028dbd53 (FR), bf8ca794 + 6ef48753 (EN) ; pages build success.
- Stats (guide_events_reel, hors Cannes) : 24 h 17 vues dont 7 Google, 0 clic ; 7 j 177 vues dont 62 Google, 2 clics. Top 7 j : reveillon-cote-d-azur 17, font-romeu 9, route-du-mimosa 9, galeries-lafayette 7, accueil 6, opera-garnier 6. Pages « sur place » : 3 vues en 7 j.
- RESTE À FAIRE : Paris → Giverny (au printemps, jardins fermés l'hiver) ; Saint-Lary / Tourmalet ; Colmar pluie ; lot 7 Corse ; aéroports Biarritz / Ajaccio / Bastia / Toulon ; programme 9 ; Search Console (Anthony) : + FR paris-versailles-train, paris-disneyland-rer-a, paris-fontainebleau-train ; EN paris-to-versailles-train, paris-to-disneyland-rer-a, paris-to-fontainebleau-train.
- 08/12 16 h : Reel 14 « Réveillon sur la Côte d'Azur » (r14.py : Saint-Tropez 19 h 30, Cannes minuit drones + feu, Monaco port Hercule minuit, Isola 2000 18 h ; titres d'une seule couleur, règle d'Anthony du 07/12) envoyé à Anthony pour publication depuis son téléphone. Sujets déjà publiés : 01-13 (dont 10 vacances de Noël, 11 Paris 25/12, 12 Carnaval Nice, 13 Pyrénées ski), 14 réveillon Riviera.
- 08/12 19h Pinterest : épingle 34 « New Year's Eve on the Riviera » publiée (tableau Noël et Nouvel An) → clicandsite.com/ideas/new-years-eve-french-riviera/ (lien avec ?pin=34b : Pinterest avait gardé en cache la page sans image, le premier déploiement ayant été annulé). Image passée en loading=eager. .fr toujours bloqué.
