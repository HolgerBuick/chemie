// Stoffe, die nicht in den eigenen Daten stehen: Name → Nummer (Wikidata, versteht Deutsch), Nummer → 3D-Form (PubChem).
// Gesucht wird nur auf Knopfdruck. Gefundenes bleibt auf dem Gerät und geht danach auch ohne Netz.
export const NETZPAKET = 'pubchem';
const MERKE = 'chemie:netz', HOECHSTENS = 40;
const WD = 'https://query.wikidata.org/sparql?format=json&query=', PC = 'https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/';
// Elemente, die in den eigenen Daten nicht vorkommen: Name, Farbe, Radius im Kugel-Stab-Bild, voller Radius
export const WEITERE = Object.fromEntries(Object.entries({
  H:['Wasserstoff', '#f2f2f2', .25, 1.2], C:['Kohlenstoff', '#555b66', .38, 1.7], N:['Stickstoff', '#3d63dd', .37, 1.55], O:['Sauerstoff', '#e0412f', .36, 1.52],
  F:['Fluor', '#8fe04a', .36, 1.47], Cl:['Chlor', '#45b34a', .45, 1.75], Br:['Brom', '#a6402a', .5, 1.85], I:['Iod', '#8a2fb0', .55, 1.98], S:['Schwefel', '#e3c21c', .45, 1.8], P:['Phosphor', '#f08a24', .45, 1.8],
  B:['Bor', '#f0b0a0', .4, 1.92], Si:['Silicium', '#c8a878', .48, 2.1], Se:['Selen', '#d89000', .5, 1.9], As:['Arsen', '#bd80e3', .48, 1.85], Li:['Lithium', '#cc80ff', .5, 1.82], Na:['Natrium', '#9a5fd0', .5, 1.6],
  K:['Kalium', '#8f40d4', .6, 2.75], Mg:['Magnesium', '#6fbf30', .55, 1.73], Ca:['Calcium', '#3dcf60', .6, 2.31], Fe:['Eisen', '#c96a2b', .55, 1.95], Co:['Kobalt', '#e0699a', .55, 1.95], Zn:['Zink', '#7d80b0', .52, 1.39],
}).map(([e, [name, farbe, r, voll]]) => [e, { name, farbe, r, voll }]));

const gemerkt = () => { try { return JSON.parse(localStorage.getItem(MERKE)) ?? []; } catch { return []; } };
export const funde = gemerkt;
function merke(v) {
  try { localStorage.setItem(MERKE, JSON.stringify([v, ...gemerkt().filter(x => x.id !== v.id)].slice(0, HOECHSTENS))); } catch {}
}
const warte = ms => new Promise(ja => setTimeout(ja, ms));
/** Ein Abruf; „überlastet“ wird zweimal wiederholt. Fehler tragen einen Satz für die Person. */
async function hol(adresse) {
  for (let versuch = 0; ; versuch++) {
    const a = await fetch(adresse, { signal:AbortSignal.timeout(20000) }).catch(() => null);
    if (a?.ok) return a;
    if (a?.status === 404) throw Error('Dafür gibt es keine 3D-Form. Das ist oft bei sehr großen Stoffen, Salzen und Metallverbindungen so.');
    if (!a && !navigator.onLine) throw Error('Keine Verbindung zum Internet.');
    // Eine abgewiesene Anfrage sieht der Browser oft wie eine fehlende Verbindung (ohne Freigabe-Kopf)
    if (versuch === 2) throw Error(a ? 'Die Datenbank ist gerade überlastet. Bitte gleich noch einmal versuchen.' : 'Die Datenbank antwortet nicht. Bitte Verbindung prüfen und gleich noch einmal versuchen.');
    await warte(800 * (versuch + 1));
  }
}

/** Stoffe zu einem deutschen (oder englischen) Namen: [{cid, name, text}] */
export async function suche(wort) {
  const sicher = wort.replace(/["\\\n\r]/g, ' ').trim();
  const q = `SELECT ?cid ?de ?en ?d ?n WHERE { SERVICE wikibase:mwapi { bd:serviceParam wikibase:endpoint "www.wikidata.org"; wikibase:api "EntitySearch"; mwapi:search "${sicher}"; mwapi:language "de". ?item wikibase:apiOutputItem mwapi:item. ?n wikibase:apiOrdinal true. }
    ?item wdt:P662 ?cid. OPTIONAL{?item rdfs:label ?de FILTER(lang(?de)="de")} OPTIONAL{?item rdfs:label ?en FILTER(lang(?en)="en")} OPTIONAL{?item schema:description ?d FILTER(lang(?d)="de")} } ORDER BY ?n LIMIT 30`;
  const j = await (await hol(WD + encodeURIComponent(q))).json(), nach = new Map();
  for (const b of j.results.bindings) {
    const name = b.de?.value ?? b.en?.value ?? wort;
    // Ein Name, ein Treffer: Wikidata führt manche Stoffe mit mehreren Nummern
    if (/^\d+$/.test(b.cid.value) && name.length <= 50 && !nach.has(name)) nach.set(name, { cid:b.cid.value, name, text:b.d?.value ?? '' });
  }
  return [...nach.values()].slice(0, 8);
}

const tief = n => String(n).replace(/\d/g, z => '₀₁₂₃₄₅₆₇₈₉'[z]);
/** Hill-Schreibweise: C, H, dann nach dem Alphabet */
function formel(atome) {
  const z = new Map(); for (const [e] of atome) z.set(e, (z.get(e) ?? 0) + 1);
  const erst = z.has('C') ? ['C', ...z.has('H') ? ['H'] : []] : [];
  return [...erst, ...[...z.keys()].filter(e => !erst.includes(e)).sort()].map(e => e + (z.get(e) > 1 ? tief(z.get(e)) : '')).join('');
}
/** Liest eine MOL-Datei (V2000) und legt die Mitte in den Ursprung. */
export function lies(sdf) {
  const z = sdf.split('\n'), na = +z[3]?.slice(0, 3), nb = +z[3]?.slice(3, 6);
  if (!na) throw Error('Die Antwort der Datenbank ließ sich nicht lesen.');
  const atome = z.slice(4, 4 + na).map(l => [l.slice(31, 34).trim(), ...[0, 10, 20].map(i => +l.slice(i, i + 10))]);
  const mitte = [1, 2, 3].map(i => atome.reduce((s, a) => s + a[i], 0) / na);
  for (const a of atome) for (let i = 1; i <= 3; i++) a[i] = +(a[i] - mitte[i - 1]).toFixed(3);
  const bindungen = z.slice(4 + na, 4 + na + nb).map(l => [+l.slice(0, 3) - 1, +l.slice(3, 6) - 1, Math.min(+l.slice(6, 9), 3)]);
  return { atome, bindungen };
}

/** Die Verbindung zur Nummer, im selben Aufbau wie die eigenen Daten. `name` ist der gefundene deutsche Name. */
export async function lade(cid, name) {
  const da = gemerkt().find(v => v.id === cid); if (da) { merke(da); return da; }
  const { atome, bindungen } = lies(await (await hol(`${PC}${cid}/SDF?record_type=3d`)).text());
  name ??= await nameZu(cid);
  const v = { paket:NETZPAKET, id:cid, gruppe:'netz', name, auch:[], formel:formel(atome), pubchem:+cid, atome, bindungen,
    text:'Aus dem Internet geholt: eine gerechnete Form aus der Datenbank PubChem.' };
  merke(v);
  return v;
}
/** Für Links, die nur die Nummer tragen */
async function nameZu(cid) {
  try {
    const q = `SELECT ?l WHERE { ?i wdt:P662 "${cid}"; rdfs:label ?l. FILTER(lang(?l)="de") } LIMIT 1`;
    return (await (await hol(WD + encodeURIComponent(q))).json()).results.bindings[0]?.l.value ?? 'PubChem ' + cid;
  } catch { return 'PubChem ' + cid; }
}
