// Bedienung: verbindet Daten, Ansicht und Adresse.
import { lade } from './daten.js';
import * as netz from './netz.js';
import { Szene } from './szene.js';
import { DARSTELLUNGEN } from './darstellungen.js';
import { DRIN, sage, imBaukasten } from './baukasten.js';

const $ = s => document.querySelector(s), ANFANG = 'molekuele/koffein';
const el = (name, was = {}, ...kinder) => { const e = document.createElement(name); for (const [k, w] of Object.entries(was)) if (k.startsWith('on')) e[k] = w; else e.setAttribute(k, w); e.append(...kinder.filter(k => k != null && k !== false)); return e; };
const merke = { lies:k => { try { return localStorage.getItem('chemie:' + k); } catch { return null; } }, schreib:(k, w) => { try { localStorage.setItem('chemie:' + k, w); } catch {} } };

let daten, szene, jetzt, atom = null, markiert = null;
let art = DARSTELLUNGEN.find(d => d.id === merke.lies('art')) ?? DARSTELLUNGEN[0];
let uhr; function melde(text, ms = 4000) { $('#meldung').textContent = text; clearTimeout(uhr); uhr = setTimeout(() => $('#meldung').textContent = '', ms); }

const kleinDrin = () => DRIN && innerHeight < 480;
const rand = () => ({ oben:kleinDrin() ? 44 : 64, unten:kleinDrin() ? 8 : $('footer').offsetHeight + 8 });
const punkt = e => el('span', { class:'punkt', style:'background:' + daten.elemente[e].farbe, 'aria-hidden':'true' });
const BINDUNG = { 1:'einfach', 2:'doppelt', 3:'dreifach' };

function maleKarte() {
  const v = jetzt, kristall = v.gruppe === 'kristalle', k = { replaceChildren:(...l) => $('#inhalt').replaceChildren(...l.filter(Boolean)) };
  if (atom === null) {
    k.replaceChildren(
      el('h1', {}, v.name, ' ', el('span', { class:'leise' }, v.formel)),
      v.auch.length ? el('p', { class:'leise' }, 'Auch: ' + v.auch.join(', ')) : null,
      el('p', {}, v.text),
      el('div', { class:'reihe' }, ...[...daten.zaehle(v)].map(([e, n]) => el('button', { type:'button', 'aria-pressed':String(markiert === e), onclick:() => markiere(e) }, punkt(e), `${n} ${daten.elemente[e].name}`))),
    );
  } else {
    const e = v.atome[atom][0], n = daten.nachbarn(v, atom);
    k.replaceChildren(
      el('h1', {}, punkt(e), ' ', daten.elemente[e].name + 'atom'),
      el('p', { class:'leise' }, `in ${v.name} · ${kristall ? 'Nachbarn' : 'verbunden mit'}: ${n.length}`),
      el('div', { class:'reihe' }, ...n.map(x => el('button', { type:'button', onclick:() => waehleAtom(x.atom) }, punkt(v.atome[x.atom][0]), daten.elemente[v.atome[x.atom][0]].name + (kristall ? '' : ' · ' + BINDUNG[x.ordnung])))),
      el('div', { class:'reihe' }, el('button', { type:'button', onclick:() => waehleAtom(null) }, `← ${v.name}`)),
    );
  }
  $('#karte').hidden = false; $('#karte').scrollTop = 0;
}
function markiere(e) {
  markiert = markiert === e ? null : e;
  szene.hebe(markiert ? jetzt.atome.flatMap(([x], i) => x === markiert ? [i] : []) : []); maleKarte();
}
/** Zeigt, was jetzt gilt, in Kopf, Karte und Adresse. */
function nachfuehren(neu = false) {
  const id = daten.kennung(jetzt, atom);
  maleKarte();
  $('#kasten').href = imBaukasten(jetzt.paket ? '' : id); $('#kasten').hidden = DRIN;
  // Allein gilt: ein anderes Molekül ist ein Schritt, zurück geht es mit der Zurück-Taste (in der Konsole führt der die Schritte)
  if (neu && !DRIN && location.hash.startsWith('#s=') && location.hash !== '#s=' + id) history.pushState(null, '', '#s=' + id);
  else history.replaceState(history.state, '', '#s=' + id);
}
function zeige(v, nr = null) {
  const neu = v !== jetzt; jetzt = v; atom = nr; markiert = null;
  $('#titel').textContent = v.name; $('#titelFormel').textContent = v.formel; document.title = v.name + ' · Chemie';
  nachfuehren(neu);   // erst die Karte, damit die Ansicht ihre Höhe kennt
  if (neu) szene.zeige(v, daten.elemente, art);
  szene.hebe(nr === null ? [] : [nr]);
  if (!v.paket) merke.schreib('zuletzt', v.id);
}
// Von der Person gewählt: die umgebende Seite erfährt es. Funde aus dem Internet kennt sie nicht, die bleiben hier.
const erzaehle = () => jetzt.paket || sage('gewaehlt', { id:daten.kennung(jetzt, atom) });
function waehleAtom(nr) { zeige(jetzt, nr); erzaehle(); }
function waehle(v) { wunsch++; zeige(v.paket ? daten.nimm(v) : v); erzaehle(); }

// ---------- Aus dem Internet ----------
let wunsch = 0;   // Nur die zuletzt gewünschte Antwort gilt
async function ausDemNetz(cid, name, nr = null, selbst = false) {
  const meiner = ++wunsch; melde('Wird aus dem Internet geholt …', 60000);
  try {
    const v = daten.nimm(await netz.lade(cid, name)); if (meiner !== wunsch) return;
    melde(''); zeige(v, v.atome[nr] ? nr : null);
  } catch (f) {
    if (meiner !== wunsch) return;
    melde(f.message, 7000); if (!jetzt) zeige(daten.finde(ANFANG).v);
  }
}

// Von außen angesteuert: #s=molekuele/wasser oder ein einzelnes Atom. Löst nie „gewaehlt“ aus.
function vonAdresse() {
  let roh = location.hash.match(/^#s=(.+)$/)?.[1] ?? '';
  try { roh = decodeURIComponent(roh); } catch {}
  const t = daten.finde(roh);
  if (t) { wunsch++; return zeige(t.v, t.atom); }
  const fern = roh.match(/^pubchem\/(\d+)(?:\.(\d+))?$/);
  if (fern) return ausDemNetz(fern[1], undefined, fern[2] === undefined ? null : +fern[2]);
  if (roh) melde('Dazu gibt es hier noch nichts.');
  if (!jetzt) zeige(daten.finde(ANFANG).v);   // frei anfangen; weitermachen geht über das Startbild (menue.js)
}

// ---------- Darstellung ----------
function maleArten() {
  $('#arten').replaceChildren(...DARSTELLUNGEN.map(d => el('button', { type:'button', 'aria-pressed':String(d === art), onclick:() => {
    art = d; merke.schreib('art', d.id); maleArten(); szene.zeige(jetzt, daten.elemente, art, false);
    szene.hebe(atom !== null ? [atom] : markiert ? jetzt.atome.flatMap(([x], i) => x === markiert ? [i] : []) : []);
  } }, d.name)), el('button', { type:'button', 'aria-pressed':String(szene.buchstaben), onclick:() => { szene.setzeBuchstaben(!szene.buchstaben); merke.schreib('buchstaben', szene.buchstaben ? '1' : ''); maleArten(); } }, 'Buchstaben'));
}

// ---------- Liste und Menü ----------
function maleListe() {
  const roh = $('#suche').value.trim(), text = roh.length < 2 ? '' : roh, l = text ? daten.suche(text).map(f => f.ding) : daten.liste;
  const knopf = v => el('button', { type:'button', ...jetzt && daten.kennung(v) === daten.kennung(jetzt) && { 'aria-pressed':'true' }, onclick:() => { $('#liste').close(); waehle(v); } }, v.name, el('span', {}, v.formel));
  const frueher = ausNetz(text), teil = frueher.length ? [el('h3', {}, 'Aus dem Internet'), ...frueher.map(knopf)] : [];
  $('#funde').replaceChildren(...!text ? [...daten.gruppen.flatMap(g => [el('h3', {}, g.name), ...l.filter(v => v.gruppe === g.id).map(knopf)]), ...teil]
    : [...l.length ? [el('h3', {}, `${l.length} gefunden`), ...l.map(knopf)] : [el('p', { class:'leise' }, 'Nichts gefunden.')], ...teil, ...text.length < 3 ? [] : [netzsuche(text)]]);
}
/** Was früher aus dem Internet geholt wurde. Die Konsole kennt es nicht und erfährt es nicht. */
const ausNetz = text => netz.funde().filter(v => !text || v.name.toLowerCase().includes(text.toLowerCase()));
// Suche (Lupe oben: menue.js, in der Konsole fragt dessen Suchfeld dasselbe)
window.hbSuche = text => Object.assign(daten ? daten.suche(text).map(({ ding:v, guete, auch }) => ({ name:v.name, text:v.formel, id:daten.kennung(v), guete, auch, tu:() => { schliesseListe(); waehle(v); } })).concat(daten.atome(text, { malus:() => 1 }).map(({ ding:a, guete }) => ({ name:`${a.name} (${a.v.name})`, text:a.v.formel, id:daten.kennung(a.v, a.atom), guete, tu:() => { schliesseListe(); wunsch++; zeige(a.v, a.atom); erzaehle(); } })))
  .sort((a, b) => a.guete - b.guete) : [], { laedt:!daten });
window.hbSuche.alles = true;
window.hbSuche.mehr = (text, zu) => el('div', {}, ...ausNetz(text).map(v => el('button', { type:'button', class:'hb-fund', onclick:() => { zu(); waehle(v); } }, v.name, el('small', {}, 'Aus dem Internet'))), text.length > 2 && daten && netzsuche(text, zu));
const schliesseListe = () => $('#liste').open && $('#liste').close();
/** Knopf unter den eigenen Treffern; erst ein Druck darauf schickt den Namen ins Internet */
function netzsuche(text, zu = schliesseListe) {
  const feld = el('div', { class:'netz' });
  const los = el('button', { type:'button', class:'suchen', onclick:async () => {
    feld.replaceChildren(el('p', { class:'leise', role:'status' }, 'Suche läuft …'));
    try {
      const treffer = await netz.suche(text);
      feld.replaceChildren(el('h3', {}, treffer.length ? 'Im Internet gefunden' : 'Auch im Internet nichts gefunden.'),
        ...treffer.map(f => el('button', { type:'button', onclick:() => { zu(); ausDemNetz(f.cid, f.name); } }, f.name, el('span', { class:'kurz' }, f.text))));
    } catch (f) { feld.replaceChildren(el('p', { class:'leise' }, f.message), los); }
  } });
  hbZeige(los, 'welt', `„${text}“ im Internet suchen`);
  feld.append(los);
  return feld;
}
// Braucht ein Fenster mehr Höhe, als der Rahmen hat, bittet die Seite um den ganzen Bildschirm
function oeffne(d) { if (kleinDrin()) sage('platz', { ganz:true }); d.showModal(); }
for (const d of document.querySelectorAll('dialog')) {
  d.addEventListener('close', () => sage('platz', { ganz:false }));
  d.addEventListener('click', e => { if (e.target === d || e.target.closest('[data-zu]')) d.close(); });
}
$('#wahl').onclick = () => { $('#suche').value = ''; maleListe(); oeffne($('#liste')); $('#liste').scrollTop = 0; };
$('#suche').oninput = maleListe;
$('#suche').onkeydown = e => { if (e.key === 'Enter') { e.preventDefault(); $('#funde button')?.click(); } };
$('#mehr').onclick = () => oeffne($('#menue'));

const ADRESSE = 'https://holgerbuick.github.io/chemie/';

// ---------- Ohne Netz ----------
// sw.js speichert alles beim ersten Besuch; die umgebende Seite erfährt, ob es geklappt hat.
if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js')
  .then(async r => {
    const w = r.installing ?? r.waiting ?? r.active;
    if (w.state !== 'activated') await new Promise((ja, nein) => w.addEventListener('statechange', () => w.state === 'activated' ? ja() : w.state === 'redundant' && nein(Error('nicht gespeichert'))));
    sage('offline', { fertig:1, gesamt:1 });
  }).catch(() => sage('offline', { fehler:true }));

// ---------- Start ----------
const passeAn = () => document.documentElement.classList.toggle('klein-drin', kleinDrin());
passeAn(); addEventListener('resize', passeAn);
try {
  daten = await lade();
  szene = new Szene($('#buehne'), { rand, getippt:nr => { if (nr !== atom) waehleAtom(nr); else if (nr === null && markiert) markiere(markiert); } });
  szene.buchstaben = !!merke.lies('buchstaben');
  maleArten(); vonAdresse(); szene.groesse();
  addEventListener('hashchange', vonAdresse);
  $('#laden').hidden = true;
  window.chemie = { daten, szene, get jetzt() { return jetzt; }, get atom() { return atom; } };
  sage('bereit');
} catch (f) {
  console.error(f); $('#laden').textContent = f.message.includes('WebGL') ? 'Dieses Gerät kann keine räumlichen Bilder zeigen.' : 'Konnte nicht laden. Besteht eine Verbindung?';
}
