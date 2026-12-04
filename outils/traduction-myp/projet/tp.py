"""Pages Projet par critère (accueil + A, B, C, D) : traduction FR -> EN des 5 pages d'un niveau.
  python3 tp.py x <niveau> <dossier_fr>        liste numérotée des segments à traduire (hors COMMUN)
  python3 tp.py a <niveau> <dossier_fr> <dossier_en>   applique commun.py + <niveau>.py (liste EN dans l'ordre)
niveau = myp1 | myp2 | myp4 ; les pages FR viennent du générateur outils/generation/projet_criteres.py."""
import sys, os
ICI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(ICI))
from outil import extraire, appliquer
PAGES=['projet','projet-a','projet-b','projet-c','projet-d']
def charge(f):
    ns={}; exec(open(os.path.join(ICI,f),encoding='utf-8').read(), ns); return ns
def segments(dfr, commun):
    s=[]
    for p in PAGES:
        for x in extraire(open(f'{dfr}/{p}.html',encoding='utf-8').read()):
            if x not in s and x not in commun: s.append(x)
    return s
if __name__=='__main__':
    C=charge('commun.py')['COMMUN']
    niv, dfr = sys.argv[2], sys.argv[3]
    segs=segments(dfr, C)
    if sys.argv[1]=='x':
        for i,x in enumerate(segs): print(i, repr(x))
    else:
        ns=charge(f'{niv}.py'); EN=ns['EN']
        if len(EN)!=len(segs):
            for i,(a,b) in enumerate(zip(segs,EN)): print(i, a[:60], '=>', b[:60])
            raise SystemExit(f'{len(segs)} segments, {len(EN)} traductions')
        d=dict(C); d.update(zip(segs,EN)); d.update({'vrai':'vrai','faux':'faux'})
        ren=dict(ns['RENOMME']); ren.update({f'{p}.html':p.replace('projet','project')+'.html' for p in PAGES})
        for p in PAGES:
            out,manque=appliquer(open(f'{dfr}/{p}.html',encoding='utf-8').read(), d)
            assert not manque, manque[:3]
            out=out.replace('<html lang="fr">','<html lang="en">')
            for a,b in ren.items(): out=out.replace(f'"{a}"',f'"{b}"').replace(f'"{a}#',f'"{b}#')
            if 'POST' in ns: out=ns['POST'](out)
            dest=f"{sys.argv[4]}/{p.replace('projet','project')}.html"
            open(dest,'w',encoding='utf-8').write(out); print('écrit', dest)
