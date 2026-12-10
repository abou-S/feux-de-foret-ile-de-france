"""Chiffres de référence du pitch « Régler le dispositif sur la gravité » (Seine-et-Marne).

Usage (depuis la racine du dépôt, après `python -m pipeline`) :
    python docs/analyse/gravite_et_roi.py

Lit uniquement les CSV gold (data/gold/csv/). Chaque chiffre affiché est cité dans
kpi/05_objectifs_smart_et_roi.md et doit être retrouvé par le tableau de bord Power BI
(dashboard/README.md, section « Valeurs de contrôle »).
"""
import sys
from pathlib import Path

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

print("\n=== Valeurs de départ des objectifs SMART")
jr = j_hist.assign(renfort=j_hist["fwi_max"] >= RENFORT).groupby("annee")["renfort"].sum()
sr = fx[apm_fx].groupby(fx["date"].dt.year)["surface_m2"].sum().reindex(jr.index, fill_value=0)
print(f"  O1 : {sr.sum():.0f} m² brûlés en {jr.sum()} après-midi de renfort = {sr.sum() / jr.sum():.0f} m² par après-midi "
      f"(cible : 400) ; par année : { {int(a): int(v) for a, v in (sr / jr).round(0).items()} }")
d = feux[apm]
print(f"  (écarté) part de feux graves l'après-midi : {pct(d['grave'].mean())} sur 2016-2025, "
      f"mais { {int(a): pct(v) for a, v in d.groupby(d['date'].dt.year)['grave'].mean().items()} }")
print(f"  O2 : plus gros feu 2016-2025 = {feux['surface_m2'].max() / 1e4:.1f} ha ; feux > 50 ha : {(feux['surface_m2'] > 500_000).sum()}")
print(f"  O3 : budget année moyenne ≈ {(cout_r1 + cout_r2) / 1e3:.0f} k€")
