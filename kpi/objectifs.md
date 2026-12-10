# Objectifs

Mis à jour le 10/12/2026, validé par toute l'équipe (décision 010). Il remplace les objectifs du 20/11/2026 (questions G1 à G5, valeurs de départ « à mesurer »), consultables dans l'historique git (commit `087c9a1`).

Tous les chiffres sont recalculés par `python docs/analyse/gravite_et_roi.py` à partir des tables gold. Le détail des objectifs 2027, de leur ROI et de leurs hypothèses est dans `kpi/05_objectifs_smart_et_roi.md`.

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
| G2 (seuil sur la Météo des forêts) | **Q3** (seuil sur le FWI) | La Météo des forêts de niveau 2 ou plus ne couvre que 6 % de la surface et n'est pas publiée en avril-mai (décisions 008 et 011) |
| G3 (feux des jours d'indice bas) | Le palier « vigilance » de **Q3** | Sous 21,3, il brûle 48 m² par jour en moyenne : c'est un garde-fou, pas une question |
| G4 (comparaison avec l'Île-de-France) | Écartée | 3 feux chez les voisins en 2024-2025 (décision 007) |
| G5 (indices détaillés) | Piste pour plus tard | Gain du FFMC sur une seule saison, risque de surapprentissage |
| — | **Q4** (ROI), nouvelle | La commande pose une contrainte de budget : sans coût, pas de recommandation |

La notation qui justifie ces choix est dans la matrice de priorisation (`docs/sources/matrice.md`, section 2).

## 3. Les objectifs SMART

Deux niveaux : **les objectifs d'analyse**, que l'équipe tient pour le rendu ; **les objectifs du SDIS pour 2027**, qui découlent des réponses.

### 3.1 Objectifs d'analyse (rendu du 11/12/2026)

| Q | Objectif SMART | Résultat | Atteint |
|---|---|---|---|
| Q1 | Mesurer, à partir de `feux_de_foret` (BDIFF 2016-2025, 77), la part de la surface brûlée due aux 10 % de feux les plus grands, et celle des feux de 1 000 m² ou plus, d'ici le 11/12/2026 | 10 % des feux font **73 %** de la surface ; les feux de 1 000 m² ou plus (32 % des feux) en font **98 %** | Oui |
| Q2 | Comparer, sur les mêmes feux, les feux de 1 000 m² ou plus aux autres selon 4 critères (créneau horaire, commune, cause, mois), et retenir ceux qui diffèrent de plus de 20 points, d'ici le 11/12/2026 | **L'heure** les distingue nettement : **75 %** des feux graves partent de 13 h à 18 h, contre 43 % des petits (251 feux). **La cause** aussi, mais sur peu de feux : quand elle est connue, travaux et malveillance font 49 % des feux graves contre 21 % des petits, sur 29 feux graves seulement (64 % de causes inconnues). Ni la commune (Fontainebleau : 49 % dans les deux groupes) ni le mois (écart de 5 points au plus) | Oui |
| Q3 | Calculer, pour les seuils EFFIS 11,2, 21,3 et 38 du FWI max du 77, le nombre de jours par an et la part de la surface couverte (feux 2022-2025), et retenir le seuil qui couvre au moins 60 % de la surface en moins de 50 jours par an, d'ici le 11/12/2026 | **21,3** : 36 jours par an, **67 %** de la surface. Combiné au créneau 13 h-18 h : 59 % de la surface en ≈ 180 heures par an | Oui |
| Q4 | Chiffrer, pour chaque palier, le coût annuel, les pertes évitées et le gain pour 1 €, avec des hypothèses sourcées et une fourchette, d'ici le 11/12/2026 | Renfort 2,6 € ; extrême 6 € ; ensemble **4 €** pour 1 €. Sous 21,3 : 0,14 € | Oui, sur hypothèses |

### 3.2 Objectifs du SDIS pour 2027

Un objectif par recommandation, chacun avec un indicateur de résultat et un indicateur de mise en œuvre. Le détail critère par critère est dans `kpi/05_objectifs_smart_et_roi.md`, section 4.

| | Objectif | Départ | Cible au 31/10/2027 | Mise en œuvre |
|---|---|---|---|---|
| O1 · R1 | En renforçant les après-midi où le FWI prévu atteint 21,3, diviser par 2 la surface brûlée par après-midi de renfort | 787 m² (2022-2025) | 400 m² au plus | Renfort en place au moins 95 % de ces jours |
| O2 · R2 | En déclarant « jour extrême » quand le FWI prévu atteint 38, éviter tout grand feu | 1 960 ha en 2026 ; 5 ha au plus en 2016-2025 | Aucun feu de plus de 50 ha | Arrêté pris 100 % de ces jours |
| O3 · R3 | En ne renforçant qu'à partir de 21,3, tenir le budget | ≈ 135 k€ calculés | 140 k€ au plus en année normale, 330 k€ en année comme 2026 | Aucune journée de renfort payée sous 21,3 |

## 4. Test de cohérence : peut-on atteindre l'objectif sans servir la stratégie ?

| Objectif | Comment il pourrait être atteint sans servir la stratégie | Parade |
|---|---|---|
| O1 | Un été humide réduit la surface sans que le renfort y soit pour rien | La surface est rapportée au nombre d'après-midi à risque, pas à l'année |
| O1 | Le renfort est annoncé mais pas en place | Indicateur de mise en œuvre (95 %) |
| O2 | Aucun grand feu en 2027 par simple chance | Indicateur de mise en œuvre (100 %) ; verdict confirmé sur plusieurs années |
| O3 | Budget tenu parce qu'on renforce moins que prévu | Lié à O1 : le taux de mise en œuvre empêche d'économiser sur les jours à risque |

## 5. Limites

- **Les objectifs 2027 ne pourront pas être vérifiés avec la BDIFF**, qui publie avec un an de retard. Il faut les relevés d'intervention du SDIS 77 (NexSIS) et le relevé quotidien `dashboard/modeles/suivi_dispositif_2027.csv`.
- **4 saisons seulement** croisent le FWI et les feux (2022-2025).
- **Le ROI repose sur des hypothèses** : le classement des paliers tient sur toute la fourchette, les montants non.
- **L'heure de la BDIFF est celle de l'alerte**, pas de l'éclosion.
