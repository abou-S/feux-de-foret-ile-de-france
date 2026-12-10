# Fiches indicateurs

Une fiche par objectif 2027 (voir `kpi/objectifs.md`, §3.2, et `kpi/05_objectifs_smart_et_roi.md`, §4), puis le jeu d'indicateurs du groupe. Les anciennes fiches G1 à G5 restent consultables dans l'historique git (commit `087c9a1`).

Les trois fiches portent sur les indicateurs des objectifs 2027 (`kpi/objectifs.md` §3.2, `kpi/05_objectifs_smart_et_roi.md` §4), validés par toute l'équipe (décisions 010 à 012). Chiffres recalculés par `docs/analyse/gravite_et_roi.py`, mesures Power BI dans le modèle du tableau de bord (`dashboard/SDIS77_Gravite.SemanticModel/`).

---
## Fiche O1 — Surface brûlée par après-midi de renfort — à relire

Indicateur : **surface brûlée par après-midi de renfort** (m² par jour), avec son indicateur de mise en œuvre, le **taux de jours de renfort effectivement tenus**.

### Fiche d'indicateur

| Rubrique | Valeur |
|---|---|
| Question et objectif | Questions Q2 (heure des feux graves) et Q3 (seuil). Objectif O1 : en plaçant un groupe feux de forêt près du massif de 12 h à 19 h chaque jour où le FWI prévu atteint 21,3, ramener la surface brûlée par après-midi de renfort de 787 m² (2022-2025) à 400 m² au plus, sur la saison du 15 avril au 30 septembre 2027 |
| Formule : numérateur | Somme des surfaces (m²) des feux du 77 dont l'alerte est entre 13 h et 17 h 59, un jour où le FWI max du 77 atteint 21,3 |
| Formule : dénominateur | Nombre de jours où le FWI max du 77 atteint 21,3, sur la même période |
| Unité | m² par jour de renfort |
| Paramètres | Seuil du FWI : 21,3 (borne EFFIS « élevé », fixée d'avance, décision 008). Créneau : 13 h-18 h (renfort de 12 h à 19 h). Seuil d'un feu grave pour le contexte : 1 000 m² |
| Périmètre, période, granularité, fréquence | Seine-et-Marne. Départ 2022-2025 ; mesure 2027. Un jour. Une fois par saison (31/10/2027), puis confirmé par la BDIFF 2027 en 2028 |
| Source et champs | Gold : `feux_de_foret` (`surface_m2`, `heure_alerte`, `fwi_max_departement`) et `suivi_journalier_departement` (`fwi_max`). En 2027 : relevés d'intervention NexSIS et `dashboard/modeles/suivi_dispositif_2027.csv` (`fwi_prevu`, `renfort_active`) |
| Lignes utilisables | 118 feux sur 2022-2025 avec un FWI connu, dont 22 l'après-midi d'un jour à 21,3 ou plus ; 144 jours de renfort. Heure d'alerte remplie pour 251 feux sur 251 |
| Proxy et biais | Voir ci-dessous |
| Décision éclairée | Indicateur sous 400 m² et renfort tenu : garder le dispositif. Au-dessus de 400 avec le renfort tenu : l'idée ne marche pas, revoir le placement ou le délai d'attaque. Renfort pas tenu : le problème est l'exécution, pas l'idée |
| Propriétaire | Calcul : à désigner dans l'équipe. Suivi 2027 : SDIS 77 |

**Proxy et biais**

| Terme sans champ | Proxy utilisé | Biais | Sens |
|---|---|---|---|
| « Jour à risque élevé » | FWI Copernicus reconstitué après coup (max des 6 points du 77) | En 2027, le déclencheur sera la prévision de la veille, un peu différente | Sens inconnu |
| « Heure de départ du feu » | Heure de la première alerte (BDIFF) | Un feu est signalé après son éclosion | Décale les feux vers l'après-midi ; le créneau 12 h-19 h laisse une heure de marge de chaque côté |
| « Surface brûlée » | `surface_m2` de la BDIFF | 194 surfaces sur 251 sont estimées, pas mesurées | Ordre de grandeur seulement |

### Résultats

| Année | Surface l'après-midi des jours de renfort (m²) | Jours de renfort | m² par après-midi |
|---|---|---|---|
| 2022 | 81 256 | 63 | 1 290 |
| 2023 | 2 006 | 42 | 48 |
| 2024 | 0 | 2 | 0 |
| 2025 | 30 119 | 37 | 814 |
| **2022-2025** | **113 381** | **144** | **787** |

Un jour sous 21,3, il brûle 48 m² en moyenne (toutes heures), 16 fois moins.

**Pourquoi cet indicateur plutôt que la part des feux graves l'après-midi :** celle-ci valait 46 % sur 2016-2025, mais 17 % en 2024 et 8 % en 2025 sans aucune action. Une cible de 30 % aurait été atteinte par hasard (décision 012).

### Changer un paramètre

On fait passer le seuil du FWI de 21,3 à 38 (palier extrême seul).

**Ce qui change :**
- **Le dénominateur :** de 144 à 18 jours sur 2022-2025.
- **L'indicateur :** de 787 à 3 792 m² par après-midi : les jours extrêmes brûlent 5 fois plus que les jours de renfort.
- **Le numérateur :** de 113 381 à 68 251 m², soit 60 % de la surface du palier renfort, en 8 feux.
- **La décision :** un renfort réservé aux jours extrêmes coûterait 8 fois moins de jours, mais laisserait 40 % de la surface des après-midi à risque sans renfort. Dans l'autre sens, un seuil à 11,2 donne 452 m² par après-midi sur 332 jours : plus de jours, moins de surface par jour.

**Ce qui ne change pas :** la formule, l'unité, le créneau, les sources et la règle des vides (un FWI inconnu n'est jamais compté comme un jour sans renfort).

### RACER

| Critère | Jugement |
|---|---|
| Relevant | Oui : mesure directement ce que le renfort doit réduire, la surface des feux qu'on attrape tôt |
| Accepted | À confirmer avec le SDIS : la surface est la mesure habituelle de la BDIFF, mais les chefs de centre suivent plutôt les délais d'attaque |
| Credible | Oui : seuil et créneau fixés d'avance ; rapporté au nombre de jours à risque, l'indicateur ne dépend plus de la sévérité de l'année |
| Easy | Oui pour le calcul (deux tables gold, une mesure DAX). Non pour le suivi : en 2027, il faut NexSIS, la BDIFF ne publiant qu'en 2028 |
| Robust | Faible à moyen : avec 5 à 10 feux par an dans le numérateur, un seul feu de 3 ha change le résultat |

### Détournement, garde-fou, risque résiduel

- **Détournement :** noter une surface basse pour les feux de l'après-midi (estimation optimiste) améliore l'indicateur sans rien changer sur le terrain. Le dénominateur, lui, ne se triche pas : il vient du FWI de Copernicus, que le SDIS ne choisit pas.
- **Garde-fou :** le **taux de mise en œuvre** (renfort en place au moins 95 % des jours à 21,3), calculé à partir du FWI de Copernicus, que le SDIS ne choisit pas ; et la surface confirmée par la BDIFF 2027.
- **Risque résiduel :** une saison calme peut donner un bon résultat par hasard. Si 2027 compte moins de 10 feux dans le numérateur, le verdict sera « tendance » et confirmé sur 2027-2028.

### Pre-mortem

| Rang | Raison | Probabilité | Gravité | Garde-fou |
|---|---|---|---|---|
| 1 | Trop peu de feux en 2027 pour conclure : un seul feu fait le résultat | Haute | Moyenne | Verdict « tendance » sous 10 feux, confirmation en 2028 |
| 2 | La prévision de la veille rate des jours à risque : le renfort n'est pas là quand le feu part | Moyenne | Haute | Taux de mise en œuvre calculé sur le FWI observé, pas sur la prévision |
| 3 | Le renfort est placé au nord du massif quand le feu part au sud | Moyenne | Moyenne | Suivre le délai d'arrivée des engins dans NexSIS |

---
## Fiche O2 — Aucun grand feu, même un jour extrême — à relire

Indicateur : **surface du plus gros feu de l'année dans le 77** (ha), avec son indicateur de mise en œuvre, le **taux de jours extrêmes couverts par un arrêté**.

### Fiche d'indicateur

| Rubrique | Valeur |
|---|---|
| Question et objectif | Questions Q1 (gravité) et Q3 (seuil extrême). Objectif O2 : en déclarant « jour extrême » tous les jours où le FWI prévu atteint 38, faire en sorte qu'aucun feu ne dépasse 50 ha dans le 77 en 2027 |
| Formule | Maximum de `surface_m2` sur les feux du 77 de l'année, divisé par 10 000. Mise en œuvre : jours avec arrêté pris la veille / jours où le FWI prévu atteint 38 |
| Unité | ha ; % des jours extrêmes |
| Paramètres | Seuil de grand feu : 50 ha. Seuil du palier : FWI de 38 (borne EFFIS « très élevé ») |
| Périmètre, période, granularité, fréquence | Seine-et-Marne. Année 2027. Un feu ; un jour. Bilan au 31/10/2027 |
| Source et champs | Gold `feux_de_foret.surface_m2` ; en 2027 NexSIS et `suivi_dispositif_2027.csv` (`fwi_prevu`, `extreme_active`) |
| Lignes utilisables | 251 feux 2016-2025 ; plus gros feu : 5,0 ha. Feu de juillet 2026 (≈ 1 960 ha) hors BDIFF, connu par l'ONF et la presse |
| Décision éclairée | Aucun grand feu et arrêté tenu : garder le palier. Grand feu malgré l'arrêté : analyser son départ (heure, cause, délai d'attaque). Arrêté pas tenu : problème de procédure avec la préfecture |
| Propriétaire | Calcul : à désigner. Arrêté : SDIS 77 et préfecture |

**Proxy et biais**

| Terme sans champ | Proxy utilisé | Biais | Sens |
|---|---|---|---|
| « Grand feu » | Un feu de plus de 50 ha | Seuil choisi par l'équipe, 10 fois le plus gros feu de 2016-2025 | Laisse passer un feu de 20 à 50 ha, déjà grave pour le 77 |
| « Jour extrême » | FWI de 38 ou plus | Reconstitution en analyse, prévision en 2027 | Sens inconnu |

### Résultats

Plus gros feu par période : 5,0 ha sur 2016-2025 ; ≈ 1 960 ha en 2026. Jours à 38 ou plus : 15, 1, 0, 2 et 36 de 2022 à 2026. Avant le feu du 12/07/2026, le FWI a dépassé 38 huit jours sur neuf.

### Changer un paramètre

Seuil de grand feu de 50 à 10 ha : l'objectif devient plus exigeant (deux fois le record de 2016-2025), mais un seul feu moyen le fait échouer. 50 ha garde l'objectif centré sur la catastrophe, qui porte l'essentiel du ROI.

### RACER

| Critère | Jugement |
|---|---|
| Relevant | Oui : le grand feu porte plus de 90 % du risque en euros |
| Accepted | Probable : c'est l'événement que la direction veut éviter après juillet 2026 |
| Credible | Moyen : un résultat sur une année dit peu, d'où l'indicateur de mise en œuvre |
| Easy | Oui : un maximum, une date d'arrêté |
| Robust | Faible pour le résultat (chance), bon pour la mise en œuvre (fait vérifiable) |

### Détournement, garde-fou, risque résiduel

- **Détournement :** découper un grand feu en plusieurs fiches pour qu'aucune ne dépasse 50 ha.
- **Garde-fou :** règle de la BDIFF (une fiche par feu, décision 006) ; contrôle de la surface totale de l'année.
- **Risque résiduel :** l'objectif peut être atteint par chance une année calme, ou manqué malgré un dispositif parfait un jour de vent extrême.

### Pre-mortem

| Rang | Raison | Probabilité | Gravité | Garde-fou |
|---|---|---|---|---|
| 1 | Année calme : objectif atteint sans que le palier ait servi | Haute | Faible | Lire le résultat avec le nombre de jours extrêmes de l'année |
| 2 | L'arrêté arrive trop tard (signé le jour même) | Moyenne | Haute | Règle : arrêté pris au plus tard la veille à 18 h |
| 3 | Grand feu parti la nuit ou le matin, hors renfort | Faible | Haute | Le palier extrême ajoute le guet, actif toute la journée |

---
## Fiche O3 — Coût du dispositif — à relire

Indicateur : **coût réel du dispositif dans l'année** (€), avec son indicateur de mise en œuvre, le **nombre de journées de renfort payées sous 21,3**.

### Fiche d'indicateur

| Rubrique | Valeur |
|---|---|
| Question et objectif | Question Q4 (ROI). Objectif O3 : en ne déclenchant le renfort qu'à partir d'un FWI prévu de 21,3, tenir le coût à 140 k€ au plus en année normale (330 k€ dans une année comme 2026), budget voté avant le 1er juin 2027 |
| Formule | Somme des coûts journaliers payés. Calcul prévisionnel : jours de renfort × 1 800 € + jours extrêmes × 5 000 €. Mise en œuvre : nombre de jours où un renfort est payé alors que le FWI prévu est sous 21,3 |
| Unité | € ; jours |
| Paramètres | Coût d'une journée 12 h-19 h : 1 800 € ; surcoût d'un jour extrême : 5 000 € (hypothèses, `kpi/05_objectifs_smart_et_roi.md` §5) |
| Périmètre, période, granularité, fréquence | SDIS 77. Année 2027. Un jour. Suivi mensuel, bilan au 31/10/2027 |
| Source et champs | Prévision : gold `suivi_journalier_departement.fwi_max`. En 2027 : `suivi_dispositif_2027.csv` (`cout_eur`, `renfort_active`, `fwi_prevu`) |
| Lignes utilisables | Jours connus du 01/01/2022 au 31/08/2026. 2026 s'arrête au 31/08 : le coût 2026 est un minimum |
| Décision éclairée | Coût tenu : reconduire. Coût dépassé à cause d'une année extrême : normal, prévu par le second plafond. Dépassé avec des jours hors règle : corriger le déclenchement |
| Propriétaire | Calcul : à désigner. Suivi 2027 : service financier du SDIS 77 |

### Résultats

| Année | Jours de renfort | Jours extrêmes | Coût calculé |
|---|---|---|---|
| 2022 | 63 | 15 | 188 k€ |
| 2023 | 42 | 1 | 81 k€ |
| 2024 | 2 | 0 | 4 k€ |
| 2025 | 37 | 2 | 77 k€ |
| 2026 (au 31/08) | 79 | 36 | 322 k€ |
| **Moyenne** | **44,6** | **10,8** | **≈ 135 k€** |

### Changer un paramètre

Seuil de renfort de 21,3 à 11,2 : 43 jours de plus par an, soit 130 k€ de plus, pour 18 k€ de pertes évitées. C'est la recommandation R3 : ne pas le faire économise environ 110 k€ par an.

### RACER

| Critère | Jugement |
|---|---|
| Relevant | Oui : la commande pose une contrainte de budget |
| Accepted | Oui : un montant en euros parle à une direction |
| Credible | Moyen tant que le coût d'une journée est une hypothèse ; bon une fois remplacé par le coût réel du SDIS |
| Easy | Oui |
| Robust | Bon : le nombre de jours dépend du FWI, que le SDIS ne choisit pas |

### Détournement, garde-fou, risque résiduel

- **Détournement :** tenir le budget en renforçant moins que la règle ne le demande.
- **Garde-fou :** le taux de mise en œuvre de la fiche O1 (au moins 95 % des jours à 21,3).
- **Risque résiduel :** une année comme 2022 (188 k€) dépasse le plafond normal sans être « extrême » au sens de 2026 : prévoir la règle de bascule vers le second plafond (par exemple plus de 20 jours extrêmes).

### Pre-mortem

| Rang | Raison | Probabilité | Gravité | Garde-fou |
|---|---|---|---|---|
| 1 | Le coût réel d'une journée est plus élevé que 1 800 € | Haute | Moyenne | Demander le coût réel au SDIS avant le vote ; le classement des paliers ne change pas |
| 2 | Une année chaude mais pas extrême dépasse 140 k€ | Moyenne | Faible | Règle de bascule vers le plafond de 330 k€ |
| 3 | Des renforts « de confort » sont déclenchés sous 21,3 | Moyenne | Moyenne | Compteur de journées hors règle, objectif 0 |

---

## Jeu d'indicateurs v0 (groupe)

Rempli le 10/12/2026 avec les indicateurs des objectifs 2027 (décisions 010 à 012).

| Rôle | Indicateur | Objectif | Raison |
|---|---|---|---|
| KPI principal | Surface brûlée par après-midi de renfort (787 m² → 400 m²) | O1 | Mesure ce que le renfort doit réduire, sans dépendre de la sévérité de l'année |
| KPI principal | Surface du plus gros feu de l'année (cible : moins de 50 ha) | O2 | Le grand feu porte l'essentiel du risque en euros |
| KPI secondaire | Coût réel du dispositif (140 k€ ; 330 k€ en année extrême) | O3 | Contrainte de budget de la commande |
| Garde-fou | Taux de jours de renfort tenus (≥ 95 %) ; taux de jours extrêmes avec arrêté (100 %) ; journées de renfort payées sous 21,3 (0) | O1, O2, O3 | Distinguent un échec de l'idée d'un échec de l'exécution |
| Contexte | Part de la surface couverte par le seuil (67 % à 21,3) ; jours à 21,3 et à 38 par an ; part de la Météo des forêts de niveau 2 ou plus dans la surface (6 %) | Q3 | Expliquent le choix du seuil |
| Écarté | Part des feux graves l'après-midi (46 %) | — | Atteinte par hasard en 2024-2025 (17 %, 8 %) |
| Écarté | Taux de jours d'alerte avec feu (anciennes fiches G2 et G5) | — | Compte les jours, pas la gravité ; un dispositif efficace donne l'air d'un mauvais seuil |
| Écarté | Comparaison du 77 aux autres départements d'Île-de-France (ancienne fiche G4) | — | 3 feux chez les voisins (décision 007) |
