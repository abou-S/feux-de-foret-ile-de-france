# Tableau de bord Power BI

Le tableau de bord est au format projet Power BI : `SDIS77_Gravite.pbip`. Le modèle (tables, relations, mesures DAX) est dans `SDIS77_Gravite.SemanticModel/`, le rapport (pages et visuels) dans `SDIS77_Gravite.Report/`. Les recommandations sont détaillées dans [la note SMART et ROI](../kpi/05_objectifs_smart_et_roi.md). Les [objectifs A, B et C](../kpi/objectifs.md#3-les-objectifs-smart) font référence pour le projet. La page 6 présente les anciennes mesures O1 à O3 et sert d'historique.

## Ouvrir le tableau de bord

1. Double-cliquer sur `SDIS77_Gravite.pbip` (Power BI Desktop).
2. Accueil > Transformer les données > **Modifier les paramètres** :
   - `DossierGold` = chemin de `data\gold\csv\` sur votre ordinateur ;
   - `DossierModeles` = chemin de `dashboard\modeles\`.

   Les deux chemins se terminent par une barre oblique inverse (`\`).
3. **Actualiser**, puis comparer avec les valeurs de contrôle ci-dessous.

Pas besoin de Python : les CSV de `data/gold/csv/` sont déjà dans le dépôt. Si les fichiers bronze changent, les refaire avec `python -m pipeline`.

## Les fichiers

| Fichier | Rôle |
|---|---|
| `SDIS77_Gravite.pbip` | Le tableau de bord à ouvrir |
| `SDIS77_Gravite.SemanticModel/` | Le modèle : tables, relations, colonnes calculées et mesures |
| `SDIS77_Gravite.Report/` | Le rapport : les pages et leurs visuels |
| `modeles/suivi_dispositif_2027.csv` | Modèle vide du relevé quotidien 2027 (mise en œuvre des recommandations) |

Les cartes de mise en œuvre de la page des objectifs restent vides jusqu'à ce que le SDIS remplisse `suivi_dispositif_2027.csv` : une ligne par jour, avec la date, le FWI prévu la veille, le renfort en place (0/1), le palier extrême en place (0/1) et le coût de la journée.

## Valeurs de contrôle

Avec le filtre « 77 » (appliqué à toutes les pages) et sans autre filtre, le tableau de bord doit afficher exactement ces valeurs. Elles sont recalculées par `python docs/analyse/gravite_et_roi.py`. Une valeur différente signale une erreur de chargement (souvent la virgule décimale) ou de relation.

| Mesure | Valeur attendue |
|---|---|
| `[Nb feux]` | 251 |
| `[Surface (ha)]` | 65,0 |
| `[Part de la surface des 10 % plus grands feux]` | 73 % |
| `[Part de la surface des feux graves]` | 98 % |
| `[Répartition des feux graves]`, après-midi | 75 % |
| `[Part de feux graves]` : matin / après-midi / soir | 21 % / 46 % / 8 % |
| `[Jours par an au seuil]` à 11,2 / 21,3 / 38 | 83 / 36 / 4,5 |
| `[Part de la surface couverte au seuil]` à 11,2 / 21,3 / 38 | 95 % / 67 % / 36 % |
| `[Part de la surface des après-midi de renfort]` | 59 % |
| `[Heures à risque par an]` | 180 |
| `[Jours de vigilance par an]` / `[Jours de renfort par an]` / `[Jours extrêmes par an]` | 43 / 45 / 11 (43,4 / 44,6 / 10,8) |
| `[Jours de renfort]` de 2022 à 2026 (2026 au 31 août) | 63, 42, 2, 37, 79 |
| `[Jours extrêmes]` de 2022 à 2026 (2026 au 31 août) | 15, 1, 0, 2, 36 |
| `[Perte feux ordinaires par an]` | 130 089 € |
| `[Perte catastrophe par an]` | 1 666 667 € |
| `[R1 Coût]` / `[R1 Pertes évitées]` / `[R1 Gain pour 1 €]` | 80 280 € / 210 158 € / 2,6 |
| `[R2 Coût]` / `[R2 Pertes évitées]` / `[R2 Gain pour 1 €]` | 54 000 € / 333 333 € / 6,2 |
| `[R1+R2 Gain pour 1 €]` | 4,0 |
| `[R3 Coût évité]` / `[R3 Pertes non évitées]` / `[R3 Économie nette]` | 130 200 € / 18 245 € / 111 955 € |
| `[R3 Gain pour 1 € si on renforçait]` | 0,14 |
| `[Coût du dispositif dans l'année]`, 2026 au 31 août | 322 200 € |
| `[O1 Départ 2022-2025]` | 787 m² |
| `[Plus gros feu (ha)]` | 5,0 |

## Si une valeur ne correspond pas

| Symptôme | Cause | Correction |
|---|---|---|
| FWI de 213 au lieu de 21,3 | Virgule décimale lue à l'anglaise | Vérifier `"fr-FR"` dans `Table.TransformColumnTypes` |
| Jours par an 8 fois trop grands | Filtre « 77 » retiré | Remettre `departements[code_departement]` = `77` dans les filtres de toutes les pages |
| Actualisation en erreur, fichier introuvable | Chemins des paramètres non adaptés | Étape 2 de « Ouvrir le tableau de bord » |
| Surface 2026 vide | La BDIFF 2026 n'est pas publiée | Normal. Les jours 2026 sont connus jusqu'au 31/08/2026 |

La première version du tableau de bord (`tableau_de_bord_sdis77.pbix`) n'est plus utilisée ; elle reste dans l'historique git (commit `087c9a1`).
