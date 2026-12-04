import { L } from './langue.js';
// Les épreuves (version « salle de classe »). Unités : millimètres, origine en bas à gauche.
export const TEINTES = {
  noir: '#1a1a1a', blanc: '#ffffff', rouge: '#e53935', vert: '#43a047', bleu: '#1e6fd9', jaune: '#fdd835',
};

function alea(graine) { let s = graine >>> 0; return () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; }

// Labyrinthe parfait (un seul chemin) par exploration en profondeur
function labyrinthe(cols, lignes, graine) {
  const r = alea(graine);
  const vu = Array.from({ length: cols }, () => Array(lignes).fill(false));
  // murs[x][y] = {e: mur à l'est, n: mur au nord}
  const murs = Array.from({ length: cols }, () => Array.from({ length: lignes }, () => ({ e: true, n: true })));
  const pile = [[0, 0]]; vu[0][0] = true;
  while (pile.length) {
    const [x, y] = pile[pile.length - 1];
    const v = [[1, 0], [-1, 0], [0, 1], [0, -1]].map(([dx, dy]) => [x + dx, y + dy, dx, dy])
      .filter(([a, b]) => a >= 0 && b >= 0 && a < cols && b < lignes && !vu[a][b]);
    if (!v.length) { pile.pop(); continue; }
    const [a, b, dx, dy] = v[Math.floor(r() * v.length)];
    if (dx === 1) murs[x][y].e = false; if (dx === -1) murs[a][b].e = false;
    if (dy === 1) murs[x][y].n = false; if (dy === -1) murs[a][b].n = false;
    vu[a][b] = true; pile.push([a, b]);
  }
  return murs;
}

function epreuveFromage(variante) {
  const cols = 6, lignes = 4, T = 300; // cases de 30 cm
  const W = cols * T, H = lignes * T;
  const m = labyrinthe(cols, lignes, [11, 2027, 77][variante] ?? 11);
  const segs = [[0, 0, W, 0], [0, 0, 0, H], [W, 0, W, H], [0, H, W, H]];
  for (let x = 0; x < cols; x++) for (let y = 0; y < lignes; y++) {
    if (m[x][y].e && x < cols - 1) segs.push([(x + 1) * T, y * T, (x + 1) * T, (y + 1) * T]);
    if (m[x][y].n && y < lignes - 1) segs.push([x * T, (y + 1) * T, (x + 1) * T, (y + 1) * T]);
  }
  const but = { x: (cols - 0.5) * T, y: (lignes - 0.5) * T, r: 110 };
  return {
    nom: L('Robot chercheur de fromage', 'Cheese-seeking robot'), W, H, murs: segs, epaisseur: 18, couleurMur: '#b07a45',
    sol(ctx) { ctx.fillStyle = '#efe6d6'; ctx.fillRect(0, 0, W, H); },
    departs: [{ x: T / 2, y: T / 2, a: 0 }],
    fromage: but, telecommande: false,
    consigne: L('Le robot part seul de la case en bas à gauche et doit trouver le fromage, à l\'autre bout du labyrinthe. Pas de télécommande. Les murs font 30 cm d\'écart.', 'The robot starts on its own from the bottom-left square and must find the cheese at the other end of the maze. No remote control. The walls are 30 cm apart.'),
    verifier(etat) {
      const r = etat.robots[0];
      if (!etat.fini && Math.hypot(r.x - but.x, r.y - but.y) < but.r) { etat.fini = true; return L(`Fromage trouvé en ${etat.temps.toFixed(1)} s avec ${r.chocs} choc(s) !`, `Cheese found in ${etat.temps.toFixed(1)} s with ${r.chocs} bump(s)!`); }
      return null;
    },
    score: etat => L(`Chocs : ${etat.robots[0].chocs}`, `Bumps: ${etat.robots[0].chocs}`),
  };
}

function epreuveFacteur(variante) {
  const W = 2000, H = 1400;
  const maisons = [
    { c: 'rouge', x: 0, y: H - 380, w: 380, h: 380 },
    { c: 'bleu', x: W - 380, y: H - 380, w: 380, h: 380 },
    { c: 'vert', x: W - 380, y: 0, w: 380, h: 380 },
    { c: 'jaune', x: 0, y: 0, w: 380, h: 380 },
  ];
  const colis = [
    { c: 'rouge', x: 880, y: 760 }, { c: 'bleu', x: 1120, y: 760 },
    { c: 'vert', x: 1120, y: 640 }, { c: 'jaune', x: 880, y: 640 },
  ].map(p => ({ ...p, r: 38, livre: false }));
  // Variante « au hasard » : les colis colorés sont placés à un endroit différent à chaque départ
  const placerColis = () => {
    if (variante !== 1) return colis.map(p => ({ ...p }));
    const couleurs = ['rouge', 'bleu', 'vert', 'jaune', 'rouge', 'bleu'].sort(() => Math.random() - 0.5);
    const res = [];
    for (const c of couleurs) {
      for (let essai = 0; essai < 200; essai++) {
        const x = 480 + Math.random() * (W - 960), y = 300 + Math.random() * (H - 600);
        if (Math.hypot(x - 1000, y - 380) < 200) continue; // pas sur le départ du robot
        if (res.every(q => Math.hypot(q.x - x, q.y - y) > 160)) { res.push({ c, x, y, r: 38, livre: false }); break; }
      }
    }
    return res;
  };
  return {
    nom: L('Robot facteur', 'Postman robot'), W, H, murs: [[0, 0, W, 0], [0, 0, 0, H], [W, 0, W, H], [0, H, W, H], [700, 380, 700, 520], [1300, 880, 1300, 1020]], epaisseur: 20, couleurMur: '#7b8794',
    sol(ctx) {
      ctx.fillStyle = '#f4f4ef'; ctx.fillRect(0, 0, W, H);
      for (const m of maisons) { ctx.fillStyle = TEINTES[m.c]; ctx.fillRect(m.x, m.y, m.w, m.h); }
      // dépôt central et routes noires (pour le suivi de ligne)
      ctx.strokeStyle = '#111'; ctx.lineWidth = 22;
      ctx.beginPath(); ctx.moveTo(380, 190); ctx.lineTo(W - 380, 190); ctx.moveTo(380, H - 190); ctx.lineTo(W - 380, H - 190);
      ctx.moveTo(1000, 190); ctx.lineTo(1000, 560); ctx.moveTo(1000, 840); ctx.lineTo(1000, H - 190); ctx.stroke();
      ctx.strokeStyle = '#9aa4b2'; ctx.lineWidth = 8; ctx.setLineDash([30, 20]); ctx.strokeRect(800, 560, 400, 280); ctx.setLineDash([]);
    },
    maisons, colis, placerColis, departs: [{ x: 1000, y: 380, a: Math.PI / 2 }], telecommande: true,
    consigne: L('Le robot a une pince avec un capteur de couleur. Il attrape un colis, lit sa couleur et va le déposer dans la maison de la même couleur. Pilote-le avec la télécommande (flèches ou boutons) : les touches 1 à 4 lancent tes actions préprogrammées, et le robot peut aussi tout faire seul. Avec « Colis placés au hasard », les colis changent de place à chaque départ. Les touches 1 à 4 lancent tes actions préprogrammées.', 'The robot has a gripper with a colour sensor. It grabs a parcel, reads its colour and drops it in the house of the same colour. Drive it with the remote control (arrow keys or buttons): buttons 1 to 4 start your pre-programmed actions, and the robot can also do everything on its own. With “Parcels placed at random”, the parcels move to a new place at each start.'),
    verifier(etat) {
      for (const p of etat.colis) {
        const m = maisons.find(h => h.c === p.c);
        p.livre = !p.porte && p.x > m.x && p.x < m.x + m.w && p.y > m.y && p.y < m.y + m.h;
      }
      const n = etat.colis.filter(p => p.livre).length;
      if (!etat.fini && n === etat.colis.length) { etat.fini = true; return L(`Tous les colis sont livrés en ${etat.temps.toFixed(1)} s !`, `All parcels delivered in ${etat.temps.toFixed(1)} s!`); }
      return null;
    },
    score: etat => L(`Colis livrés : ${etat.colis.filter(p => p.livre).length} / ${etat.colis.length}`, `Parcels delivered: ${etat.colis.filter(p => p.livre).length} / ${etat.colis.length}`),
  };
}

function epreuveDanse(variante) {
  const W = 1800, H = 1200, n = variante + 2;
  const departs = Array.from({ length: n }, (_, i) => ({ x: W * (i + 1) / (n + 1), y: H / 2, a: Math.PI / 2 }));
  return {
    nom: L('Robot danse', 'Dancing robot'), W, H, murs: [[0, 0, W, 0], [0, 0, 0, H], [W, 0, W, H], [0, H, W, H]], epaisseur: 20, couleurMur: '#3b3f5c',
    sol(ctx) {
      ctx.fillStyle = '#26293d'; ctx.fillRect(0, 0, W, H);
      ctx.strokeStyle = 'rgba(255,255,255,.08)'; ctx.lineWidth = 4;
      for (let x = 150; x < W; x += 150) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, H); ctx.stroke(); }
      for (let y = 150; y < H; y += 150) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke(); }
    },
    departs, musique: true, telecommande: false,
    consigne: L(`${n} robots dansent ensemble sur la musique (100 battements par minute). Ils suivent tous le même programme : utilise « numéro de ce robot » pour leur donner des gestes différents, et « attendre le prochain temps » pour rester en rythme.`, `${n} robots dance together to the music (100 beats per minute). They all run the same program: use “number of this robot” to give them different moves, and “wait for the next beat” to stay in rhythm.`),
    verifier: () => null,
    score: etat => L(`Temps de la musique : ${Math.floor(etat.temps * 100 / 60) + 1}`, `Beat: ${Math.floor(etat.temps * 100 / 60) + 1}`),
  };
}

function epreuvePiste() {
  const W = 2000, H = 1300;
  return {
    nom: L('Entraînement : suivre une ligne', 'Training: follow a line'), W, H, murs: [[0, 0, W, 0], [0, 0, 0, H], [W, 0, W, H], [0, H, W, H], [1550, 520, 1550, 780]], epaisseur: 20, couleurMur: '#7b8794',
    sol(ctx) {
      ctx.fillStyle = '#ffffff'; ctx.fillRect(0, 0, W, H);
      ctx.strokeStyle = '#111'; ctx.lineWidth = 22; ctx.lineJoin = 'round';
      ctx.beginPath(); ctx.moveTo(550, 250); ctx.lineTo(1450, 250);
      ctx.arc(1450, 650, 400, -Math.PI / 2, Math.PI / 2); ctx.lineTo(1150, 1050);
      ctx.bezierCurveTo(1000, 1050, 1000, 800, 850, 800); ctx.bezierCurveTo(700, 800, 700, 1050, 550, 1050);
      ctx.arc(550, 650, 400, Math.PI / 2, Math.PI * 1.5, false); ctx.closePath(); ctx.stroke();
      ctx.fillStyle = TEINTES.vert; ctx.fillRect(1400, 210, 30, 80);
      ctx.fillStyle = TEINTES.rouge; ctx.fillRect(330, 610, 80, 30);
    },
    departs: [{ x: 750, y: 250, a: 0 }], telecommande: true,
    consigne: L('Terrain d\'entraînement : une ligne noire avec une marque verte et une marque rouge, et un obstacle à droite. Essaie le capteur de ligne, les couleurs et les ultrasons.', 'Training track: a black line with a green mark and a red mark, and an obstacle on the right. Try the line sensor, the colours and the ultrasonic sensor.'),
    verifier: () => null,
    score: () => '',
  };
}

// ---------- Mission rover (défi d'entraînement du cours) ----------
const SABLE = '#e0be96';
function solMars(ctx, W, H) {
  ctx.fillStyle = SABLE; ctx.fillRect(0, 0, W, H);
  ctx.fillStyle = 'rgba(150,90,50,.10)';
  for (let i = 0; i < 60; i++) { const x = (i * 397) % W, y = (i * 211) % H; ctx.beginPath(); ctx.ellipse(x, y, 60 + (i % 5) * 20, 30 + (i % 3) * 12, i, 0, 7); ctx.fill(); }
}
function base(ctx, b) {
  ctx.fillStyle = TEINTES.bleu; ctx.fillRect(b.x, b.y, b.w, b.h);
}
function epreuveRoches(variante) {
  const W = 2400, H = 1400, B = { x: W - 340, y: 0, w: 340, h: H, c: 'bleu', nom: 'Base' };
  const n = [7, 10, 13][variante] ?? 7;
  const placerRoches = () => {
    const res = [];
    for (let essai = 0; res.length < n && essai < 2000; essai++) {
      const r = 70 + Math.random() * 60, x = 450 + Math.random() * (W - 340 - 450 - 120), y = 120 + Math.random() * (H - 240);
      if (res.every(k => Math.hypot(k.x - x, k.y - y) > k.r + r + 190)) res.push({ x, y, r });
    }
    return res;
  };
  return {
    nom: L('La traversée du champ de roches', 'Crossing the rock field'), W, H, murs: [[0, 0, W, 0], [0, 0, 0, H], [W, 0, W, H], [0, H, W, H]], epaisseur: 20, couleurMur: '#7a4a2e',
    sol(ctx) { solMars(ctx, W, H); base(ctx, B); },
    maisons: [B], placerRoches, departs: [{ x: 200, y: H / 2, a: 0 }], telecommande: false,
    consigne: L('Le rover part à gauche et doit atteindre seul la base bleue, à droite. Les roches changent de place à chaque départ : seuls les ultrasons peuvent les voir. Le capteur de couleur reconnaît la base.', 'The rover starts on the left and must reach the blue base on the right on its own. The rocks move at each start: only the ultrasonic sensor can see them. The colour sensor recognises the base.'),
    verifier(etat) {
      const r = etat.robots[0];
      if (!etat.fini && r.x > B.x + 60) { etat.fini = true; return L(`Base atteinte en ${etat.temps.toFixed(1)} s avec ${r.chocs} choc(s) !`, `Base reached in ${etat.temps.toFixed(1)} s with ${r.chocs} bump(s)!`); }
      return null;
    },
    score: etat => L(`Chocs : ${etat.robots[0].chocs}`, `Bumps: ${etat.robots[0].chocs}`),
  };
}
function epreuveEchantillon() {
  const W = 2000, H = 1400, B = { x: 0, y: 0, w: 420, h: 420, c: 'bleu', nom: 'Base' };
  const placerColis = () => {
    const x = 1100 + Math.random() * 650, y = 500 + Math.random() * 700;
    return [{ c: 'bleu', x, y, r: 40, livre: false, echantillon: true }];
  };
  const roches = [{ x: 800, y: 700, r: 110 }, { x: 1350, y: 300, r: 90 }, { x: 500, y: 1100, r: 80 }];
  return {
    nom: L("L'échantillon", 'The sample'), W, H, murs: [[0, 0, W, 0], [0, 0, 0, H], [W, 0, W, H], [0, H, W, H]], epaisseur: 20, couleurMur: '#7a4a2e',
    sol(ctx) { solMars(ctx, W, H); base(ctx, B); },
    maisons: [B], roches, placerColis, departs: [{ x: 210, y: 210, a: 0 }], telecommande: true,
    consigne: L('Pilote le rover avec la télécommande jusqu\'à l\'échantillon (la petite caisse), attrape-le avec la pelle-pince, puis rapporte-le dans la base bleue. Les touches 1 à 4 lancent tes actions préprogrammées.', 'Drive the rover with the remote control to the sample (the small box), grab it with the scoop-gripper, then bring it back to the blue base. Buttons 1 to 4 start your pre-programmed actions.'),
    verifier(etat) {
      const p = etat.colis[0];
      p.livre = !p.porte && p.x < B.w && p.y < B.h;
      if (!etat.fini && p.livre) { etat.fini = true; return L(`Échantillon rapporté en ${etat.temps.toFixed(1)} s !`, `Sample brought back in ${etat.temps.toFixed(1)} s!`); }
      return null;
    },
    score: etat => etat.colis[0]?.livre ? L('Échantillon à la base', 'Sample at the base') : (etat.colis[0]?.porte ? L('Échantillon dans la pelle', 'Sample in the scoop') : L('Échantillon à récupérer', 'Sample to collect')),
  };
}
function epreuveSignal() {
  const W = 1400, H = 1000, B = { x: 450, y: 250, w: 500, h: 500, c: 'bleu', nom: '' };
  return {
    nom: L('Le signal', 'The signal'), W, H, murs: [[0, 0, W, 0], [0, 0, 0, H], [W, 0, W, H], [0, H, W, H]], epaisseur: 20, couleurMur: '#7a4a2e',
    sol(ctx) { solMars(ctx, W, H); base(ctx, B); },
    departs: [{ x: W / 2, y: H / 2, a: Math.PI / 2 }], musique: true, telecommande: false,
    consigne: L('Le rover est arrivé sur la base. Il envoie un signal en rythme (100 battements par minute) : une suite de couleurs, de sons et de petits mouvements que la base doit reconnaître. Utilise « attendre le prochain temps ».', 'The rover has reached the base. It sends a signal in rhythm (100 beats per minute): a sequence of colours, sounds and small movements that the base must recognise. Use “wait for the next beat”.'),
    verifier: () => null,
    score: etat => L(`Temps de la musique : ${Math.floor(etat.temps * 100 / 60) + 1}`, `Beat: ${Math.floor(etat.temps * 100 / 60) + 1}`),
  };
}

export const EPREUVES = [
  { id: 'roches', titre: L('Rover : la traversée du champ de roches', 'Rover: crossing the rock field'), variantes: L(['7 roches', '10 roches', '13 roches'], ['7 rocks', '10 rocks', '13 rocks']), creer: epreuveRoches, cours: true },
  { id: 'echantillon', titre: L("Rover : l'échantillon", 'Rover: the sample'), variantes: [L('Terrain martien', 'Martian ground')], creer: epreuveEchantillon, cours: true },
  { id: 'signal', titre: L('Rover : le signal', 'Rover: the signal'), variantes: ['Base'], creer: epreuveSignal, cours: true },
  { id: 'fromage', titre: L('Robot chercheur de fromage', 'Cheese-seeking robot'), projet: true, variantes: L(['Labyrinthe 1', 'Labyrinthe 2', 'Labyrinthe 3'], ['Maze 1', 'Maze 2', 'Maze 3']), creer: epreuveFromage },
  { id: 'facteur', titre: L('Robot facteur', 'Postman robot'), projet: true, variantes: L(['Colis au dépôt', 'Colis placés au hasard'], ['Parcels at the depot', 'Parcels placed at random']), creer: epreuveFacteur },
  { id: 'danse', titre: L('Robot danse', 'Dancing robot'), projet: true, variantes: ['2 robots', '3 robots'], creer: epreuveDanse },
  { id: 'piste', titre: L('Entraînement : suivre une ligne', 'Training: follow a line'), cours: true, projet: true, variantes: [L('Piste', 'Track')], creer: epreuvePiste },
];
