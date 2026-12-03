"""Génère projet.html du PEI 2 (même modèle que le PEI 1, outils/generation/projet.py). Depuis fr/pei2/sites-web : python3 ../../../outils/generation/pei2/projet.py
Mission, critères et projet communautaire repris de la présentation et de l'activité conceptuelle de l'enseignant."""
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

CH = {1:"01-site-web.html",2:"02-html.html",3:"03-css.html",4:"04-boites.html",5:"05-composants.html",6:"06-plusieurs-pages.html",
      7:"07-vivre-ensemble.html",8:"08-boitier.html",9:"09-tinkercad.html",10:"10-recherche.html",11:"11-cahier-des-charges.html"}
NOM = {1:"Un site web",2:"HTML",3:"CSS",4:"Boîtes",5:"Composants",6:"Plusieurs pages",7:"Vivre ensemble",8:"Boîtier",9:"Tinkercad",10:"Recherche",11:"Cahier des charges"}

def rappel(*nums):
    liens = ", ".join(f'<a class="hors-sites" href="{CH[n]}">chapitre {n}</a><span class="dans-sites">chapitre {n} · {NOM[n]}</span>' for n in nums)
    return f'<p class="rappel">🔁 Besoin d\'un rappel ? {liens}.</p>'

def cases(*items):
    return "\n".join(f'      <label><input type="checkbox"> <span>{i}</span></label>' for i in items)

def etape(n, titre, critere, produire, diapos, exemple, check, rappels, extra=""):
    p = "\n".join(f"        <li>{x}</li>" for x in produire)
    d = "\n".join(f"        <li>{x}</li>" for x in diapos)
    ex = f'    <div class="exemple-p"><h3>💡 Exemple</h3>{exemple}</div>\n' if exemple else ""
    rp = rappel(*rappels) if rappels else ""
    return f'''
  <section id="e{n}" data-menu="{n} · {titre}" class="bloc etape" data-etape="{n}" aria-labelledby="t-e{n}">
    <p class="etiquette"><i>{["🔎","✏️","🛠️","🧪","📣"][n-1]}</i> Étape {n} · {critere}</p>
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
    {rp}
  </section>'''

e1 = etape(1, "Rechercher", "critère A",
    ["<strong>Mon problème précis</strong> : je repars de mon projet 4.1 de l'activité conceptuelle (une situation où un élève est blessé ou mis à l'écart en ligne) et je vérifie : quoi, qui, où, et un site peut-il aider ?",
     "<strong>Mon plan de recherche</strong> : une question par page de mon site, avec où chercher, et au moins <strong>2 sources fiables</strong>.",
     "<strong>Ma petite enquête</strong> : 3 questions posées à quelques élèves du collège.",
     "<strong>L'analyse d'un site ou d'une application qui existe</strong> : comment protège-t-il ses utilisateurs ?",
     "<strong>Mon énoncé de projet</strong> : 2 ou 3 phrases qui disent ce que je vais créer, pour qui, et pourquoi."],
    ["Diapo « Mon problème et ma communauté »", "Diapo « Ma recherche » (faits, réponses de l'enquête, sources)", "Diapo « Mon analyse d'un site existant »", "Diapo « Mon énoncé de projet »"],
    "<p>« Je vais créer un site de 4 pages pour les élèves dessinateurs du collège. Ils pourront partager leurs dessins, et le site leur dira clairement les règles et quoi faire en cas de moquerie. Je le fabriquerai avec les composants, puis dans VS Code. »</p>",
    ["Mon problème dit <strong>quoi, qui et où</strong>.", "J'ai une question pour <strong>chaque page</strong> de mon site.", "J'ai noté <strong>2 sources fiables</strong> et les réponses de mon enquête, <strong>sans noms</strong>.", "J'ai analysé <strong>un site existant</strong>.", "Mon énoncé dit : <strong>quoi, pour qui, pourquoi, avec quels outils</strong>."],
    (10, 7))

e2 = etape(2, "Concevoir", "critère B",
    ["<strong>Mon cahier des charges</strong> : ma fonction principale en une phrase, et une contrainte vérifiable par catégorie (public, contenu, sécurité et respect, navigation, forme graphique, technique, test).",
     "<strong>Le plan de mon site</strong> : les pages, leurs noms de fichiers et les liens du menu.",
     "<strong>Trois croquis différents</strong> de ma page d'accueil, dessinés à la main.",
     "<strong>Mon choix justifié</strong> : je garde un croquis et j'explique pourquoi, en citant mon cahier des charges.",
     "<strong>Ma maquette annotée</strong> : une boîte par composant, avec son nom, sa couleur et son contenu."],
    ["Diapo « Mon cahier des charges »", "Diapo « Le plan de mon site »", "Diapo « Mes trois croquis » (photos)", "Diapo « Mon choix et ma maquette »"],
    "<p>« Je choisis le croquis n° 3 parce que l'encadré « Besoin d'aide ? » est visible sans faire défiler (contrainte de test) et que le menu est en haut de chaque page (navigation). »</p>",
    ["Ma fonction principale suit le modèle <strong>« Mon site doit permettre à … de … en se sentant respectée et en sécurité »</strong>.", "Chaque contrainte se vérifie par <strong>oui ou non</strong>.", "Mes trois croquis sont <strong>vraiment différents</strong>.", "Mon choix donne <strong>au moins 2 raisons</strong> tirées du cahier des charges.", "Ma maquette nomme <strong>chaque composant</strong>."],
    (11, 6, 5))

e3 = etape(3, "Réaliser", "critère C",
    ["<strong>Mon plan de travail</strong> : les étapes dans l'ordre, page par page.",
     "<strong>Mes pages</strong> : assemblées dans l'<a href=\"editeur.html\">éditeur</a> avec les composants, puis enregistrées dans mon dossier <code>mon-site</code> et terminées dans VS Code.",
     "<strong>Mon site terminé</strong> : 4 pages reliées par le même menu, avec mes règles, l'encadré d'aide et mes messages bienveillants.",
     "<strong>Mon journal des modifications</strong> : à chaque fois que je m'écarte de ma maquette, j'écris quoi et pourquoi."],
    ["Diapo « Mon plan de travail »", "Diapo « Ma réalisation » (captures d'écran à 2 ou 3 moments)", "Diapo « Mes modifications justifiées »"],
    "<p>« J'ai déplacé l'encadré d'aide tout en haut de la page « Nos règles » : en bas, on ne le voyait pas sur un téléphone. »</p>",
    ["Mon plan de travail est <strong>écrit avant</strong> de commencer.", "Mes fichiers sont nommés <strong>sans espace ni accent</strong>, dans un seul dossier.", "Le <strong>même menu</strong> est sur chaque page et <strong>tous les liens marchent</strong>.", "Aucune <strong>donnée personnelle</strong>, et chaque image est à moi ou libre, avec son auteur.", "J'ai noté au moins <strong>un changement</strong> avec sa raison."],
    (2, 3, 4, 5, 6, 7),
    extra='''    <p class="rappel">📮 La boîte à messages bienveillants de la classe (chapitres 8 et 9) alimente ta page « Messages ».</p>
''')

e4 = etape(4, "Évaluer", "critère D",
    ["<strong>Mes tests</strong> : je fais utiliser mon site à <strong>2 ou 3 élèves</strong> de ma communauté (trouver l'aide, passer d'une page à l'autre, lire les règles) et je note ce qui se passe.",
     "<strong>Mon évaluation</strong> : je compare mon site à mon cahier des charges, ligne par ligne.",
     "<strong>L'impact</strong> : mon site aide-t-il à rapprocher les membres et à les protéger du harcèlement ? Je réponds avec les résultats de mes tests.",
     "<strong>Mes améliorations</strong> : je propose au moins 2 changements que je ferais avec plus de temps."],
    ["Diapo « Mes tests » (résultats, sans noms)", "Diapo « Mon évaluation du cahier des charges »", "Diapo « L'impact de mon site »", "Diapo « Mes améliorations »"],
    "<p>« Trois élèves sur trois ont trouvé l'encadré d'aide en moins de 10 secondes, mais deux n'ont pas compris le lien « Messages ». J'écrirais « Mur des messages gentils » à la place. »</p>",
    ["J'ai testé avec <strong>au moins 2 vrais utilisateurs</strong>.", "J'ai noté leurs résultats <strong>sans écrire leur nom</strong>.", "J'ai vérifié mon cahier des charges <strong>ligne par ligne</strong>.", "J'ai écrit <strong>2 améliorations</strong> précises."],
    (11,))

e5 = etape(5, "Présenter", "projet communautaire",
    ["<strong>Mon portfolio relu</strong> : orthographe, captures nettes, une diapositive par aspect.",
     "<strong>Ma proposition au conseil des élèves</strong> : comment faire des groupes de classe en ligne un lieu qui rapproche tous les élèves, en m'appuyant sur mon site.",
     "<strong>Le dépôt</strong> de mon portfolio et de mon dossier <code>mon-site</code>, comme l'indique mon enseignant."],
    ["Diapo de titre (mon site, ma communauté)", "Diapo « Ma proposition au conseil des élèves »", "Diapo « Mes sources »"],
    "",
    ["J'ai relu mon portfolio <strong>à voix haute</strong>.", "Mes <strong>sources</strong> sont listées.", "Ma proposition s'appuie sur <strong>mon site</strong>.", "Mon travail est bien <strong>déposé</strong> (je vérifie qu'il s'ouvre).", "Je peux <strong>présenter</strong> mon site en 2 minutes."],
    (),
    extra='''    <div class="sommative"><h3>🎯 Temps fort</h3><p>Présentation au ministère de l'Économie numérique. Ton enseignant te donnera la date et la façon de présenter ton travail.</p></div>
''')

portfolio = """
  <section id="portfolio" data-menu="Mon portfolio" class="bloc" aria-labelledby="t-port">
    <p class="etiquette"><i>🗂️</i> Mon portfolio</p>
    <h2 id="t-port">Un seul document pour tout garder</h2>
    <p>Ton <strong>portfolio</strong> est un document de présentation avec <strong>une diapositive par aspect</strong>. Tu en remplis quelques-unes à la fin de chaque étape. Ton enseignant te donne le <strong>modèle à copier</strong> et l'endroit où le déposer.</p>
    <p>Ce site <strong>n'enregistre rien</strong> : les cases à cocher servent seulement à te guider. Ton vrai travail vit dans ton portfolio.</p>
  </section>"""

contenu = f'''
<main class="chapitre projet">
  <p class="lead"><strong>Ta mission :</strong> créer un <strong>site internet qui protège les utilisateurs du harcèlement</strong>, pour une communauté en ligne, en suivant le cycle de design de A à D.</p>

  <section id="intro" data-menu="Le défi" class="bloc" aria-labelledby="t-intro">
    <p class="etiquette"><i>🏁</i> Le défi</p>
    <h2 id="t-intro">Un site où chacun se sent respecté et en sécurité</h2>
    <p><strong>Énoncé de recherche :</strong> Internet permet de renforcer les liens communautaires.</p>
    <ul class="defis">
      <li>🏠 Accueil</li><li>🎨 Ma passion</li><li>🤝 Nos règles</li><li>💛 Messages</li>
    </ul>
    <p>Ton site a ces <strong>4 pages</strong>, chacune dans son fichier. Le rail ci-dessous te montre où tu en es : coche les cases de chaque checklist pour le faire avancer.</p>
    <nav class="rail" aria-label="Les étapes du projet" id="rail"><ol>
      <li data-e="1"><a href="#e1">Rechercher<small>A · <span class="prog"></span></small></a></li>
      <li data-e="2"><a href="#e2">Concevoir<small>B · <span class="prog"></span></small></a></li>
      <li data-e="3"><a href="#e3">Réaliser<small>C · <span class="prog"></span></small></a></li>
      <li data-e="4"><a href="#e4">Évaluer<small>D · <span class="prog"></span></small></a></li>
      <li data-e="5"><a href="#e5">Présenter<small><span class="prog"></span></small></a></li>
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
<title>Projet · Interactions · Design PEI 2</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="../../../commun/base.css">
<link rel="stylesheet" href="../../../commun/themes/atelier-graphique.css">
<link rel="stylesheet" href="../../../commun/exercices.css">
<link rel="stylesheet" href="../../../commun/menus.css">
<link rel="stylesheet" href="../../../commun/themes/atelier-web.css">
{integre}
<style>{style}</style>
</head>
<body>
<header class="board">
  <div class="board-in">
    <nav class="unite" data-partie="projet"></nav>
    <span class="balise-deco" aria-hidden="true">&lt;/&gt;</span>
    <div>
      <p class="silk">Design PEI 2 · Interactions · critères A, B, C et D</p>
      <h1>Le projet : <span>mon site</span></h1>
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
