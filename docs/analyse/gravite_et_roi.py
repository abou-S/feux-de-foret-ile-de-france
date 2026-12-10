"""Chiffres de référence du pitch « Régler le dispositif sur la gravité » (Seine-et-Marne).

Usage (depuis la racine du dépôt, après `python -m pipeline`) :
    python docs/analyse/gravite_et_roi.py

Lit uniquement les CSV gold (data/gold/csv/). Chaque chiffre affiché est cité dans
kpi/05_objectifs_smart_et_roi.md et doit être retrouvé par le tableau de bord Power BI
(dashboard/README.md, section « Valeurs de contrôle »).
"""
import sys
from math import comb
from pathlib import Path

import numpy as np
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")
GOLD = Path(__file__).resolve().parents[2] / "data" / "gold" / "csv"

# Seuils EFFIS du FWI (classes modéré, élevé, très élevé)
VIGILANCE, RENFORT, EXTREME = 11.2, 21.3, 38.0
GRAVE_M2 = 1_000  # un feu « grave » : 1 000 m² ou plus

# Hypothèses du ROI (annexe du pitch, valeurs centrales)
COUT_JOUR_RENFORT = 1_800      # € : un groupe feux de forêt de 12 h à 19 h
COUT_JOUR_COMPLET = 3_000      # € : la même journée de renfort, sur 24 h
SURCOUT_JOUR_EXTREME = 5_000   # € : second groupe et guet, en plus du renfort (≈ 7 000 € la journée)
VALEUR_HA = 20_000             # € par hectare brûlé
COUT_CATASTROPHE = 50e6        # € : un feu comme juillet 2026
PERIODE_RETOUR = 30            # ans : une catastrophe tous les 30 ans
EFFET_SURFACE = 0.50           # le renfort divise par 2 la surface des feux qu'il couvre
EFFET_RISQUE_R1 = 0.10         # le renfort retire 10 % du risque de catastrophe
EFFET_RISQUE_R2 = 0.20         # le palier extrême en retire 20 % (fourchette 10 à 30 %)


def lire(nom, **kw):
    return pd.read_csv(GOLD / f"{nom}.csv", sep=";", decimal=",", encoding="utf-8-sig", **kw)


def pct(x):
    return f"{x:.0%}"


feux = lire("feux_de_foret", dtype={"code_insee": str, "code_departement": str}, parse_dates=["date"])
feux = feux[feux["code_departement"] == "77"].copy()
feux["grave"] = feux["surface_m2"] >= GRAVE_M2
feux["creneau"] = pd.cut(feux["heure_alerte"], [-1, 12, 17, 23], labels=["Matin (0 h-13 h)", "Après-midi (13 h-18 h)", "Soir (18 h-24 h)"])
jours = lire("suivi_journalier_departement", dtype={"code_departement": str}, parse_dates=["date"])
jours = jours[jours["code_departement"] == "77"].copy()
jours["annee"] = jours["date"].dt.year

total_m2 = feux["surface_m2"].sum()
print(f"Feux du 77, 2016-2025 : {len(feux)} feux, {total_m2 / 1e4:.1f} ha brûlés")

print("\n=== Q1 · La gravité est-elle concentrée ?")
s = feux["surface_m2"].sort_values(ascending=False)
top = round(len(s) * 0.10)
print(f"  10 % des feux ({top}) = {pct(s.head(top).sum() / total_m2)} de la surface")
g = feux[feux["grave"]]
print(f"  feux >= 1 000 m² : {len(g)} ({pct(len(g) / len(feux))} des feux), {pct(g['surface_m2'].sum() / total_m2)} de la surface")

print("\n=== Q2 · Quand partent les feux graves ?")
for c, d in feux.groupby("creneau", observed=True):
    print(f"  {c:24} {len(d):3} feux, dont {d['grave'].sum():3} graves = {pct(d['grave'].mean())} "
          f"| {pct(d['surface_m2'].sum() / total_m2)} de la surface")
apm = feux["creneau"] == "Après-midi (13 h-18 h)"
print(f"  part des feux graves partis l'après-midi : {pct(apm[feux['grave']].mean())} "
      f"(petits feux : {pct(apm[~feux['grave']].mean())})")
fb = feux["code_insee"] == "77186"
print(f"  part de Fontainebleau : {pct(fb[feux['grave']].mean())} des feux graves, {pct(fb[~feux['grave']].mean())} des petits")
print(f"  cause connue : {pct(feux.loc[feux['grave'], 'cause'].notna().mean())} des feux graves, "
      f"{pct(feux['cause'].notna().mean())} de tous les feux")

print("\n=== Q3 · À partir de quel FWI renforcer ? (2022-2025, FWI max du jour dans le 77)")
fx = feux[feux["fwi_max_departement"].notna()]
j = jours[jours["fwi_max"].notna()]
annees_feux = sorted(fx["date"].dt.year.unique())
j_hist = j[j["annee"].isin(annees_feux)]
s_fx = fx["surface_m2"].sum()
print(f"  {len(fx)} feux, {s_fx / 1e4:.2f} ha, années {annees_feux[0]}-{annees_feux[-1]}")
print("  seuil | jours/an | jours 2026 | part de la surface couverte")
for seuil in (VIGILANCE, RENFORT, EXTREME):
    n = (j_hist["fwi_max"] >= seuil).sum() / len(annees_feux)
    n26 = ((j["annee"] == 2026) & (j["fwi_max"] >= seuil)).sum()
    print(f"  {seuil:5} | {n:8.1f} | {n26:10} | {pct(fx.loc[fx['fwi_max_departement'] >= seuil, 'surface_m2'].sum() / s_fx)}")
apm_fx = fx["heure_alerte"].between(13, 17) & (fx["fwi_max_departement"] >= RENFORT)
print(f"  FWI >= {RENFORT} ET 13 h-18 h : {apm_fx.sum()} feux, {pct(fx.loc[apm_fx, 'surface_m2'].sum() / s_fx)} de la surface, "
      f"≈ {(j_hist['fwi_max'] >= RENFORT).sum() / len(annees_feux) * 5:.0f} heures par an")
print(f"  Météo des forêts >= 2 (étés 2024-2025) : "
      f"{pct(fx.loc[(fx['niveau_mdf_j1'] >= 2), 'surface_m2'].sum() / fx.loc[fx['niveau_mdf_j1'].notna(), 'surface_m2'].sum())} "
      f"de la surface des jours où le niveau est publié")

print("\n=== Jours de renfort et d'extrême par an (budget)")
par_an = j.groupby("annee")["fwi_max"].agg(renfort=lambda x: (x >= RENFORT).sum(), extreme=lambda x: (x >= EXTREME).sum(),
                                            vigilance=lambda x: ((x >= VIGILANCE) & (x < RENFORT)).sum())
print(par_an.to_string())
moy = par_an.mean()
print(f"  moyenne {par_an.index.min()}-{par_an.index.max()} : vigilance {moy['vigilance']:.0f}, renfort {moy['renfort']:.0f}, "
      f"extrême {moy['extreme']:.0f} (dernier jour disponible : {j['date'].max():%d/%m/%Y})")

print("\n=== Q4 · ROI des recommandations (année moyenne)")
perte_ordinaire = total_m2 / 1e4 / 10 * VALEUR_HA            # 10 ans de BDIFF
perte_catastrophe = COUT_CATASTROPHE / PERIODE_RETOUR
part_renfort = fx.loc[fx["fwi_max_departement"] >= RENFORT, "surface_m2"].sum() / s_fx
part_vigilance = fx.loc[fx["fwi_max_departement"].between(VIGILANCE, RENFORT, inclusive="left"), "surface_m2"].sum() / s_fx

cout_r1 = moy["renfort"] * COUT_JOUR_RENFORT
evite_r1 = perte_ordinaire * part_renfort * EFFET_SURFACE + perte_catastrophe * EFFET_RISQUE_R1
cout_r2 = moy["extreme"] * SURCOUT_JOUR_EXTREME
evite_r2 = perte_catastrophe * EFFET_RISQUE_R2
cout_r3 = moy["vigilance"] * COUT_JOUR_COMPLET
evite_r3 = perte_ordinaire * part_vigilance * EFFET_SURFACE
print(f"  pertes attendues : feux ordinaires {perte_ordinaire / 1e3:.0f} k€/an, catastrophe {perte_catastrophe / 1e6:.2f} M€/an")
print(f"  R1 renfort l'après-midi : coût {cout_r1 / 1e3:.0f} k€, évite {evite_r1 / 1e3:.0f} k€, 1 € -> {evite_r1 / cout_r1:.1f} €")
print(f"  R2 jour extrême        : coût {cout_r2 / 1e3:.0f} k€, évite {evite_r2 / 1e3:.0f} k€, 1 € -> {evite_r2 / cout_r2:.1f} €")
print(f"  R1 + R2                : coût {(cout_r1 + cout_r2) / 1e3:.0f} k€, évite {(evite_r1 + evite_r2) / 1e3:.0f} k€, "
      f"1 € -> {(evite_r1 + evite_r2) / (cout_r1 + cout_r2):.1f} €")
print(f"  R3 (renforcer aussi entre {VIGILANCE} et {RENFORT}) : coûterait {cout_r3 / 1e3:.0f} k€ pour {evite_r3 / 1e3:.0f} k€ évités "
      f"(1 € -> {evite_r3 / cout_r3:.2f} €) ; ne pas le faire économise {(cout_r3 - evite_r3) / 1e3:.0f} k€/an")
n26 = par_an.loc[2026]
print(f"  coût dans une année comme 2026 : {(n26['renfort'] * COUT_JOUR_RENFORT + n26['extreme'] * SURCOUT_JOUR_EXTREME) / 1e3:.0f} k€")

print("\n=== Valeurs de départ des objectifs SMART (kpi/objectifs.md, section 3)")
rng = np.random.default_rng(42)


def binom_cdf(k, n, p):
    """Probabilité d'avoir k succès ou moins sur n tirages."""
    return sum(comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(k + 1))


def part_par_hasard(surfaces, couverts, cible, n_feux=25, tirages=20_000, plancher_m2=10_000):
    """Part des saisons tirées au sort (n_feux feux, au moins plancher_m2 brûlés) qui atteignent la cible."""
    parts = []
    for _ in range(tirages):
        i = rng.integers(0, len(surfaces), n_feux)
        s = surfaces[i]
        if s.sum() >= plancher_m2:
            parts.append((s * couverts[i]).sum() / s.sum())
    parts = np.array(parts)
    return (parts >= cible).mean(), parts.max()


# A : part de la surface partie un jour de renfort, toute la saison
ref = feux[feux["date"].dt.year.isin([2024, 2025])]
ref_mdf = ref["niveau_mdf_j1"] >= 2
print(f"  A : référence Météo des forêts >= 2 (2024-2025, {len(ref)} feux) : "
      f"{ref.loc[ref_mdf, 'surface_m2'].sum():.0f} / {ref['surface_m2'].sum():.0f} m² = "
      f"{ref.loc[ref_mdf, 'surface_m2'].sum() / ref['surface_m2'].sum():.1%} ; mêmes feux au FWI >= {RENFORT} : "
      f"{pct(ref.loc[ref['fwi_max_departement'] >= RENFORT, 'surface_m2'].sum() / ref['surface_m2'].sum())}")
renfort_fx = fx["fwi_max_departement"] >= RENFORT
part_a = fx[renfort_fx].groupby(fx["date"].dt.year)["surface_m2"].sum() / fx.groupby(fx["date"].dt.year)["surface_m2"].sum()
print(f"      FWI >= {RENFORT} par année : { {int(a): pct(v) for a, v in part_a.fillna(0).items()} }")
p_mdf, max_mdf = part_par_hasard(ref["surface_m2"].values, ref_mdf.values, 0.60)
p_fwi, _ = part_par_hasard(fx["surface_m2"].values, renfort_fx.values, 0.60)
print(f"      cible 60 % par hasard : ancien déclenchement {pct(p_mdf)} (part max {pct(max_mdf)}) ; FWI {pct(p_fwi)}")

# B : part des feux de l'après-midi à risque qui deviennent graves
b = fx[apm_fx]
hors = fx[renfort_fx & ~fx["heure_alerte"].between(13, 17)]
p_b = b["grave"].mean()
print(f"  B : {b['grave'].sum()} / {len(b)} = {pct(p_b)} ; hors créneau : {hors['grave'].sum()} / {len(hors)} = {pct(hors['grave'].mean())}")
print(f"      par année : { {int(a): f'{d.grave.sum()}/{len(d)}' for a, d in b.groupby(b['date'].dt.year)} }")
for cible in (0.25, 0.20, 0.15):
    risques = [binom_cdf(int(cible * n + 1e-9), n, p_b) for n in range(10, 23)]
    print(f"      cible {cible:.0%} : atteinte par hasard {pct(min(risques))} à {max(risques):.1%} de 10 à 22 feux")

# C : part des jours extrêmes où un feu devient grave
jours_ext = j_hist.loc[j_hist["fwi_max"] >= EXTREME, "date"].dt.normalize()
graves_ext = fx.loc[(fx["fwi_max_departement"] >= EXTREME) & fx["grave"], "date"].dt.normalize().unique()
p_c = len(graves_ext) / len(jours_ext)
print(f"  C : {len(graves_ext)} jours avec un feu grave sur {len(jours_ext)} jours extrêmes = {pct(p_c)} "
      f"({', '.join(f'{d:%d/%m/%Y}' for d in sorted(graves_ext))})")
print(f"      0 jour par hasard : { {n: f'{(1 - p_c) ** n:.1%}' for n in (10, 15, 20)} }")
surf_jour = fx[fx["fwi_max_departement"] >= EXTREME].groupby(fx["date"].dt.normalize())["surface_m2"].sum()
vals = np.array([surf_jour.get(d, 0) for d in jours_ext])
moy = np.array([vals[rng.integers(0, len(vals), 20)].mean() for _ in range(20_000)])
print(f"      (écarté) surface par jour extrême : {vals.mean():.0f} m² ; deux plus gros jours = {pct(np.sort(vals)[-2:].sum() / vals.sum())} ; "
      f"cible 1 900 m² atteinte par hasard sur 20 jours : {pct((moy <= 1900).mean())}")

jr = j_hist.assign(renfort=j_hist["fwi_max"] >= RENFORT).groupby("annee")["renfort"].sum()
sr = fx[apm_fx].groupby(fx["date"].dt.year)["surface_m2"].sum().reindex(jr.index, fill_value=0)
print(f"  (contexte) surface par après-midi de renfort : {sr.sum() / jr.sum():.0f} m² ; "
      f"par année : { {int(a): int(v) for a, v in (sr / jr).round(0).items()} }")
print(f"  (contexte) plus gros feu 2016-2025 = {feux['surface_m2'].max() / 1e4:.1f} ha ; "
      f"coût du dispositif, année moyenne ≈ {(cout_r1 + cout_r2) / 1e3:.0f} k€")
