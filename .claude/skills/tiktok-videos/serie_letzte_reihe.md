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
| 2 | Auftrag 31.12.2026: Der Schulleiter (Mann im Anzug, RK) hat sie ins Sekretariat gerufen. Fetter Anschiss, alle fünf bekommen einen Tadel und müssen nachsitzen. Sie sind sauer auf die zwei Petzen und schmieden beim Nachsitzen einen schlimmen Plan | Eimer über der Tür, weiter in Teil 3 | geliefert 31.12.2026, 61 s, `engine/reihe_teil2/` |
| 3 | Auftrag: Morgens vor der ersten Stunde. Die zwei Petzen kommen durch die Klassentür, von oben kommt Wasser runter, sie sind plitschnass. Dann schmeißt Utku einen ganzen Sack Mehl auf sie, beide sind komplett weiß | Schulleiter steht in der Tür („Was ist hier los?!“), weiter mit Teil 4 | geliefert 31.12.2026, 51 s, `engine/reihe_teil3/` |
| Spezial | „Nachts auf dem Schulhof“ (Silvester): 94 s, geliefert 31.12.2026. Feuerschlacht mit silberner Dose, aus der ein kleiner Drache Feuer spuckt: jeder gegen jeden, Zweierteams, Verrat, alle gegen alle, Leonids Hintern raucht, Pfütze, Petzen am Fenster, erst dann Herr Brandt | Feuerwerk, „Wer ist schuld?“ | Dateien in `engine/reihe_nacht/` und `engine/js/nacht_szene.js`; Stimmen sind eingebaut (`misch.py`, Aufnahmen in `stimmen/`) |

## Stimmen der Jungs
Fertige Aufnahmen je Figur und feste Tonhöhen: `engine/stimmen_jungs/` (`stimmen.json`). Neue Sätze kostenlos mit `engine/stimme_lokal/`, ohne ElevenLabs. In Teil 1 noch nicht eingebaut, der Nutzer wollte nur die Audios.

## Feuer in der Serie
Flammen kommen nur aus Fantasiegeräten (silberne Dose mit kleinem Drachen, der Feuer spuckt), nie aus Deodose mit Feuerzeug: leicht nachzumachen und gefährlich. Hinweis „Trickfilm – nicht nachmachen!“ einblenden.
