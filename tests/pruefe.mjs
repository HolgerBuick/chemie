// Prüft die Seite im Handyformat: node tests/pruefe.mjs [Suchwort]. Bilder: BILDER=ordner node tests/pruefe.mjs
import { createRequire } from 'node:module'; import assert from 'node:assert/strict'; import { readFileSync, existsSync } from 'node:fs'; import { starte } from './server.mjs';
const { chromium } = createRequire(import.meta.url)('playwright');
const WURZEL = new URL('..', import.meta.url), ADR = 'http://localhost:8821/chemie/', server = await starte(8821);
const browser = await chromium.launch({ args:['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist'] }), pruefungen = [];
const pruefe = (name, tu, was = {}) => pruefungen.push({ name, tu, ...was });
const da = p => p.waitForFunction(() => window.chemie);
const titel = (p, t) => p.waitForFunction(t => document.querySelector('#titel').textContent === t, t, { timeout:5000 });
const tippe = async (p, nr) => { const q = await p.evaluate(nr => chemie.szene.punkt(nr), nr); await p.mouse.click(q.x, q.y); };

pruefe('Daten: Kennungen, Bindungen, Gruppen; die alten Kennungen bleiben', async () => {
  const d = JSON.parse(readFileSync(new URL('daten/molekuele.json', WURZEL)));
  assert.equal(new Set(d.verbindungen.map(v => v.id)).size, d.verbindungen.length);
  for (const v of d.verbindungen) {
    assert(/^[a-z0-9-]+$/.test(v.id) && v.name && v.formel && v.text, v.id); assert(d.gruppen.some(g => g.id === v.gruppe), v.id);
    for (const [e, ...l] of v.atome) assert(d.elemente[e] && l.length === 3 && l.every(Number.isFinite), v.id);
    for (const [a, b, o] of v.bindungen) assert(v.atome[a] && v.atome[b] && a !== b && [1, 2, 3].includes(o), v.id);
  }
  const reihe = id => d.verbindungen.find(v => v.id === id).atome.map(a => a[0]).join('');
  for (const [id, soll] of [['wasser', 'OHH'], ['kohlendioxid', 'COO'], ['sauerstoff', 'OO'], ['methan', 'CHHHH'], ['ammoniak', 'NHHH'], ['harnstoff', 'CONNHHHH'], ['benzol', 'CCCCCCHHHHHH'], ['salzsaeure', 'ClH']]) assert.equal(reihe(id), soll, id);
});
pruefe('Speicherliste in sw.js nennt nur vorhandene Dateien und alle Skripte', async () => {
  const liste = [...readFileSync(new URL('sw.js', WURZEL), 'utf8').split('DATEIEN = [')[1].split(']')[0].matchAll(/'([^']+)'/g)].map(m => m[1]);
  for (const f of liste) assert(f === './' || existsSync(new URL(f.startsWith('/baukasten/') ? '..' + f : f, WURZEL)), f);
  for (const f of ['js/app.js', 'js/daten.js', 'js/netz.js', 'js/szene.js', 'js/darstellungen.js', 'js/baukasten.js']) assert(liste.includes(f), f);
});
pruefe('Start: Koffein, keine Fehler, nichts ragt heraus, Molekül liegt in der freien Fläche', async p => {
  await p.goto(ADR); await da(p); await titel(p, 'Koffein');
  assert(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
  const [oben, unten] = [(await p.locator('header').boundingBox()), (await p.locator('footer').boundingBox())];
  const punkte = await p.evaluate(() => chemie.jetzt.atome.map((_, i) => chemie.szene.punkt(i)));
  assert(punkte.every(q => q.x > 0 && q.x < 390 && q.y > oben.y + oben.height && q.y < unten.y), JSON.stringify(punkte.filter(q => q.y >= unten.y)));
});
pruefe('Atom antippen, zum Nachbarn, zurück; Adresse folgt', async p => {
  await p.goto(ADR + '#s=molekuele/wasser'); await da(p); await titel(p, 'Wasser');
  await tippe(p, 0); await p.locator('#karte h1', { hasText:'Sauerstoffatom' }).waitFor(); assert(p.url().endsWith('#s=molekuele/wasser.0'));
  assert.equal(await p.locator('#karte .reihe button', { hasText:'Wasserstoff · einfach' }).count(), 2);
  await p.locator('#karte .reihe button').first().click(); await p.locator('#karte h1', { hasText:'Wasserstoffatom' }).waitFor();
  await p.getByRole('button', { name:'← Wasser' }).click(); await p.locator('#karte h1', { hasText:'Wasser H₂O' }).waitFor(); assert(p.url().endsWith('#s=molekuele/wasser'));
});
pruefe('Ziehen dreht und wählt nichts', async p => {
  await p.goto(ADR + '#s=molekuele/wasser'); await da(p); const vor = await p.evaluate(() => chemie.szene.punkt(1));
  await p.mouse.move(100, 300); await p.mouse.down(); await p.mouse.move(260, 330, { steps:8 }); await p.mouse.up(); await p.waitForTimeout(200);
  assert.notDeepEqual(await p.evaluate(() => chemie.szene.punkt(1)), vor); assert.equal(await p.evaluate(() => chemie.atom), null);
});
pruefe('Liste und Suche: Formel und Zweitname finden, Auswahl zeigt', async p => {
  await p.goto(ADR); await da(p); await p.locator('#wahl').click(); assert.equal(await p.locator('#funde h3').count(), 11); assert.equal(await p.locator('#funde button').count(), await p.evaluate(() => chemie.daten.liste.length));
  await p.locator('#suche').fill('h2o'); assert.match(await p.locator('#funde button').first().textContent(), /^Wasser/);
  await p.locator('#suche').fill('traubenz'); await p.locator('#suche').press('Enter'); await titel(p, 'Traubenzucker'); assert(!await p.locator('#liste').isVisible());
  await p.locator('#wahl').click(); await p.locator('#suche').fill('xyzq'); await p.getByText('Nichts gefunden.').waitFor();
});
pruefe('Darstellungen und Zeichen, bleiben gemerkt', async p => {
  await p.goto(ADR); await da(p); await p.getByRole('button', { name:'Ausgefüllt' }).click(); await p.getByRole('button', { name:'Buchstaben' }).click();
  await p.reload(); await da(p); assert.equal(await p.getByRole('button', { name:'Ausgefüllt' }).getAttribute('aria-pressed'), 'true'); assert.equal(await p.getByRole('button', { name:'Buchstaben' }).getAttribute('aria-pressed'), 'true'); assert(!/null/.test(await p.locator('#karte').textContent()));
  await p.evaluate(() => location.hash = '#s=molekuele/glucose'); await p.waitForFunction(() => chemie.jetzt.id === 'glucose');
  assert(await p.evaluate(() => chemie.jetzt.atome.every((_, i) => { const q = chemie.szene.punkt(i); return q.x > 10 && q.x < innerWidth - 10; })), 'ausgefüllt passt ins Bild');
});
pruefe('Jede Verbindung in jeder Darstellung baut ohne Fehler; Link auf Unbekanntes meldet sich', async p => {
  await p.goto(ADR); await da(p);
  for (const id of await p.evaluate(() => chemie.daten.liste.map(v => v.id))) { await p.evaluate(id => location.hash = '#s=molekuele/' + id, id); await p.waitForFunction(id => chemie.jetzt.id === id, id); }
  for (const n of ['Nur Stäbe', 'Ausgefüllt', 'Kugel und Stab']) await p.getByRole('button', { name:n }).click();
  await p.evaluate(() => location.hash = '#s=molekuele/gibtsnicht'); await p.getByText('Dazu gibt es hier noch nichts.').waitFor();
});
pruefe('Im Rahmen: bereit, folgt der Adresse ohne Neuladen, meldet Angetipptes', async p => {
  await p.goto('http://localhost:8821/rahmen?h=420&s=molekuele/wasser'); const f = p.frameLocator('#f');
  await p.waitForFunction(() => gehoert.some(m => m.method === 'bereit')); assert.equal(await p.evaluate(() => gehoert.filter(m => m.method === 'gewaehlt').length), 0);
  assert(!await f.locator('#karte').isVisible()); const innen = p.frames()[1];
  await innen.evaluate(() => { window.marke = 1; location.replace('#s=molekuele/methan.2'); }); await innen.waitForFunction(() => chemie.atom === 2);
  assert.equal(await innen.evaluate(() => window.marke), 1); assert.equal(await p.evaluate(() => gehoert.filter(m => m.method === 'gewaehlt').length), 0);
  const q = await innen.evaluate(() => chemie.szene.punkt(0)); await p.mouse.click(q.x, q.y);
  await p.waitForFunction(() => gehoert.some(m => m.method === 'gewaehlt' && m.params.id === 'molekuele/methan.0'));
  await f.locator('#wahl').click(); await p.waitForFunction(() => gehoert.some(m => m.method === 'platz' && m.params.ganz));
  await f.locator('#suche').fill('koffein'); await f.locator('#suche').press('Enter');
  await p.waitForFunction(() => gehoert.some(m => m.method === 'gewaehlt' && m.params.id === 'molekuele/koffein') && gehoert.findLast(m => m.method === 'platz').params.ganz === false);
  await p.waitForFunction(() => gehoert.some(m => m.method === 'offline' && m.params.fertig === 1));
});
pruefe('Allein: Knopf „In der Console öffnen“', async p => {
  await p.goto(ADR + '#s=molekuele/ethanol'); await da(p);
  assert.equal(await p.getByRole('link', { name:/In der Console/ }).getAttribute('href'), 'https://holgerbuick.github.io/baukasten/?apps=chemie#molekuele/ethanol');
});
pruefe('Ohne Netz nach dem ersten Besuch', async p => {
  await p.goto(ADR); await da(p); await p.evaluate(() => navigator.serviceWorker.ready); await p.waitForTimeout(500);
  await p.context().setOffline(true); await p.reload(); await da(p); await titel(p, 'Koffein'); assert(await p.evaluate(() => fetch('daten/molekuele.json').then(a => a.ok)));
});

// Die beiden Datenbanken werden nachgestellt
const WASSER = '\n  -\n\n  3  2  0     0  0  0  0  0  0999 V2000\n    0.0000    0.0000    0.0000 O   0  0\n    0.2774    0.8929    0.2544 H   0  0\n    0.6068   -0.2383   -0.7169 H   0  0\n  1  2  1  0  0  0  0\n  1  3  1  0  0  0  0\nM  END\n';
const antwort = (status, body, contentType = 'application/json') => ({ status, body, contentType, headers:{ 'access-control-allow-origin':'*' } });
async function netz(p, pubchem = () => antwort(200, WASSER, 'chemical/x-mdl-sdfile')) {
  await p.route('https://query.wikidata.org/**', r => r.fulfill(antwort(200, JSON.stringify({ results:{ bindings:[{ cid:{ value:'962' }, de:{ value:'Testwasser' }, d:{ value:'nur zum Prüfen' } }] } }))));
  await p.route('https://pubchem.ncbi.nlm.nih.gov/**', r => r.fulfill(pubchem()));
}
pruefe('Internet: nur auf Knopfdruck suchen, holen, merken; die Konsole erfährt nichts Fremdes', async p => {
  let anfragen = 0; await netz(p); p.on('request', q => /wikidata|pubchem/.test(q.url()) && anfragen++);
  await p.goto(ADR); await da(p); await p.locator('#wahl').click(); await p.locator('#suche').fill('testwasser'); await p.getByText('Nichts gefunden.').waitFor(); assert.equal(anfragen, 0);
  await p.getByRole('button', { name:/im Internet suchen/ }).click(); await p.getByRole('button', { name:/Testwasser nur/ }).click(); await titel(p, 'Testwasser');
  assert(p.url().endsWith('#s=pubchem/962')); assert.equal(await p.locator('#titelFormel').textContent(), 'H₂O'); assert.equal(await p.locator('#kasten').getAttribute('href'), 'https://holgerbuick.github.io/baukasten/?apps=chemie');
  await tippe(p, 0); await p.locator('#karte h1', { hasText:'Sauerstoffatom' }).waitFor();
  const vorher = anfragen; await p.unrouteAll(); await p.reload(); await da(p); await titel(p, 'Testwasser'); assert.equal(anfragen, vorher, 'gemerkt, kein neuer Abruf');
  await p.locator('#wahl').click(); assert.equal(await p.locator('#funde h3', { hasText:'Aus dem Internet' }).count(), 1);
});
pruefe('Internet: Link allein genügt; ohne 3D-Form und bei Überlastung ein klarer Satz', async p => {
  let status = 404; await netz(p, () => status === 200 ? antwort(200, WASSER, 'text/plain') : antwort(status, ''));
  await p.goto(ADR + '#s=pubchem/962'); await da(p); await p.getByText('keine 3D-Form').waitFor(); await titel(p, 'Koffein');
  status = 503; await p.evaluate(() => location.hash = '#s=pubchem/962.0'); await p.getByText('überlastet').waitFor({ timeout:8000 });
  status = 200; await p.evaluate(() => location.hash = '#s=pubchem/962.1'); await titel(p, 'PubChem 962'); assert.equal(await p.evaluate(() => chemie.atom), 1);
}, { fehlerErwartet:true });

const nur = process.argv[2]; let fehler = 0, n = 0;
for (const { name, tu, fehlerErwartet } of pruefungen) {
  if (nur && !name.includes(nur)) continue; n++;
  const k = await browser.newContext({ viewport:{ width:390, height:780 }, hasTouch:false }), p = await k.newPage(), log = [];
  p.on('pageerror', e => log.push(e.message)); p.on('console', m => m.type() === 'error' && !/favicon/.test(m.text()) && log.push(m.text()));
  try { await tu(p); assert.deepEqual(fehlerErwartet ? log.filter(m => !/status of (404|503)/.test(m)) : log, []); console.log('✓', name); } catch (e) { fehler++; console.log('✗', name, '\n ', e.message.split('\n').slice(0, 6).join('\n  '), log.join(' | ')); }
  await k.close();
}
await browser.close(); server.close();
console.log(fehler ? `${fehler} von ${n} schlagen fehl` : `Alle ${n} Prüfungen bestanden`); process.exit(fehler ? 1 : 0);
