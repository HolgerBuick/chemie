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

## Gehört zum Baukasten
Dieses Modul läuft allein und im Baukasten (`HolgerBuick/baukasten`, dort `VERTRAG.md`, „Fremde Seiten“).
Was der Baukasten von hier nutzt (Adresse, Kennungen, Meldungen), steht in `UEBERGABE.md`. Ändert sich das, dort und im Baukasten nachziehen.
Auch **Neues** zählt: Ein neues Molekül braucht dort `python3 inhalte/bau.py` und und, wenn die Lern-App denselben Stoff kennt, eine Zeile `gleich` in `inhalte/querverweise.json`. Danach `python3 tests/bezuege.py` (dort; mit `--hier` schon vor dem Hochladen).
Alle Apps sind ein System (Zeichen, Knöpfe, Menü ⋯, „Als App installieren“, hell/dunkel): Sie sehen gleich aus und verhalten sich gleich, so auch der Lego-Knopf oben rechts (Klasse `bk-knopf`): dort `VERTRAG.md`, „Gemeinsame Bedienung“. Nicht nur hier ändern.
