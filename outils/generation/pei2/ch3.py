"""Chapitre 3 · Le CSS dans la balise style.  Depuis fr/pei2/sites-web : python3 ../../../outils/generation/pei2/ch3.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan, code, ecrire, atelier, tableau

DEPART = '''
<h1>Le coin des dessinateurs</h1>
<p>Bienvenue ! Ici, on partage nos dessins.</p>
<h2>Mon matériel préféré</h2>
<p>Un crayon HB, des feutres et beaucoup de patience.</p>

<style>
  body {
    background-color: #FFF8EC;
    font-family: Arial;
  }
  h1 {
    color: #204394;
    text-align: center;
  }
  h2 {
    color: #E07B12;
  }
  /* À toi : change les couleurs,
     agrandis les paragraphes (font-size: 20px;),
     puis centre aussi les h2. */
</style>
'''

PROPRIETES = tableau(["Propriété", "Ce qu'elle change", "Exemple"], [
    ["<code>color</code>", "la couleur du texte", "<code>color: navy;</code>"],
    ["<code>background-color</code>", "la couleur du fond", "<code>background-color: #FFF8EC;</code>"],
    ["<code>font-size</code>", "la taille des lettres", "<code>font-size: 20px;</code>"],
    ["<code>font-family</code>", "la police d'écriture", "<code>font-family: Georgia;</code>"],
    ["<code>text-align</code>", "l'alignement (left, center, right)", "<code>text-align: center;</code>"],
])

contenu = f'''
  <section id="commencer" data-menu="Pour commencer" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Pour commencer</p>
    <h2 id="t-accroche">Ta page est juste… mais elle est triste</h2>
    <p class="lead">Au chapitre 2, tu as écrit ce qu'il y a dans la page. Maintenant, tu vas choisir <strong>à quoi elle ressemble</strong> : couleurs, tailles, alignement. C'est le travail du <strong>CSS</strong>.</p>
  </section>

  <section id="essentiel" data-menu="L'essentiel" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> L'essentiel</p>
    <h2 id="t-essentiel">Une règle CSS = qui ? quoi ? comment ?</h2>
    <div class="anatomie" aria-label="Une règle CSS : le sélecteur h1, la propriété color, la valeur navy">
      <span><code>h1</code><small>QUI ? le sélecteur (les titres h1)</small></span>
      <span><code>{{ color:</code><small>QUOI ? la propriété (la couleur)</small></span>
      <span><code>navy;</code><small>COMMENT ? la valeur (bleu marine)</small></span>
      <span><code>}}</code><small>fin de la règle</small></span>
    </div>
    <p class="prose">On lit : « <em>tous les titres h1 seront écrits en bleu marine</em> ». N'oublie pas les deux-points <code>:</code> après la propriété et le point-virgule <code>;</code> à la fin.</p>
  </section>

  <section id="style" data-menu="Où l'écrire ?" data-niveau="2" class="bloc" aria-labelledby="t-style">
    <h3 id="t-style" style="font-size:1.35rem">Où l'écrire ? Dans la balise &lt;style&gt;</h3>
    <div class="duo">
      {code("""<style>
  h1 {
    color: navy;
    text-align: center;
  }
  p {
    font-size: 18px;
  }
</style>""")}
      <div class="prose" style="display:grid;gap:10px">
        <p>Toutes les règles CSS de la page se rangent dans <strong>une seule</strong> balise <code>&lt;style&gt;</code>.</p>
        <p>Une règle peut contenir plusieurs lignes : une ligne par propriété, chacune finit par <code>;</code>.</p>
      </div>
    </div>
  </section>

  <section id="proprietes" data-menu="5 propriétés utiles" data-niveau="2" class="bloc" aria-labelledby="t-prop">
    <h3 id="t-prop" style="font-size:1.35rem">5 propriétés pour commencer</h3>
    {PROPRIETES}
  </section>

  <section id="couleurs" data-menu="Les couleurs" data-niveau="2" class="bloc" aria-labelledby="t-coul">
    <h3 id="t-coul" style="font-size:1.35rem">Écrire une couleur</h3>
    <div class="ou-coller">
      <div><b>Avec un nom anglais</b><span><code>red</code>, <code>navy</code>, <code>orange</code>, <code>white</code>… Facile, mais peu de choix.</span></div>
      <div><b>Avec un code #</b><span><code>#204394</code> = le bleu de l'école. Des millions de couleurs ! Un sélecteur de couleur te donne le code.</span></div>
    </div>
    <p class="prose">💡 Choisis des couleurs bien <strong>contrastées</strong> : texte foncé sur fond clair, ou texte clair sur fond foncé. Tout le monde doit pouvoir lire.</p>
  </section>

  <section id="atelier" data-menu="Atelier : à toi" class="bloc" aria-labelledby="t-atelier">
    <p class="etiquette"><i>⌨️</i> Atelier</p>
    <h2 id="t-atelier">Habille la page</h2>
    <p>Le HTML est en haut, le CSS est dans <code>&lt;style&gt;</code> en bas. Change les valeurs et regarde le résultat.</p>
    {atelier("Habille ma page", DEPART, 440)}
    <p class="prose">🧯 Rien ne change ? Vérifie les <code>:</code>, les <code>;</code> et les accolades <code>{{ }}</code>.</p>
  </section>

  <section id="a-ecrire" data-menu="À écrire" class="bloc" aria-labelledby="t-ecrire">
    <p class="etiquette"><i>✏️</i> À écrire dans le cahier</p>
    <div class="cahier">
      <h3 id="t-ecrire">Le CSS</h3>
      <ul>
        <li>Le CSS décide <strong>à quoi ressemble</strong> la page. On l'écrit dans la balise <code>&lt;style&gt;</code>.</li>
        <li>Une règle : <code>sélecteur {{ propriété: valeur; }}</code> → qui ? quoi ? comment ?</li>
        <li><code>color</code> texte · <code>background-color</code> fond · <code>font-size</code> taille · <code>font-family</code> police · <code>text-align</code> alignement.</li>
      </ul>
    </div>
  </section>

  <section id="exercices" data-menu="Exercices sur le site" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Exercices sur le site</p>
    <h2 id="t-exos">À toi de jouer</h2>
    <p><span class="score"></span></p>
    <div class="exos-grille">
      <div class="exo" data-type="associer" data-options="color|background-color|font-size|text-align">
        <p class="q">Quelle propriété pour… ?</p>
        <ol>
          <li data-reponse="color">Écrire le texte en rouge</li>
          <li data-reponse="background-color">Mettre un fond jaune</li>
          <li data-reponse="font-size">Écrire plus gros</li>
          <li data-reponse="text-align">Centrer un titre</li>
        </ol>
      </div>
      <div class="exo" data-type="ordre" data-explication="Le sélecteur, l'accolade, la propriété, les deux-points, la valeur, le point-virgule, l'accolade.">
        <p class="q">Remets la règle dans l'ordre.</p>
        <ol>
          <li>h2</li>
          <li>{{</li>
          <li>color:</li>
          <li>orange;</li>
          <li>}}</li>
        </ol>
      </div>
      <div class="exo" data-type="qcm" data-explication="Il manque les deux-points entre color et navy.">
        <p class="q">Quelle règle contient une erreur ?</p>
        <div class="choix"><button>p {{ font-size: 20px; }}</button><button data-ok>p {{ color navy; }}</button><button>h1 {{ text-align: center; }}</button></div>
      </div>
      <div class="exo" data-type="vraifaux">
        <p class="q">Vrai ou faux ?</p>
        <ol>
          <li data-reponse="vrai" data-explication="Le sélecteur p vise tous les paragraphes de la page.">La règle <code>p {{ color: navy; }}</code> colore TOUS les paragraphes.</li>
          <li data-reponse="faux" data-explication="Le CSS change l'apparence, pas le contenu : le texte s'écrit dans le HTML.">Le CSS sert à écrire le texte des paragraphes.</li>
          <li data-reponse="vrai" data-explication="Un code # donne une couleur précise.">#204394 est une couleur.</li>
        </ol>
      </div>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Exercice dans le cahier" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>📓</i> Exercice dans le cahier</p>
    <h2 id="t-cahier">Les couleurs de ton site</h2>
    <div class="consigne">
      <ol>
        <li>Choisis 3 couleurs pour le site de ta passion : une principale, une d'accent, une de fond.</li>
        <li>Trouve leur code # avec un sélecteur de couleur (ou dans l'atelier).</li>
        <li>Écris 3 règles CSS qui les utilisent : pour <code>body</code>, <code>h1</code> et <code>h2</code>.</li>
        <li>Explique en une phrase pourquoi ces couleurs vont bien avec ta passion.</li>
      </ol>
    </div>
  </section>

  <section id="plus-loin" data-menu="Pour aller plus loin" class="bloc" aria-labelledby="t-loin">
    <p class="etiquette"><i>🚀</i> Pour aller plus loin</p>
    <details class="loin">
      <summary id="t-loin">Des polices plus originales</summary>
      <div class="dedans">
        <p>Tu peux donner plusieurs polices : si la première n'existe pas sur l'ordinateur, le navigateur prend la suivante.</p>
        {code("h1 { font-family: Georgia, serif; }")}
      </div>
    </details>
    <details class="loin">
      <summary>Pourquoi séparer le HTML et le CSS ?</summary>
      <div class="dedans">
        <p>Si tes 4 pages utilisent le même CSS, tu changes une couleur <strong>une seule fois</strong> et tout le site change. C'est plus rapide et le site reste cohérent.</p>
      </div>
    </details>
  </section>
{bilan([
    "écrire une règle CSS (sélecteur, propriété, valeur) ;",
    "utiliser color, background-color, font-size, font-family et text-align ;",
    "choisir des couleurs lisibles avec un code #."
  ], "le CSS s'écrit dans &lt;style&gt;. Une règle = qui ? { quoi : comment ; }")}
'''

ecrire("03-css.html", page("3. Le CSS dans la balise style", "Le CSS dans la balise <span>style</span>",
    "environ 1 h", contenu, partie="cours", chapitre=3))
