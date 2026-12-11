# Matrice questions × sources

L'analyse porte sur la **gravité** des feux (surface brûlée) plutôt que sur leur nombre, depuis le feu de juillet 2026. Quatre questions, Q1 à Q4. Les anciennes questions G1 à G5 restent consultables dans l'historique git (commit `087c9a1`).

Degrés : **complet** / **partiel** / **absent** / **inconnu**.

## 1. Questions retenues

| N° | Question | Reprend |
|---|---|---|
| Q1 | Quelle part de la surface brûlée est due aux feux les plus grands ? (77, 2016-2025) | Nouvelle |
| Q2 | Qu'est-ce qui distingue les feux de 1 000 m² ou plus des autres : l'heure d'alerte, la commune, la cause ou le mois ? | G1 (commune), G3 (cause, période) |
| Q3 | Pour chaque seuil du FWI, combien de jours de renfort faudrait-il par an, et quelle part de la surface brûlée ces jours couvrent-ils ? | G2, G3 (jours d'indice bas), G5 (FWI) |
| Q4 | Pour chaque palier de renfort, les pertes évitées dépassent-elles le coût ? | Nouvelle |

### Questions atomiques

| N° | Thème | Question atomique | Données nécessaires (gold) |
|---|---|---|---|
| Q1a | Gravité | Quelle part de la surface font les 10 % de feux les plus grands ? | `feux_de_foret.surface_m2` |
| Q1b | Gravité | Quelle part des feux, et de la surface, font les feux de 1 000 m² ou plus ? | `surface_m2` |
| Q2a | Temps | À quelle heure les feux graves et les autres feux sont-ils signalés pour la première fois ? | `heure_alerte` |
| Q2b | Lieu | Les feux graves partent-ils plus souvent de Fontainebleau que les autres ? | `code_insee` |
| Q2c | Cause | Les causes des feux graves sont-elles différentes ? | `cause` |
| Q2d | Temps | Au cours de quels mois les feux graves sont-ils signalés ? | `date` |
| Q3a | Danger | Combien de jours par an le FWI max du 77 atteint-il ou dépasse-t-il chacun des seuils (11,2, 21,3 et 38) ? | `suivi_journalier_departement.fwi_max` |
| Q3b | Danger × gravité | Quelle part de la surface brûle les jours où le FWI atteint ou dépasse chaque seuil ? | `feux_de_foret.fwi_max_departement`, `surface_m2` |
| Q3c | Danger × temps | Quelle part de la surface brûle l'après-midi des jours où le FWI atteint ou dépasse 21,3 ? | `fwi_max_departement`, `heure_alerte` |
| Q3d | Danger | Quelle part de la surface brûle les jours où la Météo des forêts est au niveau 2 ou plus ? | `niveau_mdf_j1` |
| Q4a | Coût | Combien coûte un palier par an, en année moyenne et en année comme 2026 ? | Q3a, coût d'une journée (hypothèse) |
| Q4b | Gain | Quelles pertes évite-t-il ? | Q1, Q3b, valeur d'un hectare et d'une catastrophe (hypothèses) |

### Matrice questions × sources

| Question | BDIFF | Interventions SIS | Météo des forêts | Copernicus (EMS) | Sources externes |
|---|---|---|---|---|---|
| Q1 | **partiel** : surface de chaque feu (Surface parcourue (m2)), 2016-2025. 232 surfaces sur 291 sont estimées, pas mesurées. 2026 absente | **absent** : pas de feu individuel | **absent** | **absent** | ONF et presse pour le feu de juillet 2026 (≈ 1 960 ha), sans bilan officiel |
| Q2 | **partiel** : heure (Date de première alerte), commune (Code INSEE), cause (Nature), date. Heure de l'alerte, pas de l'éclosion ; cause inconnue pour 53 % des feux, 64 % des feux graves | **absent** | **absent** | **absent** | — |
| Q3 | **partiel** : jour et surface de chaque feu, croisés avec le FWI sur 2022-2025 seulement (118 feux) | **absent** | **partiel** : niveau de 1 à 4, étés 2024-2026 seulement, d'où le choix du FWI (décision 008) | **partiel** : FWI max du département, chaque jour de 2022 au 31/08/2026. Reconstitution après coup, pas la prévision de la veille ; maille d'environ 30 km | — |
| Q4 | **partiel** : la surface donne les pertes ordinaires | **absent** : aucun coût | **absent** | **partiel** : le nombre de jours par palier donne le coût | **partiel** : coût d'une journée (indemnités des volontaires), valeur d'un hectare (reconstitution, services rendus par la forêt). Ce sont des hypothèses, avec une fourchette |

Aucune question n'a de source « complet ». Q4 est la plus fragile : ses montants dépendent d'hypothèses externes. C'est pourquoi on la garde avec ses fourchettes, et on montre que le classement des paliers ne change pas sur toute la fourchette (`kpi/05_objectifs_smart_et_roi.md`, section 5).

## 2. Matrice de priorisation

Notes de 1 à 3 (3 = le mieux ; pour l'effort, 3 = peu d'effort). **Règle :** une ligne notée 1 en disponibilité **et** en qualité est écartée. Les autres sont classées par valeur rapportée à l'effort.

| Question | Disponibilité | Qualité | Valeur | Effort | Total /12 | Décision | Visuel |
|---|---|---|---|---|---|---|---|
| **Q1** Gravité concentrée | **3** : BDIFF 2016-2025 complète pour le 77 | **2** : surfaces surtout estimées | **3** : change l'indicateur de tout le projet | **3** | **11** | **Retenue** | Carte KPI (73 %) et barres : part des feux contre part de la surface |
| **Q2** Profil des feux graves | **3** : heure, commune et date toujours remplies | **2** : heure d'alerte ; cause inconnue pour 64 % des feux graves | **3** : répond au « où » et au « quand » | **3** | **11** | **Retenue** | Barres : feux graves par créneau horaire |
| **Q3** Seuil du FWI | **2** : 4 saisons croisées | **2** : FWI reconstitué, pas la prévision | **3** : répond au « à quel niveau » | **2** | **9** | **Retenue** | Courbe : jours par an et part de la surface couverte, selon le seuil |
| **Q4** ROI | **2** : coûts et valeurs pris dans des sources publiques | **1** : aucun bilan officiel du feu de 2026 | **3** : répond à la contrainte de budget | **2** | **8** | **Retenue, avec fourchettes** | Cartes KPI (coût, pertes évitées, gain pour 1 €) et barres du coût par année |
| G1 Concentration par commune | 3 | 3 | 2 : le lieu ne distingue pas les feux graves | 3 | 11 | **Intégrée à Q2** (fixe le lieu du renfort : le massif) | — |
| G3 Feux des jours d'indice bas | 2 | 1 : cause inconnue pour 64 % | 2 | 3 | 8 | **Intégrée à Q3** comme palier « vigilance » (garde-fou) | — |
| G5 Indices détaillés (FFMC…) | 2 | 1 : gain observé sur une seule saison | 2 : hors commande | 2 | 7 | **Écartée pour le rendu**, piste pour plus tard | — |
| G4 Comparaison Île-de-France | 1 : 3 feux chez les voisins | 1 : BSPP inconnue | 2 | 3 | 7 | **Écartée** (décision 007), citée comme limite | — |

Q1 et Q2 ont le meilleur rapport valeur sur effort. Q3 et Q4 coûtent plus, mais sans elles la commande (« à quel niveau », avec un budget limité) resterait sans réponse.

## 3. Lecture dans les deux sens

**Les manques qui reviennent :**
- la BDIFF 2026, qui contient le plus grand feu de l'histoire du massif (Q1, Q3) ;
- la prévision du FWI de la veille, au lieu de sa reconstitution (Q3) ;
- le coût réel d'une journée de renfort et le délai d'arrivée des engins (Q4), à demander au SDIS (export NexSIS) ;
- la cause des feux graves (Q2).

**Sources sans question :** les interventions SIS ne servent à aucune des questions Q1 à Q4. Elles pourraient chiffrer la part des feux de végétation dans l'activité du SDIS 77.

## 4. Divergences entre fiches sources (tranchées)

| Sujet | Décision |
|---|---|
| Deux fiches BDIFF (Iris et Aboubacrine) au même chemin | Fusionnées en une seule fiche, `docs/sources/fiche-bdiff.md` |
| Période vérifiée | 2016-2025 en Île-de-France, avec l'export de référence `Incendies_2016_2025.csv` |
| Licence | Licence Ouverte v2.0, d'après la fiche data.gouv.fr (les mentions légales du portail n'en parlent pas) |
| Lignes avant l'en-tête du CSV | 2 ou 3 selon l'export : le pipeline cherche la ligne qui commence par `Année;` |
