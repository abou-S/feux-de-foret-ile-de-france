"""Indicateur G1 : part des départs de feu du 77 partis dans la zone couverte.

Usage :
    python concentration_g1.py Incendies.csv

Règle fixée d'avance (fiche G1) :
    - sélection des k communes sur 2016-2023 (celles qui ont eu le plus de feux) ;
    - mesure du taux sur 2024-2025 (hors échantillon) ;
    - garde-fou : part de la surface parcourue hors de la zone couverte ;
    - stabilité : nombre d'années où la commune est dans le top 3 annuel.
"""
import sys

import pandas as pd

SELECTION = range(2016, 2024)   # 2016-2023
MESURE = range(2024, 2026)      # 2024-2025
VALEURS_K = [1, 3, 5]
SURFACE = "Surface parcourue (m2)"


def lire_bdiff(chemin):
    """Trouve la ligne d'en-tête (celle qui commence par « Année »)."""
    with open(chemin, encoding="utf-8") as f:
        for i, ligne in enumerate(f):
            if ligne.lstrip('"').startswith("Année"):
                break
    df = pd.read_csv(chemin, sep=";", encoding="utf-8", skiprows=i,
                     dtype={"Département": str, "Code INSEE": str})
    df["dep"] = df["Département"].str.strip().str.zfill(2)
    return df[df["dep"] == "77"]


def top_communes(feux, k):
    """Les k communes qui ont eu le plus de feux.
    Égalités : la commune qui apparaît en premier dans l'export BDIFF passe devant."""
    return list(feux["Code INSEE"].value_counts().head(k).index)


def taux(feux, zone):
    dans_zone = feux["Code INSEE"].isin(zone)
    part_feux = dans_zone.mean() * 100
    part_surface_hors = feux.loc[~dans_zone, SURFACE].sum() / feux[SURFACE].sum() * 100
    return part_feux, part_surface_hors


feux = lire_bdiff(sys.argv[1] if len(sys.argv) > 1 else "Incendies.csv")
noms = feux.drop_duplicates("Code INSEE").set_index("Code INSEE")["Nom de la commune"]
selection = feux[feux["Année"].isin(SELECTION)]
mesure = feux[feux["Année"].isin(MESURE)]

print(f"Feux du 77 : {len(feux)} | sélection 2016-2023 : {len(selection)}"
      f" | mesure 2024-2025 : {len(mesure)}\n")

print("=== Hors échantillon (communes choisies sur 2016-2023, taux sur 2024-2025)")
for k in VALEURS_K:
    zone = top_communes(selection, k)
    part, hors = taux(mesure, zone)
    print(f"k = {k} : {part:.1f} % des feux | surface hors zone {hors:.1f} %"
          f" | {', '.join(noms[c] for c in zone)}")

print("\n=== Détournement (communes choisies et taux mesuré sur 2016-2025)")
for k in VALEURS_K:
    part, _ = taux(feux, top_communes(feux, k))
    print(f"k = {k} : {part:.1f} % des feux")

print("\n=== Stabilité : années (2016-2025) où la commune est dans le top 3 annuel")
annees = sorted(feux["Année"].unique())
for c in top_communes(selection, max(VALEURS_K)):
    n = sum(c in top_communes(feux[feux["Année"] == a], 3) for a in annees)
    print(f"{noms[c]} : {n} / {len(annees)}")
