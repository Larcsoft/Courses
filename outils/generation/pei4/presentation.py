"""Présentation de l'unité (index.html) et activité conceptuelle (activite-conceptuelle.html), PEI 4 · La Ferme des animaux.
Contenu repris tel quel des fichiers de l'enseignant (Creation\\U3\\PEI-4 - La Ferme des animaux : présentation et fiche élève).
Jamais la fiche enseignant ni la correction : le dépôt est public.  Depuis fr/pei4/jeu-base-de-donnees : python3 ../../../outils/generation/pei4/presentation.py"""
import os, sys, html
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import ecrire

UNITE = "Héritage"
ENONCE = "Les réalisations artistiques nous font réfléchir sur nos sociétés."

def tete(titre, style=""):
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titre} · {UNITE} · Design PEI 4</title>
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
    <span class="balise-deco" aria-hidden="true" style="position:absolute;right:16px;top:14px;font-family:var(--f-mono);font-size:2rem;color:rgba(255,255,255,.35)">▦</span>
    <div>
      <p class="silk">{silk}</p>
      <h1>{h1}</h1>
    </div>
  </div>
</header>'''

STYLE_PRES = r'''<style>
/* PEI 4 : 3 étapes dans le parcours */
.etapes-u{grid-template-columns:repeat(3,minmax(0,1fr))!important}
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
    ("Identifier", "la réalisation artistique présentée dans votre source (auteur, date, forme d'art) et le sujet de société dont elle parle."),
    ("Décrire", "comment l'artiste représente ce sujet (personnages, symboles, matériaux, couleurs…)."),
    ("Expliquer", ", avec deux arguments tirés de votre source, ce que cette réalisation nous fait comprendre sur la société."),
    ("Justifier", ", avec un exemple de votre source, pourquoi l'artiste passe par l'art (une histoire, une image, un objet) plutôt que de dire directement les choses."),
]
def q_txt(v, t):
    return f"<strong>{v}</strong>{'' if t.startswith(',') else ' '}{t}"

ALT_DOC1 = ("Deux murs de grange rouges. Au début : « Nos règles : 1. Aucun animal ne dormira dans un lit. 2. Aucun animal ne boira d'alcool. "
    "3. Tous les animaux sont égaux. », avec une vache, un cheval et un mouton. Plus tard, le même mur avec des ajouts en jaune : « … dans un lit avec des draps », "
    "« … d'alcool avec excès », « … égaux mais certains sont plus égaux que d'autres », avec un cochon et un chien.")
DOC1 = "images/u3-doc1-mur-de-la-grange.png"

SECOURS = [
 [
  "Fidèle à son esprit rebelle et fort de son expérience dans les guerres du début du XX<sup>e</sup> siècle, George Orwell publie en 1945 ce court roman qui met en scène la vie d’une basse-cour, caricaturant ainsi la société humaine. Dans cette fable animalière, Orwell propose sa version de la révolution russe et une certaine critique du stalinisme. Chaque animal étant inspiré d’un personnage réel, cela en fait une parfaite satire du régime communiste et de l'histoire de l’URSS.",
  "<strong>Personnages</strong>",
  "Sage l’Ancien : Le plus vieux des cochons. Il meurt peu après avoir exposé son idée de révolution aux autres. Son crâne devient une relique sacrée. Ce personnage est inspiré de Karl Marx.",
  "Napoléon : Leader des cochons, corrompu et mesquin, il n'hésite pas a modifier des lois pour aller vers un contrôle total de la ferme. Il se constitue en secret une garde secrète de neuf gros molosses comme milice personnelle. Son personnage est inspiré de Staline.",
  "Boule de neige : Cochon inventif, il s’oppose finalement à Napoléon qui l’accusera de trahison et lui fera porter le chapeau de tous les problèmes après son expulsion de la ferme. Bien que loyal, les animaux le dénigreront et il deviendra le bouc émissaire de la ferme. Il représente Trotski.",
  "Brille-Babil : Cochon porte-parole de Napoléon, il excelle dans l’art du discours. Maître de la propagande, il n'hésite pas à aller voir chaque animal pour le convaincre et l’influencer. Il modifie les lois discrètement pendant la nuit et modifie le passé à son avantage."
 ],
 [
  "Gernika fut attaquée dans le contexte de la campagne du nord. La chronologie du Musée de la Paix de Gernika décrit des habitants cherchant refuge tandis que les bombes frappaient le centre urbain et que les incendies se propageaient. La souffrance de la ville devint rapidement une affaire internationale. La responsabilité fut aussi contestée dans la propagande de guerre : le camp franquiste nia le rôle de ses forces et tenta d’attribuer la destruction à ses adversaires, comme l’explique le récit historique du Reina Sofía. Le nombre des morts reste débattu par les historiens ; une estimation officielle de l’époque ne doit pas être confondue avec un total définitif unanimement accepté.",
  "Picasso n’était pas sur place pour voir l’attaque. La notice de collection du musée relie sa réaction aux photographies et aux articles de la presse française. Cette distinction compte. La peinture répond à la connaissance d’une atrocité depuis la distance ; ce n’est pas un reportage de témoin oculaire. Son titre désigne un lieu et un événement, mais son imagerie évite de représenter littéralement rues, avions ou victimes identifiables. Cette distance ne rend pas l’œuvre apolitique. Elle donna à Picasso la possibilité de créer une image que le pavillon espagnol pourrait mobiliser dans son argument contre la violence de la guerre.",
  "Que se passe-t-il dans la peinture ? Le regard rencontre un champ comprimé de corps, d’angles vifs et de contrastes brusques entre lumière et obscurité. À gauche, un taureau se tient au-dessus d’une femme qui porte un enfant mort et rejette la tête en arrière. Près du centre, un cheval tend son corps à travers la toile, gueule ouverte. Sous lui gît une figure humaine tombée. Une femme introduit une lampe dans la scène depuis une ouverture supérieure ; une autre s’avance par la droite ; à l’extrémité, un personnage lève les deux bras près des flammes. La description du Reina Sofía relève également un oiseau que l’on peut facilement manquer dans la partie gauche très travaillée.",
  "Ce n’est pas une suite d’épisodes distincts, proprement encadrés. Les figures se chevauchent et la pièce ou la rue autour d’elles semble se disloquer. Une ampoule est suspendue au-dessus du cheval, tandis que la lampe tenue à la main entre par le côté. Les deux lumières ne résolvent pas le chaos : elles exposent davantage la scène. Les bouches ouvertes se répètent chez les humains et les animaux, mais la peinture est silencieuse. Le contraste entre les cris visibles et l’absence de son fait partie de sa force."
 ],
 [
  "Si ces quatre dessins s’inscrivent en effet dans la tradition satirique, ironique ou dérangeante du dessin de presse, ils ont pour autre point commun d’interpeller le lecteur sur sa relation à l’information et à son propre rôle dans la diffusion des fake news, facilitée par l’usage d’internet et des réseaux sociaux.",
  "Dessin de Bonil (caricaturiste équatorien) On découvre un personnage de fiction bien connu, Pinocchio, assis derrière un écran d’ordinateur. Ses doigts s’agitent sur le clavier, alors qu’il est littéralement manipulé par un autre personnage dont on ne perçoit pas l’identité. Quelqu’un, en effet, tire les ficelles de la marionnette de bois, qui semble rédiger des messages sur un réseau social.",
  "Le dessinateur reprend les codes qui permettent d’identifier immédiatement le personnage principal de l’image. Reconnaissable aux vêtements qu’il porte dans le dessin animé des studios Disney (1940), Pinocchio est aussi surtout connu pour une particularité : son nez s’allonge un peu plus à chacun de ses mensonges.",
  "L’auteur s’approprie donc à la fois des codes et conventions graphiques, tout en faisant appel à notre mémoire collective, pour nous permettre d’aboutir à plusieurs conclusions : Pinocchio répand des mensonges sur internet, sans même qu’il ait conscience d’être manipulé par une main anonyme. Or, nous utilisons quasiment tous les réseaux sociaux au quotidien. Bonil interroge donc ici notre propre relation aux réseaux sociaux et aux informations que chacun diffuse par leur biais. Bonil, Fake news, paru en 2017 dans Nuestro Mundo Magazine."
 ],
 [
  "Dans les années 1980 et 1990, il crée des œuvres en bois, découpées à la tronçonneuse avant d’être brûlées à l’aide d’un brûleur à gaz. Ces pièces sombres, comme celles de la série Grandma’s Cloth («Les habits de grand-mère», exposée à Berne), et ces outils pour le moins agressifs et violents sont autant de métaphores de l’histoire de l’Afrique, de la période coloniale et post-coloniale qui a bouleversé les hommes, les cultures et les structures tant économiques que sociales. Et légué au continent des frontières tracées au cordeau, en 1884 à la Conférence de Berlin, en faisant fi des réalités ethniques, religieuses, linguistiques et politiques.",
  "<strong>Esprit indestructible</strong>",
  "El Anatsui n’utilise que des matériaux simples qui ont, le plus souvent, déjà été utilisés par d’autres. «Quand vous recourez à des objets qui sont passés de main en main, ceux-ci ont une charge, une énergie d’autant plus forte qu’ils ont été manipulés par un plus grand nombre de personnes. Vous ne retrouvez pas une telle énergie dans les pièces faites à l’aide de machines. J’utilise des rebuts, des objets jetés que j’élève, en les transformant, en œuvres d’art. Mon travail évoque les grands cycles de la vie, de la mort et de la régénération. Il reflète ma conviction que l’esprit humain est indestructible», souligne-t-il.",
  "En 1976, il est honoré, pour la première fois, à travers un solo show au Nigeria. Sa première exposition à l’étranger, en 1981, en Grande-Bretagne, sera suivie de nombreuses autres en Europe, en Amérique du Nord et au Japon. Sa notoriété monte en puissance dans les années 1990. Mais le véritable tournant de sa carrière remonte au tout début des années 2000, lorsque le public international découvre, subjugué, ses immenses tentures colorées réalisées à partir de bouchons de bouteilles en aluminium. De 2003 à 2008, son exposition itinérante Gawu circule à travers l’Europe et les Etats-Unis, où elle s’achève au Smithsonian National Museum of African Art, à Washington DC. En 2007, ses œuvres sont exposées dans la section internationale de la Biennale de Venise. Et en 2019, toujours à Venise, il est la vedette du pavillon du Ghana, qui fête alors sa première participation à la Biennale.",
  "Ses œuvres évoquent l’histoire du continent africain mais aussi des enjeux plus contemporains, comme la crise écologique et climatique. En témoigne notamment Earth’s Skin (2007), qui traduit, de manière plastique, les blessures et plaies infligées à la terre par l’action des hommes. Ou Tiled Flower Garden (2012), figurant une mer de fleurs multicolores se muant en un sinistre magma noir. Une manière de nous alerter sur les menaces d’effondrement écologique qui pèsent sur notre petite planète bleue."
 ]
]

# ---------------------------------------------------------------- présentation
pres = tete("Présentation", STYLE_PRES) + bandeau("presentation", "Design PEI 4 · Unité 3 · La Ferme des animaux · Présentation de l'unité",
    "<span>Héritage</span>") + f"""

<main class="pres">

  <section class="tuile t-enonce" aria-label="Énoncé de recherche et concepts">
    <p class="k">Énoncé de recherche</p>
    <blockquote>{ENONCE}</blockquote>
    <div class="concepts">
      <div><span>Concept clé</span><b>Communauté</b></div>
      <div><span>Concept connexe</span><b>Perspective</b></div>
      <div class="large"><span>Contexte mondial</span><b>Orientation dans l'espace et le temps</b></div>
    </div>
  </section>

  <section class="tuile t-tache" aria-labelledby="t-tache">
    <h2 id="t-tache"><i>🏁</i> Tâche finale</h2>
    <p>Un <strong>cahier des charges et un quiz</strong> en lien avec <em>La Ferme des animaux</em>.</p>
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
    <img src="{DOC1}" alt="{html.escape(ALT_DOC1)}" width="1400" height="640">
    <div style="display:grid;gap:12px">
      <h2 id="t-ac"><i>🔎</i> Activité conceptuelle</h2>
      <p class="mono" style="color:var(--muted);font-size:.85rem">2 × 45 min · 4 groupes d'experts</p>
      <div class="groupes">
        <span><b>G1</b>Le roman</span><span><b>G2</b>La peinture</span>
        <span><b>G3</b>Le dessin de presse</span><span><b>G4</b>La sculpture</span>
      </div>
      <a class="lien-btn" id="lien-activite" href="activite-conceptuelle.html">Ouvrir l'activité →</a>
    </div>
  </section>

  <section class="tuile t-contenu" aria-labelledby="t-contenu">
    <h2 id="t-contenu"><i>📚</i> Contenu de l'unité</h2>
    <ul>
      <li>Bases de données : Access (SQLite et Python en option)</li>
      <li>Programmation : Thunkable</li>
      <li>Produit numérique : modélisation</li>
      <li>Produit physique : conception d'un produit</li>
    </ul>
  </section>

  <section class="tuile t-comm" aria-labelledby="t-comm">
    <h2 id="t-comm"><i>🤝</i> Projet communautaire</h2>
    <p>Proposer au club lecture un quiz qui aide les élèves à comprendre une œuvre togolaise ou africaine qui fait réfléchir sur la société.</p>
  </section>

</main>
<script src="unite.js"></script>
<script src="../../../commun/menus.js"></script>
<script>
/* Les étapes du parcours suivent la liste de unite.js (même ordre que le menu horizontal) */
(function(){{
  var infos = {{
    activite: ["2 × 45 min", "Découvrir, en groupes d'experts, comment un roman, une peinture, un dessin de presse et une sculpture font réfléchir sur la société."],
    cours:    ["11 chapitres", "Propagande et fausses informations, bases de données (Merise, Access), règles du jeu, interfaces, algorithme, base en ligne, animaux en 3D."],
    projet:   ["", "Concevoir ton quiz sur La Ferme des animaux en suivant le cycle de design, de A à D."]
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
"""
ecrire("index.html", pres)

# ---------------------------------------------------------------- activité conceptuelle
def prose(t): return f'<div class="prose"><p>{t}</p></div>'
def secours(paras): return '<div class="callout"><div class="ct">Texte de secours</div>' + "".join(f"<p>{p}</p>" for p in paras) + "</div>"
def lien(url, n): return f'<a href="{url}" target="_blank" rel="noopener noreferrer">Source n°{n}</a>'

SOURCES = [
 ("https://www.schoolmouv.fr/cours/la-ferme-des-animaux-george-orwell/", "SchoolMouv — « Fiche de lecture : La Ferme des animaux, George Orwell »"),
 ("https://www.thehistoryofart.org/fr/pablo-picasso/guernica/", "The History of Art — « Guernica (Pablo Picasso, 1937) »"),
 ("https://www.clemi.fr/sites/default/files/clemi/Ressources/Exposition%20fake%20news%2C%20arts%2C%20fiction%2C%20mensonge/Explorer%20le%20dessin%20de%20presse.pdf",
  "CLEMI (ministère de l'Éducation nationale) — dossier pédagogique « Fake news : art, fiction, mensonge », fiche « Explorer le dessin de presse »"),
 ("https://www.letemps.ch/culture/el-anatsui-magicien-vigie-terre", "Le Temps (Suisse) — « El Anatsui, magicien et vigie de la Terre »"),
]

GROUPES = [
 ("g1", "📖", "Le roman",
  "lire d'un seul bloc, du paragraphe d'introduction <strong>« Fidèle à son esprit rebelle… »</strong> jusqu'à la fiche du personnage <strong>« Brille-Babil »</strong> incluse (5 paragraphes : l'introduction, puis les fiches « Sage l’Ancien », « Napoléon », « Boule de neige » et « Brille-Babil »)", None),
 ("g2", "🎨", "La peinture",
  "partie <strong>« Pourquoi Picasso a-t-il peint Guernica ? »</strong> : lire d'un seul bloc, du paragraphe <strong>« Gernika fut attaquée dans le contexte de la campagne du nord… »</strong> jusqu'à la fin du paragraphe <strong>« Ce n’est pas une suite d’épisodes distincts… »</strong> (4 paragraphes ; les nombres entre crochets renvoient aux sources de la page).",
  "<em>Guernica</em> est une peinture de Pablo Picasso, réalisée à Paris en 1937."),
 ("g3", "✒️", "Le dessin de presse",
  "page 28 : lire d'un seul bloc, du paragraphe <strong>« Si ces quatre dessins s’inscrivent en effet dans la tradition satirique… »</strong> jusqu'à la légende <strong>« Bonil, Fake news, paru en 2017 dans Nuestro Mundo Magazine. »</strong> (l'analyse du « Dessin de Bonil », caricaturiste équatorien)", None),
 ("g4", "🗿", "La sculpture",
  "lire d'un seul bloc, du paragraphe <strong>« Dans les années 1980 et 1990, il crée des œuvres en bois… »</strong> jusqu'à la fin du paragraphe <strong>« Ses œuvres évoquent l’histoire du continent africain… »</strong> (4 paragraphes).",
  "El Anatsui est un sculpteur né au Ghana en 1944, qui travaille au Nigeria."),
]

def groupe(i, g):
    gid, ico, nom, passage, aide = g
    url, titre = SOURCES[i]
    h = f'<section id="{gid}" data-menu="G{i+1} · {nom}" data-niveau="2" class="bloc-ac groupe"><h2><i aria-hidden="true">{ico}</i>Groupe {i+1} — {nom}</h2>'
    h += prose(f"<strong>Source :</strong> {lien(url, i+1)} — {titre}")
    h += prose(f"<strong>Passage à lire :</strong> {passage}")
    if aide: h += prose(aide)
    h += prose("Lire tout le passage ci-dessous ; il sert aussi de texte de secours si le site est inaccessible.")
    return h + secours(SECOURS[i]) + "</section>"

ETAPES_PONT = [
 "Étape 1 — Partager la page en deux colonnes : à gauche « Dans l'œuvre », à droite « Dans la société ». Écrire au-dessus le lien qui les relie : « représente ».",
 "Étape 2 — Pendant que l'expert d'un groupe présente, <strong>identifier</strong> l'œuvre de sa source (titre, artiste, date, forme d'art) et l'écrire en titre de sa ligne, dans la couleur du groupe (G1 à G4).",
 "Étape 3 — Sur la même ligne, écrire à gauche un symbole de l'œuvre (un personnage, une image, un matériau) et à droite ce qu'il représente dans la société.",
 "Étape 4 — Relier les deux par un « pont » (un arc tracé au crayon) et écrire dessus le mot « représente ». Il faut au moins un pont par œuvre.",
 "Étape 5 — Sous le diagramme, écrire ce que les 4 œuvres ont en commun, puis une conclusion qui commence par « Donc » et reprend l'énoncé de recherche.",
 "Étape 6 — Vérifier le diagramme : 4 œuvres, au moins 4 ponts « représente » complets, le point commun et la conclusion.",
]

act = tete("Activité conceptuelle") + bandeau("activite", "Design PEI 4 · Héritage · 2 × 45 min · fiche élève",
    "Activité conceptuelle : <span>l'art qui fait réfléchir</span>") + f"""
<div class="avec-sections">
<nav class="sections"></nav>
<main class="fiche">
<p class="lead"><strong>Énoncé de recherche :</strong> {ENONCE}</p>

<section id="induction" data-menu="Induction" class="bloc-ac"><h2><i aria-hidden="true">🔍</i>Partie 1 — induction</h2><figure class="doc"><figcaption>Document 1 : les règles écrites sur le mur de la grange, au début et quelques années plus tard</figcaption><img src="{DOC1}" loading="lazy" alt="{html.escape(ALT_DOC1)}" width="1400" height="640"><div class="credit">Image créée pour l'activité (2026-11-23), d'après les règles de « La Ferme des animaux » de George Orwell (1945)</div></figure>
{prose("<strong>Étape 1 — Ce que je vois (7 min) :</strong> À deux, comparer les deux murs du document 1. <strong>Identifier</strong> les mots ajoutés, puis <strong>indiquer</strong> qui profite de ces changements (les animaux qui apparaissent sur le second mur).")}
{prose("<strong>Étape 2 — Le défi (5 min) :</strong> Ce mur vient d'un roman de 1945 où des animaux chassent leur fermier pour vivre égaux. <strong>Justifier</strong> sur votre cahier, en une ou deux phrases, pourquoi un écrivain raconte une histoire d'animaux pour parler des hommes, au lieu d'écrire directement ce qu'il pense.")}
{prose("<strong>Étape 3 — Ce que je pense (3 min) :</strong> Lire l'énoncé de recherche ci-dessous : c'est ce que vous devrez retenir à la fin de l'activité. <strong>Énumérer</strong> d'autres réalisations artistiques (chanson, film, dessin…) qui vous ont fait réfléchir.")}
{prose("<strong>Énoncé de recherche :</strong> " + ENONCE)}
{prose("<strong>Énumérer</strong> seul sur votre cahier ce que vous savez (« Avant l'activité, je sais que… »), puis <strong>indiquer</strong> ce que vous pensez de l'énoncé (« Je pense que… »).")}</section>
<section id="exploration" data-menu="Exploration" class="bloc-ac"><h2><i aria-hidden="true">🧭</i>Partie 2 — exploration</h2>{prose("Chaque groupe lit une source différente et répond aux mêmes questions. Votre groupe devient expert de sa source :")}<ul class="checks">{"".join(f"<li><span>Groupe {i+1} — {g[2]}</span></li>" for i,g in enumerate(GROUPES))}</ul></section>
{chr(10).join(groupe(i,g) for i,g in enumerate(GROUPES))}
<section id="questions" data-menu="Questions" class="bloc-ac"><h2><i aria-hidden="true">❓</i>Questions (les mêmes pour les 4 groupes)</h2>{"".join(f'<div class="qcard"><div class="qn">{n+1}</div><div><div class="qt">{q_txt(v,t)}</div></div></div>' for n,(v,t) in enumerate(QUESTIONS))}{prose("Écrire les réponses sur votre cahier (ou votre support de travail) ; elles serviront à présenter votre source aux autres groupes.")}</section>
<section id="tri-partage" data-menu="Tri et partage" class="bloc-ac"><h2><i aria-hidden="true">🗣️</i>Partie 3 — tri et partage</h2>{prose("Chaque groupe envoie son expert présenter sa source à la classe. Écouter chaque expert et, pendant ce temps, <strong>construire</strong> le diagramme en pont de la classe : c'est le résultat du partage.")}{prose("<strong>Diagramme en pont :</strong> <strong>Construire</strong> un diagramme en pont sur une page de votre cahier, en suivant les étapes ci-dessous.")}<ul class="checks">{"".join(f"<li><span>{e}</span></li>" for e in ETAPES_PONT)}</ul>{prose("Noter sur votre cahier (ou votre support de travail) la synthèse donnée par l'enseignant.")}{prose("<strong>Analogie :</strong> <strong>Identifier</strong> dans un autre domaine (les contes, les proverbes, les chansons…) une façon de faire réfléchir sur la société sans la nommer directement, et <strong>expliquer</strong> la ressemblance avec une réalisation artistique.")}{prose("<strong>Comparer :</strong> Relire ce que vous aviez écrit au début (« Avant l'activité, je sais que… », « Je pense que… ») et votre réponse au défi, puis <strong>expliquer</strong> ce qui a changé.")}</section>
<section id="projets" data-menu="Projets" class="bloc-ac"><h2><i aria-hidden="true">🚀</i>Partie 4 — projets</h2>{prose("<strong>4.1 — Projet de design :</strong> Par deux, <strong>énumérer</strong> trois difficultés qu'un élève de votre âge peut rencontrer pour comprendre le message de <em>La Ferme des animaux</em> (vocabulaire, histoire de la révolution russe, symboles…). <strong>Identifier</strong> celle qu'un quiz numérique pourrait aider à surmonter : c'est le point de départ du cahier des charges de la tâche finale.")}{prose("<strong>4.2 — Projet communautaire :</strong> Le club lecture d'un collège de Lomé veut faire découvrir aux élèves une œuvre togolaise ou africaine qui fait réfléchir sur la société (un livre, une chanson, une sculpture, un film). <strong>Présenter</strong> au club une proposition qui réutilise votre quiz, pour que les élèves comprennent le message de cette œuvre.")}</section>
<section id="bibliographie" data-menu="Bibliographie" class="bloc-ac"><h2><i aria-hidden="true">📚</i>Bibliographie</h2><ul class="src">{"".join(f'<li><span><strong>[{i+1}]</strong> {t}. <a href="{u}" target="_blank" rel="noopener noreferrer">{html.escape(u)}</a>. Consultée le 23/11/2026.</span></li>' for i,(u,t) in enumerate(SOURCES))}</ul></section>

<section class="bilan" aria-label="Et ensuite">
  <h2>✅ Et ensuite ?</h2>
  <p>Tu as découvert comment une œuvre fait réfléchir sur la société sans le dire directement. Dans le cours, tu vas apprendre à ranger les connaissances sur <em>La Ferme des animaux</em> dans une base de données, puis à en faire un quiz.</p>
  <div class="suite"><span>La suite : <strong>le cours</strong></span><a class="hors-sites" href="cours.html">Ouvrir le cours →</a><span class="dans-sites">Clique sur « Cours » dans le menu du site</span></div>
</section>
</main>
</div>
<script src="unite.js"></script>
<script src="../../../commun/menus.js"></script>
</body>
</html>
"""
ecrire("activite-conceptuelle.html", act)
