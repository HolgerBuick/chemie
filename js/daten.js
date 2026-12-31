// Die Verbindungen und ihre Kennungen. Weiß nichts von Darstellung und Bedienung.
// Kennung: „molekuele/<verbindung>“, ein Atom „molekuele/<verbindung>.<nummer>“ (dieselben wie in der Konsole).
export const PAKET = 'molekuele';
import { NETZPAKET, WEITERE } from './netz.js';
const lies = async adresse => { const a = await fetch(adresse); if (!a.ok) throw Error(a.status + ' ' + adresse); return a.json(); };
const zahlen = t => t.normalize('NFKC');   // H₂O wie H2O

export async function lade() {
  const [daten, namen] = await Promise.all([lies('daten/molekuele.json'), lies('daten/namen.json').catch(() => ({}))]);
  return new Daten(daten, namen);
}

export class Daten {
  /** namen: weitere Namen aus den Büchern, je Verbindung (build/namen.py) */
  constructor({ gruppen, elemente, verbindungen }, namen = {}) {
    this.gruppen = gruppen; this.elemente = { ...WEITERE, ...elemente }; this.liste = verbindungen;
    this.netz = new Map();   // aus dem Internet geholt, nach PubChem-Nummer
    this.nach = new Map(verbindungen.map(v => [v.id, v]));
    this.register = window.hbRegister(verbindungen, v => [v.name, ...v.auch, ...namen[v.id] ?? [], zahlen(v.formel)]);   // menue.js
    // Einzelne Atome: von jedem Element eines in jeder Verbindung („Sauerstoffatom“ in Wasser)
    this.atome = window.hbRegister(verbindungen.flatMap(v => [...new Set(v.atome.map(([e]) => e))].map(e => ({ v, atom:v.atome.findIndex(([x]) => x === e), name:this.elemente[e].name + 'atom' }))), a => [a.name]);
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
  /** Name, weitere Namen oder Formel (H2O wie H₂O) → [{ding, guete, auch}], das Beste zuerst. */
  suche(text) { return this.register(zahlen(text)).map(f => ({ ...f, auch:f.auch === zahlen(f.ding.formel) ? undefined : f.auch })); }
}
