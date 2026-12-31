#!/usr/bin/env python3
"""Erzeugt daten/namen.json: unter welchen weiteren Namen (deutsch, englisch) ein Molekül zu finden ist. Aufruf: python3 build/namen.py

Die Namen stehen in den Büchern des gemeinsamen Regals (../colab-knowledge-graph/buecher), welcher Eintrag welches Molekül ist, in der Konsole
(../baukasten/inhalte/querverweise.json, Art „gleich“). Hier wird nichts von Hand eingetragen; ob es noch stimmt, prüft tests/bezuege.py in der Konsole."""
import json, pathlib
HIER = pathlib.Path(__file__).resolve().parent.parent
REGAL = HIER.parent / 'colab-knowledge-graph/buecher'
lies = lambda p: json.loads(p.read_text(encoding='utf-8'))

molekuele, buecher, namen = {v['id'] for v in lies(HIER / 'daten/molekuele.json')['verbindungen']}, {}, {}
for v in lies(HIER.parent / 'baukasten/inhalte/querverweise.json'):
    for hier, dort in ((v['von'], v['nach']), (v['nach'], v['von'])):
        paket, kennung = dort.split('/', 1)
        if v['art'] != 'gleich' or not hier.startswith('molekuele/') or hier[10:] not in molekuele or paket == 'molekuele': continue
        de, en = buecher.setdefault(paket, [{n['id']: n for n in lies(REGAL / l / f'{paket}.json')['nodes']} for l in ('de', '.')])
        d, e = de[kennung], en[kennung]
        l = namen.setdefault(hier[10:], [])
        l += [n for n in dict.fromkeys([d['name'], e['name'], *d.get('synonyms', []), *e.get('synonyms', [])]) if n not in l]
with open(HIER / 'daten/namen.json', 'w', encoding='utf-8') as f:
    f.write('{\n' + ',\n'.join(json.dumps(k) + ':' + json.dumps(namen[k], ensure_ascii=False) for k in sorted(namen)) + '\n}\n')
print(len(namen), 'Moleküle mit Namen aus den Büchern')
