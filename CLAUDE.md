# Chemie: Arbeitsregeln

## Mit wem du arbeitest
- Holger, kein Programmierer, schreibt Deutsch, meist am Handy (Android). Deutsch antworten, kurz, ohne Fachjargon.
- Er will fertige, geprüfte Ergebnisse und eigene Vorschläge für nächste Schritte. Er kopiert nichts von Hand.
- Erst saubere Architektur, breit angelegt, damit Erweiterungen keinen Umbau brauchen.
- Texte der App: einfaches Deutsch.

## Git
- Direkt auf `main` committen und pushen, keine Zweige, kein Pull Request, nie Force-Push; vorher `git pull --rebase origin main`.
- Dauerhafte Erlaubnis des Besitzers: immer direkt auf `main` committen und pushen, ohne Rückfrage, auch wenn eine Cloud-Sitzung einen `claude/…`-Zweig vorgibt. Diesen nicht verwenden und nicht hochschieben.
- Nur Getestetes veröffentlichen. Das gilt auch für Änderungen in `baukasten` und `home`.

## Gehört zur Konsole
**Vertrag** (Konsole, `VERTRAG.md`, „Die Konsole und ihre Apps“): Diese App läuft auch allein, wird aber zuerst für die Konsole entworfen und geprüft. Fertig ist sie erst, wenn sie dort läuft.
**Daten ergänzen** (Texte, Bilder, Videos, Ton, Modelle, Aufnahmen): erst `DATEN.md` in der Konsole (`HolgerBuick/baukasten`) lesen. Dort stehen die Schritte, was in den anderen Apps nachzuziehen ist, und was noch fehlt.
Dieses Modul läuft allein und in der Konsole (`HolgerBuick/baukasten`, dort `VERTRAG.md`, „Fremde Seiten“).
Was die Konsole von hier nutzt (Adresse, Kennungen, Meldungen), steht in `UEBERGABE.md`. Ändert sich das, dort und in der Konsole nachziehen.
Auch **Neues** zählt: Ein neues Molekül braucht dort `python3 inhalte/bau.py` und, wenn die Lern-App denselben Stoff kennt, eine Zeile `gleich` in `inhalte/querverweise.json`. Danach `python3 tests/bezuege.py` (dort; mit `--hier` schon vor dem Hochladen).
Alle Apps sind ein System (Zeichen, Knöpfe, Menü ⋯, „Als App installieren“, hell/dunkel): Sie sehen gleich aus und verhalten sich gleich, so auch der Konsolen-Knopf oben rechts (Klasse `bk-knopf`): dort `VERTRAG.md`, „Gemeinsame Bedienung“. Nicht nur hier ändern.

## Suche
Die Lupe oben (`<hb-suche>` aus `/baukasten/menue.js`) und das Suchfeld der Konsole fragen beide `window.hbSuche` und finden dasselbe. Die Namen dafür baut `python3 build/namen.py` (`daten/namen.json`) aus den Büchern in `colab-knowledge-graph/buecher`; dort werden andere Namen gepflegt, nicht hier. Regeln: in der Konsole `VERTRAG.md`, „Ein Suchfeld für alles“.
