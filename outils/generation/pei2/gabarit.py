"""Gabarit des pages du cours PEI 2 « Créer un site web » (pleine largeur).
Usage depuis fr/pei2/sites-web :  python3 ../../../outils/generation/pei2/ch5.py 05-composants.html"""

ENTETE = "Design PEI 2 · Communautés virtuelles"

def page(titre_onglet, titre_html, sous_titre, contenu, partie="cours", chapitre=None, css_extra=(), js_extra=(), style=""):
    css = "".join(f'\n<link rel="stylesheet" href="../../../commun/{c}">' for c in css_extra)
    js = "".join(f'\n<script src="{j}"></script>' for j in js_extra)
    nav_sec = f'<nav class="sections" data-chapitre="{chapitre}"></nav>' if chapitre else '<nav class="sections"></nav>'
    prog = '\n    <div class="progression"></div>' if chapitre else ""
    style = f"\n<style>\n{style}\n</style>" if style else ""
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titre_onglet} · {ENTETE}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<!-- Styles communs : atelier-graphique (style Material sobre), puis atelier-web (pleine largeur, code) -->
<link rel="stylesheet" href="../../../commun/base.css">
<link rel="stylesheet" href="../../../commun/themes/atelier-graphique.css">
<link rel="stylesheet" href="../../../commun/themes/atelier-web.css">
<link rel="stylesheet" href="../../../commun/exercices.css">
<link rel="stylesheet" href="../../../commun/menus.css">
<link rel="stylesheet" href="../../../commun/atelier-code.css">{css}
<script>/* Dans une iframe : mode « intégré » (le menu de Google Sites remplace le nôtre), sauf si l'adresse contient ?complet (tout le site dans une seule iframe) */
(function(){{var d=document.documentElement,c=/[?&]complet/.test(location.search);try{{if(c)sessionStorage.setItem("complet","1");else c=sessionStorage.getItem("complet")==="1"}}catch(e){{}}var f=true;try{{f=self!==top}}catch(e){{}}if(f&&!c)d.classList.add("integre")}})();</script>{style}
</head>
<body>
<header class="board">
  <div class="board-in">
    <nav class="unite" data-partie="{partie}"></nav>
    <span class="balise-deco" aria-hidden="true">&lt;/&gt;</span>
    <div>
      <p class="silk">{ENTETE} · {sous_titre}</p>
      <h1>{titre_html}</h1>
    </div>{prog}
  </div>
</header>

<div class="avec-sections">
{nav_sec}
<main class="chapitre">
{contenu}
</main>
</div>
<script src="unite.js"></script>
<script src="chapitres.js"></script>
<script src="composants/liste.js"></script>
<script src="../../../commun/parcours.js"></script>
<script src="../../../commun/exercices.js"></script>
<script src="../../../commun/menus.js"></script>
<script src="../../../commun/atelier-code.js"></script>{js}
</body>
</html>
'''

def bilan(items, retiens):
    lignes = "\n".join(f'    <label><input type="checkbox"> {i}</label>' for i in items)
    return f'''
  <section id="je-sais" data-menu="Je sais…" class="bilan" aria-labelledby="t-bilan">
    <h2 id="t-bilan">✅ Je sais…</h2>
{lignes}
    <p><em>Retiens : {retiens}</em></p>
    <div class="suite"></div>
  </section>'''

def code(texte):
    """Bloc de code coloré (le texte est échappé ici, la coloration est faite par atelier-code.js)."""
    import html
    return f'<pre class="code" data-colorer><code>{html.escape(texte.strip(chr(10)))}</code></pre>'

def ecrire(nom, contenu):
    open(nom, "w", encoding="utf-8").write(contenu)
    print("écrit :", nom)

def atelier(titre, code_depart, hauteur=360):
    """Atelier de code (mode normal) avec un code de départ court."""
    import html
    return f'<div class="atelier" data-titre="{titre}" data-hauteur="{hauteur}"><textarea>{html.escape(code_depart.strip(chr(10)))}</textarea></div>'

def tableau(entetes, lignes, classe="journal"):
    th = "".join(f"<th>{e}</th>" for e in entetes)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in l) + "</tr>" for l in lignes)
    return f'<table class="{classe}"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'
