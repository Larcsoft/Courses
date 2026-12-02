"""Chapitre 6 · Un site de plusieurs pages.  Depuis fr/pei2/sites-web : python3 ../../../outils/generation/pei2/ch6.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan, code, ecrire, atelier, tableau

MENU_ACCUEIL = '''<nav class="menu">
  <a href="accueil.html" class="ici">Accueil</a>
  <a href="passion.html">Ma passion</a>
  <a href="regles.html">Nos règles</a>
  <a href="messages.html">Messages</a>
</nav>'''

MENU_PASSION = '''<nav class="menu">
  <a href="accueil.html">Accueil</a>
  <a href="passion.html" class="ici">Ma passion</a>
  <a href="regles.html">Nos règles</a>
  <a href="messages.html">Messages</a>
</nav>'''

DEPART = '''
<nav class="menu">
  <a href="accueil.html" class="ici">Accueil</a>
  <a href="passion.html">Ma passion</a>
  <!-- À toi : ajoute les liens vers regles.html et messages.html -->
</nav>

<h1>Bienvenue au coin des dessinateurs</h1>
<p>Ici, on partage nos dessins et nos astuces.</p>

<style>
  body { font-family: Arial; margin: 0; }
  .menu { background: #204394; padding: 10px; text-align: center; }
  .menu a { color: white; text-decoration: none; padding: 8px 14px; border-radius: 8px; }
  .menu a.ici { background: white; color: #204394; font-weight: bold; }
  h1, p { padding: 0 16px; }
</style>
'''

NOMS = tableau(["✅ Bon nom", "❌ À éviter", "Pourquoi"], [
    ["<code>regles.html</code>", "<code>Nos Règles.html</code>", "pas d'espace, pas d'accent, pas de majuscule"],
    ["<code>ma-passion.html</code>", "<code>ma passion.html</code>", "un tiret <code>-</code> à la place de l'espace"],
    ["<code>dessin.png</code>", "<code>Dessin.PNG</code>", "le serveur voit une différence entre <code>D</code> et <code>d</code>"],
])

contenu = f'''
  <section id="commencer" data-menu="Pour commencer" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Pour commencer</p>
    <h2 id="t-accroche">Une page, c'est bien. Quatre pages reliées, c'est un site.</h2>
    <p class="lead">Au chapitre 1, tu as vu le plan de ton futur site : un accueil et trois pages. Aujourd'hui, tu fabriques ces 4 fichiers et tu les relies avec un menu, pour qu'on puisse passer de l'un à l'autre.</p>
    <div class="arbre" aria-label="Plan du site : Accueil, puis Ma passion, Nos règles et Messages">
      <span class="arbre-racine">🏠 accueil.html</span>
      <div class="arbre-branches"><span>🎨 passion.html</span><span>🤝 regles.html</span><span>💛 messages.html</span></div>
    </div>
  </section>

  <section id="essentiel" data-menu="L'essentiel" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> L'essentiel</p>
    <h2 id="t-essentiel">Un dossier, des fichiers, des liens</h2>
    <div class="duo">
      <div class="prose" style="display:grid;gap:10px">
        <p><strong>1. Un seul dossier.</strong> Toutes les pages et toutes les images vont dans le même dossier, par exemple <code>mon-site</code>.</p>
        <p><strong>2. Une page = un fichier.</strong> <code>accueil.html</code>, <code>passion.html</code>, <code>regles.html</code>, <code>messages.html</code>.</p>
        <p><strong>3. Des liens par le nom du fichier.</strong> Comme les fichiers sont dans le même dossier, le lien donne juste le nom : <code>&lt;a href="regles.html"&gt;</code>.</p>
      </div>
      <pre class="code" aria-label="Contenu du dossier mon-site"><code>📁 mon-site
   📄 accueil.html
   📄 passion.html
   📄 regles.html
   📄 messages.html
   🖼️ dessin.png</code></pre>
    </div>
  </section>

  <section id="menu" data-menu="Le même menu partout" data-niveau="2" class="bloc" aria-labelledby="t-menu">
    <h3 id="t-menu" style="font-size:1.35rem">Le même menu sur chaque page</h3>
    <p>Le visiteur doit pouvoir aller partout, depuis n'importe quelle page. On copie donc <strong>le même menu</strong> en haut des 4 fichiers. Une seule chose change : la classe <code>ici</code>, qui montre sur quelle page on se trouve.</p>
    <div class="duo">
      <div><p><strong>Dans accueil.html</strong></p>{code(MENU_ACCUEIL)}</div>
      <div><p><strong>Dans passion.html</strong></p>{code(MENU_PASSION)}</div>
    </div>
    <p class="prose">🧯 Si tu modifies le menu (une page en plus, un nom changé), modifie-le dans <strong>les 4 fichiers</strong>. Sinon, certaines pages auront un menu différent.</p>
  </section>

  <section id="noms" data-menu="Bien nommer ses fichiers" data-niveau="2" class="bloc" aria-labelledby="t-noms">
    <h3 id="t-noms" style="font-size:1.35rem">Bien nommer ses fichiers</h3>
    <p>Sur ton ordinateur, un nom avec des espaces ou des accents marche souvent. Une fois le site publié sur un serveur, il casse souvent les liens. Prends tout de suite les bonnes habitudes : <strong>minuscules, pas d'espace, pas d'accent</strong>.</p>
    {NOMS}
  </section>

  <section id="atelier" data-menu="Atelier : à toi" class="bloc" aria-labelledby="t-atelier">
    <p class="etiquette"><i>⌨️</i> Atelier</p>
    <h2 id="t-atelier">Complète le menu de l'accueil</h2>
    <p>Ajoute les deux liens qui manquent, vers <code>regles.html</code> et <code>messages.html</code>. Les autres pages n'existent pas encore : ne clique pas sur les liens, regarde seulement si le menu a bien 4 boutons.</p>
    {atelier("Mon menu", DEPART, 380)}
  </section>

  <section id="fabriquer" data-menu="Fabriquer les 4 pages" data-niveau="2" class="bloc" aria-labelledby="t-fab">
    <h3 id="t-fab" style="font-size:1.35rem">Fabriquer les 4 pages de ton site</h3>
    <ol class="mode-emploi">
      <li><b>Je fais l'accueil</b>Dans l'<a href="editeur.html">éditeur</a>, j'assemble l'en-tête, le menu et le pied de page. Je copie ma page et je l'enregistre sous <code>accueil.html</code> dans mon dossier <code>mon-site</code>.</li>
      <li><b>Je fais une copie pour chaque page</b>Dans VS Code, je copie <code>accueil.html</code> trois fois et je renomme les copies <code>passion.html</code>, <code>regles.html</code>, <code>messages.html</code>.</li>
      <li><b>Je change le contenu</b>Dans chaque page, je garde l'en-tête, le menu et le pied ; je remplace le milieu, et je déplace <code>class="ici"</code> sur le bon lien.</li>
      <li><b>Je teste tous les liens</b>J'ouvre l'accueil avec Live Server et je clique sur chaque bouton du menu, depuis chaque page.</li>
    </ol>
  </section>

  <section id="a-ecrire" data-menu="À écrire" class="bloc" aria-labelledby="t-ecrire">
    <p class="etiquette"><i>✏️</i> À écrire dans le cahier</p>
    <div class="cahier">
      <h3 id="t-ecrire">Un site de plusieurs pages</h3>
      <ul>
        <li>Toutes les pages et les images d'un site vont dans <strong>un seul dossier</strong>.</li>
        <li>Un lien vers une page du même dossier donne juste son nom : <code>&lt;a href="regles.html"&gt;</code>.</li>
        <li>Le <strong>même menu</strong> est copié sur chaque page ; <code>class="ici"</code> montre la page où l'on est.</li>
        <li>Noms de fichiers : <strong>minuscules, pas d'espace, pas d'accent</strong>.</li>
      </ul>
    </div>
  </section>

  <section id="exercices" data-menu="Exercices sur le site" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Exercices sur le site</p>
    <h2 id="t-exos">À toi de jouer</h2>
    <p><span class="score"></span></p>
    <div class="exos-grille">
      <div class="exo" data-type="qcm" data-explication="Pas d'espace, pas d'accent, pas de majuscule.">
        <p class="q">Quel nom de fichier est le meilleur ?</p>
        <div class="choix"><button>Mes Dessins.html</button><button>mes_dessins préférés.html</button><button data-ok>mes-dessins.html</button><button>MesDessins.HTML</button></div>
      </div>
      <div class="exo" data-type="qcm" data-explication="Les deux fichiers sont dans le même dossier : le nom du fichier suffit.">
        <p class="q">Sur l'accueil, Sami veut un lien vers sa page <code>messages.html</code>, rangée dans le même dossier. Il écrit :</p>
        <div class="choix"><button data-ok>&lt;a href="messages.html"&gt;Messages&lt;/a&gt;</button><button>&lt;a href="Messages"&gt;Messages&lt;/a&gt;</button><button>&lt;a&gt;messages.html&lt;/a&gt;</button></div>
      </div>
      <div class="exo" data-type="vraifaux">
        <p class="q">Vrai ou faux ?</p>
        <ol>
          <li data-reponse="vrai" data-explication="Une page = un fichier HTML.">Un site de 4 pages a 4 fichiers HTML.</li>
          <li data-reponse="faux" data-explication="Le menu doit être sur chaque page, sinon on est bloqué sur une page.">Le menu suffit sur la page d'accueil.</li>
          <li data-reponse="vrai" data-explication="Seul class=&quot;ici&quot; change de place.">Sur la page « Nos règles », c'est le lien « Nos règles » qui porte la classe ici.</li>
        </ol>
      </div>
      <div class="exo" data-type="ordre" data-explication="On fait une page modèle, on la copie, on change le contenu, puis on teste.">
        <p class="q">Remets dans l'ordre pour fabriquer ton site.</p>
        <ol>
          <li>Je fabrique accueil.html avec l'en-tête, le menu et le pied.</li>
          <li>Je copie accueil.html et je renomme les copies.</li>
          <li>Je change le contenu et la classe ici dans chaque page.</li>
          <li>Je clique sur tous les liens pour vérifier.</li>
        </ol>
      </div>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Exercice dans le cahier" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>📓</i> Exercice dans le cahier</p>
    <h2 id="t-cahier">Le plan de mon site</h2>
    <div class="consigne">
      <ol>
        <li>Dessine le plan de <strong>ton</strong> site : l'accueil en haut, les autres pages en dessous, reliées par des traits.</li>
        <li>Sous chaque page, écris le nom de son fichier (minuscules, pas d'espace, pas d'accent).</li>
        <li>Pour chaque page, écris en une phrase ce qu'on y trouvera.</li>
      </ol>
    </div>
  </section>

  <section id="plus-loin" data-menu="Pour aller plus loin" class="bloc" aria-labelledby="t-loin">
    <p class="etiquette"><i>🚀</i> Pour aller plus loin</p>
    <details class="loin">
      <summary id="t-loin">Ranger les images dans un sous-dossier</summary>
      <div class="dedans">
        <p>Quand il y a beaucoup d'images, on les range dans un dossier <code>images</code>, à l'intérieur de <code>mon-site</code>. Le chemin contient alors le nom du dossier :</p>
        {code('<img src="images/dessin.png" alt="Mon dessin de chat">')}
      </div>
    </details>
    <details class="loin">
      <summary>Un lien vers un autre site</summary>
      <div class="dedans">
        <p>Pour un site qui n'est pas le tien, on donne l'adresse complète, et on peut l'ouvrir dans un nouvel onglet :</p>
        {code('<a href="https://fr.wikipedia.org/wiki/Dessin" target="_blank">Le dessin sur Wikipédia</a>')}
      </div>
    </details>
  </section>
{bilan([
    "ranger toutes les pages de mon site dans un seul dossier ;",
    "relier mes pages avec un lien href vers le nom du fichier ;",
    "mettre le même menu sur chaque page et déplacer la classe ici ;",
    "donner de bons noms à mes fichiers."
  ], "un site = un dossier de pages reliées par le même menu. Noms de fichiers : minuscules, pas d'espace, pas d'accent.")}
'''

ecrire("06-plusieurs-pages.html", page("6. Un site de plusieurs pages", "Un site de plusieurs <span>pages</span>",
    "environ 1 h", contenu, partie="cours", chapitre=6, css_extra=("boite-composants.css",)))
