---
name: tiktok-videos
description: Erstellt und verbessert deutsche animierte TikTok-Videos (9:16) in drei Nischen – 3D-Alltagskomik, 2D-Gruselsagen und POV-Comic-Storys. IMMER verwenden, wenn der Nutzer ein TikTok-/Short-/Reel-Video möchte, ein Referenzvideo schickt, eine neue Folge oder „Teil 2“ will ODER Feedback zu einem Video gibt („zu schnell“, „Stimme komisch“, „mach lustiger“, „gefällt mir nicht“).
---

# TikTok-Videos auf Deutsch

## Eiserne Regeln
1. **Alles auf Deutsch**: Antworten, Sprecher, Untertitel, Schilder, Texte im Bild, Dateinamen, Caption-Vorschläge.
2. **Zuerst `feedback.md` lesen.** Jede Regel dort gilt für jedes neue Video.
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
| Gruselsage | `js/grusel.js` | `aufhocker` |
| Nacht-Thriller | `js/bus_b.js`, Ton `audio3.py bus` (eigene dunkle Musik `stimmung()`), Kontrolle `schnitte.js` (ein Bild je Schnitt), Ausgabe `runs.sh bus <name>` | `bus` (Teil 1: Notruf als Pizza-Bestellung, der Busfahrer wirkt verdächtig und ist der Beschützer), `bus2` (Teil 2: Pizza-Code an der Sprechanlage, Lena im Rückspiegel; `js/bus2.js`, Musik `stimmung2()`) |
| Knete-Komik | `js/oma_b.js` (Bausteine in `js/knete.js`), Ton `audio3.py oma` (eigene Musik `huepf()`), Kontrolle `schnitte.js`, Ausgabe `runs.sh oma <name>` | `shem` (gültige Fassung von Teil 1: Mehlpäckchen „Shem Shem“), `oma` (alte Fassung mit Torte) |
| Knete-Quizshow | `js/show_b.js`, Ton `audio3.py show` (Musik `elektro()`) | `show` (Horst auf Shem gewinnt die Quizshow, kauft den Sender) |
| Klassenzimmer-Thriller | `js/laterne_b.js`, Ton `audio3.py laterne` (Musik `grusel()`, Rolle X = Lautsprecher, Z = rückwärts gesprochen) | `laterne` (Teil 1: Der Laternenmann, Ende: mit Novak gehen oder in der Klasse bleiben) |
| Schwimmbad-Thriller | `js/bad_b.js`, Ton `audio3.py bad` (Musik `jagd()`) | `bad` (Teil 1: Die sechs Regeln, Ende: Handy oder Bademeister vertrauen) |
| Reisebus-Thriller | `js/reise_b.js` (gebaut mit `mk_reise.py`), Ton `audio3.py reise` (Musik `fahrt`) | `reise` (Teil 1: Die Klassenfahrt, Ende: Wem glaubst du?) |
| Knete-Komik mit roten Augen | `js/augen_b.js` (gebaut mit `mk_augen.py`), Ton `audio3.py augen` (Musik `disco`) | `augen` (Timo, Jule, sprechender Papagei, Ende: Was war im Zoo?) |
| 2D-Grusel mit A-oder-B-Frage | `js/faehre_b.js` (reines Canvas 2D, rendert schnell), Ton `audio3.py faehre` (Musik `nebel`) | `faehre` (Die letzte Fähre, Auflösung: echte Fähren schaukeln, also ist B das Wesen) |
| POV-Laden Teil 2 | `js/karten2_b.js`, Ton `audio3.py karten2` | `karten2` (Fortsetzung der Diamantkarte) |
| Horror ohne Witze | `js/fenster_b.js`, Ton `audio3.py fenster` | `fenster` (Der Zettel, Teil 1) |
| Fahrprüfung im Nebel | `js/fahr_b.js` (gebaut mit `mk_fahr.py`), Ton `audio3.py fahr` | `fahr` (Auto, Roller, Nebel; Pointe: Prüfung ist erst morgen) |
| Hektik-Komik mit Countdown | `js/anne_b.js` (`mk_anne.py`), Ton `audio3.py anne` | `anne` (Anne kommt in 5 Minuten, Shem, rote Augen, Sofa auf Rädern) |
| Was-wenn-Fahrt aus Ich-Sicht | `js/rad_b.js` (`mk_rad.py`), Ton `audio3.py rad` | `rad` (Fahrrad ohne Bremse, Tempoanzeige, Straße aus der Tempokurve) |
| Boss-Story | `js/boss_b.js` (`mk_boss.py`), Ton `audio3.py boss` (Musik `hofgang`) | `boss` (Der Euro: Gefängnis-Boss mit Vollbart, Goldkette, Tattoos; `menge()` zeichnet viele Figuren schnell) |
| Regel-Horror | `js/bruder_b.js` (`mk_bruder.py`), Ton `audio3.py bruder` (Musik `unheil`) | `bruder` (Der falsche Bruder: sechs Anzeichen, zwei Regeln, A oder B) |
| Traumwelt-Komik | `js/mathe_b.js` (`mk_mathe.py`), Ton `audio3.py mathe` (Musik `streicher`) | `mathe` (Prüfung mit deinem Bro, Leuchtkeks, glutrote Augen, vier Welten) |
| Kulissen-Thriller | `js/take_b.js` (`mk_take.py`), Ton `audio3.py take` (Musik `studio`) | `take` (Klappe 42: Stadt löst sich auf, Regieraum, Halle, Schleife am Ende) |
| Fortsetzungen | `js/<folge>_b.js`, Ton `audio3.py <folge>` | `shem2`, `laterne2`, `bad2`, `reise2`, `fenster2` (`mk_fenster2.py`), `bruder2` (`mk_bruder2.py`); übernehmen Figuren und Räume aus Teil 1 und ersetzen nur Schnittliste und Szenen |
| Fakten-Horror | `js/silv_b.js` (`mk_silv.py`), Ton `audio3.py silv` (Musik `nulluhr`) | `silv` (Null Uhr, erste Folge mit Adam) |
| Was-wenn-Höhe aus Ich-Sicht | `js/pogo_b.js` (`mk_pogo.py`), Ton **`ton_pogo.py`** (feste Zeiten, Sprungplan `J` steuert Bild und Ton) | `pogo` (Pogo-Stick, 2 bis 200 m, große Stadt aus `InstancedMesh`) |
| Profilbild | `node profil_bild.js <ziel.png> 40` mit `js/profil_b.js` | KnetKopfKino |
| POV-Laden (neuester Look) | `js/karten_b.js`, Ton `audio3.py karten`, Schrift `js/schrift.css`, Ausgabe `runs.sh karten <name>` | `karten` (Teil 1: Can zieht 10.000 € und teilt nicht, in seiner leeren Packung steckt die Diamantkarte) |
| POV-Story | `js/pov_b.js` (aus `pov.js`, `world.js`) | `pfand` |

**Achtung:** Die Sprachausgabe fällt bei jedem Lauf minimal anders aus. Nach neuem Ton immer das ganze Video neu rendern und `pack.py` erneut ausführen, sonst passen Mund und Untertitel nicht. Reine Bildänderungen brauchen keinen neuen Ton.

Fertige Datei immer mit `bash engine/endcheck.sh <mp4> <name>` prüfen (Bildzahl, Lautstärke, Bilderbogen) und den Bilderbogen ansehen, bevor sie verschickt wird. Die Dateien `js/show.js`, `js/laterne.js` und `js/bad.js` lassen sich direkt bearbeiten; `mk_*.py` zeigt, wie sie aus älteren Folgen entstanden sind.

Dunkle Szenen fürs Handy aufhellen: Farben heller anlegen oder beim Zusammenfügen `eq=gamma=1.38:contrast=1.06:saturation=1.08` auf die dunklen Teile legen.

## Wunschstimmen (ElevenLabs, immer verwenden)
In `audio3.py` je Folge eintragen: `VE['folge']={'Rolle':('stimme','englische Regieanweisung',Lautstärke,Tempo)}`, danach wie gewohnt `audio3.py folge`. Modell `eleven_v4`, jeder Satz wird nur einmal erzeugt und in `proben/cache` gemerkt (spart Guthaben). Der Schlüssel liegt als Network secret in der Umgebung `graphify-tiktok-videos`; nie im Chat annehmen, nie in Dateien schreiben.

| Name in `ELV` | Stimme | Einsatz | im kostenlosen Tarif |
|---|---|---|---|
| `adam` | Adam | Erzähler, ernste Rollen; mit Anweisung auch panisch, kalt, drohend | ja |
| `asozial` | Asozial (Proll) | Memo, freche Rollen | ja |
| `kaan` | Kiez Kaan | Straßen-Sprüche | nein (402) |
| `lenny` | Lenny | tiefer Erzähler, Grusel | nein |
| `gerhard` | Gerhard | alter Mann | nein |
| `lisa` | Lisa, 82 Jahre | alte Frau, gruselig | nein |
| `stofftier`, `quirky` | Axel Jones, Quirky | Kind, Tier, Trickfigur | nein |

Stimmen aus der Bibliothek brauchen einen bezahlten Tarif. Fertige Standardstimmen (z. B. Sarah, Jessica, Laura für Frauen) gehen immer. Vor langen Folgen an das Monatsguthaben denken.

## Technik-Notizen
- Große Höhen: die Nahgrenze der Kamera (`cam.near`) mit der Höhe wachsen lassen, sonst flackern Straßen und Wiesen ineinander (siehe `pogo.js`).
- Lebt ein Video von Stille und Lärm (wie `pogo`), `ton.m4a` nach `pack.py` mit fester Verstärkung (`volume` und `alimiter`) neu schreiben, sonst hebt `loudnorm` die Stille an.
- Reihenfolge vor dem Rendern: `audio3.py`, `asr3.py`, `schnitte.js`, dann **`pack.py <folge>`** und erst danach `runs.sh`. Ohne `pack.py` fehlt der Ton und es entsteht keine Datei.
- Nahaufnahmen von Armen immer mit deutlicher Hand (Finger, Daumen, Nägel) und Ärmel zeigen. Neue Figuren nie in hautfarbener Hose.
- `W3[folge]` = (Stimme, Tonhöhe, Tempo, Lautstärke). Tonhöhe unter etwa .5 stürzt ab.
- Undeutliche Sätze mit `ve/bin/python prob.py <folge> <rolle> "Satz A" "Satz B"` vergleichen und umformulieren. Sehr kurze Ausrufe klingen oft undeutlich, ein ganzer Satz hilft.
- `fig.pose({auge})`: höher = weiter offen (.9 weit aufgerissen). Glutrote Augen: Material mit `toneMapped=false`, dunkelroter Farbe, rein rotem Leuchten und rotem Schein wie in `mathe.js`; zu viel Leuchten wird rosa.
- Einzelbilder an bestimmten Sekunden: `node einzel.js <folge> js/<folge>_b.js bild.jpg t1,t2`. Vor dem Rendern jede neue Einstellung ansehen (Figur im Bild? etwas vor dem Mund?).
- Auf Hintergrundjobs mit `kill -0 PID` warten, nie mit `pgrep -f` auf einen Text, der im eigenen Befehl steht.

- Nach dem Rendern in `endcheck.sh` auch die Spitze prüfen (unter −1 dB); `pack.py` begrenzt sie.
