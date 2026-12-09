# Objectifs SMART du tableau de bord

Ce document décrit les objectifs SMART affichés dans le tableau de bord (`dashboard/tableau_de_bord_sdis77.pbix`), page par page, et la façon dont chaque page les présente. Tous les chiffres sont recalculés par `docs/analyse/objectifs_smart.py`, à partir des CSV de `data/gold/csv/`. Les recommandations (R1 à R10) sont détaillées dans `kpi/04_recommandations_sdis.md`.

## Les retours du professeur et ce qui a changé

| Retour | Réponse dans le tableau de bord |
|---|---|
| Les problématiques ne sont pas des objectifs SMART | Chaque page porte un objectif SMART, avec une situation de départ, une cible, une échéance et un garde-fou |
| Pas de contexte, pas d'entonnoir (exemple : « Où partent les feux ? ») | Chaque page commence par sa problématique (contexte et question). La page G1 ajoute un entonnoir : Île-de-France → Seine-et-Marne → massif → Fontainebleau |
| Objectifs pas assez approfondis, solution pas assez valide | L'objectif est une **hypothèse qui contient la solution** : « en faisant X, on obtiendra Y ». Il agit sur la cause des feux, pas seulement sur le feu |
| L'objectif SMART est une hypothèse, valide ou non à la fin | Chaque page affiche un **verdict** : validée, non validée, ou à vérifier en 2027 |
| Recommandations pas assez explicites | Chaque recommandation dit qui, quoi, où, quand, combien, l'impact attendu et l'indicateur de suivi, en mots simples |
| Tableau de bord trop chargé | 4 encadrés par page, au lieu de 7 ; tableau communes × années de G1 remplacé par un graphique centré sur l'objectif |
| G1 : distinguer part de tous les feux et part des feux à cause connue | Cartes « Part de **tous** les feux » ; le verdict sépare « sur tous les feux » et « sur les feux dont la cause est connue » |
| G1 : un filtre pour identifier les causes dans le top 10 des communes | Filtre « Cause (top 10 seulement) » |

## Structure de chaque page

| Zone | Contenu |
|---|---|
| Titre | Le message, c'est-à-dire la réponse, pas le sujet. Exemple : « 6 feux sur 10 partent du massif de Fontainebleau ; cause connue : 3 fois sur 4 une imprudence » |
| ① Problématique | Le contexte en une ligne (qui décide, quelle contrainte), puis la question |
| ② Objectif SMART = hypothèse à tester | « En faisant [action], [indicateur] passera de [départ] à [cible] d'ici [échéance], sans [garde-fou] » |
| Graphiques | La preuve : un graphique, une idée |
| ③ Verdict | Validée (vert), non validée (rouge) ou à vérifier en 2027 (ambre), avec 3 preuves chiffrées |
| ④ Recommandation | Qui, quoi, quand, coût, impact attendu, suivi |

La dernière page est la synthèse : la problématique de la direction, notre réponse, les 7 hypothèses et leur verdict, les sources et limites, le calendrier 2027 et les recommandations classées par bénéfice / coût.

## Les objectifs, page par page

### Page 1 : vue d'ensemble

> Si le SDIS 77 et ses partenaires agissent d'abord sur la cause des départs (l'imprudence, 60 % des causes connues), puis sur les grands feux (renfort les jours de risque au moins « modéré »), alors en 2027 au moins 70 % des feux partiront un jour d'alerte (28 % aujourd'hui), en 85 jours d'alerte au plus, et le massif aura 12 départs de feu au plus (15 en moyenne).

**Verdict : diagnostic validé, effet à mesurer en 2027.** 58,6 % de tous les feux du 77 partent du massif ; 91 % de la surface brûle les jours de risque au moins « modéré » (FWI ≥ 11,2).

### Page 2 : où partent les feux, et pourquoi là ? (G1)

> En faisant respecter l'interdiction du feu en forêt dans le massif (contrôles ONF et gendarmerie, prévention), car l'imprudence cause 77 % des feux dont la cause est connue, et en y plaçant guet et patrouilles, le SDIS 77 et ses partenaires ramèneront les départs de feu du massif de 15 par an (moyenne 2016-2025) à 12 au plus en 2027, sans feu de plus de 1 ha.

| Critère | Contenu |
|---|---|
| S | Le massif de Fontainebleau (Fontainebleau, Noisy-sur-École, Nemours) et sa cause principale, l'imprudence |
| M | Départs de feu du massif par an : 15 en moyenne (de 4 à 32 selon les années). Cible : 12 au plus |
| A | 3 départs de moins par an (−20 %). 2024 n'en a compté que 5 |
| R | Agit sur la cause du feu, pas seulement sur le feu |
| T | Saison 2027 (30 septembre) |
| Garde-fou | Aucun feu de plus de 1 ha (10 000 m²). Le plus grand feu du massif depuis 2016 : 5 ha, en 2020 |

**Verdict : diagnostic validé, effet à mesurer en 2027.**
- **Sur tous les feux du 77 (cause connue ou non) :** 147 sur 251 partent du massif (58,6 %), et 123 de Fontainebleau seule (49 %).
- **Sur les 70 feux du massif dont la cause est connue :** 54 sont des imprudences de particuliers (77 %), 8 des malveillances. La cause est inconnue pour 77 feux.
- **Le phénomène est stable :** Fontainebleau est la 1re commune 10 ans sur 10.

**Graphiques :**
- Entonnoir de 4 cartes : 291 → 251 → 147 → 123.
- Top 10 des communes, avec le filtre « Cause (top 10 seulement) ».
- Carte des communes.
- « Départs de feu dans le massif, par an » en colonnes empilées par cause, avec la moyenne (15) et l'objectif (12).
- « Causes des feux du massif », avec la même couleur pour chaque cause sur tout le tableau de bord, l'inconnue en gris.
- Parts de tous les feux : Fontainebleau seule, puis le massif.
- Plus grand feu du massif, en m² : c'est le garde-fou.

### Page 3 : déclencher selon la Météo des forêts (G2)

> En déclenchant le renfort dès un niveau de la Météo des forêts, le SDIS ferait passer, avant le 1er juin 2027, la part des feux partis un jour d'alerte de 28 % à au moins 70 %, sans dépasser 85 jours d'alerte par an.

**Verdict : non validée.** Dès le niveau 2 : 11 jours d'alerte par an, mais 28 % des feux. Dès le niveau 1 : 100 % des feux, mais 120 jours d'alerte, soit tout l'été. Avec 4 niveaux seulement, il n'existe pas de seuil intermédiaire.

### Page 4 : déclencher selon le FWI EFFIS (G2)

> En déclenchant le renfort la veille dès que l'indice FWI prévu annonce un risque au moins « modéré » (11,2 ou plus), le SDIS ferait passer, avant le 1er juin 2027, la part des feux partis un jour d'alerte de 28 % à au moins 70 %, sans dépasser 85 jours d'alerte par an.

**Verdict : validée de justesse.**
- 70 % des feux couverts, pour 83 jours d'alerte par an (2022-2025).
- Ces jours-là brûle 91 % de la surface, et les 7 feux de plus de 1 ha dont on connaît le FWI y sont tous partis.
- Fragile : en 2024, 1 feu sur 10 seulement est parti un jour d'alerte.

**Matrice de risque :** les 8 communes les plus touchées × les années 2022 à 2025. Chaque case donne le nombre de feux et ceux partis hors alerte avec la classe choisie ; la couleur va du blanc au rouge selon le nombre de feux hors alerte. Avec le seuil « modéré », 19 des 44 feux hors alerte sont à Fontainebleau : 5 sur 5 en 2024, 9 sur 24 en 2025. Le seuil ne suffit pas pour le massif, ce qui justifie la prévention de G1.

### Page 5 : indice bas selon la Météo des forêts (G3)

> Par une prévention ciblée sur le massif de Fontainebleau en juillet-août et la recherche de la cause de chaque feu, le SDIS ferait passer, d'ici le 30 septembre 2027, de 13 à 10 au plus par été les feux partis un jour de risque « faible » (niveau 1 de la Météo des forêts), sans renfort ces jours-là, et connaîtra la cause d'au moins 75 % d'entre eux (38 % aujourd'hui).

**Verdict : à vérifier en 2027 ; l'hypothèse est plausible.**
- 26 feux d'été sur 36 (72 %) partent un jour de risque « faible ».
- 19 d'entre eux partent en juillet-août, et 10 à Fontainebleau.
- La cause est inconnue pour 62 % d'entre eux.

### Page 6 : indice bas selon le FWI EFFIS (G3)

> Par une campagne de prévention auprès des promeneurs du massif de Fontainebleau de mars à mai, le SDIS ramènerait de 12 (printemps 2025) à 5 au plus les feux partis un jour de risque « faible » (FWI sous 11,2) au printemps 2027, sans déclencher le renfort.

**Verdict : à vérifier en 2027 ; l'hypothèse est plausible.**
- 44 feux sur 118 partent un jour de risque « faible », mais ils ne font que 9 % de la surface brûlée.
- Au printemps : 5, 1, 1, puis 12 feux en 2025. La cible a été tenue 3 années sur 4.

### Page 7 : le 77 face à l'Île-de-France (G4)

> En calant son seuil de déclenchement sur ses propres feux, et non sur celui d'un voisin, le SDIS 77 évitera de manquer des feux. Ce choix est justifié si, à danger égal, sa part de jours avec feu dépasse d'au moins 10 points celle de chaque voisin (sur 15 jours connus au moins). Décision avant le 1er juin 2027.

**Verdict : validée.** Au niveau 1 : +10,5 points par rapport au voisin le plus proche ; au niveau 2 : +23 points. Prudence : les voisins n'ont saisi que 3 feux dans la BDIFF en 2024-2025.

### Page 8 : les indices de danger (G5)

> En s'appuyant sur un indice chiffré de Copernicus plutôt que sur la seule Météo des forêts, le SDIS repérera mieux les jours de feu : à budget égal (22 jours d'alerte), au moins 32 % de jours avec feu au lieu de 27 %. Choix de l'indice d'ici le rendu du 11 décembre 2026.

**Verdict : validée.** Deux sous-indices du FWI (DMC et BUI) et le FFMC atteignent 36 % ; le FWI fait 31,8 %, juste sous la cible. On garde le FWI pour déclencher, et on suit le DMC et le BUI en complément.

## Récapitulatif

| Question | Hypothèse (la solution) | Départ | Cible | Échéance | Garde-fou | Verdict |
|---|---|---|---|---|---|---|
| Vue d'ensemble | Agir sur la cause, puis sur les grands feux | 28 % ; 15 départs/an dans le massif | 70 % ; 12 au plus | Saison 2027 | ≤ 85 jours d'alerte | Diagnostic validé, effet en 2027 |
| G1 | Interdiction du feu contrôlée, prévention, guet et patrouilles dans le massif | 15 départs/an | 12 au plus | 30/09/2027 | Aucun feu > 1 ha | Diagnostic validé, effet en 2027 |
| G2 Météo des forêts | Déclencher dès un niveau de la Météo des forêts | 28 % | 70 % | 01/06/2027 | ≤ 85 jours d'alerte | Non validée |
| G2 FWI | Déclencher dès un risque « modéré » prévu | 28 % | 70 % | 01/06/2027 | ≤ 85 jours d'alerte | Validée de justesse (70 %, 83 j) |
| G3 été | Prévention en juillet-août, enquête de cause | 13 feux ; 38 % de causes connues | 10 au plus ; 75 % | 30/09/2027 | Pas de renfort | À vérifier en 2027 |
| G3 printemps | Prévention auprès des promeneurs, mars-mai | 12 feux (2025) | 5 au plus | 31/05/2027 | Pas de renfort | À vérifier en 2027 |
| G4 | Seuil calé sur les feux du 77 | Écart avec les voisins | ≥ 10 points | 01/06/2027 | ≥ 15 jours connus | Validée (+10,5 et +23) |
| G5 | Indice chiffré plutôt que la seule Météo des forêts | 27 % | 32 % | 11/12/2026 | 22 jours d'alerte | Validée (DMC, BUI 36 %) |

## Limites

- **Peu de saisons :** 2 pour la Météo des forêts (2024-2025), 4 pour le FWI (2022-2025). Les verdicts sont fragiles, en particulier les années calmes comme 2024.
- **Les départs de feu varient beaucoup d'une année à l'autre** (de 4 à 32 dans le massif) : l'effet de G1 devra être comparé à des années au danger semblable.
- **Cause inconnue pour 53 % des feux du 77 :** les parts « sur les feux dont la cause est connue » reposent sur 119 feux.
- **Les objectifs de 2027 ne pourront pas être vérifiés avec la BDIFF**, qui publie avec un an de retard : il faudra les relevés d'interventions du SDIS 77 (R7).
- **Le FWI de Copernicus est une réanalyse**, pas la prévision reçue la veille : il faudra utiliser la prévision d'EFFIS ou de Météo-France (R3).
- **Les cibles 85 jours, 12 départs et 75 % de causes connues** sont proposées par le groupe : la direction du SDIS doit les valider.
