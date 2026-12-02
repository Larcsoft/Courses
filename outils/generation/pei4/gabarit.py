"""Gabarit des pages du cours PEI 4 « Héritage » : base de données et jeu (pleine largeur).
Usage depuis fr/pei4/jeu-base-de-donnees :  python3 ../../../outils/generation/pei4/ch1.py"""

ENTETE = "Design PEI 4 · La Ferme des animaux"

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
    <span class="balise-deco" aria-hidden="true">▦</span>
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

def pre(texte):
    """Bloc de code sans coloration (Python, SQL, pseudo-code)."""
    import html
    return f'<pre class="code"><code>{html.escape(texte.strip(chr(10)))}</code></pre>'

def section(id_, menu, etiquette, icone, titre, corps, niveau=1):
    """Section standard d'un chapitre. niveau=2 : sous-partie (titre h3, sans étiquette)."""
    if niveau == 2:
        return f'''
  <section id="{id_}" data-menu="{menu}" data-niveau="2" class="bloc" aria-labelledby="t-{id_}">
    <h3 id="t-{id_}" style="font-size:1.35rem">{titre}</h3>
{corps}
  </section>'''
    return f'''
  <section id="{id_}" data-menu="{menu}" class="bloc" aria-labelledby="t-{id_}">
    <p class="etiquette"><i>{icone}</i> {etiquette}</p>
    <h2 id="t-{id_}">{titre}</h2>
{corps}
  </section>'''

def cahier(titre, items):
    li = "\n".join(f"        <li>{i}</li>" for i in items)
    return f'''
  <section id="a-ecrire" data-menu="À écrire" class="bloc" aria-labelledby="t-ecrire">
    <p class="etiquette"><i>✏️</i> À écrire dans le cahier</p>
    <div class="cahier">
      <h3 id="t-ecrire">{titre}</h3>
      <ul>
{li}
      </ul>
    </div>
  </section>'''

def exercices(*exos):
    return '''
  <section id="exercices" data-menu="Exercices sur le site" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Exercices sur le site</p>
    <h2 id="t-exos">À toi de jouer</h2>
    <p><span class="score"></span></p>
    <div class="exos-grille">
''' + "\n".join(exos) + '''
    </div>
  </section>'''

def qcm(question, choix, bon, explication=""):
    b = "".join(f'<button{" data-ok" if i == bon else ""}>{c}</button>' for i, c in enumerate(choix))
    return f'      <div class="exo" data-type="qcm" data-explication="{explication}">\n        <p class="q">{question}</p>\n        <div class="choix">{b}</div>\n      </div>'

def vraifaux(question, items):
    li = "\n".join(f'          <li data-reponse="{"vrai" if v else "faux"}" data-explication="{e}">{t}</li>' for t, v, e in items)
    return f'      <div class="exo" data-type="vraifaux">\n        <p class="q">{question}</p>\n        <ol>\n{li}\n        </ol>\n      </div>'

def associer(question, options, items, explication=""):
    li = "\n".join(f'          <li data-reponse="{r}">{t}</li>' for t, r in items)
    return f'      <div class="exo" data-type="associer" data-options="{"|".join(options)}" data-explication="{explication}">\n        <p class="q">{question}</p>\n        <ol>\n{li}\n        </ol>\n      </div>'

def ordre(question, items, explication=""):
    li = "\n".join(f"          <li>{t}</li>" for t in items)
    return f'      <div class="exo" data-type="ordre" data-explication="{explication}">\n        <p class="q">{question}</p>\n        <ol>\n{li}\n        </ol>\n      </div>'

def ex_cahier(titre, etapes):
    li = "\n".join(f"        <li>{e}</li>" for e in etapes)
    return f'''
  <section id="exercice-cahier" data-menu="Exercice dans le cahier" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>📓</i> Exercice dans le cahier</p>
    <h2 id="t-cahier">{titre}</h2>
    <div class="consigne">
      <ol>
{li}
      </ol>
    </div>
  </section>'''

def plus_loin(*items):
    d = "".join(f'''
    <details class="loin">
      <summary{' id="t-loin"' if i == 0 else ''}>{s}</summary>
      <div class="dedans">{c}</div>
    </details>''' for i, (s, c) in enumerate(items))
    return f'''
  <section id="plus-loin" data-menu="Pour aller plus loin" class="bloc" aria-labelledby="t-loin">
    <p class="etiquette"><i>🚀</i> Pour aller plus loin</p>{d}
  </section>'''

def mode_emploi(etapes):
    li = "\n".join(f"      <li><b>{t}</b>{d}</li>" for t, d in etapes)
    return f'    <ol class="mode-emploi">\n{li}\n    </ol>'

def chapitre(n, fichier, titre_onglet, titre_html, duree, contenu, style="", js=()):
    ecrire(fichier, page(f"{n}. {titre_onglet}", titre_html, duree, contenu, partie="cours", chapitre=n,
                         css_extra=("boite-composants.css",), style=style, js_extra=js))
