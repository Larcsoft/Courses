import { L, couleur } from './langue.js';
// Dessin du terrain et des robots vus de dessus
import { ROBOT } from './simulation.js';
import { TEINTES } from './monde.js';

const LED = { rouge: '#ff3b30', orange: '#ff9500', jaune: '#ffd60a', vert: '#34c759', cyan: '#32d4f5', bleu: '#0a84ff', violet: '#bf5af2', blanc: '#ffffff' };

function rr(c, x, y, w, h, r) { c.beginPath(); c.roundRect(x, y, w, h, r); }

export function dessiner(canvas, sim, options) {
  const c = canvas.getContext('2d'), def = sim.def, dpr = window.devicePixelRatio || 1;
  const W = canvas.clientWidth, H = canvas.clientHeight;
  if (canvas.width !== Math.round(W * dpr) || canvas.height !== Math.round(H * dpr)) { canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr); }
  const m = 14, k = Math.min((W - 2 * m) / def.W, (H - 2 * m) / def.H);
  const ox = (W - def.W * k) / 2, oy = (H - def.H * k) / 2;
  c.setTransform(dpr, 0, 0, dpr, 0, 0); c.clearRect(0, 0, W, H);
  c.setTransform(dpr * k, 0, 0, -dpr * k, dpr * ox, dpr * (oy + def.H * k));
  c.imageSmoothingEnabled = true;
  c.save(); c.scale(1, -1); c.drawImage(sim.sol, 0, -def.H, def.W, def.H); c.restore();

  // maisons : étiquettes
  for (const h of def.maisons || []) texte(c, (h.nom || L(`Maison ${h.c}`, `${couleur(h.c)} house`)), h.x + h.w / 2, h.y + h.h / 2, 42, h.c === 'jaune' ? '#5b4a00' : '#fff');
  // fromage
  if (def.fromage) {
    const f = def.fromage; c.save(); c.translate(f.x, f.y);
    c.fillStyle = '#ffcf3f'; c.strokeStyle = '#c98f00'; c.lineWidth = 6;
    c.beginPath(); c.moveTo(-70, -45); c.lineTo(70, -45); c.lineTo(70, 35); c.lineTo(-70, 0); c.closePath(); c.fill(); c.stroke();
    c.fillStyle = '#e6a800'; for (const [x, y, r] of [[30, -15, 12], [-20, -25, 9], [50, 15, 8]]) { c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); }
    c.restore();
  }
  // traces
  if (options.trace) for (const r of sim.robots) {
    c.strokeStyle = 'rgba(224,123,18,.55)'; c.lineWidth = 8; c.lineJoin = 'round'; c.beginPath();
    r.trace.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y))); c.lineTo(r.x, r.y); c.stroke();
  }
  // roches martiennes
  for (const k of sim.roches || []) {
    c.fillStyle = 'rgba(0,0,0,.18)'; c.beginPath(); c.arc(k.x + 10, k.y - 10, k.r, 0, 7); c.fill();
    c.fillStyle = '#8a5a3c'; c.strokeStyle = '#5d3a24'; c.lineWidth = 6; c.beginPath();
    for (let i = 0; i < 9; i++) { const a = i / 9 * Math.PI * 2, rr2 = k.r * (0.86 + 0.14 * Math.sin(i * 2.7 + k.x)); i ? c.lineTo(k.x + Math.cos(a) * rr2, k.y + Math.sin(a) * rr2) : c.moveTo(k.x + Math.cos(a) * rr2, k.y + Math.sin(a) * rr2); }
    c.closePath(); c.fill(); c.stroke();
    c.fillStyle = 'rgba(255,255,255,.18)'; c.beginPath(); c.arc(k.x - k.r * 0.3, k.y + k.r * 0.3, k.r * 0.3, 0, 7); c.fill();
  }
  // murs
  c.strokeStyle = def.couleurMur; c.lineWidth = def.epaisseur; c.lineCap = 'square';
  c.beginPath(); for (const [x1, y1, x2, y2] of def.murs) { c.moveTo(x1, y1); c.lineTo(x2, y2); } c.stroke();
  // colis
  for (const p of [...sim.colis].sort((a, b) => (a.porte ? 1 : 0) - (b.porte ? 1 : 0))) {
    c.fillStyle = '#c8a47a'; c.strokeStyle = '#7a5a36'; c.lineWidth = 5;
    rr(c, p.x - p.r, p.y - p.r, 2 * p.r, 2 * p.r, 6); c.fill(); c.stroke();
    c.fillStyle = TEINTES[p.c]; c.fillRect(p.x - p.r * 0.6, p.y - 10, p.r * 1.2, 20);
    if (p.livre) { c.strokeStyle = '#1b7f3a'; c.lineWidth = 8; c.beginPath(); c.arc(p.x, p.y, p.r + 14, 0, 7); c.stroke(); }
  }
  // robots
  for (const r of sim.robots) robot(c, sim, r, options);
}

function texte(c, t, x, y, taille, couleur) {
  c.save(); c.translate(x, y); c.scale(1, -1); c.font = `700 ${taille}px Roboto, Arial, sans-serif`;
  c.fillStyle = couleur; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(t, 0, 0); c.restore();
}

function robot(c, sim, r, options) {
  // rayon des ultrasons
  if (options.capteurs) {
    const d = sim.distance(r) * 10, ux = Math.cos(r.a), uy = Math.sin(r.a);
    const x0 = r.x + ux * ROBOT.avantUS, y0 = r.y + uy * ROBOT.avantUS;
    c.strokeStyle = 'rgba(15,163,177,.6)'; c.lineWidth = 5; c.setLineDash([16, 12]);
    c.beginPath(); c.moveTo(x0, y0); c.lineTo(x0 + ux * Math.min(d, 3000), y0 + uy * Math.min(d, 3000)); c.stroke(); c.setLineDash([]);
  }
  c.save(); c.translate(r.x, r.y); c.rotate(r.a);
  // ombre
  c.fillStyle = 'rgba(0,0,0,.18)'; rr(c, -72, -70, 160, 140, 22); c.fill();
  // roues
  c.fillStyle = '#1d1d1f'; rr(c, -32, 52, 64, 24, 6); c.fill(); rr(c, -32, -76, 64, 24, 6); c.fill();
  // châssis
  c.fillStyle = '#2f7de1'; c.strokeStyle = '#1c4f97'; c.lineWidth = 4; rr(c, -75, -52, 155, 104, 16); c.fill(); c.stroke();
  // shield (batterie)
  c.fillStyle = '#3a3d45'; rr(c, -60, -34, 70, 68, 8); c.fill();
  // CyberPi + LED
  const led = r.led ? LED[r.led] : null;
  if (led) { c.shadowColor = led; c.shadowBlur = 40; }
  c.fillStyle = '#f5f6f8'; rr(c, -44, -42, 34, 84, 8); c.fill(); c.shadowBlur = 0;
  c.fillStyle = led || '#c7ccd6'; for (const y of [-34, -17, 0, 17, 34]) { c.beginPath(); c.arc(-40, y, 4, 0, 7); c.fill(); }
  c.fillStyle = '#20232a'; c.fillRect(-36, -13, 22, 26);
  // capteur à ultrasons (deux « yeux »)
  c.fillStyle = '#16a3c9'; rr(c, 62, -30, 20, 60, 5); c.fill();
  c.fillStyle = '#d8dde6'; for (const y of [-15, 15]) { c.beginPath(); c.arc(80, y, 10, 0, 7); c.fill(); }
  // pince imprimée en 3D (facteur)
  if (sim.def.colis || sim.def.placerColis) {
    c.fillStyle = '#8d6e4a'; const ouv = r.pinceFermee ? 40 : 58;
    c.fillRect(84, ouv, 90, 9); c.fillRect(84, -ouv - 9, 90, 9); c.fillRect(80, -ouv - 9, 10, 2 * ouv + 18);
    c.fillStyle = '#e07b12'; c.beginPath(); c.arc(92, 0, 7, 0, 7); c.fill();
  }
  // flèche avant
  c.fillStyle = 'rgba(255,255,255,.85)'; c.beginPath(); c.moveTo(48, 0); c.lineTo(26, 14); c.lineTo(26, -14); c.fill();
  c.restore();
  // sondes du capteur de ligne (couleur vue)
  if (options.capteurs) for (const id of Object.keys(ROBOT.sondes)) {
    const [x, y] = sim.posSonde(r, id), col = sim.couleurSonde(r, id);
    c.fillStyle = TEINTES[col]; c.strokeStyle = '#e07b12'; c.lineWidth = 3; c.beginPath(); c.arc(x, y, 7, 0, 7); c.fill(); c.stroke();
  }
  if (sim.robots.length > 1) texte(c, String(r.numero), r.x, r.y - 105, 48, '#fff');
}
