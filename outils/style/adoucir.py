"""Style commun des sites de cours (choix de Yao, 2026-12-04 : « variante 3, tout en bleu clair »).

Deux opérations, idempotentes, à relancer après chaque régénération de pages ou resynchronisation avec main :
1. ajoute commun/serein.css EN DERNIER dans chaque page HTML (angles droits, une ligne sous le bandeau, etc.) ;
2. remplace l'orange (et le jaune des styles propres aux pages) par les bleus du logo, dans les pages HTML,
   les feuilles commun/*.css et les générateurs outils/generation/**/*.py (pour que les pages régénérées gardent le style).
   Texte orange, ou fond orange sous un texte blanc : bleu soutenu (lisible) ; traits et liserés : bleu clair du logo.

Usage : python3 outils/style/adoucir.py   (depuis n'importe où)"""
import os, re

RACINE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MARQUE = 'commun/serein.css'
BLEU_CLAIR, BLEU_SOUTENU = '#25AAE2', '#1479AD'   # logo ; version foncée pour du texte (contraste AA)
COULEURS = {   # ancienne couleur -> nouvelle
    'E07B12': BLEU_CLAIR, 'E07A10': BLEU_CLAIR,           # orange
    'FDEBD6': '#E3F4FC', 'FDE4D3': '#D5EEFA',             # orange pâle
    'FFF4E0': '#EAF6FD',                                  # fond orangé très pâle
    'A35405': '#0B6E99', '8A4706': '#0B5F85',             # orange foncé (texte)
    'FFC98A': '#8FD3F4',                                  # pêche (texte sur fond sombre)
}
COULEURS_PAGES = {'F2B705': BLEU_CLAIR, 'B88700': '#2E56AD'}   # jaune : seulement dans les styles propres aux pages
MOTIF = re.compile(r'#(' + '|'.join(list(COULEURS) + list(COULEURS_PAGES)) + r')\b', re.I)
ORANGE = r'#(?:E07B12|E07A10)\b'
# Chapitres qui ENSEIGNENT les couleurs : l'orange y est un exemple (« Orange : joie, chaleur »), on n'y touche pas.
GARDER_COULEURS = {'fr/pei1/design-graphique/03-couleur.html', 'en/myp1/graphic-design/03-colour.html',
                   'outils/generation/ch3.py'}


def recolorer(s, avec_jaune):
    table = dict(COULEURS, **(COULEURS_PAGES if avec_jaune else {}))
    # texte orange : bleu soutenu (le bleu clair du logo est trop pâle pour du texte sur fond blanc)
    s = re.sub(r'((?<![-\w])color:\s*)' + ORANGE, r'\1' + BLEU_SOUTENU, s, flags=re.I)

    def regle(m):  # fond orange sous du texte blanc : bleu soutenu
        bloc = m.group(0)
        if re.search(r'(?<![-\w])color:\s*#fff(?:fff)?\b', bloc, re.I) or 'thead' in bloc:
            bloc = re.sub(r'(background(?:-color)?:\s*)' + ORANGE, r'\1' + BLEU_SOUTENU, bloc, flags=re.I)
        return bloc

    s = re.sub(r'[^{}]*\{[^{}]*\}', regle, s)
    return MOTIF.sub(lambda c: table.get(c.group(1).upper(), c.group(0)), s)


liens = modifies = 0
for dossier, sous, noms in os.walk(RACINE):
    sous[:] = [d for d in sous if d != '.git']
    for n in noms:
        p = os.path.join(dossier, n)
        rel = os.path.relpath(p, RACINE).replace(os.sep, '/')
        if rel.startswith('outils/style/') or rel.endswith('serein-doux.css'):
            continue
        recolorer_ici = rel not in GARDER_COULEURS
        est_html = p.endswith('.html') and not rel.startswith('outils/')
        est_css = rel.startswith('commun/') and p.endswith('.css')
        est_gen = rel.startswith('outils/generation/') and p.endswith('.py')
        if not (est_html or est_css or est_gen):
            continue
        with open(p, encoding='utf-8', errors='surrogateescape', newline='') as f:
            s = f.read()
        t = recolorer(s, avec_jaune=not est_css) if recolorer_ici else s
        if est_html and MARQUE not in t and '</head>' in t and 'commun/' in t:
            chemin = os.path.relpath(os.path.join(RACINE, MARQUE), os.path.dirname(p)).replace(os.sep, '/')
            t = t.replace('</head>', f'<link rel="stylesheet" href="{chemin}"><!-- style commun : en dernier -->\n</head>', 1)
            liens += 1
        if t != s:
            modifies += 1
            with open(p, 'w', encoding='utf-8', errors='surrogateescape', newline='') as f:
                f.write(t)
print(f'{liens} liens ajoutés, {modifies} fichiers modifiés')
