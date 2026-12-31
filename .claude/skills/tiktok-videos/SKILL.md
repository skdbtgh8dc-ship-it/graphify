---
name: tiktok-videos
description: Erstellt und verbessert deutsche animierte TikTok-Videos (9:16) in drei Nischen – 3D-Alltagskomik, 2D-Gruselsagen und POV-Comic-Storys. IMMER verwenden, wenn der Nutzer ein TikTok-/Short-/Reel-Video möchte, ein Referenzvideo schickt, eine neue Folge oder „Teil 2“ will ODER Feedback zu einem Video gibt („zu schnell“, „Stimme komisch“, „mach lustiger“, „gefällt mir nicht“).
---

# TikTok-Videos auf Deutsch

## Eiserne Regeln
1. **Alles auf Deutsch**: Antworten, Sprecher, Untertitel, Schilder, Texte im Bild, Dateinamen, Caption-Vorschläge.
2. **Zuerst `feedback.md` lesen.** Jede Regel dort gilt für jedes neue Video.
   **Bei „Die letzte Reihe“, „nächster Teil“ oder den Namen Mert, Leonid, Finn, Utku, Viktor zusätzlich `serie_letzte_reihe.md` lesen** und nach jeder Folge die Tabelle dort ergänzen.
3. **Eigene Figuren, Geschichten, Namen und Musik.** Von Vorlagen nur Format, Tempo und Aufbau übernehmen, nie Figuren, Kanalname oder Dialoge.
4. Vor dem Abliefern selbst ansehen (Kontaktbogen) und die Sprache prüfen. Nur behaupten, was geprüft ist.

## Wenn Feedback kommt
1. Feedback in eine konkrete Änderung übersetzen (Tabelle unten). Nur nachfragen, wenn zwei Deutungen zu völlig verschiedenen Videos führen.
2. In `feedback.md` eintragen: Datum, wörtliches Feedback, daraus abgeleitete Dauerregel, betroffene Nische.
3. Video ändern, neu rendern, vorher/nachher vergleichen, neue Fassung schicken.
4. In ein bis drei Sätzen sagen, was jetzt anders ist.
5. `feedback.md` committen und pushen, sonst ist es in der nächsten Sitzung weg.

| Feedback | Stelle |
|---|---|
| zu schnell / zu langsam | `V` (Tempo) und Pausen in `EP` / `EP2` |
| Stimme gefällt nicht | Neue Proben mit `engine/proben.py` erzeugen und schicken, Nutzer wählt die Nummer; danach `V` und `say()` anpassen |
| Musik zu laut / leise | `g`, `duck` in `audio.py`; `mu*duck*.75` in `audio2.py` |
| Untertitel (Größe, Ort, Farbe) | Ende von `main.js` / `grusel.js`, `hud()` in `pov.js` |
| langweiliger Anfang | erste Zeile und erste Einstellung neu; Pointe andeuten |
| Witz zündet nicht | Pointe umschreiben, davor 0,5–1 s Pause |
| Figur anders | `person({...})`, `kid()`, `oma()`, `beast()` |
| Einstellung schlecht | passender Eintrag in `SHOTS1/2`, `SH` oder `KF` |

## Neue Folge bauen
1. `referenz.md` lesen, Nische wählen, Skript nach dem Bauplan schreiben. Ziel: **61–90 s**.
2. `bash engine/setup.sh <arbeitsordner>`, dann dort arbeiten.
3. Skript in `EP` (`audio.py`) oder `EP2` (`audio2.py`) eintragen, Ton erzeugen: `ve/bin/python audio.py` bzw. `audio2.py <folge>`. Aussprache prüfen: `ve/bin/python chk.py <folge>`.
4. Einstellungen anlegen (jede hängt an einer Zeilen-ID, bleibt also synchron). Nach Änderungen an `main.js`/`pov.js` neu bündeln (siehe `setup.sh`).
5. Kontaktbogen ansehen: `RW=432 node sheet2.js <folge> <skript.js> bogen.jpg .3,.9`.
6. `python3 pack.py` baut Ton (−14 LUFS) und HyperFrames-Projekte unter `projekte/`. Neue Folgen dort in `T` eintragen.
7. Rendern in zwei parallelen Hälften im Hintergrund: `JS=<skript.js> node render.js <folge> <von> <bis> seg/<folge>_0.mp4` und `_1.mp4`; dann `bash join.sh <folge> <name>`.
   Alternativ: `npx hyperframes render projekte/<folge>` (langsamer, gleiches Bild).
8. Fertiges MP4 prüfen, schicken, dazu Caption, Hashtags und eine Kommentarfrage.

| Nische | Skript | Folgen als Vorlage |
|---|---|---|
| 3D-Komik | `js/bundle.js` (aus `main.js`, `world.js`) | `einkauf`, `grill`, `klasse` |
| POV-Schule | `js/schule_b.js`, `js/schule2_b.js`, Ton `audio3.py`, Ausgabe `runs.sh <folge> <name>` | `schule`, `schule2` (Teil 2: Mehmet sagt seinen Namen, der Lehrer heißt selbst Mehmet und flieht durchs Fenster), `schule3` (Finale: Schulhof und Schuppen, die Männer sind von der Stadtbücherei) |
| Die letzte Reihe (3D-Komik) | `js/reihe1_b.js` (aus `reihe1.js`, `figuren.js`), Ton `audio4.py reihe1`, Ausgabe `RW=810 bash runs.sh reihe1 <name>` | `reihe1` (Teil 1: Papierkugeln, Wasser, Riesenball, Nachsitzen; Teil 2 = Racheplan) |
| Die letzte Reihe (Knete-Look) | `js/reihe_fig.js` aus `mk_reihe_figuren.py`, Zeiten `reihe_zeiten.json`, Ausgabe `render2.js` | `reihe` mit den festen Figuren |
| Gruselsage | `js/grusel.js` | `aufhocker` |
| POV-Story | `js/pov_b.js` (aus `pov.js`, `world.js`) | `pfand` |

**Feste Figuren des Nutzers** stehen in `js/figuren.js` (bisher: Mert, Leonid, Finn, Utku, Viktor) und werden in Folgen mit `person(FIG.mert)` verwendet. Figurenblatt: `js/blatt.js` zu `js/blatt_b.js` bündeln, dann `node blatt.js mert mert.png`; Gruppenbild mit `node blatt.js alle alle.png`.

**Achtung:** Die Sprachausgabe fällt bei jedem Lauf minimal anders aus. Nach neuem Ton immer das ganze Video neu rendern und `pack.py` erneut ausführen, sonst passen Mund und Untertitel nicht. Reine Bildänderungen brauchen keinen neuen Ton.
