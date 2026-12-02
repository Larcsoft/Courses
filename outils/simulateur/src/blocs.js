// Blocs façon mBlock pour le mBot2 (noms en français, proches de ceux de mBlock 5)
import * as Blockly from 'blockly/core';
import { javascriptGenerator as G, Order } from 'blockly/javascript';

const C = {
  evenements: '#E6A100',
  mouvements: '#2F7DE1',
  capteurs: '#0FA3B1',
  lumiere: '#8E5BD8',
  controle: '#F08A00',
  musique: '#D6457A',
  instrument: '#8D6E4A',
};

const COULEURS = [['rouge', 'rouge'], ['orange', 'orange'], ['jaune', 'jaune'], ['vert', 'vert'], ['cyan', 'cyan'], ['bleu', 'bleu'], ['violet', 'violet'], ['blanc', 'blanc']];
const SONDES = [['L2 (tout à gauche)', 'L2'], ['L1 (gauche)', 'L1'], ['R1 (droite)', 'R1'], ['R2 (tout à droite)', 'R2']];
const SOL = [['noir', 'noir'], ['blanc', 'blanc'], ['rouge', 'rouge'], ['vert', 'vert'], ['bleu', 'bleu'], ['jaune', 'jaune']];
const NOTES = [['do', '262'], ['ré', '294'], ['mi', '330'], ['fa', '349'], ['sol', '392'], ['la', '440'], ['si', '494'], ['do aigu', '523']];

const num = (name, v) => ({ type: 'input_value', name, check: 'Number', shadow: { type: 'math_number', fields: { NUM: v } } });

const DEFS = [
  // Événements
  { type: 'ev_demarrage', message0: 'quand on clique sur ▶ Lancer', nextStatement: null, colour: C.evenements, hat: 'cap', tooltip: 'Le programme accroché sous ce bloc démarre quand on clique sur Lancer.' },
  { type: 'ev_bouton', message0: 'quand la touche %1 de la télécommande est pressée', args0: [{ type: 'field_dropdown', name: 'B', options: [['1', '1'], ['2', '2'], ['3', '3'], ['4', '4']] }], nextStatement: null, colour: C.evenements, hat: 'cap', tooltip: 'Action préprogrammée : elle démarre quand on appuie sur cette touche de la télécommande (épreuve du facteur).' },
  // Mouvements
  { type: 'mv_avancer_temps', message0: 'avancer à %1 %% de puissance pendant %2 s', args0: [num('P', 50), num('S', 1)], inputsInline: true, previousStatement: null, nextStatement: null, colour: C.mouvements },
  { type: 'mv_reculer_temps', message0: 'reculer à %1 %% de puissance pendant %2 s', args0: [num('P', 50), num('S', 1)], inputsInline: true, previousStatement: null, nextStatement: null, colour: C.mouvements },
  { type: 'mv_tourner_temps', message0: 'tourner à %1 à %2 %% de puissance pendant %3 s', args0: [{ type: 'field_dropdown', name: 'D', options: [['gauche', 'G'], ['droite', 'D']] }, num('P', 50), num('S', 1)], inputsInline: true, previousStatement: null, nextStatement: null, colour: C.mouvements },
  { type: 'mv_avancer_cm', message0: '%1 de %2 cm', args0: [{ type: 'field_dropdown', name: 'D', options: [['avancer', '1'], ['reculer', '-1']] }, num('CM', 10)], inputsInline: true, previousStatement: null, nextStatement: null, colour: C.mouvements, tooltip: 'Les moteurs à encodeur mesurent la distance parcourue.' },
  { type: 'mv_tourner_deg', message0: 'tourner à %1 de %2 °', args0: [{ type: 'field_dropdown', name: 'D', options: [['gauche', 'G'], ['droite', 'D']] }, num('A', 90)], inputsInline: true, previousStatement: null, nextStatement: null, colour: C.mouvements },
  { type: 'mv_avancer', message0: '%1 à %2 %% de puissance', args0: [{ type: 'field_dropdown', name: 'D', options: [['avancer', '1'], ['reculer', '-1']] }, num('P', 50)], inputsInline: true, previousStatement: null, nextStatement: null, colour: C.mouvements, tooltip: 'Le robot roule sans s\'arrêter, jusqu\'au prochain bloc de mouvement.' },
  { type: 'mv_moteurs', message0: 'moteur gauche %1 %% moteur droit %2 %%', args0: [num('G', 50), num('D', 50)], inputsInline: true, previousStatement: null, nextStatement: null, colour: C.mouvements, tooltip: 'De -100 à 100. Deux puissances différentes font tourner le robot.' },
  { type: 'mv_arreter', message0: 'arrêter les moteurs', previousStatement: null, nextStatement: null, colour: C.mouvements },
  // Capteurs
  { type: 'cp_distance', message0: 'distance mesurée par ultrasons (cm)', output: 'Number', colour: C.capteurs, tooltip: 'De 3 à 300 cm. 300 = rien devant.' },
  { type: 'cp_noir', message0: 'la sonde %1 voit la ligne noire ?', args0: [{ type: 'field_dropdown', name: 'S', options: SONDES }], output: 'Boolean', colour: C.capteurs },
  { type: 'cp_ecart', message0: 'écart à la ligne (-100 à 100)', output: 'Number', colour: C.capteurs, tooltip: 'Négatif : la ligne est à gauche. Positif : la ligne est à droite. 0 : la ligne est au milieu (ou introuvable).' },
  { type: 'cp_couleur', message0: 'la sonde %1 voit la couleur %2 ?', args0: [{ type: 'field_dropdown', name: 'S', options: SONDES }, { type: 'field_dropdown', name: 'C', options: SOL }], output: 'Boolean', colour: C.capteurs },
  { type: 'cp_batterie', message0: 'niveau de la batterie (%%)', output: 'Number', colour: C.capteurs },
  { type: 'cp_energie', message0: 'énergie dépensée depuis le départ (J)', output: 'Number', colour: C.capteurs, tooltip: 'Estimation du simulateur. Sur le vrai robot, compare le niveau de batterie avant et après.' },
  { type: 'cp_minuteur', message0: 'minuteur (s)', output: 'Number', colour: C.capteurs },
  { type: 'cp_raz_minuteur', message0: 'remettre le minuteur à zéro', previousStatement: null, nextStatement: null, colour: C.capteurs },
  { type: 'cp_numero', message0: 'numéro de ce robot', output: 'Number', colour: C.capteurs, tooltip: 'Épreuve de danse : 1, 2 ou 3. Les robots suivent le même programme mais peuvent faire des gestes différents.' },
  // Instrument : pince
  { type: 'in_fermer', message0: 'fermer la pince (attraper le colis)', previousStatement: null, nextStatement: null, colour: C.instrument },
  { type: 'in_ouvrir', message0: 'ouvrir la pince (déposer le colis)', previousStatement: null, nextStatement: null, colour: C.instrument },
  { type: 'in_couleur_devant', message0: 'couleur du colis devant la pince', output: 'String', colour: C.instrument, tooltip: 'rouge, bleu, vert, jaune, ou « aucun » s\'il n\'y a pas de colis.' },
  { type: 'in_couleur_porte', message0: 'couleur du colis porté', output: 'String', colour: C.instrument },
  { type: 'in_est', message0: 'le colis porté est %1 ?', args0: [{ type: 'field_dropdown', name: 'C', options: [['rouge', 'rouge'], ['bleu', 'bleu'], ['vert', 'vert'], ['jaune', 'jaune']] }], output: 'Boolean', colour: C.instrument },
  { type: 'in_porte', message0: 'le robot porte un colis ?', output: 'Boolean', colour: C.instrument },
  // Lumière et écran
  { type: 'le_led', message0: 'allumer les LED en %1', args0: [{ type: 'field_dropdown', name: 'C', options: COULEURS }], previousStatement: null, nextStatement: null, colour: C.lumiere },
  { type: 'le_eteindre', message0: 'éteindre les LED', previousStatement: null, nextStatement: null, colour: C.lumiere },
  { type: 'le_afficher', message0: 'afficher %1 sur l\'écran', args0: [{ type: 'input_value', name: 'T', shadow: { type: 'text', fields: { TEXT: 'Bonjour' } } }], inputsInline: true, previousStatement: null, nextStatement: null, colour: C.lumiere },
  // Musique
  { type: 'mu_note', message0: 'jouer la note %1 pendant %2 s', args0: [{ type: 'field_dropdown', name: 'N', options: NOTES }, num('S', 0.25)], inputsInline: true, previousStatement: null, nextStatement: null, colour: C.musique },
  { type: 'mu_temps', message0: 'attendre le prochain temps de la musique', previousStatement: null, nextStatement: null, colour: C.musique, tooltip: 'Épreuve de danse : attend le prochain battement (100 battements par minute).' },
  { type: 'mu_numero_temps', message0: 'numéro du temps de la musique', output: 'Number', colour: C.musique },
  // Contrôle
  { type: 'ct_attendre', message0: 'attendre %1 s', args0: [num('S', 1)], inputsInline: true, previousStatement: null, nextStatement: null, colour: C.controle },
  { type: 'ct_attendre_jusqua', message0: 'attendre jusqu\'à %1', args0: [{ type: 'input_value', name: 'C', check: 'Boolean' }], inputsInline: true, previousStatement: null, nextStatement: null, colour: C.controle },
  { type: 'ct_toujours', message0: 'répéter indéfiniment %1 %2', args0: [{ type: 'input_dummy' }, { type: 'input_statement', name: 'DO' }], previousStatement: null, colour: C.controle },
  { type: 'ct_stop', message0: 'arrêter le programme', previousStatement: null, colour: C.controle },
];

export function definirBlocs() {
  Blockly.defineBlocksWithJsonArray(DEFS.map(d => { const { hat, ...r } = d; return r; }));
  for (const d of DEFS) if (d.hat) Blockly.Blocks[d.type].init = (orig => function () { orig.call(this); this.hat = 'cap'; })(Blockly.Blocks[d.type].init);

  const v = (b, n, o = Order.NONE) => G.valueToCode(b, n, o) || '0';
  G.forBlock.ev_demarrage = () => '';
  G.forBlock.ev_bouton = () => '';
  G.forBlock.mv_avancer_temps = b => `await R.roulerPendant(${v(b, 'P')}, ${v(b, 'P')}, ${v(b, 'S')});\n`;
  G.forBlock.mv_reculer_temps = b => `await R.roulerPendant(-(${v(b, 'P')}), -(${v(b, 'P')}), ${v(b, 'S')});\n`;
  G.forBlock.mv_tourner_temps = b => b.getFieldValue('D') === 'G'
    ? `await R.roulerPendant(-(${v(b, 'P')}), ${v(b, 'P')}, ${v(b, 'S')});\n`
    : `await R.roulerPendant(${v(b, 'P')}, -(${v(b, 'P')}), ${v(b, 'S')});\n`;
  G.forBlock.mv_avancer_cm = b => `await R.avancerCm(${b.getFieldValue('D')} * (${v(b, 'CM')}));\n`;
  G.forBlock.mv_tourner_deg = b => `await R.tournerDeg(${b.getFieldValue('D') === 'G' ? '' : '-'}(${v(b, 'A')}));\n`;
  G.forBlock.mv_avancer = b => `await R.rouler(${b.getFieldValue('D')} * (${v(b, 'P')}), ${b.getFieldValue('D')} * (${v(b, 'P')}));\n`;
  G.forBlock.mv_moteurs = b => `await R.rouler(${v(b, 'G')}, ${v(b, 'D')});\n`;
  G.forBlock.mv_arreter = () => `await R.rouler(0, 0);\n`;
  G.forBlock.cp_distance = () => ['R.distance()', Order.FUNCTION_CALL];
  G.forBlock.cp_noir = b => [`R.couleurSonde('${b.getFieldValue('S')}') === 'noir'`, Order.EQUALITY];
  G.forBlock.cp_ecart = () => ['R.ecart()', Order.FUNCTION_CALL];
  G.forBlock.cp_couleur = b => [`R.couleurSonde('${b.getFieldValue('S')}') === '${b.getFieldValue('C')}'`, Order.EQUALITY];
  G.forBlock.cp_batterie = () => ['R.batterie()', Order.FUNCTION_CALL];
  G.forBlock.cp_energie = () => ['R.energie()', Order.FUNCTION_CALL];
  G.forBlock.cp_minuteur = () => ['R.minuteur()', Order.FUNCTION_CALL];
  G.forBlock.cp_raz_minuteur = () => 'R.razMinuteur();\n';
  G.forBlock.cp_numero = () => ['R.numero', Order.MEMBER];
  G.forBlock.in_fermer = () => 'await R.fermerPince();\n';
  G.forBlock.in_ouvrir = () => 'await R.ouvrirPince();\n';
  G.forBlock.in_couleur_devant = () => ['R.couleurColis()', Order.FUNCTION_CALL];
  G.forBlock.in_couleur_porte = () => ['R.couleurPorte()', Order.FUNCTION_CALL];
  G.forBlock.in_est = b => [`R.couleurPorte() === '${b.getFieldValue('C')}'`, Order.EQUALITY];
  G.forBlock.in_porte = () => ['R.porte()', Order.FUNCTION_CALL];
  G.forBlock.le_led = b => `R.led('${b.getFieldValue('C')}');\n`;
  G.forBlock.le_eteindre = () => `R.led(null);\n`;
  G.forBlock.le_afficher = b => `R.afficher(${G.valueToCode(b, 'T', Order.NONE) || "''"});\n`;
  G.forBlock.mu_note = b => `await R.note(${b.getFieldValue('N')}, ${v(b, 'S')});\n`;
  G.forBlock.mu_temps = () => `await R.prochainTemps();\n`;
  G.forBlock.mu_numero_temps = () => ['R.numeroTemps()', Order.FUNCTION_CALL];
  G.forBlock.ct_attendre = b => `await R.attendre(${v(b, 'S')});\n`;
  G.forBlock.ct_attendre_jusqua = b => `while (!(${G.valueToCode(b, 'C', Order.NONE) || 'false'})) { await R.tick(); }\n`;
  G.forBlock.ct_toujours = b => `while (true) {\nawait R.tick();\n${G.statementToCode(b, 'DO')}}\n`;
  G.forBlock.ct_stop = () => `R.stop();\n`;
  G.INFINITE_LOOP_TRAP = 'await R.tick();\n';
}

// Transforme l'espace de travail en scripts : un par bloc « quand… »
export function genererScripts(ws) {
  G.init(ws);
  const scripts = [];
  for (const b of ws.getTopBlocks(true)) {
    if (b.type !== 'ev_demarrage' && b.type !== 'ev_bouton') continue;
    const corps = G.blockToCode(b);
    scripts.push({ type: b.type === 'ev_demarrage' ? 'depart' : 'bouton', touche: b.type === 'ev_bouton' ? b.getFieldValue('B') : null, corps });
  }
  const decl = G.finish('');
  let src = `${decl}\nconst S = [];\n`;
  for (const s of scripts) src += `S.push({type:${JSON.stringify(s.type)}, touche:${JSON.stringify(s.touche)}, fn: async () => {\n${s.corps}}});\n`;
  src += 'return S;';
  return { src, nb: scripts.length };
}

const cat = (name, colour, contents) => ({ kind: 'category', name, colour, contents });
const bloc = (type, extra = {}) => ({ kind: 'block', type, ...extra });

export const TOOLBOX = {
  kind: 'categoryToolbox',
  contents: [
    cat('Événements', C.evenements, [bloc('ev_demarrage'), bloc('ev_bouton')]),
    cat('Mouvements', C.mouvements, ['mv_avancer_temps', 'mv_reculer_temps', 'mv_tourner_temps', 'mv_avancer_cm', 'mv_tourner_deg', 'mv_avancer', 'mv_moteurs', 'mv_arreter'].map(t => bloc(t))),
    cat('Capteurs', C.capteurs, ['cp_distance', 'cp_noir', 'cp_ecart', 'cp_couleur', 'cp_batterie', 'cp_energie', 'cp_minuteur', 'cp_raz_minuteur', 'cp_numero'].map(t => bloc(t))),
    cat('Pince (instrument)', C.instrument, ['in_fermer', 'in_ouvrir', 'in_couleur_devant', 'in_couleur_porte', 'in_est', 'in_porte'].map(t => bloc(t))),
    cat('Lumière et écran', C.lumiere, ['le_led', 'le_eteindre', 'le_afficher'].map(t => bloc(t))),
    cat('Musique', C.musique, ['mu_note', 'mu_temps', 'mu_numero_temps'].map(t => bloc(t))),
    cat('Contrôle', C.controle, [
      bloc('ct_attendre'),
      bloc('controls_repeat_ext', { inputs: { TIMES: { shadow: { type: 'math_number', fields: { NUM: 4 } } } } }),
      bloc('ct_toujours'),
      bloc('controls_if'),
      bloc('controls_if', { extraState: { hasElse: true } }),
      bloc('ct_attendre_jusqua'),
      bloc('controls_whileUntil', { fields: { MODE: 'UNTIL' } }),
      bloc('ct_stop'),
    ]),
    cat('Opérateurs', '#59C059', [
      bloc('math_arithmetic', { inputs: { A: { shadow: { type: 'math_number', fields: { NUM: 1 } } }, B: { shadow: { type: 'math_number', fields: { NUM: 1 } } } } }),
      bloc('logic_compare', { fields: { OP: 'LT' }, inputs: { B: { shadow: { type: 'math_number', fields: { NUM: 20 } } } } }),
      bloc('logic_operation'), bloc('logic_negate'), bloc('logic_boolean'),
      bloc('math_random_int', { inputs: { FROM: { shadow: { type: 'math_number', fields: { NUM: 1 } } }, TO: { shadow: { type: 'math_number', fields: { NUM: 10 } } } } }),
      bloc('math_number'), bloc('text'),
      bloc('text_join'),
    ]),
    { kind: 'category', name: 'Variables', colour: '#FF8C1A', custom: 'VARIABLE' },
  ],
};
