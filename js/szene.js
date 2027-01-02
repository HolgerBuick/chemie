// Die 3D-Ansicht: baut aus Atomen und Bindungen ein Bild, dreht, vergrößert, meldet Angetipptes. Kennt keine Oberfläche.
import * as T from 'three';
import { OrbitControls } from '../lib/OrbitControls.js';

export class Szene {
  /** ort: Element für das Bild · getippt(atomNummer | null) · rand(): {oben, unten} in Pixeln, die verdeckt sind */
  constructor(ort, { getippt, rand }) {
    this.ort = ort; this.rand = rand; this.atome = []; this.gewaehlt = []; this.buchstaben = false; this.bewegt = false;
    this.bild = new T.WebGLRenderer({ antialias:true, alpha:true }); this.bild.setPixelRatio(Math.min(2, devicePixelRatio)); ort.append(this.bild.domElement);
    this.welt = new T.Scene(); this.kamera = new T.PerspectiveCamera(30, 1, .1, 2000);
    const licht = new T.DirectionalLight('#ffffff', 2); licht.position.set(-3, 4, 5); this.kamera.add(licht);
    this.welt.add(this.kamera, new T.HemisphereLight('#ffffff', '#5a6480', 1.6));
    this.gruppe = new T.Group(); this.welt.add(this.gruppe);
    this.steuer = new OrbitControls(this.kamera, this.bild.domElement);
    // Mausrad: eine Raste zählt wie in ChronoGlobe rund ein Viertel; Zwei-Finger-Zoom bleibt eins zu eins
    this.bild.domElement.addEventListener('wheel', () => this.steuer.zoomSpeed = 5, { capture:true, passive:true });
    this.bild.domElement.addEventListener('pointerdown', () => this.steuer.zoomSpeed = 1, { capture:true });
    this.drehen = hbDrehen.kamera(this.steuer); // frei drehen, in allen Apps gleich
    this.steuer.addEventListener('change', () => this.male()); this.steuer.addEventListener('start', () => this.bewegt = true);
    this.kugel = new T.SphereGeometry(1, 32, 24); this.walze = new T.CylinderGeometry(1, 1, 1, 16, 1, true);
    this.stoffe = new Map(); this.schilder = new Map(); this.#tippen(getippt);
    new ResizeObserver(() => this.groesse()).observe(ort);
  }
  stoff(farbe) { let s = this.stoffe.get(farbe); if (!s) this.stoffe.set(farbe, s = new T.MeshStandardMaterial({ color:farbe, roughness:.4, metalness:.05 })); return s; }
  schild(e) {
    let s = this.schilder.get(e);
    if (!s) { const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d');
      g.font = '700 76px system-ui, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineWidth = 12; g.strokeStyle = '#000b'; g.strokeText(e, 64, 68); g.fillStyle = '#fff'; g.fillText(e, 64, 68);
      this.schilder.set(e, s = new T.SpriteMaterial({ map:new T.CanvasTexture(c), transparent:true })); }
    return s;
  }
  /** v: {atome:[[element,x,y,z]], bindungen:[[a,b,ordnung]]} · neu: Blick zurücksetzen */
  zeige(v, elemente, art, neu = true) {
    this.gruppe.clear(); this.v = v; this.elemente = elemente; this.art = art; this.gewaehlt = [];
    this.atome = v.atome.map(([e, x, y, z], nr) => {
      const k = new T.Mesh(this.kugel, this.stoff(elemente[e].farbe)), r = art.kugel(elemente[e]);
      k.position.set(x, y, z); k.scale.setScalar(r); k.userData = { nr, r, e }; this.gruppe.add(k);
      const s = new T.Sprite(this.schild(e)); s.scale.setScalar(Math.max(.42, r * 1.05)); s.visible = this.buchstaben; s.raycast = () => {}; this.gruppe.add(s); k.userData.schild = s;
      return k;
    });
    if (art.stab) for (const [a, b, ordnung] of v.bindungen) this.#bindung(a, b, art.mehrfach ? ordnung : 1, art.stab);
    if (neu) this.bewegt = false;
    if (!this.bewegt) this.blick(); else this.male();
  }
  // Jede Bindung ist zweifarbig: jede Hälfte in der Farbe ihres Atoms. Mehrfache liegen in der Ebene der Nachbarn.
  #bindung(a, b, ordnung, r) {
    const p = this.atome[a].position, q = this.atome[b].position, entlang = q.clone().sub(p), l = entlang.length(); entlang.normalize();
    const nachbar = this.v.bindungen.flatMap(([x, y]) => x === a && y !== b ? [y] : y === a && x !== b ? [x] : x === b && y !== a ? [y] : y === b && x !== a ? [x] : [])[0];
    let quer = nachbar === undefined ? new T.Vector3(0, 1, 0) : this.atome[nachbar].position.clone().sub(p);
    quer.addScaledVector(entlang, -quer.dot(entlang));
    if (quer.lengthSq() < 1e-4) quer = new T.Vector3(0, 0, 1).cross(entlang);
    if (quer.lengthSq() < 1e-4) quer.set(0, 1, 0);
    quer.normalize();
    const dick = ordnung > 1 ? r * .65 : r, abstand = r * 1.9, dreh = new T.Quaternion().setFromUnitVectors(new T.Vector3(0, 1, 0), entlang);
    for (let i = 0; i < ordnung; i++) for (const [von, anteil] of [[a, .25], [b, .75]]) {
      const s = new T.Mesh(this.walze, this.stoff(this.elemente[this.v.atome[von][0]].farbe));
      s.position.copy(p).addScaledVector(entlang, l * anteil).addScaledVector(quer, (i - (ordnung - 1) / 2) * abstand);
      s.quaternion.copy(dreh); s.scale.set(dick, l / 2, dick); s.raycast = () => {}; this.gruppe.add(s);
    }
  }
  setzeBuchstaben(an) { this.buchstaben = an; for (const k of this.atome) k.userData.schild.visible = an; this.male(); }
  /** Hebt Atome mit einem leuchtenden Rand hervor */
  hebe(nummern) {
    this.gewaehlt = nummern;
    this.rahmen ??= new T.MeshBasicMaterial({ color:'#4fd1c5', side:T.BackSide });
    for (const k of this.atome) {
      const an = nummern.includes(k.userData.nr);
      if (an && !k.userData.rand) { const h = new T.Mesh(this.kugel, this.rahmen); h.scale.setScalar(1 + .09 / k.userData.r); h.raycast = () => {}; k.add(h); k.userData.rand = h; }
      else if (!an && k.userData.rand) { k.remove(k.userData.rand); k.userData.rand = null; }
    }
    this.male();
  }
  /** Von vorn, so groß, dass alles in die freie Fläche passt */
  blick() {
    const b = this.ort.clientWidth, h = this.ort.clientHeight; if (!b || !h || !this.atome.length) return;
    const { oben, unten } = this.rand(), frei = Math.max(80, h - oben - unten);
    let rx = 0, ry = 0, rz = 0;
    for (const k of this.atome) { const { x, y, z } = k.position, r = k.userData.r; rx = Math.max(rx, Math.abs(x) + r); ry = Math.max(ry, Math.abs(y) + r); rz = Math.max(rz, Math.abs(z) + r); }
    rx = Math.max(rx, 1.4); ry = Math.max(ry, 1.4);
    const t = Math.tan(T.MathUtils.degToRad(15)), d = 1.12 * Math.max(ry / (t * frei / h), rx / (t * b / h)) + rz;
    this.drehen.aufrecht(); this.steuer.target.set(0, 0, 0); this.kamera.position.set(0, 0, d); this.steuer.minDistance = 4; this.steuer.maxDistance = d * 3;
    this.kamera.setViewOffset(b, h, 0, (unten - oben) / 2, b, h); this.steuer.update(); this.male();
  }
  groesse() {
    const b = this.ort.clientWidth, h = this.ort.clientHeight; if (!b || !h) return;
    this.bild.setSize(b, h); this.kamera.aspect = b / h; this.kamera.updateProjectionMatrix();
    if (!this.bewegt) this.blick(); else this.male();
  }
  male() {
    if (this.wartet) return; this.wartet = true;
    requestAnimationFrame(() => {
      this.wartet = false; this.kamera.updateMatrixWorld();
      if (this.buchstaben) { const auge = this.kamera.position, zu = new T.Vector3();
        for (const k of this.atome) k.userData.schild.position.copy(k.position).addScaledVector(zu.copy(auge).sub(k.position).normalize(), k.userData.r + .05); }
      this.bild.render(this.welt, this.kamera);
    });
  }
  /** Bildschirmpunkt eines Atoms (für Tests) */
  punkt(nr) { this.kamera.updateMatrixWorld(); const p = this.atome[nr].position.clone().project(this.kamera), r = this.bild.domElement.getBoundingClientRect(); return { x:r.left + (p.x + 1) / 2 * r.width, y:r.top + (1 - p.y) / 2 * r.height }; }
  #tippen(getippt) {
    const el = this.bild.domElement, finger = new Set(), strahl = new T.Raycaster(); let start = null;
    el.addEventListener('pointerdown', e => { finger.add(e.pointerId); start = finger.size === 1 ? { x:e.clientX, y:e.clientY } : null; });
    el.addEventListener('pointercancel', e => { finger.delete(e.pointerId); start = null; });
    el.addEventListener('pointerup', e => {
      finger.delete(e.pointerId); if (!start || Math.hypot(e.clientX - start.x, e.clientY - start.y) > 8) return; start = null;
      const r = el.getBoundingClientRect(); this.kamera.updateMatrixWorld();
      // Fingerkuppen sind breit: neben kleinen Atomen zählt ein Umkreis
      for (const [dx, dy] of [[0, 0], [10, 0], [-10, 0], [0, 10], [0, -10], [8, 8], [-8, -8], [8, -8], [-8, 8]]) {
        strahl.setFromCamera(new T.Vector2((e.clientX + dx - r.left) / r.width * 2 - 1, 1 - (e.clientY + dy - r.top) / r.height * 2), this.kamera);
        const t = strahl.intersectObjects(this.atome, false)[0]; if (t) return getippt(t.object.userData.nr);
      }
      getippt(null);
    });
  }
}
