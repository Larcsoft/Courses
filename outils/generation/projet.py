"""Génère projet.html : la page « tout en un » du Projet (lancer depuis fr/pei1/design-graphique)."""
import re, sys

src = open("activite-conceptuelle.html", encoding="utf-8").read()
integre = re.search(r"<script>/\* Dans une iframe.*?</script>", src, re.S).group(0)

style = """
.rail{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:14px 18px;margin:0 0 6px}
.rail ol{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:10px;counter-reset:r}
.rail li{counter-increment:r;position:relative;padding:8px 10px 8px 44px;border-radius:10px;background:var(--paper)}
.rail li::before{content:counter(r);position:absolute;left:8px;top:8px;width:28px;height:28px;border-radius:50%;background:#204394;color:#fff;display:grid;place-items:center;font-weight:700}
.rail li.fini{background:#E5F4EA}.rail li.fini::before{background:#1E7F46;content:"✓"}
.rail a{font-weight:700;color:inherit;text-decoration:none;display:block}
.rail small{display:block;color:var(--muted)}
.rail .prog{font-family:"Roboto Mono",monospace;font-size:.75rem}
.etape h2 small{font-weight:500;font-size:.55em;color:var(--muted);margin-left:.4em}
.produire,.diapos,.exemple-p,.liste-ctrl{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:14px 18px}
.produire h3,.diapos h3,.exemple-p h3,.liste-ctrl h3{margin:0 0 6px}
.produire ol,.diapos ul{margin:0;padding-left:1.3rem;display:grid;gap:6px}
.diapos{border-left:5px solid #F2B705}
.exemple-p{background:var(--accent-soft)}
.liste-ctrl{display:grid;gap:8px}
.liste-ctrl label{display:flex;gap:8px;align-items:flex-start}
.rappel{font-size:.95rem;color:var(--muted)}
.rappel a{font-weight:600}
.sommative{background:#204394;color:#fff;border-radius:var(--r);padding:14px 18px}
.sommative h3{margin:0 0 4px;color:#fff}
#intro .defis{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:10px;margin:0;padding:0;list-style:none}
#intro .defis li{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:10px 14px;font-weight:700;border-top:5px solid var(--accent)}
#intro .defis li:nth-child(3n+2){border-top-color:#0E87B5}#intro .defis li:nth-child(3n){border-top-color:#F2B705}
#e1>.etiquette{background:#204394}#e2>.etiquette{background:#0E87B5}#e3>.etiquette{background:#E07B12}#e4>.etiquette{background:#B88700}#e5>.etiquette{background:#2E8B57}
"""

CH = {1:"01-elements.html",2:"02-typographie.html",3:"03-couleur.html",4:"04-composition.html",5:"05-images.html",
      6:"06-paint-net.html",7:"07-mise-en-page.html",8:"08-infographie.html",9:"09-recherche.html",10:"10-cahier-des-charges.html"}
NOM = {1:"Les éléments",2:"La typographie",3:"La couleur",4:"La composition",5:"Les images",6:"Paint.net",7:"Canva et Word",8:"L'infographie",9:"La recherche",10:"Le cahier des charges"}

def rappel(*nums):
    liens = ", ".join(f'<a class="hors-sites" href="{CH[n]}">chapitre {n}</a><span class="dans-sites">chapitre {n} · {NOM[n]}</span>' for n in nums)
    return f'<p class="rappel">🔁 Besoin d\'un rappel ? {liens}.</p>'

def cases(*items):
    return "\n".join(f'      <label><input type="checkbox"> <span>{i}</span></label>' for i in items)

def etape(n, titre, duree, critere, produire, diapos, exemple, check, rappels, extra=""):
    p = "\n".join(f"        <li>{x}</li>" for x in produire)
    d = "\n".join(f"        <li>{x}</li>" for x in diapos)
    ex = f'    <div class="exemple-p"><h3>💡 Exemple</h3>{exemple}</div>\n' if exemple else ""
    return f'''
  <section id="e{n}" data-menu="{n} · {titre}" class="bloc etape" data-etape="{n}" aria-labelledby="t-e{n}">
    <p class="etiquette"><i>{["🔎","✏️","🛠️","🧪","📦"][n-1]}</i> Étape {n} · {duree} · {critere}</p>
    <h2 id="t-e{n}">{titre}</h2>
    <div class="produire">
      <h3>Ce que je dois produire</h3>
      <ol>
{p}
      </ol>
    </div>
    <div class="diapos">
      <h3>🖼️ Dans mon portfolio (une diapositive par aspect)</h3>
      <ul>
{d}
      </ul>
    </div>
{ex}{extra}    <div class="liste-ctrl" data-etape="{n}">
      <h3>✅ Ma checklist</h3>
{cases(*check)}
    </div>
    {rappel(*rappels)}
  </section>'''

e1 = etape(1, "Rechercher", "2 h", "critère A",
    ["<strong>Mon problème, mon public, mon émotion</strong> : dans mon défi mondial, je choisis <strong>un problème précis</strong> (quoi, qui, où) et je note ma question de recherche (le générateur du chapitre 9 m'aide).",
     "<strong>Mon plan de recherche</strong> : une question par partie de l'infographie, et <strong>2 sources fiables</strong> (nom, titre, année).",
     "<strong>L'analyse d'une infographie existante</strong>, avec la grille du chapitre 8.",
     "<strong>Mon énoncé de projet</strong> : 2 ou 3 phrases qui disent ce que je vais créer, pour qui, et pourquoi."],
    ["Diapo « Mon problème et mon public »", "Diapo « Ma recherche » (faits, chiffres, sources)", "Diapo « Mon analyse d'un exemple »", "Diapo « Mon énoncé de projet »"],
    "<p>« Je vais créer une infographie verticale pour les élèves de mon collège sur <strong>l'eau</strong>. Elle montrera <strong>trois gestes simples</strong> pour économiser l'eau et donnera envie d'agir. Je la réaliserai avec Canva. »</p>",
    ["J'ai transformé mon défi en <strong>un problème précis</strong>, pour <strong>un seul public</strong>.", "Mes questions cherchent les <strong>causes</strong>, les <strong>conséquences</strong>, un <strong>chiffre</strong> et des <strong>gestes</strong>.", "J'ai noté <strong>2 sources fiables</strong> avec leur année.", "J'ai rempli la grille d'analyse pour <strong>une infographie existante</strong>.", "Mon énoncé dit : <strong>quoi, pour qui, pourquoi, avec quel outil</strong>."],
    (8, 9))

e2 = etape(2, "Concevoir", "2 h", "critère B",
    ["<strong>Mon cahier des charges</strong> : ma fonction principale en une phrase, et mes contraintes vérifiables (public, contenu obligatoire, forme graphique, format et technique, temps, émotion).",
     "<strong>Trois croquis différents</strong> de mon infographie, dessinés à la main.",
     "<strong>Mon choix justifié</strong> : je garde un croquis et j'explique pourquoi, en citant mon cahier des charges.",
     "<strong>Ma maquette annotée</strong> : le croquis choisi au propre, avec couleurs, polices et tailles (la checklist du chapitre 10 m'aide)."],
    ["Diapo « Mon cahier des charges »", "Diapo « Mes trois croquis » (photos)", "Diapo « Mon choix et mes raisons »", "Diapo « Ma maquette annotée »"],
    "<p>« Je choisis le croquis n° 2 parce que les trois gestes sont alignés à gauche (plus facile à lire pour mon public) et que le chiffre clé est en haut, très grand (hiérarchie). Il respecte mes 3 couleurs. »</p>",
    ["Mon cahier des charges liste <strong>3 couleurs</strong> et <strong>2 polices</strong>.", "Mes trois croquis sont <strong>vraiment différents</strong> (pas la même page recopiée).", "Chaque croquis est <strong>annoté</strong> (couleurs, polices, blocs).", "Mon choix donne <strong>au moins 2 raisons</strong> liées au cahier des charges.", "Chaque contrainte de mon cahier des charges se vérifie par <strong>oui ou non</strong>."],
    (10, 3, 4))

e3 = etape(3, "Réaliser", "4 h", "critère C",
    ["<strong>Mon plan de travail</strong> : les étapes dans l'ordre, et l'outil choisi (Canva en priorité, ou Word).",
     "<strong>Mes images préparées</strong> avec Paint.net (recadrées, détourées, au bon format).",
     "<strong>Mon infographie terminée</strong>, assemblée dans Canva ou Word, exportée en <strong>PDF</strong> et en <strong>PNG</strong>.",
     "<strong>Mon journal des changements</strong> : à chaque fois que je m'écarte de mon croquis, j'écris quoi et pourquoi."],
    ["Diapo « Mon plan de travail »", "Diapo « Ma réalisation » (captures d'écran à 2 ou 3 moments)", "Diapo « Mes changements justifiés »"],
    "<p>« J'ai remplacé la police du titre : elle était trop fine sur le fond bleu (contraste). J'ai gardé la même icône bleue pour les trois gestes (répétition). »</p>",
    ["Mon plan de travail est <strong>écrit avant</strong> de commencer.", "Mes images sont <strong>nettes</strong> et dans le bon format (PNG pour la transparence).", "Mes blocs sont <strong>alignés</strong> sur une grille.", "Il y a un <strong>titre</strong>, un <strong>chiffre clé</strong>, des <strong>pictogrammes de même style</strong> et une <strong>source</strong>.", "J'ai exporté en <strong>PDF</strong> et en <strong>PNG</strong>.", "J'ai noté au moins <strong>un changement</strong> avec sa raison."],
    (5, 6, 7))

e4 = etape(4, "Évaluer", "1 h 30", "critère D",
    ["<strong>Mes tests</strong> : je montre mon infographie pendant 5 secondes à <strong>2 ou 3 lecteurs de mon public</strong>, puis je leur pose 3 questions (de quoi ça parle ? que retiens-tu ? qu'as-tu ressenti ?).",
     "<strong>Mon évaluation</strong> : je compare mon infographie à mon cahier des charges, ligne par ligne.",
     "<strong>Mes améliorations</strong> : je propose au moins 2 changements que je ferais avec plus de temps."],
    ["Diapo « Mes tests » (réponses, sans noms)", "Diapo « Mon évaluation du cahier des charges »", "Diapo « Mes améliorations »"],
    "<p>« Deux lecteurs sur trois ont retenu le chiffre clé, mais personne n'a vu la source. Si j'avais plus de temps, je l'écrirais un peu plus gros et je changerais sa couleur. »</p>",
    ["J'ai testé avec <strong>au moins 2 vrais lecteurs</strong> de mon public.", "J'ai noté leurs réponses <strong>sans écrire leur nom</strong>.", "J'ai coché mon cahier des charges <strong>ligne par ligne</strong>.", "J'ai écrit <strong>2 améliorations</strong> précises."],
    (10,))

e5 = etape(5, "Rendre le portfolio", "30 min", "dépôt",
    ["<strong>Mon portfolio relu</strong> : orthographe, images nettes, une diapositive par aspect.",
     "<strong>Mon infographie finale</strong> (PDF et PNG) placée dans le portfolio.",
     "<strong>Le dépôt</strong> dans mon espace de rendu, avec un nom de fichier clair."],
    ["Diapo de titre (mon nom, mon défi)", "Diapo « Mon infographie finale »", "Diapo « Mes sources »"],
    "",
    ["Mon fichier s'appelle <strong>Nom_Prénom_Infographie</strong>.", "J'ai relu mon portfolio <strong>à voix haute</strong>.", "Mes <strong>sources</strong> sont listées.", "Mon portfolio est bien <strong>déposé</strong> (je vérifie qu'il s'ouvre).", "Je peux <strong>présenter</strong> mon infographie en 2 minutes."],
    (),
    extra='''    <div class="sommative"><h3>🎯 L'évaluation finale (1 h 30)</h3><p>À la fin du projet, tu présentes ton infographie et ton portfolio. Ton enseignant te donnera la date et la façon de rendre ton travail.</p></div>
''')
e5 = e5.replace('<p class="rappel">🔁 Besoin d\'un rappel ? .</p>', '<p class="rappel">🔁 Besoin d\'un rappel ? Relis ton cahier des charges et ta checklist de l\'étape 4.</p>')

portfolio = """
  <section id="portfolio" data-menu="Mon portfolio" class="bloc" aria-labelledby="t-port">
    <p class="etiquette"><i>🗂️</i> Mon portfolio</p>
    <h2 id="t-port">Un seul document pour tout garder</h2>
    <p>Ton <strong>portfolio</strong> est un document de présentation (Google Slides recommandé, PowerPoint accepté) avec <strong>une diapositive par aspect</strong>. Tu en remplis quelques-unes à la fin de chaque étape. Ton enseignant te donne le <strong>modèle à copier</strong> et l'endroit où le déposer.</p>
    <p>Ce site <strong>n'enregistre rien</strong> : les cases à cocher servent seulement à te guider. Ton vrai travail vit dans ton portfolio.</p>
  </section>"""

contenu = f'''
<main class="chapitre projet">
  <p class="lead"><strong>Ta mission :</strong> créer une <strong>infographie de sensibilisation</strong> sur un défi mondial, pour un public de tous âges, et provoquer une émotion : inquiétude, espoir ou envie d'agir.</p>

  <section id="intro" data-menu="Le défi" class="bloc" aria-labelledby="t-intro">
    <p class="etiquette"><i>🏁</i> Le défi</p>
    <h2 id="t-intro">Choisis ton défi mondial</h2>
    <ul class="defis">
      <li>💧 L'eau</li><li>♻️ Les déchets plastiques</li><li>🍎 Le gaspillage alimentaire</li>
      <li>🦋 La biodiversité</li><li>⚡ L'énergie</li><li>🤝 Le harcèlement</li>
    </ul>
    <p>Tu as <strong>10 heures</strong>, en 5 étapes. Le rail ci-dessous te montre où tu en es : coche les cases de chaque checklist pour le faire avancer.</p>
    <nav class="rail" aria-label="Les étapes du projet" id="rail"><ol>
      <li data-e="1"><a href="#e1">Rechercher<small>2 h · <span class="prog"></span></small></a></li>
      <li data-e="2"><a href="#e2">Concevoir<small>2 h · <span class="prog"></span></small></a></li>
      <li data-e="3"><a href="#e3">Réaliser<small>4 h · <span class="prog"></span></small></a></li>
      <li data-e="4"><a href="#e4">Évaluer<small>1 h 30 · <span class="prog"></span></small></a></li>
      <li data-e="5"><a href="#e5">Rendre<small>30 min · <span class="prog"></span></small></a></li>
    </ol></nav>
  </section>
{portfolio}
{e1}
{e2}
{e3}
{e4}
{e5}
</main>'''

script = """
<script>
/* Le rail avance avec les cases cochées (rien n'est enregistré) */
(function(){
  var rail = document.getElementById("rail");
  function maj(){
    document.querySelectorAll(".liste-ctrl").forEach(function(l){
      var c = l.querySelectorAll("input"), n = [].filter.call(c, function(x){ return x.checked; }).length;
      var li = rail.querySelector('li[data-e="' + l.dataset.etape + '"]');
      li.querySelector(".prog").textContent = n + "/" + c.length;
      li.classList.toggle("fini", n === c.length);
    });
  }
  document.addEventListener("change", function(e){ if(e.target.closest(".liste-ctrl")) maj(); });
  maj();
})();
</script>"""

html = f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Projet · Expression des émotions · Design PEI 1</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="../../../commun/base.css">
<link rel="stylesheet" href="../../../commun/themes/atelier-graphique.css">
<link rel="stylesheet" href="../../../commun/exercices.css">
<link rel="stylesheet" href="../../../commun/menus.css">
{integre}
<style>{style}</style>
</head>
<body>
<header class="board">
  <div class="board-in">
    <nav class="unite" data-partie="projet"></nav>
    <svg class="calage" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="11" fill="none" stroke="#F7F3EA" stroke-width="1.5"/><path d="M20 2v36M2 20h36" stroke="#F7F3EA" stroke-width="1.5"/></svg>
    <div>
      <p class="silk">Design PEI 1 · Expression des émotions · 10 h</p>
      <h1>Le projet : <span>mon infographie</span></h1>
    </div>
  </div>
</header>
<div class="avec-sections">
<nav class="sections"></nav>
{contenu}
</div>
<script src="unite.js"></script>
<script src="../../../commun/menus.js"></script>
{script}
</body>
</html>
'''
open("projet.html", "w", encoding="utf-8").write(html)
