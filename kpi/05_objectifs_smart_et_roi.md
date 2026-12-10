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
| Q2 | Qu'ont en commun les feux graves ? | **L'heure.** 75 % des feux graves partent entre 13 h et 18 h, contre 43 % des petits feux. Le lieu (Fontainebleau : 49 % dans les deux groupes) et le mois ne les distinguent pas. La cause un peu : quand elle est connue, travaux et malveillance font 49 % des feux graves contre 21 % des petits, mais sur 29 feux graves seulement (64 % de causes inconnues). | `heure_alerte`, `code_insee`, `cause`, `date` |
| Q3 | À partir de quel niveau de danger renforcer ? | **FWI prévu de 21,3**, de 13 h à 18 h. Ce créneau, environ 180 heures par an, concentre 59 % de la surface brûlée. La Météo des forêts de niveau 2 ou plus n'en couvre que 6 %. | `fwi_max_departement`, `suivi_journalier_departement.fwi_max` |
| Q4 | Le renfort est-il rentable ? | **Oui, au-dessus de 21,3 ; non en dessous.** 1 € investi évite environ 4 € de pertes. En dessous de 21,3, 1 € n'en éviterait que 0,14. | Hypothèses de la section 5 |

### La courbe des seuils (FWI max du jour dans le 77, feux 2022-2025)

| Seuil FWI | Classe EFFIS | Jours par an (2022-2025) | Jours en 2026 | Surface couverte |
|---|---|---|---|---|
| 11,2 | Modéré | 83 | 108 | 95 % |
| **21,3** | **Élevé** | **36** | **79** | **67 %** |
| 38 | Très élevé | 4,5 | 36 | 36 % |

Passer de 21,3 à 11,2 ajoute 47 jours par an pour 28 points de surface, soit environ 1,35 ha par an. Sur un après-midi de renfort, il brûle en moyenne **787 m²** ; sur un jour sous 21,3, **48 m²**, 16 fois moins.

### Ce que le diagnostic écarte

- **Compter les feux** : le nombre de feux varie de 5 à 35 par an selon l'activité humaine (2020 : déconfinement). Il ne dit rien de la gravité.
- **La Météo des forêts comme déclencheur** : publiée de juin à septembre seulement, elle laisse de côté avril et mai (le premier jour à 21,3 en 2026 est le 22 avril) et ne couvre que 6 % de la surface. Elle reste l'outil d'information du public.
- **Cibler la cause comme levier principal** : elle est inconnue pour 64 % des feux graves. Parmi les causes connues, les travaux et la malveillance pèsent plus lourd chez les feux graves (49 % contre 21 %) : c'est un argument pour l'arrêté sur les travaux du palier extrême (R2), pas un indicateur mesurable.

## 3. Le dispositif proposé

| Palier | Déclencheur (FWI prévu la veille) | Jours par an, 2022-2026 (2026) | Moyens |
|---|---|---|---|
| Vigilance | 11,2 à 21,3 | ≈ 43 (29) | Patrouilles de prévention avec l'ONF, sans renfort |
| Renfort | 21,3 ou plus | ≈ 45 (79) | Un groupe feux de forêt près du massif de Fontainebleau, de 12 h à 19 h |
| Extrême | 38 ou plus | ≈ 11 (36) | Second groupe, guet, arrêté préfectoral sur les travaux en forêt, sites fermés |

## 4. Les objectifs SMART

Chaque objectif est une **hypothèse à tester** : « en faisant X, l'indicateur passera de A à B d'ici telle date ». Chacun a :

- un **indicateur de résultat**, qui dit si l'hypothèse est vraie ;
- un **indicateur de mise en œuvre**, qui dit si l'action a bien été faite. Sans lui, un échec ne dit pas si c'est l'idée ou son exécution qui a manqué.

### Objectif 1 · R1 · Diviser par 2 la surface brûlée les après-midi à risque

> En plaçant un groupe feux de forêt près du massif de 12 h à 19 h chaque jour où le FWI prévu atteint 21,3, le SDIS 77 ramènera la surface brûlée par après-midi de renfort de **787 m² (2022-2025) à 400 m² au plus**, sur la saison du 15 avril au 30 septembre 2027.

| Critère | Contenu |
|---|---|
| Spécifique | Une action (le renfort), un lieu (le massif), un créneau (12 h-19 h), un déclencheur (FWI prévu ≥ 21,3) |
| Mesurable | Surface des feux partis de 13 h à 18 h un jour de FWI ≥ 21,3, divisée par le nombre de ces jours. Départ : 113 381 m² / 144 jours = 787 m² |
| Atteignable | Le renfort raccourcit le délai d'attaque, ce qui réduit la surface des feux que l'on attrape tôt : c'est l'hypothèse « − 50 % » du ROI. Les jours sous 21,3, il brûle déjà 16 fois moins |
| Réaliste | ≈ 45 jours par an, 80 k€ ; moins de 0,1 % du budget du SDIS |
| Temporel | Saison 2027 (15 avril-30 septembre). Bilan le 31 octobre 2027 sur les relevés d'intervention (NexSIS), confirmé par la BDIFF 2027 |
| Mise en œuvre | Renfort en place **au moins 95 % des jours** où le FWI prévu atteint 21,3 |

**Pourquoi pas « 46 % → 30 % de feux graves l'après-midi » (version du pitch du 09/12) :** cette part a valu 17 % en 2024 et 8 % en 2025, sans aucune action. La cible aurait été atteinte par hasard. En rapportant la surface au nombre de jours à risque, l'indicateur ne dépend plus de la sévérité de l'année.

**Limite :** l'indicateur varie beaucoup d'une année à l'autre (0 m² en 2024, 1 290 m² en 2022). Si 2027 compte moins de 10 feux l'après-midi de renfort, le verdict sera « tendance » et confirmé sur 2027-2028.

### Objectif 2 · R2 · Aucun grand feu, même un jour extrême

> En déclarant « jour extrême » tous les jours où le FWI prévu atteint 38, le SDIS 77 et la préfecture feront en sorte qu'**aucun feu ne dépasse 50 ha** dans le 77 en 2027 (1 960 ha en juillet 2026 ; aucun feu de plus de 5 ha de 2016 à 2025).

| Critère | Contenu |
|---|---|
| Spécifique | Un palier (extrême), un déclencheur (FWI ≥ 38), quatre mesures (second groupe, guet, arrêté travaux, sites fermés) |
| Mesurable | Surface du plus gros feu de l'année dans le 77 |
| Atteignable | Avant le feu du 12 juillet 2026, le FWI a dépassé 38 huit jours sur neuf (à partir du 4 juillet) : le palier aurait été actif bien avant le départ |
| Réaliste | ≈ 11 jours par an, 55 k€ ; 36 jours (≈ 180 k€) dans une année comme 2026 |
| Temporel | Année 2027, bilan au 31 octobre 2027 |
| Mise en œuvre | Arrêté « jour extrême » pris **100 % des jours** où le FWI prévu atteint 38, au plus tard la veille à 18 h |

**Limite :** sur une seule année, l'absence de grand feu peut tenir à la chance. C'est pourquoi l'indicateur de mise en œuvre compte autant que le résultat.

### Objectif 3 · R3 · Tenir le budget en ne renforçant pas en dessous de 21,3

> En ne déclenchant le renfort qu'à partir d'un FWI prévu de 21,3, le SDIS 77 tiendra le coût du dispositif à **140 k€ au plus en année normale** (330 k€ au plus dans une année comme 2026), voté avant le 1er juin 2027.

| Critère | Contenu |
|---|---|
| Spécifique | Une règle (pas de renfort sous 21,3), un plafond de dépense |
| Mesurable | Coût réel du dispositif 2027 (journées payées × coût par journée) ; nombre de journées de renfort payées un jour où le FWI prévu est sous 21,3 |
| Atteignable | 45 × 1 800 € + 11 × 5 000 € ≈ 135 k€ en année moyenne ; 322 k€ avec les jours de 2026 |
| Réaliste | Moins de 0,2 % du budget du SDIS. Renforcer aussi entre 11,2 et 21,3 coûterait 130 k€ de plus pour 18 k€ de pertes évitées |
| Temporel | Budget voté avant le 1er juin 2027, bilan au 31 octobre 2027 |
| Mise en œuvre | **0 journée de renfort** payée un jour où le FWI prévu est sous 21,3 |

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
| Effet du renfort sur la surface | − 50 % | — | Hypothèse du groupe, testée par l'objectif 1 |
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
| Pitch du 09/12 : objectif 1 « 46 % → 30 % » | « 787 → 400 m² par après-midi de renfort » | La part valait déjà 8 % en 2025 sans action |
| Pitch du 09/12 : R3 « 130 k€ économisés » | ≈ 110 k€ | 130 k€ était le coût évité ; il faut retirer les 18 k€ de pertes que ces jours auraient évitées |
| Feu de juillet 2026 absent | Au centre du raisonnement (objectif 2, ROI) | C'est l'événement qui fait le risque |
