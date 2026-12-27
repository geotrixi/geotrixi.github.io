"""
Kaufwerte für Bauland in Bayern – Tabelle 2 (nach kreisfreien Städten und Landkreisen)
aus den Statistischen Berichten M1602C des Bayerischen Landesamts für Statistik
in eine CSV-Datei überführen.

Aufruf:
    python extract_kaufwerte.py M1602C_202200.pdf M1602C_2024000.pdf

Ergebnis: kaufwerte_bauland_kreise.csv (eine Zeile je Kreis und Jahr)

Quelle: Bayerisches Landesamt für Statistik, Statistische Berichte M1602C
("Vervielfältigung und Verbreitung, auch auszugsweise, mit Quellenangabe gestattet.")
"""
import re
import sys

import pandas as pd
import pdfplumber

# Rechte Kanten (x in pt) der 8 Zahlenspalten von Tabelle 2.
# Die Zahlen stehen rechtsbündig; Tausender sind durch Leerzeichen getrennt
# ("22 404"), deshalb werden Wörter über ihre Position einer Spalte zugeordnet
# und nicht über Leerzeichen getrennt.
SPALTEN_KANTEN = [239.5, 285.0, 330.5, 376.1, 421.6, 467.2, 512.7, 558.2]
SPALTEN = [
    "bauland_kauffaelle", "bauland_flaeche_1000m2", "bauland_kaufsumme_1000eur", "bauland_eur_m2",
    "baureif_kauffaelle", "baureif_flaeche_1000m2", "baureif_kaufsumme_1000eur", "baureif_eur_m2",
]
REGBEZ = {"1": "Oberbayern", "2": "Niederbayern", "3": "Oberpfalz", "4": "Oberfranken",
          "5": "Mittelfranken", "6": "Unterfranken", "7": "Schwaben"}


def zahl(text):
    """'1 224,72' -> 1224.72 ; '.' (geheim) -> None ; '-' (nichts) -> 0"""
    text = text.replace(" ", "")
    if text in (".", "·"):
        return None          # Zahlenwert geheim gehalten
    if text in ("-", "–"):
        return 0.0           # nichts vorhanden
    return float(text.replace(".", "").replace(",", "."))


def zeile_lesen(woerter, top):
    """Zahlen einer Tabellenzeile den 8 Spalten zuordnen."""
    toks = sorted([w for w in woerter if abs(w["top"] - top) < 2 and w["x0"] > 200],
                  key=lambda w: w["x0"])
    # 1) Wörter, die dicht beieinander stehen, gehören zu einer Zahl ("1" + "224,72")
    gruppen = []
    for w in toks:
        if gruppen and w["x0"] - gruppen[-1][-1]["x1"] < 4:
            gruppen[-1].append(w)
        else:
            gruppen.append([w])
    # 2) jede Zahl über ihre rechte Kante der nächstgelegenen Spalte zuordnen
    werte = [""] * 8
    for g in gruppen:
        i = min(range(8), key=lambda k: abs(g[-1]["x1"] - SPALTEN_KANTEN[k]))
        werte[i] = " ".join(w["text"] for w in g)
    return werte


def jahr_aus(pdf):
    text = pdf.pages[0].extract_text()
    return int(re.search(r"in Bayern (\d{4})", text).group(1))


def tabelle2(pfad):
    rows = []
    with pdfplumber.open(pfad) as pdf:
        jahr = jahr_aus(pdf)
        for seite in pdf.pages[7:10]:          # Tabelle 2 steht auf den Seiten 8–10
            woerter = seite.extract_words()
            for w in woerter:
                if w["x0"] < 70 and re.fullmatch(r"[1-7]\d\d", w["text"]):
                    schl = w["text"]
                    name = " ".join(x["text"] for x in sorted(woerter, key=lambda x: x["x0"])
                                    if abs(x["top"] - w["top"]) < 2 and 70 < x["x0"] < 200
                                    and not set(x["text"]) <= {"."})
                    werte = zeile_lesen(woerter, w["top"])
                    rows.append({
                        "jahr": jahr,
                        "kreisschluessel": "09" + schl,      # AGS-Kreisschlüssel (Bayern = 09)
                        "kreis": name.rstrip(". "),
                        "typ": "Kreisfreie Stadt" if int(schl[1:]) < 70 else "Landkreis",
                        "regierungsbezirk": REGBEZ[schl[0]],
                        **{s: zahl(v) if v else None for s, v in zip(SPALTEN, werte)},
                    })
    return pd.DataFrame(rows)


if __name__ == "__main__":
    df = pd.concat([tabelle2(p) for p in sys.argv[1:]], ignore_index=True)
    # Ohne Kauffälle gibt es keinen Durchschnittspreis (nicht 0 €/m²)
    for teil in ("bauland", "baureif"):
        df.loc[df[f"{teil}_kauffaelle"] == 0, f"{teil}_eur_m2"] = None
    df = df.sort_values(["jahr", "kreisschluessel"])
    df.to_csv("kaufwerte_bauland_kreise.csv", index=False, encoding="utf-8")
    print(df.groupby("jahr").size().rename("Kreise je Jahr"))
