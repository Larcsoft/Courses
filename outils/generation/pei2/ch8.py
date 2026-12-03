"""Chapitre 8 · Concevoir un boîtier à partir de ce qu'il contient (la boîte à messages bienveillants).
Depuis fr/pei2/sites-web : python3 ../../../outils/generation/pei2/ch8.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan, ecrire, tableau

FONCTIONS = tableau(["La boîte doit…", "Pourquoi ?", "Une solution possible"], [
    ["📥 recevoir les messages", "chaque élève doit pouvoir glisser son papier", "une fente sur le dessus, un peu plus large que le papier plié"],
    ["🔒 garder les messages secrets", "personne ne doit lire ou reprendre un message", "une fente étroite et un couvercle que seul le professeur ouvre"],
    ["🙈 protéger l'auteur", "on écrit plus librement quand on n'est pas reconnu", "des papiers tous identiques, pas de nom à écrire"],
    ["📤 se vider facilement", "le professeur relève les messages chaque semaine", "un couvercle qui s'enlève, ou une trappe"],
    ["👀 être vue et comprise", "la classe doit savoir à quoi elle sert", "un titre et un décor sur la face avant"],
])

CALC = '''<div class="calc" id="calc">
  <div class="calc-champs">
    <label>Longueur du papier plié (mm)<input type="number" id="c-l" value="74" min="20" max="300"></label>
    <label>Largeur du papier plié (mm)<input type="number" id="c-w" value="52" min="20" max="300"></label>
    <label>Hauteur de la pile de messages (mm)<input type="number" id="c-h" value="80" min="10" max="300"></label>
    <label>Jeu autour du contenu (mm)<input type="number" id="c-j" value="5" min="0" max="30"></label>
    <label>Épaisseur des parois (mm)<input type="number" id="c-e" value="3" min="1" max="10"></label>
  </div>
  <div class="calc-res" aria-live="polite">
    <p><b>Intérieur</b> <span id="r-in"></span></p>
    <p><b>Extérieur</b> <span id="r-out"></span></p>
    <p><b>Fente</b> <span id="r-fente"></span></p>
  </div>
</div>
<script>
(function(){
  function v(id){ return Math.max(0, parseFloat(document.getElementById(id).value) || 0); }
  function maj(){
    var l=v("c-l"), w=v("c-w"), h=v("c-h"), j=v("c-j"), e=v("c-e");
    var il=l+2*j, iw=w+2*j, ih=h+j;
    document.getElementById("r-in").textContent = il+" × "+iw+" × "+ih+" mm (longueur × largeur × hauteur)";
    document.getElementById("r-out").textContent = (il+2*e)+" × "+(iw+2*e)+" × "+(ih+2*e)+" mm";
    document.getElementById("r-fente").textContent = (l+4)+" × 5 mm (le papier plié + 2 mm de chaque côté)";
  }
  document.querySelectorAll("#calc input").forEach(function(i){ i.addEventListener("input", maj); }); maj();
})();
</script>'''

contenu = f'''
  <section id="commencer" data-menu="Pour commencer" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Pour commencer</p>
    <h2 id="t-accroche">Une boîte à messages bienveillants pour la classe</h2>
    <p class="lead">Ton site a une page « Messages ». D'où viennent ces messages ? D'une vraie <strong>boîte</strong>, posée dans la classe : chacun peut y glisser un mot gentil, sans signer. Chaque semaine, on choisit les plus beaux messages et on les met sur le site.</p>
    <p>Cette boîte, c'est toi qui vas la concevoir. Et pour bien concevoir une boîte, on ne commence pas par sa forme : on commence par <strong>ce qu'elle contient</strong>.</p>
  </section>

  <section id="essentiel" data-menu="L'essentiel" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> L'essentiel</p>
    <h2 id="t-essentiel">Du contenu au boîtier, en 4 étapes</h2>
    <ol class="mode-emploi">
      <li><b>J'observe le contenu</b>Qu'est-ce qui va dedans ? Combien ? Quelle taille ?</li>
      <li><b>Je liste les fonctions</b>Ce que la boîte doit faire pour ses utilisateurs.</li>
      <li><b>Je calcule les dimensions</b>Le contenu + un jeu + l'épaisseur des parois.</li>
      <li><b>Je dessine et je côte</b>Un croquis avec toutes les mesures, prêt pour Tinkercad.</li>
    </ol>
  </section>

  <section id="contenu" data-menu="Le contenu" data-niveau="2" class="bloc" aria-labelledby="t-contenu">
    <h3 id="t-contenu" style="font-size:1.35rem">1 · Ce que la boîte contient</h3>
    <p>Le contenu, ce sont des <strong>petits papiers</strong> tous identiques, pliés en deux. Par exemple, une feuille A4 coupée en 8 donne des papiers de 105 × 74 mm ; pliés en deux, ils mesurent <strong>74 × 52 mm</strong>.</p>
    <ul class="prose" style="display:grid;gap:6px">
      <li><strong>Combien ?</strong> Une classe de 30 élèves, un message chacun par semaine, pendant 3 semaines : 90 papiers.</li>
      <li><strong>Quelle hauteur ?</strong> Mesure une pile de 10 papiers pliés, puis multiplie : c'est la hauteur de la pile de messages.</li>
    </ul>
  </section>

  <section id="fonctions" data-menu="Les fonctions" data-niveau="2" class="bloc" aria-labelledby="t-fonctions">
    <h3 id="t-fonctions" style="font-size:1.35rem">2 · Ce que la boîte doit faire</h3>
    <p>Une <strong>fonction</strong>, c'est un service rendu à quelqu'un. Chaque fonction donne une idée de solution :</p>
    {FONCTIONS}
  </section>

  <section id="dimensions" data-menu="Les dimensions" data-niveau="2" class="bloc" aria-labelledby="t-dim">
    <h3 id="t-dim" style="font-size:1.35rem">3 · Calculer les dimensions</h3>
    <div class="duo">
      <div class="prose" style="display:grid;gap:8px">
        <p><strong>Intérieur</strong> = le contenu + un <strong>jeu</strong> (un peu d'espace) de chaque côté, pour que les papiers ne coincent pas.</p>
        <p><strong>Extérieur</strong> = l'intérieur + l'<strong>épaisseur des parois</strong> des deux côtés.</p>
        <p><strong>La fente</strong> = un peu plus longue que le papier plié, et assez étroite pour qu'on ne puisse pas y passer les doigts.</p>
      </div>
      <div class="boite-schema" aria-label="La paroi entoure le jeu, qui entoure le contenu">
        <div class="b" data-nom="paroi (3 mm)">
          <div class="p" data-nom="jeu (5 mm)">
            <div class="c">le contenu : la pile de papiers</div>
          </div>
        </div>
      </div>
    </div>
    <p>Change les valeurs : l'outil calcule les dimensions de ta boîte.</p>
    {CALC}
  </section>

  <section id="croquis" data-menu="Le croquis coté" data-niveau="2" class="bloc" aria-labelledby="t-croquis">
    <h3 id="t-croquis" style="font-size:1.35rem">4 · Le croquis coté</h3>
    <p>Un croquis <strong>coté</strong> porte toutes les mesures (les <strong>cotes</strong>), en millimètres. Dessine ta boîte en perspective, puis vue de dessus, et note :</p>
    <ul class="prose" style="display:grid;gap:6px">
      <li>la longueur, la largeur et la hauteur extérieures ;</li>
      <li>l'épaisseur des parois ;</li>
      <li>la place et les dimensions de la fente ;</li>
      <li>comment on ouvre la boîte (couvercle, trappe) ;</li>
      <li>le décor : titre, couleurs, motif.</li>
    </ul>
    <p>Au chapitre 9, ce croquis te servira de plan pour modéliser ta boîte en 3D sur Tinkercad.</p>
  </section>

  <section id="a-ecrire" data-menu="À écrire" class="bloc" aria-labelledby="t-ecrire">
    <p class="etiquette"><i>✏️</i> À écrire dans le cahier</p>
    <div class="cahier">
      <h3 id="t-ecrire">Concevoir un boîtier</h3>
      <ul>
        <li>On conçoit un boîtier <strong>à partir de ce qu'il contient</strong> : quoi, combien, quelle taille.</li>
        <li>Une <strong>fonction</strong> est un service rendu ; chaque fonction donne une idée de solution.</li>
        <li>Intérieur = contenu + <strong>jeu</strong>. Extérieur = intérieur + <strong>parois</strong>.</li>
        <li>Un croquis <strong>coté</strong> porte toutes les mesures en millimètres.</li>
      </ul>
    </div>
  </section>

  <section id="exercices" data-menu="Exercices sur le site" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Exercices sur le site</p>
    <h2 id="t-exos">À toi de jouer</h2>
    <p><span class="score"></span></p>
    <div class="exos-grille">
      <div class="exo" data-type="associer" data-options="une fente étroite|un couvercle qui s'enlève|un titre sur la face avant|des papiers tous identiques">
        <p class="q">Quelle solution pour chaque fonction ?</p>
        <ol>
          <li data-reponse="une fente étroite">Personne ne peut reprendre un message.</li>
          <li data-reponse="un couvercle qui s'enlève">Le professeur relève les messages.</li>
          <li data-reponse="un titre sur la face avant">La classe sait à quoi sert la boîte.</li>
          <li data-reponse="des papiers tous identiques">On ne reconnaît pas l'auteur.</li>
        </ol>
      </div>
      <div class="exo" data-type="qcm" data-explication="80 + 2 × 5 = 90 mm à l'intérieur, puis 90 + 2 × 3 = 96 mm à l'extérieur.">
        <p class="q">Le contenu mesure 80 mm. Jeu : 5 mm de chaque côté. Parois : 3 mm. Quelle est la mesure extérieure ?</p>
        <div class="choix"><button>83 mm</button><button>88 mm</button><button data-ok>96 mm</button><button>100 mm</button></div>
      </div>
      <div class="exo" data-type="ordre" data-explication="On part du contenu, on en déduit les fonctions, puis les dimensions, et enfin le croquis.">
        <p class="q">Remets la démarche dans l'ordre.</p>
        <ol>
          <li>J'observe ce que la boîte contient.</li>
          <li>Je liste ce que la boîte doit faire.</li>
          <li>Je calcule les dimensions.</li>
          <li>Je dessine le croquis coté.</li>
        </ol>
      </div>
      <div class="exo" data-type="vraifaux">
        <p class="q">Vrai ou faux ?</p>
        <ol>
          <li data-reponse="faux" data-explication="On commence par le contenu : c'est lui qui décide de la taille.">On choisit d'abord une jolie forme, puis on voit ce qui rentre dedans.</li>
          <li data-reponse="vrai" data-explication="Sans jeu, les papiers coincent.">Le jeu évite que les papiers coincent.</li>
          <li data-reponse="vrai" data-explication="Les cotes sont les mesures écrites sur le croquis.">Sur un croquis coté, les mesures sont en millimètres.</li>
        </ol>
      </div>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Exercice dans le cahier" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>📓</i> Exercice dans le cahier</p>
    <h2 id="t-cahier">Ma boîte à messages</h2>
    <div class="consigne">
      <ol>
        <li>Mesure un papier plié et une pile de 10 papiers. Calcule la hauteur pour 90 messages.</li>
        <li>Recopie le tableau des fonctions et ajoute <strong>ta</strong> solution pour chaque ligne.</li>
        <li>Calcule les dimensions intérieures et extérieures de ta boîte (avec l'outil ou à la main).</li>
        <li>Dessine ta boîte en perspective et vue de dessus, avec toutes les cotes et le décor.</li>
      </ol>
    </div>
  </section>

  <section id="plus-loin" data-menu="Pour aller plus loin" class="bloc" aria-labelledby="t-loin">
    <p class="etiquette"><i>🚀</i> Pour aller plus loin</p>
    <details class="loin">
      <summary id="t-loin">La boîte et le site, un seul projet</summary>
      <div class="dedans"><p>Ajoute sur la page « Messages » de ton site une phrase qui explique la boîte : où elle est, comment l'utiliser, et que les messages sont anonymes. Le site et l'objet se répondent.</p></div>
    </details>
    <details class="loin">
      <summary>Un patron en carton</summary>
      <div class="dedans"><p>Avant l'impression 3D, fabrique ta boîte en carton : dessine son <strong>patron</strong> (la boîte dépliée à plat), découpe, plie et colle. Tu vérifies ainsi tes dimensions avec de vrais papiers.</p></div>
    </details>
  </section>
{bilan([
    "partir de ce que contient un boîtier pour le concevoir ;",
    "lister les fonctions de la boîte et une solution pour chacune ;",
    "calculer les dimensions avec le jeu et l'épaisseur des parois ;",
    "dessiner un croquis coté."
  ], "on conçoit une boîte à partir de ce qu'elle contient. Intérieur = contenu + jeu ; extérieur = intérieur + parois.")}
'''

STYLE = """
.calc{background:var(--surface);border-radius:var(--r);box-shadow:var(--ombre);padding:16px;display:grid;gap:14px;max-width:900px}
.calc-champs{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px}
.calc label{display:grid;gap:4px;font-weight:600;font-size:.92rem}
.calc input{font:inherit;padding:.4rem .6rem;border-radius:8px;border:1.5px solid #C9CFDB;width:100%;box-sizing:border-box}
.calc-res{background:var(--accent-soft);border-left:5px solid var(--accent);border-radius:0 var(--r) var(--r) 0;padding:10px 16px;display:grid;gap:4px}
.calc-res p{margin:0}.calc-res b{display:inline-block;min-width:6.5em}
"""

ecrire("08-boitier.html", page("8. Concevoir un boîtier à partir de ce qu'il contient",
    "Concevoir un boîtier à partir de <span>ce qu'il contient</span>", "environ 1 h", contenu,
    partie="cours", chapitre=8, css_extra=("boite-composants.css",), style=STYLE))
