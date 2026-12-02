"""Page « La boîte à composants ».  Depuis fr/pei2/sites-web : python3 ../../../outils/generation/pei2/boite.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, ecrire

contenu = '''
  <section id="fabrique-ta-page" data-menu="Fabrique ta page" class="bloc" aria-labelledby="t-fab">
    <p class="etiquette"><i>🧰</i> Fabrique ta page</p>
    <h2 id="t-fab">Ta page en 3 étapes</h2>
    <p class="lead">Ici, tu essaies une page toute prête. Pour <strong>ajouter, déplacer ou enlever des composants</strong>, ouvre <a href="editeur.html">l'éditeur de composants</a>.</p>
    <div class="etapes-fab">
      <div class="etape-fab"><b>1</b><h3>Choisis la page que tu fabriques</h3><div id="choix-page"></div></div>
      <div class="etape-fab"><b>2</b><h3>Choisis tes couleurs</h3><p class="prose">Dans le cadre jaune 🎨 : tout le site change d'un coup.</p></div>
      <div class="etape-fab"><b>3</b><h3>Change les textes, puis copie ta page</h3>
        <p class="prose">Change les textes dans le code à gauche : le résultat change à droite. Quand c'est bien, clique sur <strong>📋 Copier ma page complète</strong>, puis colle-la dans un fichier vide ou dans Google Sites.</p></div>
    </div>
    <div class="atelier" id="fabrique" data-simple data-hauteur="560"></div>
  </section>

  <section id="tous" data-menu="Tous les composants" class="bloc" aria-labelledby="t-tous">
    <p class="etiquette"><i>📦</i> Tous les composants</p>
    <h2 id="t-tous">Les 8 composants de ton site</h2>
    <p class="lead">Chaque page utilise l'en-tête, le menu et le pied de page, plus un composant à elle. Tu peux aussi ajouter un composant d'une autre page, par exemple le lecteur vidéo.</p>
    <div id="catalogue"></div>
  </section>
'''
ecrire("boite-a-composants.html", page("La boîte à composants", "La boîte à <span>composants</span>",
    "Choisis, change, copie", contenu, partie="composants",
    css_extra=["boite-composants.css"], js_extra=["../../../commun/boite-composants.js"]))
