# Übergabe (26.12.2026)

## Auftrag (Holgers Worte)
„wir legen ein neues Verzeichnis auf GitHub an für ein Chemie-Modul für unseren Baukasten. Es kann chemische Verbindungen zeigen,
so wie zum Beispiel HumanMed den Körper zeigen kann, also eine 3D-MolView zumindest. Dazu gibt es dann auch einen Eintrag auf Home.
Es wird direkt immer nur auf main gepusht.“

## Stand
Nur dieses Gerüst. Noch nichts gebaut.

## Zu tun
1. Eigene 3D-Ansicht für Moleküle (wie HumanMed für den Körper): drehen, zoomen, Atom antippen; fürs Handy zuerst, ohne Netz nutzbar, ohne Bauschritt, nur relative Adressen (GitHub Pages aus `main`, `/chemie/`).
   Daten getrennt von der Darstellung, so dass später weitere Verbindungen und Darstellungsarten ohne Umbau dazukommen.
2. In den Baukasten einbinden, wie HumanMed: `#s=paket/kennung` anspringen, `bereit`, `gewaehlt` melden, Knopf „Im Baukasten öffnen“.
   Im Baukasten gibt es schon `inhalte/molekuele.json` (Kennungen `molekuele/…` weiterverwenden) und eine Ansicht „MolView“ (fremde Seite).
3. Eintrag auf Home (`HolgerBuick/home`, tsoo.de), im gemeinsamen Rahmen (`family` in `index.html`).

## Offen für Holger
Das Repository ist noch privat. Für die Veröffentlichung muss es öffentlich sein und GitHub Pages an („Deploy from a branch“, `main`, `/ (root)`).
