# Feedback-Protokoll
Neueste Einträge oben. Jede „Dauerregel“ gilt für alle künftigen Videos.

| Datum | Feedback | Dauerregel | Nische |
|---|---|---|---|
| 2026-12-31 | „Mach die Charaktere in das Video. Sonst soll alles gleich bleiben“ (eigenes Video „Die letzte Reihe“, Klasse 8c) | Nur die Jungs durch die festen Figuren ersetzen: `mk_reihe_figuren.py` baut `js/reihe_fig.js` aus `js/reihe.js`; Zeiten in `reihe_zeiten.json` (nach `out/reihe.json` kopieren), Tonspur unverändert übernehmen, Ausgabe mit `render2.js`. Rollen: Utku = U, Finn = V, Viktor = F, Mert = M, Leonid = L | Knete-Komik |
| 2026-12-30 | „Nicht von den Charakteren die Stimme ändern, sondern vom Erzähler“ (Vorbild: ElevenLabs „Adam“) | „Die letzte Reihe“: Erzähler tief, ruhig, ohne Akzent (`erz()` in `engine/audio4.py`), Figurenstimmen unverändert lassen. Eigene Aufnahmen als `stimmen/erzaehler_1.wav` bis `_3.wav` haben Vorrang | 3D-Komik |
| 2026-12-30 | „mehr mit Wasser abspritzen“, „der große letzte Ball soll auf die zwei Nerds gehen“, „das Anfang fand ich gut“ | Serie „Die letzte Reihe“: Start sofort mit Überschrift „DIE LETZTE REIHE – DIE KANACKS“, Klasse 9a, alle fünf sind 18 (sitzengeblieben) und dampfen. Viel Wasser, Aktionen treffen die zwei Petzen (Norbert, Detlef). Teil 1 endet mit „Wir schmieden jetzt einen Plan“, die Rache kommt in Teil 2 | 3D-Komik |
| 2026-12-30 | „Stimmen kräftiger, nach jedem Satz immer ein Lan, mehr Digger, mehr Bruder“ | Die fünf Jungs reden tief, schnell, mit Akzent (`W4` in `engine/audio4.py`) und fast jeder Satz endet auf „lan“, „Bruder“ oder „Digga“. Petzen: hohe Stimmen | 3D-Komik |
| 2026-12-30 | Fünf feste Figuren: Mert, Leonid, Finn, Utku, Viktor („Die Charaktere passen“) | Immer `engine/js/figuren.js` verwenden, Aussehen nicht ändern | alle |
| 2026-12-29 | „Mach das Klassenzimmer-Video als POV-Story wie im Link“ | Schulthemen als POV-Comic-Story mit Wendung und Entscheidungsfrage am Ende (`engine/js/schule.js`, Ton `engine/audio3.py schule`). Eigene Handlung schreiben, Vorlage nicht kopieren. Nahaufnahmen per Zoom (`ZF`), undeutliche Sätze mit `asr3.py` finden und umformulieren | POV |
| 2026-12-29 | „Das erste Video war gut. Aber die Stimmen sind nicht gut.“ | Die alten Piper-Stimmen (Thorsten, Kerstin) nicht mehr verwenden. Neue Stimmen aus `engine/proben.py` (Nr. 1–20, Supertonic 3); welche Nummer zu welcher Rolle gehört, wählt der Nutzer (Auswahl offen). Bei neuen Rollen zuerst Stimmproben schicken | alle |
| 2026-12-29 | „alles soll auf Deutsch sein“ | Sprache, Texte im Bild, Antworten und Captions immer auf Deutsch | alle |
| 2026-12-29 | „analysiere die richtig, jede Kleinigkeit“ | Referenzvideos immer komplett auswerten: Bild pro Sekunde, Schnitte, Sprache, Text, Ton | alle |
| 2026-12-29 | „wenn ich dir Feedback gebe, dass du es verbesserst immer“ | Feedback sofort umsetzen, hier eintragen, neue Fassung schicken | alle |
