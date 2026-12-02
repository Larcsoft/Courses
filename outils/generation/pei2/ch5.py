"""Chapitre 5 · Les composants (version simplifiée).  Depuis fr/pei2/sites-web : python3 ../../../outils/generation/pei2/ch5.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan, code, ecrire

HTML = '''<header class="entete">
  <h1>🎨 Le coin des dessinateurs</h1>
  <p>Partager nos dessins.</p>
</header>'''
CSS = '''.entete {
  background: blue;
  color: white;
  text-align: center;   /* ✏️ */
  padding: 40px 20px;   /* ✏️ */
}'''

contenu = f'''
  <section id="commencer" data-menu="Pour commencer" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Pour commencer</p>
    <h2 id="t-accroche">Une page faite avec des pièces toutes prêtes</h2>
    <div class="duo">
      <div class="prose" style="display:grid;gap:12px">
        <p class="lead">Cette page a été construite comme un jeu de construction, avec <strong>4 pièces</strong> : un en-tête, un menu, un texte avec une image et un pied de page.</p>
        <p>Ces pièces s'appellent des <strong>composants</strong>. Tu vas les utiliser pour fabriquer ton site : tu les choisis, tu changes les textes et les couleurs, et tu copies ta page.</p>
      </div>
      <iframe data-apercu="en-tete menu texte-image pied" data-auto="non" title="Une page faite avec 4 composants" style="width:100%;height:460px;border:0;border-radius:14px;box-shadow:var(--ombre);background:#fff"></iframe>
    </div>
  </section>

  <section id="essentiel" data-menu="L'essentiel" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> L'essentiel</p>
    <h2 id="t-essentiel">Un composant = 2 morceaux</h2>
    <div class="demontage">
      <div><h3>🧱 Le HTML <small>· ce qu'il y a</small></h3>{code(HTML)}<p>Le titre, la phrase…</p></div>
      <div><h3>🎨 Le CSS <small>· à quoi ça ressemble</small></h3>{code(CSS)}<p>Les couleurs, la place, la taille…</p></div>
      <div><h3>✨ Le résultat</h3><iframe data-apercu="en-tete" data-auto="non" title="Le composant En-tête"></iframe><p>Le navigateur assemble les deux.</p></div>
    </div>
  </section>

  <section id="etiquette" data-menu="Le nom qui relie" data-niveau="2" class="bloc" aria-labelledby="t-etiquette">
    <h3 id="t-etiquette" style="font-size:1.35rem">Le nom qui relie les deux morceaux</h3>
    <div class="etiquettes-lien" aria-label="class entete dans le HTML correspond à .entete dans le CSS">
      <span>&lt;header class="<mark>entete</mark>"&gt;</span><i>⟷</i><span>.<mark>entete</mark> {{ … }}</span>
    </div>
    <p>C'est comme une <strong>étiquette</strong> : le HTML colle l'étiquette <em>entete</em> sur une partie de la page, et le CSS dit comment habiller tout ce qui porte cette étiquette.</p>
  </section>

  <section id="ou-coller" data-menu="Où va chaque morceau ?" data-niveau="2" class="bloc" aria-labelledby="t-ou">
    <h3 id="t-ou" style="font-size:1.35rem">Où va chaque morceau ?</h3>
    <div class="ou-coller">
      <div><b>🎨 Le CSS</b><span>En haut de la page, dans la balise <code>&lt;style&gt;</code>.</span></div>
      <div><b>🧱 Le HTML</b><span>En bas, dans <code>&lt;body&gt;</code>, dans l'ordre de la page.</span></div>
    </div>
    <p><strong>Bonne nouvelle :</strong> dans l'atelier, le bouton <strong>📋 Copier ma page complète</strong> range tout au bon endroit pour toi.</p>
  </section>

  <section id="personnaliser" data-menu="Personnaliser" data-niveau="2" class="bloc" aria-labelledby="t-perso">
    <h3 id="t-perso" style="font-size:1.35rem">3 façons de rendre la page à toi</h3>
    <ol class="niveaux">
      <li><b>Je change les textes et les images</b>Écris tes propres phrases, choisis tes emojis.</li>
      <li><b>Je choisis mes couleurs</b>Avec les pastilles de couleur : tout le site change d'un coup.</li>
      <li><b>Je modifie les lignes ✏️</b>Les lignes marquées ✏️ dans le CSS : taille, position, hauteur…</li>
    </ol>
  </section>

  <section id="a-ecrire" data-menu="À écrire" class="bloc" aria-labelledby="t-ecrire">
    <p class="etiquette"><i>✏️</i> À écrire dans le cahier</p>
    <div class="cahier">
      <h3 id="t-ecrire">Les composants</h3>
      <ul>
        <li>Un <strong>composant</strong> est une pièce de page toute prête.</li>
        <li>Il a 2 morceaux : le <strong>HTML</strong> (ce qu'il y a) et le <strong>CSS</strong> (à quoi ça ressemble).</li>
        <li>Un même <strong>nom</strong> les relie : <code>class="entete"</code> ⟷ <code>.entete</code>.</li>
      </ul>
    </div>
  </section>

  <section id="exercices" data-menu="Exercices sur le site" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Exercices sur le site</p>
    <h2 id="t-exos">À toi de jouer</h2>
    <p><span class="score"></span></p>
    <div class="consigne large">
      <p><strong>Atelier : fais l'en-tête de ton site.</strong></p>
      <ol>
        <li>Change le titre, l'emoji et la phrase pour parler de <strong>ta</strong> passion.</li>
        <li>Choisis tes couleurs avec les pastilles.</li>
        <li>Sur la ligne <code>text-align</code>, remplace <code>center</code> par <code>left</code>. Que se passe-t-il ?</li>
      </ol>
    </div>
    <div class="atelier" data-titre="Mon en-tête" data-composants="en-tete menu" data-simple data-hauteur="420"></div>

    <div class="exos-grille">
      <div class="exo" data-type="qcm" data-explication="Les règles d'une communauté, c'est le composant « Règles ».">
        <p class="q">Lilou veut afficher les règles de sa communauté de danseurs. Quel composant choisit-elle ?</p>
        <div class="choix"><button>📄 En-tête</button><button>🧭 Menu</button><button data-ok>🤝 Règles</button><button>🖼️ Cartes</button></div>
      </div>
      <div class="exo" data-type="associer" data-options="HTML (ce qu'il y a)|CSS (à quoi ça ressemble)">
        <p class="q">HTML ou CSS ?</p>
        <ol>
          <li data-reponse="HTML (ce qu'il y a)">Le titre « Le coin des musiciens »</li>
          <li data-reponse="CSS (à quoi ça ressemble)">Le fond bleu de l'en-tête</li>
          <li data-reponse="HTML (ce qu'il y a)">Le lien « Ma passion » du menu</li>
          <li data-reponse="CSS (à quoi ça ressemble)">Le texte placé au milieu</li>
        </ol>
      </div>
      <div class="exo" data-type="vraifaux">
        <p class="q">Vrai ou faux ?</p>
        <ol>
          <li data-reponse="vrai" data-explication="C'est le même nom, comme une étiquette.">Dans le CSS, <code>.menu</code> habille la partie qui a <code>class="menu"</code>.</li>
          <li data-reponse="faux" data-explication="Il faut les deux : sans le CSS, le composant n'a ni couleurs ni mise en forme.">Pour ajouter un composant, le HTML suffit.</li>
          <li data-reponse="vrai" data-explication="Les composants utilisent tous les couleurs choisies.">Si je change la couleur principale, tout mon site change.</li>
        </ol>
      </div>
      <div class="exo" data-type="ordre" data-explication="On choisit, on personnalise, on vérifie, puis on copie.">
        <p class="q">Remets dans l'ordre pour fabriquer une page.</p>
        <ol>
          <li>Je choisis les couleurs et la page à fabriquer.</li>
          <li>Je change les textes et les images.</li>
          <li>Je vérifie le résultat à droite.</li>
          <li>Je clique sur « Copier ma page complète » et je la colle dans mon fichier.</li>
        </ol>
      </div>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Exercice dans le cahier" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>📓</i> Exercice dans le cahier</p>
    <h2 id="t-cahier">Mon journal des modifications</h2>
    <div class="consigne">
      <p>Dans ton projet, tu noteras chaque changement important. Recopie ce tableau et ajoute 2 lignes avec ce que tu as fait dans l'atelier.</p>
    </div>
    <table class="journal">
      <thead><tr><th>Composant</th><th>Ce que j'ai changé</th><th>Pourquoi</th></tr></thead>
      <tbody>
        <tr><td>En-tête</td><td>J'ai mis le titre à gauche.</td><td>Ça ressemble plus à un vrai site.</td></tr>
        <tr><td class="vide"></td><td></td><td></td></tr>
        <tr><td class="vide"></td><td></td><td></td></tr>
      </tbody>
    </table>
  </section>

  <section id="plus-loin" data-menu="Pour aller plus loin" class="bloc" aria-labelledby="t-loin">
    <p class="etiquette"><i>🚀</i> Pour aller plus loin</p>
    <details class="loin">
      <summary id="t-loin">Comment les pastilles changent-elles tout le site ?</summary>
      <div class="dedans">
        <p>En haut de la page complète, tes couleurs sont rangées sous un nom :</p>
        {code(''':root {
  --couleur-principale: #204394;
}''')}
        <p>Les composants ne disent pas « bleu », ils disent <code>var(--couleur-principale)</code> : « prends la couleur principale ». On change la couleur à un seul endroit, et tous les composants suivent.</p>
      </div>
    </details>
    <details class="loin">
      <summary>Une carte qui se soulève au passage de la souris</summary>
      <div class="dedans">
        <p>Ajoute ces deux lignes dans le CSS des cartes :</p>
        {code('''.carte { transition: transform 0.2s; }
.carte:hover { transform: translateY(-6px); }''')}
      </div>
    </details>
    <details class="loin">
      <summary>Regarde le code des vrais sites</summary>
      <div class="dedans">
        <p>Sur n'importe quel site, fais un clic droit puis <strong>Inspecter</strong> (touche <kbd>F12</kbd>). Tu vois le HTML et le CSS de chaque partie. Tu peux même changer une couleur pour tester : rien n'est modifié pour de vrai.</p>
      </div>
    </details>
  </section>
{bilan([
    "dire ce qu'est un composant ;",
    "dire ce que fait le HTML et ce que fait le CSS ;",
    "trouver le nom qui relie le HTML et le CSS ;",
    "personnaliser un composant et copier ma page."
  ], "un composant = du HTML (ce qu'il y a) + du CSS (à quoi ça ressemble).")}
'''

ecrire("05-composants.html", page("5. Les composants", "Les <span>composants</span>",
    "environ 1 h 30", contenu, partie="cours", chapitre=5))
