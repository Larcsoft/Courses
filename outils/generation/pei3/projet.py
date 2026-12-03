"""Génère projet.html : la page « tout en un » du Projet (lancer depuis fr/pei3/robots)."""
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

CH = {2:"02-regles-a-la-loupe.html",3:"03-mission-macgyver.html",4:"04-simulateur.html",5:"05-vrai-robot.html",6:"06-telecommande-signal.html",
      7:"07-besoin-interacteurs.html",8:"08-exigences.html",9:"09-objet-utile.html"}
NOM = {2:"Les règles à la loupe",3:"Mission MacGyver",4:"Le simulateur",5:"Le vrai robot",6:"Télécommande et signal",7:"Besoin et interacteurs",8:"Le tableau des contraintes",9:"Un objet utile à un autre"}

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
    <p class="etiquette"><i>{["🔎","✏️","🛠️","🏟️","🧪"][n-1]}</i> Étape {n} · {duree} · {critere}</p>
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

e1 = etape(1, "Rechercher", "2 h 30", "critère A",
    ["<strong>Le défi</strong> : je regarde la vidéo du défi et l'annonce de l'agence de jeux, et je choisis avec mon écurie <strong>l'épreuve principale</strong> (fromage ou facteur). La danse et le BÔ robot sont des bonus, non notés.",
     "<strong>Le problème et sa nécessité</strong> : « Notre classe organise un tournoi de robots, et rien n'est prêt : notre mBot2 n'a ni programme, ni instrument, ni design. » J'explique pourquoi il faut le résoudre et pour qui.",
     "<strong>Ma mission, c'est quoi exactement ?</strong> Je lis les règlements à la loupe et j'écris mes questions triées, comme au cours 2 pour le rover. Socle obligatoire : les <strong>3 questions</strong> ci-dessous. J'ajoute <strong>au moins 2 options</strong>. Pour chaque question : où chercher et dans quel ordre.",
     "<strong>Mes réponses</strong> : les règles de l'épreuve, les possibilités et limites du mBot2 (ma fiche MacGyver du cours 3), les attentes du public.",
     "<strong>Mon énoncé de projet</strong> : 2 ou 3 phrases : ce que nous allons programmer et fabriquer, pour quelle épreuve, pour qui."],
    ["Diapo « Le défi et mon épreuve »", "Diapo « Le problème et sa nécessité »", "Diapo « Mes questions triées »", "Diapo « Ce que j'ai trouvé » (règles, robot, public, sources)", "Diapo « Mon énoncé de projet »"],
    "<p>« Notre écurie va programmer le mBot2 pour l'épreuve du facteur et lui fabriquer une pince qui guide les colis, pour la classe et le jury du tournoi. Nous testerons d'abord dans le simulateur, puis sur le robot. »</p>",
    ["J'ai écrit le <strong>problème</strong> et pourquoi il faut le résoudre.", "Mon plan contient les <strong>3 questions du socle</strong> et <strong>au moins 2 options</strong>.", "Pour chaque question, j'ai noté <strong>où chercher</strong>.", "J'ai noté mes <strong>sources</strong> (règlement, simulateur, robot, site, personne).", "Mon énoncé dit : <strong>quoi, pour quelle épreuve, pour qui</strong>."],
    (2, 3),
    extra='''    <div class="produire"><h3>📋 Les questions de base</h3>
      <p><strong>Socle obligatoire</strong></p>
      <ol>
        <li>Quelles sont les règles et les épreuves du jeu (terrain, temps, points) ?</li>
        <li>Que sait faire le mBot2, et quelles sont ses limites (capteurs, moteurs, batterie) ?</li>
        <li>Qu'attend le public (agence de jeux, classe et jury, jeunes joueurs) ?</li>
      </ol>
      <p><strong>Options (en choisir au moins 2)</strong></p>
      <ul>
        <li>Quelles stratégies de programmation existent pour l'épreuve choisie ?</li>
        <li>Quels instruments ont déjà été inventés pour des robots semblables (pinces, pousseurs, décors) ?</li>
        <li>Quels matériaux et quelles contraintes pour imprimer un instrument en 3D (taille, temps d'impression, solidité) ?</li>
        <li>Comment fixer un instrument sans gêner les capteurs ni déséquilibrer le robot ?</li>
        <li>Comment dépenser le moins d'énergie possible sur un parcours ? (option énergie : P = U × I)</li>
        <li>Comment rendre le robot beau et reconnaissable (bonus BÔ robot) ?</li>
      </ul>
    </div>
''')

e2 = etape(2, "Concevoir", "4 h", "critère B",
    ["<strong>Mon cahier des charges, au minimum</strong> (cours 7 et 8) : une phrase de besoin ; un diagramme des interacteurs avec <strong>au plus 4 éléments</strong> ; un tableau de <strong>4 lignes</strong> (la fonction principale et 3 contraintes, avec critère et niveau). C'est ce tableau que je testerai au défi intraclasse.",
     "<strong>Au moins 2 idées</strong> : une <strong>stratégie testée dans le simulateur</strong> (programme enregistré) et un <strong>instrument en croquis annoté</strong> (méthode du cours 7 : adaptabilité, principe de fonction, harmonie).",
     "<strong>Mon choix justifié</strong> avec le tableau des contraintes.",
     "<strong>Le dessin coté de l'instrument</strong> : vues orthogonales 2D ou perspective cotée, dans FreeCAD (mise en plan) ou à la main."],
    ["Diapo « Mon cahier des charges » (besoin, interacteurs, tableau)", "Diapo « Mes idées » (capture du programme, croquis)", "Diapo « Mon choix et mes raisons »", "Diapo « Le dessin coté de mon instrument »"],
    "<p>« Nous gardons la stratégie du mur à droite : dans le simulateur, elle sort du labyrinthe en 74 s sur 3 essais, sous notre niveau de 90 s. Notre pare-chocs laisse le capteur à ultrasons libre (contrainte F0). »</p>",
    ["Mon tableau a <strong>4 lignes</strong> avec des <strong>niveaux vérifiables</strong>.", "Mon programme est <strong>enregistré</strong> (.json) et testé dans le simulateur.", "Mon croquis montre comment l'instrument <strong>se fixe</strong> sans gêner les capteurs.", "Mon choix donne <strong>au moins 2 raisons</strong> liées au tableau.", "Mon dessin est <strong>coté en mm</strong>."],
    (7, 8, 9, 4),
    extra='''    <div class="exemple-p"><h3>➕ Options très utiles (facultatives)</h3><ul>
      <li>Ajouter la flexibilité (F0 à F3) dans le tableau.</li>
      <li>Chiffrer une contrainte de temps ou d'énergie avec le simulateur.</li>
      <li>Ajouter une contrainte de taille et de poids pour l'instrument imprimé.</li>
      <li>Un tableau de comparaison des idées, une maquette en carton.</li>
    </ul></div>
''')

e3 = etape(3, "Réaliser", "4 h 30", "critère C",
    ["<strong>Mon plan de réalisation, au minimum</strong> : la liste des tâches du fascicule, dans l'ordre, avec <strong>la ou les personnes</strong> qui font chacune (programme, instrument, tests, design, planning).",
     "<strong>L'instrument imprimé en 3D</strong> (2 h d'impression au plus, sinon une version à la main) et <strong>un accessoire fait à la main</strong>, avec de l'aide.",
     "<strong>La mise au point sur le vrai robot</strong> du programme écrit en B, pendant les rotations des écuries, avec un <strong>journal d'essais</strong> (cours 3).",
     "<strong>Mes changements justifiés</strong> : ce qui a changé depuis le B, et pourquoi."],
    ["Diapo « Notre plan de réalisation » (tâches et noms)", "Diapo « Notre instrument » (photos : imprimé et fait main)", "Diapo « Mon journal d'essais »", "Diapo « Mes changements justifiés »"],
    "<p>« Sur la vraie table, le robot tournait de 80° : j'ai réglé l'angle à 98° (3 essais sur 3). La pince imprimée touchait le sol : j'ai réduit sa hauteur de 3 mm. »</p>",
    ["Chaque tâche du plan a <strong>un responsable</strong>.", "L'impression dure <strong>2 h au plus</strong>.", "J'ai changé <strong>une seule valeur à la fois</strong> pendant les essais.", "J'ai noté au moins <strong>2 changements</strong> avec leur raison.", "Le robot équipé est <strong>prêt pour le défi</strong> (batterie chargée, programme téléversé)."],
    (5, 6, 9))

e4 = etape(4, "Le tournoi de classe", "2 h", "fin du C, données du D",
    ["<strong>Les passages</strong> : chaque écurie passe sur l'épreuve choisie, plusieurs fois, dans les mêmes conditions.",
     "<strong>Les mesures</strong> : pour chaque ligne de mon tableau des contraintes, je relève le résultat (temps, colis livrés, chocs…).",
     "<strong>Le public</strong> : je note ce que disent la classe et le jury (sans noms)."],
    ["Diapo « Mes résultats au défi » (tableau de mesures)", "Diapo « Ce qu'a dit le public »"],
    "<p>« Passage 1 : 3 colis sur 4 en 2 min 10. Passage 2 : 4 colis sur 4 en 1 min 55. Le jury a aimé notre pince, mais elle a lâché un colis dans un virage. »</p>",
    ["J'ai fait <strong>au moins 2 passages</strong>.", "J'ai une <strong>mesure pour chaque ligne</strong> de mon tableau.", "J'ai noté <strong>l'avis du public</strong>.", "En cas de panne ou d'absence : j'ai fait mes tests <strong>dans le simulateur</strong> ou à une autre séance."],
    (6,))

e5 = etape(5, "Évaluer", "1 h", "critère D",
    ["<strong>Ma méthode de test</strong> : ce que j'ai mesuré, comment, combien de fois.",
     "<strong>Le retour au tableau des contraintes</strong> : pour chaque ligne, le résultat mesuré et « respecté, en partie ou non ».",
     "<strong>Mes améliorations</strong> : au moins 2, précises et justifiées, pour le tournoi.",
     "<strong>La comparaison des méthodes de production</strong> : simulateur ou robot, à la main ou en impression 3D. Ai-je validé l'énoncé de recherche ?"],
    ["Diapo « Ma méthode de test »", "Diapo « Mon tableau des contraintes vérifié »", "Diapo « Mes améliorations »", "Diapo « Deux méthodes de production comparées »"],
    "<p>« Le simulateur nous a fait gagner du temps : 15 essais en 20 minutes, contre 4 sur le vrai robot. Mais seul le vrai robot a montré le glissement des roues. L'innovation a changé notre façon de produire. »</p>",
    ["Chaque ligne du tableau a un <strong>résultat mesuré</strong>.", "Mes améliorations parlent de la <strong>solution</strong>, pas de ce que j'aurais dû faire.", "Ma comparaison donne <strong>2 exemples avec des mesures</strong>.", "Mon portfolio est <strong>relu et déposé</strong>."],
    (8, 5),
    extra='''    <div class="sommative"><h3>🎯 L'évaluation sommative (1 h, sur papier)</h3><p>À la fin du projet, une évaluation sur table, sans ordinateur, sur les critères A et D. Garde ton portfolio et tes mesures : elles t'aideront à la préparer.</p></div>
''')

portfolio = """
  <section id="portfolio" data-menu="Mon portfolio" class="bloc" aria-labelledby="t-port">
    <p class="etiquette"><i>🗂️</i> Mon portfolio</p>
    <h2 id="t-port">Un seul document pour tout garder</h2>
    <p>Chacun tient <strong>son propre portfolio</strong>, même si l'écurie travaille ensemble. C'est un document de présentation (Google Slides recommandé, PowerPoint accepté) avec <strong>une diapositive par aspect</strong>. Tu en remplis quelques-unes à la fin de chaque étape. Ton enseignant te donne le <strong>modèle à copier</strong> et l'endroit où le déposer.</p>
    <p>Ce site <strong>n'enregistre rien</strong> : les cases à cocher servent seulement à te guider. Ton vrai travail vit dans ton portfolio.</p>
  </section>"""

contenu = f'''
<main class="chapitre projet">
  <p class="lead"><strong>Ta mission :</strong> notre classe organise un tournoi de robots, et rien n'est prêt. Avec ton écurie de 4 ou 5, tu <strong>programmes</strong> un mBot2 et tu l'<strong>équipes d'un instrument</strong> pour réussir une épreuve, en respectant ses règles.</p>

  <section id="intro" data-menu="Le défi" class="bloc" aria-labelledby="t-intro">
    <p class="etiquette"><i>🏁</i> Le défi</p>
    <h2 id="t-intro">Une agence de jeux cherche les meilleurs robots</h2>
    <ul class="defis">
      <li>🧀 Chercheur de fromage</li><li>📦 Facteur</li><li>💃 Danse (bonus)</li><li>✨ BÔ robot (bonus)</li>
    </ul>
    <p>Dans le cours, tu as préparé le rover de la base martienne. Voici maintenant le <strong>vrai défi</strong> : tu refais seul la même démarche. Lis les 4 règlements à la loupe, comme pour le rover. Les terrains du défi sont dans le <a href="simulateur.html?defi" target="_blank" rel="noopener">simulateur, version défi</a>. L'impression 3D se fait en dehors des cours.</p>
    <p>Tu as <strong>14 h</strong>, en 5 étapes. Le tournoi a lieu plus tard : cette unité est ta préparation. Le rail ci-dessous te montre où tu en es : coche les cases de chaque checklist pour le faire avancer.</p>
    <nav class="rail" aria-label="Les étapes du projet" id="rail"><ol>
      <li data-e="1"><a href="#e1">Rechercher<small>2 h 30 · <span class="prog"></span></small></a></li>
      <li data-e="2"><a href="#e2">Concevoir<small>4 h · <span class="prog"></span></small></a></li>
      <li data-e="3"><a href="#e3">Réaliser<small>4 h 30 · <span class="prog"></span></small></a></li>
      <li data-e="4"><a href="#e4">Tournoi de classe<small>2 h · <span class="prog"></span></small></a></li>
      <li data-e="5"><a href="#e5">Évaluer<small>1 h · <span class="prog"></span></small></a></li>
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
<title>Projet · Cinéma et héros · Design PEI 3</title>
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
      <p class="silk">Design PEI 3 · Cinéma et héros · 14 h</p>
      <h1>Le projet : <span>prêts pour l'arène</span></h1>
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
