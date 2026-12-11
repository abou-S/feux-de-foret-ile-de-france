# Glossaire — Île-de-France

Les termes sont classés par ordre alphabétique, une section par terme. Toute modification passe par un ticket et une pull request relue par le chef de projet. On ne supprime jamais un terme : on le marque « obsolète », avec la raison et la date.

## Choisir la définition de référence

Quand deux sources ou deux personnes ne donnent pas le même sens à un terme :
1. on écrit chaque sens dans « Divergences », avec la source ;
2. on choisit la définition de référence, dans cet ordre de priorité : ce que veut dire la commande du SDIS, puis un texte réglementaire, puis la définition du producteur de la donnée utilisée, puis une décision du groupe ;
3. on note la décision dans le journal des décisions et on met son numéro dans « Règle retenue » ;
4. le pipeline applique cette définition (les données qui ne la respectent pas sont corrigées ou écartées), et le statut passe à « validé ».

Exemple : « départ de feu » et « feu de végétation » ne comptent pas la même chose. La définition de référence est celle de la BDIFF, un feu de forêt (décision 006) ; les feux de végétation des statistiques SIS ne sont pas chargés dans l'entrepôt.

Chaque entrée indique aussi son **registre** (terme technique, métier, administratif, acronyme, nom propre, convention du projet), son **contexte d'usage** et ses **synonymes**.

## Après-midi de renfort

- **Définition :** Un jour où le FWI max du 77 atteint 21,3, entre 13 h et 18 h : le créneau où partent 75 % des feux graves.
- **Sources et colonnes :** Gold : `suivi_journalier_departement.fwi_max` (le jour), `feux_de_foret.heure_alerte` et `fwi_max_departement` (les feux).
- **Divergences :** L'heure de la BDIFF est celle de l'alerte, pas de l'éclosion ; le renfort couvre 12 h-19 h pour garder une heure de marge.
- **Règle retenue :** Décision 011 ; colonne calculée `apres_midi_renfort` (modèle du tableau de bord, `dashboard/SDIS77_Gravite.SemanticModel/`).
- **Unité ou granularité :** Un jour ; l'indicateur de contexte « surface par après-midi de renfort » s'exprime en m² brûlés par après-midi de renfort.
- **Exemple :** 2022-2025 : 144 après-midi de renfort, 113 381 m² brûlés, soit 787 m² par après-midi.
- **Statut :** validé (toute l'équipe, 10/12/2026)
- **Origine de la définition :** Convention du projet.
- **Registre :** convention du projet
- **Contexte d'usage :** objectif B, Q2, Q3
- **Synonymes, antonymes, à distinguer :** à distinguer : jour de renfort (toute la journée)
- **Ajouté par :** Harold, 2026-12-10

## BSPP (Brigade de sapeurs-pompiers de Paris)

- **Définition :** service de pompiers militaires qui défend Paris et la petite couronne (75, 92, 93, 94). Il remplace le SDIS sur ces quatre départements.
- **Sources et colonnes :** Interventions SIS (ligne Numéro = « BSPP », Département = « Paris »). BDIFF (« nombre d'incendies inconnu » pour 75, 92, 93, 94 en 2025).
- **Divergences :** dans les interventions SIS, les quatre départements tiennent sur une seule ligne. Dans la Météo des forêts, ils ont chacun leur ligne, avec les mêmes niveaux.
- **Règle retenue :** les quatre départements restent distincts et leur nombre de feux est inconnu dans la BDIFF (décision 007).
- **Unité ou granularité :** un service, quatre départements.
- **Exemple :** interventions SIS 2024, BSPP : 223 feux de végétations pour Paris et la petite couronne.
- **Statut :** validé
- **Origine de la définition :** description du jeu « Interventions réalisées par les services d'incendie et de secours » sur data.gouv.fr.
- **Registre :** acronyme ; nom propre (unité militaire de sapeurs-pompiers)
- **Contexte d'usage :** sécurité civile à Paris et dans la petite couronne ; fichiers interventions SIS et BDIFF
- **Synonymes, antonymes, à distinguer :** synonyme : Brigade de sapeurs-pompiers de Paris. À distinguer : SDIS (les autres départements)
- **Ajouté par :** Aboubacrine Seck, 2026-11-17

## Build-up Index (BUI / `fbupinx`) — Indice d'accumulation de sécheresse

- **Définition :** Indicateur combinant l'état d'humidité de la couche organique intermédiaire et celui des couches organiques profondes pour représenter l'accumulation de conditions favorables à la combustion.
- **Sources et colonnes :** Copernicus CEMS, jeu « Fire danger indices historical data », variable affichée Build-up index, variable technique dans les fichiers GRIB2 : `fbupinx`.
- **Divergences :** À distinguer du Drought Code et du Duff Moisture Code, qui décrivent séparément des couches de matières organiques. Aucune divergence entre sources vérifiée, car une seule source est retenue.
- **Règle retenue :** Conserver séparément le BUI et ses composantes DMC et DC.
- **Unité ou granularité :** Sans unité ; estimation quotidienne sur une grille géographique.
- **Exemple :** Le 01/01/2025 à Étrépilly, BUI = 1,75 dans le fichier Copernicus 2025.
- **Statut :** défini pour le projet.
- **Origine de la définition :** Description de la variable Build-up index sur la fiche Copernicus CEMS.
- **Registre :** acronyme ; terme technique (système canadien de l'indice Forêt-Météo)
- **Contexte d'usage :** fichiers Copernicus (`fbupinx`), indices Copernicus
- **Synonymes, antonymes, à distinguer :** synonymes : BUI, indice d'accumulation, ICD (indice de combustible disponible) chez Météo-France
- **Ajouté par :** Daryl William Fabo, 2026-11-17.

## Départ de feu

- **Définition :** le moment et l'endroit où un feu commence, même s'il est éteint tout de suite.
- **Sources et colonnes :** BDIFF (une ligne par incendie de forêt, « Date de première alerte »). Interventions SIS (« Feux de végétations », un total par département et par an).
- **Divergences :** la BDIFF ne compte que les incendies de forêt, avec la date et l'heure où l'info arrive au CODIS. Les interventions SIS comptent aussi les feux de champs ou de broussailles, sans date. Pour le 77, 55 feux dans la BDIFF en 2025 contre 225 feux de végétations dans le fichier SIS 2024 : deux années différentes, mais l'écart de définition est net.
- **Règle retenue :** un départ de feu correspond à une fiche BDIFF de feu de forêt (décision 006).
- **Unité ou granularité :** un feu, à la commune.
- **Exemple :** BDIFF, fiche 2025-694, Pont-Scorff (56), alerte le 01/01/2025 à 01h08.
- **Statut :** définition retenue dans le projet (décision 006)
- **Origine de la définition :** page « Définitions » du portail BDIFF, puis proposition du groupe.
- **Registre :** terme métier (pompiers)
- **Contexte d'usage :** commande du SDIS, BDIFF, toutes les questions qui comptent des feux
- **Synonymes, antonymes, à distinguer :** synonyme dans le projet : feu de forêt (décision 006). À distinguer : incendie en cours, intervention
- **Ajouté par :** Aboubacrine Seck, 2026-11-17

## Département

- **Définition :** territoire identifié par un code (77 pour la Seine-et-Marne). Pour les pompiers, il peut aussi désigner le territoire d'un service d'incendie.
- **Sources et colonnes :** BDIFF (Département), Météo des forêts (num_dep, de 01 à 95 plus 2A et 2B), interventions SIS (Numéro, Département).
- **Divergences :** la Météo des forêts compte 96 départements, avec une ligne pour chacun des quatre départements de la BSPP. Les interventions SIS les regroupent sur une seule ligne « Paris ». Les codes sont du texte (`01`, `2B`), pas des nombres.
- **Règle retenue :** un code département sur deux caractères, représenté en texte ; les quatre départements BSPP restent distincts (décision 007).
- **Unité ou granularité :** un département.
- **Exemple :** 77 = Seine-et-Marne.
- **Statut :** convention utilisée dans le pipeline
- **Origine de la définition :** codes présents dans les fichiers des trois sources.
- **Registre :** terme administratif
- **Contexte d'usage :** code INSEE dans les trois sources, filtres du tableau de bord
- **Synonymes, antonymes, à distinguer :** synonymes : code département, `num_dep`, `code_departement`. À distinguer : territoire d'un service d'incendie (la BSPP couvre 4 départements)
- **Ajouté par :** Aboubacrine Seck, 2026-11-17

## Dispositif renforcé

- **Définition :** Ensemble des moyens supplémentaires de surveillance et de prévention mentionnés dans la commande du SDIS, notamment les patrouilles et le guet.
- **Sources et colonnes :** Message de commande du SDIS transmis dans le projet ; aucune variable correspondante identifiée dans le jeu Copernicus CEMS.
- **Divergences :** La commande ne précise ni le nombre de personnes et d'engins engagés, ni les actions nécessaires pour qu'un dispositif soit considéré comme « renforcé ».
- **Règle retenue :** Le projet propose un groupe près du massif de 12 h à 19 h dès un FWI prévu de 21,3 ; les moyens supplémentaires du palier extrême sont décrits dans la décision 011.
- **Unité ou granularité :** Un jour de renfort dans le 77, avec les moyens définis dans la proposition du projet.
- **Exemple :** Renfort proposé pour un FWI prévu de 25.
- **Statut :** défini pour le projet.
- **Origine de la définition :** Message de commande du SDIS transmis au groupe ; non défini par Copernicus CEMS.
- **Registre :** terme métier (SDIS)
- **Contexte d'usage :** commande du SDIS : ce qu'on déclenche à partir du seuil
- **Synonymes, antonymes, à distinguer :** synonymes : renfort, patrouilles et guet (ses composantes). Antonyme : dispositif ordinaire
- **Ajouté par :** Daryl William Fabo, 2026-11-17.

## Drought Code (DC / `drtcode`) — Indice de sécheresse profonde

- **Définition :** Indicateur de l'humidité présente dans les couches organiques profondes et compactes du sol forestier.
- **Sources et colonnes :** Copernicus CEMS, variable affichée Drought code, variable technique dans les fichiers GRIB2 : `drtcode`.
- **Divergences :** À ne pas confondre avec le Duff Moisture Code, associé à une couche organique moins profonde. Aucune divergence entre producteurs étudiée.
- **Règle retenue :** Conserver DC comme indice distinct des autres composantes.
- **Unité ou granularité :** Sans unité ; estimation quotidienne sur une grille géographique.
- **Exemple :** Le 01/01/2025 à Étrépilly, DC = 25,75.
- **Statut :** défini pour le projet.
- **Origine de la définition :** Description de Drought code sur la fiche Copernicus CEMS.
- **Registre :** acronyme ; terme technique (système canadien)
- **Contexte d'usage :** fichiers Copernicus (`drtcode`), indices Copernicus
- **Synonymes, antonymes, à distinguer :** synonymes : DC, indice de sécheresse (IS chez Météo-France)
- **Ajouté par :** Daryl William Fabo, 2026-11-17.

## Duff Moisture Code (DMC / `dufmcode`) — Indice d'humidité de la couche organique intermédiaire

- **Définition :** Indicateur de l'humidité de matières organiques forestières moyennement profondes et peu compactées, situées approximativement entre 5 et 10 cm de profondeur selon la description fournie.
- **Sources et colonnes :** Copernicus CEMS, variable affichée Duff moisture code, variable technique dans les fichiers GRIB2 : `dufmcode`.
- **Divergences :** Ne caractérise pas la même couche que le Fine Fuel Moisture Code (combustibles superficiels) ou le Drought Code (couches profondes).
- **Règle retenue :** Conserver DMC comme indice distinct de FFMC et DC.
- **Unité ou granularité :** Sans unité ; estimation quotidienne sur une grille géographique.
- **Exemple :** Le 01/01/2025 à Étrépilly, DMC = 1,0.
- **Statut :** défini pour le projet.
- **Origine de la définition :** Description de Duff moisture code sur la fiche Copernicus CEMS, complétée par l'extrait fourni dans la conversation.
- **Registre :** acronyme ; terme technique (système canadien)
- **Contexte d'usage :** fichiers Copernicus (`dufmcode`), indices Copernicus
- **Synonymes, antonymes, à distinguer :** synonymes : DMC, indice d'humus (IH chez Météo-France)
- **Ajouté par :** Daryl William Fabo, 2026-11-17.

## `fdsrte` — Indice quotidien de sévérité des incendies

- **Définition :** Indice qui estime la difficulté potentielle à maîtriser un incendie selon les conditions de danger du jour.
- **Sources et colonnes :** Copernicus CEMS — `fdsrte`.
- **Divergences :** Aucune identifiée.
- **Règle retenue :** Conserver cet indice dans les fichiers bruts ; il ne fait pas partie des colonnes retenues en gold.
- **Unité ou granularité :** Indice numérique sans unité, quotidien.
- **Exemple :** Le 01/01/2025 à Étrépilly, DSR = 0,01953125.
- **Statut :** défini pour le projet.
- **Origine de la définition :** Documentation Copernicus CEMS.
- **Registre :** nom de variable technique
- **Contexte d'usage :** fichiers Copernicus, indices Copernicus
- **Synonymes, antonymes, à distinguer :** synonymes : DSR, Daily Severity Rating, indice de sévérité journalière
- **Ajouté par :** Daryl William Fabo, 2026-11-19.

## Feu de forêt

- **Définition :** Incendie touchant une zone forestière.
- **Sources et colonnes :** Message de commande du SDIS ;
- **Divergences :** Le SDIS parle de « départs de feu », tandis que la fiche Copernicus décrit des conditions favorables aux incendies ; ces notions ne désignent pas la même mesure.
- **Règle retenue :** Un feu de forêt correspond à une fiche BDIFF dans le projet (décision 006).
- **Unité ou granularité :** Une fiche BDIFF par feu de forêt.
- **Exemple :** Le 09/04/2025, un feu de 380 m² est enregistré à Fontainebleau.
- **Statut :** défini pour le projet.
- **Origine de la définition :** Formulation de la commande du SDIS ; limites établies à partir de l'objet du jeu Copernicus CEMS.
- **Registre :** terme métier ; défini par la BDIFF
- **Contexte d'usage :** BDIFF, commande du SDIS, toutes les questions
- **Synonymes, antonymes, à distinguer :** synonyme : incendie de forêt ; dans le projet, départ de feu (décision 006). À distinguer : feu de végétation, plus large
- **Ajouté par :** Daryl William Fabo, 2026-11-17.

## Feu de végétation

- **Définition :** feu qui touche de la végétation (forêt, mais aussi champs, broussailles, bords de route). Plus large qu'un feu de forêt.
- **Sources et colonnes :** Interventions SIS (« Feux de végétations »).
- **Divergences :** la BDIFF ne garde que les feux qui démarrent ou se propagent en forêt. Le fichier SIS ne définit pas la colonne, on ne sait pas ce qu'elle inclut.
- **Règle retenue :** Les interventions SIS sont conservées comme contexte et ne sont pas additionnées aux feux BDIFF (décision 006).
- **Unité ou granularité :** un nombre d'interventions par département et par an.
- **Exemple :** SIS 2024, Seine-et-Marne : 225.
- **Statut :** défini pour le projet.
- **Origine de la définition :** déduite du nom de la colonne, pas confirmée par la documentation.
- **Registre :** terme métier (pompiers)
- **Contexte d'usage :** statistiques des interventions SIS (colonne `Feux de végétations`)
- **Synonymes, antonymes, à distinguer :** synonyme : feu d'espace naturel. À distinguer : feu de forêt (qui en est une partie)
- **Ajouté par :** Aboubacrine Seck, 2026-11-17

## Feu grave

- **Définition :** Un feu de forêt de 1 000 m² ou plus.
- **Sources et colonnes :** BDIFF, « Surface parcourue (m2) » ; gold `feux_de_foret.surface_m2`, colonne calculée `grave`.
- **Divergences :** Aucune définition officielle. 1 000 m² (0,1 ha) est choisi parce que ces feux, 32 % du total, font 98 % de la surface brûlée du 77.
- **Règle retenue :** Décision 010.
- **Unité ou granularité :** Un feu.
- **Exemple :** 2025-05-16, Fontainebleau, 30 000 m² : feu grave. 2016-03-22, 60 m² : petit feu.
- **Statut :** validé (toute l'équipe, 10/12/2026)
- **Origine de la définition :** Convention du projet.
- **Registre :** convention du projet
- **Contexte d'usage :** Q1, Q2, objectif B
- **Synonymes, antonymes, à distinguer :** à distinguer : grand feu (plus de 50 ha, indicateur de contexte de l'objectif C)
- **Ajouté par :** Harold, 2026-12-10

## Fine Fuel Moisture Code (FFMC / `ffmcode`) — Indice d'humidité des combustibles fins

- **Définition :** Indicateur de l'humidité des éléments végétaux fins proches de la surface, comme les aiguilles, feuilles mortes et petites brindilles, qui peuvent s'enflammer rapidement.
- **Sources et colonnes :** Copernicus CEMS, variable affichée Fine fuel moisture code, variable technique dans les fichiers GRIB2 : `ffmcode`.
- **Divergences :** Mesure un compartiment de combustible plus superficiel que le Duff Moisture Code et le Drought Code.
- **Règle retenue :** Conserver FFMC comme indice distinct des autres composantes.
- **Unité ou granularité :** Sans unité ; estimation quotidienne sur une grille géographique.
- **Exemple :** Le 01/01/2025 à Étrépilly, FFMC = 72,99609.
- **Statut :** défini pour le projet.
- **Origine de la définition :** Description de Fine fuel moisture code sur la fiche Copernicus CEMS et extrait détaillé fourni dans la conversation.
- **Registre :** acronyme ; terme technique (système canadien)
- **Contexte d'usage :** fichiers Copernicus (`ffmcode`), indices Copernicus
- **Synonymes, antonymes, à distinguer :** synonymes : FFMC, ICL (indice de combustible léger) chez Météo-France
- **Ajouté par :** Daryl William Fabo, 2026-11-17.

## Fire Danger Index (FDI) — Indice de danger d'incendie

- **Définition :** Indicateur synthétique associé aux conditions favorables à l'apparition d'un feu et à sa propagation ; il ne compte pas les incendies réellement survenus.
- **Sources et colonnes :** Copernicus CEMS, système australien McArthur : `fdimrk` dans les fichiers 2022–2025.
- **Divergences :** Ne doit pas être assimilé au Fire Weather Index ou aux catégories de la Météo des forêts sans vérifier leurs méthodes et échelles respectives.
- **Règle retenue :** Distinguer ce FDI australien du FWI canadien ; il reste dans les fichiers bruts.
- **Unité ou granularité :** Sans unité ; estimation quotidienne sur une grille géographique.
- **Exemple :** Le 01/01/2025 à Étrépilly, `fdimrk` = 0,94140625.
- **Statut :** Défini par la documentation Copernicus.
- **Origine de la définition :** Description de Fire danger index sur la fiche Copernicus CEMS.
- **Registre :** acronyme ; terme technique
- **Contexte d'usage :** Fichiers bruts Copernicus ; indice distinct du FWI.
- **Synonymes, antonymes, à distinguer :** FDI McArthur ; à distinguer du FWI canadien.
- **Ajouté par :** Daryl William Fabo, 2026-11-17.

## Fire Weather Index (FWI / `fwinx`) — Indice forêt-météo

- **Définition :** Indicateur météorologique synthétisant notamment la propagation initiale potentielle et l'accumulation de sécheresse pour décrire l'intensité potentielle d'un feu.
- **Sources et colonnes :** Copernicus CEMS, variable affichée Fire weather index, variable technique dans les fichiers GRIB2 : `fwinx`.
- **Divergences :** Le FWI est une valeur d'indice ; il ne doit pas être confondu avec un incendie constaté ni être directement interprété comme l'un des niveaux de la Météo des forêts sans règle de correspondance validée.
- **Règle retenue :** FWI numérique conservé tel quel ; on utilise le maximum des points du 77 et les classes EFFIS comme paliers (11,2, 21,3, 38), décisions 008 et 011.
- **Unité ou granularité :** Sans unité ; estimation quotidienne sur une grille géographique.
- **Exemple :** Le 01/01/2025 à Étrépilly, FWI = 0,84765625.
- **Statut :** défini pour le projet.
- **Origine de la définition :** Description de Fire weather index sur la fiche Copernicus CEMS.
- **Registre :** acronyme ; terme technique (système canadien)
- **Contexte d'usage :** fichiers Copernicus (`fwinx`), seuil de déclenchement (décision 008), Q3, Q4
- **Synonymes, antonymes, à distinguer :** synonymes : FWI, IFM (indice Forêt-Météo) chez Météo-France
- **Ajouté par :** Daryl William Fabo, 2026-11-17.

## Indice

- **Définition :** Valeur calculée à partir de conditions météorologiques et/ou de l'état des combustibles, destinée à représenter une dimension du danger d'incendie.
- **Sources et colonnes :** Commande du SDIS (« indice ») ; fiche Copernicus CEMS présentant plusieurs indices, dont FDI et FWI. Aucune colonne générique unique « indice » identifiée.
- **Divergences :** Dans la commande, le mot peut renvoyer aux niveaux annoncés par la Météo des forêts ; dans Copernicus, il désigne plusieurs variables numériques distinctes.
- **Règle retenue :** Nommer explicitement l’indice et son échelle dans les analyses (décision 008).
- **Unité ou granularité :** Dépend de l'indice ; FDI et FWI sont affichés sans unité, à résolution quotidienne et spatiale quadrillée.
- **Exemple :** Le FWI est un indice numérique ; 21,3 est un seuil retenu dans le projet.
- **Statut :** définition utilisée dans le projet.
- **Origine de la définition :** Message du SDIS et intitulés des variables de Copernicus CEMS.
- **Registre :** langage courant, ambigu
- **Contexte d'usage :** commande du SDIS (« l'indice annonce un danger élevé »)
- **Synonymes, antonymes, à distinguer :** à distinguer : niveau de la Météo des forêts et indice FWI
- **Ajouté par :** Daryl William Fabo, 2026-11-17.

## `infsinx` — Indice de propagation initiale

- **Définition :** Indice qui estime la vitesse potentielle de propagation d'un incendie au début de son développement.
- **Sources et colonnes :** Copernicus CEMS — `infsinx`.
- **Divergences :** Aucune identifiée.
- **Règle retenue :** Conserver ISI comme indice distinct des autres composantes.
- **Unité ou granularité :** Indice numérique sans unité, quotidien.
- **Exemple :** Le 01/01/2025 à Étrépilly, ISI = 2,890625.
- **Statut :** défini pour le projet.
- **Origine de la définition :** Documentation Copernicus CEMS.
- **Registre :** nom de variable technique
- **Contexte d'usage :** fichiers Copernicus, indices Copernicus
- **Synonymes, antonymes, à distinguer :** synonymes : ISI, Initial Spread Index, IPI (indice de propagation initiale) chez Météo-France
- **Ajouté par :** Daryl William Fabo, 2026-11-19.

## Jour avec feu

- **Définition :** jour où au moins un départ de feu a eu lieu dans le département.
- **Sources et colonnes :** BDIFF (« Date de première alerte », Département). Pas dans les sources : c'est un terme du groupe pour l'ancienne question G2, qui n'est plus utilisée.
- **Divergences :** la date de la Météo des forêts est celle de la publication, en UTC. L'indice du lendemain est publié la veille. Il faut fixer à quel jour du feu on rattache quel niveau.
- **Règle retenue :** au moins un feu BDIFF alerté ce jour dans le département ; valeur inconnue lorsque les données de feux sont absentes (décisions 006 et 007).
- **Unité ou granularité :** un jour × un département.
- **Exemple :** le 77 a un feu le 08/04/2025 (Le Vaudoué, 04h07) : jour avec feu.
- **Statut :** convention utilisée dans l'entrepôt
- **Origine de la définition :** convention du groupe.
- **Registre :** convention du projet
- **Contexte d'usage :** colonne `jour_avec_feu` de l'entrepôt
- **Synonymes, antonymes, à distinguer :** synonyme : jour de départ de feu. Antonyme : jour sans feu. Vide quand on ne sait pas (BSPP, 2026)
- **Ajouté par :** Aboubacrine Seck, 2026-11-17

## Jour de renfort

- **Définition :** Un jour où le dispositif renforcé est déclenché. En 2027 : un jour où le FWI prévu dans le 77 atteint 21,3 (classe EFFIS « élevé »). Pour la situation de référence : un jour où la Météo des forêts atteint le niveau 2 ou plus.
- **Sources et colonnes :** Gold `suivi_journalier_departement.fwi_max` et `niveau_mdf_j1`, `feux_de_foret.fwi_max_departement` et `niveau_mdf_j1` ; en 2027, `suivi_dispositif_2027.csv` (`fwi_prevu`, `renfort_active`).
- **Divergences :** Le déclenchement réel du SDIS 77 n'est pas connu jour par jour ; la référence le reconstitue à partir de la Météo des forêts. Un jour où la Météo des forêts n'est pas publiée (avril-mai notamment) compte comme un jour sans renfort.
- **Règle retenue :** Décisions 011 et 015.
- **Unité ou granularité :** Un jour, dans le 77.
- **Exemple :** 2022-2025 : 144 jours à 21,3 ou plus ; 2025 : 22 jours de niveau 2 ou plus à la Météo des forêts.
- **Statut :** proposé dans la décision 015, validation de l'équipe en attente
- **Origine de la définition :** Convention du projet.
- **Registre :** convention du projet
- **Contexte d'usage :** objectifs A et B, recommandation R1
- **Synonymes, antonymes, à distinguer :** à distinguer : après-midi de renfort (le créneau 13 h-18 h de ce jour) ; jour extrême (palier au-dessus)
- **Ajouté par :** Aboubacrine Seck, 2026-12-11

## Jour extrême

- **Définition :** Un jour où le FWI prévu dans le 77 atteint 38 (classe EFFIS « très élevé ») : le palier extrême du dispositif est déclenché.
- **Sources et colonnes :** Gold `suivi_journalier_departement.fwi_max` ; en 2027, `suivi_dispositif_2027.csv` (`fwi_prevu`, `extreme_active`).
- **Divergences :** La Météo des forêts a ses propres niveaux (1 à 4) ; il n'existe pas de correspondance officielle avec le FWI (décision 009).
- **Règle retenue :** Décision 011.
- **Unité ou granularité :** Un jour, dans le 77.
- **Exemple :** 2026 : 36 jours extrêmes, dont 8 des 9 jours avant le feu du 12 juillet.
- **Statut :** validé (toute l'équipe, 10/12/2026)
- **Origine de la définition :** Classe EFFIS du FWI, puis décision du groupe.
- **Registre :** convention du projet
- **Contexte d'usage :** recommandation R2, objectif C
- **Synonymes, antonymes, à distinguer :** à distinguer : niveau 4 « très élevé » de la Météo des forêts
- **Ajouté par :** Harold, 2026-12-10

## Météo des forêts

- **Définition :** Information publique de Météo-France sur le danger prévu de feux de forêt et de végétation.
- **Sources et colonnes :** Message du SDIS ; aucune variable intitulée « Météo des forêts » dans le jeu Copernicus CEMS retenu.
- **Divergences :** La Météo des forêts citée par le SDIS et les indices météorologiques Copernicus ne doivent pas être traités comme identiques sans correspondance démontrée.
- **Règle retenue :** Utiliser les niveaux publiés par Météo-France, distincts des indices Copernicus (décisions 008 et 009).
- **Unité ou granularité :** Un niveau de 1 à 4 par département, pour le lendemain et le surlendemain.
- **Exemple :** Seine-et-Marne, 17/06/2026 : niveau 2.
- **Statut :** défini pour le projet.
- **Origine de la définition :** Message de commande du SDIS ; absence de définition équivalente identifiée sur la fiche Copernicus.
- **Registre :** nom propre (produit Météo-France)
- **Contexte d'usage :** commande du SDIS, Q3
- **Synonymes, antonymes, à distinguer :** synonymes : MdF, carte du danger feux. À distinguer : Vigilance météo, indicateurs opérationnels envoyés aux SDIS
- **Ajouté par :** Daryl William Fabo, 2026-11-17.

## Niveau de danger (Météo des forêts)

- **Définition :** niveau de danger de feu prévu pour un département : 1 faible (vert), 2 modéré (jaune), 3 élevé (orange), 4 très élevé (rouge).
- **Sources et colonnes :** Météo des forêts (niveau_j1, niveau_j2).
- **Divergences :** la direction parle de « danger élevé » sans préciser le niveau : 3, ou 3 et 4 ? Le niveau tient compte de la forêt et des zones sensibles de chaque département : un niveau 3 n'a pas le même sens partout.
- **Règle retenue :** Utiliser le niveau `niveau_j1`, prévision pour le lendemain, rattaché à sa date concernée.
- **Unité ou granularité :** un niveau de 1 à 4, par département et par jour.
- **Exemple :** Seine-et-Marne, 17/06/2026 : niveau 2.
- **Statut :** défini dans le pipeline ; j1 désigne le lendemain et j2 le surlendemain.
- **Origine de la définition :** présentation PDF de Météo-France, jointe au jeu « Archives de la Météo des forêts ».
- **Registre :** terme technique (échelle Météo-France)
- **Contexte d'usage :** Météo des forêts, colonne `niveau_mdf_j1`
- **Synonymes, antonymes, à distinguer :** synonymes : niveau, classe de danger. Valeurs : faible, modéré, élevé, très élevé (vert, jaune, orange, rouge)
- **Ajouté par :** Aboubacrine Seck, 2026-11-17

## Palier

- **Définition :** Un des trois niveaux du dispositif, choisi la veille selon le FWI prévu : vigilance (11,2 inclus à 21,3 exclu), renfort (21,3 ou plus), extrême (38 ou plus, avec les moyens du renfort).
- **Sources et colonnes :** Gold `fwi_max` ; colonne calculée `palier_fwi` (modèle du tableau de bord, `dashboard/SDIS77_Gravite.SemanticModel/`).
- **Divergences :** Les bornes sont celles des classes EFFIS ; la Météo des forêts utilise une autre échelle.
- **Règle retenue :** Décision 011.
- **Unité ou granularité :** Un jour, dans le 77.
- **Exemple :** Moyenne des décomptes 2022–2026 : 43 jours de vigilance, 45 de renfort, 11 extrêmes ; 2026 est arrêtée au 31 août.
- **Statut :** validé (toute l'équipe, 10/12/2026)
- **Origine de la définition :** Classes EFFIS, puis décision du groupe.
- **Registre :** convention du projet
- **Contexte d'usage :** Q3, recommandations R1 à R3
- **Synonymes, antonymes, à distinguer :** à distinguer : niveau de danger (Météo des forêts), seuil de déclenchement
- **Ajouté par :** Harold, 2026-12-10

## Règle de lecture

- **Définition :** Règle fixée avant de regarder les résultats, qui dit à quelle condition on conclut qu'un objectif est atteint, raté, ou que les données ne permettent pas de trancher. Elle fixe un volume minimum (feux, jours, hectares) pour que la probabilité estimée d'atteindre la cible sans changement soit inférieure à 10 %, selon les hypothèses du modèle.
- **Sources et colonnes :** Calcul : `docs/analyse/gravite_et_roi.py` (loi binomiale pour une part de feux ou de jours, tirage au sort de saisons pour une part de surface).
- **Divergences :** Aucune.
- **Règle retenue :** Décision 015.
- **Unité ou granularité :** Un objectif.
- **Exemple :** Objectif C : verdict seulement avec au moins 15 jours extrêmes cumulés ; en dessous, bilan prolongé d'une saison.
- **Statut :** proposé dans la décision 015, validation de l'équipe en attente
- **Origine de la définition :** Cours de KPI (plan d'attribution, « règle de lecture »), précisée par le groupe.
- **Registre :** convention du projet
- **Contexte d'usage :** objectifs A, B et C, fiches indicateurs
- **Synonymes, antonymes, à distinguer :** à distinguer : seuil d'alerte (signal d'action, pas critère de verdict) ; cible (valeur visée par l'objectif)
- **Ajouté par :** Aboubacrine Seck, 2026-12-11

## ROI (retour sur investissement)

- **Définition :** Pertes évitées divisées par le coût d'une mesure, sur un an. Dans le pitch : « pour 1 € investi, x € de pertes évitées ».
- **Sources et colonnes :** Calcul du projet : jours par palier (gold) × coût d'une journée ; pertes évitées = surface et risque de catastrophe × valeur (hypothèses, `kpi/05_objectifs_smart_et_roi.md` §5).
- **Divergences :** Les montants dépendent d'hypothèses (valeur d'un hectare, coût et fréquence d'une catastrophe) ; les résultats et le classement dépendent des hypothèses étudiées.
- **Règle retenue :** Décision 012.
- **Unité ou granularité :** Sans unité (€ évités pour 1 € investi), par an.
- **Exemple :** Renfort : 210 k€ évités pour 80 k€, soit 2,6 € pour 1 €.
- **Statut :** validé (toute l'équipe, 10/12/2026)
- **Origine de la définition :** Définition usuelle en gestion, appliquée par le groupe.
- **Registre :** terme de gestion ; acronyme
- **Contexte d'usage :** Q4, recommandations R1 à R3
- **Synonymes, antonymes, à distinguer :** synonyme : gain pour 1 € ; à distinguer : l'ancien « ROI » du premier tableau de bord, rapport de notes sans euros
- **Ajouté par :** Harold, 2026-12-10

## Saison de feux

- **Définition :** période de l'année où le risque de feu est suivi et où le dispositif peut être renforcé.
- **Sources et colonnes :** Météo des forêts (date), BDIFF (Date de première alerte).
- **Divergences :** la Météo des forêts est publiée à partir du 3 juin jusqu'en septembre (2024 et 2025), du 28/05 au 05/10 en 2026. Les feux du 77 en 2025 vont d'avril à novembre. La direction parle d'été, et aussi de printemps.
- **Règle retenue :** pour les indicateurs des objectifs A, B et C, la saison est l'année civile (1er janvier-31 décembre) : tous les feux de l'année comptent, y compris ceux d'avril-mai et d'automne (décision 015).
- **Unité ou granularité :** une période de dates.
- **Exemple :** MdF 2025 : du 03/06/2025 au 30/09/2025.
- **Statut :** proposé pour les indicateurs dans la décision 015, validation de l'équipe en attente
- **Origine de la définition :** fichiers des archives et présentation PDF de Météo-France.
- **Registre :** langage métier
- **Contexte d'usage :** commande du SDIS (« printemps et été »), période de l'indice
- **Synonymes, antonymes, à distinguer :** synonymes : saison estivale ; « campagne » dans la BDIFF (une année). Antonyme : hors saison
- **Ajouté par :** Aboubacrine Seck, 2026-11-17

## Seuil de déclenchement

- **Définition :** valeur d'un indice ou niveau de danger à partir duquel un dispositif est déclenché.
- **Sources et colonnes :** aucune. Le seuil actuel n'est pas dans la commande.
- **Divergences :** les chefs de centre n'ont pas tous la même idée du niveau « élevé ».
- **Règle retenue :** Le projet propose un renfort dès un FWI prévu de 21,3 et un palier extrême dès 38 (décision 011).
- **Unité ou granularité :** une valeur de FWI ou un niveau de danger.
- **Exemple :** Un FWI prévu de 25 déclenche le renfort proposé.
- **Statut :** défini pour le projet.
- **Origine de la définition :** mail de la direction du SDIS 77.
- **Registre :** terme métier ; décision
- **Contexte d'usage :** Q3, courbe des seuils du tableau de bord
- **Synonymes, antonymes, à distinguer :** synonymes : seuil d'alerte, niveau de déclenchement, N dans les fiches
- **Ajouté par :** Aboubacrine Seck, 2026-11-17

## Spread Component (SC) — Composante de propagation

- **Définition :** Indicateur de la vitesse potentielle de propagation du front principal d'un incendie.
- **Sources et colonnes :** Copernicus CEMS, système américain NFDRS : `scnfdr` dans le catalogue. Cette colonne est absente des fichiers locaux.
- **Divergences :** Décrit une propagation potentielle, et non la vitesse effectivement observée lors d'un incendie ; à distinguer aussi du Fire Weather Index, plus synthétique.
- **Règle retenue :** Distinguer SC du FWI canadien et de l’indice ISI ; aucune valeur SC ne figure dans les fichiers du projet.
- **Unité ou granularité :** Sans unité selon la fiche Copernicus ; estimation quotidienne sur une grille géographique.
- **Exemple :** Le code Copernicus de Spread Component est `scnfdr`. Les fichiers locaux contiennent `infsinx` (ISI), un autre indice de propagation.
- **Statut :** Défini par la documentation Copernicus ; variable absente des fichiers locaux.
- **Origine de la définition :** Description de Spread component sur la fiche Copernicus CEMS.
- **Registre :** acronyme ; terme technique (système américain)
- **Contexte d'usage :** Catalogue Copernicus ; non utilisé par le pipeline.
- **Synonymes, antonymes, à distinguer :** synonymes : SC, composante de propagation
- **Ajouté par :** Daryl William Fabo, 2026-11-17.

## Sources documentaires

- [Copernicus CEMS — codes GRIB des indices de danger](https://confluence.ecmwf.int/spaces/CEMS/pages/304223946/Fire+danger+Grib+codes).
- [Copernicus CEMS — guide des indices historiques de danger](https://confluence.ecmwf.int/spaces/CEMS/pages/340779714/User+Guide+for+Fire+danger+indices+historical+data+from+the+Copernicus+Emergency+Management+Service).
- [Météo-France — Météo des forêts](https://mobile.meteofrance.com/meteo-des-forets).
- [Inventaire et provenance des fichiers du projet](../data/bronze/SOURCES.md).
