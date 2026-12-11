# Objectifs SMART et ROI : régler le dispositif sur la gravité

> Ce document reprend le projet à zéro, après le feu de juillet 2026. Il remplace, pour le pitch et le tableau de bord, les anciens objectifs et recommandations (documents 03 et 04, consultables dans l'historique git (commit `087c9a1`)).
>
> Tous les chiffres sont recalculés à partir des tables gold par `python docs/analyse/gravite_et_roi.py`. Le tableau de bord et ses valeurs de contrôle sont décrits dans `dashboard/README.md`.

## 1. La commande

Le SDIS 77 pose deux questions :

1. **Où** renforcer le dispositif ?
2. **À quel niveau de danger** le déclencher ?

Avec une contrainte : il ne peut pas renforcer partout, tout le temps. Chaque journée de renfort coûte.

## 2. Les quatre questions analytiques

| | Question | Réponse | Preuve (gold) |
|---|---|---|---|
| Q1 | La gravité est-elle concentrée sur quelques feux ? | **Oui.** 10 % des feux font 73 % de la surface brûlée. Les feux de 1 000 m² ou plus (32 % des feux) font 98 % de la surface. | `feux_de_foret`, 251 feux du 77, 2016-2025 |
| Q2 | Qu'ont en commun les feux graves ? | **L'heure de première alerte.** 75 % des feux graves sont signalés entre 13 h (incluse) et 18 h (exclue), contre 43 % des feux sous 1 000 m². Le lieu (Fontainebleau : 49 % dans les deux groupes) et le mois ne les distinguent pas. La cause un peu : quand elle est connue, travaux et malveillance font 49 % des feux graves contre 21 % des petits, mais sur 29 feux graves seulement (64 % de causes inconnues). | `heure_alerte`, `code_insee`, `cause`, `date` |
| Q3 | À partir de quel niveau de danger renforcer ? | **Renfort proposé de 12 h à 19 h dès un FWI prévu de 21,3.** Dans l'historique, les alertes entre 13 h et 18 h les jours à 21,3 ou plus représentent 59 % de la surface brûlée et un créneau d'environ 180 heures par an. La Météo des forêts de niveau 2 ou plus n'en couvre que 6 % l'été, 1 % sur toute la saison (2024-2025). | `fwi_max_departement`, `suivi_journalier_departement.fwi_max` |
| Q4 | Le renfort est-il rentable ? | **Oui à partir de 21,3 dans le scénario central.** Sous les hypothèses centrales, 1 € investi dans R1 et R2 correspond à environ 4 € de pertes évitées estimées. Pour un renfort sous 21,3, le modèle estime 0,14 € pour 1 € investi. | Hypothèses de la section 5 |

### La courbe des seuils (FWI max du jour dans le 77, feux 2022-2025)

| Seuil FWI | Classe EFFIS | Jours par an (2022-2025) | Jours en 2026 (au 31/08) | Surface couverte (2022–2025) |
|---|---|---|---|---|
| 11,2 | Modéré | 83 | 108 | 95 % |
| **21,3** | **Élevé** | **36** | **79** | **67 %** |
| 38 | Très élevé | 4,5 | 36 | 36 % |

Passer de 21,3 à 11,2 ajoute 47 jours par an pour 28 points de surface, soit environ 1,35 ha par an. Sur un après-midi de renfort, il brûle en moyenne **787 m²** ; sur un jour sous 21,3, **48 m²**, 16 fois moins.

### Ce que le diagnostic écarte

- **Compter les feux** : le nombre de feux varie de 5 à 35 par an selon l'activité humaine (2020 : déconfinement). Il ne dit rien de la gravité.
- **La Météo des forêts comme déclencheur** : publiée de juin à septembre seulement, elle laisse de côté avril et mai (le premier jour à 21,3 en 2026 est le 22 avril) et ne couvre que 6 % de la surface l'été, 1 % sur toute la saison (2024-2025). Elle reste l'outil d'information du public.
- **Cibler la cause comme levier principal** : elle est inconnue pour 64 % des feux graves. Parmi les causes connues, les travaux et la malveillance pèsent plus lourd chez les feux graves (49 % contre 21 %) : c'est un argument pour l'arrêté sur les travaux du palier extrême (R2), pas un indicateur mesurable.

## 3. Le dispositif proposé

| Palier | Déclencheur (FWI prévu la veille) | Moyenne des décomptes de 2022 à 2026 (décompte 2026) | Moyens |
|---|---|---|---|
| Vigilance | 11,2 inclus à 21,3 exclu | ≈ 43 (29) | Patrouilles de prévention avec l'ONF, sans renfort |
| Renfort | 21,3 ou plus. Dès 38, le palier extrême ajoute des moyens au renfort | ≈ 45 (79) | Un groupe feux de forêt près du massif de Fontainebleau, de 12 h à 19 h |
| Extrême | 38 ou plus | ≈ 11 (36) | Second groupe, guet, arrêté préfectoral sur les travaux en forêt, sites fermés |

Les décomptes 2022–2025 portent sur des années complètes. Celui de 2026 s'arrête au 31 août et entre tel quel dans la moyenne de budget utilisée pour le ROI. Cette moyenne combine donc quatre années complètes et une période partielle.

## 4. Les objectifs SMART

Les formulations (action, objectif, objectif SMART), la question et la décision de chaque objectif sont dans `kpi/objectifs.md`, section 3. Ici, chaque objectif est vérifié critère par critère. Le calcul des indicateurs, le bruit et les règles de lecture sont dans `kpi/02_fiches_indicateurs.md`.

Chaque objectif a :

- un **indicateur de résultat**, qui dit si l'objectif est atteint ou raté ;
- un **indicateur de mise en œuvre**, qui dit si l'action a bien été faite. Sans lui, un échec ne dit pas si c'est l'idée ou son exécution qui a manqué.

Chaque cible est fixée **hors du bruit** : sans changement, elle a moins de 10 % de chances d'être atteinte, d'après l'historique 2022-2025.

### Objectif A · Q3 · R1 · Renforcer les jours où la surface brûle

Part de la surface brûlée partie un jour de renfort : de **1 % à au moins 60 %**, sans aucun jour de renfort sous 21,3.

| Critère | Contenu |
|---|---|
| Spécifique | Un résultat (la part de la surface couverte par les jours de renfort), un déclencheur (FWI prévu de 21,3), une condition (aucun renfort sous 21,3) |
| Mesurable | Surface des feux partis un jour de renfort / surface de tous les feux de la saison. Référence simulée : 1 % avec la règle Météo des forêts de niveau 2 ou plus (524 m² sur 39 957 m², 65 feux de 2024-2025). Hors du bruit : aucune des saisons simulées avec la règle Météo des forêts n'atteint la cible de 60 % ; la part de surface couverte ne dépasse pas 8 % dans ces simulations |
| Atteignable | Sur les mêmes feux de 2024-2025, le seuil de 21,3 aurait couvert 83 % ; sur 2022-2025, 67 %. Une saison au FWI atteint 60 % environ 6 fois sur 10 : le bilan est confirmé sur deux saisons |
| Réaliste | Le nombre de jours dépend du FWI : 36 par an en moyenne sur 2022-2025, 79 en 2026. Le coût suit (section 5) |
| Temporel | Saison 2027 (année civile, décision 015), bilan au 31 décembre 2027, confirmé sur 2027-2028 |
| Mise en œuvre | Renfort en place **au moins 95 % des jours** où le FWI prévu atteint 21,3 ; **0 journée de renfort** sous 21,3 |

### Objectif B · Q2 · R1 · Moins de feux qui deviennent graves l'après-midi

Part des feux graves parmi les feux partis de 13 h à 18 h un jour à 21,3 ou plus : de **36 % à 15 % au plus**, sans hausse hors de ce créneau.

| Critère | Contenu |
|---|---|
| Spécifique | Une population (les feux de l'après-midi un jour à risque), un seuil de gravité (1 000 m²), une condition (pas de hausse le matin et le soir) |
| Mesurable | Feux de 1 000 m² ou plus / feux partis de 13 h à 18 h un jour où le FWI atteint 21,3. Départ : 36 % (8 sur 22, 2022-2025) ; hors créneau : 12 % (3 sur 26). Hors du bruit : sur 10 à 22 feux, la probabilité estimée d'atteindre 15 % ou moins sans changement culmine à 7,3 % |
| Atteignable | Le groupe placé près du massif raccourcit le délai d'attaque, ce qui empêche une partie des feux de dépasser 1 000 m². Cible ambitieuse : il faut diviser la part par plus de 2. Proposition de l'équipe, à valider avec le SDIS |
| Réaliste | Le même groupe que l'objectif A, sans coût supplémentaire |
| Temporel | Bilan au 31 décembre 2028, sur au moins 10 feux cumulés depuis 2027 (environ 5 par an) ; prolongé d'une saison s'il en manque |
| Mise en œuvre | La même que l'objectif A |

### Objectif C · Q3 · R2 · Aucun feu grave les jours extrêmes

Part des jours extrêmes où un feu devient grave : de **17 % à 0**, sur au moins 15 jours extrêmes, avec un arrêté demandé chaque jour extrême.

| Critère | Contenu |
|---|---|
| Spécifique | Un palier (extrême), un déclencheur (FWI prévu de 38), quatre mesures (second groupe, guet, arrêté sur les travaux, sites fermés) |
| Mesurable | Jours extrêmes avec au moins un feu de 1 000 m² ou plus / jours extrêmes. Départ : 17 % (3 jours sur 18, 2022-2025). Hors du bruit : 0 sur 15 jours n'arrive par hasard que 6,5 % du temps |
| Atteignable | Avant le feu du 12 juillet 2026, le FWI a dépassé 38 huit jours sur neuf : le palier aurait été actif avant le départ. Proposition de l'équipe, à valider avec le SDIS |
| Réaliste | ≈ 11 jours par an, 55 k€. L'arrêté relève de la préfecture : l'objectif porte sur la demande du SDIS, pas sur la signature |
| Temporel | Bilan au 31 décembre 2028, sur au moins 15 jours extrêmes cumulés depuis 2027 (0 à 36 par an sur 2022-2026) ; prolongé d'une saison s'il en manque |
| Mise en œuvre | Arrêté demandé **100 % des jours** où le FWI prévu atteint 38, au plus tard la veille à 18 h |

## 5. Les recommandations et leur ROI

| | Recommandation | Coût par an | Pertes évitées par an | Pour 1 € investi |
|---|---|---|---|---|
| R1 | Renforcer les après-midi où le FWI prévu atteint 21,3 (≈ 45 jours) | 80 k€ | 210 k€ | 2,6 € |
| R2 | Déclarer « jour extrême » quand le FWI prévu atteint 38 (≈ 11 jours) | 55 k€ | 330 k€ | 6 € |
| R1 + R2 | | **135 k€** | **540 k€** | **4 €** |
| R3 | Ne pas renforcer en dessous de 21,3 | — | — | **≈ 110 k€ économisés par an** |

### Le calcul

- **Pertes attendues sans rien changer** :
  - feux ordinaires : 65 ha en 10 ans, soit 6,5 ha par an × 20 000 € = **130 k€ par an** ;
  - catastrophe : 50 M€ une fois tous les 30 ans = **1,67 M€ par an**.
- **R1** : 45 jours × 1 800 € = 80 k€. Pertes évitées : la moitié de la surface des jours de renfort (130 k€ × 67 % × 50 % = 43 k€), plus 10 % du risque de catastrophe (167 k€) = 210 k€.
- **R2** : 11 jours × 5 000 € de plus que le renfort = 55 k€. Pertes évitées : 20 % du risque de catastrophe = 333 k€.
- **R3** : renforcer aussi les 43 jours entre 11,2 et 21,3 coûterait 43 × 3 000 € = 130 k€, pour 130 k€ × 28 % × 50 % = 18 k€ de pertes évitées. Ne pas le faire économise 130 − 18 ≈ **110 k€ par an**.

**L'essentiel du gain vient du grand feu évité**, pas des petits feux : sans la catastrophe, R1 rapporterait 0,5 € pour 1 €. Le ROI est donc sensible à deux hypothèses (le coût et la fréquence d'une catastrophe). Le classement R2 > R1 > « renforcer sous 21,3 » tient sur toute la fourchette ; seuls les montants bougent.

### Les hypothèses

| Paramètre | Valeur centrale | Fourchette | Base |
|---|---|---|---|
| Journée de renfort, 12 h-19 h | 1 800 € | — | Environ 20 sapeurs-pompiers × 9 à 13 € de l'heure (indemnités des volontaires), plus les engins |
| Journée de renfort, 24 h | 3 000 € | — | Même base |
| Surcoût d'un jour extrême | 5 000 € | — | Second groupe et guet (≈ 7 000 € la journée au total) |
| Valeur d'un hectare brûlé | 20 k€ | 10 à 40 k€ | Reconstitution 4 à 10 k€ par ha, services rendus par la forêt ≈ 970 € par ha et par an |
| Catastrophe type 2026 | 50 M€ | — | 2 000 ha × 20 k€, plus ≈ 10 M€ de lutte. Aucun bilan officiel publié |
| Fréquence | 1 fois tous les 30 ans | 20 à 50 ans | Aucun feu de plus de 5 ha en 2016-2025 |
| Effet du renfort sur la surface | − 50 % | — | Hypothèse du groupe, suivie par l'indicateur de contexte « surface par après-midi de renfort » (`kpi/02_fiches_indicateurs.md`, jeu v0) |
| Effet sur le risque de catastrophe | R1 : − 10 % ; R2 : − 20 % | − 10 à − 30 % | Hypothèse du groupe, à confronter aux délais d'attaque NexSIS |

## 6. Limites

- **4 saisons seulement** croisent le FWI et les feux (2022-2025) ; la BDIFF 2026 n'est pas encore publiée.
- **L'heure de la BDIFF est celle de l'alerte**, pas de l'éclosion.
- **Le FWI Copernicus est reconstitué après coup.** En opérationnel, il faut la prévision (EFFIS ou Météo-France), un peu moins précise.
- **FWI max du département** : le point le plus dangereux de la grille, pas forcément celui du massif. Le point de Féricy (11 km de Fontainebleau) est disponible dans `danger_journalier_point_meteo` pour vérifier.
- **Le ROI repose sur des hypothèses** (section 5), pas sur un bilan officiel.

## 7. Ce qui change par rapport aux versions précédentes

| Avant | Maintenant | Pourquoi |
|---|---|---|
| Objectifs en nombre de feux ou de jours d'alerte (ancien document 03) | Objectifs en surface, rapportée aux jours à risque | 10 % des feux font 73 % de la surface ; le nombre de feux est du bruit |
| Seuil FWI 11,2 (« modéré ») | Seuil 21,3 pour le renfort, 38 pour l'extrême | 11,2 coûte 47 jours de plus par an pour 1,35 ha |
| Pas d'heure dans l'analyse | Créneau 13 h-18 h au cœur de la réponse | 75 % des feux graves ; nouvelle colonne `heure_alerte` dans gold |
| « ROI » = rapport de notes | ROI en euros, hypothèses affichées | Lisible par un financeur |
| Objectifs O1 à O3 (787 → 400 m² par après-midi de renfort ; aucun feu de plus de 50 ha ; budget de 140 k€) | Objectifs A, B et C (`kpi/objectifs.md`, section 3) | O1 : cible atteinte sans action en 2023 et 2024 (48 et 0 m²). La cible antérieure du pitch (46 % → 30 % de feux graves) avait déjà été atteinte en 2025 (8 %). O2 : aucun feu de plus de 5 ha en 2016-2025, cible atteinte par hasard 9 ans sur 10. O3 : départ calculé par le plan lui-même, donc atteint dès qu'on l'applique ; le budget devient la condition de A. Les nouvelles cibles sont fixées hors du bruit (décision 015) |
| Objectifs d'analyse « Mesurer, Comparer, Calculer, Chiffrer… d'ici le 11/12/2026 » | Retirés : ce sont les réponses aux questions Q1 à Q4 (section 2) | Une question reçoit une réponse, un objectif est atteint ou raté |
| Pitch du 09/12 : R3 « 130 k€ économisés » | ≈ 110 k€ | 130 k€ était le coût évité ; il faut retirer les 18 k€ de pertes que ces jours auraient évitées |
| Feu de juillet 2026 absent | Au centre du raisonnement (objectif C, ROI) | C'est l'événement qui fait le risque |
