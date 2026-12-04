// Langue du simulateur : anglais si la page est en anglais (<html lang="en">), sinon français.
export const EN = /^en/i.test(document.documentElement.lang || '');
export const t = (fr, en) => (EN ? en : fr);
// Noms des couleurs (les valeurs internes restent en français)
const COUL = { rouge: 'red', orange: 'orange', jaune: 'yellow', vert: 'green', cyan: 'cyan', bleu: 'blue', violet: 'purple', blanc: 'white', noir: 'black', aucun: 'none' };
export const coul = c => (EN ? COUL[c] || c : c);
