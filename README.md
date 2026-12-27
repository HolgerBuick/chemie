# Chemie

Moleküle in 3D: drehen, vergrößern, Atome antippen. 153 Verbindungen, läuft am Handy und nach dem ersten Besuch ohne Netz.
Teil des [Baukastens](https://github.com/HolgerBuick/baukasten), Schnittstelle in `UEBERGABE.md`.

## Aufbau
- `daten/molekuele.json`: Verbindungen (Atome mit Lage, Bindungen, Texte), erzeugt von `build/molekuele.py`
- `js/daten.js` Daten und Kennungen · `js/netz.js` Stoffe aus dem Internet (Wikidata, PubChem) · `js/szene.js` 3D-Bild · `js/darstellungen.js` Darstellungsarten · `js/app.js` Bedienung · `js/baukasten.js` Gespräch mit dem Baukasten
- `index.html`, `stil.css`, `sw.js` (ohne Netz), `lib/` three.js

## Erweitern
- **Neue Verbindung:** eine Zeile in `build/molekuele.py`, dann `pip install rdkit && python3 build/molekuele.py`.
- **Neue Darstellung:** ein Eintrag in `js/darstellungen.js`.
- **Neue Datei:** auch in die Liste in `sw.js` eintragen und dort die Nummer erhöhen.

## Prüfen
`node tests/pruefe.mjs` (braucht Playwright). Ansehen: `node tests/server.mjs 8801`, dann `http://localhost:8801/chemie/`.

## Lizenzen
3D-Darstellung mit [three.js](https://threejs.org/) (MIT, `lib/three-LICENSE`). Formen gerechnet mit [RDKit](https://www.rdkit.org/) (BSD); RDKit selbst wird nicht ausgeliefert. Vitamin B12 aus der Protein Data Bank (CC0, `build/vorlagen/`).
