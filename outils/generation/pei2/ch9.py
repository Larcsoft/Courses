"""Chapitre 9 · Atelier Tinkercad (modéliser la boîte à messages bienveillants).
Depuis fr/pei2/sites-web : python3 ../../../outils/generation/pei2/ch9.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan, ecrire, tableau

OUTILS = tableau(["Outil", "Où le trouver", "Sert à"], [
    ["🟥 <strong>Boîte</strong> (forme pleine)", "panneau de droite, « Formes de base »", "faire un bloc plein"],
    ["⬜ <strong>Perçage</strong> (forme vide, hachurée)", "en haut de chaque forme, cliquer sur « Perçage »", "creuser : la forme enlève de la matière"],
    ["📏 <strong>Règle</strong>", "panneau de droite (ou touche R)", "lire et taper les cotes exactes, en mm"],
    ["🔗 <strong>Regrouper</strong>", "en haut (ou Ctrl + G)", "assembler les formes : le perçage creuse le bloc"],
    ["↔️ <strong>Aligner</strong>", "en haut (ou touche L)", "centrer une forme sur une autre"],
    ["⬆️ <strong>Flèche noire</strong>", "au-dessus d'une forme sélectionnée", "monter ou descendre une forme"],
    ["🔤 <strong>Texte</strong>", "« Formes de base »", "écrire un titre en relief"],
])

ETAPES = [
    ("Le bloc extérieur", "Pose une <strong>Boîte</strong>. Avec la règle, tape les dimensions <strong>extérieures</strong> de ton croquis (exemple : 90 × 68 × 91 mm)."),
    ("Le creux", "Pose une deuxième boîte et transforme-la en <strong>Perçage</strong>. Tape les dimensions <strong>intérieures</strong> (84 × 62 mm), et une hauteur plus grande que le bloc."),
    ("Centrer et monter", "Sélectionne les deux formes, clique sur <strong>Aligner</strong> et centre-les. Monte le perçage de l'épaisseur du fond (3 mm) avec la flèche noire."),
    ("Regrouper", "Sélectionne tout et clique sur <strong>Regrouper</strong> : tu obtiens une boîte creuse, ouverte en haut."),
    ("Le couvercle", "Pose une nouvelle boîte de la taille extérieure, 3 mm de haut. Ajoute un <strong>perçage</strong> pour la fente (78 × 5 mm), centre-le, regroupe."),
    ("Le décor", "Avec la forme <strong>Texte</strong>, écris le titre de ta boîte en relief sur la face avant ou sur le couvercle."),
    ("Vérifier et exporter", "Vérifie chaque cote avec la règle. Pose le couvercle à côté de la boîte (pas dessus), puis <strong>Exporter</strong> → <strong>.STL</strong> pour l'impression 3D."),
]

contenu = f'''
  <section id="commencer" data-menu="Pour commencer" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Pour commencer</p>
    <h2 id="t-accroche">De ton croquis à un objet en 3D</h2>
    <p class="lead">Au chapitre 8, tu as dessiné ta boîte à messages avec toutes ses cotes. Aujourd'hui, tu la <strong>modélises</strong> en 3D sur <strong>Tinkercad</strong>, un logiciel gratuit qui marche dans le navigateur. Le fichier que tu obtiendras peut être envoyé à une imprimante 3D.</p>
    <p class="prose">🔐 Ton professeur te donne le <strong>code de la classe</strong> pour te connecter à Tinkercad, sans adresse e-mail.</p>
  </section>

  <section id="essentiel" data-menu="L'essentiel" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> L'essentiel</p>
    <h2 id="t-essentiel">Modéliser = ajouter et enlever des formes</h2>
    <div class="duo">
      <div class="prose" style="display:grid;gap:8px">
        <p>Sur Tinkercad, tout objet est fait de <strong>formes simples</strong> (boîte, cylindre, sphère…).</p>
        <p>Une forme <strong>pleine</strong> ajoute de la matière. Une forme en <strong>perçage</strong> en enlève.</p>
        <p>Quand on <strong>regroupe</strong> une forme pleine et un perçage, le perçage creuse la forme pleine. C'est comme ça qu'on fait une boîte creuse, une fente ou un trou.</p>
      </div>
      <div class="formule" aria-label="Boîte pleine plus perçage, regroupés, donnent une boîte creuse">
        <span class="f-plein">bloc plein<br><small>90 × 68 × 91</small></span><b>+</b>
        <span class="f-trou">perçage<br><small>84 × 62</small></span><b>=</b>
        <span class="f-res">boîte creuse<br><small>parois de 3 mm</small></span>
      </div>
    </div>
  </section>

  <section id="outils" data-menu="Les outils" data-niveau="2" class="bloc" aria-labelledby="t-outils">
    <h3 id="t-outils" style="font-size:1.35rem">Les 7 outils dont tu as besoin</h3>
    {OUTILS}
    <p class="prose">🖱️ Pour tourner autour de l'objet : clic droit maintenu. Pour zoomer : la molette.</p>
  </section>

  <section id="etapes" data-menu="Atelier : ma boîte" class="bloc" aria-labelledby="t-etapes">
    <p class="etiquette"><i>🛠️</i> Atelier</p>
    <h2 id="t-etapes">Modélise ta boîte en 7 étapes</h2>
    <p>Garde ton croquis coté sous les yeux : chaque mesure vient de lui.</p>
    <ol class="mode-emploi">
      {"".join(f"<li><b>{t}</b>{d}</li>" for t, d in ETAPES)}
    </ol>
    <p class="prose">🧯 Le perçage ne creuse pas ? Vérifie que tu as bien <strong>regroupé</strong> les deux formes. La boîte n'a pas de fond ? Le perçage est trop bas : monte-le de l'épaisseur du fond.</p>
  </section>

  <section id="verifier" data-menu="Vérifier" data-niveau="2" class="bloc" aria-labelledby="t-verif">
    <h3 id="t-verif" style="font-size:1.35rem">Avant d'exporter, je vérifie</h3>
    <div class="consigne large">
      <label><input type="checkbox"> Les dimensions extérieures sont celles de mon croquis.</label><br>
      <label><input type="checkbox"> La boîte est creuse et a un fond.</label><br>
      <label><input type="checkbox"> La fente est un peu plus longue que le papier plié.</label><br>
      <label><input type="checkbox"> Le couvercle a la même taille que la boîte.</label><br>
      <label><input type="checkbox"> Le titre est lisible.</label><br>
      <label><input type="checkbox"> Le couvercle est posé à côté de la boîte, à plat.</label>
    </div>
  </section>

  <section id="a-ecrire" data-menu="À écrire" class="bloc" aria-labelledby="t-ecrire">
    <p class="etiquette"><i>✏️</i> À écrire dans le cahier</p>
    <div class="cahier">
      <h3 id="t-ecrire">Atelier Tinkercad</h3>
      <ul>
        <li><strong>Modéliser</strong>, c'est fabriquer l'objet en 3D sur l'ordinateur avant de le fabriquer en vrai.</li>
        <li>Une forme <strong>pleine</strong> ajoute de la matière, un <strong>perçage</strong> en enlève.</li>
        <li><strong>Regrouper</strong> une forme pleine et un perçage creuse la forme.</li>
        <li>Je tape les cotes de mon croquis avec la <strong>règle</strong>, puis j'exporte en <strong>.STL</strong> pour l'imprimante 3D.</li>
      </ul>
    </div>
  </section>

  <section id="exercices" data-menu="Exercices sur le site" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Exercices sur le site</p>
    <h2 id="t-exos">À toi de jouer</h2>
    <p><span class="score"></span></p>
    <div class="exos-grille">
      <div class="exo" data-type="associer" data-options="Perçage|Regrouper|Règle|Aligner">
        <p class="q">Quel outil pour… ?</p>
        <ol>
          <li data-reponse="Perçage">Transformer une forme pour qu'elle creuse.</li>
          <li data-reponse="Règle">Taper une cote exacte en millimètres.</li>
          <li data-reponse="Aligner">Centrer le creux dans le bloc.</li>
          <li data-reponse="Regrouper">Faire creuser le perçage pour de vrai.</li>
        </ol>
      </div>
      <div class="exo" data-type="ordre" data-explication="Le bloc, le creux, on centre et on monte, on regroupe, puis on vérifie et on exporte.">
        <p class="q">Remets dans l'ordre.</p>
        <ol>
          <li>Je pose le bloc avec les cotes extérieures.</li>
          <li>Je pose le perçage avec les cotes intérieures.</li>
          <li>J'aligne et je monte le perçage.</li>
          <li>Je regroupe.</li>
          <li>Je vérifie et j'exporte en .STL.</li>
        </ol>
      </div>
      <div class="exo" data-type="qcm" data-explication="Si le perçage commence au sol, il traverse tout : il faut le monter de l'épaisseur du fond.">
        <p class="q">Après « Regrouper », Nadia voit que sa boîte n'a pas de fond. Pourquoi ?</p>
        <div class="choix"><button>Le bloc est trop grand.</button><button data-ok>Le perçage n'a pas été monté de l'épaisseur du fond.</button><button>Elle a oublié le texte.</button></div>
      </div>
      <div class="exo" data-type="vraifaux">
        <p class="q">Vrai ou faux ?</p>
        <ol>
          <li data-reponse="vrai" data-explication="Tinkercad travaille en millimètres, comme le croquis.">Sur Tinkercad, les cotes sont en millimètres.</li>
          <li data-reponse="faux" data-explication="Pour l'imprimante 3D, on exporte en .STL.">Pour imprimer en 3D, j'exporte une image .PNG.</li>
          <li data-reponse="vrai" data-explication="Posé à plat, chaque morceau s'imprime sans support.">On pose le couvercle à côté de la boîte, à plat, avant d'exporter.</li>
        </ol>
      </div>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Exercice dans le cahier" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>📓</i> Exercice dans le cahier</p>
    <h2 id="t-cahier">Mon journal de modélisation</h2>
    <div class="consigne">
      <ol>
        <li>Fais une capture d'écran de ta boîte terminée et colle-la (ou dessine-la) dans ton cahier.</li>
        <li>Note chaque cote que tu as tapée sur Tinkercad, à côté de celle de ton croquis. Sont-elles toutes identiques ?</li>
        <li>Écris un problème que tu as rencontré et comment tu l'as résolu.</li>
      </ol>
    </div>
  </section>

  <section id="plus-loin" data-menu="Pour aller plus loin" class="bloc" aria-labelledby="t-loin">
    <p class="etiquette"><i>🚀</i> Pour aller plus loin</p>
    <details class="loin">
      <summary id="t-loin">Un couvercle qui tient tout seul</summary>
      <div class="dedans"><p>Sous le couvercle, ajoute un rebord : un cadre un peu plus petit que l'intérieur de la boîte (retire 0,5 mm de chaque côté). Il s'emboîte dans la boîte et le couvercle ne glisse plus.</p></div>
    </details>
    <details class="loin">
      <summary>Des coins arrondis</summary>
      <div class="dedans"><p>Remplace la boîte par la forme <strong>« Boîte arrondie »</strong> et règle le rayon : la boîte est plus douce au toucher et plus solide.</p></div>
    </details>
  </section>
{bilan([
    "poser des formes et taper leurs cotes avec la règle ;",
    "creuser une forme avec un perçage et l'outil Regrouper ;",
    "modéliser ma boîte à messages à partir de mon croquis coté ;",
    "vérifier mon modèle et l'exporter en .STL."
  ], "une forme pleine ajoute, un perçage enlève, et Regrouper les assemble. Chaque cote vient de mon croquis.")}
'''

STYLE = """
.formule{display:flex;flex-wrap:wrap;align-items:center;gap:10px;background:var(--surface);border-radius:var(--r);box-shadow:var(--ombre);padding:18px;justify-content:center}
.formule span{border-radius:10px;padding:14px 16px;text-align:center;font-weight:700;line-height:1.3}
.formule small{font-weight:400;font-family:var(--f-mono);font-size:.8rem}
.formule b{font-size:1.6rem;color:var(--muted)}
.f-plein{background:#E0533D;color:#fff}
.f-trou{background:repeating-linear-gradient(45deg,#fff 0 6px,#D7DCE6 6px 12px);border:2px dashed #8A90A6}
.f-res{background:var(--accent-soft);color:var(--accent-ink);border:3px solid #E0533D}
"""

ecrire("09-tinkercad.html", page("9. Atelier Tinkercad", "Atelier <span>Tinkercad</span>", "environ 1 h 30",
    contenu, partie="cours", chapitre=9, css_extra=("boite-composants.css",), style=STYLE))
