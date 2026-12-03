"""Chapitre 4 · Les boîtes et les classes.  Depuis fr/pei2/sites-web : python3 ../../../outils/generation/pei2/ch4.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan, code, ecrire, atelier, tableau

DEPART = '''
<h1>Mes techniques de dessin</h1>

<div class="carte">
  <h2>✏️ Le crayon</h2>
  <p>Pour les croquis rapides.</p>
</div>

<div class="carte">
  <h2>🖌️ L'aquarelle</h2>
  <p>Des couleurs douces et transparentes.</p>
</div>

<p>Ce paragraphe n'est pas une carte.</p>

<style>
  body {
    background-color: #F4F6FA;
    font-family: Arial;
  }
  .carte {
    background-color: white;
    padding: 16px;
    border: 3px solid #204394;
    margin: 12px;
  }
  /* À toi : arrondis les coins (border-radius: 16px;),
     ajoute une ombre (box-shadow: 0 4px 12px #0003;),
     puis fabrique une 3e carte dans le HTML. */
</style>
'''

PROPRIETES = tableau(["Propriété", "Ce qu'elle change", "Exemple"], [
    ["<code>padding</code>", "l'espace <strong>dans</strong> la boîte, autour du texte", "<code>padding: 16px;</code>"],
    ["<code>border</code>", "le cadre : épaisseur, style, couleur", "<code>border: 3px solid navy;</code>"],
    ["<code>margin</code>", "l'espace <strong>autour</strong> de la boîte", "<code>margin: 12px;</code>"],
    ["<code>border-radius</code>", "des coins arrondis", "<code>border-radius: 16px;</code>"],
    ["<code>box-shadow</code>", "une ombre sous la boîte", "<code>box-shadow: 0 4px 12px #0003;</code>"],
])

contenu = f'''
  <section id="commencer" data-menu="Pour commencer" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Pour commencer</p>
    <h2 id="t-accroche">Une page web, c'est un rangement de boîtes</h2>
    <p class="lead">Regarde un site que tu aimes : en-tête, menu, cartes, pied de page… Chaque partie est une <strong>boîte</strong> rectangulaire. Savoir régler une boîte, c'est savoir faire une belle page.</p>
  </section>

  <section id="essentiel" data-menu="L'essentiel" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> L'essentiel</p>
    <h2 id="t-essentiel">Chaque élément est une boîte</h2>
    <div class="duo">
      <div class="boite-schema" aria-label="La marge entoure la bordure, qui entoure le rembourrage, qui entoure le contenu">
        <div class="m" data-nom="margin : l'espace autour">
          <div class="b" data-nom="border : le cadre">
            <div class="p" data-nom="padding : l'espace dedans">
              <div class="c">Le contenu (le texte)</div>
            </div>
          </div>
        </div>
      </div>
      <div class="prose" style="display:grid;gap:10px">
        <p>Comme un tableau accroché au mur :</p>
        <ul style="margin:0;display:grid;gap:6px">
          <li>le <strong>contenu</strong>, c'est le dessin ;</li>
          <li>le <strong>padding</strong>, c'est le passe-partout blanc autour du dessin ;</li>
          <li>la <strong>border</strong>, c'est le cadre ;</li>
          <li>la <strong>margin</strong>, c'est l'espace entre ce tableau et le suivant.</li>
        </ul>
      </div>
    </div>
  </section>

  <section id="proprietes" data-menu="Régler une boîte" data-niveau="2" class="bloc" aria-labelledby="t-prop">
    <h3 id="t-prop" style="font-size:1.35rem">5 propriétés pour régler une boîte</h3>
    {PROPRIETES}
  </section>

  <section id="classes" data-menu="Les classes" data-niveau="2" class="bloc" aria-labelledby="t-classes">
    <h3 id="t-classes" style="font-size:1.35rem">Les classes : habiller seulement certaines boîtes</h3>
    <p>La règle <code>p {{ … }}</code> change <em>tous</em> les paragraphes. Pour n'habiller que certaines boîtes, on leur colle une <strong>étiquette</strong> : une <strong>classe</strong>.</p>
    <div class="etiquettes-lien" aria-label="class carte dans le HTML correspond à .carte dans le CSS">
      <span>&lt;div class="<mark>carte</mark>"&gt;</span><i>⟷</i><span>.<mark>carte</mark> {{ … }}</span>
    </div>
    <ul class="prose" style="display:grid;gap:6px">
      <li><code>&lt;div&gt;</code> est une boîte vide qui sert à <strong>regrouper</strong> d'autres balises (un titre + un texte, par exemple).</li>
      <li>Dans le HTML : <code>class="carte"</code>. Dans le CSS : <code>.carte</code> avec un <strong>point</strong> devant.</li>
      <li>Plusieurs boîtes peuvent porter la même classe : elles auront toutes le même habit.</li>
    </ul>
  </section>

  <section id="atelier" data-menu="Atelier : à toi" class="bloc" aria-labelledby="t-atelier">
    <p class="etiquette"><i>⌨️</i> Atelier</p>
    <h2 id="t-atelier">Fabrique des cartes</h2>
    <p>Les deux boîtes <code>class="carte"</code> sont habillées par la règle <code>.carte</code>. Le dernier paragraphe, lui, n'a pas d'étiquette.</p>
    {atelier("Mes cartes", DEPART, 460)}
    <p class="prose">🧯 La classe ne marche pas ? Vérifie le point devant <code>.carte</code> dans le CSS, et le même nom exact dans le HTML.</p>
  </section>

  <section id="vers-composants" data-menu="Vers les composants" data-niveau="2" class="bloc" aria-labelledby="t-vers">
    <h3 id="t-vers" style="font-size:1.35rem">Bravo : tu viens de fabriquer un composant !</h3>
    <p class="prose">Une boîte avec une classe + la règle CSS qui l'habille, c'est exactement ce qu'est un <strong>composant</strong>. Au chapitre 5, tu en trouveras 8 tout prêts (en-tête, menu, cartes…) à copier et à personnaliser.</p>
  </section>

  <section id="a-ecrire" data-menu="À écrire" class="bloc" aria-labelledby="t-ecrire">
    <p class="etiquette"><i>✏️</i> À écrire dans le cahier</p>
    <div class="cahier">
      <h3 id="t-ecrire">Les boîtes et les classes</h3>
      <ul>
        <li>Chaque élément est une <strong>boîte</strong> : contenu, <code>padding</code> (dedans), <code>border</code> (cadre), <code>margin</code> (autour).</li>
        <li><code>border-radius</code> arrondit les coins, <code>box-shadow</code> ajoute une ombre.</li>
        <li>Une <strong>classe</strong> est une étiquette : <code>class="carte"</code> dans le HTML, <code>.carte</code> dans le CSS.</li>
      </ul>
    </div>
  </section>

  <section id="exercices" data-menu="Exercices sur le site" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Exercices sur le site</p>
    <h2 id="t-exos">À toi de jouer</h2>
    <p><span class="score"></span></p>
    <div class="exos-grille">
      <div class="exo" data-type="associer" data-options="padding|border|margin|border-radius">
        <p class="q">Quelle propriété pour… ?</p>
        <ol>
          <li data-reponse="margin">Éloigner deux cartes l'une de l'autre</li>
          <li data-reponse="padding">Laisser de l'air entre le texte et le bord de la carte</li>
          <li data-reponse="border">Dessiner un cadre bleu</li>
          <li data-reponse="border-radius">Arrondir les coins</li>
        </ol>
      </div>
      <div class="exo" data-type="ordre" data-explication="De l'extérieur vers l'intérieur : marge, cadre, rembourrage, contenu.">
        <p class="q">Range de l'extérieur vers l'intérieur.</p>
        <ol>
          <li>margin</li>
          <li>border</li>
          <li>padding</li>
          <li>le contenu</li>
        </ol>
      </div>
      <div class="exo" data-type="qcm" data-explication="Dans le CSS, une classe commence par un point.">
        <p class="q">Le HTML contient <code>&lt;div class="regle"&gt;</code>. Quel sélecteur CSS l'habille ?</p>
        <div class="choix"><button>regle {{ … }}</button><button data-ok>.regle {{ … }}</button><button>#regle {{ … }}</button></div>
      </div>
      <div class="exo" data-type="vraifaux">
        <p class="q">Vrai ou faux ?</p>
        <ol>
          <li data-reponse="vrai" data-explication="C'est tout l'intérêt d'une classe : un seul habit pour plusieurs boîtes.">Trois boîtes peuvent avoir la même classe.</li>
          <li data-reponse="faux" data-explication="La div est invisible tant qu'on ne l'habille pas : elle sert à regrouper.">Une &lt;div&gt; sans CSS a toujours un cadre.</li>
          <li data-reponse="vrai" data-explication="Un composant = du HTML avec une classe + le CSS de cette classe.">Une carte avec sa classe et son CSS, c'est un composant.</li>
        </ol>
      </div>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Exercice dans le cahier" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>📓</i> Exercice dans le cahier</p>
    <h2 id="t-cahier">Repère les boîtes</h2>
    <div class="consigne">
      <ol>
        <li>Dessine rapidement la page d'accueil d'un site que tu connais.</li>
        <li>Entoure chaque boîte (en-tête, menu, cartes, pied de page…).</li>
        <li>Donne un nom de classe à chaque boîte, en minuscules et sans espace (exemple : <code>menu</code>, <code>carte</code>).</li>
      </ol>
    </div>
  </section>

  <section id="plus-loin" data-menu="Pour aller plus loin" class="bloc" aria-labelledby="t-loin">
    <p class="etiquette"><i>🚀</i> Pour aller plus loin</p>
    <details class="loin">
      <summary id="t-loin">Des espaces différents de chaque côté</summary>
      <div class="dedans">
        <p>Avec deux valeurs : la première pour le haut et le bas, la seconde pour la gauche et la droite.</p>
        {code(".carte { padding: 8px 24px; }")}
      </div>
    </details>
    <details class="loin">
      <summary>Mettre les cartes côte à côte</summary>
      <div class="dedans">
        <p>Regroupe tes cartes dans une boîte <code>class="cartes"</code>, puis :</p>
        {code(".cartes { display: flex; gap: 12px; }")}
        <p>Le composant « Cartes » du chapitre 5 fait déjà cela pour toi.</p>
      </div>
    </details>
  </section>
{bilan([
    "régler une boîte avec padding, border et margin ;",
    "arrondir les coins et ajouter une ombre ;",
    "habiller certaines boîtes avec une classe."
  ], "chaque élément est une boîte. Une classe est une étiquette : class « carte » dans le HTML = .carte dans le CSS.")}
'''

ecrire("04-boites.html", page("4. Les boîtes et les classes", "Les boîtes et les <span>classes</span>",
    "environ 1 h", contenu, partie="cours", chapitre=4))
