"""
Streudiagramm: Kaufwert für baureifes Land 2024 vs. Entfernung zu München,
mit Spearman-Rangkorrelation.

Aufruf:
    python streudiagramm_preis_entfernung.py kaufwerte_bauland_kreise.csv distance.csv

Eingaben:
  kaufwerte_bauland_kreise.csv  – aus extract_kaufwerte.py (Landesamt für Statistik, M1602C)
  distance.csv                  – aus QGIS: Kreisschlüssel (SCH) und Entfernung dist_muc_km
Ergebnis: streudiagramm_preis_entfernung_2024.png
"""
import sys

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import FixedLocator, NullLocator
from scipy.stats import spearmanr

kaufwerte = pd.read_csv(sys.argv[1], dtype={"kreisschluessel": str})
distanz = pd.read_csv(sys.argv[2], dtype={"SCH": str})

# 1) Daten 2024 mit der Entfernung verknüpfen (1:1 über den Kreisschlüssel)
d = kaufwerte[kaufwerte.jahr == 2024].merge(
    distanz[["SCH", "dist_muc_km"]], left_on="kreisschluessel", right_on="SCH")

# 2) Kreise ohne Kaufwert ausschließen (Bayreuth, Stadt: 2024 keine Kauffälle)
d = d.dropna(subset=["baureif_eur_m2"])

# 3) Spearman-Rangkorrelation: robust gegen schiefe Verteilung und Ausreißer,
#    misst einen monotonen (nicht nur linearen) Zusammenhang
rho_alle, p_alle = spearmanr(d.dist_muc_km, d.baureif_eur_m2)
lk = d[d.typ == "Landkreis"]
st = d[d.typ == "Kreisfreie Stadt"]
rho_lk, p_lk = spearmanr(lk.dist_muc_km, lk.baureif_eur_m2)
rho_st, p_st = spearmanr(st.dist_muc_km, st.baureif_eur_m2)
print(f"Spearman alle Kreise: rho = {rho_alle:.2f}, p = {p_alle:.1e}, n = {len(d)}")
print(f"Spearman Landkreise:  rho = {rho_lk:.2f}, p = {p_lk:.1e}, n = {len(lk)}")
print(f"Spearman kreisfreie Städte: rho = {rho_st:.2f}, p = {p_st:.1e}, n = {len(st)}")

de = lambda x: f"{x:.2f}".replace(".", ",").replace("-", "−")   # deutsche Schreibweise

# 4) Diagramm
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
fig, ax = plt.subplots(figsize=(7.2, 4.6))
ax.scatter(lk.dist_muc_km, lk.baureif_eur_m2, s=26, color="#7A7A7A", alpha=0.75, lw=0,
           label=f"Landkreis (n = {len(lk)})")
ax.scatter(st.dist_muc_km, st.baureif_eur_m2, s=34, marker="^", facecolor="white",
           edgecolor="#4D4D4D", lw=0.9, label=f"Kreisfreie Stadt (n = {len(st)})")
sta = d[d.kreisschluessel == "09188"].iloc[0]
ax.scatter([sta.dist_muc_km], [sta.baureif_eur_m2], s=60, color="#D95F02", edgecolor="black", lw=0.6, zorder=4,
           label="Landkreis Starnberg")

# logarithmische y-Achse: Preise reichen von 33 bis 2.136 €/m²
ax.set_yscale("log")
ticks = [50, 100, 200, 500, 1000, 2000]
ax.yaxis.set_major_locator(FixedLocator(ticks))
ax.yaxis.set_minor_locator(NullLocator())
ax.set_yticklabels([f"{t:,}".replace(",", ".") for t in ticks])
ax.set_ylim(25, 3200)
ax.set_xlim(-8, 280)
ax.set_xlabel("Entfernung zu München (km, Luftlinie zwischen Kreismittelpunkten)")
ax.set_ylabel("Kaufwert baureifes Land (€/m², log)")
ax.set_title("Bauland wird mit der Entfernung zu München günstiger", loc="left")


def beschriften(schluessel, text, dx, dy, farbe="black"):
    z = d[d.kreisschluessel == schluessel].iloc[0]
    ax.annotate(text, (z.dist_muc_km, z.baureif_eur_m2), xytext=(dx, dy), textcoords="offset points",
                fontsize=8, color=farbe, va="center",
                arrowprops=dict(arrowstyle="-", lw=0.6, color="#4D4D4D", shrinkA=0, shrinkB=3))


beschriften("09162", "München (Stadt) 2.136 €/m²", 22, 14)
beschriften("09184", "München (Landkreis) 1.615 €/m²", 40, 5)
beschriften("09188", "Starnberg 1.428 €/m²", 40, 0, farbe="#A84802")
beschriften("09764", "Memmingen (Stadt) 33 €/m²", 18, 0)

ax.legend(loc="lower left", frameon=False, fontsize=9)
ax.text(0.68, 0.99, f"Spearman ρ\n{de(rho_alle)}  alle Kreise (n = {len(d)})\n"
        f"{de(rho_lk)}  nur Landkreise (n = {len(lk)})\n{de(rho_st)}  nur kreisfreie Städte (n = {len(st)})",
        transform=ax.transAxes, ha="left", va="top", fontsize=8)
fig.savefig("streudiagramm_preis_entfernung_2024.png", dpi=300, bbox_inches="tight")
