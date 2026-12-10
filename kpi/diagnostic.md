# Diagnostic de notre sujet

Sujet : la commande du SDIS 77 pour la saison feux 2027.

Mis à jour le 10/12/2026, validé par toute l'équipe (décision 010). L'ancien diagnostic (questions G1 à G5) reste consultable dans l'historique git (commit `087c9a1`). Les questions sont détaillées dans `docs/sources/matrice.md` et les objectifs dans `kpi/objectifs.md`. Statut de chaque niveau entre parenthèses : établi (citation de la commande ou résultat d'analyse) ou supposé.

## Les quatre niveaux

| Question | Stratégie | Enjeu | Objectif | Action |
|---|---|---|---|---|
| Q1 : quelle part de la surface brûlée est due aux feux les plus grands ? | Régler le dispositif sur ce qui coûte *(établi : « notre budget ne nous permet pas de renforcer le dispositif sur tout le département pendant tout l'été »)* | Le risque est dans quelques feux qui deviennent grands, pas dans le nombre de feux *(établi : 10 % des feux font 73 % de la surface ; 1 960 ha en juillet 2026 contre 65 ha sur 2016-2025)* | Mesurer le dispositif à la surface brûlée, pas au nombre de feux *(établi : décision 010)* | Suivre la surface par après-midi de renfort (objectif O1) *(établi)* |
| Q2 : qu'est-ce qui distingue les feux graves ? | Concentrer les moyens là et quand partent les feux graves *(établi : « où faut-il concentrer nos moyens »)* | Les feux graves partent à un moment précis de la journée *(établi : 75 % de 13 h à 18 h, contre 43 % des petits feux)* | Couvrir le créneau où partent les feux graves, près du massif où partent la moitié des feux *(établi)* | Placer un groupe feux de forêt près du massif de Fontainebleau, de 12 h à 19 h (R1) *(établi : décision 011)* |
| Q3 : à quel seuil du FWI renforcer ? | Concentrer le renfort sur les jours à risque réel *(établi : même citation que Q1)* | Un seuil bas coûte beaucoup de jours pour peu de surface ; la Météo des forêts couvre mal la surface *(établi : 11,2 ajoute 47 jours pour 28 points ; Météo des forêts de niveau 2 ou plus : 6 % de la surface)* | Couvrir au moins 60 % de la surface en moins de 50 jours par an *(établi : 21,3 couvre 67 % en 36 jours)* | Déclencher sur le FWI prévu : renfort à 21,3, extrême à 38 (R1, R2) *(établi : décision 011)* |
| Q4 : le renfort est-il rentable ? | Dépenser là où un euro évite le plus de pertes *(établi : contrainte de budget de la commande)* | Le gain vient surtout du grand feu évité *(supposé : repose sur les hypothèses de coût et de fréquence d'une catastrophe)* | Chiffrer coût et pertes évitées de chaque palier *(établi : 4 € évités pour 1 € investi)* | Voter un budget de 140 k€ (330 k€ en année extrême), sans renfort sous 21,3 (R3) *(supposé : à voter par le SDIS)* |

## Les hypothèses et leur verdict

| Question | Hypothèse | Confirmée si | Infirmée si | Verdict |
|---|---|---|---|---|
| Q1 | La surface brûlée est concentrée sur une petite part des feux | 10 % des feux font plus de la moitié de la surface | La surface est répartie à peu près comme le nombre de feux | **Confirmée** : 73 % de la surface pour 10 % des feux ; 98 % pour les feux de 1 000 m² ou plus |
| Q2 | Les feux graves se distinguent des autres par au moins un critère observable (heure, commune, cause, mois) | Un écart de plus de 20 points sur un critère, sur assez de feux | Aucun écart net | **Confirmée pour l'heure** (75 % contre 43 %, 251 feux). Cause : écart net mais sur 29 feux seulement. Commune et mois : pas d'écart |
| Q3 | Un seuil du FWI couvre l'essentiel de la surface avec peu de jours | Au moins 60 % de la surface en moins de 50 jours par an | Il faut plus de 50 jours pour couvrir 60 % | **Confirmée** : 21,3 couvre 67 % en 36 jours par an (2022-2025). Fragile : 4 saisons |
| Q4 | Le renfort au-dessus du seuil rapporte plus qu'il ne coûte, et pas en dessous | Gain pour 1 € supérieur à 1 au-dessus de 21,3, inférieur à 1 en dessous | Gain inférieur à 1 au-dessus | **Confirmée sur hypothèses** : 2,6 € (renfort), 6 € (extrême), 0,14 € sous 21,3. Le classement tient sur toute la fourchette, les montants non |
