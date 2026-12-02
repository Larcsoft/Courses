"""Présentation de l'unité (index.html) et activité conceptuelle (activite-conceptuelle.html), PEI 2 · Communautés virtuelles.
Contenu repris des fiches de l'enseignant (Creation\\U3\\PEI-2 - Communautés virtuelles : présentation et fiche élève).
Jamais la fiche enseignant ni la correction : le dépôt est public.  Depuis fr/pei2/sites-web : python3 ../../../outils/generation/pei2/presentation.py"""
import os, sys, html
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import ecrire

UNITE = "Communautés virtuelles"
ENONCE = "Internet permet de renforcer les liens communautaires."

def tete(titre, style=""):
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titre} · {UNITE} · Design PEI 2</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="../../../commun/base.css">
<link rel="stylesheet" href="../../../commun/themes/atelier-graphique.css">
<link rel="stylesheet" href="../../../commun/menus.css">
<script>/* Dans une iframe : mode « intégré » (le menu de Google Sites remplace le nôtre), sauf si l'adresse contient ?complet (tout le site dans une seule iframe) */
(function(){{var d=document.documentElement,c=/[?&]complet/.test(location.search);try{{if(c)sessionStorage.setItem("complet","1");else c=sessionStorage.getItem("complet")==="1"}}catch(e){{}}var f=true;try{{f=self!==top}}catch(e){{}}if(f&&!c)d.classList.add("integre")}})();</script>
{style}
</head>
<body>'''

def bandeau(partie, silk, h1):
    return f'''<header class="board">
  <div class="board-in">
    <nav class="unite" data-partie="{partie}"></nav>
    <span class="balise-deco" aria-hidden="true" style="position:absolute;right:16px;top:14px;font-family:var(--f-mono);font-size:2rem;color:rgba(255,255,255,.35)">&lt;/&gt;</span>
    <div>
      <p class="silk">{silk}</p>
      <h1>{h1}</h1>
    </div>
  </div>
</header>'''

STYLE_PRES = r'''<style>
/* PEI 2 : 5 étapes dans le parcours */
.etapes-u{grid-template-columns:repeat(5,minmax(0,1fr))!important}
@media (max-width:900px){.etapes-u{grid-template-columns:1fr 1fr!important}}
@media (max-width:480px){.etapes-u{grid-template-columns:1fr!important}}
/* Présentation de l'unité : tableau de bord en tuiles */
.pres{max-width:1120px;margin:0 auto;padding:28px 16px 56px;display:grid;gap:18px;grid-template-columns:repeat(6,minmax(0,1fr))}
.tuile{background:var(--surface);border:1.5px solid var(--line);border-radius:var(--r);padding:18px;display:grid;gap:12px;align-content:start}
.tuile h2{font-size:1.25rem;display:flex;align-items:center;gap:10px}
.tuile h2 i{font-style:normal;width:2rem;height:2rem;border-radius:50%;display:grid;place-items:center;background:var(--accent-soft);font-size:1rem}
.t-enonce{grid-column:span 4;background:var(--pcb);color:var(--pcb-ink);border:0;padding:24px}
.t-enonce .k{font-family:var(--f-mono);font-size:.74rem;letter-spacing:.14em;text-transform:uppercase;color:var(--silk)}
.t-enonce blockquote{margin:0;font-family:var(--f-display);font-size:clamp(1.3rem,2.6vw,1.8rem);font-weight:700;line-height:1.25}
.t-enonce blockquote::before{content:"« ";color:var(--jaune)}.t-enonce blockquote::after{content:" »";color:var(--jaune)}
.concepts{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.concepts div{background:rgba(255,255,255,.1);border-radius:10px;padding:10px 12px}
.concepts div.large{grid-column:1/-1}
.concepts b{display:block;font-size:1.1rem}
.concepts span{font-family:var(--f-mono);font-size:.7rem;letter-spacing:.12em;text-transform:uppercase;color:var(--silk)}
.t-tache{grid-column:span 2;background:var(--accent);color:#fff;border:0}
.t-tache h2 i{background:rgba(255,255,255,.25)}
.t-tache p{font-size:1.1rem}
/* parcours de l'unité */
.t-parcours{grid-column:1/-1}
.etapes-u{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;counter-reset:e}
.etapes-u li{counter-increment:e}
.etapes-u a,.etapes-u .bientot{height:100%;display:grid;gap:6px;align-content:start;padding:14px;border-radius:var(--r);border:1.5px solid var(--line);background:var(--paper);color:inherit;text-decoration:none;position:relative}
.etapes-u a:hover{border-color:var(--accent)}
.etapes-u b{font-family:var(--f-display);font-size:1.15rem}
.etapes-u b::before{content:counter(e) ". ";color:var(--accent-ink)}
.etapes-u .duree{font-family:var(--f-mono);font-size:.78rem;color:var(--muted)}
.etapes-u .go{font-weight:700;color:var(--accent-ink)}
.etapes-u .bientot{opacity:.6;border-style:dashed}
.t-questions{grid-column:span 3}
.t-questions ol{margin:0;padding:0;list-style:none;display:grid;gap:12px;counter-reset:q}
.t-questions li{counter-increment:q;display:grid;grid-template-columns:2rem 1fr;gap:10px}
.t-questions li::before{content:counter(q);width:1.8rem;height:1.8rem;border-radius:50%;display:grid;place-items:center;background:var(--pcb);color:#fff;font-weight:700}
.t-cycle{grid-column:span 3}
.cycle{list-style:none;margin:0;padding:0;display:grid;gap:10px}
.cycle li{display:grid;grid-template-columns:2.2rem 1fr;gap:10px;align-items:start}
.cycle li > span{width:2.2rem;height:2.2rem;border-radius:50%;display:grid;place-items:center;background:var(--pcb);color:#fff;font-weight:800;font-family:var(--f-display)}
.cycle b{display:block}
.cycle small{color:var(--muted)}
.cycle em{display:inline-block;font-style:normal;font-size:.8rem;background:var(--accent-soft);color:var(--accent-ink);border-radius:99px;padding:0 .6rem;margin-top:2px}
.t-contenu{grid-column:span 2}
.t-contenu ul{margin:0;padding:0;list-style:none;display:grid;gap:6px}
.t-contenu li::before{content:"✓ ";color:var(--ok);font-weight:700}
.t-ac{grid-column:span 4;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);align-items:center}
.t-ac img{width:100%;height:auto;border-radius:8px;border:1px solid var(--line)}
.groupes{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.groupes span{background:var(--paper);border-radius:8px;padding:6px 10px;font-weight:700}
.groupes span b{color:var(--accent-ink);margin-right:4px}
.t-comm{grid-column:1/-1;border-left:6px solid var(--cyan)}
.lien-btn{justify-self:start;display:inline-block;background:var(--pcb);color:#fff;text-decoration:none;font-weight:700;border-radius:999px;padding:.45rem 1.1rem}
.lien-btn.a-venir{opacity:.5;pointer-events:none}
@media (max-width:900px){
  .pres{grid-template-columns:1fr}
  .pres > *{grid-column:1/-1!important}
  .etapes-u{grid-template-columns:1fr 1fr}
  .t-ac{grid-template-columns:1fr}
}
@media (max-width:480px){.etapes-u{grid-template-columns:1fr}.concepts{grid-template-columns:1fr}}
</style>'''

QUESTIONS = [
    ("Identifier", "dans votre source la communauté (les personnes reliées entre elles) et l'outil Internet qu'elle utilise."),
    ("Décrire", "ce que cet outil change dans les liens entre les membres : ce qu'ils peuvent faire ensemble, ou ce qui les éloigne."),
    ("Expliquer", ", avec deux arguments tirés de votre source, à quelles conditions Internet renforce les liens de cette communauté au lieu de les affaiblir."),
]
def q_txt(v, t):
    return f"<strong>{v}</strong>{'' if t.startswith(',') else ' '}{t}"

ALT_DOC1 = ("Deux écrans de messagerie. Discussion A, « Famille Lawson » : la grand-mère à Kara envoie un message vocal, Koffi à Paris "
    "une photo du bébé, tante Edem à Montréal envoie sa part pour les frais de scolarité d'Ama, Ama à Lomé remercie. Discussion B, "
    "« 5e B – Collège » : Yao demande la page 45, Afi l'envoie ; un compte inconnu se moque d'une photo de Sena, plusieurs élèves rient, "
    "puis « Sena a quitté le groupe ».")

# ---------------------------------------------------------------- présentation
pres = tete("Présentation", STYLE_PRES) + bandeau("presentation", "Design PEI 2 · Unités 3 et 4 · Présentation de l'unité",
    "Communautés <span>virtuelles</span>") + f'''

<main class="pres">

  <section class="tuile t-enonce" aria-label="Énoncé de recherche et concepts">
    <p class="k">Énoncé de recherche</p>
    <blockquote>{ENONCE}</blockquote>
    <div class="concepts">
      <div><span>Concept clé</span><b>Communauté</b></div>
      <div><span>Concept connexe</span><b>Collaboration</b></div>
      <div class="large"><span>Contexte mondial</span><b>Identités et relations</b></div>
    </div>
  </section>

  <section class="tuile t-tache" aria-labelledby="t-tache">
    <h2 id="t-tache"><i>🏁</i> Tâche finale</h2>
    <p>Un <strong>site internet qui protège les utilisateurs du harcèlement</strong>.</p>
    <p>Évaluée sur les critères <strong>A, B, C et D</strong>.</p>
  </section>

  <section class="tuile t-parcours" aria-labelledby="t-parcours">
    <h2 id="t-parcours"><i>🧭</i> Le parcours de l'unité</h2>
    <ol class="etapes-u" id="etapes-u"></ol>
  </section>

  <section class="tuile t-questions" aria-labelledby="t-questions">
    <h2 id="t-questions"><i>💭</i> Les questions de l'activité conceptuelle</h2>
    <ol>
{chr(10).join(f"      <li><span>{q_txt(v,t)}</span></li>" for v,t in QUESTIONS)}
    </ol>
  </section>

  <section class="tuile t-cycle" aria-labelledby="t-cycle">
    <h2 id="t-cycle"><i>🔁</i> Le cycle de design</h2>
    <ol class="cycle">
      <li><span>A</span><div><b>Recherche et analyse</b><small>Comprendre le problème et le besoin, rechercher.</small><br><em>Débute par l'activité conceptuelle</em></div></li>
      <li><span>B</span><div><b>Développement des idées</b><small>Cahier des charges, idées, choix justifié.</small></div></li>
      <li><span>C</span><div><b>Création de la solution</b><small>Planifier, réaliser, ajuster.</small></div></li>
      <li><span>D</span><div><b>Évaluation</b><small>Tester, mesurer l'impact, améliorer.</small></div></li>
    </ol>
  </section>

  <section class="tuile t-ac" aria-labelledby="t-ac">
    <img src="images/u3-doc1-deux-discussions.png" alt="{html.escape(ALT_DOC1)}" width="1400" height="740">
    <div style="display:grid;gap:12px">
      <h2 id="t-ac"><i>🔎</i> Activité conceptuelle</h2>
      <p class="mono" style="color:var(--muted);font-size:.85rem">2 × 45 min · 4 groupes d'experts</p>
      <div class="groupes">
        <span><b>G1</b>La famille à distance</span><span><b>G2</b>La tontine en ligne</span>
        <span><b>G3</b>Les agriculteurs connectés</span><span><b>G4</b>Le cyberharcèlement</span>
      </div>
      <a class="lien-btn" id="lien-activite" href="activite-conceptuelle.html">Ouvrir l'activité →</a>
    </div>
  </section>

  <section class="tuile t-contenu" aria-labelledby="t-contenu">
    <h2 id="t-contenu"><i>📚</i> Ce que tu vas apprendre</h2>
    <ul>
      <li>Les communautés virtuelles</li>
      <li>Les réseaux sociaux</li>
      <li>Programmer un site : HTML, CSS, composants</li>
    </ul>
    <p><strong>Temps fort :</strong> présentation au ministère de l'Économie numérique.</p>
  </section>

  <section class="tuile t-comm" aria-labelledby="t-comm">
    <h2 id="t-comm"><i>🤝</i> Projet communautaire</h2>
    <p>Proposer au conseil des élèves une façon de faire des groupes de classe en ligne un lieu qui rapproche tous les élèves, à partir du site.</p>
  </section>

</main>
<script src="unite.js"></script>
<script src="../../../commun/menus.js"></script>
<script>
/* Les étapes du parcours suivent la liste de unite.js (même ordre que le menu horizontal) */
(function(){{
  var infos = {{
    activite:   ["2 × 45 min", "Découvrir, en groupes d'experts, quand Internet rapproche une communauté et quand il l'affaiblit."],
    cours:      ["≈ 1 h par chapitre", "Comment marche un site, HTML, CSS, boîtes, composants, plusieurs pages, vivre ensemble en ligne."],
    composants: ["", "Les pièces toutes prêtes de ton site : en-tête, menu, cartes, règles, messages…"],
    editeur:    ["", "Assembler ta page bloc par bloc, puis passer dans VS Code."],
    projet:     ["", "Concevoir ton site qui protège du harcèlement, en suivant le cycle de design, de A à D."]
  }};
  var h = "";
  (window.UNITE ? UNITE.parties : []).forEach(function(p){{
    if(p.id === "presentation") return;
    var i = infos[p.id] || ["", ""];
    h += p.pret
      ? '<li><a href="' + p.fichier + '"><b>' + p.titre + '</b><span class="duree">' + i[0] + '</span><span>' + i[1] + '</span><span class="go">Ouvrir →</span></a></li>'
      : '<li><span class="bientot"><b>' + p.titre + '</b><span class="duree">' + i[0] + '</span><span>' + i[1] + '</span><span>Bientôt</span></span></li>';
  }});
  document.getElementById("etapes-u").innerHTML = h;
  var act = (window.UNITE ? UNITE.parties : []).filter(function(p){{ return p.id === "activite"; }})[0];
  if(act && !act.pret){{ var l = document.getElementById("lien-activite"); l.classList.add("a-venir"); l.textContent = "Activité : bientôt en ligne"; l.removeAttribute("href"); }}
}})();
</script>
</body>
</html>
'''
ecrire("index.html", pres)

# ---------------------------------------------------------------- activité conceptuelle
def prose(t): return f'<div class="prose"><p>{t}</p></div>'
def secours(paras): return '<div class="callout"><div class="ct">Texte de secours</div>' + "".join(f"<p>{p}</p>" for p in paras) + "</div>"
def lien(url, n): return f'<a href="{url}" target="_blank" rel="noopener noreferrer">Source n°{n}</a>'

SOURCES = [
 ("https://www.unicef.org/car/recits/%C2%AB-internet-est-un-formidable-outil-de-communication-mais-il-comporte-%C3%A9galement-des-risques-%C2%BB",
  "UNICEF République centrafricaine — « Internet est un formidable outil de communication, mais il comporte également des risques » (récit)"),
 ("https://afrique.le360.ma/societe/cameroun-les-ancestrales-tontines-se-digitalisent_U4DBPRVMPRG5BLRMEMZGWTPYTM/",
  "Le360 Afrique (dépêche AFP) — « Cameroun : les ancestrales tontines se digitalisent »"),
 ("https://www.ladn.eu/?p=658418", "L'ADN — « Au Sénégal, les notes vocales de WhatsApp révolutionnent l'agriculture »"),
 ("https://www.unicef.org/fr/mettre-fin-violence/mettre-fin-intimidation-en-ligne",
  "UNICEF — « L’intimidation en ligne : qu’est-ce que c’est et comment y mettre fin ? »"),
]

GROUPES = [
 ("g1", "👨‍👩‍👧", "La famille à distance",
  "lire d'un seul bloc, du paragraphe <strong>« Mirabelle aussi en est venue à considérer l'accès à Internet… »</strong> jusqu'à la phrase <strong>« …l'exposition à des contenus préjudiciables. »</strong> (Mirabelle Yotoli, 19 ans, est étudiante en droit à Bangui)",
  None,
  ["Mirabelle aussi en est venue à considérer l'accès à Internet comme un monde d'opportunités extraordinaires. « J'utilise beaucoup Facebook et WhatsApp. Je fais partie de deux groupes : U-Reporters en République centrafricaine et Jeunes étudiants chrétiens. Grâce à ma connexion Internet, je me suis également inscrite à un cours d'anglais et je suis un cours de droit en ligne proposé par un institut belge. Les recherches sur Google m'ont également beaucoup aidée dans mes études. »",
   "Elle s'est classée première au niveau national à l'examen du baccalauréat de 2025. « Devenir avocate ou magistrate a toujours été mon rêve, et je suis déterminée à le réaliser. Grâce à mon accès à Internet, je peux lire de nombreux documents intéressants qui m'aident à élargir mes connaissances. »",
   "Cependant, une mauvaise utilisation de la technologie peut avoir de graves conséquences, notamment la perte d'habitudes saines, la fatigue mentale, l'isolement social et l'anxiété. Les jeunes utilisateurs peuvent également être confrontés à des dangers concrets tels que le cyber-harcèlement ou l'exposition à des contenus préjudiciables."]),
 ("g2", "🤝", "La tontine en ligne",
  "lire la fin de l'article d'un seul bloc, de <strong>« Le risque subsiste toutefois… »</strong> jusqu'à la dernière phrase, <strong>« …le contact va au-delà de l'argent »</strong>.",
  "Une <strong>tontine</strong> : des personnes mettent de l'argent en commun, et chacun reçoit la somme à son tour.",
  ["Le risque subsiste toutefois : « Il y a des personnes qui s’enregistrent sous de fausses identités », assure Ghislaine Kengne, une téléopératrice de 47 ans qui administre quatre tontines.",
   "À Yaoundé, Paul Kemayou en a fait l’amère expérience. « J’ai perdu plus d’un million de francs CFA (1.525 euros) que j’avais épargné pendant un an », se lamente ce fonctionnaire de 48 ans. « Au moment d’en bénéficier, l’administrateur a été incapable de me dire où était passé l’argent ».",
   "C’est pourquoi Emmanuel Talla, membre de plusieurs tontines à Yaoundé, refuse de sauter le pas vers le digital. « Je préfère les tontines où l’on se rencontre. On se connaît, et puis les grands côtoient les petits, le contact va au-delà de l’argent », plaide ce commerçant de Yaoundé."]),
 ("g3", "🌾", "Les agriculteurs connectés",
  "les 3 premiers paragraphes de l'article, de <strong>« Au Sénégal, où le taux d’analphabètes… »</strong> à <strong>« …sans produits chimiques »</strong>.",
  None,
  ["Au Sénégal, où le taux d’analphabètes est estimé à plus de 50 % selon la CNEPT, les notes vocales de WhatsApp sont devenues un outil essentiel, permettant aux agriculteurs et chercheurs de partager des informations et de collaborer. Pour répondre aux défis qu’impose le changement climatique, les cultivateurs sont invités à rejoindre des groupes sur l'application. Ils peuvent y échanger des bonnes pratiques, des conseils ou encore des appels à l'aide. Chercheurs et ONG y diffusent quant à eux des informations techniques sur diverses pratiques agricoles, des bulletins météo et des informations sur les formations.",
   "Ousmane Sambou, agriculteur au sud du Sénégal, témoigne de son expérience dans le média Rest of World. Après s’être appuyé sur ce que lui avaient transmis son père et les anciens du village, il rejoint en 2015 un groupe WhatsApp local. Grâce aux notes vocales de l’application, il a pu prendre connaissance des dernières pratiques agricoles et bénéficier de conseils pour s’adapter aux défis environnementaux.",
   "Sambou a depuis rejoint six autres groupes WhatsApp liés à l'agriculture. Il passe entre 30 minutes et trois heures par jour à échanger des notes vocales avec les autres membres. « Nous partageons nos expériences et nos défis et apprenons des pratiques telles que les engrais organiques ou comment lutter contre les parasites sans produits chimiques »."]),
 ("g4", "🛡️", "Le cyberharcèlement",
  "question 7, <strong>« Comment mettre fin à l’intimidation en ligne sans renoncer à utiliser Internet ? »</strong> : lire toute la réponse d'un seul bloc, de <strong>« Les activités en ligne offrent de multiples avantages… »</strong> jusqu'à <strong>« À nous de jouer ! »</strong>.",
  "<strong>Intimidation en ligne</strong> = cyberharcèlement.",
  ["Les activités en ligne offrent de multiples avantages, mais comme beaucoup de choses dans la vie, elles ne sont pas sans risque. Tu dois donc prendre des précautions.",
   "Si tu es victime d’intimidation en ligne, tu peux supprimer certaines applications ou éviter de te connecter pendant quelque temps, jusqu’à ce que tu te sentes mieux. Se couper d’Internet n’est toutefois pas une solution à long terme. Tu n’as rien fait de mal, il n’y a donc aucune raison que tu sois désavantagé(e). Les auteurs risquent même d’y voir une raison de poursuivre leurs agissements.",
   "Nous voulons tous mettre fin à l’intimidation en ligne : c’est pourquoi il est primordial de signaler les faits en question. Mais pour transformer Internet, il ne suffit pas de dénoncer l’intimidation en ligne. Nous devons réfléchir aux conséquences avant de partager des contenus ou de publier des propos pouvant blesser quelqu’un. Nous devons faire preuve de bienveillance les uns envers les autres, en ligne et dans le monde réel. À nous de jouer !"]),
]

def groupe(i, g):
    gid, ico, nom, passage, aide, paras = g
    url, titre = SOURCES[i]
    h = f'<section id="{gid}" data-menu="G{i+1} · {nom}" data-niveau="2" class="bloc-ac groupe"><h2><i aria-hidden="true">{ico}</i>Groupe {i+1} — {nom}</h2>'
    h += prose(f"<strong>Source :</strong> {lien(url, i+1)} — {titre}")
    h += prose(f"<strong>Passage à lire :</strong> {passage}")
    if aide: h += prose(aide)
    h += prose("Lire tout le passage ci-dessous ; il sert aussi de texte de secours si le site est inaccessible.")
    return h + secours(paras) + "</section>"

ETAPES_TOILE = [
 "Étape 1 — Au centre de la page, dessiner un cercle « Communauté » et y écrire : « des personnes reliées entre elles ».",
 "Étape 2 — Autour du cercle, dessiner 4 petits cercles, un par groupe (G1 à G4), chacun dans la couleur du groupe. Pendant que l'expert présente, <strong>identifier</strong> la communauté de sa source et l'outil Internet qu'elle utilise, et les écrire dans le petit cercle.",
 "Étape 3 — Relier chaque petit cercle au centre par un trait plein, et écrire sur le trait ce que l'outil permet de faire ensemble (par exemple : « faire partie de groupes »).",
 "Étape 4 — Tracer un trait en pointillés quand un lien s'affaiblit, et <strong>indiquer</strong> sur ce trait ce qui l'affaiblit (par exemple : « isolement »). Il en faut au moins deux.",
 "Étape 5 — Sous la toile, écrire deux conditions qui commencent par « Internet renforce les liens si… », puis une conclusion « Donc… » qui reprend l'énoncé de recherche.",
 "Étape 6 — Vérifier la toile : 4 petits cercles avec leur outil, 4 traits pleins annotés, au moins 2 pointillés annotés, 2 conditions et la conclusion.",
]

act = tete("Activité conceptuelle") + bandeau("activite", "Design PEI 2 · Communautés virtuelles · 2 × 45 min · fiche élève",
    "Activité conceptuelle : <span>les liens en ligne</span>") + f'''
<div class="avec-sections">
<nav class="sections"></nav>
<main class="fiche">
<p class="lead"><strong>Énoncé de recherche :</strong> {ENONCE}</p>

<section id="induction" data-menu="Induction" class="bloc-ac"><h2><i aria-hidden="true">🔍</i>Partie 1 — induction</h2><figure class="doc"><figcaption>Document 1 : deux discussions de groupe sur une messagerie</figcaption><img src="images/u3-doc1-deux-discussions.png" loading="lazy" alt="{html.escape(ALT_DOC1)}" width="1400" height="740"><div class="credit">Image créée pour l'activité (2026-11-23) ; noms inventés</div></figure>
{prose("<strong>Étape 1 — Ce que je vois (7 min) :</strong> À deux, observer la discussion A du document 1. <strong>Énumérer</strong> sur votre cahier tout ce que les membres de la famille font ensemble grâce à la messagerie, alors qu'ils vivent dans quatre villes différentes.")}
{prose("<strong>Étape 2 — Le défi (5 min) :</strong> Observer maintenant la discussion B. <strong>Indiquer</strong> sur votre cahier ce que le groupe de la classe permet de bien faire, puis ce qui se passe pour Sena, et si la classe est plus unie ou moins unie à la fin.")}
{prose("<strong>Étape 3 — Ce que je pense (3 min) :</strong> Lire l'énoncé de recherche ci-dessous : c'est ce que vous devrez retenir à la fin de l'activité. <strong>Indiquer</strong> si les deux discussions lui donnent raison.")}
{prose("<strong>Énoncé de recherche :</strong> " + ENONCE)}
{prose("<strong>Énumérer</strong> seul sur votre cahier ce que vous savez (« Avant l'activité, je sais que… »), puis <strong>indiquer</strong> ce que vous pensez de l'énoncé (« Je pense que… »).")}</section>
<section id="exploration" data-menu="Exploration" class="bloc-ac"><h2><i aria-hidden="true">🧭</i>Partie 2 — exploration</h2>{prose("Chaque groupe lit une source différente et répond aux mêmes questions. Votre groupe devient expert de sa source :")}<ul class="checks">{"".join(f"<li><span>Groupe {i+1} — {g[2]}</span></li>" for i,g in enumerate(GROUPES))}</ul></section>
{chr(10).join(groupe(i,g) for i,g in enumerate(GROUPES))}
<section id="questions" data-menu="Questions" class="bloc-ac"><h2><i aria-hidden="true">❓</i>Questions (les mêmes pour les 4 groupes)</h2>{"".join(f'<div class="qcard"><div class="qn">{n+1}</div><div><div class="qt">{q_txt(v,t)}</div></div></div>' for n,(v,t) in enumerate(QUESTIONS))}{prose("Écrire les réponses sur votre cahier (ou votre support de travail) ; elles serviront à présenter votre source aux autres groupes.")}</section>
<section id="tri-partage" data-menu="Tri et partage" class="bloc-ac"><h2><i aria-hidden="true">🗣️</i>Partie 3 — tri et partage</h2>{prose("Chaque groupe envoie son expert présenter sa source à la classe. Écouter chaque expert et, pendant ce temps, <strong>construire</strong> la toile des liens de la classe : c'est le résultat du partage.")}{prose("<strong>Toile des liens :</strong> <strong>Construire</strong> la toile des liens sur une page de votre cahier, en suivant les étapes ci-dessous.")}<ul class="checks">{"".join(f"<li><span>{e}</span></li>" for e in ETAPES_TOILE)}</ul>{prose("Noter sur votre cahier (ou votre support de travail) la synthèse donnée par l'enseignant.")}{prose("<strong>Analogie :</strong> <strong>Identifier</strong> dans un autre domaine (la nature, la construction, le sport…) quelque chose qui relie des personnes comme Internet, et <strong>expliquer</strong> la ressemblance.")}{prose("<strong>Comparer :</strong> Relire ce que vous aviez écrit au début (« Avant l'activité, je sais que… », « Je pense que… ») et vos réponses sur les deux discussions, puis <strong>expliquer</strong> ce qui a changé.")}</section>
<section id="projets" data-menu="Projets" class="bloc-ac"><h2><i aria-hidden="true">🚀</i>Partie 4 — projets</h2>{prose("<strong>4.1 — Projet de design :</strong> Par deux, <strong>énumérer</strong> trois situations en ligne où un élève du collège peut être blessé ou mis à l'écart (groupe de classe, jeu, réseau social). <strong>Identifier</strong> celle qu'un site internet pourrait aider à éviter ou à signaler : c'est le point de départ de la tâche finale.")}{prose("<strong>4.2 — Projet communautaire :</strong> Dans un collège de Lomé, le groupe de discussion de chaque classe sert aux devoirs, mais des moqueries font partir des élèves, comme Sena. <strong>Présenter</strong> au conseil des élèves une proposition pour que ces groupes rapprochent tous les élèves, en vous appuyant sur votre site internet.")}</section>
<section id="bibliographie" data-menu="Bibliographie" class="bloc-ac"><h2><i aria-hidden="true">📚</i>Bibliographie</h2><ul class="src">{"".join(f'<li><span><strong>[{i+1}]</strong> {t}. <a href="{u}" target="_blank" rel="noopener noreferrer">{html.escape(u)}</a>. Consultée le 23/11/2026.</span></li>' for i,(u,t) in enumerate(SOURCES))}</ul></section>

<section class="bilan" aria-label="Et ensuite">
  <h2>✅ Et ensuite ?</h2>
  <p>Tu as découvert à quelles conditions Internet rapproche une communauté. Dans le cours, tu vas apprendre à fabriquer toi-même un site où chacun se sent respecté et en sécurité.</p>
  <div class="suite"><span>La suite : <strong>le cours</strong></span><a class="hors-sites" href="cours.html">Ouvrir le cours →</a><span class="dans-sites">Clique sur « Cours » dans le menu du site</span></div>
</section>
</main>
</div>
<script src="unite.js"></script>
<script src="../../../commun/menus.js"></script>
</body>
</html>
'''
ecrire("activite-conceptuelle.html", act)
