# Objectifs SMART du tableau de bord

Avec le professeur, nous avons relevé que les problématiques affichées sur les pages du tableau de bord (`dashboard/tableau_de_bord_sdis77.pbix`) ne sont pas des objectifs SMART. Ce document analyse chaque page, propose une formulation SMART et décrit ce qui a changé dans le tableau de bord pour la mesurer.

**Deuxième retour du professeur :** les pages n'étaient pas assez explicites. Par exemple, « Où partent les feux ? » n'avait pas de contexte et ne suivait pas le principe d'entonnoir. Les objectifs n'étaient pas assez clairs ni assez approfondis, et ils ne proposaient pas de solution assez solide. La section 0 décrit la nouvelle structure des pages. Chaque objectif est maintenant écrit sous la forme **résultat + échéance + condition (garde-fou) + situation de référence**.

Les objectifs de `kpi/objectifs.md` restent la référence. Ici, on remplace leurs valeurs entre crochets par les valeurs mesurées. Tous les chiffres sont recalculés par `docs/analyse/objectifs_smart.py`, à partir des CSV de `data/gold/csv/`.

## La méthode SMART

Un objectif SMART est clair, concret et réutilisable. Il remplit cinq critères :

| Critère | Question à se poser |
|---|---|
| **S**pécifique | Sur quoi exactement ? Quel périmètre, quelle population ? |
| **M**esurable | Avec quel indicateur, quelle valeur de départ et quelle cible chiffrée ? |
| **A**tteignable | La cible a-t-elle déjà été atteinte, ou peut-elle l'être avec les moyens prévus ? |
| **R**éaliste (ou pertinent) | Sert-il la commande du SDIS 77 : où concentrer les moyens, quand déclencher ? |
| **T**emporel | Pour quand ? |

## 0. Structure de chaque page : l'entonnoir

Chaque page suit les 6 étapes du cours de data storytelling. Elle se lit de haut en bas, du général au particulier :

| Zone | Étape | Contenu |
|---|---|---|
| Titre | Message | Le titre donne la réponse, pas le sujet. Exemple : « Un feu sur deux part de Fontainebleau, et ce chaque année depuis 2016 » |
| Bande du haut | ① Contexte | Qui décide, quelle contrainte, pourquoi la question se pose |
| | ② Question clé | La question analytique, en une phrase |
| | ③ Objectif SMART | Résultat chiffré, échéance, condition (garde-fou), situation de référence |
| Milieu | Graphiques | La preuve : un graphique, une idée |
| Bande du bas | ④ Faits marquants | 2 à 4 chiffres clés |
| | ⑤ Insight | Ce que ça signifie pour le SDIS, en une ou deux phrases |
| | ⑥ Recommandation et impact attendu | Une action principale : qui, quoi, où, quand, et son effet chiffré (fiche dans `kpi/04_recommandations_sdis.md`) |
| Pied | Sources | Sources, périmètre et limites de lecture |

La page « Où partent les feux ? » ajoute un **entonnoir géographique** en tête : Île-de-France (291 feux) → Seine-et-Marne (251) → 3 communes du massif (147) → Fontainebleau (123). Ces cartes suivent le segment Année : sur 2024-2025, on lit 71 → 65 → 33 → 29. La dernière page devient une **synthèse** : la commande, la réponse en une phrase, le calendrier 2027 et la matrice bénéfice / coût en trois colonnes.

## 1. Diagnostic : les problématiques de départ

| Page | Problématique affichée aujourd'hui | S | M | A | R | T | Verdict |
|---|---|---|---|---|---|---|---|
| 1. Vue d'ensemble | « Feux de forêt en Île-de-France, 2016-2025 : combien, où et quelle surface » | Partiel | Oui | Non | Partiel | Non | Description, pas un objectif |
| 2. Où partent les feux ? (G1) | « Les communes où les feux démarrent, et si ce sont toujours les mêmes » | Oui | Partiel | Non | Oui | Non | Question d'analyse |
| 3. Déclencher selon la Météo des forêts (G2) | « Indice officiel Météo-France, 4 niveaux prévus la veille, étés 2024-2025 » | Partiel | Non | Non | Oui | Non | Action, sans cible |
| 4. Déclencher selon le FWI EFFIS (G2) | « Indice européen EFFIS (Copernicus), valeur chiffrée toute l'année, 2022-2025 » | Partiel | Non | Non | Oui | Non | Action, sans cible |
| 5. Indice bas selon la Météo des forêts (G3) | « Les feux partis un jour de niveau 1 (faible), étés 2024-2025 » | Oui | Partiel | Non | Oui | Non | Description |
| 6. Indice bas selon le FWI EFFIS (G3) | « Les feux partis avec un FWI sous la classe choisie, toute l'année, 2022-2025 » | Oui | Partiel | Non | Oui | Non | Description |
| 7. Le 77 face à l'Île-de-France (G4) | « Part des jours avec feu par niveau de danger, département par département » | Oui | Oui | Non | Partiel | Non | Indicateur, sans cible ni décision |
| 8. Les indices de danger (G5) | « Les sous-indices du FWI les jours avec feu et sans feu » | Partiel | Partiel | Non | Partiel | Non | Description |
| 9. Sources et limites | « D'où viennent les données et ce qu'elles ne disent pas » | — | — | — | — | — | Page de documentation, pas d'objectif |

**Ce qui manque partout :** une **cible chiffrée** (A) et une **échéance** (T). Les périodes affichées (« 2016-2025 », « étés 2024-2025 ») sont les périodes des données, pas des échéances. Les pages décrivent la situation, mais ne disent pas quel résultat viser ni quand.

## 2. Les objectifs reformulés

Chaque objectif s'affiche dans l'encadré ③ de sa page. Il est construit selon le modèle du cours : **« D'ici [échéance], faire passer [indicateur] de [référence] à [cible], sans [garde-fou] »**. Les recommandations R1 à R9 sont détaillées dans `kpi/04_recommandations_sdis.md`.

### Page 1 : vue d'ensemble

> **Objectif SMART :** avant le 1er juin 2027, adopter un plan de saison qui fasse passer de 28 % à au moins 70 % la part des feux du 77 partis un jour d'alerte, sans dépasser 85 jours d'alerte par an, et qui place guet et patrouilles là où partent au moins 50 % des feux (pages 2 à 4).
>
> **Message :** 251 feux en 10 ans : le 77 porte 86 % des feux de forêt d'Île-de-France.

| Critère | Contenu |
|---|---|
| S | Les feux de forêt de la Seine-et-Marne et les deux leviers de la commande : déclenchement et placement des moyens |
| M | Les deux indicateurs des pages 2 et 4, et le nombre de feux par an (moyenne 2016-2025 : 25,1) |
| A | Les deux cibles sont déjà atteintes sur les données passées (pages 2 et 4) |
| R | C'est la commande : où concentrer les moyens, à partir de quel niveau déclencher |
| T | Saison 2027 |

**Changement dans le tableau de bord :** une ligne « Moyenne du 77, 2016-2025 : 25 feux » sur le graphique des feux par année, pour situer 2027 par rapport à une année ordinaire. La note « So what ? » est corrigée : de 7 à **62** feux par an dans le 77 (67 était le total de l'Île-de-France en 2020).

### Page 2 : où partent les feux ? (G1)

> **Objectif SMART :** d'ici le 30 septembre 2027, placer guet et patrouilles fixes sur 3 communes au plus d'où partent au moins 50 % des feux du 77 (44,6 % avec Fontainebleau seule en 2024-2025), sans que plus de 20 % de la surface brûlée parte hors de ces communes.
>
> **Message :** un feu sur deux part de Fontainebleau, et ce chaque année depuis 2016.

**Contexte ajouté :** guet et patrouilles ne peuvent pas couvrir les 507 communes du 77, et 100 communes d'Île-de-France ont eu au moins un feu en 10 ans. Il faut choisir. **Garde-fou :** surface brûlée hors zone 12,9 % sur 2024-2025, sous les 20 %.

Attention au sens : on ne cherche pas à avoir plus de feux dans ces communes. Les feux partent où ils partent ; c'est **la surveillance qu'on place là où partent les feux**. Les 50 % mesurent si les moyens sont au bon endroit.

| Critère | Contenu |
|---|---|
| S | Les départs de feu du 77, selon la commune de départ (code INSEE de la BDIFF) |
| M | Part des feux dans la zone surveillée. Valeur de départ : 44,6 % (Fontainebleau seule, 2024-2025). Cible : 50 % |
| A | Avec Fontainebleau, Noisy-sur-École et Nemours, communes choisies sur 2016-2023, on obtient 50,8 % sur 2024-2025, hors échantillon |
| R | Plafond de 3 communes, lié au budget. Au-delà, chaque commune n'ajoute que 1 à 3 points |
| T | Fin de la saison 2027 (30 septembre) |

**Changement dans le tableau de bord :** deux cartes ajoutées, « Part des feux : Fontainebleau seule » et « Part des feux : zone de 3 communes (objectif ≥ 50 %) ». Elles suivent les segments Département et Année : en choisissant 2024 et 2025, on lit la mesure hors échantillon. Le graphique « Année par année » est raccourci pour leur faire de la place.

### Page 3 : déclencher selon la Météo des forêts (G2)

> **Objectif SMART :** avant le 1er juin 2027, choisir un seuil qui fasse passer de 28 % (niveau 2) à au moins 70 % la part des feux partis un jour d'alerte, sans dépasser 85 jours d'alerte par an ni 85 % d'alertes sans feu.
>
> **Message :** la Météo des forêts laisse passer 7 feux d'été sur 10 : elle ne peut pas servir seule de seuil.

**Feu couvert** = feu parti un jour d'alerte : ce jour-là, le dispositif renforcé était en place.

| Critère | Contenu |
|---|---|
| S | Le niveau de la Météo des forêts, prévu la veille, à partir duquel le dispositif renforcé est déclenché dans le 77 |
| M | Feux couverts (%) et jours d'alerte par an, pour chaque seuil possible |
| A | Cible calée sur le meilleur résultat obtenu avec un indice (FWI Modéré : 70 %, 83 jours) |
| R | 85 jours d'alerte par an : le volume que le FWI Modéré demande déjà. À confirmer avec la direction du SDIS selon le budget |
| T | Avant le 1er juin 2027, début de la publication de la Météo des forêts |

**Résultat :** objectif **non atteint** avec la Météo des forêts. Dès le niveau 2 : 11 jours par an, mais 28 % des feux. Dès le niveau 1 : 100 % des feux, mais 120 jours par an, tout l'été.

**Changement dans le tableau de bord :** le graphique de droite montrait la part des jours avec feu par niveau. Il montre maintenant, **si l'on déclenche dès ce niveau**, les feux couverts et les alertes sans feu, avec une ligne d'objectif à 70 %. On lit directement si un niveau atteint l'objectif.

### Page 4 : déclencher selon le FWI EFFIS (G2)

> **Objectif SMART :** avant le 1er juin 2027, retenir la classe FWI qui fasse passer de 28 % à au moins 70 % la part des feux partis un jour d'alerte, sans dépasser 85 jours d'alerte par an (mesure sur 2022-2025).
>
> **Message :** avec le FWI Modéré, 70 % des feux partent un jour d'alerte, pour 83 jours par an.

| Critère | Contenu |
|---|---|
| S | La classe EFFIS du FWI max du département à partir de laquelle on déclenche, toute l'année |
| M | Feux couverts (%) et jours d'alerte par an, par classe, 2022-2025 |
| A | Atteint dès la classe Modéré (FWI ≥ 11,2) : 70,3 % des feux, 83 jours par an |
| R | Le FWI couvre aussi le printemps, quand la Météo des forêts n'est pas publiée |
| T | Avant le 1er juin 2027 |

**Résultat :** objectif **atteint de justesse** par la classe Modéré. **Fragile :** en 2024, année calme, elle n'a couvert qu'un feu sur 10 (2022 : 86 %, 2023 : 72 %, 2025 : 71 %).

**Changement dans le tableau de bord :** une ligne d'objectif à 70 % sur le graphique par classe.

### Page 5 : indice bas selon la Météo des forêts (G3)

> **Objectif SMART :** d'ici le 30 septembre 2027, faire passer de 13 à 10 au plus par été les feux du 77 partis un jour de niveau 1, sans déclencher le renfort ces jours-là, et connaître la cause d'au moins 75 % d'entre eux (38 % aujourd'hui).
>
> **Message :** 72 % des feux d'été partent un jour de danger « faible », souvent sans cause connue.

| Critère | Contenu |
|---|---|
| S | Les feux d'été du 77 partis un jour où la Météo des forêts annonce le niveau 1 |
| M | Nombre par été. Départ : 6 en 2024, 20 en 2025 (13 en moyenne). Cible : 10 au plus |
| A | 2024 est déjà sous la cible. 10 des 26 feux sont à Fontainebleau et 19 en juillet-août : on peut cibler |
| R | Ces jours-là, le dispositif renforcé n'est pas déclenché. Il faut une action légère : prévention, patrouilles |
| T | Fin de l'été 2027 (30 septembre) |

**Changement dans le tableau de bord :** le texte de définition est remplacé par un petit graphique « Feux de niveau 1 par été (objectif ≤ 10) », avec une ligne à 10. La définition est déplacée dans la zone « Lecture ».

### Page 6 : indice bas selon le FWI EFFIS (G3)

> **Objectif SMART :** du 1er mars au 31 mai 2027, faire passer de 12 (printemps 2025) à 5 au plus les feux du 77 partis avec un FWI faible (< 11,2), sans déclencher le renfort ces jours-là.
>
> **Message :** au printemps, les feux partent avant que l'indice ne monte : 12 en 2025.

| Critère | Contenu |
|---|---|
| S | Les feux du 77 partis au printemps avec un FWI de classe Faible, que le dispositif déclenché sur l'indice ne couvre pas |
| M | Nombre par printemps. Départ : 5 (2022), 1 (2023), 1 (2024), 12 (2025). Cible : 5 au plus |
| A | Cible tenue 3 printemps sur 4. 9 des 19 feux de printemps sont à Fontainebleau |
| R | Pas de dispositif complet ces jours-là. Action de prévention, peu coûteuse |
| T | Printemps 2027 (1er mars au 31 mai) |

**Changement dans le tableau de bord :** le texte de définition est remplacé par un graphique « Printemps (mars-mai) : feux à FWI faible, par an (objectif ≤ 5) ». Ce graphique est fixé sur la classe Faible et sur les mois de mars à mai : le segment Classe EFFIS de la page ne le filtre pas. La définition est déplacée dans « Précision ».

### Page 7 : le 77 face à l'Île-de-France (G4)

> **Objectif SMART :** avant le 1er juin 2027, adopter un seuil propre au 77 si, à danger égal, sa part de jours avec feu dépasse d'au moins 10 points celle de chaque voisin, sur au moins 15 jours connus par case.
>
> **Message :** à danger égal, le 77 a au moins 5 fois plus de jours avec feu que ses voisins.

| Critère | Contenu |
|---|---|
| S | La part des jours avec feu par niveau de la Météo des forêts : 77 contre 78, 91 et 95 |
| M | Écart en points. Niveau 1 : 11 % contre 0,5 % au plus (+10,5). Niveau 2 : 28,6 % contre 5,6 % au plus (+23) |
| A | Les taux reposent sur 17 à 26 jours connus par département au niveau 2, et plus de 200 au niveau 1 |
| R | Décide si le 77 peut copier le seuil d'un voisin, ou doit avoir le sien |
| T | Avant le 1er juin 2027 |

**Résultat :** critère atteint aux deux niveaux, donc **seuil propre au 77**. Il faut rester prudent : les voisins ont très peu de feux saisis dans la BDIFF (3 en 2024-2025, voir la fiche G4).

**Changement dans le tableau de bord :** aucun sur les graphiques. La matrice montre déjà le taux et le nombre de jours connus. Seuls le sous-titre et la note ont changé.

### Page 8 : les indices de danger (G5)

> **Objectif SMART :** avant le 11 décembre 2026, trouver un indice dont les 22 jours les plus dangereux (le budget du niveau 2) comptent au moins 32 % de jours avec feu, contre 27 % pour la Météo des forêts.
>
> **Message :** les jours de feu, le danger météo est 3 fois plus élevé : les indices chiffrés les repèrent mieux.

Autrement dit : à budget égal (22 jours d'alerte), quel indice tombe le plus souvent sur un jour où un feu part ?

| Critère | Contenu |
|---|---|
| S | Les indices de Copernicus (FWI, FFMC, DMC, DC, ISI, BUI) comparés au niveau de la Météo des forêts, dans le 77 |
| M | Part des jours avec feu parmi les 22 jours où l'indice est le plus haut (étés 2024-2025). Météo des forêts : 27,3 % |
| A | Même nombre de jours d'alerte (22) : même coût, la comparaison est équitable |
| R | Dit sur quel indice déclencher (G2) |
| T | Rendu du 11 décembre 2026 |

**Résultat :** objectif **atteint par DMC, BUI et FFMC** : 36,4 %. Le FWI, qui combine ces sous-indices, est juste sous la cible : 31,8 %. DC et ISI : 18,2 %. On garde le FWI pour déclencher, car il existe toute l'année et a des classes EFFIS reconnues, et on suit DMC et BUI en complément. À confirmer sur plus de saisons : 22 jours seulement.

**Changement dans le tableau de bord :** aucun sur les graphiques. Ce calcul à nombre de jours égal demanderait une nouvelle mesure DAX : il est fait dans `docs/analyse/objectifs_smart.py`. Les six graphiques de moyennes restent comme contexte. Le sous-titre et la note donnent le résultat.

### Page 9 : synthèse, sources et limites

Pas d'objectif propre : c'est la conclusion de l'entonnoir. Message : « Notre réponse : surveiller le massif, déclencher sur le FWI, prévenir au printemps ». La page reprend la commande, la réponse en une phrase, le calendrier 2027 et les recommandations classées par bénéfice / coût.

## 3. Récapitulatif

| Page | Indicateur | Départ | Cible | Échéance | Atteint sur les données ? |
|---|---|---|---|---|---|
| 2 (G1) | Part des feux du 77 partis dans les communes surveillées | 44,6 % (1 commune) | ≥ 50 %, 3 communes au plus | 30/09/2027 | Oui : 50,8 % hors échantillon |
| 3 (G2) | Feux partis un jour d'alerte / jours d'alerte, Météo des forêts | 28 %, 11 j/an (niveau 2) | ≥ 70 %, ≤ 85 j/an | 01/06/2027 | Non |
| 4 (G2) | Feux partis un jour d'alerte / jours d'alerte, FWI | 41 %, 36 j/an (Élevé) | ≥ 70 %, ≤ 85 j/an | 01/06/2027 | Oui : Modéré, 70,3 %, 83 j/an |
| 5 (G3) | Feux d'été partis au niveau 1 ; cause connue | 13 par été ; 38 % | ≤ 10 ; ≥ 75 % | 30/09/2027 | À mesurer en 2027 |
| 6 (G3) | Feux de printemps à FWI faible | 12 (2025) | ≤ 5 | 31/05/2027 | À mesurer en 2027 |
| 7 (G4) | Écart 77 / voisins, au même niveau | +10,5 pts (niv. 1), +23 pts (niv. 2) | ≥ 10 points | 01/06/2027 | Oui |
| 8 (G5) | Jours avec feu à 22 jours d'alerte | 27,3 % (Météo des forêts) | ≥ 32 % | 11/12/2026 | Oui : DMC, BUI, FFMC 36,4 % ; FWI 31,8 % (de justesse sous 32 %) |

## 4. Limites

- **Deux saisons seulement** pour la Météo des forêts (2024-2025), quatre pour le FWI (2022-2025). Les cibles sont fragiles, en particulier les années calmes comme 2024.
- **Les objectifs de 2027 ne pourront pas être vérifiés avec la BDIFF**, qui publie avec un an de retard. Il faudra les relevés d'interventions du SDIS 77.
- **Le FWI de Copernicus est une réanalyse**, pas la prévision reçue la veille : le seuil doit être traduit par Météo-France.
- **Les cibles « 85 jours » et « 3 communes »** viennent des données, pas du budget du SDIS. La direction doit les valider.
- **À vérifier dans Power BI Desktop :** les encadrés, l'entonnoir et les lignes d'objectif ont été ajoutés directement dans les fichiers du rapport (format PBIR). Les pages font maintenant 1280 × 1060. Ouvrir le `.pbix` et contrôler chaque page avant de le présenter.
