// Simulateur mBot2 : interface (blocs + terrain + télécommande)
import * as Blockly from 'blockly/core';
import 'blockly/blocks';
import * as Fr from 'blockly/msg/fr';
import * as En from 'blockly/msg/en';
import { t as tr, coul, EN } from './langue.js';
import { definirBlocs, genererScripts, TOOLBOX } from './blocs.js';
import { EPREUVES as TOUTES } from './monde.js';
import { Simulation, PAS_SIMULATION } from './simulation.js';
import { dessiner } from './rendu.js';
import { EXEMPLES } from './exemples.js';

Blockly.setLocale(EN ? En : Fr);
// La page du cours ne montre que la mission rover ; la page Projet (data-mode="projet") montre le vrai défi.
const MODE = (document.getElementById('simulateur')?.dataset.mode === 'projet' || /[?&]defi\b/.test(location.search)) ? 'projet' : 'cours';
const EPREUVES = TOUTES.filter(e => e[MODE]);
definirBlocs();

const racine = document.getElementById('simulateur');
racine.innerHTML = `
<div class="sim-barre">
  <label>${tr('Épreuve', 'Challenge')} <select id="sim-epreuve">${EPREUVES.map(e => `<option value="${e.id}">${e.titre}</option>`).join('')}</select></label>
  <label>${tr('Terrain', 'Field')} <select id="sim-variante"></select></label>
  <span class="sim-sep"></span>
  <button id="sim-lancer" class="sim-btn sim-go" type="button">▶ ${tr('Lancer', 'Run')}</button>
  <button id="sim-arreter" class="sim-btn sim-stop" type="button">■ ${tr('Arrêter', 'Stop')}</button>
  <button id="sim-replacer" class="sim-btn" type="button">↺ ${tr('Replacer', 'Reset')}</button>
  <label>${tr('Vitesse', 'Speed')} <select id="sim-vitesse"><option value="1">× 1</option><option value="2">× 2</option><option value="4">× 4</option></select></label>
  <span class="sim-sep"></span>
  <button id="sim-exemple" class="sim-btn" type="button">${tr('Programme de départ', 'Starter program')}</button>
  <button id="sim-enregistrer" class="sim-btn" type="button">${tr('Enregistrer', 'Save')}</button>
  <label class="sim-btn sim-fichier">${tr('Ouvrir', 'Open')}<input id="sim-ouvrir" type="file" accept=".json,application/json"></label>
</div>
<p id="sim-consigne" class="sim-consigne"></p>
<div class="sim-zone">
  <div id="sim-blocs" class="sim-blocs" aria-label="${tr('Espace de programmation par blocs', 'Block programming area')}"></div>
  <div class="sim-droite">
    <div class="sim-scene"><canvas id="sim-canvas" aria-label="${tr('Terrain vu de dessus', 'Field seen from above')}"></canvas>
      <div id="sim-message" class="sim-message" hidden></div></div>
    <div class="sim-infos">
      <div class="sim-chrono"><span id="sim-temps">0${EN ? '.' : ','}0 s</span><span id="sim-score"></span></div>
      <div class="sim-ecran"><span>${tr('Écran du CyberPi', 'CyberPi screen')}</span><output id="sim-ecran"></output></div>
      <dl class="sim-capteurs">
        <div><dt>${tr('Ultrasons', 'Ultrasonic')}</dt><dd id="sim-dist">–</dd></div>
        <div><dt>${tr('Ligne', 'Line')} L2 L1 R1 R2</dt><dd id="sim-sondes"></dd></div>
        <div><dt>${tr('Écart à la ligne', 'Line deviation')}</dt><dd id="sim-ecart">–</dd></div>
        <div class="sim-energie"><dt>${tr('Énergie', 'Energy')}</dt><dd id="sim-energie">–</dd></div>
      </dl>
      <div class="sim-options"><label><input id="sim-trace" type="checkbox" checked> ${tr('trace du parcours', 'show the path')}</label>
        <label><input id="sim-voir" type="checkbox" checked> ${tr('montrer les capteurs', 'show the sensors')}</label></div>
      <div id="sim-tele" class="sim-tele" hidden>
        <p>${tr('Télécommande', 'Remote control')} <small>(${tr('flèches du clavier ou boutons', 'arrow keys or buttons')})</small></p>
        <div class="sim-croix">
          <button data-dir="haut" type="button" aria-label="${tr('Avancer', 'Forward')}">▲</button>
          <button data-dir="gauche" type="button" aria-label="${tr('Tourner à gauche', 'Turn left')}">◀</button>
          <button data-dir="droite" type="button" aria-label="${tr('Tourner à droite', 'Turn right')}">▶</button>
          <button data-dir="bas" type="button" aria-label="${tr('Reculer', 'Backward')}">▼</button>
        </div>
        <div class="sim-touches">${[1, 2, 3, 4].map(n => `<button data-touche="${n}" type="button">${n}</button>`).join('')}</div>
      </div>
    </div>
  </div>
</div>
<p id="sim-erreur" class="sim-erreur" hidden></p>`;

const $ = id => document.getElementById(id);
const ws = Blockly.inject($('sim-blocs'), {
  toolbox: TOOLBOX, renderer: 'zelos', media: window.SIM_MEDIA || new URL('blockly-media/', document.currentScript?.src || location.href).href, trashcan: true, sounds: false,
  zoom: { controls: true, wheel: true, startScale: 0.75, maxScale: 1.6, minScale: 0.4 },
  grid: { spacing: 24, length: 2, colour: '#dde3ee', snap: true }, move: { scrollbars: true, drag: true, wheel: false },
});

// ---------- Son ----------
let ctxAudio = null;
const audio = {
  ouvrir() { try { ctxAudio = ctxAudio || new (window.AudioContext || window.webkitAudioContext)(); ctxAudio.resume(); } catch (e) { ctxAudio = null; } },
  note(f, s) {
    if (!ctxAudio) return; const o = ctxAudio.createOscillator(), g = ctxAudio.createGain(), t = ctxAudio.currentTime;
    o.type = 'square'; o.frequency.value = f; g.gain.setValueAtTime(0.06, t); g.gain.exponentialRampToValueAtTime(0.001, t + Math.max(0.05, s / vitesse));
    o.connect(g).connect(ctxAudio.destination); o.start(t); o.stop(t + Math.max(0.05, s / vitesse) + 0.02);
  },
  battement(n) {
    if (!ctxAudio) return; const t = ctxAudio.currentTime, o = ctxAudio.createOscillator(), g = ctxAudio.createGain();
    o.frequency.setValueAtTime(n % 4 === 0 ? 150 : 110, t); o.frequency.exponentialRampToValueAtTime(40, t + 0.15);
    g.gain.setValueAtTime(0.35, t); g.gain.exponentialRampToValueAtTime(0.001, t + 0.18);
    o.connect(g).connect(ctxAudio.destination); o.start(t); o.stop(t + 0.2);
    const notes = [262, 330, 392, 330, 294, 349, 440, 349]; this.note(notes[n % 8], 0.25 * vitesse);
  },
};

// ---------- État ----------
let epreuve = EPREUVES[0], variante = 0, sim = null, vitesse = 1;
const cle = () => `simulateur-mbot2:${epreuve.id}`;
function sauver() { try { localStorage.setItem(cle(), JSON.stringify(Blockly.serialization.workspaces.save(ws))); } catch (e) { /* stockage indisponible */ } }
function charger() {
  ws.clear();
  let data = null; try { data = JSON.parse(localStorage.getItem(cle()) || 'null'); } catch (e) { data = null; }
  Blockly.serialization.workspaces.load(data || EXEMPLES[epreuve.id], ws);
}
function choisirEpreuve(id, v = 0) {
  if (sim) { sim.arreter(); sauver(); }
  epreuve = EPREUVES.find(e => e.id === id) || EPREUVES[0]; variante = v;
  $('sim-epreuve').value = epreuve.id;
  $('sim-variante').innerHTML = epreuve.variantes.map((n, i) => `<option value="${i}">${n}</option>`).join('');
  $('sim-variante').value = String(variante);
  nouvelleSimulation(); charger();
}
function nouvelleSimulation() {
  if (sim) sim.arreter();
  sim = new Simulation(epreuve.creer(variante), audio);
  $('sim-consigne').textContent = sim.def.consigne;
  $('sim-tele').hidden = !sim.def.telecommande;
  $('sim-message').hidden = true; erreur(null); etatBoutons();
}
function erreur(e) {
  const p = $('sim-erreur');
  if (!e) { p.hidden = true; return; }
  p.hidden = false; p.textContent = tr(`Le programme s'est arrêté sur une erreur : ${e.message || e}`, `The program stopped with an error: ${e.message || e}`);
  console.error(e);
}
function etatBoutons() { $('sim-lancer').disabled = sim.enMarche; $('sim-arreter').disabled = !sim.enMarche; }

function lancer() {
  audio.ouvrir();
  if (sim.enMarche || sim.temps > 0) sim.remettre();
  $('sim-message').hidden = true; erreur(null);
  const { src, nb } = genererScripts(ws);
  if (!nb) { erreur(new Error(tr('aucun bloc « quand on clique sur ▶ Lancer » ou « quand la touche… » : accroche ton programme sous un bloc Événements.', 'no “when ▶ Run is clicked” or “when remote control key…” block: attach your program under an Events block.'))); }
  sim.lancer(src, e => { erreur(e); arreter(); });
  sim.tempsFin = null; etatBoutons();
}
function arreter() { sim.arreter(); etatBoutons(); }

$('sim-epreuve').onchange = e => choisirEpreuve(e.target.value, 0);
$('sim-variante').onchange = e => { variante = +e.target.value; nouvelleSimulation(); };
$('sim-lancer').onclick = lancer;
$('sim-arreter').onclick = arreter;
$('sim-replacer').onclick = () => { sim.arreter(); sim.remettre(); $('sim-message').hidden = true; etatBoutons(); };
$('sim-vitesse').onchange = e => { vitesse = +e.target.value; };
$('sim-exemple').onclick = () => {
  const vide = ws.getAllBlocks(false).length === 0;
  if (!vide && !window.confirmerRemplacement) {
    window.confirmerRemplacement = true;
    $('sim-exemple').textContent = tr('Remplacer mon programme ? Cliquer encore', 'Replace my program? Click again');
    setTimeout(() => { window.confirmerRemplacement = false; $('sim-exemple').textContent = tr('Programme de départ', 'Starter program'); }, 4000);
    return;
  }
  window.confirmerRemplacement = false; $('sim-exemple').textContent = tr('Programme de départ', 'Starter program');
  ws.clear(); Blockly.serialization.workspaces.load(EXEMPLES[epreuve.id], ws); sauver();
};
$('sim-enregistrer').onclick = () => {
  const data = { simulateur: 'mbot2', epreuve: epreuve.id, blocs: Blockly.serialization.workspaces.save(ws) };
  const a = document.createElement('a');
  a.href = URL.createObjectURL(new Blob([JSON.stringify(data, null, 1)], { type: 'application/json' }));
  a.download = `programme-${epreuve.id}.json`; document.body.appendChild(a); a.click(); a.remove();
};
$('sim-ouvrir').onchange = async e => {
  const f = e.target.files[0]; if (!f) return;
  try {
    const data = JSON.parse(await f.text());
    if (data.epreuve && data.epreuve !== epreuve.id) choisirEpreuve(data.epreuve, 0);
    ws.clear(); Blockly.serialization.workspaces.load(data.blocs || data, ws); sauver();
  } catch (err) { erreur(new Error(tr('ce fichier n\'est pas un programme du simulateur.', 'this file is not a simulator program.'))); }
  e.target.value = '';
};
ws.addChangeListener(ev => { if (!ev.isUiEvent) sauver(); });

// ---------- Télécommande ----------
const dirs = new Set();
function piloter() {
  if (!sim.def.telecommande || !sim.enMarche) return;
  const r = sim.robots[0], v = 0.6 * 600, t = 0.35 * 600;
  if (!dirs.size) { if (r.pilote) { r.vg = r.vd = 0; r.pilote = false; } return; }
  let g = 0, d = 0;
  if (dirs.has('haut')) { g += v; d += v; } if (dirs.has('bas')) { g -= v; d -= v; }
  if (dirs.has('gauche')) { g -= t; d += t; } if (dirs.has('droite')) { g += t; d -= t; }
  r.vg = g; r.vd = d; r.pilote = true;
}
const TOUCHES = { ArrowUp: 'haut', ArrowDown: 'bas', ArrowLeft: 'gauche', ArrowRight: 'droite' };
const saisie = () => { const a = document.activeElement; return a && /INPUT|TEXTAREA|SELECT/.test(a.tagName); };
document.addEventListener('keydown', e => {
  if (!sim.def.telecommande || saisie() || Blockly.WidgetDiv.isVisible()) return;
  if (TOUCHES[e.key]) { dirs.add(TOUCHES[e.key]); e.preventDefault(); }
  else if (/^[1-4]$/.test(e.key) && !e.repeat) sim.touche(e.key, err => erreur(err));
});
document.addEventListener('keyup', e => { if (TOUCHES[e.key]) dirs.delete(TOUCHES[e.key]); });
for (const b of racine.querySelectorAll('[data-dir]')) {
  b.addEventListener('pointerdown', e => { dirs.add(b.dataset.dir); b.setPointerCapture(e.pointerId); });
  for (const ev of ['pointerup', 'pointercancel']) b.addEventListener(ev, () => dirs.delete(b.dataset.dir));
}
for (const b of racine.querySelectorAll('[data-touche]')) b.onclick = () => sim.touche(b.dataset.touche, err => erreur(err));

// ---------- Boucle ----------
const canal = new MessageChannel(); const enFile = [];
canal.port1.onmessage = () => enFile.shift()?.();
const ceder = () => new Promise(ok => { enFile.push(ok); canal.port2.postMessage(0); });
const fmt = n => EN ? n.toFixed(1) : n.toFixed(1).replace('.', ',');
let avant = performance.now(), occupe = false;
async function image(t) {
  const dt = Math.min(0.05, (t - avant) / 1000); avant = t;
  if (sim.enMarche && !occupe) {
    occupe = true;
    const n = Math.max(1, Math.round(dt * vitesse / PAS_SIMULATION));
    for (let i = 0; i < n && sim.enMarche; i++) { piloter(); sim.pas(); await ceder(); await ceder(); }
    if (sim.fini && sim.tempsFin == null) sim.tempsFin = sim.temps;
    occupe = false;
  }
  dessiner($('sim-canvas'), sim, { trace: $('sim-trace').checked, capteurs: $('sim-voir').checked });
  const r = sim.robots[0];
  $('sim-temps').textContent = `${fmt(sim.tempsFin ?? sim.temps)} s`;
  $('sim-score').textContent = sim.def.score(sim);
  $('sim-ecran').textContent = r.ecran;
  $('sim-dist').textContent = `${fmt(sim.distance(r))} cm`;
  $('sim-sondes').innerHTML = ['L2', 'L1', 'R1', 'R2'].map(id => { const c = sim.couleurSonde(r, id); return `<span class="sim-sonde c-${c}" title="${id}: ${coul(c)}"></span>`; }).join('');
  $('sim-ecart').textContent = String(sim.ecart(r));
  const J = sim.robots.reduce((t, x) => t + x.joules, 0);
  $('sim-energie').textContent = `${fmt(J)} J · ${tr('batterie', 'battery')} ${EN ? sim.batterie(r) : String(sim.batterie(r)).replace('.', ',')} %`;
  if (sim.message && $('sim-message').hidden) { $('sim-message').textContent = sim.message; $('sim-message').hidden = false; }
  requestAnimationFrame(image);
}

choisirEpreuve(EPREUVES[0].id, 0);
window.simulateurMbot2 = { ws, get sim() { return sim; } }; // pour les tests
new ResizeObserver(() => Blockly.svgResize(ws)).observe($('sim-blocs'));
requestAnimationFrame(image);
