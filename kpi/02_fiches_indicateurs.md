# Fiches indicateurs

Une fiche par objectif (voir `kpi/objectifs.md`). Chacun remplit **sa** fiche sur sa propre branche, sans toucher aux autres sections. La section « Jeu d'indicateurs v0 » est remplie en groupe, à la mise en commun.

---
## Fiche G1 — Concentration géographique des feux — Iris

Indicateur : **part des départs de feu partis dans la zone couverte**.

### Fiche d'indicateur

| Rubrique | Valeur |
|---|---|
| Question et objectif | Question G1 : les départs de feu en Seine-et-Marne sont-ils concentrés sur quelques communes ou massifs, et ces zones restent-elles les mêmes d'une année à l'autre ? Objectif : d'ici la fin de la saison 2027, faire passer de [a %] à [b %] la part des départs de feu du 77 qui partent dans une commune couverte par une patrouille ou un point de guet, sans couvrir plus de [k] communes |
| Formule : numérateur | Nombre de départs de feu du 77 dont le Code INSEE appartient à la zone couverte (les k communes retenues), sur la période de mesure |
| Formule : dénominateur | Nombre total de départs de feu du 77 sur la même période |
| Unité | % des départs de feu |
| Paramètres | k, le nombre de communes couvertes (1, 3 ou 5 ; valeur retenue : 3). Fixés d'avance : la règle de choix (les k communes qui ont eu le plus de feux sur la période de sélection), les périodes (sélection sur 2016-2023, mesure sur 2024-2025), la pondération (chaque feu compte pour 1 ; variante : pondération par la Surface parcourue) |
| Périmètre, période, granularité, fréquence | Seine-et-Marne. 2016-2025 (sélection 2016-2023, mesure 2024-2025). Un feu. Une fois par saison, après la diffusion de la BDIFF (N-1) |
| Source et champs | BDIFF, export CSV du portail, critères Département = 77, du 01/01/2016 au 31/12/2025 (profil : `docs/qualite/rapport-bdiff.md`) : `Code INSEE`, `Nom de la commune`, `Surface parcourue (m2)`, `Année`, `Numéro` |
| Lignes utilisables | 251 / 251 (100 %) : Code INSEE, Date de première alerte et Surface parcourue remplis partout, aucun doublon Année + Numéro (règles R1 et R2 réussies). Période de mesure 2024-2025 : 65 feux (10 en 2024, 55 en 2025) |
| Proxy et biais | Voir ci-dessous |
| Décision éclairée | Taux élevé et commune stable d'une année à l'autre : prépositionner patrouilles et guet sur cette commune. Taux faible ou communes qui changent chaque année : préférer des moyens mobiles à des moyens fixes |
| Propriétaire | Calcul : Iris. Relecture : [responsable qualité et conformité] |

**Proxy et biais**

| Terme sans champ | Proxy utilisé | Biais | Sens |
|---|---|---|---|
| « Commune couverte par une patrouille ou un point de guet » | Les k communes qui ont eu le plus de feux par le passé | La liste réelle du SDIS n'est pas connue (à demander) ; le proxy suppose que les feux futurs partent au même endroit | Surestime la part atteignable si les zones changent d'une année à l'autre |
| « Zone surveillée » | La commune entière | La commune de Fontainebleau contient une grande partie de la forêt : couvrir la commune ne dit pas quelle partie du massif est surveillée | Surestime la couverture réelle |
| « Massif » | La commune | La BDIFF n'a ni coordonnées ni notion de massif : un massif à cheval sur plusieurs communes est découpé | Sens inconnu |
| « Importance d'un feu » (variante pondérée) | `Surface parcourue (m2)` | 194 surfaces sur 251 sont estimées, pas mesurées (77 %) | Ordre de grandeur seulement |

### Résultats

Communes choisies sur 2016-2023, taux mesuré sur 2024-2025 (65 feux) :

| k | Communes retenues | Part des feux dans la zone | Part de la surface hors zone (garde-fou) |
|---|---|---|---|
| 1 | Fontainebleau | 44,6 % | 15,0 % |
| **3** | Fontainebleau, Noisy-sur-École, Nemours | **50,8 %** | **12,9 %** |
| 5 | + Arbonne-la-Forêt, Larchant | 53,8 % | 7,9 % |

Stabilité (nombre d'années, de 2016 à 2025, où la commune est dans le top 3 annuel) : Fontainebleau 10 / 10, Nemours 4 / 10, Noisy-sur-École 3 / 10.

**Verdict :** l'hypothèse « les feux sont concentrés sur quelques communes, toujours les mêmes » est **confirmée pour Fontainebleau seulement**. Elle est stable chaque année et regroupe près de la moitié des feux, même hors échantillon. Nemours et Noisy-sur-École sont instables : sous le garde-fou de stabilité (5 années sur 10), elles ne justifient pas de moyens fixes.

### Changer un paramètre

On fait passer k de 3 à 5 (mesure hors échantillon 2024-2025).

**Ce qui change :**
- **Le numérateur et le taux :** de 50,8 % à 53,8 %, soit + 3 points pour 2 communes de plus.
- **Le garde-fou :** la surface hors zone baisse de 12,9 % à 7,9 %.
- **Le coût :** deux zones de plus à couvrir par des patrouilles ou du guet.
- **La décision :** Fontainebleau apporte 44,6 points à elle seule ; chaque commune ajoutée ensuite n'apporte que 1 à 3 points. Au-delà de k = 1, une commune de plus coûte autant pour un gain faible : c'est un argument pour placer les moyens fixes sur Fontainebleau et redéployer le reste du budget vers le dispositif renforcé (G2).

**Ce qui ne change pas :** la formule, l'unité, le dénominateur (65 feux sur la période de mesure), la source et les champs, le grain, les proxys.

### RACER

| Critère | Jugement |
|---|---|
| Relevant | Oui : il répond directement au premier arbitrage de la commande, « où faut-il concentrer nos moyens » |
| Accepted | À confirmer avec le SDIS, qui doit fournir la liste des communes couvertes aujourd'hui et le plafond k fixé par le budget |
| Credible | Oui : k et les périodes sont fixés avant le calcul, et le résultat hors échantillon (50,8 %) reste proche du résultat sur toute la période (58,6 %) |
| Easy | Oui pour le calcul : une seule source, des champs remplis à 100 %, quelques lignes de code. Non pour le suivi de 2027 : la BDIFF ne publie qu'avec un an de retard |
| Robust | Moyen : il peut être gonflé en choisissant les communes après avoir vu les résultats ; la règle hors échantillon et les deux garde-fous le protègent |

### Détournement, garde-fou, risque résiduel

- **Détournement :** celui qui calcule choisit les k communes sur la même période que celle où il mesure le taux. Ce sont par construction celles qui ont eu le plus de feux : le taux paraît meilleur (58,6 % sur 2016-2025 contre 50,8 % hors échantillon) sans rien prouver pour 2027. Même effet en retenant seulement les saisons record (62 feux en 2020, 55 en 2025).
- **Garde-fou :** une **règle fixée à l'avance** (communes choisies sur 2016-2023, taux mesuré sur 2024-2025), et un contrepoids, la **part de la surface parcourue hors de la zone couverte** (12,9 % pour k = 3). Ce contrepoids mesure l'impact des feux et non leur nombre : si la zone capte beaucoup de petits feux mais que les gros partent ailleurs, il monte alors que l'indicateur reste haut.
- **Risque résiduel :** l'indicateur mesure où sont les moyens, pas ce qu'ils empêchent. Une commune couverte n'a pas moins de feux pour autant. Aucun des deux garde-fous ne voit les feux non saisis dans la BDIFF.

### Pre-mortem

Dans un an, l'indicateur a fait prendre une mauvaise décision au SDIS. Les raisons plausibles, de la plus probable et grave à la moins probable :

| Rang | Raison | Probabilité | Gravité | Garde-fou |
|---|---|---|---|---|
| 1 | La concentration venait de quelques saisons exceptionnelles : en 2027, les feux sont partis ailleurs et les moyens fixes étaient mal placés | Haute | Haute | Stabilité affichée à côté du taux : nombre d'années où chaque commune retenue est dans le top 3. Moins de 5 années sur 10 : pas de moyens fixes sur cette commune (aujourd'hui, seule Fontainebleau passe : 10 / 10) |
| 2 | La zone captait beaucoup de petits feux, mais les gros sont partis dans d'autres communes | Moyenne | Haute | Contrepoids : part de la surface parcourue hors zone. Au-delà de 50 %, on revoit le choix des communes (aujourd'hui : 12,9 %) |
| 3 | « Couvrir Fontainebleau » ne disait pas où placer les moyens dans un massif aussi grand : ils ont été dispersés | Moyenne | Moyenne | Pas de garde-fou pour l'instant : il faudrait une localisation plus fine (coordonnées du SDIS, BD Forêt) |

Situation de référence : [a %] à mesurer (liste des communes couvertes aujourd'hui à demander au SDIS). Valeur du proxy, hors échantillon 2024-2025 : 50,8 % pour k = 3, 44,6 % pour Fontainebleau seule.

---

## Fiche G2 — Seuil de déclenchement — Aboubacrine

Indicateur : **taux de jours d'alerte sans feu**.

### Fiche d'indicateur

| Rubrique | Valeur |
|---|---|
| Question et objectif | Question G2 : pour chaque niveau de la Météo des forêts, quelle part des jours a eu au moins un départ de feu dans le 77 ? Objectif : d'ici la fin de l'été 2027, faire passer de [a %] à [b %] la part des jours de niveau ≥ N où aucun feu ne part, sans augmenter la part des feux qui partent les jours de niveau < N |
| Formule : numérateur | Nombre de jours où le niveau prévu pour le 77 est ≥ N et où aucun départ de feu n'a eu lieu dans le 77 |
| Formule : dénominateur | Nombre de jours où le niveau prévu pour le 77 est ≥ N, sur la période couverte par l'indice |
| Unité | % de jours |
| Paramètres | N, le seuil (2, 3 ou 4). Fixés d'avance : l'échéance (`niveau_j1`, la prévision faite la veille pour le lendemain, puisque c'est la veille que le SDIS décide) et la définition d'un feu (une fiche BDIFF) |
| Périmètre, période, granularité, fréquence | Seine-et-Marne. Saisons de l'indice (juin à septembre) où l'indice et les feux existent tous les deux : 2024 et 2025. Un jour pour le 77. Calcul mensuel pendant la saison, bilan en fin de saison |
| Source et champs | Météo des forêts, archives data.gouv.fr (`mdf_2024.csv`, `mdf_2025.csv`) : `date`, `num_dep`, `niveau_j1`. BDIFF, export CSV du portail : `Date de première alerte`, `Département`. Jointure : département + jour |
| Lignes utilisables | Météo des forêts 77 : 120 / 120 en 2024, 120 / 120 en 2025. BDIFF 77 2025 : 55 / 55 (aucune fiche marquée « données partielles »), dont 30 pendant la saison de l'indice. BDIFF 2024 : pas encore ouverte de mon côté, à reprendre de l'export d'Iris (2016-2025) |
| Proxy et biais | Voir ci-dessous |
| Décision éclairée | Taux élevé : beaucoup de jours déclenchés pour rien, on relève N, à condition que le garde-fou (feux les jours < N) n'augmente pas. Taux faible : N peut rester, ou baisser si le budget le permet |
| Propriétaire | Calcul : Aboubacrine. Relecture : responsable qualité et conformité |

**Proxy et biais**

| Terme sans champ | Proxy utilisé | Biais | Sens |
|---|---|---|---|
| « Aucun feu ne part » | Aucune fiche BDIFF ce jour-là dans le 77 | La BDIFF ne garde que les feux de forêt. Un petit feu de champ ou un départ éteint tout de suite peut ne pas y être | Surestime les jours sans feu, donc le taux |
| « Le jour concerné par le niveau » | `date` de publication + 1 jour pour `niveau_j1` | Déduit, pas écrit dans la documentation de Météo-France. Si c'est faux, tous les feux sont décalés d'un jour | Sens inconnu |
| « Le jour du feu » | `Date de première alerte` | Un feu qui dure plusieurs jours n'est rattaché qu'à son premier jour | Surestime un peu les jours sans feu |

### Changer un paramètre

On fait passer N de 3 (« élevé », le « danger élevé » de la commande) à 2 (« modéré »).

**Ce qui change :**
- **Le dénominateur :** les jours de niveau 2 sont ajoutés. Dans le 77, on passe de 1 jour (2025, et aucun en 2024) à 22 jours (2025, toujours aucun en 2024).
- **La lisibilité :** avec N = 3, un seul jour : le taux vaut 0 % ou 100 %, il ne veut rien dire. Avec N = 2, il devient calculable.
- **Le garde-fou :** avec N = 3, tous les feux des jours de niveau 2 comptent comme « hors alerte ». Avec N = 2, beaucoup moins.
- **La décision :** avec N = 2, un taux élevé pousse à remonter à 3. Avec N = 3, on ne peut rien conclure, faute de jours.
- **Le coût :** N = 2 déclenche le dispositif beaucoup plus souvent.

**Ce qui ne change pas :** la formule, l'unité, la source et les champs, le grain (un jour pour le 77), la période, la définition d'un feu.

### RACER

| Critère | Jugement |
|---|---|
| Relevant | Oui : il mesure directement ce que l'objectif veut faire baisser, les jours où le dispositif est déclenché pour rien |
| Accepted | À confirmer avec le SDIS : la définition d'un feu (une fiche BDIFF = un feu de forêt) et la valeur de N. Les termes « jour avec feu » et « niveau de danger » sont encore « à vérifier » dans le glossaire |
| Credible | Oui si N, l'échéance et la définition d'un feu sont écrits dans la fiche avant le calcul. Deux personnes liront alors la même chose : un taux élevé veut dire beaucoup d'alertes sans feu |
| Easy | Oui pour le calcul : deux CSV publics et une jointure par jour. Non pour le suivi de 2027 : la BDIFF ne publie qu'avec un an de retard, il faudra les relevés du SDIS |
| Robust | Faible tel quel : très peu de jours de niveau élevé dans le 77, et il peut être détourné en changeant N. Voir garde-fous ci-dessous |

### Détournement, garde-fou, risque résiduel

- **Détournement :** celui qui fixe le seuil monte N à 4. Il ne reste que les jours les plus secs, où il y a plus souvent un feu : le taux baisse et l'objectif semble atteint. En réalité, le dispositif n'est presque plus déclenché, et les feux partent sans lui.
- **Garde-fou :** le **taux de feux partis les jours de niveau < N** (nombre de feux un jour de niveau < N / nombre de feux pendant la saison de l'indice). Il compte des feux, pas des jours : il monte justement quand on monte N. C'est la condition de notre objectif. On affiche aussi le **nombre de jours de niveau ≥ N** à côté du taux, avec un **seuil plancher** : sous [k] jours (k à fixer), on ne lit pas le taux.
- **Risque résiduel :** un jour d'alerte sans feu n'est pas forcément une fausse alerte. Les patrouilles et le guet ont pu empêcher un feu. Aucun des deux garde-fous ne le voit : un dispositif efficace donne l'air d'un mauvais seuil.

### Pre-mortem

Dans un an, l'indicateur a fait prendre une mauvaise décision au SDIS. Les raisons plausibles, de la plus probable et grave à la moins probable :

| Rang | Raison | Probabilité | Gravité | Garde-fou |
|---|---|---|---|---|
| 1 | Le seuil a été fixé sur trop peu de jours (2 saisons, 1 seul jour de niveau 3 dans le 77) : le résultat tenait au hasard d'un été | Haute | Haute | Seuil plancher de jours, volume affiché à côté du taux, recalcul à chaque saison |
| 2 | Le dispositif a empêché des feux, ses jours sont passés pour de fausses alertes, et on a relevé N à tort | Moyenne | Haute | Contrôle par échantillon : pour quelques jours d'alerte sans feu, demander au SDIS si une patrouille est intervenue |
| 3 | Le niveau a été rattaché au mauvais jour (décalage d'un jour entre la publication et le feu) | Moyenne | Moyenne | Pas de garde-fou pour l'instant : à confirmer auprès de Météo-France |

---

## Fiche G3 — Feux des jours d'indice bas — Harrold

Indicateur : **nombre de feux partis les jours d'indice bas, pour la cause, la commune ou la période identifiée**.

### Fiche d'indicateur

| Rubrique | Valeur |
|---|---|
| Question et objectif | Question G3 : les feux du 77 qui partent les jours de niveau d'indice bas (niveau < [N]) ont-ils une cause, une commune ou une période en commun ? Objectif : d'ici la fin de la saison 2027, faire passer de [a] à [b] le nombre de ces feux pour la cause, la commune ou la période identifiée, sans déclencher le dispositif renforcé complet ces jours-là (`kpi/objectifs.md`) |
| Formule : numérateur | Nombre de fiches BDIFF du 77 dont la Date de première alerte tombe un jour de niveau < [N] (`niveau_j1`, département 77), dans la fenêtre où la Météo des forêts est publiée. Une fois un point commun confirmé (cause, commune ou période), on ne compte que les feux de ce sous-groupe |
| Formule : dénominateur | Pas de dénominateur au sens strict : l'objectif G3 est un effectif, pas une part (`kpi/objectifs.md`). Pour diagnostiquer l'indicateur, on garde en parallèle une part = numérateur (sans le filtre cause/commune/période) / nombre total de fiches BDIFF du 77 tombant dans la même fenêtre |
| Unité | Nombre de feux pour l'indicateur principal (effectif) ; % en indicateur de diagnostic |
| Paramètres | [N], le même seuil que G2 (`kpi/objectifs.md`), pas encore fixé. Testé ici à N = 2 (bas = niveau 1 seul) et comparé à N = 3 (niveau 1 et 2). Fenêtre de publication de la Météo des forêts (juin-septembre 2024 et 2025) |
| Périmètre, période, granularité, fréquence | Seine-et-Marne (77), pas de secteur (décision 003). 2024 et 2025, seules années où la Météo des forêts et la BDIFF se croisent (décision 002) ; 2024 sans variation de niveau (niveau 1 toute l'année), donc en pratique 2025 seul exploitable. Granularité : un feu, c'est-à-dire une fiche BDIFF (décision 006). Recalcul à chaque campagne BDIFF publiée |
| Source et champs | `data/gold/feux_de_foret.parquet` (déjà croisé avec la Météo des forêts par `pipeline/`, champ `niveau_mdf_j1`), vérifié par recoupement avec `data/gold/suivi_journalier_departement.parquet` dans `notebooks/05_etude_g3_indice_bas.ipynb`. Sources d'origine : BDIFF Département = 77 (`docs/sources/fiche-bdiff.md`) et Météo des forêts (`docs/sources/fiche-meteo-des-forets.md`). Jointure : département + jour, même convention que G2 (voir Proxy et biais) |
| Lignes utilisables | 36 / 36 (100 %) fiches BDIFF du 77 tombant dans la fenêtre de l'indice 2024-2025 (6 en 2024, 30 en 2025), confirmé par `data/gold/feux_de_foret.parquet` et recoupé avec `suivi_journalier_departement` : Code INSEE et Date de première alerte toujours remplis. Cause (Nature) vide pour 23 des 36 feux de niveau bas (64 %), et pour 16 des 26 feux de niveau 1 seul (62 %) : le sous-groupe « cause connue » parmi les feux de jours bas reste petit (13 feux sur 36) |
| Proxy et biais | Voir ci-dessous |
| Décision éclairée | Si un point commun net ressort (cause, commune ou période), informe une mesure ciblée hors indice. Contribue aussi à fixer [N] avec G2, puisque cet effectif est exactement le garde-fou que G2 utilise (les feux des jours de niveau < N) |
| Propriétaire | Calcul : Harold. Relecture : [responsable qualité et conformité] |

**Proxy et biais**

| Terme sans champ | Proxy utilisé | Biais | Sens |
|---|---|---|---|
| « Jour concerné par `niveau_j1` » | `date` de publication + 1 jour (même convention que G2) | Déduit, pas confirmé par la documentation Météo-France. Si c'est faux, tous les feux sont décalés d'un jour, ce qui change qui est compté « jour bas » | Sens inconnu |
| « Feu » | Une fiche BDIFF, donc un feu de forêt (décision 006) | Les feux de végétation hors forêt (champs, haies, bords de route) n'y sont pas, alors qu'ils peuvent aussi partir les jours d'indice bas | Sous-estime le phénomène |
| « Point commun » | Cause (`Nature`), commune (`Nom de la commune` / `Code INSEE`), période (mois, jour de semaine) des feux de niveau < N | La cause est inconnue pour la moitié des feux de niveau bas (10/20 en 2025) : le point commun « cause » ne peut être jugé que sur un sous-groupe très réduit | Peut manquer un point commun réel si les causes inconnues diffèrent des causes connues |
| « Indice bas » | `niveau_j1` au département (pas de découpage par secteur, décision 003) | Le niveau peut être bas pour tout le département alors qu'un secteur précis est sec | Sens inconnu |

### Résultats

Sur les deux saisons où l'indice et la BDIFF se croisent (2024-2025, 36 feux dans la fenêtre) :

| | Niveau bas (1-2, n = 36) | Tout le 77 (n = 251) |
|---|---|---|
| Part de Fontainebleau | 41,7 % | 49,0 % |
| Cause inconnue | 63,9 % (23/36) | 52,6 % (132/251) |
| Surface médiane | 7,5 m² | 50,0 m² |

Aucun feu n'est tombé un jour de niveau élevé (3 ou 4) sur ces deux saisons — mais il n'y a eu qu'**un seul jour de niveau 3** sur la période (2025) : ce n'est pas une preuve que l'indice élevé prévient les feux, l'échantillon est trop petit pour trancher (la plupart des jours de niveau élevé, 27 sur 28, sont en 2026, où la BDIFF n'est pas encore publiée).

**Verdict :** la commune (Fontainebleau) et la surface (plus petite) sont les deux points qui ressortent, mais la commune reflète surtout la concentration déjà connue par G1 (49 % des feux du 77 à Fontainebleau), pas un trait propre aux jours bas. La cause reste trop souvent inconnue (23/36) pour conclure sur un profil de cause.

Détail : `notebooks/05_etude_g3_indice_bas.ipynb`.

### Changer un paramètre

On fait passer N de 2 (bas = niveau 1 seul) à 3 (bas = niveau 1 et 2). Sur toute la fenêtre de l'indice 2024-2025 (36 feux) : N = 2 donne 26 feux sur 36, soit **72,2 %** ; N = 3 donne 36 feux sur 36, soit **100 %**.

**Ce qui change :**
- **Le numérateur et la part :** + 10 feux, + 27,8 points, jusqu'à devenir égal au dénominateur.
- **La lisibilité :** avec N = 3, plus aucun feu de la fenêtre n'est hors du groupe « bas » (aucun feu le seul jour de niveau 3 de 2025) : la part ne distingue plus rien, l'indicateur devient trivial.
- **Le lien avec G2 :** G2 utilise exactement ce même effectif comme garde-fou (feux des jours de niveau < N). Si N monte ici, le garde-fou de G2 s'élargit aussi et devient moins sélectif.

**Ce qui ne change pas :** la formule, l'unité, la source et les champs, le grain (un feu), la période, la définition d'un feu (décision 006).

### RACER

| Critère | Jugement |
|---|---|
| Relevant | Oui : répond directement à la remarque de la direction sur des feux combattus les jours où l'indice était au plus bas (`kpi/diagnostic.md`) |
| Accepted | À confirmer par le groupe : l'hypothèse G3 n'est pas encore tranchée, et [N] dépend du résultat de G2 |
| Credible | Fragile pour l'instant : un seul jour de niveau 3 observé en 2025 et aucune autre année croisable, donc toute lecture au-delà de « niveau 1 contre niveau 2 » reste limitée |
| Easy | Oui pour l'effectif global, une seule jointure département + jour ; plus coûteux pour les points communs, la cause étant inconnue pour la moitié des feux de niveau bas |
| Robust | Faible : repose sur une seule saison réellement exploitable (2025, 30 feux) et sur une convention de jointure (`niveau_j1` = J+1) non confirmée par la documentation |

### Détournement, garde-fou, risque résiduel

- **Détournement :** confondre « feux les jours d'indice bas » avec « feux que l'indice n'a pas annoncés » — ce n'est pas la même chose, et ça dépend du N choisi. On pourrait aussi gonfler le « point commun » en choisissant la cause, la commune ou la période après avoir vu les résultats (par exemple ne retenir que Fontainebleau, déjà la commune la plus touchée toutes conditions confondues).
- **Garde-fou :** toujours citer le N utilisé à côté du résultat. Comparer le sous-groupe « jours bas » à l'ensemble des feux du 77 : sur 2024-2025, Fontainebleau fait 49,0 % de tous les feux du 77 contre 41,7 % des feux de niveau bas — pas de différence nette qui aille dans le sens d'une concentration propre aux jours bas, plutôt le reflet de la concentration déjà connue par G1. La surface, elle, diverge nettement (médiane 7,5 m² contre 50,0 m² pour l'ensemble du 77) : une piste à garder, mais sur seulement 36 feux.
- **Risque résiduel :** le très petit nombre de feux à niveau élevé (0 feu, un seul jour de niveau 3 sur 2024-2025) empêche toute comparaison « bas » vs « haut » robuste pour l'instant. Elle redeviendra possible une fois la BDIFF 2026 publiée (27 jours de niveau 3 cette année-là).

### Pre-mortem

Dans un an, l'indicateur a fait prendre une mauvaise décision au SDIS (une mesure ciblée inutile, ou qui manque la vraie cause). Les raisons plausibles, de la plus probable et grave à la moins probable :

| Rang | Raison | Probabilité | Gravité | Garde-fou |
|---|---|---|---|---|
| 1 | Le point commun trouvé (par exemple Fontainebleau) n'est que le reflet de la concentration générale des feux du 77 (G1), pas quelque chose de propre aux jours d'indice bas : la mesure ciblée ferait double emploi avec ce que G1 propose déjà | Haute | Haute | Comparer systématiquement le sous-groupe « jours bas » à l'ensemble de la fenêtre (déjà fait ci-dessus pour la commune) ; ne retenir un point commun que s'il diverge nettement de la répartition générale |
| 2 | La conclusion repose sur deux saisons sans vrai contraste de niveaux (2024-2025, 36 feux, dont 13 seulement à cause connue, et un seul jour de niveau élevé) : avec les 27 jours de niveau 3 de 2026, le même calcul donnerait un point commun différent | Haute | Moyenne | Recalculer dès la campagne BDIFF 2026 publiée (première saison avec un vrai contraste de niveaux) ; ne pas figer la mesure ciblée avant d'avoir une saison où le niveau élevé est réellement observé avec des feux |
| 3 | Le décalage d'un jour (`niveau_j1` = J+1, convention déduite et non confirmée) a classé certains feux dans le mauvais niveau, faussant le partage « bas »/« haut » | Moyenne | Moyenne | Pas de garde-fou pour l'instant : à faire confirmer par Météo-France ou par Aboubacrine avant de publier un résultat définitif |

---
## Fiche G4 — Comparaison avec les autres départements — Iris

Indicateur : **écart de la part des jours d'alerte avec feu, 77 contre autres départements d'Île-de-France**.

### Fiche d'indicateur

| Rubrique | Valeur |
|---|---|
| Question et objectif | Question G4 : à niveau d'indice égal, le 77 a-t-il plus ou moins de feux que les autres départements d'Île-de-France et que le reste de la France ? Objectif : avant le début de la saison 2027, retenir pour le 77 un seuil dont la part des jours d'alerte avec feu est au moins égale à [x %], la valeur des autres départements d'Île-de-France au même niveau, mesurée sur 2024 et 2025 |
| Formule : numérateur | Pour un département : nombre de jours où le niveau prévu est ≥ N **et** où au moins un départ de feu est enregistré dans ce département |
| Formule : dénominateur | Pour le même département : nombre de jours où le niveau prévu est ≥ N, sur la période couverte par l'indice |
| Unité | % de jours ; indicateur suivi : écart taux(77) − taux(autres), en points |
| Paramètres | N, le seuil (2, 3 ou 4 ; valeur retenue : 2, faute de jours de niveau 3). Fixés d'avance : le groupe de comparaison (78, 91, 95 regroupés ; 75, 92, 93, 94 exclus, sans aucune ligne dans la BDIFF), l'échéance (`niveau_j1`, prévision de la veille), le jour du feu (`Date de première alerte`), la définition d'un feu (une fiche BDIFF) |
| Périmètre, période, granularité, fréquence | 77, 78, 91, 95. Saisons de l'indice (juin à septembre) 2024 et 2025. Un département pour un jour. Une fois par saison |
| Source et champs | BDIFF, export CSV du portail, Île-de-France, 2016-2025 : `Département`, `Date de première alerte`. Météo des forêts, archives data.gouv.fr (`mdf_2024.csv`, `mdf_2025.csv`) : `date`, `num_dep`, `niveau_j1`. Jointure : département + jour (`docs/analyse/fusion_bdiff.py`, sorties `jours_dep.csv` et `feux_niveau.csv`) |
| Lignes utilisables | Feux 2024-2025 : 77 : 65 · 78 : 3 · 91 : 3 · 95 : 0. Avec un niveau (juin-septembre) : 77 : 36 · 78 : 2 · 91 : 1 · 95 : 0. Les 29 feux du 77 sans niveau sont hors saison (22 en avril-mai 2025). Jours de niveau ≥ 2 dans le 77 : 22 en 2025, 0 en 2024 (fiche G2) ; dans le 78, le 91 et le 95 : [à mesurer dans `jours_dep.csv`] |
| Proxy et biais | Voir ci-dessous |
| Décision éclairée | Écart positif : l'indice annonce au moins aussi bien les feux dans le 77 qu'ailleurs, le seuil peut être aligné sur celui des voisins. Écart négatif : l'indice déclenche plus pour rien dans le 77, un seuil propre au 77 se justifie. Sous le seuil plancher : pas de comparaison, le seuil du 77 se fixe avec G2 seul |
| Propriétaire | Calcul : Iris. Relecture : [responsable qualité et conformité] |

**Proxy et biais**

| Terme sans champ | Proxy utilisé | Biais | Sens |
|---|---|---|---|
| « Jour avec départ de feu » | Au moins une fiche BDIFF ce jour-là dans le département | Les feux non saisis manquent : le 78 et le 95 sont presque vides alors qu'ils sont boisés (rapport de qualité, règle R3) | Sous-estime le taux des autres départements, donc [x %] est trop bas et l'objectif trop facile à atteindre |
| « Départ de feu » | Feu de forêt enregistré dans la BDIFF | Les autres feux de végétation (cultures, friches) n'y sont pas | Sous-estime tous les taux |
| « Niveau comparable entre départements » | Même valeur de `niveau_j1` | Le niveau tient compte de la forêt de chaque département (présentation de Météo-France, citée dans la matrice) : un même niveau ne désigne pas le même danger partout | Sens inconnu |
| « Jours couverts » | Juin à septembre seulement | 29 feux du 77 sur 65 (45 %) en 2024-2025 n'ont aucun niveau | Le taux ne décrit que l'été |

### Résultats

Feux joints à un niveau, 2024-2025 :

| Département | Niveau 1 | Niveau 2 | Niveau 3 ou 4 | Total |
|---|---|---|---|---|
| 77 | 26 | 10 | 0 | 36 |
| 78 | 1 | 1 | 0 | 2 |
| 91 | 0 | 1 | 0 | 1 |
| 95 | 0 | 0 | 0 | 0 |

- **77, N = 2 :** 6 jours avec feu sur 22 jours de niveau ≥ 2 en 2025, soit **27 %** (2024 : aucun jour de niveau ≥ 2).
- **Autres départements, N = 2 :** 2 jours avec feu sur [à mesurer] jours de niveau ≥ 2.

**Verdict :** l'hypothèse G4 **ne peut pas être tranchée**. Les autres départements d'Île-de-France ne comptent que 3 feux avec un niveau en deux saisons, bien sous le seuil plancher : leur taux n'est pas interprétable. **Proposition au groupe :** remplacer le groupe de comparaison par la France entière (export national d'Aboubacrine), ou passer G4 en indicateur de contexte.

**Constat associé :** 72 % des feux d'été du 77 (26 sur 36) sont partis un jour de niveau 1, et aucun un jour de niveau 3 ou 4.

### Changer un paramètre

On fait passer N de 2 à 3.

**Ce qui change :**
- **Le dénominateur :** dans le 77, de 22 jours à 1 seul jour (2025), et toujours aucun en 2024.
- **Le taux :** il devient 0 % (aucun feu ce jour-là), une valeur qui ne veut rien dire avec un seul jour.
- **La comparaison :** aucun feu des autres départements n'est parti un jour de niveau 3 : leur numérateur vaut 0, la comparaison disparaît.
- **La décision :** avec N = 3, G4 ne peut plus rien éclairer ; avec N = 2, il peut au moins décrire le 77.

**Ce qui ne change pas :** la formule, l'unité, les sources et les champs, le grain, le groupe de comparaison, les proxys.

### RACER

Grille du cours : `Elements_cours/3. Mesurer un indicateur.pdf`, slide 13.

| Critère | Note | Pourquoi | Action pour passer à Oui |
|---|---|---|---|
| Pertinent | Oui | Il répond à la demande de la direction de savoir « comment l'indice se comporte dans notre département et dans les autres départements de la région » | — |
| Accepté | Non | Les collecteurs de la BDIFF dans le 78, le 91 et le 95 (SDIS, DDT et DRAAF, qui saisissent les feux) n'y ont enregistré que 3 feux en 2024-2025, aucun dans le 95 : une comparaison avec le 77 serait rejetée par le SDIS comme par ses voisins. La définition d'un feu (une fiche BDIFF) et le groupe de comparaison ne sont pas validés non plus | Faire confirmer par ces collecteurs que leurs saisies 2024-2025 sont complètes, puis faire valider par le SDIS 77 le groupe de comparaison : les voisins si leurs saisies sont complètes, sinon la France entière |
| Crédible | Non | Avec 3 feux chez les voisins, deux personnes peuvent tirer des conclusions opposées du même chiffre | Ne lire la comparaison qu'au-dessus du seuil plancher ([10] feux et [20] jours d'alerte par département), quitte à passer à la France entière |
| Easy à monitorer | Partiel | Le calcul sur l'Île-de-France est simple : deux sources publiques et une jointure département × jour déjà écrite. Mais les deux solutions de repli coûtent cher. L'export national BDIFF est à télécharger depuis le portail, à repasser au contrôle qualité (règles R1 à R3) et à joindre ; la Météo des forêts couvre déjà toute la France. La réconciliation avec la source Interventions SIS se fait à la main, département par département, une fois par an, avec un an et demi de retard et en ne donnant que des « feux de végétation ». Enfin, la BDIFF publie avec un an de retard : 2027 ne peut pas être suivi en saison | Choisir une seule solution de repli et l'automatiser : ajouter l'export national BDIFF à la couche bronze et à la jointure, plutôt qu'une réconciliation manuelle |
| Robuste | Non | Il dépend du choix de N (de 2 à 3, le dénominateur du 77 tombe de 22 jours à 1) et de la sous-saisie des feux chez les voisins. Chiffres reproductibles avec `docs/analyse/fusion_bdiff.py` | Mettre en place les garde-fous ci-dessous (seuil plancher de volume, part des feux partis hors alerte, réconciliation avec la source Interventions SIS) et fixer N avant de voir les résultats |

### Détournement, garde-fou, risque résiduel

- **Détournement :** celui qui fixe le seuil choisit un N très haut dans le 77. Il ne reste que quelques jours de danger extrême, souvent accompagnés d'un feu : le taux du 77 monte et dépasse celui des voisins, alors que la plupart des feux partent hors alerte (aujourd'hui, 72 % partent au niveau 1).
- **Garde-fou :** la **part des feux du 77 partis un jour de niveau < N** (feux partis hors alerte / feux pendant la saison de l'indice). Il compte des feux, pas des jours : il monte quand on relève N. On affiche aussi le **volume** à côté du taux (nombre de feux et de jours d'alerte par département), avec un **seuil plancher** : sous [10] feux ou [20] jours d'alerte dans un département, son taux n'est pas lu.
- **Risque résiduel :** un département sans feu enregistré n'est pas forcément un département sans feu : la BDIFF peut ne pas avoir été remplie. Aucun garde-fou ne distingue une absence de feu d'une absence de saisie.

### Pre-mortem

Dans un an, l'indicateur a fait prendre une mauvaise décision au SDIS. Les raisons plausibles, de la plus probable et grave à la moins probable :

| Rang | Raison | Probabilité | Gravité | Garde-fou |
|---|---|---|---|---|
| 1 | La valeur des voisins reposait sur une poignée de feux (3 en deux saisons) : [x %] n'était que du hasard, et le seuil du 77 a été calé dessus | Haute | Haute | Seuil plancher de volume : sous [10] feux ou [20] jours d'alerte par département, pas de comparaison ; recours à la France entière |
| 2 | Les feux des voisins étaient sous-saisis dans la BDIFF : [x %] était trop bas, et le seuil du 77 a été jugé bon à tort | Haute | Moyenne | Réconciliation des totaux : feux BDIFF par département et par an comparés aux « feux de végétation » de la source Interventions SIS ; un écart de plus de [50 %] exclut le département |
| 3 | Un même niveau ne désignait pas le même danger dans le 77 et chez les voisins : on a copié un seuil inadapté | Moyenne | Moyenne | Pas de garde-fou pour l'instant : à confirmer dans la documentation de Météo-France |

Situation de référence : [x %] à mesurer, mais non interprétable sur l'Île-de-France en l'état (voir verdict).

---

## Fiche G5 — Indices météo détaillés (Copernicus) — Daryl

Indicateur : **part des jours d'alerte Copernicus avec feu**.

### Fiche d'indicateur

| Rubrique | Valeur |
|---|---|
| Question et objectif | Question G5 : quelles conditions météo (FWI, DC, DMC, FFMC) ont été associées aux départs de feu et aux incendies les plus importants dans le 77 ? Objectif (`kpi/objectifs.md`) : trouver, avant le 11 décembre 2026, au moins un indice détaillé qui sépare les jours avec feu des jours sans feu dans le 77 avec au moins [x points] de précision en plus que le niveau 1-4 de la Météo des forêts (`27,3 %` pour `N >= 2` sur `2024-2025`) à nombre de jours d'alerte égal (`K = 22`). *(Action hors commande initiale du SDIS.)* |
| Formule : numérateur | Nombre de jours d'alerte Copernicus dans le 77 (`I_max >= S`, avec `I_max = max` quotidien des `6` points de grille dans le 77) ayant enregistré au moins 1 départ de feu BDIFF (`Date de première alerte`, un départ de feu = une fiche BDIFF, décision 006), sur la période étudiée |
| Formule : dénominateur | Nombre total de jours d'alerte Copernicus dans le 77 (`I_max >= S`) sur la même période, calibré à budget d'alerte égal à la Météo des forêts (`K = 22` jours pour `N >= 2` sur `2024-2025`, comparé aux seuils fixes EFFIS) |
| Unité | % de jours avec feu parmi les jours d'alerte (comparé en points de pourcentage aux `6 / 22 = 27,3 %` de la Météo des forêts sur `2024-2025`) |
| Paramètres | Indice `I` parmi `{FFMC (ffmcode), DMC (dufmcode), FWI (fwinx), DC (drtcode)}` (`FFMC` et `FWI` testés en principal). Règle d'agrégation des `6` points du 77 : `max` quotidien retenu (évite de diluer un pic sur Fontainebleau sous le nord du département) ; `mean` testée en sensibilité. Seuil `S` calibré au Top-22 sur la fenêtre MdF `2024-2025` (`ffmcode_max >= 90,55`, `fwinx_max >= 24,64`), et comparé sur l'année complète (`731` j) ainsi qu'au seuil EFFIS élevé (`fwinx_max >= 21,3`) |
| Périmètre, période, granularité, fréquence | Seine-et-Marne (77), sans secteur (décision 003). Période croisable avec BDIFF et Météo des forêts : `2024-2025` (`731` jours calendaires, dont `240` jours dans la fenêtre MdF `04/06-01/10`) ; Copernicus `2026` disponible jusqu'au `31/08/2026` (`243` j, sans BDIFF 2026 ; mises à jour EWDS suspendues depuis le `16/11/2026`). Granularité : un jour × le département 77. Fréquence : annuelle, après diffusion BDIFF (N-1) |
| Source et champs | Copernicus EWDS (`cems-fire-historical-v1`, GRIB N320 convertis en CSV dans `data/bronze/copernicus/copernicus_2024..2026_77.csv`) : `time` (horodatage `00:00 UTC` dans le GRIB, midi solaire local selon GEFF), `latitude`, `longitude`, `ffmcode` (FFMC), `dufmcode` (DMC), `fwinx` (FWI), `drtcode` (DC) ; jointure spatiale sur les `507` communes du 77 (`6` points retenus sur `23` en IDF : Étrépilly, Neufmoutiers-en-Brie, Choisy-en-Brie, Féricy, Paroy, Chaintreaux). BDIFF (`data/bronze/bdiff/incendies_idf_2024_2025.csv`, confirmé sur `Incendies.csv` 2016-2025) : `Département`, `Date de première alerte`, `Numéro`, `Nom de la commune`, `Surface parcourue (m2)`. Référence G2 (`data/bronze/meteo_des_forets/mdf_2024.csv`, `mdf_2025.csv`) : `date` (+ 1 j), `num_dep`, `niveau_j1` |
| Lignes utilisables | Copernicus 77 : `2 196 / 2 196` lignes en 2024 (`366 j × 6 pts`), `2 190 / 2 190` en 2025 (`365 j × 6 pts`), `1 458 / 1 458` en 2026 (`01/01-31/08/2026`, `243 j × 6 pts`, sans `fdimrk`/`buinfdr`), `0` NaN sur les 4 indices. BDIFF 77 (`2024-2025`) : `65 / 65` feux (`56` jours de feu, `39 957 m²`), `0` NaN sur date, commune et surface ; dont `36` feux (`30` jours de feu, `8 842 m²`) sur les `240` jours MdF (`04/06-01/10`) et `29` feux hors fenêtre (`31 115 m²`, dont `21` feux / `31 097 m²` avant le `03/06/2025`) |
| Proxy et biais | Voir ci-dessous |
| Décision éclairée | Si un indice Copernicus dépasse nettement la Météo des forêts à budget égal et reste stable hors échantillon, il éclaire le choix d'un sous-indice déclencheur (ex. sécheresse de surface `FFMC` vs danger global `FWI`, et extension au printemps) ; sinon, conserver l'indice Météo des forêts et ne pas calibrer un seuil opérationnel sur un gain fragile |
| Propriétaire | Calcul : Daryl. Relecture : [responsable qualité et conformité] |

**Proxy et biais**

| Terme sans champ | Proxy utilisé | Biais | Sens |
|---|---|---|---|
| « Risque météo sur le 77 » | `max` quotidien des 6 points de grille dans le 77 | Maille large N320 (`~0,28°` de latitude, 6 points seulement, aucun sur le centre exact de Fontainebleau) ; le `max` passe tout le 77 en alerte dès qu'un point au sud monte | Surestime le risque au nord quand seul le sud chauffe, mais évite de rater un pic local au sud |
| « Feu important » | `Surface parcourue (m2)` (BDIFF) | `194 / 251` surfaces de la BDIFF sont estimées (`77 %`, fiche G1), pas mesurées au GPS ; la surface dépend aussi du délai d'intervention | Ordre de grandeur seulement |
| « Jour avec feu » | `Date de première alerte` d'une fiche BDIFF type `F` (décision 006) | Exclut les feux de végétation hors forêt (champs, haies, broussailles), et les départs accidentels ou humains surviennent même par indice bas | Sous-estime le nombre total de départs combustibles |
| « Comparaison à Météo des forêts » | Top-K (`K = 22` jours sur `240` j) comparé à `niveau_j1 >= 2` (`date + 1 j`) | Compare une réanalyse météo a posteriori (ERA5/GEFF) à une prévision publiée la veille (`niveau_j1`), sur deux saisons seulement dont `2024` presque sans alerte | Peut avantager artificiellement Copernicus face à la prévision J+1 |

### Changer un paramètre

On compare les choix d'indice, d'agrégation spatiale et de fenêtre sur `2024-2025` (référence Météo des forêts `N >= 2` sur `240` j d'été : `6` jours avec feu sur `22`, soit **`27,3 %`** de précision et **`5,9 %`** de la surface captée) :

- **Changer d'indice à budget égal (`K = 22` j, `max` des 6 points, fenêtre MdF `240` j) :**
  - `FFMC` (`ffmcode_max >= 90,55`) : **`9 / 22 = 40,9 %`** (`+13,6` pts vs MdF), `13 / 36` feux, `14,1 %` de la surface d'été captée.
  - `DMC` (`dufmcode_max >= 57,50`) : `7 / 22 = 31,8 %` (`+4,5` pts), `11 / 36` feux, `6,0 %` de la surface.
  - `FWI` (`fwinx_max >= 24,64`) : `7 / 22 = 31,8 %` (`+4,5` pts), `11 / 36` feux, **`33,1 %`** de la surface d'été captée.
  - `DC` (`drtcode_max >= 516,50`) : `3 / 22 = 13,6 %` (`-13,6` pts), `4 / 36` feux, `10,2 %` de la surface (l'inertie de la sécheresse profonde décale les alertes vers la fin d'été).
- **Passer du `max` à la `moyenne` (`mean`) et passer à l'année complète (`731` j) :**
  - Au seuil EFFIS élevé (`FWI >= 21,3` sur `731` j), `fwinx_max` donne `13 / 39 = 33,3 %` et capte **`83,2 %` de la surface totale (`39 957 m²`)**, contre `6 / 22 = 27,3 %` et **`7,1 %`** pour `fwinx_mean` : la moyenne rate le plus gros feu (`30 000 m²` le `16/05/2025` à Fontainebleau, où Féricy vaut `22,20` mais le nord ramène la moyenne à `20,62`).
  - À budget `K = 22` sur `731` j, `ffmcode_max >= 90,76` donne `8 / 22 = 36,4 %` (`+9,1` pts vs MdF) mais ne capte que `3,1 %` de la surface (`96,9 %` manquée hors alerte, dont le `16/05/2025`).

**Ce qui change :**
- **La précision et le classement des indices :** `FFMC` (combustibles fins de surface) maximise la précision sur les départs estivaux, tandis que `FWI` (`>= 21,3`, `max`) capte beaucoup mieux les grosses surfaces, surtout au printemps.
- **La surface manquée hors alerte :** basculer sur la `moyenne` ou plafonner à `22` jours sur toute l'année laisse passer l'essentiel des surfaces brûlées.

**Ce qui ne change pas :** la formule (taux de jours d'alerte avec feu), l'unité (`%`), la granularité (jour × 77), la définition d'un feu BDIFF (décision 006), les sources et la liste des `6` points de grille dans le 77.

### RACER

| Critère | Jugement |
|---|---|
| Relevant | Oui pour éclairer les limites de la Météo des forêts (printemps non couvert et rôle des composantes `FFMC`/`FWI`), bien que G5 soit hors de la commande initiale du SDIS (`kpi/diagnostic.md`). |
| Accepted | À confirmer avec le SDIS et le groupe, car l'agrégation `max` déclenche tout le 77 sur un pic local au sud et les seuils Copernicus ne sont pas utilisés aujourd'hui en caserne. |
| Credible | Fragile en l'état : les gains mesurés reposent sur `2025` seul (`2024` n'a que `2` jours `ffmcode_max >= 90,55` sans feu), sans validation hors échantillon ni stricte équivalence entre réanalyse ERA5 et prévision J+1. |
| Easy | Moyen : rapide une fois les GRIB découpés en CSV sur le 77, mais l'extraction initiale depuis Copernicus EWDS (`~1,28 Go/an`) exige `cfgrib`/`eccodes` et les mises à jour sont suspendues depuis le `16/11/2026`. |
| Robust | Faible : choisir l'indice et le seuil `S` après avoir observé les `65` feux de `2024-2025` expose fortement au surapprentissage sur une seule saison. |

### Détournement, garde-fou, risque résiduel

- **Détournement :** choisir l'indice, la règle d'agrégation ou le seuil `S` *a posteriori* pour afficher une précision élevée, ou monter `S` sur les tout derniers extrêmes (à `K = 1` jour avec `fwinx_max >= 43,93`, on affiche **`100 %`** sur `1` seul jour de feu de `201 m²` en ratant **`99,5 %`** de la surface brûlée). Même biais en mettant en avant la seule précision sur les départs estivaux de `FFMC` sans montrer qu'au budget `K = 22` sur l'année complète (`731` j), `ffmcode_max >= 90,76` rate **`96,9 %` de la surface brûlée** (dont le feu de `30 000 m²` du `16/05/2025`).
- **Garde-fou :** un contrepoids orthogonal mesurant la gravité manquée et non la fréquence des alertes : la **part de la surface parcourue (`Surface parcourue (m2)`) survenue hors jours d'alerte** (`85,9 %` sur les `240` j d'été et `96,9 %` sur `731` j pour `FFMC` Top-22, contre `66,9 %` sur l'été pour `FWI` Top-22 et **`16,8 %`** sur `731` j pour `fwinx_max >= 21,3`). Combiné à un budget minimum de jours d'alerte comparé à G2 (`K >= 20` j sur la période) et à l'obligation de confirmer tout seuil sur au moins deux saisons sèches distinctes.
- **Risque résiduel :** l'indicateur compare une réanalyse météo historique à maille large (`0,28°`) aux seuls feux de forêt saisis dans la BDIFF (type `F`, décision 006), et non une prévision opérationnelle J+1 sur tous les feux de végétation ; les départs purement accidentels par temps frais restent impossibles à anticiper par un indice météo (`2024-07-12`, `2 000 m²` avec `fwinx_max = 1,65`).

### Pre-mortem

Dans un an, l'indicateur a conduit à une mauvaise recommandation (adoption d'un seuil Copernicus peu fiable ou maintien d'une vigilance aveugle hors été). Les trois raisons plausibles, classées :

| Rang | Raison | Probabilité | Gravité | Garde-fou |
|---|---|---|---|---|
| 1 | Le gain de `FFMC` (`40,9 %` vs `27,3 %` pour Météo des forêts sur `2024-2025`) vient d'un surapprentissage sur la seule saison `2025` (`2024` n'a que `2` jours `ffmcode_max >= 90,55` sans feu) : sur `2026-2027`, l'écart disparaît | Haute | Haute | Recalculer l'écart sur `2026` dès publication de la BDIFF `2026` (`89` j MdF `>= 2` et `79` j `fwinx_max >= 21,3` déjà observés du `01/01` au `31/08/2026`) ; ne figer aucun seuil avant confirmation sur au moins deux saisons actives |
| 2 | On retient `FFMC` pour sa précision sur les départs estivaux et on laisse passer les grands feux printaniers pilotés par le vent et l'ensemble `FWI`, comme le `16/05/2025` à Fontainebleau (`30 000 m²`, soit `75,1 %` de la surface `2024-2025`) | Moyenne | Haute | Contrepoids obligatoire affiché à côté de la précision : part de la surface parcourue hors jours d'alerte (`96,9 %` pour `FFMC` Top-22 sur l'année vs `16,8 %` pour `fwinx_max >= 21,3`) ; si ce taux dépasse `50 %`, le seuil seul est rejeté |
| 3 | La réanalyse ERA5 (`cems-fire-historical-v1`) surestime la performance par rapport à une prévision J+1 réelle, et le service EWDS est suspendu depuis le `16/11/2026`, bloquant l'automatisation | Moyenne | Moyenne | Pas de garde-fou automatique dans les données actuelles : avant tout déploiement, tester sur prévisions archivées J+1 et vérifier la reprise du flux EWDS |

Situation de référence : sur `2024-2025` (fenêtre Météo des forêts `240` j), Météo des forêts (`N >= 2`, `22` j) obtient **`27,3 %`** de jours d'alerte avec feu (`94,1 %` de la surface manquée), contre **`40,9 %`** (`+13,6` pts, `85,9 %` de surface manquée) pour `ffmcode_max >= 90,55` et **`31,8 %`** (`+4,5` pts, `66,9 %` de surface manquée) pour `fwinx_max >= 24,64` ; sur l'année complète (`731` j), `fwinx_max >= 21,3` (`39` j) atteint `33,3 %` avec `16,8 %` de surface manquée.

---

## Jeu d'indicateurs v0 (groupe)

| Rôle | Indicateur | Objectif | Raison |
|---|---|---|---|
| KPI principal | | | |
| KPI secondaire | | | |
| Garde-fou | | | |
| Contexte | | | |
| Écarté | | | |
