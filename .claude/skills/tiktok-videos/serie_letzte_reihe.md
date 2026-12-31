# Serie „Die letzte Reihe“ (vor jeder neuen Folge lesen)

**Auftrag des Nutzers (31.12.2026):** Es kommen noch rund 30 Teile. Immer dieselben Figuren und dieselbe Klasse. Zuerst noch ein paar Teile mit den Petzen, danach andere Situationen.

## Fest, nie ändern
- Titel „DIE LETZTE REIHE“, Klasse **9a**, dasselbe Klassenzimmer (Knete-Look aus `engine/js/reihe_fig.js`).
- Aussehen der fünf: `engine/js/figuren.js`. Alle fünf sind 18.
- Maßgeblich ist die Fassung mit Marco und Kroko (`reihe_fig.js`), nicht die ältere `reihe1.js` mit Norbert und Detlef.

| Figur | Kürzel | Art | Sitz (von links im Bild) |
|---|---|---|---|
| Leonid | L | der Dicke, Albaner, baut die großen Sachen, „Hadi lan!“ | 1 |
| Mert | M | Wortführer, Schnauzer, Goldkette, „Digga“, „AMK“ | 2 |
| Viktor | F | Serbe, schaut böse, gibt das Kommando | 3 |
| Finn | V | blond, blass, entspannt, „Juckt uns nicht, lan!“ | 4 |
| Utku | U | dünner Schnurrbart, Übergangsjacke, denkt sich die Aktionen aus, „Yeter lan!“ | 5 |

- Petzen in der ersten Reihe: **Kroko** (K, grüner Pulli mit Krokodil, schwarze Brille) und **Marco** (A, Hemd, rote Fliege, rote Brille). Zähler „HEUTE GEPETZT“.
- Lehrer: **Herr Brandt** (T). Mann im Anzug an der Tür (D).
- Erzähler (E): einer aus der letzten Reihe, sagt „wir“.

## Sprache
- Kräftig, frech, oft „lan“, „Bruder“, „Digga“. AMK ausgesprochen, kein Piep.
- Wunschstimme der fünf: „Asozial (Proll)“ des Nutzers bei ElevenLabs, je Figur leicht andere Tonhöhe. Guthaben war am 31.12.2026 leer.
- Kein Klonen fremder Stimmen aus Videos.

## Aufbau einer Folge
- 61–90 s, Titel und Teilnummer sofort im ersten Bild, Schluss offen mit Frage und nächster Teilnummer.
- Neue Folge aus `reihe_fig.js` ableiten: Raum, Figuren und `held()` behalten, nur Zeilen, Schnitte und `spiel()` neu.

## Folgen
| Teil | Inhalt | Ende | Stand |
|---|---|---|---|
| 1 | Die zwei petzen, Papierkugeln, Beweisfotos mit der Selfiekamera, Riesenkugel trifft Herrn Brandt | Der Mann im Anzug: „Letzte Reihe. Mitkommen.“ | fertig, Dateien in `engine/reihe_teil1/` |
| 2 | schließt direkt an: Kommen sie da wieder raus? | offen | PAUSE auf Wunsch des Nutzers (31.12.2026), erst auf Zuruf weitermachen |

## Offen: Stimmen der Jungs in Teil 1
Der Nutzer will zuerst die Stimmen ändern (Vorbild: TikTok mit der Krähe). Weg: seine Stimme „Asozial (Proll)“ (`lryn0e97z3VQnqVPuKAg`, Modell `eleven_v4`). Neu aufzunehmen, rund 200 Zeichen:
- V: Juckt uns nicht, lan!
- U: Yeter lan! Operation Papierkugel!
- L: Macht die nass! Dann fliegen die besser. / Hadi lan! Die habe ich die ganze Nacht geknetet.
- F: Drei, zwei, eins, Feuer! / Und die hier ist fürs Petzen!
- M: AMK! (zweimal, ersetzt die Behelfsaufnahme)
Zeiten in `engine/reihe_teil1/zeiten.json` beibehalten, dann reicht der Tausch von Ton und Mundbewegung. Jeden Testaufruf speichern, nie wegwerfen.
