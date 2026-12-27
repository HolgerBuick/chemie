# Übergabe (26.12.2026)

## Auftrag (Holgers Worte)
„wir legen ein neues Verzeichnis auf GitHub an für ein Chemie-Modul für unseren Baukasten. Es kann chemische Verbindungen zeigen,
so wie zum Beispiel HumanMed den Körper zeigen kann, also eine 3D-MolView zumindest. Dazu gibt es dann auch einen Eintrag auf Home.
Es wird direkt immer nur auf main gepusht.“

## Stand
Alles veröffentlicht und live nachgesehen (26.12.2026):
- Seite: https://holgerbuick.github.io/chemie/ (`node tests/pruefe.mjs`, 11 Prüfungen). 153 Verbindungen, vier Darstellungen, ohne Netz nutzbar.
- Baukasten: Ansicht „Chemie 3D“, Moleküle kommen von hier.
- Home (tsoo.de): Eintrag „Chemie 3D“ unter „Zum Verbinden“.

## Schnittstelle
- Adresse: `https://holgerbuick.github.io/chemie/#s=molekuele/<kennung>` oder `…/<kennung>.<n>` (Atom n). Aus dem Internet geholt: `#s=pubchem/<Nummer>`; der Baukasten erfährt davon nichts (kein `gewaehlt`).
- Meldungen (Baukasten `VERTRAG.md`, „Fremde Seiten“): `bereit`, `gewaehlt {id}`, `platz {ganz}`, `offline {fertig,gesamt}` oder `{fehler:true}`.
- Kennungen nie umbenennen, Reihenfolge der Atome nie ändern.
- Der Baukasten liest `daten/molekuele.json` (dort `inhalte/bau.py`, Repositories nebeneinander). Nach neuen Verbindungen `bau.py` im Baukasten laufen lassen.
- „Im Baukasten öffnen“ führt nach `https://holgerbuick.github.io/baukasten/?apps=chemie#<kennung>` (`apps=`, nicht `app=`: `app=chemie` ist dort das Beispiel mit allen Werkzeugen).

## Ideen
- Moleküle mit dem Körper verknüpfen (z. B. Harnstoff → Niere) über die Querverweise im Baukasten.
- Weitere Verbindungen (Vitamine, Stoffwechselprodukte; offene Liste im Baukasten: `tests/ohne-molekuel.json`).
