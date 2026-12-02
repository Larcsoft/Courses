"""Génère projet.html du PEI 4 (modèle du PEI 2). Depuis fr/pei4/jeu-base-de-donnees : python3 ../../../outils/generation/pei4/projet.py
Mission et critères repris de la fiche consigne et de la présentation de l'enseignant ; projet communautaire = activité conceptuelle 4.2."""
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

CH = {1:"01-propagande.html",2:"02-tableaux-croises.html",3:"03-merise.html",4:"04-access.html",5:"05-recherche.html",6:"06-regles-du-jeu.html",
      7:"07-interfaces.html",8:"08-cahier-des-charges.html",9:"09-boucle-de-jeu.html",10:"10-base-en-ligne.html",11:"11-animaux-3d.html"}
NOM = {1:"Propagande",2:"Tableaux croisés",3:"Merise",4:"Access",5:"Recherche",6:"Règles du jeu",7:"Interfaces",8:"Cahier des charges",9:"Boucle de jeu",10:"Base en ligne",11:"Animaux en 3D"}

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
    ["<strong>Mon problème précis</strong> : je repars de mon projet 4.1 de l'activité conceptuelle (une difficulté pour comprendre le message du roman) et je dis pour qui, et pourquoi un quiz peut aider (A i).",
     "<strong>Mon plan de recherche</strong> : des questions classées par priorité, avec des sources primaires (petite enquête) et secondaires (A ii).",
     "<strong>L'analyse d'un quiz qui existe</strong> : public, mécaniques, interface, ce que je garde.",
     "<strong>Mes user stories</strong> : 4 besoins de mon public, avec leur critère d'acceptation.",
     "<strong>Mon énoncé de projet</strong> : quoi, pour qui, pourquoi, et ce que ma recherche a montré (A iii)."],
    ["Diapo « Mon problème et mon public »", "Diapo « Mon plan de recherche et mes résultats » (sans noms)", "Diapo « L'analyse d'un quiz existant »", "Diapo « Mes user stories »", "Diapo « Mon énoncé de projet »"],
    "<p>« Je vais créer un quiz sur téléphone pour les élèves de 4e du club lecture, qui ne voient pas que le roman parle de la révolution russe. 4 élèves sur 5 de mon enquête ne connaissent pas Staline. Chaque réponse affichera qui représente qui. »</p>",
    ["Mon problème dit <strong>quelle difficulté, pour qui</strong>, et il est justifié par un fait.", "Mes questions de recherche sont <strong>classées par priorité</strong>.", "J'ai au moins <strong>une source primaire</strong> et <strong>une secondaire</strong>.", "Mes user stories ont un <strong>critère d'acceptation vérifiable</strong>.", "Mon énoncé dit <strong>quoi, pour qui, pourquoi</strong>."],
    (5, 1))

e2 = etape(2, "Concevoir", "critère B",
    ["<strong>Mon cahier des charges</strong> : ma fonction principale et une contrainte vérifiable par catégorie (public, contenu, données, règles, interface, message, sécurité) (B i).",
     "<strong>Le plan de ma base</strong> : mon MCD et mes tables (Merise).",
     "<strong>Mes règles du jeu</strong>, testées avec un prototype papier.",
     "<strong>Trois idées différentes</strong> : croquis annotés, maquettes d'écrans (ordinateur et/ou téléphone) ou de plateau (B ii).",
     "<strong>Mon choix justifié</strong> par le cahier des charges, avec ses limites (B iii)."],
    ["Diapo « Mon cahier des charges »", "Diapo « Le plan de ma base » (MCD + tables)", "Diapo « Mes règles et le test du prototype papier »", "Diapo « Mes trois idées »", "Diapo « Mon choix justifié »"],
    "<p>« Je choisis l'idée A : elle respecte 4 contraintes sur 4. L'idée C (ordinateur + téléphones) plaisait plus aux testeurs, mais elle risque de dépasser le temps : je la garde comme amélioration. »</p>",
    ["Chaque contrainte se vérifie par <strong>oui ou non</strong>.", "Mon MCD a des <strong>cardinalités</strong> et mes tables ont leurs <strong>clés</strong>.", "Mes règles ont été <strong>testées sur papier</strong> par un autre groupe.", "Mes trois idées sont <strong>vraiment différentes</strong>.", "Mon choix cite <strong>mon cahier des charges</strong>."],
    (8, 3, 6, 7))

e3 = etape(3, "Réaliser", "critère C",
    ["<strong>Mon plan logique</strong> : l'algorithme ou l'organigramme de mon jeu et les étapes de réalisation dans l'ordre, avec le temps prévu (C ii).",
     "<strong>Ma base de données</strong> : construite dans Access (tables, relations, requête), avec au moins 12 questions vérifiées.",
     "<strong>Mon jeu</strong> : quiz Access, application Thunkable, programme Python ou jeu de plateau avec cartes imprimées depuis Access ; les questions viennent de ma base (C i).",
     "<strong>Ma pièce 3D</strong> (si mon jeu en a une) : un pion-personnage avec sa clé gravée, ou le moulin du hasard.",
     "<strong>Mon journal des modifications</strong> : chaque écart avec ma conception, et pourquoi (C iii)."],
    ["Diapo « Mon plan logique »", "Diapo « Ma base » (captures des tables, relations, SQL)", "Diapo « Mon jeu » (captures à 2 ou 3 moments)", "Diapo « Mes changements justifiés »"],
    "<p>« J'ai remplacé la saisie de la réponse par trois boutons : les testeurs écrivaient « brille babil » sans trait d'union et le quiz disait « Raté ». »</p>",
    ["Mon plan logique est <strong>écrit avant</strong> de programmer.", "Les questions viennent <strong>de ma base</strong>, pas du programme.", "Mon jeu <strong>fonctionne</strong> du début à la fin d'une partie.", "Aucune <strong>donnée personnelle</strong> : pseudos seulement ; images libres ou à moi.", "J'ai noté au moins <strong>deux changements</strong> avec leur raison."],
    (4, 9, 10, 11))

e4 = etape(4, "Évaluer", "critère D",
    ["<strong>Mes tests</strong> : je prépare des tests qui donnent des chiffres (temps de partie, taux de bonnes réponses, nombre de joueurs qui veulent rejouer), tirés de mes critères d'acceptation (D i).",
     "<strong>Mes résultats</strong> : je fais jouer au moins 3 élèves de mon public et je note les résultats, sans noms.",
     "<strong>Mon évaluation</strong> : je compare mon jeu à mon cahier des charges, ligne par ligne (D ii).",
     "<strong>Mes améliorations</strong> : au moins 2 changements précis, justifiés par mes tests (D iii)."],
    ["Diapo « Mes tests »", "Diapo « Mes résultats » (tableau ou graphique)", "Diapo « Mon évaluation du cahier des charges »", "Diapo « Mes améliorations »"],
    "<p>« Avant de jouer, 1 testeur sur 4 savait qui représente Napoléon ; après une partie, 4 sur 4. Mais 2 testeurs ont dépassé 5 minutes : je passerais à 8 questions. »</p>",
    ["Chaque test mesure <strong>une contrainte</strong> de mon cahier des charges.", "J'ai testé avec <strong>au moins 3 joueurs</strong> de mon public.", "J'ai vérifié mon cahier des charges <strong>ligne par ligne</strong>.", "Mes améliorations sont <strong>précises</strong> et <strong>justifiées</strong>."],
    (8, 5))

e5 = etape(5, "Présenter", "projet communautaire",
    ["<strong>Mon portfolio relu</strong> : orthographe, captures nettes, une diapositive par aspect.",
     "<strong>Ma proposition au club lecture</strong> : comment réutiliser mon quiz pour faire comprendre le message d'une œuvre togolaise ou africaine qui fait réfléchir sur la société.",
     "<strong>Le dépôt</strong> de mon portfolio, de ma base et de mon jeu, comme l'indique mon enseignant."],
    ["Diapo de titre (mon jeu, mon public)", "Diapo « Ma proposition au club lecture »", "Diapo « Mes sources »"],
    "<p>« Ma base garde la même structure : il suffit de remplacer la table Personnage et les questions pour faire un quiz sur une autre œuvre. »</p>",
    ["J'ai relu mon portfolio <strong>à voix haute</strong>.", "Mes <strong>sources</strong> sont listées.", "Ma proposition s'appuie sur <strong>ma base et mon quiz</strong>.", "Mon travail est bien <strong>déposé</strong> (je vérifie qu'il s'ouvre)."],
    ())

portfolio = """
  <section id="portfolio" data-menu="Mon portfolio" class="bloc" aria-labelledby="t-port">
    <p class="etiquette"><i>🗂️</i> Mon portfolio</p>
    <h2 id="t-port">Un seul document pour tout garder</h2>
    <p>Ton <strong>portfolio électronique</strong> est un document de présentation avec <strong>une diapositive par aspect</strong>. Tu en remplis quelques-unes à la fin de chaque étape. Ton enseignant te donne le <strong>modèle à copier</strong> et l'endroit où le déposer.</p>
    <p>Ce site <strong>n'enregistre rien</strong> : les cases à cocher servent seulement à te guider. Ton vrai travail vit dans ton portfolio.</p>
  </section>"""

contenu = f'''
<main class="chapitre projet">
  <p class="lead"><strong>Ta mission :</strong> tu travailles dans une entreprise qui conçoit des jeux de connaissance et de sensibilisation. Tu crées <strong>un cahier des charges et un quiz</strong> sur <em>La Ferme des animaux</em>, qui s'appuie sur ta propre base de données, en suivant le cycle de design de A à D.</p>

  <section id="intro" data-menu="Le défi" class="bloc" aria-labelledby="t-intro">
    <p class="etiquette"><i>🏁</i> Le défi</p>
    <h2 id="t-intro">Un jeu qui fait comprendre le roman</h2>
    <p><strong>Énoncé de recherche :</strong> Les réalisations artistiques nous font réfléchir sur nos sociétés.</p>
    <ul class="defis">
      <li>🗄️ Une base de données</li><li>🎮 Un quiz ou un jeu</li><li>🐖 Le message du roman</li>
    </ul>
    <p>Ton jeu peut être un <strong>jeu vidéo</strong> (Access, Thunkable ou Python) ou un <strong>jeu de plateau</strong> avec des cartes imprimées depuis ta base. Le rail ci-dessous te montre où tu en es : coche les cases de chaque checklist pour le faire avancer.</p>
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
<title>Projet · La Ferme des animaux · Design PEI 4</title>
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
    <span class="balise-deco" aria-hidden="true">▦</span>
    <div>
      <p class="silk">Design PEI 4 · La Ferme des animaux · critères A, B, C et D</p>
      <h1>Le projet : <span>mon quiz</span></h1>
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
