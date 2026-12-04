"""Ajoute la feuille commune commun/serein.css (style « serein ») à toutes les pages HTML du site.
Idempotent : relancer après chaque régénération de pages (ou après une resynchronisation avec main).
Usage : python3 outils/style/adoucir.py   (depuis la racine du dépôt)"""
import os, re, sys
RACINE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MARQUE = 'commun/serein.css'
n = 0
for dossier, _, fichiers in os.walk(RACINE):
    if '/.git' in dossier or '/outils' in dossier:
        continue
    for f in fichiers:
        if not f.endswith('.html'):
            continue
        p = os.path.join(dossier, f)
        s = open(p, encoding='utf-8').read()
        if MARQUE in s or '</head>' not in s or 'commun/' not in s:
            continue  # déjà fait, ou page sans les styles communs
        rel = os.path.relpath(os.path.join(RACINE, MARQUE), dossier).replace(os.sep, '/')
        s = s.replace('</head>', f'<link rel="stylesheet" href="{rel}"><!-- style serein commun : en dernier -->\n</head>', 1)
        open(p, 'w', encoding='utf-8').write(s)
        n += 1
print(n, 'pages mises à jour')
