// Die Verbindungen und ihre Kennungen. Weiß nichts von Darstellung und Bedienung.
// Kennung: „molekuele/<verbindung>“, ein Atom „molekuele/<verbindung>.<nummer>“ (dieselben wie im Baukasten).
export const PAKET = 'molekuele';
const flach = t => t.normalize('NFKD').toLowerCase().replace(/[\u0300-\u036f]/g, '').replace(/ß/g, 'ss').replace(/[^a-z0-9]/g, '');

export async function lade(adresse = 'daten/molekuele.json') {
  const a = await fetch(adresse); if (!a.ok) throw Error(a.status + ' ' + adresse);
  return new Daten(await a.json());
}

export class Daten {
  constructor({ gruppen, elemente, verbindungen }) {
    this.gruppen = gruppen; this.elemente = elemente; this.liste = verbindungen;
    this.nach = new Map(verbindungen.map(v => [v.id, v]));
  }
  /** Zur Kennung: die Verbindung und, falls gemeint, die Nummer eines Atoms. null, wenn es das nicht gibt. */
  finde(kennung) {
    const m = String(kennung).match(/^molekuele\/([a-z0-9-]+)(?:\.(\d+))?$/), v = m && this.nach.get(m[1]);
    if (!v || m[2] !== undefined && !v.atome[+m[2]]) return null;
    return { v, atom:m[2] === undefined ? null : +m[2] };
  }
  kennung(v, atom = null) { return `${PAKET}/${v.id}${atom === null ? '' : '.' + atom}`; }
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
