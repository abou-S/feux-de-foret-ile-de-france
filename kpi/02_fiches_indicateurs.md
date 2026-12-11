# Fiches indicateurs

Une fiche par objectif (A, B et C, formulés dans `kpi/objectifs.md`, section 3, et vérifiés critère par critère dans `kpi/05_objectifs_smart_et_roi.md`, section 4), puis le jeu d'indicateurs du groupe. Les fiches des anciens objectifs O1 à O3 et des questions G1 à G5 restent consultables dans l'historique git (décisions 014 et 015).

Chiffres recalculés par `python docs/analyse/gravite_et_roi.py` à partir des tables gold, y compris les tests de bruit.

**Méthode du bruit, commune aux trois fiches.** Les feux et le FWI sont disponibles conjointement dans gold sur 2022–2025 (quatre saisons) : on ne peut pas mesurer le bruit d'une année sur l'autre de façon fiable. On mesure donc **la probabilité d'atteindre la cible par hasard**, sans aucun changement :

- pour une part de feux ou de jours (B et C), avec la loi binomiale, à partir de la part observée sur 2022-2025 ;
- pour une part de surface (A), en tirant au sort 20 000 saisons parmi les feux observés.

Une cible n'est retenue que si cette probabilité est **inférieure à 10 %**. Le volume minimum (feux, jours, hectares) est fixé avant de regarder les résultats ; en dessous, le verdict est « les données ne permettent pas de trancher » et le bilan est prolongé d'une saison.

---
## Fiche A — Part de la surface brûlée partie un jour de renfort — à relire

Indicateur : **part de la surface brûlée partie un jour de renfort** (%), avec deux indicateurs de mise en œuvre : le **taux de jours de renfort tenus** et le **nombre de journées de renfort sous 21,3**.

### Fiche d'indicateur

| Rubrique | Valeur |
|---|---|
| Question et objectif | Question Q3 (à quel seuil du FWI renforcer). Objectif A (`kpi/objectifs.md`, section 3) |
| Formule : numérateur | Somme des surfaces (m²) des feux du 77 partis un jour de renfort |
| Formule : dénominateur | Somme des surfaces (m²) de tous les feux du 77 de la saison |
| Unité | % |
| Paramètres | Déclencheur du jour de renfort : Météo des forêts de niveau 2 ou plus pour la référence (un feu d'avril-mai, quand elle n'est pas publiée, compte comme hors renfort) ; FWI prévu de 21,3 ou plus (borne EFFIS « élevé », décision 011) pour 2027 |
| Périmètre, période, granularité, fréquence | Seine-et-Marne, année civile (saison de feux, décision 015). Référence : 2024-2025 ; mesure : 2027, confirmée sur 2027-2028. Un feu. Une fois par an (31/12) |
| Source et champs | Gold : `feux_de_foret` (`surface_m2`, `niveau_mdf_j1`, `fwi_max_departement`). En 2027 : relevés d'intervention NexSIS et `dashboard/modeles/suivi_dispositif_2027.csv` (`fwi_prevu`, `renfort_active`) |
| Lignes utilisables | Référence : 65 feux sur 65 en 2024-2025 (surface renseignée ; Météo des forêts publiée pour 36 d'entre eux ; les 29 autres sont partis un jour où elle ne l'est pas, dont 21 en avril-mai). FWI : 118 feux sur 118 en 2022-2025 |
| Proxy et biais | Voir ci-dessous |
| Décision éclairée | Au moins 60 % et renfort tenu : garder le seuil de 21,3. Sous 60 % avec le renfort tenu : le seuil rate des jours à risque, revoir le seuil ou l'indice. Renfort pas tenu : le problème est l'exécution, pas le seuil |
| Propriétaire | Calcul : à désigner dans l'équipe. Suivi 2027 : SDIS 77 |

**Proxy et biais**

| Terme sans champ | Proxy utilisé | Biais | Sens |
|---|---|---|---|
| « Jour de renfort » avant 2027 | Jour où la Météo des forêts atteint le niveau 2 (référence) ou où le FWI atteint 21,3 (simulation) | Le dispositif réel du SDIS n'est pas connu jour par jour | Sens inconnu |
| « Jour à risque élevé » | FWI Copernicus reconstitué après coup (max des 6 points du 77) | En 2027, le déclencheur sera la prévision de la veille, un peu différente | Sens inconnu |
| « Surface brûlée » | `surface_m2` de la BDIFF | 194 surfaces sur 251 sont estimées, pas mesurées | Ordre de grandeur seulement |

### Résultats

| Période | Feux | Surface brûlée (m²) | Dont un jour de renfort (m²) | Part |
|---|---|---|---|---|
| **Référence : Météo des forêts ≥ 2, 2024-2025** | **65** | **39 957** | **524** | **1 %** |
| Mêmes feux, FWI ≥ 21,3 | 65 | 39 957 | 33 238 | 83 % |
| FWI ≥ 21,3, 2022 | 35 | 109 841 | 82 481 | 75 % |
| FWI ≥ 21,3, 2023 | 18 | 42 300 | 12 724 | 30 % |
| FWI ≥ 21,3, 2024 | 10 | 2 519 | 0 | 0 % |
| FWI ≥ 21,3, 2025 | 55 | 37 438 | 33 238 | 89 % |
| **FWI ≥ 21,3, 2022-2025** | **118** | **192 098** | **128 443** | **67 %** |

Sur les dates communes où les deux indicateurs sont renseignés en 2024–2025, les règles simulées couvrent respectivement 6 % et 37 % de la surface. La comparaison annuelle (1 % et 83 %) inclut les feux des dates sans bulletin Météo des forêts.

### Référence, bruit, règle de lecture

- **Référence :** 1 % sur les années civiles 2024 et 2025, en simulant un renfort les jours où la Météo des forêts atteint le niveau 2 ou plus. Les jours sans bulletin sont comptés hors renfort dans ce scénario. Choisie avant de regarder les résultats 2027.
- **Bruit :** sur 20 000 saisons tirées au sort parmi les feux de 2024-2025 avec l'ancien déclenchement, la part ne dépasse jamais 8 % ; 60 % n'est jamais atteint. Avec le FWI, une saison atteint 60 % environ 6 fois sur 10 (une saison avec un gros feu un jour sous 21,3 la fait chuter, comme 2023 : 30 %).
- **Seuil d'alerte :** une part de 10 % ou moins avec le FWI. L'ancien déclenchement n'a jamais dépassé 8 % ; en dessous de 10 %, le FWI ne fait pas mieux que la Météo des forêts : revoir l'indice.
- **Règle de lecture :** pas de verdict sur une saison de moins de 1 ha brûlé. Le verdict 2027 est confirmé sur 2027-2028 cumulées.
- **L'écart visé dépasse-t-il le bruit ?** Oui dans les simulations : aucune saison tirée au sort avec la règle Météo des forêts n'atteint 60 %.

### Changer un paramètre

On fait passer le seuil du FWI de 21,3 à 11,2, puis à 38 (2022-2025).

- **11,2 :** 95 % de la surface, mais 83 jours de renfort par an au lieu de 36.
- **38 :** 36 % de la surface, en 4,5 jours par an.
- **La décision :** 21,3 est le seuil le plus bas qui dépasse 60 % sans doubler le nombre de jours. Passer à 11,2 ajoute 47 jours pour 28 points de surface.

**Ce qui ne change pas :** la formule, l'unité, les sources et la règle des vides (un FWI inconnu n'est jamais compté comme un jour sans renfort).

### RACER

| Critère | Jugement |
|---|---|
| Relevant | Oui : dit directement si les jours de renfort tombent les jours où la surface brûle, ce que demande la commande |
| Accepted | Probable : la commande dit que l'indice actuel « se trompe » ; reste à faire accepter le FWI aux chefs de centre |
| Credible | Oui : seuil fixé d'avance (EFFIS), référence et mesure sur le même périmètre (toute la saison) |
| Easy | Oui pour le calcul (une table gold). Pour le suivi 2027, il faut NexSIS, la BDIFF ne publiant qu'en 2028 |
| Robust | Oui avec la règle de lecture : la cible est hors du bruit, et le volume minimum (1 ha) écarte les saisons presque sans feu |

### Détournement, garde-fou, risque résiduel

- **Détournement :** renforcer tous les jours de l'été pour couvrir 100 % de la surface.
- **Garde-fou :** règle fixée à l'avance, condition de l'objectif : 0 journée de renfort payée un jour où le FWI prévu est sous 21,3 ; et le coût du dispositif (jeu v0).
- **Risque résiduel :** l'indicateur dit si le renfort est là au bon moment, pas s'il réduit la surface. C'est l'objectif B et l'indicateur de contexte « surface par après-midi de renfort » qui le disent.

### Pre-mortem

| Rang | Raison | Probabilité | Gravité | Garde-fou |
|---|---|---|---|---|
| 1 | Un gros feu part un jour sous 21,3 et fait chuter la part (comme 2023) | Moyenne | Moyenne | Bilan confirmé sur deux saisons ; lire la surface des jours sous 21,3 (48 m² par jour en 2022-2025) |
| 2 | La prévision de la veille rate des jours que le FWI observé aurait pris | Moyenne | Haute | Calculer aussi la part avec le FWI observé et comparer |
| 3 | Saison presque sans feu : la part ne veut rien dire | Faible | Moyenne | Pas de verdict sous 1 ha |

---
## Fiche B — Part des feux de l'après-midi à risque qui deviennent graves — à relire

Indicateur : **part des feux de 1 000 m² ou plus parmi les feux partis de 13 h à 18 h un jour où le FWI atteint 21,3** (%), avec son indicateur de condition, **la même part pour les feux partis le matin ou le soir** ces jours-là.

### Fiche d'indicateur

| Rubrique | Valeur |
|---|---|
| Question et objectif | Question Q2 (ce qui distingue les feux graves : l'heure). Objectif B (`kpi/objectifs.md`, section 3) |
| Formule : numérateur | Nombre de feux de 1 000 m² ou plus partis de 13 h à 17 h 59 un jour où le FWI max du 77 atteint 21,3 |
| Formule : dénominateur | Nombre de feux partis de 13 h à 17 h 59 un jour où le FWI max du 77 atteint 21,3 |
| Unité | % |
| Paramètres | Seuil de gravité : 1 000 m² (décision 010). Créneau : 13 h-18 h (renfort de 12 h à 19 h). Seuil du FWI : 21,3 |
| Périmètre, période, granularité, fréquence | Seine-et-Marne. Référence : 2022-2025 ; mesure : cumul depuis 2027, bilan au 31/12/2028. Un feu |
| Source et champs | Gold : `feux_de_foret` (`surface_m2`, `heure_alerte`, `fwi_max_departement`). En 2027 : NexSIS et `suivi_dispositif_2027.csv` |
| Lignes utilisables | 118 feux sur 118 avec heure et FWI (2022-2025), dont 22 dans le dénominateur et 26 hors du créneau |
| Proxy et biais | Voir ci-dessous |
| Décision éclairée | 15 % ou moins et renfort tenu : garder le placement et le créneau. Au-dessus avec le renfort tenu : revoir le lieu de stationnement ou le délai d'attaque. Hausse hors du créneau : élargir le créneau |
| Propriétaire | Calcul : à désigner. Suivi : SDIS 77 |

**Proxy et biais**

| Terme sans champ | Proxy utilisé | Biais | Sens |
|---|---|---|---|
| « Heure de départ du feu » | Heure de la première alerte (BDIFF) | Un feu est signalé après son éclosion | Décale les feux vers l'après-midi ; le créneau 12 h-19 h laisse une heure de marge |
| « Feu grave » | Surface de 1 000 m² ou plus | 17 surfaces sur 22 du dénominateur sont estimées | Un feu proche du seuil peut basculer d'un côté ou de l'autre |
| « Jour à risque » | FWI Copernicus reconstitué | Prévision de la veille en 2027 | Sens inconnu |

### Résultats

| Année | Feux 13 h-18 h, FWI ≥ 21,3 | Dont graves | Part | Hors créneau (condition) |
|---|---|---|---|---|
| 2022 | 13 | 6 | 46 % | 1 sur 9 |
| 2023 | 2 | 1 | 50 % | 1 sur 6 |
| 2024 | 0 | 0 | — | 0 sur 0 |
| 2025 | 7 | 1 | 14 % | 1 sur 11 |
| **2022-2025** | **22** | **8** | **36 %** | **3 sur 26 (12 %)** |

**Différence avec l'indicateur écarté « part des feux graves l'après-midi » (décision 012) :** celui-ci comptait tous les feux de l'après-midi, quel que soit le danger, sans volume minimum ; il valait 8 % en 2025 sans aucune action. L'indicateur B ne garde que les jours où le renfort est en place, et sa cible est fixée hors du bruit, sur au moins 10 feux.

### Référence, bruit, règle de lecture

- **Référence :** 36 % sur 2022-2025, choisie avant de regarder les résultats 2027.
- **Bruit :** probabilité d'atteindre la cible par hasard si la part reste à 36 % (loi binomiale) :

| Feux cumulés | Cible 25 % | Cible 20 % | **Cible 15 %** |
|---|---|---|---|
| 10 | 23 % | 23 % | **7,3 %** |
| 15 | 15 % | 15 % | **5,0 %** |
| 20 | 21 % | 9,5 % | **3,4 %** |

Seule la cible de 15 % reste sous 10 % pour tout volume de 10 à 22 feux (7,3 % au plus).

- **Seuil d'alerte :** une part supérieure à 50 % sur au moins 10 feux (plus haut que toutes les valeurs observées) : le renfort ne freine pas les feux, revoir le placement.
- **Règle de lecture :** verdict seulement avec au moins 10 feux cumulés depuis 2027. En dessous : « les données ne permettent pas de trancher », bilan prolongé d'une saison. Vérification sur le passé : 2022-2023 (15 feux, 47 %) auraient raté la cible ; 2024-2025 (7 feux) n'auraient pas donné de verdict.
- **L'écart visé dépasse-t-il le bruit ?** Oui, avec au moins 10 feux.

### Changer un paramètre

- **Seuil de gravité à 500 m² :** 41 % (9 feux sur 22). **À 5 000 m² :** 18 % (4 sur 22). Le seuil de 1 000 m² garde assez de feux graves pour mesurer, et ces feux font 98 % de la surface (Q1).
- **Seuil du FWI à 11,2 :** 44 % (18 sur 41) : plus de feux, mais le renfort n'est pas en place ces jours-là.
- **La décision :** ces variantes ne changent pas le choix du créneau ; elles changent la valeur de départ, donc la cible devrait être recalculée de la même façon.

### RACER

| Critère | Jugement |
|---|---|
| Relevant | Oui : mesure ce que le groupe placé l'après-midi doit empêcher, qu'un feu devienne grave |
| Accepted | À confirmer avec le SDIS : les chefs de centre suivent plutôt les délais d'attaque |
| Credible | Oui : seuils fixés d'avance, cible calculée contre le hasard ; surfaces surtout estimées (contrôle par échantillon) |
| Easy | Oui pour le calcul (une table gold) ; suivi 2027 par NexSIS |
| Robust | Oui avec la règle des 10 feux : la cible ne peut être atteinte par hasard que 7,3 % du temps au plus. Le prix : un verdict qui peut attendre 2029 |

### Détournement, garde-fou, risque résiduel

- **Détournement :** noter 900 m² pour un feu de 1 200 m² fait baisser l'indicateur sans rien changer sur le terrain.
- **Garde-fou :** contrôle par échantillon des feux de 500 à 2 000 m² (surface NexSIS contre surface BDIFF 2027).
- **Risque résiduel :** l'indicateur compte des feux, pas des hectares : un seul feu de 50 ha compte comme un feu de 1 000 m². C'est l'objectif C et le contexte « plus gros feu de l'année » qui suivent les très grands feux.

### Pre-mortem

| Rang | Raison | Probabilité | Gravité | Garde-fou |
|---|---|---|---|---|
| 1 | Moins de 10 feux sur 2027-2028 : pas de verdict | Moyenne | Moyenne | Règle écrite à l'avance ; prolonger sur 2029 |
| 2 | Les feux graves partent hors du créneau | Moyenne | Haute | Indicateur de condition (matin et soir) |
| 3 | Le groupe est placé loin du départ du feu | Moyenne | Moyenne | Suivre le délai d'arrivée des engins dans NexSIS |

---
## Fiche C — Part des jours extrêmes où un feu devient grave — à relire

Indicateur : **part des jours extrêmes (FWI de 38 ou plus) où au moins un feu devient grave** (1 000 m² ou plus), avec son indicateur de mise en œuvre, le **taux de jours extrêmes avec un arrêté demandé la veille**.

### Fiche d'indicateur

| Rubrique | Valeur |
|---|---|
| Question et objectif | Question Q3 (seuil du palier extrême). Objectif C (`kpi/objectifs.md`, section 3) |
| Formule : numérateur | Nombre de jours où le FWI max du 77 atteint 38 et où au moins un feu de 1 000 m² ou plus part dans le 77 |
| Formule : dénominateur | Nombre de jours où le FWI max du 77 atteint 38 |
| Unité | % des jours extrêmes |
| Paramètres | Seuil du palier : FWI de 38 (borne EFFIS « très élevé », décision 011). Seuil de gravité : 1 000 m² (décision 010) |
| Périmètre, période, granularité, fréquence | Seine-et-Marne. Référence : 2022-2025 ; mesure : cumul depuis 2027, bilan au 31/12/2028. Un jour |
| Source et champs | Gold : `feux_de_foret` (`surface_m2`, `fwi_max_departement`, `date`) et `suivi_journalier_departement` (`fwi_max`). En 2027 : NexSIS et `suivi_dispositif_2027.csv` (`fwi_prevu`, `extreme_active`) |
| Lignes utilisables | 18 jours extrêmes sur 18 avec un FWI connu (2022-2025) ; 14 feux partis ces jours-là, tous avec une surface |
| Décision éclairée | 0 jour avec un feu grave et arrêté demandé : garder le palier. Un feu grave malgré l'arrêté : analyser son départ (heure, cause, délai d'attaque). Arrêté pas demandé : problème de procédure |
| Propriétaire | Calcul : à désigner. Demande d'arrêté : SDIS 77 ; signature : préfecture |

**Proxy et biais**

| Terme sans champ | Proxy utilisé | Biais | Sens |
|---|---|---|---|
| « Jour extrême » | FWI de 38 ou plus | Reconstitution en analyse, prévision en 2027 | Sens inconnu |
| « Feu grave » | Surface de 1 000 m² ou plus | Surfaces surtout estimées | Un feu proche du seuil peut basculer |

### Résultats

| Année | Jours extrêmes | Dont avec un feu grave | Part |
|---|---|---|---|
| 2022 | 15 | 3 (18 juin, 18 et 19 juillet) | 20 % |
| 2023 | 1 | 0 | 0 % |
| 2024 | 0 | 0 | — |
| 2025 | 2 | 0 | 0 % |
| **2022-2025** | **18** | **3** | **17 %** |

2026 : 36 jours extrêmes, et le feu de juillet (≈ 1 960 ha, hors BDIFF). Avant le feu du 12/07/2026, le FWI a dépassé 38 huit jours sur neuf.

**Pourquoi pas la surface brûlée par jour extrême (3 810 m² en 2022-2025) :** deux jours (18 et 19 juillet 2022) font 95 % de cette surface. Sur 20 jours tirés au sort, la cible de 1 900 m² est atteinte par hasard 21 % du temps. Compter les jours avec un feu grave ne dépend plus d'un seul feu.

### Référence, bruit, règle de lecture

- **Référence :** 17 % sur 2022-2025, choisie avant de regarder les résultats 2027.
- **Bruit :** probabilité de n'avoir aucun jour avec un feu grave par hasard si la part reste à 17 % (loi binomiale) : 16 % sur 10 jours, **6,5 % sur 15 jours**, 2,6 % sur 20 jours.
- **Seuil d'alerte :** 2 jours ou plus avec un feu grave sur 10 jours extrêmes ou moins (soit 20 % ou plus, le niveau de 2022) : le palier ne protège pas, revoir les mesures.
- **Règle de lecture :** verdict seulement avec au moins 15 jours extrêmes cumulés depuis 2027. En dessous : « les données ne permettent pas de trancher », bilan prolongé d'une saison. Vérification sur le passé : 2022 (15 jours, 3 avec un feu grave) aurait raté la cible ; 2023-2025 (3 jours) n'auraient pas donné de verdict.
- **L'écart visé dépasse-t-il le bruit ?** Oui, avec au moins 15 jours.

### Changer un paramètre

- **Seuil du palier de 38 à 30 :** 59 jours sur 2022-2025, dont 6 avec un feu grave (10 %). Le palier serait trois fois plus souvent actif pour une part plus faible.
- **Seuil de gravité à 10 000 m² :** 2 jours sur 18 (11 %) ; trop peu d'événements pour mesurer.
- **La décision :** 38 garde le palier extrême pour les jours qui brûlent vraiment.

### RACER

| Critère | Jugement |
|---|---|
| Relevant | Oui : le grand feu porte l'essentiel du risque en euros (section 5 du ROI), et tout grand feu a d'abord été un feu de 1 000 m² |
| Accepted | Probable : c'est l'événement que la direction veut éviter après juillet 2026 |
| Credible | Oui : seuils fixés d'avance, cible calculée contre le hasard |
| Easy | Oui : un nombre de jours, une date de demande d'arrêté |
| Robust | Oui avec la règle des 15 jours : la cible ne peut être atteinte par hasard que 6,5 % du temps. Le prix : un verdict qui peut attendre 2029 |

### Détournement, garde-fou, risque résiduel

- **Détournement :** rattacher un feu au lendemain d'un jour extrême, ou noter une surface juste sous 1 000 m².
- **Garde-fou :** date et heure d'alerte prises dans NexSIS, pas déclarées après coup ; contrôle par échantillon des surfaces de 500 à 2 000 m².
- **Risque résiduel :** l'indicateur dit si un feu devient grave, pas de combien : un feu de 2 000 ha compte comme un feu de 1 000 m². Le contexte « plus gros feu de l'année » le signale.

### Pre-mortem

| Rang | Raison | Probabilité | Gravité | Garde-fou |
|---|---|---|---|---|
| 1 | Moins de 15 jours extrêmes sur 2027-2028 : pas de verdict | Moyenne | Faible | Règle écrite à l'avance ; prolonger sur 2029 |
| 2 | L'arrêté arrive trop tard (signé le jour même) | Moyenne | Haute | Demande au plus tard la veille à 18 h |
| 3 | Grand feu parti la nuit ou le matin, hors renfort | Faible | Haute | Le palier extrême ajoute le guet, actif toute la journée |

---

## Jeu d'indicateurs v0 (groupe)

Mis à jour avec les objectifs A, B et C (décision 015).

| Rôle | Indicateur | Objectif | Raison |
|---|---|---|---|
| KPI principal | Part de la surface brûlée partie un jour de renfort (1 % → au moins 60 %) | A (Q3, seuil de renfort) | Dit si le renfort tombe les jours où la surface brûle |
| KPI principal | Part des feux de l'après-midi à risque qui deviennent graves (36 % → 15 %) | B (Q2, lieu et créneau) | Dit si le groupe placé l'après-midi empêche les feux de devenir graves |
| KPI principal | Part des jours extrêmes où un feu devient grave (17 % → 0) | C (Q3, seuil extrême) | Le grand feu porte l'essentiel du risque |
| KPI secondaire | Coût réel du dispositif (≈ 135 k€ en année moyenne, 322 k€ dans une année comme 2026) | Q4 | Contrainte de budget de la commande ; sert au ROI, pas à un objectif |
| Garde-fou | Taux de jours de renfort tenus (≥ 95 %) ; journées de renfort sous 21,3 (0) ; jours extrêmes avec arrêté demandé (100 %) ; part des feux graves hors du créneau (12 %) | A, B, C | Distinguent un échec de l'idée d'un échec de l'exécution, et empêchent de gagner en renforçant tout l'été |
| Contexte | Surface par après-midi de renfort (787 m², 2022-2025) | Hypothèse « − 50 % » du ROI | Suit l'effet du renfort sur la surface ; trop bruitée pour être un objectif (48 m² en 2023, 0 en 2024) |
| Contexte | Surface du plus gros feu de l'année (5 ha en 2016-2025 ; ≈ 1 960 ha en 2026) | B, C | Signale une catastrophe ; « moins de 50 ha » aurait été atteint par hasard 9 ans sur 10 |
| Contexte | Jours à 21,3 et à 38 par an | A, C | Expliquent le nombre de jours de renfort, le coût et le délai des verdicts |
| Écarté | Surface par après-midi de renfort comme objectif (ancien O1, 787 → 400 m²) | — | Cible atteinte sans action en 2023 et 2024 (décision 015) |
| Écarté | Surface brûlée par jour extrême (3 810 m²) | — | Deux jours font 95 % de la surface : cible atteinte par hasard 21 % du temps (décision 015) |
| Écarté | Part des feux graves l'après-midi, tous jours confondus (46 %) | — | Atteinte par hasard en 2024-2025 (17 %, 8 %) (décision 012) |
| Écarté | Taux de jours d'alerte avec feu | — | Compte les jours, pas la gravité ; 73 % de jours sans feu avec la Météo des forêts, 65 % avec le FWI en 2025 : écart trop faible pour guider le choix |
| Écarté | Comparaison du 77 aux autres départements d'Île-de-France | — | 3 feux chez les voisins (décision 007) |
