// Die Verbindungen und ihre Kennungen. Weiß nichts von Darstellung und Bedienung.
// Kennung: „molekuele/<verbindung>“, ein Atom „molekuele/<verbindung>.<nummer>“ (dieselben wie im Baukasten).
export const PAKET = 'molekuele';
import { NETZPAKET, WEITERE } from './netz.js';
const flach = t => t.normalize('NFKD').toLowerCase().replace(/[\u0300-\u036f]/g, '').replace(/ß/g, 'ss').replace(/[^a-z0-9]/g, '');

export async function lade(adresse = 'daten/molekuele.json') {
  const a = await fetch(adresse); if (!a.ok) throw Error(a.status + ' ' + adresse);
  return new Daten(await a.json());
}

export class Daten {
  constructor({ gruppen, elemente, verbindungen }) {
    this.gruppen = gruppen; this.elemente = { ...WEITERE, ...elemente }; this.liste = verbindungen;
    this.netz = new Map();   // aus dem Internet geholt, nach PubChem-Nummer
    this.nach = new Map(verbindungen.map(v => [v.id, v]));
  }
  /** Zur Kennung: die Verbindung und, falls gemeint, die Nummer eines Atoms. null, wenn es das nicht gibt. */
  finde(kennung) {
    const m = String(kennung).match(/^(molekuele|pubchem)\/([a-z0-9-]+)(?:\.(\d+))?$/), v = m && (m[1] === NETZPAKET ? this.netz : this.nach).get(m[2]);
    if (!v || m[3] !== undefined && !v.atome[+m[3]]) return null;
    return { v, atom:m[3] === undefined ? null : +m[3] };
  }
  kennung(v, atom = null) { return `${v.paket ?? PAKET}/${v.id}${atom === null ? '' : '.' + atom}`; }
  /** Nimmt eine Verbindung aus dem Internet auf, mit Namen für unbekannte Elemente */
  nimm(v) {
    for (const [e] of v.atome) this.elemente[e] ??= { name:e, farbe:'#d678c0', r:.5, voll:1.8 };
    this.netz.set(v.id, v); return v;
  }
  /** Womit ein Atom verbunden ist: [{atom, ordnung}] */
  nachbarn(v, atom) { return v.bindungen.flatMap(([a, b, ordnung]) => a === atom ? [{ atom:b, ordnung }] : b === atom ? [{ atom:a, ordnung }] : []); }
  /** Wie viele Atome von welchem Element, in der Reihenfolge ihres Auftretens */
  zaehle(v) { const z = new Map(); for (const [e] of v.atome) z.set(e, (z.get(e) ?? 0) + 1); return z; }
  /** Name, weitere Namen oder Formel (H2O wie H₂O). Treffer am Wortanfang zuerst. */
  suche(text) {
    const t = flach(text); if (!t) return this.liste;
    const rang = v => Math.min(...[v.name, ...v.auch, v.formel].map(n => flach(n) === t ? 0 : flach(n).startsWith(t) ? 1 : flach(n).includes(t) ? 2 : 9));
    return this.liste.map(v => [rang(v), v]).filter(([r]) => r < 9).sort((a, b) => a[0] - b[0]).map(([, v]) => v);
  }
}
