"""Page « La boîte à composants ».  Depuis fr/pei2/sites-web : python3 ../../../outils/generation/pei2/boite.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, ecrire

contenu = '''
  <section id="mode-emploi" data-menu="Mode d'emploi" class="bloc" aria-labelledby="t-mode">
    <p class="etiquette"><i>🧰</i> Mode d'emploi</p>
    <h2 id="t-mode">Construis ta page comme un jeu de construction</h2>
    <p class="lead">Chaque <strong>composant</strong> est une pièce toute prête : un morceau de <strong>HTML</strong> (ce qu'il y a) et un morceau de <strong>CSS</strong> (à quoi ça ressemble). Tu les copies dans ton squelette de page, puis tu les personnalises.</p>
    <ol class="mode-emploi">
      <li><b>Copie le squelette</b>Colle-le dans un nouveau fichier, par exemple <code>accueil.html</code>.</li>
      <li><b>Choisis tes réglages</b>Couleurs, polices, arrondis : copie tes réglages et remplace le bloc <code>:root</code> du squelette.</li>
      <li><b>Ajoute des composants</b>Le CSS dans <code>&lt;style&gt;</code>, le HTML dans <code>&lt;body&gt;</code>, sous les lignes 📋.</li>
      <li><b>Personnalise</b>Change les textes et les images, puis les lignes marquées ✏️. Ne touche pas aux lignes 🔒.</li>
    </ol>
    <details class="squelette">
      <summary>📄 Le squelette de page (à copier une fois par page)</summary>
      <div class="dedans">
        <pre class="code" id="code-squelette"><code>Chargement…</code></pre>
        <div class="sq-actions"><button type="button" class="copier-squelette">📋 Copier le squelette (avec mes réglages)</button></div>
        <p class="at-msg" aria-live="polite"></p>
      </div>
    </details>
  </section>

  <section id="reglages-section" data-menu="Mes réglages" class="bloc" aria-labelledby="t-reglages">
    <p class="etiquette"><i>⚙️</i> Le panneau de réglages</p>
    <h2 id="t-reglages">Choisis les couleurs et les polices de ton site</h2>
    <p class="lead">Change un réglage : <strong>tous les composants de la page changent en même temps</strong>. Quand ça te plaît, copie tes réglages.</p>
    <div id="reglages"></div>
  </section>

  <section id="toutes" data-menu="Pour toutes les pages" class="bloc" aria-labelledby="t-toutes">
    <p class="etiquette"><i>📄</i> Pour toutes les pages</p>
    <h2 id="t-toutes">En-tête, menu et pied de page</h2>
    <div class="boite-groupe" data-groupe="toutes"></div>
  </section>

  <section id="passion" data-menu="Pour ta passion" class="bloc" aria-labelledby="t-passion">
    <p class="etiquette"><i>🎨</i> Pour la page de ta passion</p>
    <h2 id="t-passion">Montrer, expliquer, partager</h2>
    <div class="boite-groupe" data-groupe="passion"></div>
  </section>

  <section id="anti-harcelement" data-menu="Pour la page anti-harcèlement" class="bloc" aria-labelledby="t-ah">
    <p class="etiquette"><i>🤝</i> Pour la page anti-harcèlement</p>
    <h2 id="t-ah">Les règles de ta communauté</h2>
    <div class="boite-groupe" data-groupe="anti-harcelement"></div>
  </section>
'''
ecrire("boite-a-composants.html", page("La boîte à composants", "La boîte à <span>composants</span>",
    "Copie, colle, personnalise", contenu, partie="composants",
    css_extra=["boite-composants.css"], js_extra=["../../../commun/boite-composants.js"]))
