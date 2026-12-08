"""Valeurs de référence des objectifs SMART du tableau de bord (Seine-et-Marne).

Usage (depuis la racine du dépôt) :
    python docs/analyse/objectifs_smart.py

Lit les CSV gold (data/gold/csv/) et affiche, page par page, les chiffres
cités dans kpi/03_objectifs_smart_dashboard.md et kpi/04_recommandations_sdis.md.
"""
import sys
from pathlib import Path

import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")
GOLD = Path(__file__).resolve().parents[2] / "data" / "gold" / "csv"
FONTAINEBLEAU = "77186"
ZONE_3 = ["Fontainebleau", "Noisy-sur-École", "Nemours"]   # choisies sur 2016-2023 (fiche G1)
CLASSES = [("Faible", 0), ("Modéré", 11.2), ("Élevé", 21.3), ("Très élevé", 38), ("Extrême", 50)]


def lire(nom, **kw):
    return pd.read_csv(GOLD / f"{nom}.csv", sep=";", decimal=",", encoding="utf-8-sig", **kw)


feux = lire("feux_de_foret", dtype={"code_insee": str, "code_departement": str}, parse_dates=["date"])
jours = lire("suivi_journalier_departement", dtype={"code_departement": str}, parse_dates=["date"])
communes = lire("communes", dtype=str)
feux = feux.merge(communes[["code_insee", "nom"]], on="code_insee", how="left")
feux["annee"], feux["mois"] = feux["date"].dt.year, feux["date"].dt.month
jours["annee"] = jours["date"].dt.year
jours["feu"] = jours["jour_avec_feu"].astype(str).str.lower().eq("true")

f77 = feux[feux["code_departement"] == "77"]
j77 = jours[(jours["code_departement"] == "77") & jours["nb_feux"].notna()]


def pct(a, b):
    return f"{a / b * 100:.1f} %" if b else "-"


print("=== Page 1 : vue d'ensemble")
par_an = f77.groupby("annee").size()
print("Feux du 77 par an :", par_an.to_dict(), "| moyenne", round(par_an.mean(), 1))
print("Part du 77 :", len(f77), "/", len(feux), pct(len(f77), len(feux)))
print("Mars-mai :", f77["mois"].isin([3, 4, 5]).sum(), "/", len(f77))
print("Cause inconnue (77) :", f77["cause"].isna().sum(), "/", len(f77), pct(f77["cause"].isna().sum(), len(f77)))

print("\n=== Page 2 : G1, part des feux dans la zone surveillée (mesure 2024-2025)")
mesure = f77[f77["annee"].isin([2024, 2025])]
print("Fontainebleau seule :", pct((mesure["nom"] == "Fontainebleau").sum(), len(mesure)))
print("3 communes :", pct(mesure["nom"].isin(ZONE_3).sum(), len(mesure)))
print("Fontainebleau 2016-2025 :", (f77["nom"] == "Fontainebleau").sum(), "/", len(f77))

print("\n=== Page 3 : G2, Météo des forêts (étés 2024-2025)")
ete = j77[j77["niveau_mdf_j1"].notna()]
n_ans = ete["annee"].nunique()
for n in (1, 2, 3):
    al = ete[ete["niveau_mdf_j1"] >= n]
    print(f"Dès le niveau {n} : {len(al) / n_ans:.0f} jours/an, feux couverts "
          f"{pct(al['nb_feux'].sum(), ete['nb_feux'].sum())}, alertes sans feu {pct((~al['feu']).sum(), len(al))}")

print("\n=== Page 4 : G2, FWI EFFIS (2022-2025)")
fwi = j77[j77["fwi_max"].notna()]
n_ans = fwi["annee"].nunique()
for nom, borne in CLASSES:
    al = fwi[fwi["fwi_max"] >= borne]
    print(f"Dès {nom} (FWI ≥ {borne}) : {len(al) / n_ans:.1f} jours/an, feux couverts "
          f"{pct(al['nb_feux'].sum(), fwi['nb_feux'].sum())}, feux couverts par an {al['nb_feux'].sum() / n_ans:.2f}")
for a, g in fwi.groupby("annee"):
    print(f"  {a} : Modéré couvre {pct(g.loc[g['fwi_max'] >= 11.2, 'nb_feux'].sum(), g['nb_feux'].sum())}"
          f" de {g['nb_feux'].sum():.0f} feux")

print("\n=== Page 5 : G3, feux d'été partis un jour de niveau 1")
bas = f77[f77["niveau_mdf_j1"] == 1]
print("Par été :", bas.groupby("annee").size().to_dict(), "| sur", f77["niveau_mdf_j1"].notna().sum(), "feux d'été")
print("Juillet-août :", bas["mois"].isin([7, 8]).sum(), "| Fontainebleau :", (bas["code_insee"] == FONTAINEBLEAU).sum(),
      "| cause inconnue :", bas["cause"].isna().sum())

print("\n=== Page 6 : G3, feux partis avec un FWI faible (< 11,2)")
avec_fwi = f77[f77["fwi_departement"].notna()]
faible = avec_fwi[avec_fwi["fwi_departement"] < 11.2]
printemps = faible[faible["mois"].isin([3, 4, 5])]
print("FWI faible :", len(faible), "/", len(avec_fwi), pct(len(faible), len(avec_fwi)),
      "| cause inconnue :", faible["cause"].isna().sum())
print("Printemps par an :", printemps.groupby("annee").size().to_dict(),
      "| Fontainebleau :", (printemps["code_insee"] == FONTAINEBLEAU).sum())

print("\n=== Page 7 : G4, part des jours avec feu par niveau (étés 2024-2025)")
idf = jours[jours["nb_feux"].notna() & jours["niveau_mdf_j1"].notna()]
print(idf.groupby(["code_departement", "niveau_mdf_j1"])["feu"].agg(["size", "mean"])
      .assign(mean=lambda d: (d["mean"] * 100).round(1)).unstack())

print("\n=== Page 8 : G5, à nombre de jours d'alerte égal (22 jours, étés 2024-2025)")
mdf2 = ete[ete["niveau_mdf_j1"] >= 2]
print(f"Météo des forêts niveau ≥ 2 : {len(mdf2)} jours, {pct(mdf2['feu'].sum(), len(mdf2))} avec feu")
for indice in ["fwi_max", "ffmc", "dmc", "bui", "dc", "isi"]:
    top = ete.nlargest(len(mdf2), indice)
    print(f"{indice} : {pct(top['feu'].sum(), len(top))} avec feu")
print(fwi.groupby("feu")[["fwi_max", "dmc", "bui", "isi", "dc", "ffmc"]].mean().round(1))
