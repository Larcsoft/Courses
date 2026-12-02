"""Activité conceptuelle PEI 3 robots : python3 ac.py activite-conceptuelle.html (depuis fr/pei3/robots)."""
import sys

TETE = """<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Activité conceptuelle · Cinéma et héros · Design PEI 3</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="../../../commun/base.css">
<link rel="stylesheet" href="../../../commun/themes/atelier-graphique.css">
<link rel="stylesheet" href="../../../commun/menus.css">
<script>/* Dans une iframe : mode « intégré » (le menu de Google Sites remplace le nôtre), sauf si l'adresse contient ?complet (tout le site dans une seule iframe) */
(function(){var d=document.documentElement,c=/[?&]complet/.test(location.search);try{if(c)sessionStorage.setItem("complet","1");else c=sessionStorage.getItem("complet")==="1"}catch(e){}var f=true;try{f=self!==top}catch(e){}if(f&&!c)d.classList.add("integre")})();</script>
<style>
.avantapres{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px;margin:8px 0}
.avantapres div{background:#fff;border:1.5px solid var(--line);border-radius:var(--r);padding:12px 14px}
.avantapres b{display:block;color:#204394}
table.ac{width:100%;border-collapse:collapse;background:#fff;font-size:.95rem}
table.ac th,table.ac td{border:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}
table.ac thead th{background:#204394;color:#fff}
.tw{overflow-x:auto}
</style>
</head>
<body>
<header class="board">
  <div class="board-in">
    <nav class="unite" data-partie="activite"></nav>
    <svg class="calage" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="11" fill="none" stroke="#F7F3EA" stroke-width="1.5"/><path d="M20 2v36M2 20h36" stroke="#F7F3EA" stroke-width="1.5"/></svg>
    <div>
      <p class="silk">Design PEI 3 · Cinéma et héros · 1 h · fiche élève</p>
      <h1>Activité conceptuelle : <span>innover pour produire</span></h1>
    </div>
  </div>
</header>
<div class="avec-sections">
<nav class="sections"></nav>
<main class="fiche">
<p class="lead"><strong>Énoncé de recherche :</strong> Les innovations influencent les méthodes de production.</p>
"""

def p(t): return f'<div class="prose"><p>{t}</p></div>'
def checks(items): return '<ul class="checks">' + "".join(f"<li><span>{i}</span></li>" for i in items) + "</ul>"

def groupe(n, ico, titre, lire, parties, pour_aller):
    corps = "".join(f"<li><strong>{a}</strong><p>{b}</p></li>" for a, b in parties)
    return (f'<section id="g{n}" data-menu="G{n} · {titre}" data-niveau="2" class="bloc-ac groupe"><h2><i aria-hidden="true">{ico}</i>Groupe {n} — {titre}</h2>'
            + p(f"<strong>Source :</strong> source n°{n}, texte écrit pour l'activité (voir la bibliographie). {lire}")
            + f'<div class="callout"><div class="ct">Texte de la source</div><ol class="parties">{corps}</ol></div>'
            + p(f"<strong>Pour aller plus loin :</strong> {pour_aller}") + "</section>\n")

G = [
 (1, "🖨️", "L'impression 3D",
  "Lire les trois petites parties.",
  [("Avant", "Pour fabriquer une pièce en plastique, on fabriquait d'abord un moule en métal. Le moule coûte cher et prend des semaines : il n'est rentable que si l'on produit des milliers de pièces identiques. Une pièce unique se faisait à la main, lentement."),
   ("L'innovation", "En 1984, l'ingénieur américain Chuck Hull invente une machine qui fabrique un objet couche par couche à partir d'un fichier numérique : c'est le début de l'impression 3D. Aujourd'hui, une imprimante de classe dépose un fil de plastique fondu, couche après couche."),
   ("Après", "Un designer peut dessiner une pièce le matin et la tenir en main le soir : c'est le prototypage rapide. On fabrique des objets uniques et adaptés à une personne, comme des prothèses ou des cannes. Mais l'impression reste lente pour produire en grande série, les pièces sont moins solides qu'une pièce moulée, et une erreur de dessin se voit seulement à la fin de l'impression.")],
  "l'article « Impression 3D » sur Wikipédia."),
 (2, "💻", "La simulation",
  "Lire les trois petites parties.",
  [("Avant", "Pour savoir si une voiture protège ses passagers, on construisait un prototype et on le lançait contre un mur. Chaque essai détruisait une voiture entière. Pour améliorer un avion ou une voiture de course, on fabriquait des maquettes et on les testait dans une soufflerie."),
   ("L'innovation", "Les ordinateurs savent maintenant calculer le comportement d'un objet avant qu'il existe : c'est la simulation. Les constructeurs font des milliers d'essais de choc virtuels avant le premier essai réel. En Formule 1, le temps d'essai en soufflerie est même limité par le règlement : les équipes comptent beaucoup sur la simulation."),
   ("Après", "On essaie plus d'idées, plus vite et moins cher, sans rien casser. Mais une simulation n'est qu'un modèle : elle simplifie la réalité. Il faut toujours vérifier avec de vrais essais, et le modèle peut se tromper si on l'a mal réglé.")],
  "l'article « Simulation informatique » sur Wikipédia, et le simulateur du mBot2 de ce site."),
 (3, "🏭", "Les robots dans les usines",
  "Lire les trois petites parties.",
  [("Avant", "Dans une usine de voitures, des ouvriers faisaient à la main des tâches répétitives, lourdes ou dangereuses : souder, peindre, déplacer des pièces brûlantes."),
   ("L'innovation", "En 1961, le premier robot industriel, Unimate, entre dans une usine de General Motors aux États-Unis. C'est un bras programmable : il saisit des pièces de métal brûlantes et les dépose, toujours de la même façon."),
   ("Après", "Les robots travaillent jour et nuit, avec la même précision, et ils remplacent l'humain dans les tâches dangereuses. Mais ils coûtent cher, ils ne savent faire que ce pour quoi on les a programmés, et le travail des humains change : il faut des personnes pour les programmer, les régler et les réparer.")],
  "l'article « Unimate » sur Wikipédia."),
 (4, "🎬", "Les robots au cinéma",
  "Lire les trois petites parties.",
  [("Avant", "Pour filmer un vaisseau spatial, on bougeait la maquette ou la caméra à la main. Impossible de refaire exactement le même mouvement deux fois : on ne pouvait donc pas superposer plusieurs prises."),
   ("L'innovation", "Pour le film <em>La Guerre des étoiles</em> (1977), l'équipe de John Dykstra construit une caméra commandée par ordinateur, la Dykstraflex : elle répète exactement le même mouvement autant de fois qu'on veut. En 1993, pour <em>Jurassic Park</em>, le studio de Stan Winston construit un tyrannosaure animatronique grandeur nature, un robot animé, mélangé à des images de synthèse."),
   ("Après", "Les héros de cinéma combattent des créatures et volent dans des vaisseaux qui n'existent pas. Aujourd'hui, des bras robotisés portent les caméras sur les tournages et les publicités. Mais ces machines demandent des équipes spécialisées et beaucoup de réglages, et les effets numériques ont remplacé une partie des métiers de maquettistes.")],
  "les articles « Animatronique » et « Motion control » sur Wikipédia."),
]

corps = []
corps.append('<section id="induction" data-menu="Induction" class="bloc-ac"><h2><i aria-hidden="true">🔍</i>Partie 1 — induction</h2>'
 + p("<strong>Étape 1 — Ce que je vois (8 min) :</strong> Le 28 janvier 2025, devant des centaines de millions de téléspectateurs, le grand gala du Nouvel An chinois de la télévision CCTV a présenté seize robots humanoïdes qui dansaient une danse traditionnelle avec des danseurs humains, en faisant tourner des mouchoirs. Votre professeur vous montre un extrait. À deux, <strong>énumérer</strong> sur votre cahier tout ce qu'il a fallu pour préparer ce spectacle : qui a travaillé, avec quels outils, comment on a pu répéter sans casser les robots.")
 + p("<strong>Étape 2 — Le défi (4 min) :</strong> Il y a cinquante ans, pour mettre un « robot » dans un spectacle ou un film, on cachait un acteur dans un costume, ou on bougeait une maquette à la main. <strong>Indiquer</strong> sur votre cahier deux choses qui ont changé dans la manière de <em>fabriquer</em> un spectacle de robots.")
 + p("<strong>Étape 3 — Ce que je pense (3 min) :</strong> Lire l'énoncé de recherche : c'est ce que vous devrez retenir à la fin de l'activité. <strong>Identifier</strong> les deux mots qu'il relie.")
 + p("<strong>Énoncé de recherche :</strong> Les innovations influencent les méthodes de production.")
 + p("<strong>Énumérer</strong> seul sur votre cahier ce que vous savez (« Avant l'activité, je sais que… »), puis <strong>indiquer</strong> ce que vous pensez de l'énoncé (« Je pense que… »).")
 + "</section>\n")
corps.append('<section id="exploration" data-menu="Exploration" class="bloc-ac"><h2><i aria-hidden="true">🧭</i>Partie 2 — exploration (15 min)</h2>'
 + p("Chaque groupe lit une source différente et répond aux mêmes questions. Votre groupe devient expert de sa source :")
 + checks(["Groupe 1 — L'impression 3D", "Groupe 2 — La simulation", "Groupe 3 — Les robots dans les usines", "Groupe 4 — Les robots au cinéma"])
 + "</section>\n")
for g in G: corps.append(groupe(*g))
corps.append('<section id="questions" data-menu="Questions" class="bloc-ac"><h2><i aria-hidden="true">❓</i>Questions (les mêmes pour les 4 groupes)</h2>'
 + '<div class="qcard"><div class="qn">1</div><div><div class="qt"><strong>Identifier</strong> dans votre source l\'innovation et la méthode de production qu\'elle a changée.</div></div></div>'
 + '<div class="qcard"><div class="qn">2</div><div><div class="qt"><strong>Décrire</strong> ce qui a changé, avant et après : le temps, le coût, la précision, ou les personnes qui font le travail.</div></div></div>'
 + '<div class="qcard"><div class="qn">3</div><div><div class="qt"><strong>Expliquer</strong>, avec deux arguments tirés de votre source, si cette innovation n\'apporte que des avantages ou si elle a aussi des limites.</div></div></div>'
 + p("Écrire les réponses sur votre cahier : elles serviront à présenter votre source aux autres groupes.")
 + "</section>\n")
corps.append('<section id="tri-partage" data-menu="Tri et partage" class="bloc-ac"><h2><i aria-hidden="true">🗣️</i>Partie 3 — tri et partage (20 min)</h2>'
 + p("Chaque groupe envoie son expert présenter sa source à la classe. Pendant ce temps, chacun remplit le tableau de la classe sur son cahier.")
 + '<div class="tw"><table class="ac"><thead><tr><th>Groupe</th><th>Avant (ancienne méthode)</th><th>Innovation</th><th>Après (nouvelle méthode)</th><th>Une limite</th></tr></thead><tbody>'
 + "".join(f"<tr><td>G{n} · {t}</td><td></td><td></td><td></td><td></td></tr>" for n, _, t, *_ in G)
 + "</tbody></table></div>"
 + p("<strong>Conclure :</strong> sous le tableau, écrire une phrase qui commence par « Donc » et reprend l'énoncé de recherche avec un exemple.")
 + p("<strong>Analogie :</strong> <strong>identifier</strong> dans un autre domaine (la cuisine, la couture, la musique…) une innovation qui a changé la façon de produire, et <strong>expliquer</strong> la ressemblance.")
 + p("<strong>Comparer :</strong> relire ce que vous aviez écrit au début (« Avant l'activité, je sais que… », « Je pense que… »), puis <strong>expliquer</strong> ce qui a changé.")
 + "</section>\n")
corps.append('<section id="projets" data-menu="Projets" class="bloc-ac"><h2><i aria-hidden="true">🚀</i>Partie 4 — vers le projet</h2>'
 + p("<strong>Dans cette unité, tu vas vivre deux innovations toi-même.</strong>")
 + '<div class="avantapres"><div><b>Programmer</b>Par essais directement sur le robot, ou d\'abord dans un simulateur (groupe 2).</div><div><b>Fabriquer un instrument</b>À la main, ou en impression 3D (groupe 1).</div></div>'
 + p("<strong>Indiquer</strong> sur votre cahier la méthode que vous pensez la plus efficace pour chaque cas, et pourquoi. Vous vérifierez vos réponses à la fin du projet, avec vos propres mesures.")
 + p("<strong>Projet communautaire (proposition) :</strong> après le tournoi, présenter vos robots et le simulateur aux élèves du primaire lors d'un atelier « Mon premier robot ».")
 + "</section>\n")
corps.append('<section id="bibliographie" data-menu="Bibliographie" class="bloc-ac"><h2><i aria-hidden="true">📚</i>Bibliographie</h2><ul class="src">'
 + '<li><span><strong>[1] à [4]</strong> Textes écrits pour l\'activité à partir de faits connus et vérifiables : Chuck Hull et la stéréolithographie (1984) ; les essais de choc virtuels et les limites d\'essais en soufflerie de la Formule 1 ; le robot Unimate chez General Motors (1961) ; la caméra Dykstraflex de <em>La Guerre des étoiles</em> (1977) et le tyrannosaure de Stan Winston pour <em>Jurassic Park</em> (1993). Rédigés le 02/12/2026.</span></li>'
 + '<li><span><strong>Induction</strong> Gala du Nouvel An chinois de CCTV, 28 janvier 2025 : danse de robots humanoïdes avec des danseurs. Extrait choisi par le professeur.</span></li>'
 + '<li><span><strong>Pour aller plus loin</strong> Wikipédia : <a href="https://fr.wikipedia.org/wiki/Impression_3D" target="_blank" rel="noopener noreferrer">Impression 3D</a>, <a href="https://fr.wikipedia.org/wiki/Simulation_informatique" target="_blank" rel="noopener noreferrer">Simulation informatique</a>, <a href="https://fr.wikipedia.org/wiki/Unimate" target="_blank" rel="noopener noreferrer">Unimate</a>, <a href="https://fr.wikipedia.org/wiki/Animatronique" target="_blank" rel="noopener noreferrer">Animatronique</a>.</span></li>'
 + "</ul></section>\n")

PIED = """
<section class="bilan" aria-label="Et ensuite">
  <h2>✅ Et ensuite ?</h2>
  <p>Tu as vu comment une innovation change la manière de produire, avec ses avantages et ses limites. Dans le cours, tu vas apprendre à te servir de ces innovations : le simulateur, le robot, la conception d'un instrument.</p>
  <div class="suite"><span>La suite : <strong>le cours</strong></span><a class="hors-sites" href="cours.html">Ouvrir le cours →</a><span class="dans-sites">Clique sur « Cours » dans le menu du site</span></div>
</section>
</main>
</div>
<script src="unite.js"></script>
<script src="../../../commun/menus.js"></script>
</body>
</html>
"""
open(sys.argv[1], "w").write(TETE + "".join(corps) + PIED)
