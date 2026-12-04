// Blocs façon mBlock pour le mBot2 (noms en français, proches de ceux de mBlock 5)
import * as Blockly from 'blockly/core';
import { javascriptGenerator as G, Order } from 'blockly/javascript';
import { t, coul, EN } from './langue.js';

const C = {
  evenements: '#E6A100',
  mouvements: '#2F7DE1',
  capteurs: '#0FA3B1',
  lumiere: '#8E5BD8',
  controle: '#F08A00',
  musique: '#D6457A',
  instrument: '#8D6E4A',
};

const COULEURS = ['rouge', 'orange', 'jaune', 'vert', 'cyan', 'bleu', 'violet', 'blanc'].map(c => [coul(c), c]);
const SONDES = [[t('L2 (tout à gauche)', 'L2 (far left)'), 'L2'], [t('L1 (gauche)', 'L1 (left)'), 'L1'], [t('R1 (droite)', 'R1 (right)'), 'R1'], [t('R2 (tout à droite)', 'R2 (far right)'), 'R2']];
const SOL = ['noir', 'blanc', 'rouge', 'vert', 'bleu', 'jaune'].map(c => [coul(c), c]);
const NOTES = (EN ? ['C', 'D', 'E', 'F', 'G', 'A', 'B', 'high C'] : ['do', 'ré', 'mi', 'fa', 'sol', 'la', 'si', 'do aigu']).map((n, i) => [n, ['262', '294', '330', '349', '392', '440', '494', '523'][i]]);

const num = (name, v) => ({ type: 'input_value', name, check: 'Number', shadow: { type: 'math_number', fields: { NUM: v } } });

const DEFS = [
  // Événements
  { type: 'ev_demarrage', message0: t('quand on clique sur ▶ Lancer', 'when ▶ Run is clicked'), nextStatement: null, colour: C.evenements, hat: 'cap', tooltip: t('Le programme accroché sous ce bloc démarre quand on clique sur Lancer.', 'The program attached under this block starts when you click Run.') },
  { type: 'ev_bouton', message0: t('quand la touche %1 de la télécommande est pressée', 'when remote control key %1 is pressed'), args0: [{ type: 'field_dropdown', name: 'B', options: [['1', '1'], ['2', '2'], ['3', '3'], ['4', '4']] }], nextStatement: null, colour: C.evenements, hat: 'cap', tooltip: t('Action préprogrammée : elle démarre quand on appuie sur cette touche de la télécommande (épreuve du facteur).', 'Pre-programmed action: it starts when you press this key on the remote control.') },
  // Mouvements
  { type: 'mv_avancer_temps', message0: t('avancer à %1 %% de puissance pendant %2 s', 'move forward at %1 %% power for %2 s'), args0: [num('P', 50), num('S', 1)], inputsInline: true, previousStatement: null, nextStatement: null, colour: C.mouvements },
  { type: 'mv_reculer_temps', message0: t('reculer à %1 %% de puissance pendant %2 s', 'move backward at %1 %% power for %2 s'), args0: [num('P', 50), num('S', 1)], inputsInline: true, previousStatement: null, nextStatement: null, colour: C.mouvements },
  { type: 'mv_tourner_temps', message0: t('tourner à %1 à %2 %% de puissance pendant %3 s', 'turn %1 at %2 %% power for %3 s'), args0: [{ type: 'field_dropdown', name: 'D', options: [[t('gauche', 'left'), 'G'], [t('droite', 'right'), 'D']] }, num('P', 50), num('S', 1)], inputsInline: true, previousStatement: null, nextStatement: null, colour: C.mouvements },
  { type: 'mv_avancer_cm', message0: t('%1 de %2 cm', '%1 %2 cm'), args0: [{ type: 'field_dropdown', name: 'D', options: [[t('avancer', 'move forward'), '1'], [t('reculer', 'move backward'), '-1']] }, num('CM', 10)], inputsInline: true, previousStatement: null, nextStatement: null, colour: C.mouvements, tooltip: t('Les moteurs à encodeur mesurent la distance parcourue.', 'The encoder motors measure the distance travelled.') },
  { type: 'mv_tourner_deg', message0: t('tourner à %1 de %2 °', 'turn %1 %2 °'), args0: [{ type: 'field_dropdown', name: 'D', options: [[t('gauche', 'left'), 'G'], [t('droite', 'right'), 'D']] }, num('A', 90)], inputsInline: true, previousStatement: null, nextStatement: null, colour: C.mouvements },
  { type: 'mv_avancer', message0: t('%1 à %2 %% de puissance', '%1 at %2 %% power'), args0: [{ type: 'field_dropdown', name: 'D', options: [[t('avancer', 'move forward'), '1'], [t('reculer', 'move backward'), '-1']] }, num('P', 50)], inputsInline: true, previousStatement: null, nextStatement: null, colour: C.mouvements, tooltip: t('Le robot roule sans s\'arrêter, jusqu\'au prochain bloc de mouvement.', 'The robot keeps moving until the next movement block.') },
  { type: 'mv_moteurs', message0: t('moteur gauche %1 %% moteur droit %2 %%', 'left motor %1 %% right motor %2 %%'), args0: [num('G', 50), num('D', 50)], inputsInline: true, previousStatement: null, nextStatement: null, colour: C.mouvements, tooltip: t('De -100 à 100. Deux puissances différentes font tourner le robot.', 'From -100 to 100. Two different powers make the robot turn.') },
  { type: 'mv_arreter', message0: t('arrêter les moteurs', 'stop the motors'), previousStatement: null, nextStatement: null, colour: C.mouvements },
  // Capteurs
  { type: 'cp_distance', message0: t('distance mesurée par ultrasons (cm)', 'ultrasonic distance (cm)'), output: 'Number', colour: C.capteurs, tooltip: t('De 3 à 300 cm. 300 = rien devant.', 'From 3 to 300 cm. 300 = nothing in front.') },
  { type: 'cp_noir', message0: t('la sonde %1 voit la ligne noire ?', 'probe %1 sees the black line?'), args0: [{ type: 'field_dropdown', name: 'S', options: SONDES }], output: 'Boolean', colour: C.capteurs },
  { type: 'cp_ecart', message0: t('écart à la ligne (-100 à 100)', 'line deviation (-100 to 100)'), output: 'Number', colour: C.capteurs, tooltip: t('Négatif : la ligne est à gauche. Positif : la ligne est à droite. 0 : la ligne est au milieu (ou introuvable).', 'Negative: the line is on the left. Positive: the line is on the right. 0: the line is in the middle (or not found).') },
  { type: 'cp_couleur', message0: t('la sonde %1 voit la couleur %2 ?', 'probe %1 sees the colour %2?'), args0: [{ type: 'field_dropdown', name: 'S', options: SONDES }, { type: 'field_dropdown', name: 'C', options: SOL }], output: 'Boolean', colour: C.capteurs },
  { type: 'cp_batterie', message0: t('niveau de la batterie (%%)', 'battery level (%%)'), output: 'Number', colour: C.capteurs },
  { type: 'cp_energie', message0: t('énergie dépensée depuis le départ (J)', 'energy used since the start (J)'), output: 'Number', colour: C.capteurs, tooltip: t('Estimation du simulateur. Sur le vrai robot, compare le niveau de batterie avant et après.', 'Simulator estimate. On the real robot, compare the battery level before and after.') },
  { type: 'cp_minuteur', message0: t('minuteur (s)', 'timer (s)'), output: 'Number', colour: C.capteurs },
  { type: 'cp_raz_minuteur', message0: t('remettre le minuteur à zéro', 'reset the timer'), previousStatement: null, nextStatement: null, colour: C.capteurs },
  { type: 'cp_numero', message0: t('numéro de ce robot', 'number of this robot'), output: 'Number', colour: C.capteurs, tooltip: t('Épreuve de danse : 1, 2 ou 3. Les robots suivent le même programme mais peuvent faire des gestes différents.', 'Dance: 1, 2 or 3. The robots follow the same program but can make different moves.') },
  // Instrument : pince
  { type: 'in_fermer', message0: t('fermer la pince (attraper l\'objet)', 'close the gripper (grab the object)'), previousStatement: null, nextStatement: null, colour: C.instrument },
  { type: 'in_ouvrir', message0: t('ouvrir la pince (déposer l\'objet)', 'open the gripper (drop the object)'), previousStatement: null, nextStatement: null, colour: C.instrument },
  { type: 'in_couleur_devant', message0: t('couleur du colis devant la pince', 'colour of the object in front of the gripper'), output: 'String', colour: C.instrument, tooltip: t('rouge, bleu, vert, jaune, ou « aucun » s\'il n\'y a pas de colis.', 'red, blue, green, yellow, or “none” if there is no object.') },
  { type: 'in_couleur_porte', message0: t('couleur du colis porté', 'colour of the object carried'), output: 'String', colour: C.instrument },
  { type: 'in_est', message0: t('le colis porté est %1 ?', 'the object carried is %1?'), args0: [{ type: 'field_dropdown', name: 'C', options: ['rouge', 'bleu', 'vert', 'jaune'].map(c => [coul(c), c]) }], output: 'Boolean', colour: C.instrument },
  { type: 'in_porte', message0: t('le robot porte un colis ?', 'the robot is carrying an object?'), output: 'Boolean', colour: C.instrument },
  // Lumière et écran
  { type: 'le_led', message0: t('allumer les LED en %1', 'light the LEDs %1'), args0: [{ type: 'field_dropdown', name: 'C', options: COULEURS }], previousStatement: null, nextStatement: null, colour: C.lumiere },
  { type: 'le_eteindre', message0: t('éteindre les LED', 'turn off the LEDs'), previousStatement: null, nextStatement: null, colour: C.lumiere },
  { type: 'le_afficher', message0: t('afficher %1 sur l\'écran', 'show %1 on the screen'), args0: [{ type: 'input_value', name: 'T', shadow: { type: 'text', fields: { TEXT: t('Bonjour', 'Hello') } } }], inputsInline: true, previousStatement: null, nextStatement: null, colour: C.lumiere },
  // Musique
  { type: 'mu_note', message0: t('jouer la note %1 pendant %2 s', 'play note %1 for %2 s'), args0: [{ type: 'field_dropdown', name: 'N', options: NOTES }, num('S', 0.25)], inputsInline: true, previousStatement: null, nextStatement: null, colour: C.musique },
  { type: 'mu_temps', message0: t('attendre le prochain temps de la musique', 'wait for the next beat of the music'), previousStatement: null, nextStatement: null, colour: C.musique, tooltip: t('Épreuve de danse : attend le prochain battement (100 battements par minute).', 'Waits for the next beat (100 beats per minute).') },
  { type: 'mu_numero_temps', message0: t('numéro du temps de la musique', 'beat number of the music'), output: 'Number', colour: C.musique },
  // Contrôle
  { type: 'ct_attendre', message0: t('attendre %1 s', 'wait %1 s'), args0: [num('S', 1)], inputsInline: true, previousStatement: null, nextStatement: null, colour: C.controle },
  { type: 'ct_attendre_jusqua', message0: t('attendre jusqu\'à %1', 'wait until %1'), args0: [{ type: 'input_value', name: 'C', check: 'Boolean' }], inputsInline: true, previousStatement: null, nextStatement: null, colour: C.controle },
  { type: 'ct_toujours', message0: t('répéter indéfiniment %1 %2', 'forever %1 %2'), args0: [{ type: 'input_dummy' }, { type: 'input_statement', name: 'DO' }], previousStatement: null, colour: C.controle },
  { type: 'ct_stop', message0: t('arrêter le programme', 'stop the program'), previousStatement: null, colour: C.controle },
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
  // En anglais, la couleur lue est donnée en anglais (red, blue…) ; les valeurs internes restent en français.
  const lue = f => EN ? [`(c => ${JSON.stringify(Object.fromEntries(['rouge', 'bleu', 'vert', 'jaune', 'aucun'].map(c => [c, coul(c)])))}[c] || c)(${f})`, Order.FUNCTION_CALL] : [f, Order.FUNCTION_CALL];
  G.forBlock.in_couleur_devant = () => lue('R.couleurColis()');
  G.forBlock.in_couleur_porte = () => lue('R.couleurPorte()');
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
    cat(t('Événements', 'Events'), C.evenements, [bloc('ev_demarrage'), bloc('ev_bouton')]),
    cat(t('Mouvements', 'Movement'), C.mouvements, ['mv_avancer_temps', 'mv_reculer_temps', 'mv_tourner_temps', 'mv_avancer_cm', 'mv_tourner_deg', 'mv_avancer', 'mv_moteurs', 'mv_arreter'].map(t => bloc(t))),
    cat(t('Capteurs', 'Sensors'), C.capteurs, ['cp_distance', 'cp_noir', 'cp_ecart', 'cp_couleur', 'cp_batterie', 'cp_energie', 'cp_minuteur', 'cp_raz_minuteur', 'cp_numero'].map(t => bloc(t))),
    cat(t('Pince (instrument)', 'Gripper (tool)'), C.instrument, ['in_fermer', 'in_ouvrir', 'in_couleur_devant', 'in_couleur_porte', 'in_est', 'in_porte'].map(t => bloc(t))),
    cat(t('Lumière et écran', 'Light and screen'), C.lumiere, ['le_led', 'le_eteindre', 'le_afficher'].map(t => bloc(t))),
    cat(t('Musique', 'Music'), C.musique, ['mu_note', 'mu_temps', 'mu_numero_temps'].map(t => bloc(t))),
    cat(t('Contrôle', 'Control'), C.controle, [
      bloc('ct_attendre'),
      bloc('controls_repeat_ext', { inputs: { TIMES: { shadow: { type: 'math_number', fields: { NUM: 4 } } } } }),
      bloc('ct_toujours'),
      bloc('controls_if'),
      bloc('controls_if', { extraState: { hasElse: true } }),
      bloc('ct_attendre_jusqua'),
      bloc('controls_whileUntil', { fields: { MODE: 'UNTIL' } }),
      bloc('ct_stop'),
    ]),
    cat(t('Opérateurs', 'Operators'), '#59C059', [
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
