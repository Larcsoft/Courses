import { L } from './langue.js';
// Programmes de départ (volontairement simples : les élèves les améliorent)
const N = v => ({ shadow: { type: 'math_number', fields: { NUM: v } } });
const T = t => ({ shadow: { type: 'text', fields: { TEXT: t } } });
// enchaîne une liste de blocs avec « next »
function suite(blocs) {
  for (let i = blocs.length - 2; i >= 0; i--) blocs[i].next = { block: blocs[i + 1] };
  return blocs[0];
}
const b = (type, fields, inputs) => ({ type, ...(fields ? { fields } : {}), ...(inputs ? { inputs } : {}) });
const pile = (x, y, chapeau, blocs) => ({ ...chapeau, x, y, next: { block: suite(blocs) } });
const espace = (...piles) => ({ blocks: { languageVersion: 0, blocks: piles } });
const si = (cond, alors, sinon) => ({
  type: 'controls_if', ...(sinon ? { extraState: { hasElse: true } } : {}),
  inputs: { IF0: { block: cond }, DO0: { block: suite(alors) }, ...(sinon ? { ELSE: { block: suite(sinon) } } : {}) },
});
const compare = (op, a, v) => ({ type: 'logic_compare', fields: { OP: op }, inputs: { A: { block: a }, B: N(v) } });
const toujours = blocs => ({ type: 'ct_toujours', inputs: { DO: { block: suite(blocs) } } });

export const EXEMPLES = {
  roches: espace(pile(30, 30, b('ev_demarrage'), [
    b('le_afficher', null, { T: T(L('Cap sur la base !', 'Heading for the base!')) }),
    toujours([
      si(compare('LT', b('cp_distance'), 25),
        [b('mv_arreter'), b('mv_tourner_deg', { D: 'G' }, { A: N(90) })],
        [b('mv_avancer', { D: '1' }, { P: N(40) })]),
    ]),
  ])),
  echantillon: espace(
    pile(30, 30, b('ev_demarrage'), [b('le_afficher', null, { T: T(L('Rover prêt !', 'Rover ready!')) }), b('le_led', { C: 'orange' })]),
    pile(30, 230, b('ev_bouton', { B: '1' }), [b('in_fermer')]),
    pile(30, 380, b('ev_bouton', { B: '2' }), [b('in_ouvrir'), b('mv_avancer_cm', { D: '-1' }, { CM: N(15) })]),
  ),
  signal: espace(pile(30, 30, b('ev_demarrage'), [
    b('le_afficher', null, { T: T(L('Base, ici le rover !', 'Base, this is the rover!')) }),
    { type: 'controls_repeat_ext', inputs: { TIMES: N(3), DO: { block: suite([
      b('le_led', { C: 'rouge' }), b('mu_temps'),
      b('le_led', { C: 'vert' }), b('mu_temps'),
    ]) } } },
    b('le_eteindre'),
  ])),
  fromage: espace(pile(30, 30, b('ev_demarrage'), [
    b('le_afficher', null, { T: T(L('Je cherche le fromage', 'Looking for the cheese')) }),
    b('le_led', { C: 'jaune' }),
    toujours([
      si(compare('LT', b('cp_distance'), 20),
        [b('mv_arreter'), b('mv_tourner_deg', { D: 'G' }, { A: N(90) })],
        [b('mv_avancer', { D: '1' }, { P: N(40) })]),
    ]),
  ])),
  facteur: espace(
    pile(30, 30, b('ev_demarrage'), [b('le_afficher', null, { T: T(L('Facteur prêt !', 'Postman ready!')) }), b('le_led', { C: 'vert' })]),
    pile(30, 190, b('ev_bouton', { B: '1' }), [
      b('in_fermer'),
      { type: 'le_afficher', inputs: { T: { shadow: { type: 'text', fields: { TEXT: '' } }, block: b('in_couleur_porte') } } },
    ]),
    pile(30, 330, b('ev_bouton', { B: '2' }), [b('in_ouvrir'), b('mv_avancer_cm', { D: '-1' }, { CM: N(15) })]),
    pile(30, 450, b('ev_bouton', { B: '3' }), [b('mv_tourner_deg', { D: 'G' }, { A: N(90) })]),
    pile(30, 550, b('ev_bouton', { B: '4' }), [b('mv_tourner_deg', { D: 'D' }, { A: N(90) })]),
  ),
  danse: espace(pile(30, 30, b('ev_demarrage'), [
    b('le_afficher', null, { T: T(L('On danse !', 'Let\'s dance!')) }),
    { type: 'controls_repeat_ext', inputs: { TIMES: N(8), DO: { block: suite([
      b('mu_temps'),
      si(compare('EQ', b('cp_numero'), 1),
        [b('le_led', { C: 'rouge' }), b('mv_tourner_temps', { D: 'G' }, { P: N(50), S: N(0.3) })],
        [b('le_led', { C: 'bleu' }), b('mv_tourner_temps', { D: 'D' }, { P: N(50), S: N(0.3) })]),
    ]) } } },
    b('le_eteindre'),
  ])),
  piste: espace(pile(30, 30, b('ev_demarrage'), [
    toujours([
      si(b('cp_noir', { S: 'L1' }),
        [b('mv_moteurs', null, { G: N(15), D: N(45) })],
        [si(b('cp_noir', { S: 'R1' }), [b('mv_moteurs', null, { G: N(45), D: N(15) })], [b('mv_moteurs', null, { G: N(40), D: N(40) })])]),
    ]),
  ])),
};
