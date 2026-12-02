"""PEI 3 · Robots (mBot2). Assemble un chapitre du cours à partir du gabarit commun (en-tête, menus, scripts)."""
import sys

def page(num, titre_court, titre_html, duree, contenu, polices_extra="", style_extra=""):
    extra = f'\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{polices_extra}&display=swap">' if polices_extra else ""
    style = f"\n<style>\n{style_extra}\n</style>" if style_extra else ""
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{num}. {titre_court} · Design PEI 3</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{extra}
<!-- Styles communs : à modifier une seule fois pour toutes les pages -->
<link rel="stylesheet" href="../../../commun/base.css">
<link rel="stylesheet" href="../../../commun/themes/atelier-graphique.css">
<link rel="stylesheet" href="../../../commun/exercices.css">
<link rel="stylesheet" href="../../../commun/menus.css">
<!-- Intégrée dans Google Sites : le menu de Sites remplace le menu horizontal -->
<script>/* Dans une iframe : mode « intégré » (le menu de Google Sites remplace le nôtre), sauf si l'adresse contient ?complet (tout le site dans une seule iframe) */
(function(){{var d=document.documentElement,c=/[?&]complet/.test(location.search);try{{if(c)sessionStorage.setItem("complet","1");else c=sessionStorage.getItem("complet")==="1"}}catch(e){{}}var f=true;try{{f=self!==top}}catch(e){{}}if(f&&!c)d.classList.add("integre")}})();</script>{style}
</head>
<body>
<header class="board">
  <div class="board-in">
    <nav class="unite" data-partie="cours"></nav>
    <svg class="calage" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="11" fill="none" stroke="#F7F3EA" stroke-width="1.5"/><path d="M20 2v36M2 20h36" stroke="#F7F3EA" stroke-width="1.5"/></svg>
    <div>
      <p class="silk">Design PEI 3 · Cinéma et héros · {duree}</p>
      <h1>{titre_html}</h1>
    </div>
    <div class="progression"></div>
  </div>
</header>

<div class="avec-sections">
<nav class="sections" data-chapitre="{num}"></nav>
<main class="chapitre">
{contenu}
</main>
</div>
<script src="unite.js"></script>
<script src="chapitres.js"></script>
<script src="../../../commun/parcours.js"></script>
<script src="../../../commun/exercices.js"></script>
<script src="../../../commun/menus.js"></script>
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
