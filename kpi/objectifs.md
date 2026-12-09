# Objectifs SMART — SDIS 77, saison 2027

## 1. Commande et rétroaction

La commande du SDIS 77 consiste à déterminer où concentrer les moyens et quand déclencher le dispositif renforcé, sous contrainte budgétaire.

À partir du diagnostic (`kpi/diagnostic.md`) et du référentiel des objectifs SMART du tableau de bord du SDIS 77, on remonte des cibles aux questions analytiques, aux enjeux et aux actions.

Les cibles sont des résultats attendus, non des résultats acquis. Les hypothèses sont les relations ou performances à tester.

### Jeux de données de base

| Jeu de données | Couverture des fichiers du dépôt | Données |
|---|---|---|
| BDIFF | 2016–2025 | Départs de feu, communes, causes et surfaces brûlées. |
| Météo des forêts | Saisons 2024–2026 | Niveaux de danger par jour et par département, publiés de juin à septembre. |
| Copernicus (CEMS, indices FWI) | 2022–2025 en années complètes, puis 2026 jusqu'au 31 août | Indices de danger, dont le FWI et ses sous-indices. |

La provenance et la couverture des fichiers sont détaillées dans [l'inventaire des sources](../data/bronze/SOURCES.md).

### Période commune utilisée pour les croisements

La période historique de comparaison est **2024–2025**. Les comparaisons entre la Météo des forêts et le FWI retiennent uniquement les dates de juin à septembre pour lesquelles les deux indicateurs et le statut des feux sont renseignés sur le même périmètre. Pour chaque comparaison, toutes les règles sont évaluées sur le même calendrier et avec les mêmes données de feux.

| Axes | Jeux de données retenus | Période d'analyse |
|---|---|---|
| G2.1 et G2.2 | BDIFF, Météo des forêts et Copernicus | Mêmes dates admissibles de juin à septembre 2024 et 2025. Le taux de couverture des deux règles est calculé sur le même ensemble de départs de feu. |
| G3.1 | BDIFF et Météo des forêts | Dates admissibles de juillet et août 2024 et 2025. |
| G4 | BDIFF et Météo des forêts | Dates admissibles de juin à septembre 2024 et 2025, communes aux départements comparés. |
| G5 | BDIFF, Météo des forêts et Copernicus | Mêmes dates admissibles de juin à septembre 2024 et 2025. Sélectionner 22 jours d'alerte par règle à partir de ce même calendrier. |

Les références descriptives qui mobilisent uniquement la BDIFF conservent leur période propre. G1 s'appuie sur l'historique 2016–2025 du massif. G3.2 prend pour référence mars à mai 2025. Pour les bilans de 2027, comparer les mêmes intervalles saisonniers dans le même périmètre.

Les résultats historiques présentés sont repris du référentiel sans nouveau calcul. Le [journal des décisions](../docs/journal-des-decisions.md) documente une série FWI 2022–2025 en année entière pour le tableau de bord. Pour interpréter les résultats historiques sur la période commune, il faut vérifier les dates effectivement utilisées et recalculer les résultats si les calendriers diffèrent.

## 2. Objectif stratégique global

Pour la saison 2027, ramener les départs de feu dans le massif de Fontainebleau de 15 par an à 12 au maximum et couvrir au moins 70 % des départs de feu du département de Seine-et-Marne par des jours de dispositif renforcé, contre 28 % en référence, avec au maximum 85 jours d'alerte par an.

Prioriser la prévention des imprudences et le déclenchement du renfort dès un risque FWI au moins modéré.

Le bilan sera réalisé au 30 septembre 2027 pour le massif et en fin de saison pour la couverture des départs, avec vérification du plafond annuel.

Le massif désigne Fontainebleau, Noisy-sur-École et Nemours selon le référentiel.

Les résultats attendus sont :

- Une réduction de 20 % du nombre de départs de feu dans le massif.
- Une augmentation de 42 points de pourcentage de la couverture des départs.
- Un maximum de 85 jours d'alerte par an.

Le plafond de jours constitue un indicateur indirect de la contrainte budgétaire, et non une mesure des dépenses réelles.

## 3. Trois formulations par question

### G1 — Localisation et causes des départs de feu

**Question analytique :** Où partent les incendies et pourquoi ?

**Action envisagée :** Renforcer la prévention, les contrôles de l'ONF et de la gendarmerie, le guet et les patrouilles dans le massif de Fontainebleau.

**Objectif métier :** Réduire les départs de feu et limiter leur propagation.

**Objectif SMART :** Au 30 septembre 2027, ramener le nombre de départs de feu dans le massif de Fontainebleau de 15 par an à 12 au maximum, sans qu'aucun incendie ne dépasse une surface brûlée de 1 hectare. Comparer des périodes homogènes.

### G2.1 — Déclenchement selon la Météo des forêts

**Question analytique :** Quel niveau de la Météo des forêts permet de couvrir les départs de feu tout en respectant la contrainte budgétaire ?

**Action envisagée :** Tester différents seuils de déclenchement du dispositif renforcé.

**Objectif métier :** Sélectionner une règle de déclenchement performante.

**Objectif SMART :** Au 1er juin 2027, sélectionner, si elle existe, une règle de déclenchement fondée sur la Météo des forêts permettant historiquement de couvrir au moins 70 % des départs de feu, contre 28 % en référence, avec un maximum de 85 jours d'alerte par an. Dans le cas contraire, documenter son rejet.

### G2.2 — Déclenchement selon le FWI

**Question analytique :** L'indice FWI prévu permet-il d'atteindre simultanément la cible de couverture et la contrainte de jours d'alerte ?

**Action envisagée :** Préparer le dispositif renforcé la veille lorsque l'indice FWI prévu annonce un risque au moins modéré.

**Objectif métier :** Améliorer le ciblage temporel du dispositif renforcé.

**Objectif SMART :** Au 1er juin 2027, retenir une règle de déclenchement fondée sur le FWI permettant historiquement de couvrir au moins 70 % des départs de feu, contre 28 % en référence, sans dépasser 85 jours d'alerte par an. Mesurer ensuite ces deux résultats pendant la saison 2027.

### G3.1 — Incendies estivaux par risque faible

**Question analytique :** Quels incendies surviennent en juillet et août malgré un niveau de risque faible ?

**Action envisagée :** Mettre en place une prévention ciblée dans le massif et rechercher systématiquement les causes des incendies.

**Objectif métier :** Réduire les départs de feu par risque faible et améliorer la connaissance de leurs causes.

**Objectif SMART :** Au 30 septembre 2027, ramener le nombre d'incendies estivaux survenant par risque faible de 13 à 10 au maximum et augmenter la proportion d'incendies dont la cause est connue de 38 % à au moins 75 %, sans déclencher de dispositif renforcé planifié ces jours-là.

### G3.2 — Incendies printaniers

**Question analytique :** Les incendies printaniers justifient-ils une campagne de prévention spécifique ?

**Action envisagée :** Organiser une campagne de prévention auprès des promeneurs du massif entre mars et mai.

**Objectif métier :** Réduire les départs de feu au printemps.

**Objectif SMART :** Au 31 mai 2027, ramener à 5 au maximum le nombre de départs de feu printaniers dans le périmètre ciblé, contre 12 au printemps 2025, sans déclencher de dispositif renforcé planifié.

### G4 — Comparaison avec les départements voisins

**Question analytique :** À niveau de danger équivalent, le département de Seine-et-Marne présente-t-il une fréquence d'incendies différente de celle des départements voisins ?

**Action envisagée :** Comparer les fréquences d'incendies par niveau de danger et calibrer localement le seuil de déclenchement.

**Objectif métier :** Éviter de transposer un seuil inadapté aux caractéristiques du département.

**Objectif SMART :** Au 1er juin 2027, déterminer si la Seine-et-Marne présente un écart d'au moins 10 points de pourcentage avec les départements voisins à niveau de danger équivalent, en limitant la comparaison aux catégories comportant au moins 15 jours connus, et justifier le choix d'un seuil propre au département si cet écart est confirmé.

### G5 — Sélection du meilleur indice de danger

**Question analytique :** Quel indice de danger distingue le mieux les jours avec incendie des jours sans incendie, à nombre de jours d'alerte constant ?

**Action envisagée :** Comparer la Météo des forêts aux indices Copernicus, notamment FWI, DC, DMC, FFMC et BUI.

**Objectif métier :** Améliorer la pertinence des jours d'alerte.

**Objectif SMART :** Au 11 décembre 2026, identifier un indice permettant d'atteindre au moins 32 % de jours d'alerte avec incendie, contre 27 % pour la Météo des forêts, en conservant un nombre identique de 22 jours d'alerte sur le périmètre commun de 2024–2025 défini à la section 1.

## 4. Situation de référence, cibles et verdicts

| Axe | Situation initiale | Cible | Échéance | Garde-fou |
|---|---|---|---|---|
| G1 | 15 départs/an | ≤ 12 | 30/09/2027 | Aucun feu > 1 ha |
| G2.1 | 28 % | ≥ 70 % | 01/06/2027 | ≤ 85 jours/an |
| G2.2 | 28 % | ≥ 70 % | 01/06/2027 | ≤ 85 jours/an |
| G3.1 | 13 feux ; 38 % de causes connues | ≤ 10 feux ; ≥ 75 % | 30/09/2027 | Pas de renfort planifié |
| G3.2 | 12 feux | ≤ 5 feux | 31/05/2027 | Pas de renfort planifié |
| G4 | Écart à danger égal | ≥ 10 points | 01/06/2027 | ≥ 15 jours connus par catégorie |
| G5 | 27 % | ≥ 32 % | 11/12/2026 | 22 jours d'alerte |

### Verdicts issus des données historiques

| Axe | Verdict | Justification |
|---|---|---|
| G1 | Diagnostic validé | 58,6 % des feux partent du massif ; 77 % des causes connues sont des imprudences. |
| G2.1 | Hypothèse non validée | 28 % de couverture avec 11 jours ou 100 % avec 120 jours. |
| G2.2 | Résultat historique du référentiel, à vérifier sur la période commune | 70 % de couverture avec 83 jours d'alerte dans le référentiel. |
| G3.1 | À vérifier en 2027 | L'efficacité de la prévention reste à mesurer. |
| G3.2 | À vérifier en 2027 | L'efficacité de la campagne reste à mesurer. |
| G4 | Hypothèse historiquement validée | Écarts observés de +10,5 et +23 points. |
| G5 | Hypothèse historiquement validée | DMC et BUI atteignent 36 %. Le FWI seul atteint 31,8 %, en dessous de la cible stricte. |

## 5. Vérification des critères SMART

### S — Spécifique

| Axe | Périmètre |
|---|---|
| G1 | Départs de feu et surface brûlée dans le massif. |
| G2.1 | Seuil de déclenchement de la Météo des forêts dans le 77. |
| G2.2 | Seuil FWI prévu dans le 77. |
| G3.1 | Incendies estivaux par risque faible et leurs causes. |
| G3.2 | Incendies entre mars et mai. |
| G4 | Comparaison interdépartementale à danger équivalent. |
| G5 | Comparaison des indices de danger dans le 77. |

### M — Mesurable

| Axe | Critère de réussite |
|---|---|
| G1 | Au maximum 12 départs et aucun feu dépassant 1 ha. |
| G2.1 | Au moins 70 % de couverture et au maximum 85 jours. |
| G2.2 | Au moins 70 % de couverture et au maximum 85 jours. |
| G3.1 | Au maximum 10 feux et au moins 75 % de causes connues. |
| G3.2 | Au maximum 5 feux. |
| G4 | Écart d'au moins 10 points de pourcentage. |
| G5 | Au moins 32 % de jours d'alerte avec feu. |

### A — Atteignable

| Axe | Évaluation |
|---|---|
| G1 | Réduction cible de 20 %. Faisabilité opérationnelle à confirmer. |
| G2.1 | Atteignabilité non démontrée par les tests rapportés. |
| G2.2 | Le référentiel rapporte 83 jours pour 70 % de couverture. Résultat sur la période commune et performance prévisionnelle à vérifier. |
| G3.1 | Cibles proposées, efficacité non démontrée. |
| G3.2 | Réduction cible de 58,3 %. Faisabilité non démontrée. |
| G4 | Écarts historiques supérieurs à la cible rapportés. |
| G5 | DMC et BUI dépassent historiquement la cible de 32 %. |

### R — Réaliste et pertinent

| Axe | Justification et conditions |
|---|---|
| G1 | Concentration des moyens dans une zone fortement exposée. Coordination et ressources à confirmer. |
| G2.1 | Respect de la contrainte budgétaire, mais absence de règle conforme démontrée. |
| G2.2 | Répond directement à l'arbitrage temporel du SDIS. Disponibilité des prévisions et des moyens à confirmer. |
| G3.1 | Prévention ciblée sans renfort complet. Capacité d'enquête à confirmer. |
| G3.2 | Prévention ciblée auprès des promeneurs. Moyens nécessaires à confirmer. |
| G4 | Justifie l'étude d'un calibrage adapté au département. |
| G5 | Comparaison à nombre de jours constant. Validation métier nécessaire. |

### T — Temporellement défini

| Axe | Échéance |
|---|---|
| G1 | 30 septembre 2027 |
| G2.1 | 1er juin 2027 |
| G2.2 | 1er juin 2027 pour le choix de la règle, bilan en fin de saison 2027 |
| G3.1 | 30 septembre 2027 |
| G3.2 | 31 mai 2027 |
| G4 | 1er juin 2027 |
| G5 | 11 décembre 2026 |

La spécificité, la mesurabilité et les échéances sont explicitées. L'atteignabilité et le réalisme des objectifs opérationnels restent conditionnés à la validation du SDIS.

Une cible chiffrée ne constitue pas, à elle seule, une preuve de faisabilité.

## 6. Définition des indicateurs de performance

### KPI 1 — Nombre de départs de feu

**Objectifs associés :** G1, G3.1 et G3.2.

**Calcul :** Nombre d'incendies distincts recensés dans le périmètre géographique et temporel étudié.

**Unité :** Nombre d'incendies.

### KPI 2 — Taux de couverture des départs de feu

**Objectifs associés :** G2.1 et G2.2.

**Calcul :**

(Nombre de départs de feu survenus un jour d'alerte / Nombre total de départs de feu) × 100.

**Unité :** Pourcentage.

**Cible :** Au moins 70 %.

### KPI 3 — Nombre de jours d'alerte

**Objectifs associés :** G2.1 et G2.2.

**Calcul :** Nombre de dates distinctes de déclenchement du dispositif renforcé.

**Unité :** Jour.

**Cible :** Au maximum 85 jours par an.

### KPI 4 — Taux de connaissance des causes

**Objectif associé :** G3.1.

**Calcul :**

(Nombre d'incendies dont la cause est connue / Nombre total d'incendies étudiés) × 100.

**Unité :** Pourcentage.

**Cible :** Au moins 75 %.

### KPI 5 — Fréquence journalière des incendies par niveau de danger

**Objectif associé :** G4.

**Calcul :**

(Nombre de jours connus avec au moins un incendie / Nombre total de jours connus au niveau de danger étudié) × 100.

**Unité :** Pourcentage.

L'écart entre deux départements est exprimé en points de pourcentage.

### KPI 6 — Taux de pertinence des jours d'alerte

**Objectif associé :** G5.

**Calcul :**

(Nombre de jours d'alerte avec au moins un incendie / Nombre total de jours d'alerte) × 100.

**Unité :** Pourcentage.

**Cible :** Au moins 32 %, à nombre constant de 22 jours d'alerte.

### KPI 7 — Surface maximale brûlée

**Objectif associé :** G1.

**Calcul :** Surface maximale brûlée parmi les incendies recensés dans le massif.

**Unité :** Hectare.

**Cible :** Au maximum 1 hectare.

Une surface inconnue ne doit pas être assimilée à une surface nulle.

### Distinction importante

Le taux de couverture des départs de feu et le taux de pertinence des jours d'alerte sont deux indicateurs différents.

Le premier mesure la proportion des incendies couverts par le dispositif renforcé. Le second mesure la proportion des jours d'alerte pendant lesquels un incendie est effectivement recensé.

Les périodes de référence, le périmètre de G3, la définition du risque faible et les modalités de sélection des 22 jours doivent être confirmés avant calcul.

## 7. Test de cohérence et limites méthodologiques

| Axe | Risque méthodologique |
|---|---|
| G1 | Une diminution des incendies peut résulter de conditions météorologiques favorables plutôt que des actions de prévention. |
| G2 | Une règle performante rétrospectivement ne garantit pas la même performance avec une prévision disponible la veille. |
| G3 | Une diminution des incendies ne démontre pas automatiquement l'efficacité de la campagne de prévention. |
| G4 | Un écart entre départements ne suffit pas à déterminer le seuil optimal de déclenchement. |
| G5 | La sélection du meilleur indice sur les données historiques peut entraîner un surajustement. |

### Limites complémentaires

- Les données BDIFF de 2027 ne seront disponibles qu'ultérieurement. Le suivi opérationnel devra s'appuyer sur les relevés du SDIS 77.
- La Météo des forêts n'étant publiée qu'à partir de juin selon le diagnostic initial, ses résultats ne doivent pas être extrapolés aux incendies printaniers.
- L'utilisation des indices Copernicus dépasse le périmètre initial de la commande et nécessite une validation métier.
- Un nombre identique de jours d'alerte ne garantit pas un coût financier identique.
- L'absence de renfort planifié ne signifie pas l'absence de secours en cas d'incendie.
- Les objectifs de réduction des incendies restent soumis à des facteurs externes, notamment la météo et la fréquentation des espaces forestiers.
- Les verdicts historiques ne constituent pas une preuve de causalité.
- Les données et résultats repris du référentiel n'ont pas fait l'objet d'un nouveau calcul indépendant.
- L'évaluation du ROI nécessite des données relatives aux coûts des moyens, des actions et des dommages évités.

## 8. Recommandations et suivi

| Axe | Recommandation |
|---|---|
| G1 | Prioriser la prévention des imprudences, le guet et les patrouilles dans le massif de Fontainebleau. |
| G2.1 | Ne pas retenir une règle fondée uniquement sur la Météo des forêts si elle ne respecte pas simultanément les deux contraintes. |
| G2.2 | Préparer le déclenchement du dispositif renforcé dès un risque FWI au moins modéré, sous réserve de validation opérationnelle. |
| G3.1 | Mettre en place une prévention estivale ciblée et améliorer la recherche des causes. |
| G3.2 | Organiser une campagne de prévention spécifique au printemps. |
| G4 | Justifier le calibrage local du seuil à partir des caractéristiques du département. |
| G5 | Approfondir l'évaluation de DMC et BUI sans les substituer automatiquement au FWI retenu pour G2. |

### Évaluation des résultats en 2027

Pour chaque objectif opérationnel, le bilan devra présenter :

- La valeur de référence.
- La cible attendue.
- La valeur réellement observée.
- L'écart entre le résultat et la cible.
- Le respect des garde-fous.
- Les limites de mesure.
- La décision de poursuivre, d'ajuster ou d'abandonner l'action.

L'objectif final est de permettre au SDIS 77 de prendre des décisions fondées sur les données, tout en respectant ses contraintes opérationnelles et budgétaires.
