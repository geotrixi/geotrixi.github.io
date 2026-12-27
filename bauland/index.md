---
layout: default
lang: de
title: "Baulandpreise in Bayern 2022–2024"
description: "Zwei Karten und eine statistische Auswertung nach kreisfreien Städten und Landkreisen"
permalink: /bauland/
---

[← Zurück zur Übersicht](/#projects)

Wo ist baureifes Land in Bayern teuer, welche Rolle spielt die Entfernung zu München, und wie hat sich die Zahl der Verkäufe verändert? Grundlage sind die Statistischen Berichte des Bayerischen Landesamts für Statistik für alle 96 kreisfreien Städte und Landkreise.

**Ergebnisse in Kürze**

- **Preis:** 2024 kostete baureifes Land im Landesdurchschnitt 380,85 €/m². Am höchsten waren die Werte in der Stadt München (2.136 €/m²), im Landkreis München (1.615 €/m²) und im Landkreis Starnberg (1.428 €/m²).
- **Entfernung:** Je weiter ein Kreis von München entfernt ist, desto niedriger ist in der Regel der Kaufwert (Spearman ρ = −0,62).
- **Markt:** Die Zahl der Kauffälle ging von 11.024 im Jahr 2022 auf 8.078 im Jahr 2024 zurück (−26,7 %).

## 1. Wo ist Bauland teuer?

<a href="/downloads/bauland/Karte_Kaufwerte_Bauland_Bayern_2024.pdf"><img src="/img/bauland/karte_kaufwerte_2024.png" alt="Karte: Durchschnittliche Kaufwerte für baureifes Land in Bayern 2024 nach Kreisen. Die höchsten Werte liegen in und um München, die niedrigsten im Norden und Osten Bayerns."></a>

Die höchsten Kaufwerte liegen in und um München. Auch Nürnberg, Regensburg und Rosenheim überschreiten 1.000 €/m². Unter 100 €/m² liegen vor allem Kreise im Norden und Osten Bayerns. Für die Stadt Bayreuth gab es 2024 keine Kauffälle.

[Karte als PDF](/downloads/bauland/Karte_Kaufwerte_Bauland_Bayern_2024.pdf)

## 2. Welche Rolle spielt die Entfernung zu München?

<a href="/img/bauland/streudiagramm_preis_entfernung_2024.png"><img src="/img/bauland/streudiagramm_preis_entfernung_2024.png" alt="Streudiagramm: Kaufwert für baureifes Land 2024 und Entfernung zu München für 95 Kreise. Der Kaufwert sinkt mit der Entfernung, kreisfreie Städte liegen meist über den Landkreisen."></a>

Zwischen Entfernung und Kaufwert besteht ein deutlicher negativer Zusammenhang:

| Gruppe | Anzahl | Spearman ρ |
|---|---|---|
| Alle Kreise | 95 | −0,62 |
| Nur Landkreise | 71 | −0,76 |
| Nur kreisfreie Städte | 24 | −0,53 |

Kreisfreie Städte liegen bei gleicher Entfernung meist über den Landkreisen. Regionale Zentren wie Nürnberg oder Regensburg haben also ein eigenes Preisniveau.

**Warum Spearman?** Die Kaufwerte sind stark rechtsschief verteilt, der Zusammenhang ist nicht linear und München ist ein Ausreißer. Die Rangkorrelation nach Spearman vergleicht nur die Reihenfolge der Werte und ist dagegen robust. Ohne die Kreise mit weniger als 20 Kauffällen ergibt sich ein ähnliches Bild (ρ = −0,66).

Das Ergebnis zeigt einen Zusammenhang, keine Ursache: Rund um München unterscheiden sich zum Beispiel auch Arbeitsmarkt und Einkommen vom übrigen Bayern.

## 3. Wie hat sich der Markt verändert?

<a href="/downloads/bauland/Karte_Kauffaelle_Bauland_Bayern_2022-2024.pdf"><img src="/img/bauland/karte_kauffaelle_2022_2024.png" alt="Karte: Veränderung der Kauffälle für baureifes Land in Bayern von 2022 bis 2024 nach Kreisen. In den meisten Kreisen ging die Zahl zurück."></a>

In 74 von 96 Kreisen wurden 2024 weniger baureife Grundstücke verkauft als 2022. Der Landkreis Starnberg ist eine Ausnahme: Hier stieg die Zahl von 18 auf 37. Wegen der kleinen Ausgangszahl ist der Prozentwert (+106 %) aber wenig aussagekräftig.

Die Karte zeigt bewusst die Zahl der Verkäufe und nicht die Preisänderung. Durchschnittliche Kaufwerte hängen davon ab, welche Grundstücke in einem Jahr verkauft werden, und sind zwischen zwei Jahren nur eingeschränkt vergleichbar.

[Karte als PDF](/downloads/bauland/Karte_Kauffaelle_Bauland_Bayern_2022-2024.pdf)

## Vorgehen

1. **Daten übernehmen:** Tabellen aus zwei PDF-Berichten mit Python in eine CSV-Datei überführt und mit den Summen im Bericht abgeglichen.
2. **Karten erstellen:** Daten in QGIS über den Kreisschlüssel mit den Kreisgrenzen verknüpft, klassifiziert und als Layout ausgegeben.
3. **Entfernung berechnen:** Luftlinie zwischen den Kreismittelpunkten (Zentroiden) in QGIS.
4. **Zusammenhang prüfen:** Rangkorrelation und Streudiagramm in Python.

## Grenzen der Auswertung

- **Kaufwerte sind keine Bodenrichtwerte.** Sie sind nach Fläche gewichtete Durchschnitte der tatsächlichen Verkäufe eines Jahres.
- **Kleine Fallzahlen:** Kreise mit weniger als 20 Kauffällen sind schraffiert. Die Grenze ist eine eigene Festlegung, kein amtlicher Wert.
- **Luftlinie:** Die Entfernung zwischen Kreismittelpunkten sagt nichts über die tatsächliche Fahrzeit aus.

## Daten und Dateien

- Daten als CSV: [Kaufwerte nach Kreisen](/downloads/bauland/kaufwerte_bauland_kreise.csv), [Veränderung der Kauffälle](/downloads/bauland/kauffaelle_veraenderung_2022_2024.csv), [Entfernung zu München](/downloads/bauland/distance.csv)
- Python-Skripte, mit KI-Unterstützung erstellt: [Tabellen auslesen](/downloads/bauland/extract_kaufwerte.py), [Streudiagramm und Korrelation](/downloads/bauland/streudiagramm_preis_entfernung.py)

<small>
<b>Tools</b>: QGIS, Python (pdfplumber, pandas, SciPy, Matplotlib)<br>
<b>Datenquellen</b>: Bayerisches Landesamt für Statistik, Statistische Berichte M1602C (2022 und 2024). Verwaltungsgrenzen: © GeoBasis-DE / <a href="https://www.bkg.bund.de">BKG</a> (2026) <a href="https://www.govdata.de/dl-de/by-2-0">dl-de/by-2-0</a>, DLM1000, Stand 31.12.2024 (Daten bearbeitet)
</small>
