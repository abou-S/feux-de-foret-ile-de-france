# Inventaire des sources

| Source | Explorée par | Pertinente pour nos questions ? | Ce que nous avons découvert |
|---|---|---|---|
| Copernicus CEMS — Fire danger indices historical data | Daryl William Fabo | Oui, partiellement (Q2, Q3, Q4) | Données météorologiques mondiales quotidiennes depuis 1940, accessibles par API aux formats NetCDF et GRIB2. Contient plusieurs indices de danger : Fire weather index, Fire danger index, Drought code, Duff moisture code, Fine fuel moisture code, Build-up index et Spread component. Ne contient pas les incendies réellement observés, les surfaces brûlées ou les moyens mobilisés. Dernière mise à jour indiquée : 16/11/2026. |
| BDIFF (Base de Données sur les Incendies de Forêts en France, ministère de l'Agriculture, développée par l'IGN) | Aboubacrine | Oui : Q1, Q2 et Q4, en partie Q3 | Un feu de forêt par ligne, avec la commune (code INSEE), la date et l'heure d'alerte, la surface et parfois la cause. Export CSV depuis le portail, campagne 2025 testée : 2 541 feux en France, dont 55 dans le 77, d'avril à novembre. Pas de coordonnées ni de massif. Pour le 75, 92, 93 et 94, le portail affiche « nombre d'incendies inconnu » en 2025. Diffusion jusqu'à l'année précédente : 2026 ne sera pas disponible avant 2027. Licence Ouverte v2.0 d'après data.gouv.fr |
| Interventions réalisées par les services d'incendie et de secours (ministère de l'Intérieur) | Aboubacrine | Écartée : les totaux d'interventions ne renseignent pas les coûts de Q4 | Un fichier CSV par an, 2008 à 2024. Une ligne par département et par an, donc aucune date ni commune. « Feux de végétations » : 225 pour le 77 en 2024, mais ce n'est pas la même chose qu'un feu de forêt. La BSPP regroupe 75, 92, 93 et 94 sur une seule ligne. Les milliers sont écrits avec un « ? » (1?189) et le fichier est en Latin-1 |
| Archives de la Météo des forêts (Météo-France) | Aboubacrine | Oui : Q3, pour comparer le déclenchement selon les bulletins à la règle FWI | Niveau de 1 à 4 par jour et par département, 96 départements. Seulement 3 saisons (2024, 2025, 2026). Le 77 est au niveau 1 les 120 jours de 2024, et 62 jours au niveau 2 et 27 au niveau 3 en 2026. Le format change d'une année à l'autre (séparateur, nom de colonne) |

## Quelles questions de nos analyses n'ont encore aucune source ?

- Q1 : la BDIFF renseigne les surfaces brûlées des feux observés jusqu'en 2025. Le bilan 2026 manque ; une partie des surfaces est estimée.
- Q4 : aucune donnée sur les effectifs mobilisés, les moyens matériels et les coûts d'intervention.

## Quelle source nous a surpris, et pourquoi ?

- Copernicus CEMS : sa couverture mondiale depuis 1940 et la diversité de ses indices permettent d'étudier plusieurs facteurs de danger d'incendie, mais pas les incendies réellement survenus.

## Quelle source semble utile mais inexploitable dans le temps du projet ?

- Les statistiques d'interventions éclairent le contexte, mais leur agrégation annuelle par département ne permet pas de relier un feu, un jour de renfort et un coût.
