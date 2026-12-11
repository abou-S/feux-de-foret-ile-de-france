# Objectifs

Mis à jour le 10/12/2026, validé par toute l'équipe (décision 010) ; objectifs SMART revus (décision 015). Il remplace les objectifs du 20/11/2026 (questions G1 à G5, valeurs de départ « à mesurer »), consultables dans l'historique git (commit `087c9a1`).

Tous les chiffres sont recalculés par `python docs/analyse/gravite_et_roi.py` à partir des tables gold. Le détail critère par critère des objectifs, le ROI et ses hypothèses sont dans `kpi/05_objectifs_smart_et_roi.md`.

## 1. La problématique

> **Le SDIS 77 doit choisir où et à partir de quel niveau de danger renforcer son dispositif pour la saison 2027, sans pouvoir renforcer partout tout l'été, alors que le feu de juillet 2026 (≈ 1 960 ha en 3 jours) a brûlé 30 fois plus que les dix années précédentes réunies (65 ha).**

- **Qui :** la direction du SDIS 77.
- **Quel problème :** un budget limité face à un risque qui se concentre dans quelques feux.
- **Quel impact :** chaque journée de renfort mal placée coûte, et un grand feu raté coûte des dizaines de millions d'euros.

## 2. Les questions analytiques

| N° | Question | Périmètre |
|---|---|---|
| Q1 | Quelle part de la surface brûlée est due aux feux les plus grands ? | Feux de forêt du 77 (BDIFF), 2016-2025, 251 feux |
| Q2 | Qu'est-ce qui distingue les feux de 1 000 m² ou plus des autres : l'heure d'alerte, la commune, la cause ou le mois ? | Mêmes feux |
| Q3 | Pour chaque seuil du FWI, combien de jours de renfort faudrait-il par an, et quelle part de la surface brûlée ces jours couvrent-ils ? | FWI max du jour dans le 77 (Copernicus) croisé avec les feux, 2022-2025 ; jours 2022-2026 |
| Q4 | Pour chaque palier de renfort, les pertes évitées dépassent-elles le coût ? | Résultats de Q3 et hypothèses de coût et de valeur (`kpi/05_objectifs_smart_et_roi.md`, section 5) |

Les deux questions de la commande y trouvent leur réponse : **« où » avec Q2** (le massif de Fontainebleau, l'après-midi) et **« à quel niveau » avec Q3 et Q4** (FWI de 21,3 pour le renfort, de 38 pour le palier extrême).

### Chaque question respecte-t-elle les critères ?

| Critère | Q1 | Q2 | Q3 | Q4 |
|---|---|---|---|---|
| Alignée | Dit si le problème est le nombre de feux ou leur gravité | Répond au « où » et au « quand » | Répond au « à quel niveau » | Répond à la contrainte de budget |
| Précise | 77, 2016-2025, surface | 77, 2016-2025, seuil de 1 000 m² | 77, 2022-2025, seuils EFFIS | 3 paliers, année moyenne et année comme 2026 |
| Mesurable | Part de la surface (%) | Répartition des feux graves (%) | Jours par an, part de la surface (%) | Euros, gain pour 1 € |
| Répondable | BDIFF | BDIFF (heure, commune, cause) | BDIFF et Copernicus | Q3 et hypothèses publiques |
| Actionnable | Choisir l'indicateur : surface ou nombre | Choisir le lieu et le créneau ; orienter la prévention | Choisir le seuil | Voter le budget |
| Neutre | Ne suppose pas que la gravité soit concentrée | Teste quatre pistes sans en privilégier une | Compare tous les seuils | La réponse peut être « non » (elle l'est sous 21,3) |

### Ce que deviennent les anciennes questions G1 à G5

| Ancienne question | Devient | Pourquoi |
|---|---|---|
| G1 (communes) | Une partie de **Q2** (la commune) | Fontainebleau concentre 49 % des feux, mais autant des petits que des graves : le lieu dit où placer le renfort, pas quand |
| G2 (seuil sur la Météo des forêts) | **Q3** (seuil sur le FWI) | La Météo des forêts de niveau 2 ou plus ne couvre que 6 % de la surface l'été (1 % sur toute la saison) et n'est pas publiée en avril-mai (décisions 008 et 011) |
| G3 (feux des jours d'indice bas) | Le palier « vigilance » de **Q3** | Sous 21,3, il brûle 48 m² par jour en moyenne : c'est un garde-fou, pas une question |
| G4 (comparaison avec l'Île-de-France) | Écartée | 3 feux chez les voisins en 2024-2025 (décision 007) |
| G5 (indices détaillés) | Piste pour plus tard | Gain du FFMC sur une seule saison, risque de surapprentissage |
| — | **Q4** (ROI), nouvelle | La commande pose une contrainte de budget : sans coût, pas de recommandation |

La notation qui justifie ces choix est dans la matrice de priorisation (`docs/sources/matrice.md`, section 2).

## 3. Les objectifs SMART

Trois objectifs pour le SDIS 77. Chacun part d'une question analytique et de la décision qu'elle nourrit. Les questions Q1 et Q4 n'ont pas d'objectif propre : Q1 fixe l'unité de mesure de tous les objectifs (la gravité des feux, pas leur nombre) ; Q4 sert au classement et au ROI (`kpi/05_objectifs_smart_et_roi.md`, section 5), et la règle de budget devient la condition de l'objectif A.

Chaque cible est choisie pour avoir une **probabilité estimée inférieure à 10 % d'être atteinte sans changement**, selon les hypothèses et l'échantillon historiques (décision 015). Le détail critère par critère (S, M, A, R, T) est dans `kpi/05_objectifs_smart_et_roi.md`, section 4 ; le calcul de chaque indicateur, son bruit et sa règle de lecture dans `kpi/02_fiches_indicateurs.md`. Les valeurs de départ sont calculées par `python docs/analyse/gravite_et_roi.py`.

### Objectif A · Q3 · Renforcer les jours où la surface brûle

- **Question :** Q3, à quel seuil du FWI renforcer ?
- **Décision nourrie :** sur quel indice, et à quel niveau, déclencher le renfort.

| Formulation | |
|---|---|
| Action | Déclencher le renfort sur le FWI prévu au lieu de la Météo des forêts. |
| Objectif | Que les jours de renfort tombent les jours où la surface brûle. |
| **SMART** | **D'ici la fin de la saison 2027 (bilan confirmé sur 2027-2028), faire passer la part de la surface brûlée partie un jour de renfort de 1 % (règle simulée Météo des forêts ≥ 2, 2024-2025) à au moins 60 %, sans renforcer aucun jour où le FWI prévu est sous 21,3.** |

- **Situation de référence :** 1 % (524 m² sur 39 957 m², les 65 feux de 2024-2025). Estimée sous cette règle. Sur les mêmes 65 feux de l'année civile, le FWI aurait couvert 83 %. En se limitant aux dates où les deux indicateurs sont renseignés, les parts sont de 6 % et 37 %.
- **Mise en œuvre :** renfort en place au moins 95 % des jours où le FWI prévu atteint 21,3.

### Objectif B · Q2 · Moins de feux qui deviennent graves l'après-midi

- **Question :** Q2, qu'est-ce qui distingue les feux graves ?
- **Décision nourrie :** où et à quelle heure placer le groupe feux de forêt.

| Formulation | |
|---|---|
| Action | Placer un groupe feux de forêt près du massif de Fontainebleau, de 12 h à 19 h, les jours où le FWI prévu atteint 21,3. |
| Objectif | Que moins de feux de l'après-midi à risque deviennent graves. |
| **SMART** | **D'ici la fin de la saison 2028 (bilan sur au moins 10 feux cumulés depuis 2027), faire passer de 36 % à 15 % au plus la part des feux qui deviennent graves (1 000 m² ou plus) parmi les feux signalés de 13 h (incluse) à 18 h (exclue) un jour où le FWI atteint 21,3, sans que cette part augmente pour les feux partis le matin ou le soir.** |

- **Situation de référence :** 36 % (8 feux graves sur 22, 2022-2025). Mesurée. Condition : 12 % hors du créneau (3 sur 26).
- **Cible :** 15 %. Des cibles testées (15, 20 et 25 %), c'est la seule dont la probabilité estimée reste sous 10 % sur toute la plage testée : 7,3 % au plus, de 10 à 22 feux (25 % : jusqu'à 31 %). À valider avec le SDIS.
- **Mise en œuvre :** la même que l'objectif A (le groupe est le même).

### Objectif C · Q3 · Aucun feu grave les jours extrêmes

- **Question :** Q3, à quel seuil déclencher le palier extrême ?
- **Décision nourrie :** déclencher le palier extrême (second groupe, guet, arrêté sur les travaux en forêt) à un FWI de 38.

| Formulation | |
|---|---|
| Action | Déclarer « jour extrême » quand le FWI prévu atteint 38. |
| Objectif | Qu'aucun feu ne devienne grave les jours extrêmes. |
| **SMART** | **D'ici la fin de la saison 2028 (bilan sur au moins 15 jours extrêmes cumulés depuis 2027), faire passer la part des jours extrêmes (FWI de 38 ou plus) où un feu devient grave (1 000 m² ou plus) de 17 % à 0, avec un arrêté « jour extrême » demandé par le SDIS à la préfecture pour chacun de ces jours.** |

- **Situation de référence :** 17 % (3 jours sur 18, 2022-2025 : le 18 juin, le 18 et le 19 juillet 2022). Mesurée.
- **Cible :** 0 sur au moins 15 jours. Sans changement, la probabilité estimée est de 6,5 % pour 15 jours. À valider avec le SDIS.
- **Mise en œuvre :** arrêté demandé au plus tard la veille à 18 h, 100 % des jours extrêmes.

## 4. Test de cohérence : peut-on atteindre l'objectif sans servir la stratégie ?

| Objectif | Comment il pourrait être atteint sans servir la stratégie | Parade |
|---|---|---|
| A | Renforcer tout l'été : toute la surface tombe un jour de renfort | Condition : aucun jour de renfort sous 21,3 |
| A | Une saison presque sans feu donne un pourcentage sans valeur | Pas de verdict sous 1 ha brûlé dans la saison (fiche A) |
| B | Trop peu de feux l'après-midi : 0 % par hasard | Pas de verdict sous 10 feux cumulés, cible fixée hors du bruit (fiche B) |
| B | Les surfaces proches de 1 000 m² sont estimées à la baisse | Contrôle par échantillon des surfaces entre 500 et 2 000 m² (fiche B) |
| C | Une saison avec peu de jours extrêmes : aucun feu grave par hasard | Pas de verdict sous 15 jours extrêmes cumulés (fiche C) |
| A, B, C | Le renfort ou l'arrêté est annoncé mais pas en place | Indicateurs de mise en œuvre (95 % et 100 %) |

## 5. Limites

- **Les objectifs ne pourront pas être vérifiés avec la BDIFF**, qui publie avec un an de retard. Il faut les relevés d'intervention du SDIS 77 (NexSIS) et le relevé quotidien `dashboard/modeles/suivi_dispositif_2027.csv`.
- **4 saisons seulement** croisent le FWI et les feux (2022-2025).
- **Peu d'événements :** environ 5 feux par an l'après-midi d'un jour à 21,3 (B), 0 à 15 jours extrêmes par an (C). Si 2027-2028 n'en comptent pas assez, le bilan est prolongé d'une saison.
- **Le ROI repose sur des hypothèses** : le classement des paliers tient sur toute la fourchette, les montants non.
- **L'heure de la BDIFF est celle de l'alerte**, pas de l'éclosion.
