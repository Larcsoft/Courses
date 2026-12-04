import { couleur } from './langue.js';
// Moteur de simulation du mBot2 vu de dessus. Unités : mm, secondes, radians.
import { TEINTES } from './monde.js';

export const ROBOT = {
  rayon: 78,        // encombrement (cercle de collision)
  voie: 118,        // écart entre les deux roues
  vmax: 600,        // mm/s à 100 % de puissance (200 tr/min, roue de 64 mm)
  avantUS: 82,      // position du capteur à ultrasons
  avantLigne: 72,   // position du capteur quadruple RGB
  sondes: { L2: 36, L1: 12, R1: -12, R2: -36 },
  pince: 128,       // centre du colis tenu par la pince
};
const PAS = 0.005;
const BATTEMENT = 0.6; // 100 battements par minute
// Estimation de la chaîne d'énergie (valeurs approchées, à comparer avec le vrai robot)
export const ENERGIE = {
  batterie: 2.5 * 3.7 * 3600, // 2500 mAh sous 3,7 V = 33 300 J
  repos: 0.6,                 // W : CyberPi, capteurs, LED éteintes
  led: 0.15,                  // W quand les LED sont allumées
  moteurVide: 0.4,            // W par moteur dès qu'il tourne
  moteurPleine: 1.6,          // W en plus à 100 % de puissance
  moteurBloque: 2.5,          // W par moteur bloqué contre un obstacle
};

class Arret extends Error {}

function distSeg(px, py, x1, y1, x2, y2) {
  const dx = x2 - x1, dy = y2 - y1, l = dx * dx + dy * dy;
  let t = l ? ((px - x1) * dx + (py - y1) * dy) / l : 0; t = Math.max(0, Math.min(1, t));
  return Math.hypot(px - x1 - t * dx, py - y1 - t * dy);
}
function rayonSegment(ox, oy, ux, uy, x1, y1, x2, y2) {
  const ex = x2 - x1, ey = y2 - y1, d = ux * ey - uy * ex;
  if (Math.abs(d) < 1e-9) return Infinity;
  const t = ((x1 - ox) * ey - (y1 - oy) * ex) / d, s = ((x1 - ox) * uy - (y1 - oy) * ux) / d;
  return t >= 0 && s >= 0 && s <= 1 ? t : Infinity;
}
function rayonCercle(ox, oy, ux, uy, cx, cy, r) {
  const fx = ox - cx, fy = oy - cy, b = fx * ux + fy * uy, c = fx * fx + fy * fy - r * r, h = b * b - c;
  if (h < 0) return Infinity; const t = -b - Math.sqrt(h); return t >= 0 ? t : Infinity;
}

export class Simulation {
  constructor(def, audio) {
    this.def = def; this.audio = audio;
    this.sol = document.createElement('canvas');
    this.sol.width = Math.round(def.W / 2); this.sol.height = Math.round(def.H / 2);
    const c = this.sol.getContext('2d', { willReadFrequently: true });
    c.setTransform(0.5, 0, 0, -0.5, 0, def.H / 2); def.sol(c);
    this.pixels = c.getImageData(0, 0, this.sol.width, this.sol.height).data;
    this.remettre();
  }

  remettre() {
    this.temps = 0; this.fini = false; this.message = null; this.enMarche = false;
    this.attentes = []; this.ticks = [];
    this.robots = this.def.departs.map((d, i) => ({
      numero: i + 1, x: d.x, y: d.y, a: d.a, vg: 0, vd: 0, chocs: 0, bloque: false,
      led: null, ecran: '', joules: 0, porte: null, pinceFermee: false, trace: [[d.x, d.y]], odo: 0, rot: 0, t0: 0, arret: false,
    }));
    this.roches = this.def.placerRoches ? this.def.placerRoches() : (this.def.roches || []);
    this.colis = this.def.placerColis ? this.def.placerColis() : (this.def.colis || []).map(p => ({ ...p }));
    this.dernierBattement = 0;
  }

  get etat() { return this; }

  // ---------- Capteurs ----------
  couleurAu(x, y) {
    const px = Math.floor(x / 2), py = Math.floor((this.def.H - y) / 2);
    if (px < 0 || py < 0 || px >= this.sol.width || py >= this.sol.height) return 'blanc';
    const i = (py * this.sol.width + px) * 4, r = this.pixels[i], g = this.pixels[i + 1], b = this.pixels[i + 2];
    if (r + g + b < 200) return 'noir';
    let best = 'blanc', bd = Infinity;
    for (const [nom, hex] of Object.entries(TEINTES)) {
      if (nom === 'noir') continue;
      const R = parseInt(hex.slice(1, 3), 16), G = parseInt(hex.slice(3, 5), 16), B = parseInt(hex.slice(5, 7), 16);
      const d = (R - r) ** 2 + (G - g) ** 2 + (B - b) ** 2; if (d < bd) { bd = d; best = nom; }
    }
    return bd < 9000 ? best : 'blanc';
  }
  posSonde(r, id) {
    const c = Math.cos(r.a), s = Math.sin(r.a), l = ROBOT.sondes[id];
    return [r.x + c * ROBOT.avantLigne - s * l, r.y + s * ROBOT.avantLigne + c * l];
  }
  couleurSonde(r, id) { return this.couleurAu(...this.posSonde(r, id)); }
  ecart(r) {
    const vus = Object.keys(ROBOT.sondes).filter(id => this.couleurSonde(r, id) === 'noir');
    if (!vus.length) return 0;
    const m = vus.reduce((t, id) => t + ROBOT.sondes[id], 0) / vus.length;
    return Math.round(-m / 36 * 100);
  }
  distance(r) {
    const ox = r.x + Math.cos(r.a) * ROBOT.avantUS, oy = r.y + Math.sin(r.a) * ROBOT.avantUS;
    let best = Infinity; const ep = this.def.epaisseur / 2;
    for (const da of [-0.14, 0, 0.14]) {
      const ux = Math.cos(r.a + da), uy = Math.sin(r.a + da);
      for (const [x1, y1, x2, y2] of this.def.murs) best = Math.min(best, rayonSegment(ox, oy, ux, uy, x1, y1, x2, y2) - ep);
      for (const p of this.colis) if (!p.porte) best = Math.min(best, rayonCercle(ox, oy, ux, uy, p.x, p.y, p.r));
      for (const k of this.roches) best = Math.min(best, rayonCercle(ox, oy, ux, uy, k.x, k.y, k.r));
      for (const o of this.robots) if (o !== r) best = Math.min(best, rayonCercle(ox, oy, ux, uy, o.x, o.y, ROBOT.rayon * 0.8));
    }
    if (!isFinite(best) || best > 3000) return 300;
    return Math.max(3, Math.round(best) / 10);
  }

  // ---------- Physique ----------
  libre(r, x, y) {
    const ep = this.def.epaisseur / 2;
    for (const [x1, y1, x2, y2] of this.def.murs) if (distSeg(x, y, x1, y1, x2, y2) < ROBOT.rayon + ep) return false;
    for (const o of this.robots) if (o !== r && Math.hypot(o.x - x, o.y - y) < 2 * ROBOT.rayon * 0.85) return false;
    for (const k of this.roches) if (Math.hypot(k.x - x, k.y - y) < ROBOT.rayon + k.r) return false;
    return true;
  }
  colisLibre(p, x, y) {
    const ep = this.def.epaisseur / 2;
    for (const [x1, y1, x2, y2] of this.def.murs) if (distSeg(x, y, x1, y1, x2, y2) < p.r + ep) return false;
    for (const q of this.colis) if (q !== p && !q.porte && Math.hypot(q.x - x, q.y - y) < p.r + q.r) return false;
    for (const k of this.roches || []) if (Math.hypot(k.x - x, k.y - y) < p.r + k.r) return false;
    return true;
  }
  energie(r, dt) {
    let p = ENERGIE.repos + (r.led ? ENERGIE.led : 0);
    for (const vm of [r.vg, r.vd]) if (vm) p += r.bloque ? ENERGIE.moteurBloque : ENERGIE.moteurVide + ENERGIE.moteurPleine * Math.abs(vm) / ROBOT.vmax;
    r.joules += p * dt;
  }
  batterie(r) { return Math.max(0, Math.round(1000 - r.joules / ENERGIE.batterie * 1000) / 10); }
  // Pince imprimée en 3D (instrument) : le colis porté est tenu devant le robot
  posPince(r, x = r.x, y = r.y, a = r.a) { return [x + Math.cos(a) * ROBOT.pince, y + Math.sin(a) * ROBOT.pince]; }
  colisDevant(r) {
    const [px, py] = this.posPince(r);
    let best = null, bd = 75;
    for (const p of this.colis) if (!p.porte) { const d = Math.hypot(p.x - px, p.y - py); if (d < bd) { bd = d; best = p; } }
    return best;
  }
  deplacer(r, dt) {
    const v = (r.vg + r.vd) / 2, w = (r.vd - r.vg) / ROBOT.voie;
    r.odo += v * dt; r.rot += w * dt;
    if (!v && !w) return;
    const na = r.a + w * dt, nx = r.x + v * Math.cos(r.a + w * dt / 2) * dt, ny = r.y + v * Math.sin(r.a + w * dt / 2) * dt;
    const porte = r.porte;
    const porteLibre = (x, y, a) => { if (!porte) return true; const [qx, qy] = this.posPince(r, x, y, a); return this.colisLibre(porte, qx, qy); };
    // pousser les colis
    const sauve = this.colis.map(p => [p.x, p.y]); let ok = true;
    for (const p of this.colis) {
      if (p === porte) continue;
      const dx = p.x - nx, dy = p.y - ny, d = Math.hypot(dx, dy), min = ROBOT.rayon * 0.9 + p.r;
      if (d < min) {
        const k = (min - d) / (d || 1), qx = p.x + dx * k, qy = p.y + dy * k;
        if (this.colisLibre(p, qx, qy)) { p.x = qx; p.y = qy; } else { ok = false; }
      }
    }
    if (ok && this.libre(r, nx, ny) && porteLibre(nx, ny, na)) { r.x = nx; r.y = ny; r.a = na; r.bloque = false; }
    else {
      this.colis.forEach((p, i) => { [p.x, p.y] = sauve[i]; });
      if (this.libre(r, r.x, r.y) && porteLibre(r.x, r.y, na)) r.a = na; // les roues patinent, le robot peut encore pivoter
      if (!r.bloque) { r.chocs++; r.bloque = true; }
    }
    if (porte) [porte.x, porte.y] = this.posPince(r);
    const t = r.trace[r.trace.length - 1];
    if (Math.hypot(t[0] - r.x, t[1] - r.y) > 15) { r.trace.push([r.x, r.y]); if (r.trace.length > 4000) r.trace.shift(); }
  }
  pas() {
    this.temps += PAS;
    for (const r of this.robots) { this.deplacer(r, PAS); this.energie(r, PAS); }
    if (this.def.musique && this.enMarche) {
      const b = Math.floor(this.temps / BATTEMENT);
      if (b > this.dernierBattement) { this.dernierBattement = b; this.audio?.battement(b); }
    }
    const msg = this.def.verifier(this);
    if (msg) this.message = msg;
    const t = this.temps; const reste = [];
    for (const a of this.attentes) (t >= a.t ? a.ok() : reste.push(a)); this.attentes = reste;
    const ticks = this.ticks; this.ticks = []; ticks.forEach(f => f());
  }

  // ---------- Commandes données aux programmes ----------
  api(r) {
    const sim = this;
    const verif = () => { if (r.arret) throw new Arret(); };
    const attendre = s => new Promise(ok => sim.attentes.push({ t: sim.temps + Math.max(0, +s || 0), ok })).then(verif);
    const tick = () => new Promise(ok => sim.ticks.push(ok)).then(verif);
    const p2v = p => Math.max(-100, Math.min(100, +p || 0)) / 100 * ROBOT.vmax;
    return {
      numero: r.numero,
      tick, attendre,
      async rouler(g, d) { verif(); r.vg = p2v(g); r.vd = p2v(d); await tick(); },
      async roulerPendant(g, d, s) { verif(); r.vg = p2v(g); r.vd = p2v(d); await attendre(s); r.vg = r.vd = 0; },
      async avancerCm(cm) {
        verif(); const but = r.odo + cm * 10, sens = Math.sign(cm) || 1;
        r.vg = r.vd = sens * 0.5 * ROBOT.vmax;
        while ((but - r.odo) * sens > 0) await tick();
        r.vg = r.vd = 0;
      },
      async tournerDeg(deg) {
        verif(); const but = r.rot + deg * Math.PI / 180, sens = Math.sign(deg) || 1;
        r.vg = -sens * 0.35 * ROBOT.vmax; r.vd = sens * 0.35 * ROBOT.vmax;
        while ((but - r.rot) * sens > 0) await tick();
        r.vg = r.vd = 0;
      },
      distance: () => sim.distance(r),
      couleurSonde: id => sim.couleurSonde(r, id),
      ecart: () => sim.ecart(r),
      batterie: () => sim.batterie(r),
      async fermerPince() {
        verif(); r.pinceFermee = true; await attendre(0.4);
        const p = sim.colisDevant(r); if (p) { p.porte = true; r.porte = p; [p.x, p.y] = sim.posPince(r); }
      },
      async ouvrirPince() { verif(); r.pinceFermee = false; if (r.porte) { r.porte.porte = false; r.porte = null; } await attendre(0.4); },
      couleurColis: () => (sim.colisDevant(r) || {}).c || 'aucun',
      couleurPorte: () => (r.porte || {}).c || 'aucun',
      nomCouleur: c => couleur(c),
      porte: () => !!r.porte,
      energie: () => Math.round(r.joules * 10) / 10,
      minuteur: () => Math.round((sim.temps - r.t0) * 100) / 100,
      razMinuteur() { r.t0 = sim.temps; },
      led(c) { r.led = c; },
      afficher(t) { r.ecran = String(t); },
      async note(f, s) { verif(); sim.audio?.note(+f, +s); await attendre(s); },
      async prochainTemps() { verif(); const b = (Math.floor(sim.temps / BATTEMENT + 1e-6) + 1) * BATTEMENT; await attendre(b - sim.temps); },
      numeroTemps: () => Math.floor(sim.temps / BATTEMENT) + 1,
      stop() { r.arret = true; r.vg = r.vd = 0; throw new Arret(); },
    };
  }

  // Lance les scripts « quand on clique sur Lancer » pour chaque robot
  lancer(src, surErreur) {
    this.enMarche = true; this.programmes = [];
    for (const r of this.robots) {
      r.arret = false; r.t0 = this.temps;
      let scripts;
      try { scripts = new Function('R', src)(this.api(r)); } catch (e) { surErreur(e); return; }
      r.scripts = scripts;
      for (const s of scripts.filter(s => s.type === 'depart')) this.executer(s, r, surErreur);
    }
  }
  touche(n, surErreur) {
    const r = this.robots[0];
    if (!r.scripts || r.arret) return;
    for (const s of r.scripts.filter(s => s.type === 'bouton' && s.touche === String(n))) this.executer(s, r, surErreur);
  }
  executer(s, r, surErreur) {
    s.fn().catch(e => { if (!(e instanceof Arret)) surErreur(e); });
  }
  arreter() {
    this.enMarche = false;
    for (const r of this.robots) { r.arret = true; r.vg = r.vd = 0; }
    const a = this.attentes; this.attentes = []; a.forEach(x => x.ok());
    const t = this.ticks; this.ticks = []; t.forEach(f => f());
  }
}

export const PAS_SIMULATION = PAS;
