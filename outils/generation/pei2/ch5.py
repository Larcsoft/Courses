"""Chapitre 5 · Les composants.  Depuis fr/pei2/sites-web : python3 ../../../outils/generation/pei2/ch5.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan, code, ecrire

HTML_ENTETE = '''<header class="entete">
  <div class="entete-emoji">🎨</div>
  <h1>Le coin des dessinateurs</h1>
  <p>Partager nos dessins, apprendre ensemble.</p>
</header>'''
CSS_ENTETE = '''<style>
.entete {
  background: linear-gradient(135deg, var(--couleur-principale), var(--couleur-accent));
  color: white;          /* ✏️ couleur du texte */
  text-align: center;    /* ✏️ left, center ou right */
  padding: 48px 20px;    /* ✏️ hauteur */
}
.entete h1 { font-size: 40px; }
</style>'''

contenu = f'''
  <!-- 1. Accroche -->
  <section id="commencer" data-menu="Pour commencer" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Pour commencer</p>
    <h2 id="t-accroche">Un site en 10 minutes ? Avec des pièces toutes prêtes, oui.</h2>
    <div class="duo">
      <div class="prose" style="display:grid;gap:12px">
        <p class="lead">Les vrais designers web ne recommencent pas tout à zéro. Ils ont une <strong>boîte de pièces</strong> déjà fabriquées : un en-tête, un menu, des cartes… Ils les assemblent, puis ils les <strong>personnalisent</strong> pour que le site ressemble à son public.</p>
        <p>La page à droite est faite avec <strong>3 composants</strong> collés dans un squelette de page. Personne n'a écrit ce code pendant le cours : il a été copié, puis modifié.</p>
        <p><strong>Ton objectif aujourd'hui :</strong> comprendre comment un composant est fabriqué, pour pouvoir le copier <em>et</em> le transformer.</p>
      </div>
      <iframe data-apercu="en-tete menu carte" data-auto="non" title="Une page faite avec 3 composants" style="width:100%;border:0;border-radius:14px;box-shadow:var(--ombre);background:#fff;height:520px"></iframe>
    </div>
  </section>

  <!-- 2. L'essentiel -->
  <section id="essentiel" data-menu="L'essentiel" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> L'essentiel</p>
    <h2 id="t-essentiel">Un composant = 2 morceaux de code</h2>
    <p class="lead">Un <strong>composant</strong> est une partie de page toute prête, qu'on peut copier et réutiliser. Il a toujours deux morceaux : le <strong>HTML</strong> dit <em>ce qu'il y a</em>, le <strong>CSS</strong> dit <em>à quoi ça ressemble</em>.</p>
    <div class="demontage">
      <div><h3>1. Le HTML <small>· ce qu'il y a</small></h3>{code(HTML_ENTETE)}<p>Il se colle dans <code>&lt;body&gt;</code>.</p></div>
      <div><h3>2. Le CSS <small>· à quoi ça ressemble</small></h3>{code(CSS_ENTETE)}<p>Il se colle dans <code>&lt;style&gt;</code>.</p></div>
      <div><h3>3. Le résultat</h3><iframe data-apercu="en-tete" data-auto="non" title="Le composant En-tête"></iframe><p>Le navigateur assemble les deux.</p></div>
    </div>
  </section>

  <section id="classe" data-menu="Le lien : la classe" data-niveau="2" class="bloc" aria-labelledby="t-classe">
    <h3 id="t-classe" style="font-size:1.35rem">Le lien entre les deux : la classe</h3>
    <div class="duo">
      <div class="prose" style="display:grid;gap:10px">
        <p>Dans le HTML, <code>class="entete"</code> donne un <strong>nom</strong> à la boîte. Dans le CSS, <code>.entete {{ … }}</code> (avec un point) veut dire : « applique ces règles à toutes les boîtes qui s'appellent <em>entete</em> ».</p>
        <p>Dans la boîte à composants, <strong>chaque classe commence par le nom du composant</strong> : <code>.entete</code>, <code>.entete-emoji</code>, <code>.carte</code>, <code>.carte-texte</code>… Ainsi, deux composants collés dans la même page ne se disputent jamais les mêmes règles.</p>
        <p>Quand tu crées une classe, fais pareil : <code>.carte-speciale</code> plutôt que <code>.speciale</code>.</p>
      </div>
      {code('''<!-- HTML -->
<div class="carte-texte"> … </div>

/* CSS : le point = « la classe » */
.carte-texte { padding: 14px 18px; }''')}
    </div>
  </section>

  <section id="squelette" data-menu="Le squelette de page" data-niveau="2" class="bloc" aria-labelledby="t-squelette">
    <h3 id="t-squelette" style="font-size:1.35rem">Le squelette de page : où coller quoi ?</h3>
    <div class="duo">
      <div class="squelette-schema" aria-label="Schéma du squelette de page">
        <div class="tete">&lt;head&gt; … &lt;style&gt;</div>
        <div class="reg">⚙️ Panneau de réglages <small>(couleurs, polices, arrondis) ✏️</small></div>
        <div class="base">🔒 Base de la page : ne touche pas</div>
        <div class="ici">📋 Colle le CSS de tes composants ici</div>
        <div class="tete">&lt;/style&gt; &lt;/head&gt; &lt;body&gt;</div>
        <div class="ici">📋 Colle le HTML de tes composants ici, dans l'ordre de la page</div>
        <div class="corps">&lt;/body&gt;</div>
      </div>
      <div class="prose" style="display:grid;gap:10px">
        <p>Chaque page de ton site part du même <strong>squelette</strong>. Il contient déjà tout ce qui est obligatoire ; tu n'as plus qu'à ajouter tes composants aux deux endroits marqués 📋.</p>
        <p>Le <strong>CSS</strong> va <em>en haut</em>, dans la balise <code>&lt;style&gt;</code>. Le <strong>HTML</strong> va <em>en bas</em>, dans <code>&lt;body&gt;</code>, dans l'ordre où tu veux voir les parties de ta page : l'en-tête d'abord, le menu ensuite…</p>
        <p>Les commentaires t'aident : <code>/* ✏️ … */</code> = tu peux changer ; <code>/* 🔒 … */</code> = ne touche pas, sinon le composant se casse.</p>
      </div>
    </div>
  </section>

  <section id="reglages" data-menu="Le panneau de réglages" data-niveau="2" class="bloc" aria-labelledby="t-reglages">
    <h3 id="t-reglages" style="font-size:1.35rem">Le panneau de réglages : une ligne change tout le site</h3>
    <div class="duo">
      {code(''':root {
  --couleur-principale: #204394;
  --couleur-accent: #E07B12;
}

.menu {
  background: var(--couleur-principale);
}
.carte h2 {
  color: var(--couleur-principale);
}''')}
      <div class="prose" style="display:grid;gap:10px">
        <p>En haut du squelette, <code>--couleur-principale: #204394;</code> crée un <strong>réglage</strong> (on dit aussi une <em>variable</em>) : un nom qui garde une valeur.</p>
        <p>Les composants ne disent pas « bleu », ils disent <code>var(--couleur-principale)</code> : « utilise la couleur principale ». Si tu changes la valeur <strong>une seule fois</strong> en haut, le menu, les titres et les liserés changent <strong>tous ensemble</strong>.</p>
        <p>Essaie le panneau de réglages de la <a href="boite-a-composants.html">boîte à composants</a> : tu choisis tes couleurs, puis tu copies tes réglages.</p>
      </div>
    </div>
  </section>

  <section id="niveaux" data-menu="Les 4 niveaux" data-niveau="2" class="bloc" aria-labelledby="t-niveaux">
    <h3 id="t-niveaux" style="font-size:1.35rem">Personnaliser : 4 niveaux</h3>
    <ol class="niveaux">
      <li><b>Je change le contenu</b>Les textes, les images, les emojis.</li>
      <li><b>Je change les réglages</b>Les couleurs, les polices, les arrondis du panneau de réglages.</li>
      <li><b>Je modifie le CSS du composant</b>Les lignes ✏️ : tailles, marges, ombres, alignement…</li>
      <li><b>Je crée mon composant</b>Je pars d'un composant et j'en fabrique un nouveau, avec mes propres classes.</li>
    </ol>
    <p>Pour un site vraiment à toi (et un bon critère C), monte jusqu'au niveau 3, puis essaie le niveau 4.</p>
  </section>

  <!-- 3. À écrire -->
  <section id="a-ecrire" data-menu="À écrire" class="bloc" aria-labelledby="t-ecrire">
    <p class="etiquette"><i>✏️</i> À écrire dans le cahier</p>
    <div class="cahier">
      <h3 id="t-ecrire">Les composants</h3>
      <ul>
        <li>Un <strong>composant</strong> est une partie de page toute prête : du <strong>HTML</strong> (ce qu'il y a) + du <strong>CSS</strong> (à quoi ça ressemble).</li>
        <li>Le CSS se colle dans <strong>&lt;style&gt;</strong>, le HTML dans <strong>&lt;body&gt;</strong>.</li>
        <li>La <strong>classe</strong> relie les deux : <code>class="carte"</code> dans le HTML ↔ <code>.carte {{ }}</code> dans le CSS.</li>
        <li>Les <strong>réglages</strong> (<code>--couleur-principale</code>…) changent tout le site en une ligne.</li>
      </ul>
    </div>
  </section>

  <!-- 4. Exercices sur le site -->
  <section id="exercices" data-menu="Exercices sur le site" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Exercices sur le site</p>
    <h2 id="t-exos">À toi de jouer</h2>
    <p><span class="score"></span></p>

    <div class="consigne large">
      <p><strong>Atelier : personnalise une page.</strong> Le code ci-dessous contient le squelette avec deux composants (l'en-tête et le menu). Relève les 4 défis dans l'ordre. Le résultat change en direct.</p>
      <ol>
        <li><strong>Niveau 1</strong> : remplace le titre, la phrase et l'emoji par ceux de ta passion.</li>
        <li><strong>Niveau 2</strong> : dans le panneau de réglages, change <code>--couleur-principale</code> et <code>--couleur-accent</code>. Que se passe-t-il ?</li>
        <li><strong>Niveau 3</strong> : dans le CSS de l'en-tête, aligne le texte à gauche et réduis la hauteur.</li>
        <li><strong>Bonus</strong> : ouvre la <a href="boite-a-composants.html">boîte à composants</a>, copie le composant <em>Cartes</em> et colle ses deux morceaux au bon endroit.</li>
      </ol>
    </div>
    <div class="atelier" data-titre="Ma page d'accueil" data-composants="en-tete menu" data-hauteur="520"></div>

    <div class="exos-grille">
      <div class="exo" data-type="qcm" data-explication="Les règles d'une communauté, c'est le composant « Règles ».">
        <p class="q">Lilou veut afficher les règles de sa communauté de danseurs. Quel composant choisit-elle ?</p>
        <div class="choix"><button>📄 En-tête</button><button>🧭 Menu</button><button data-ok>🤝 Règles</button><button>🖼️ Cartes</button></div>
      </div>
      <div class="exo" data-type="associer" data-options="Dans la balise style|Dans le body">
        <p class="q">Où colles-tu chaque morceau ?</p>
        <ol>
          <li data-reponse="Dans la balise style"><code>.carte {{ background: white; }}</code></li>
          <li data-reponse="Dans le body"><code>&lt;nav class="menu"&gt; … &lt;/nav&gt;</code></li>
          <li data-reponse="Dans la balise style"><code>--couleur-fond: #FFF8E7;</code></li>
          <li data-reponse="Dans le body"><code>&lt;h1&gt;Le coin des musiciens&lt;/h1&gt;</code></li>
        </ol>
      </div>
      <div class="exo" data-type="vraifaux">
        <p class="q">Vrai ou faux ?</p>
        <ol>
          <li data-reponse="vrai" data-explication="Le point veut dire « la classe ».">Dans le CSS, <code>.menu</code> s'applique aux boîtes qui ont <code>class="menu"</code>.</li>
          <li data-reponse="faux" data-explication="Une ligne 🔒 fait marcher le composant : si tu la changes, il peut se casser.">Je peux changer sans risque les lignes marquées 🔒.</li>
          <li data-reponse="vrai" data-explication="C'est tout l'intérêt des réglages.">Si je change <code>--couleur-principale</code>, toutes les parties qui l'utilisent changent.</li>
          <li data-reponse="faux" data-explication="Il faut les deux morceaux : sans le CSS, le composant s'affiche sans mise en forme.">Pour ajouter un composant, il suffit de copier son HTML.</li>
        </ol>
      </div>
      <div class="exo" data-type="ordre" data-explication="D'abord la place (le squelette), puis les morceaux, puis la personnalisation.">
        <p class="q">Remets dans l'ordre les étapes pour ajouter un composant.</p>
        <ol>
          <li>J'ouvre le fichier de ma page (fait à partir du squelette).</li>
          <li>Je copie le CSS du composant et je le colle dans &lt;style&gt;, sous la ligne 📋.</li>
          <li>Je copie le HTML du composant et je le colle dans &lt;body&gt;, à sa place dans la page.</li>
          <li>Je vérifie le résultat dans le navigateur.</li>
          <li>Je personnalise : textes, images, puis lignes ✏️.</li>
        </ol>
      </div>
    </div>
  </section>

  <!-- 5. Exercice dans le cahier -->
  <section id="exercice-cahier" data-menu="Exercice dans le cahier" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>📓</i> Exercice dans le cahier</p>
    <h2 id="t-cahier">Commence ton journal des modifications</h2>
    <div class="consigne">
      <p>Pendant le projet, tu vas garder la trace de tout ce que tu changes dans les composants (critère C). Recopie ce tableau et remplis-le avec les modifications de l'atelier.</p>
    </div>
    <table class="journal">
      <thead><tr><th>Composant</th><th>Ce que j'ai changé</th><th>Niveau</th><th>Pourquoi</th></tr></thead>
      <tbody>
        <tr><td>En-tête</td><td>Texte aligné à gauche, padding 30px</td><td>3</td><td>Pour que le titre prenne moins de place sur téléphone</td></tr>
        <tr><td class="vide"></td><td></td><td></td><td></td></tr>
        <tr><td class="vide"></td><td></td><td></td><td></td></tr>
      </tbody>
    </table>
  </section>

  <!-- 6. Pour aller plus loin -->
  <section id="plus-loin" data-menu="Pour aller plus loin" class="bloc" aria-labelledby="t-loin">
    <p class="etiquette"><i>🚀</i> Pour aller plus loin</p>
    <details class="loin">
      <summary id="t-loin">Crée ta propre variante (niveau 4)</summary>
      <div class="dedans">
        <p>Copie le composant <em>Cartes</em>, puis ajoute une variante : une carte <strong>mise en avant</strong>.</p>
        {code('''<article class="carte carte-vedette"> … </article>

.carte-vedette {
  border-top-color: gold;
  transform: scale(1.03);
}''')}
        <p>Un élément peut avoir <strong>deux classes</strong> : <code>carte</code> (le style de base) et <code>carte-vedette</code> (ce qui change).</p>
      </div>
    </details>
    <details class="loin">
      <summary>Une animation au survol</summary>
      <div class="dedans">
        <p>Ajoute ces deux règles : la carte se soulève doucement quand la souris passe dessus.</p>
        {code('''.carte { transition: transform 0.2s; }
.carte:hover { transform: translateY(-6px); }''')}
      </div>
    </details>
    <details class="loin">
      <summary>Espionne les composants des vrais sites</summary>
      <div class="dedans">
        <p>Sur n'importe quel site, fais un clic droit puis <strong>Inspecter</strong> (ou touche <kbd>F12</kbd>). Tu vois le HTML et le CSS de chaque partie de la page. Tu peux même changer une couleur pour voir l'effet (rien n'est modifié pour de vrai : il suffit de recharger).</p>
      </div>
    </details>
  </section>
{bilan([
    "expliquer ce qu'est un composant (HTML + CSS) ;",
    "coller le CSS dans &lt;style&gt; et le HTML dans &lt;body&gt;, au bon endroit ;",
    "relier une classe du HTML à sa règle CSS ;",
    "changer les réglages pour personnaliser tout mon site ;",
    "noter mes modifications dans mon journal."
  ], "un composant, c'est du HTML (ce qu'il y a) et du CSS (à quoi ça ressemble), reliés par une classe.")}
'''

ecrire("05-composants.html", page("5. Les composants", "Les <span>composants</span>",
    "environ 1 h 30", contenu, partie="cours", chapitre=5))
