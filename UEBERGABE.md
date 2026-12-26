# Übergabe (26.12.2026)

## Auftrag (Holgers Worte)
„wir legen ein neues Verzeichnis auf GitHub an für ein Chemie-Modul für unseren Baukasten. Es kann chemische Verbindungen zeigen,
so wie zum Beispiel HumanMed den Körper zeigen kann, also eine 3D-MolView zumindest. Dazu gibt es dann auch einen Eintrag auf Home.
Es wird direkt immer nur auf main gepusht.“

## Stand
- **Seite:** gebaut, geprüft (`node tests/pruefe.mjs`, 11 Prüfungen) und auf `main`. 57 Verbindungen, vier Darstellungen, ohne Netz nutzbar.
- **Baukasten und Home:** fertig und geprüft, aber **noch nicht veröffentlicht**, weil die Seite noch nicht erreichbar ist. Die Änderungen liegen in `spaeter/`.

## Schnittstelle
- Adresse: `https://holgerbuick.github.io/chemie/#s=molekuele/<kennung>` oder `…/<kennung>.<n>` (Atom n).
- Meldungen (Baukasten `VERTRAG.md`, „Fremde Seiten“): `bereit`, `gewaehlt {id}`, `platz {ganz}`, `offline {fertig,gesamt}` oder `{fehler:true}`.
- Kennungen nie umbenennen, Reihenfolge der Atome nie ändern.
- Der Baukasten liest `daten/molekuele.json` (dort `inhalte/bau.py`, Repositories nebeneinander). Nach neuen Verbindungen `bau.py` im Baukasten laufen lassen.
- „Im Baukasten öffnen“ führt nach `https://holgerbuick.github.io/baukasten/?app=chemie#<kennung>`.

## Veröffentlichen (sobald https://holgerbuick.github.io/chemie/ erreichbar ist)
1. In `baukasten`: `git pull --rebase origin main`, `git apply --3way ../chemie/spaeter/baukasten.patch`, `python3 inhalte/bau.py`,
   `python3 tests/bezuege.py --hier`, `node tests/pruefe.mjs` (vorher alle 61 gut), committen, pushen.
2. Erst danach in `home`: `git apply --3way ../chemie/spaeter/home.patch`, am Handymaß ansehen, committen, pushen.
3. Live nachsehen, `spaeter/` löschen, diesen Abschnitt anpassen.

## Offen für Holger
Das Repository ist noch privat. Es muss öffentlich sein (Settings → General → ganz unten „Change visibility“) und GitHub Pages an
(Settings → Pages → „Deploy from a branch“, `main`, `/ (root)`).

## Ideen
- Moleküle mit dem Körper verknüpfen (z. B. Harnstoff → Niere) über die Querverweise im Baukasten.
- Weitere Verbindungen (Aminosäuren, Vitamine).
