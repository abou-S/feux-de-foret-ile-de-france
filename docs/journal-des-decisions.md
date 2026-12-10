# Journal des décisions

Une entrée par décision. La ligne « Auteurs » dit qui l'a prise : « décision du groupe » ou « décision de toute l'équipe » quand les quatre membres l'ont validée (006, 007, 010 à 014), sinon le nom de qui la propose.

## 001 — G1 : approximer le massif par la commune

- **Question :** G1, les feux du 77 sont-ils concentrés sur quelques communes ou massifs ?
- **Manque :** les massifs (la BDIFF s'arrête à la commune, sans coordonnées) et la campagne 2026.
- **Décision :** approximer.
- **Raison :** la commune est un proxy du massif. Iris a déjà vu que Fontainebleau concentre 123 feux sur 251 (49 %) sur 2016-2025. On relie ensuite les communes aux massifs avec BD Forêt, une fois cette source ouverte.
- **Coût :** une commune peut toucher plusieurs massifs, ou l'inverse. La concentration par massif sera approximative, et 2026 manque.
- **Date :** 2026-11-17
- **Auteurs :** Aboubacrine Seck (proposition, à valider par le groupe)

## 002 — G2 : collecter les feux de 2026

- **Question :** G2, part des jours avec feu par niveau de la Météo des forêts.
- **Manque :** plus de 2 saisons exploitables. L'indice n'existe qu'en 2024-2026 et la BDIFF s'arrête à 2025, donc seules 2024 et 2025 se croisent, et le 77 est au niveau 1 toute l'année 2024.
- **Décision :** collecter.
- **Raison :** le SDIS 77 est à l'origine de la commande, il a sûrement ses propres relevés de 2026. En 2026, le 77 a 62 jours au niveau 2 et 27 au niveau 3, c'est la saison la plus utile pour tester un seuil.
- **Coût :** dépend de la réponse du SDIS avant le 11/12. Repli : comparer « niveau 1 » contre « niveau 2 ou plus » sur 2025, sans pouvoir dire à partir de quel niveau précis déclencher (un seul jour de niveau 3 en 2025).
- **Date :** 2026-11-17
- **Auteurs :** Aboubacrine Seck (proposition, à valider par le groupe)

## 003 — G3 : renoncer à l'indice par secteur

- **Question :** G3 (et la question d'Aboubacrine sur un seuil par secteur du 77).
- **Manque :** l'indice n'existe qu'à l'échelle du département (num_dep) et aucune source ne donne le découpage en secteurs.
- **Décision :** renoncer à la partie « par secteur ».
- **Raison :** aucune source ne permet de la mesurer. On garde le reste de G3 : part des feux les jours d'indice bas et leurs points communs (cause, commune, période) sur tout le 77.
- **Coût :** pas de seuil différent par secteur. La direction aura un seuil unique pour le département. Les causes sont inconnues pour 53 % des feux, donc l'analyse porte sur 119 feux sur 251 (fiche Iris).
- **Date :** 2026-11-17
- **Auteurs :** Aboubacrine Seck (proposition, à valider par le groupe)

## 004 — G4 : approximer la comparaison avec les autres départements

- **Question :** G4, le 77 a-t-il plus ou moins de feux que les autres à niveau d'indice égal ?
- **Manque :** la surface boisée par département, le nombre de feux du 75, 92, 93 et 94 (BSPP), et un niveau d'indice comparable d'un département à l'autre.
- **Décision :** approximer.
- **Raison :** on compare le 77 aux départements qui ont des feux (78, 91, 95) et au reste de la France, en rapportant à la surface boisée une fois BD Forêt ou Corine ouvert. Vérifier d'abord cette source.
- **Coût :** le niveau n'a pas le même sens partout (il tient compte de la forêt de chaque département). La petite couronne est absente et avec 2 ou 3 feux par département la comparaison régionale est fragile. La comparaison avec la moyenne nationale sera plus solide que celle avec les voisins.
- **Date :** 2026-11-17
- **Auteurs :** Aboubacrine Seck (proposition, à valider par le groupe)

## 005 — G5 : croiser Copernicus et la BDIFF, après vérification

- **Question :** G5, quelles conditions météorologiques (Fire weather index, Drought code, Duff moisture code, Fine fuel moisture code) sont associées aux départs de feu et aux incendies les plus importants dans le 77 ?
- **Manque :** les indices sont dans Copernicus, mais aucun fichier n'a été ouvert (dates, volume non vérifiés), les mises à jour sont suspendues depuis le 16/11/2026, et les indices sont sur une grille de points alors que la BDIFF localise les feux à la commune, sans coordonnées. La Météo des forêts ne donne que le niveau de synthèse de 1 à 4, pas les indices.
- **Décision :** vérifier d'abord (ouvrir un fichier Copernicus, noter l'avis de suspension), puis approximer : croiser les indices avec les feux de la BDIFF par la date, en ramenant les indices au département du 77.
- **Raison :** les feux existent dans la BDIFF (c'est ce que Daryl proposait de « collecter »), il manque seulement de confirmer que Copernicus est exploitable. On ne décide pas sur des cellules non vérifiées.
- **Coût :** le croisement se fait à la date et au département, pas à l'endroit exact du feu. Si Copernicus est inexploitable dans le temps du projet, on renonce à G5 ou on se limite au niveau de synthèse de la Météo des forêts, qui n'est pas la valeur des indices.
- **Date :** 2026-11-17
- **Auteurs :** Aboubacrine Seck (proposition, à valider par le groupe)

## 006 — Un départ de feu = un feu de forêt (une fiche BDIFF)

- **Question :** toutes les questions qui comptent des feux (G1 à G5), et en particulier l'indicateur G2 (taux de jours d'alerte sans feu).
- **Manque :** la commande parle à la fois de « feux de forêt » et de « départs de feu » sans les définir. La BDIFF ne garde que les feux de forêt. Les interventions SIS comptent tous les « feux de végétations » (champs, haies, bords de route), mais seulement en total par an. Sans règle, le nombre de feux change selon la source.
- **Décision :** un départ de feu est un feu de forêt, c'est-à-dire une fiche de la BDIFF.
- **Raison :** la commande porte sur la saison des feux de forêt, et le dispositif renforcé (patrouilles, guet) vise les massifs forestiers. La BDIFF est la seule source qui donne chaque feu avec sa date et sa commune.
- **Coût :** les petits feux hors forêt (haies, champs, bords de route) sortent du périmètre. Ce n'est plus un biais de mesure mais une limite écrite : nos chiffres ne parlent que des feux de forêt. Pour élargir plus tard, il faudrait les relevés du SDIS 77 sur ses interventions « feu de végétation ».
- **Date :** 2026-11-19
- **Auteurs :** décision du groupe (Aboubacrine, Iris, Daryl, Harold)

## 007 — G4 : comparer le 77 à l'Île-de-France seulement

- **Question :** G4, à niveau d'indice égal, le 77 a-t-il plus ou moins de feux que les autres départements ?
- **Manque :** pour comparer à toute la France, il faudrait les feux de la BDIFF de tous les départements. L'export du groupe ne couvre que la zone de défense Île-de-France (2024-2025).
- **Décision :** limiter la comparaison à l'Île-de-France.
- **Raison :** choix du groupe de rester sur notre région, celle de la commande.
- **Coût :** la partie « comment nous nous situons par rapport au reste du territoire national » de la commande reste sans réponse : c'est une limite à écrire. La comparaison régionale est fragile : 3 feux dans le 78 et le 91 sur 2024-2025, aucun dans le 95, et un nombre de feux inconnu pour 75, 92, 93 et 94 (BSPP).
- **Date :** 2026-11-19
- **Auteurs :** décision du groupe (Aboubacrine, Iris, Daryl, Harold)

## 008 — G2 : répondre sur la Météo des forêts, recommander un seuil sur le FWI Copernicus

- **Question :** G2, à partir de quel niveau déclencher le dispositif renforcé ?
- **Manque :** la Météo des forêts n'est archivée que depuis 2024 et n'est publiée que de juin à septembre. On ne peut la croiser avec les feux que sur 2024-2025, et le 77 n'y dépasse presque jamais le niveau 1. De plus, Météo-France précise que la Météo des forêts « n'est pas destinée aux services d'incendie et de secours » (« 10 questions pour comprendre la Météo des forêts », 2024).
- **Décision :** on répond à la question posée avec la Météo des forêts (notebook 01). En complément, on recommande un seuil sur le FWI de Copernicus (indice Forêt-Météo, le même que l'IFM utilisé par Météo-France), disponible toute l'année et sur plusieurs années.
  - Seuils candidats fixés d'avance : les bornes des classes EFFIS présentes dans le 77, 11,2 (début de « modéré ») et 21,3 (début d'« élevé »). Des valeurs intermédiaires sont montrées pour information seulement.
  - Valeur du 77 : moyenne des points de la grille, comparée au point le plus proche de Fontainebleau, où les feux sont concentrés.
  - Validation : quand 2016-2023 sera disponible (#46), calage sur 2016-2022 et test sur 2023-2025.
- **Raison :** dix saisons et toute l'année au lieu de deux étés ; un indice continu qui permet de comparer le coût (jours de déclenchement) et les deux erreurs pour chaque seuil ; un indice proche de l'outil opérationnel de Météo-France.
- **Coût :** le FWI Copernicus est une reconstitution après coup sur des points espacés d'environ 30 km, pas la prévision de la veille : un seuil trouvé sur Copernicus ne se transpose pas tel quel dans l'IFM opérationnel. Il faudra le présenter en termes relatifs et le faire traduire par Météo-France.
- **Date :** 2026-11-20
- **Auteurs :** Aboubacrine Seck (proposition, à valider par le groupe)

## 009 — G2 et G3 : une page par échelle de danger dans le tableau de bord

- **Question :** G2, comment présenter les deux échelles de danger (Météo des forêts et FWI Copernicus, décision 008) dans le tableau de bord ?
- **Manque :** les deux échelles étaient sur la même page. Elles utilisent les mêmes mots (« modéré », « élevé ») avec des sens différents, et il n'existe aucune correspondance officielle entre elles. Lors d'une présentation, la personne ne savait pas de quel « élevé » on parlait.
- **Décision :** une page par échelle, pour G2 et pour G3. G2 : page 3 Météo des forêts seule (niveaux 1 à 4, étés 2024-2025), page 4 FWI EFFIS seul (6 classes, toute l'année, 2022-2025). G3 : page 5 feux des jours de niveau 1 de la Météo des forêts, page 6 feux sous la classe EFFIS choisie (segment propre à G3, Modéré par défaut). Aucun visuel ne mélange les deux ; chaque page renvoie à l'autre.
- **Raison :** critère Crédible de la méthode RACER : un indicateur doit être défini sans ambiguïté et compréhensible par un non-expert.
- **Coût :** la comparaison entre les deux échelles demande de passer d'une page à l'autre. Les feux de printemps n'apparaissent que sur les pages FWI, la Météo des forêts n'étant publiée qu'en été.
- **Date :** 2026-12-07
- **Auteurs :** Aboubacrine Seck (#65, PR #71)

## 010 — Recentrer l'analyse sur la gravité : quatre questions Q1 à Q4

- **Question :** toutes (G1 à G5).
- **Manque :** les questions G1 à G5 comptaient des feux ou des jours. Or 10 % des feux font 73 % de la surface brûlée sur 2016-2025, et le feu de juillet 2026 (≈ 1 960 ha) a brûlé 30 fois plus que les dix années précédentes réunies (65 ha). Les objectifs v1 avaient aussi leurs valeurs de départ « à mesurer », et aucun coût.
- **Décision :** remplacer G1 à G5 par quatre questions sur la gravité (`docs/sources/matrice.md`, `kpi/objectifs.md`) :
  - Q1 : quelle part de la surface est due aux feux les plus grands ?
  - Q2 : qu'est-ce qui distingue les feux de 1 000 m² ou plus (heure, commune, cause, mois) ?
  - Q3 : pour chaque seuil du FWI, combien de jours de renfort et quelle part de la surface couverte ?
  - Q4 : pour chaque palier, les pertes évitées dépassent-elles le coût ?
  - G1 est intégrée à Q2, G2 et G3 à Q3. G5 est écartée pour le rendu et G4 reste écartée (décision 007). Les choix sont notés dans la matrice de priorisation (1 à 3 : disponibilité, qualité, valeur, effort).
- **Raison :** un dispositif réglé sur le nombre de feux protège surtout des petits feux. Ce qui coûte, ce sont les rares feux qui deviennent grands.
- **Coût :** les notebooks et les fiches indicateurs (`kpi/02_fiches_indicateurs.md`) sont écrits pour G1 à G5 ; ils restent comme étude préalable, retirés depuis du dépôt (décision 014).
- **Date :** 2026-12-10
- **Auteurs :** décision de toute l'équipe (Aboubacrine, Iris, Daryl, Harold)

## 011 — Un dispositif en trois paliers sur le FWI, l'après-midi, près du massif

- **Question :** Q2 et Q3, où et à partir de quel niveau renforcer ?
- **Manque :** la Météo des forêts de niveau 2 ou plus ne couvre que 6 % de la surface brûlée des étés 2024-2025, et elle n'est pas publiée en avril-mai (premier jour à un FWI de 21,3 en 2026 : le 22 avril).
- **Décision :** déclencher sur le FWI prévu la veille (max du 77), en trois paliers :
  - vigilance, de 11,2 à 21,3 : patrouilles de prévention avec l'ONF, sans renfort ;
  - renfort, à partir de 21,3 : un groupe feux de forêt près du massif de Fontainebleau, de 12 h à 19 h ;
  - extrême, à partir de 38 : second groupe, guet, arrêté sur les travaux en forêt, sites fermés.
  - La Météo des forêts reste l'outil d'information du public. Cette décision confirme et précise la décision 008.
- **Raison :** 75 % des feux graves partent de 13 h à 18 h. Au seuil 21,3, 36 jours par an couvrent 67 % de la surface ; avec le créneau de l'après-midi, 59 % de la surface tient en environ 180 heures par an. Descendre à 11,2 ajoute 47 jours pour 28 points de surface. Le FWI a dépassé 38 huit jours sur neuf avant le feu du 12 juillet 2026.
- **Coût :** le FWI Copernicus est une reconstitution ; en opérationnel, il faut la prévision (EFFIS ou Météo-France), à faire traduire par Météo-France. 4 saisons seulement croisent le FWI et les feux.
- **Date :** 2026-12-10
- **Auteurs :** décision de toute l'équipe (Aboubacrine, Iris, Daryl, Harold)

## 012 — Objectifs SMART 2027 et ROI chiffré en euros

- **Question :** Q4 et les objectifs du SDIS pour 2027.
- **Manque :** aucune source du défi ne donne de coût. L'ancien « ROI » divisait des notes entre elles. L'objectif proposé au pitch du 09/12 (« part des feux graves l'après-midi de 46 % à 30 % ») valait déjà 17 % en 2024 et 8 % en 2025 sans aucune action.
- **Décision :**
  - un ROI en euros, avec des hypothèses publiques et une fourchette : journée de renfort 1 800 € (12 h-19 h), surcoût d'un jour extrême 5 000 €, 1 ha brûlé = 20 000 €, catastrophe 50 M€ une fois tous les 30 ans. Résultat : 1 € investi évite environ 4 € (renfort 2,6 € ; extrême 6 €) ; sous 21,3, 1 € n'en éviterait que 0,14 € ;
  - trois objectifs pour 2027, un par recommandation, chacun avec un indicateur de résultat et un indicateur de mise en œuvre (`kpi/05_objectifs_smart_et_roi.md`) ;
  - l'objectif 1 rapporte la surface au nombre d'après-midi à risque (787 m² en 2022-2025, cible 400 m²), pour ne pas dépendre de la sévérité de l'année.
- **Raison :** la commande impose un budget limité : une recommandation sans coût n'est pas utilisable. Un objectif qu'on peut atteindre par hasard n'est pas mesurable au sens SMART.
- **Coût :** les montants dépendent des hypothèses ; seul le classement des paliers est robuste. L'essentiel du gain vient de la catastrophe évitée, événement rare. Les objectifs 2027 se vérifieront sur NexSIS, la BDIFF 2027 n'étant publiée qu'en 2028.
- **Date :** 2026-12-10
- **Auteurs :** décision de toute l'équipe (Aboubacrine, Iris, Daryl, Harold)

## 013 — Ajouter l'heure de l'alerte et le FWI max du jour à la table des feux

- **Question :** Q2 et Q3.
- **Manque :** la table gold `feux_de_foret` gardait le jour du feu mais pas son heure, ni le FWI max du département ce jour-là. Power BI ne pouvait pas refaire l'analyse par créneau ni les seuils du feu.
- **Décision :** ajouter `heure_alerte` (0 à 23) et `fwi_max_departement` **à la fin** de la table (`pipeline/gold.py`, test dans `tests/test_gold.py`).
- **Raison :** l'heure est dans la BDIFF brute (Date de première alerte) ; les placer en fin de table ne décale pas les colonnes déjà lues par le Power BI.
- **Coût :** l'heure est celle de l'alerte, pas de l'éclosion. Le tableau de bord a été refait pour en profiter (`dashboard/SDIS77_Gravite.pbip`).
- **Date :** 2026-12-10
- **Auteurs :** décision de toute l'équipe (Aboubacrine, Iris, Daryl, Harold)

## 014 — Retirer du dépôt les anciennes questions G1 à G5

- **Question :** toutes.
- **Manque :** après la décision 010, les documents mélangeaient les anciennes questions (G1 à G5) et les nouvelles (Q1 à Q4) : on ne savait plus lesquelles faisaient foi.
- **Décision :** ne considérer que les questions Q1 à Q4. Tout ce qui relève de G1 à G5 est retiré du dépôt et reste consultable dans l'historique git (commit `087c9a1`) : matrice, diagnostic et fiches indicateurs v1, objectifs et recommandations du premier tableau de bord (`kpi/03`, `kpi/04`), script `objectifs_smart.py`, notebooks et ancien `.pbix`. Les documents actuels ne gardent de G1 à G5 que la ligne qui dit ce qu'est devenue chaque question (matrice de priorisation, `kpi/objectifs.md`).
- **Raison :** un rendu cohérent, où chaque pièce dit la même chose que le pitch.
- **Coût :** les anciennes études restent lisibles, mais ne sont plus tenues à jour. Ce journal n'est pas retiré : c'est l'historique de tous les choix.
- **Date :** 2026-12-10
- **Auteurs :** décision de toute l'équipe (Aboubacrine, Iris, Daryl, Harold)

## 015 — Objectifs SMART A, B et C, avec des cibles fixées hors du bruit

- **Question :** Q2, Q3 et Q4.
- **Manque :**
  - les « objectifs d'analyse » (« Mesurer, Comparer, Calculer, Chiffrer… d'ici le 11/12/2026 ») étaient les réponses aux questions, pas des résultats visés par le SDIS : ils ne pouvaient pas être ratés ;
  - O1 (787 → 400 m² par après-midi de renfort) aurait été atteint sans action en 2023 (48 m²) et en 2024 (0 m²) ; O2 (aucun feu de plus de 50 ha) l'aurait été 9 ans sur 10 ; O3 (140 k€) partait d'un coût calculé par le plan lui-même ;
  - le FWI n'existe dans gold que pour 2022-2025 : le bruit d'une année sur l'autre ne peut pas être mesuré de façon fiable.
- **Décision :**
  - trois objectifs, formulés dans `kpi/objectifs.md` (section 3), vérifiés critère par critère dans `kpi/05_objectifs_smart_et_roi.md` (section 4), mesurés dans `kpi/02_fiches_indicateurs.md` :
    - A (Q3) : part de la surface brûlée partie un jour de renfort, de 1 % (Météo des forêts, 2024-2025) à au moins 60 %, sans renfort sous 21,3 ;
    - B (Q2) : part des feux de l'après-midi à risque qui deviennent graves, de 36 % à 15 % au plus, sans hausse hors du créneau ;
    - C (Q3) : part des jours extrêmes où un feu devient grave, de 17 % à 0, avec un arrêté demandé chaque jour extrême ;
  - Q1 n'a pas d'objectif propre : elle fixe l'unité (la gravité). Q4 sert au classement et au ROI ; sa règle (aucun renfort sous 21,3) devient la condition de A ;
  - le bruit est remplacé par la probabilité d'atteindre la cible par hasard (loi binomiale ; tirage au sort de saisons pour A). Une cible n'est retenue que si cette probabilité est inférieure à 10 %. C'est ce qui fixe 15 % pour B (25 % : jusqu'à 31 %) et le passage de C à une part de jours (la surface par jour extrême atteignait 1 900 m² par hasard 21 % du temps, deux jours faisant 95 % de la surface) ;
  - règles de lecture : pas de verdict sous 1 ha brûlé (A), sous 10 feux cumulés (B), sous 15 jours extrêmes cumulés (C) ; en dessous, bilan prolongé d'une saison ;
  - la référence de A est prise sur toute l'année (65 feux de 2024-2025), comme la mesure : 1 %, et non 6 % (feux d'été seulement). La saison de feux des indicateurs est l'année civile (glossaire).
- **Raison :** un objectif est atteint ou raté ; sa cible ne doit pas pouvoir être atteinte par hasard. Tous les calculs sont dans `docs/analyse/gravite_et_roi.py`.
- **Coût :** les cibles de B et C sont des propositions de l'équipe, à valider avec le SDIS. B et C peuvent ne se juger qu'en 2029 si 2027-2028 comptent peu de feux ou de jours extrêmes. Les mesures Power BI des anciens objectifs O1 à O3 (`dashboard/`) ne sont pas encore mises à jour.
- **Date :** 2026-12-11
- **Auteurs :** proposée par Aboubacrine, à valider par l'équipe
