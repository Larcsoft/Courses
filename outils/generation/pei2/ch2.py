"""Chapitre 2 · Les balises HTML.  Depuis fr/pei2/sites-web : python3 ../../../outils/generation/pei2/ch2.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan, code, ecrire, atelier, tableau

DEPART = '''
<h1>Le coin des dessinateurs</h1>
<p>Bienvenue ! Ici, on partage nos dessins.</p>

<h2>Mon matériel préféré</h2>
<ul>
  <li>Un crayon HB</li>
  <li>Des feutres</li>
</ul>

<img src="composants/images/crayons.svg" alt="Des crayons de couleur" width="300">

<p>Va voir <a href="https://fr.wikipedia.org/wiki/Dessin">la page Dessin</a>.</p>

<!-- À toi : ajoute un 3e élément à la liste,
     mets « partage » en gras avec <strong>,
     puis ajoute un titre <h2> et un paragraphe sur TA passion. -->
'''

BALISES = tableau(["Balise", "Sert à", "Exemple"], [
    ["<code>&lt;h1&gt;</code>", "le grand titre de la page (un seul)", "<code>&lt;h1&gt;Mon site&lt;/h1&gt;</code>"],
    ["<code>&lt;h2&gt;</code>", "un sous-titre", "<code>&lt;h2&gt;Mes dessins&lt;/h2&gt;</code>"],
    ["<code>&lt;p&gt;</code>", "un paragraphe de texte", "<code>&lt;p&gt;Bonjour !&lt;/p&gt;</code>"],
    ["<code>&lt;strong&gt;</code>", "un mot important (en gras)", "<code>&lt;strong&gt;super&lt;/strong&gt;</code>"],
    ["<code>&lt;ul&gt;</code> + <code>&lt;li&gt;</code>", "une liste à puces, et chaque élément", "<code>&lt;ul&gt;&lt;li&gt;Feutres&lt;/li&gt;&lt;/ul&gt;</code>"],
    ["<code>&lt;a href=\"…\"&gt;</code>", "un lien vers une autre page", "<code>&lt;a href=\"regles.html\"&gt;Nos règles&lt;/a&gt;</code>"],
    ["<code>&lt;img src=\"…\" alt=\"…\"&gt;</code>", "une image (pas de balise fermante)", "<code>&lt;img src=\"chat.png\" alt=\"Mon chat\"&gt;</code>"],
])

contenu = f'''
  <section id="commencer" data-menu="Pour commencer" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Pour commencer</p>
    <h2 id="t-accroche">Comment le navigateur sait-il ce qui est un titre ?</h2>
    <p class="lead">Dans un fichier HTML, chaque morceau de la page porte une <strong>étiquette</strong>. Le navigateur lit ces étiquettes pour savoir : ceci est un titre, ceci est une image, ceci est un lien.</p>
  </section>

  <section id="essentiel" data-menu="L'essentiel" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> L'essentiel</p>
    <h2 id="t-essentiel">Une balise, c'est une étiquette</h2>
    <p>Une <strong>balise</strong> s'écrit entre <code>&lt;</code> et <code>&gt;</code>. Elle s'ouvre, puis se ferme avec une barre <code>/</code>. Le texte est entre les deux.</p>
    <div class="anatomie" aria-label="Balise ouvrante, contenu, balise fermante">
      <span><code>&lt;h1&gt;</code><small>balise ouvrante</small></span>
      <span><code>Le coin des dessinateurs</code><small>le contenu</small></span>
      <span><code>&lt;/h1&gt;</code><small>balise fermante (avec /)</small></span>
    </div>
  </section>

  <section id="sept-balises" data-menu="7 balises utiles" data-niveau="2" class="bloc" aria-labelledby="t-sept">
    <h3 id="t-sept" style="font-size:1.35rem">7 balises suffisent pour commencer</h3>
    {BALISES}
  </section>

  <section id="attributs" data-menu="Les attributs" data-niveau="2" class="bloc" aria-labelledby="t-attr">
    <h3 id="t-attr" style="font-size:1.35rem">Les attributs : des précisions dans la balise</h3>
    <p>Certaines balises ont besoin d'une précision : <em>où</em> mène le lien, <em>quelle</em> image afficher. On l'écrit dans la balise ouvrante : <code>nom="valeur"</code>.</p>
    <div class="anatomie" aria-label="Balise img avec les attributs src et alt">
      <span><code>&lt;img</code><small>la balise</small></span>
      <span><code>src="chat.png"</code><small>le fichier de l'image</small></span>
      <span><code>alt="Mon chat roux"</code><small>la description de l'image</small></span>
      <span><code>&gt;</code><small>fin (pas de &lt;/img&gt;)</small></span>
    </div>
    <p class="prose">💡 Le texte <code>alt</code> est lu à voix haute aux personnes aveugles, et s'affiche si l'image ne charge pas. <strong>Un site accueillant décrit toujours ses images.</strong></p>
  </section>

  <section id="atelier" data-menu="Atelier : à toi" class="bloc" aria-labelledby="t-atelier">
    <p class="etiquette"><i>⌨️</i> Atelier</p>
    <h2 id="t-atelier">Complète la page</h2>
    <p>Modifie le code à gauche : la page à droite change toute seule. Suis les consignes écrites en gris dans le code.</p>
    {atelier("Ma première page", DEPART, 420)}
    <p class="prose">🧯 Une erreur ? Vérifie que chaque balise ouverte est bien fermée. Le bouton « Recommencer » remet le code de départ.</p>
  </section>

  <section id="a-ecrire" data-menu="À écrire" class="bloc" aria-labelledby="t-ecrire">
    <p class="etiquette"><i>✏️</i> À écrire dans le cahier</p>
    <div class="cahier">
      <h3 id="t-ecrire">Les balises HTML</h3>
      <ul>
        <li>Une <strong>balise</strong> est une étiquette : <code>&lt;p&gt;</code> ouvre, <code>&lt;/p&gt;</code> ferme.</li>
        <li><code>h1</code> titre · <code>h2</code> sous-titre · <code>p</code> paragraphe · <code>ul/li</code> liste · <code>a</code> lien · <code>img</code> image · <code>strong</code> important.</li>
        <li>Un <strong>attribut</strong> donne une précision : <code>href</code> (où mène le lien), <code>src</code> (le fichier), <code>alt</code> (la description de l'image).</li>
      </ul>
    </div>
  </section>

  <section id="exercices" data-menu="Exercices sur le site" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Exercices sur le site</p>
    <h2 id="t-exos">À toi de jouer</h2>
    <p><span class="score"></span></p>
    <div class="exos-grille">
      <div class="exo" data-type="associer" data-options="&lt;h1&gt;|&lt;p&gt;|&lt;a&gt;|&lt;img&gt;|&lt;li&gt;">
        <p class="q">Quelle balise pour… ?</p>
        <ol>
          <li data-reponse="&lt;h1&gt;">Le grand titre de la page</li>
          <li data-reponse="&lt;p&gt;">Un paragraphe de présentation</li>
          <li data-reponse="&lt;a&gt;">Un lien vers la page « Messages »</li>
          <li data-reponse="&lt;img&gt;">La photo de ma maquette</li>
          <li data-reponse="&lt;li&gt;">Un élément d'une liste</li>
        </ol>
      </div>
      <div class="exo" data-type="qcm" data-explication="La balise fermante reprend le même nom, avec une barre / devant.">
        <p class="q">Comment ferme-t-on <code>&lt;h2&gt;</code> ?</p>
        <div class="choix"><button>&lt;h2/&gt;</button><button data-ok>&lt;/h2&gt;</button><button>&lt;end h2&gt;</button></div>
      </div>
      <div class="exo" data-type="qcm" data-explication="alt décrit l'image : utile aux personnes aveugles et si l'image ne s'affiche pas.">
        <p class="q">À quoi sert <code>alt="Mon chat roux"</code> ?</p>
        <div class="choix"><button>À changer la taille de l'image</button><button data-ok>À décrire l'image avec des mots</button><button>À mettre un lien sur l'image</button></div>
      </div>
      <div class="exo" data-type="vraifaux">
        <p class="q">Vrai ou faux ?</p>
        <ol>
          <li data-reponse="faux" data-explication="Une seule balise h1 par page : c'est LE titre. Pour les autres titres, on utilise h2.">On peut mettre cinq <code>&lt;h1&gt;</code> dans une page.</li>
          <li data-reponse="vrai" data-explication="href dit où mène le lien.">Dans <code>&lt;a href="regles.html"&gt;</code>, href est un attribut.</li>
          <li data-reponse="vrai" data-explication="img n'a pas de contenu : tout est dans ses attributs.">La balise <code>&lt;img&gt;</code> n'a pas de balise fermante.</li>
        </ol>
      </div>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Exercice dans le cahier" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>📓</i> Exercice dans le cahier</p>
    <h2 id="t-cahier">Écris le HTML à la main</h2>
    <div class="consigne">
      <p>Écris le code HTML d'une petite fiche sur ta passion :</p>
      <ol>
        <li>un titre <code>h1</code> avec le nom de ta passion ;</li>
        <li>un paragraphe qui explique pourquoi tu aimes ça ;</li>
        <li>une liste de 3 choses dont tu as besoin ;</li>
        <li>une image (invente le nom du fichier) avec un bon texte <code>alt</code>.</li>
      </ol>
      <p>Puis vérifie : chaque balise ouverte est-elle fermée ? Recopie ton code dans l'atelier pour le tester.</p>
    </div>
  </section>

  <section id="plus-loin" data-menu="Pour aller plus loin" class="bloc" aria-labelledby="t-loin">
    <p class="etiquette"><i>🚀</i> Pour aller plus loin</p>
    <details class="loin">
      <summary id="t-loin">Le squelette d'une page complète</summary>
      <div class="dedans">
        <p>Une vraie page HTML range tout dans deux parties : <code>head</code> (les réglages, invisibles) et <code>body</code> (ce qu'on voit).</p>
        {code("""<!doctype html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <title>Le coin des dessinateurs</title>
</head>
<body>
  <h1>Le coin des dessinateurs</h1>
</body>
</html>""")}
        <p>Bonne nouvelle : les composants du chapitre 5 sont déjà rangés dans ce squelette.</p>
      </div>
    </details>
    <details class="loin">
      <summary>Les commentaires</summary>
      <div class="dedans">
        <p>Ce qui est écrit entre <code>&lt;!--</code> et <code>--&gt;</code> ne s'affiche pas. C'est une note pour toi ou pour un camarade.</p>
        {code("<!-- Ici : le menu de mon site -->")}
      </div>
    </details>
  </section>
{bilan([
    "reconnaître une balise ouvrante et une balise fermante ;",
    "utiliser h1, h2, p, ul/li, a, img et strong ;",
    "décrire une image avec alt."
  ], "une balise s'ouvre et se ferme. Les attributs (href, src, alt) donnent des précisions.")}
'''

ecrire("02-html.html", page("2. Les balises HTML", "Les balises <span>HTML</span>",
    "environ 1 h", contenu, partie="cours", chapitre=2))
