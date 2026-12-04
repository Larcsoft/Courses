// Langue du simulateur : anglais si la page est en anglais (<html lang="en">), français sinon.
export const EN = /^en/i.test(document.documentElement.lang || '');
export const L = (fr, en) => (EN ? en : fr);
// Noms des couleurs (les valeurs internes restent en français)
const NOMS_EN = { rouge: 'red', orange: 'orange', jaune: 'yellow', vert: 'green', cyan: 'cyan', bleu: 'blue', violet: 'purple', blanc: 'white', noir: 'black', aucun: 'none' };
export const couleur = c => (EN ? NOMS_EN[c] || c : c);
