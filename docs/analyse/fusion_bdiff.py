"""Fusion BDIFF x Météo des forêts, par département et par jour.

Usage :
    python fusion_bdiff.py Incendies.csv mdf_2024.csv mdf_2025.csv

Sorties :
    jours_dep.csv  : une ligne par département et par jour couvert par l'indice
                     (niveau du jour, nombre de feux, surface brûlée)
    feux_niveau.csv: une ligne par feu, avec le niveau du jour (vide si le jour
                     n'est pas couvert par l'indice, par exemple en avril-mai)
"""
import sys
import pandas as pd

# Paramètre fixé d'avance : niveau_j1 est publié la veille pour le lendemain.
# Le jour concerné = date de publication + DECALAGE jours (à confirmer, voir fiche G2).
DECALAGE = 1
DEPS = ["77", "78", "91", "95", "75", "92", "93", "94"]


def lire_bdiff(chemin):
    with open(chemin, encoding="utf-8") as f:
        for i, ligne in enumerate(f):
            if ligne.lstrip('"').startswith("Année"):
                break
    df = pd.read_csv(chemin, sep=";", encoding="utf-8", skiprows=i,
                     dtype={"Département": str, "Code INSEE": str})
    df["dep"] = df["Département"].str.strip().str.zfill(2)
    df["jour"] = pd.to_datetime(df["Date de première alerte"], errors="coerce").dt.normalize()
    return df


def lire_mdf(chemins):
    parts = [pd.read_csv(c, sep=None, engine="python", dtype={"num_dep": str}) for c in chemins]
    m = pd.concat(parts, ignore_index=True)
    m["dep"] = m["num_dep"].astype(str).str.strip().str.zfill(2)
    d = pd.to_datetime(m["date"], errors="coerce", utc=True)
    d = d.dt.tz_convert("Europe/Paris").dt.tz_localize(None)   # retire le fuseau UTC
    m["jour"] = d.dt.normalize() + pd.Timedelta(days=DECALAGE)
    return m[["dep", "jour", "niveau_j1"]].dropna(subset=["jour"]).drop_duplicates(["dep", "jour"])



FICHIER_BDIFF = "Incendies.csv"
FICHIERS_MDF = ["mdf_2024.csv", "mdf_2025.csv"]

feux = lire_bdiff(sys.argv[1] if len(sys.argv) > 1 else FICHIER_BDIFF)
mdf = lire_mdf(sys.argv[2:] if len(sys.argv) > 2 else FICHIERS_MDF)

# ------------------------------------------------ Table 1 : département x jour
par_jour = (feux.groupby(["dep", "jour"])
                .agg(nb_feux=("Numéro", "size"),
                     surface_m2=("Surface parcourue (m2)", "sum"))
                .reset_index())
jours = mdf.merge(par_jour, on=["dep", "jour"], how="left")
jours[["nb_feux", "surface_m2"]] = jours[["nb_feux", "surface_m2"]].fillna(0).astype(int)
jours["feu"] = jours["nb_feux"] > 0
jours.to_csv("jours_dep.csv", index=False, encoding="utf-8")

# ------------------------------------------------ Table 2 : un feu + son niveau
feux_niv = feux.merge(mdf, on=["dep", "jour"], how="left")
feux_niv.to_csv("feux_niveau.csv", index=False, encoding="utf-8")

# ------------------------------------------------ Contrôles de la jointure
print("=== Météo des forêts")
print("Période :", mdf["jour"].min().date(), "->", mdf["jour"].max().date())
print("Jours par département :", mdf.groupby("dep").size().to_dict())

print("\n=== Feux BDIFF sur les années de l'indice")
annees = mdf["jour"].dt.year.unique()
f = feux_niv[feux_niv["jour"].dt.year.isin(annees)]
print("Feux :", len(f), "| avec un niveau :", f["niveau_j1"].notna().sum(),
      "| sans niveau (hors saison) :", f["niveau_j1"].isna().sum())
print("Feux sans niveau, par mois :",
      f[f["niveau_j1"].isna()]["jour"].dt.month.value_counts().sort_index().to_dict())

# Contrôle : aucun feu perdu ni dupliqué dans la jointure
total_joint = jours["nb_feux"].sum()
total_saison = f["niveau_j1"].notna().sum()
print("Contrôle feux joints :", total_joint, "=", total_saison,
      "->", "OK" if total_joint == total_saison else "ÉCART")

print("\n=== Jours et feux par niveau, Seine-et-Marne")
j77 = jours[jours["dep"] == "77"]
print(j77.groupby("niveau_j1").agg(jours=("feu", "size"),
                                   jours_avec_feu=("feu", "sum"),
                                   feux=("nb_feux", "sum")))

print("\n=== Jours et feux par niveau, tous départements")
print(pd.crosstab(jours["dep"], jours["niveau_j1"], values=jours["nb_feux"],
                  aggfunc="sum", margins=True).fillna(0).astype(int))