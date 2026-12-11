# Feux de forêt en Île-de-France : aide à la décision pour le SDIS 77

Projet HETIC, UE01. Client : le Service départemental d'incendie et de secours de Seine-et-Marne (SDIS 77), qui prépare la saison des feux 2027.

## La commande

La direction du SDIS 77 veut savoir deux choses :
1. **où concentrer ses moyens** pendant la saison des feux ;
2. **à partir de quel niveau de la Météo des forêts déclencher le dispositif renforcé**.

Le feu de juillet 2026 (≈ 1 960 ha en 3 jours, contre 65 ha sur 2016-2025) a recentré l'analyse sur la **gravité** des feux plutôt que sur leur nombre (décision 010). Quatre questions analytiques :

| N° | Question |
|---|---|
| Q1 | Quelle part de la surface brûlée est due aux feux les plus grands ? |
| Q2 | Qu'est-ce qui distingue les feux de 1 000 m² ou plus des autres : l'heure d'alerte, la commune, la cause ou le mois ? |
| Q3 | Pour chaque seuil du FWI, combien de jours de renfort faudrait-il par an, et quelle part de la surface brûlée ces jours couvrent-ils ? |
| Q4 | Pour chaque palier de renfort, les pertes évitées dépassent-elles le coût ? |

**Notre réponse :** renforcer près du massif de Fontainebleau, de 12 h à 19 h, quand le FWI prévu atteint 21,3, avec un palier « extrême » à 38. Dans le scénario central, le modèle estime environ 4 € de pertes évitées pour 1 € investi ([hypothèses du ROI](kpi/05_objectifs_smart_et_roi.md#5-les-recommandations-et-leur-roi)).

La première version (questions G1 à G5) n'est plus utilisée ; elle reste consultable dans l'historique git (commit `087c9a1`).
Le détail, avec les questions atomiques et la matrice de priorisation, est dans [docs/sources/matrice.md](docs/sources/matrice.md) ; les objectifs SMART dans [kpi/objectifs.md](kpi/objectifs.md).

## Les sources

| Source | Ce qu'elle donne | Période |
|---|---|---|
| BDIFF (base de données sur les incendies de forêt en France) | un feu de forêt : jour, commune, surface, cause | 2016-2025 |
| Météo des forêts (Météo-France) | un niveau de danger de 1 à 4, par département et par jour | étés 2024-2026 |
| Copernicus (indices de danger feux) | le FWI et ses composantes, par jour, par département et par point de grille | 2022–2025 en années complètes, puis du 01/01 au 31/08/2026 |

Une fiche par source dans [docs/sources/](docs/sources/), et la provenance des fichiers dans [data/bronze/SOURCES.md](data/bronze/SOURCES.md).

## Organisation du dépôt

```
├── data/
│   ├── bronze/        les fichiers bruts, jamais modifiés
│   ├── silver/        une table propre par source (local, recalculé)
│   └── gold/          les 7 tables finales : entrepôt DuckDB, Parquet et CSV pour Power BI
├── pipeline/          le code qui passe de bronze à gold, avec les contrôles de qualité
├── tests/             les tests du pipeline
├── dashboard/         le tableau de bord Power BI (format projet .pbip) et son mode d'emploi
├── kpi/               diagnostic, objectifs SMART et fiches indicateurs
└── docs/
    ├── sources/       fiches sources, matrice questions × sources, données manquantes
    ├── qualite/       qualité des données (ISO/IEC 25012) et données personnelles
    ├── glossaire.md
    ├── journal-des-decisions.md
    └── modele-cible.md
```

## Lancer le projet

Il faut Python 3.

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows : .venv\Scripts\activate
pip install -r requirements.txt
python -m pipeline               # reconstruit silver et gold
pytest                           # lance les tests
```

Le pipeline s'arrête si une règle de qualité bloquante échoue. Le résultat de chaque contrôle est dans `data/rapport_qualite.md`.

Pour le tableau de bord, pas besoin de Python : les CSV de `data/gold/csv/` sont déjà dans le dépôt, au format du Power BI français. Ouvrir `dashboard/SDIS77_Gravite.pbip`, puis adapter les chemins des paramètres `DossierGold` et `DossierModeles` (voir [dashboard/README.md](dashboard/README.md)).

## Les documents à lire en premier

| Pour comprendre… | Lire |
|---|---|
| les mots du projet | [docs/glossaire.md](docs/glossaire.md) |
| nos choix et pourquoi | [docs/journal-des-decisions.md](docs/journal-des-decisions.md) |
| les objectifs SMART et le ROI | [kpi/objectifs.md](kpi/objectifs.md) et [kpi/05_objectifs_smart_et_roi.md](kpi/05_objectifs_smart_et_roi.md) |
| comment ouvrir et vérifier le tableau de bord | [dashboard/README.md](dashboard/README.md) |
| le modèle de données | [docs/modele-cible.md](docs/modele-cible.md) et [data/gold/README.md](data/gold/README.md) |
| le fonctionnement du pipeline | [pipeline/README.md](pipeline/README.md) et [pipeline/CONCEPTION.md](pipeline/CONCEPTION.md) |
| ce qui nous manque | [docs/sources/donnees-manquantes.md](docs/sources/donnees-manquantes.md) |
| la qualité des données | [docs/qualite/qualite-iso25012.md](docs/qualite/qualite-iso25012.md) |

## Les limites à garder en tête

- Les dates communes à la BDIFF et au FWI couvrent **2022–2025**. Les croisements avec la Météo des forêts sont limités aux dates où un bulletin est disponible en **2024–2025**. La BDIFF 2026 n'est pas encore publiée.
- Le **ROI** repose sur des hypothèses de coût et de valeur : les montants et le classement s'interprètent dans le cadre des hypothèses étudiées.
- **Feux de forêt seulement** : les autres feux de végétation ne sont pas dans la BDIFF.
- **Paris et la petite couronne** (BSPP) : nombre de feux inconnu. Dans les données, une case vide veut dire « on ne sait pas », jamais 0.

## L'équipe

- Aboubacrine Seck
- Iris Pouth
- Daryl William Fabo
- Harold

## Licence

Code sous licence MIT (voir [LICENSE](LICENSE)). Les données gardent la licence de leur producteur (Licence Ouverte pour la BDIFF et Météo-France, CC BY pour Copernicus).
