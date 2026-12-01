import sys; sys.path.insert(0, __import__("os").path.dirname(__file__))
from gabarit import page, bilan

style = """
.f-serif{font-family:"Playfair Display",Georgia,serif}
.f-sans{font-family:"Roboto",Arial,sans-serif}
.f-atk{font-family:"Atkinson Hyperlegible",sans-serif}
.f-script{font-family:"Caveat",cursive}
.f-peur{font-family:"Creepster",fantasy}
.f-fete{font-family:"Fredoka",sans-serif}
.f-mono{font-family:"Roboto Mono",monospace}
.invit{display:grid;place-items:center;text-align:center;min-height:170px;border-radius:12px;padding:16px;font-size:clamp(1.5rem,4vw,2.3rem);line-height:1.1}
.invit.a{background:#1a1a1a;color:#9b1c1c}
.invit.b{background:#FFF3C4;color:#E07B12}
.invit.b span{color:#0E87B5}
.famille .ech{font-size:2.6rem;line-height:1.1;background:var(--paper);border-radius:8px;padding:10px 12px;display:block}
.hier{background:var(--paper);border-radius:12px;padding:18px;display:grid;gap:6px;max-width:520px}
.hier .h1{font-family:var(--f-display);font-weight:800;font-size:2rem;line-height:1.05}
.hier .h2{font-weight:700;font-size:1.25rem;color:var(--accent-ink)}
.hier .h3{font-size:1rem}
.hier .h4{font-size:.75rem;color:var(--muted)}
.regles{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px}
.regles div{background:var(--surface);border:1.5px solid var(--line);border-radius:var(--r);padding:14px}
.regles b{display:block;font-family:var(--f-display);font-size:1.05rem;margin-bottom:4px}
.exo li .ech{font-size:1.6rem;margin-right:6px}
.exo .choix button .ech{font-size:1.25rem;line-height:1.2;display:block;padding:6px 0}
.demo-espace{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.demo-espace p{background:var(--paper);border-radius:8px;padding:10px;font-size:.95rem}
@media (max-width:640px){.demo-espace{grid-template-columns:1fr}}
"""

contenu = """
  <figure class="photo">
    <img src="images/photo-caracteres-bois.jpg" alt="Anciens caractères d'imprimerie en bois, lettres de toutes tailles posées en vrac" width="960" height="720">
    <figcaption>Avant les ordinateurs, chaque lettre était un petit objet en bois ou en métal. À l’origine, une « police » était la liste complète des lettres d’un même style.
      <span class="credit">Photo : Michellecornelison, « <a href="https://commons.wikimedia.org/wiki/File:Wood_letterpress_type.jpg">Wood letterpress type</a> », licence <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.fr">CC BY-SA 4.0</a>, via Wikimedia Commons (recadrée).</span></figcaption>
  </figure>
  <!-- 1. Accroche émotion -->
  <section id="commencer" data-menu="Pour commencer" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Pour commencer</p>
    <h2 id="t-accroche">Les mêmes mots, deux fêtes très différentes</h2>
    <div class="accroche">
      <figure>
        <div class="invit a f-peur" role="img" aria-label="Joyeux anniversaire Léa, écrit dans une police qui dégouline, rouge sombre sur fond noir">Joyeux anniversaire Léa !</div>
        <figcaption>Invitation A</figcaption>
      </figure>
      <figure>
        <div class="invit b f-fete" role="img" aria-label="Joyeux anniversaire Léa, écrit dans une police ronde, orange et bleu sur fond jaune">Joyeux <span>anniversaire</span> Léa !</div>
        <figcaption>Invitation B</figcaption>
      </figure>
      <p class="question">À quelle fête as-tu envie d'aller ? Les mots sont <strong>exactement les mêmes</strong>. Seule la <strong>police</strong> (la forme des lettres) a changé… et pourtant, l'invitation A fait presque peur ! La typographie, c'est l'art de choisir et d'organiser les lettres.</p>
    </div>
  </section>

  <!-- 2. L'essentiel -->
  <section id="essentiel" data-menu="L'essentiel" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> L'essentiel</p>
    <h2 id="t-essentiel">Les 4 familles de polices</h2>
    <p class="lead">Il existe des milliers de polices, mais elles se rangent presque toutes dans <strong>4 familles</strong>. Chaque famille fait ressentir quelque chose.</p>
    <div class="cartes">
      <article class="carte famille">
        <h3><b>1</b> Avec empattement</h3>
        <span class="ech f-serif">Bonjour</span>
        <p>Les lettres ont de petits « pieds » au bout des traits. On les trouve dans les livres et les journaux.</p>
        <p class="emo">Impression : <strong>sérieux, tradition, élégance</strong></p>
      </article>
      <article class="carte famille">
        <h3><b>2</b> Bâton</h3>
        <span class="ech f-sans">Bonjour</span>
        <p>Des lettres simples, sans pieds. Très lisibles, surtout sur un écran. C'est la police de ce site !</p>
        <p class="emo">Impression : <strong>moderne, clair, neutre</strong></p>
      </article>
      <article class="carte famille">
        <h3><b>3</b> Manuscrite</h3>
        <span class="ech f-script">Bonjour</span>
        <p>Elle imite l'écriture à la main. À garder pour un titre court ou une signature.</p>
        <p class="emo">Impression : <strong>douceur, proximité, émotion personnelle</strong></p>
      </article>
      <article class="carte famille">
        <h3><b>4</b> Décorative</h3>
        <span class="ech"><span class="f-fete">Bonjour</span> <span class="f-peur">Bonjour</span></span>
        <p>Des formes originales, parfois très surprenantes. Seulement pour un mot ou un titre.</p>
        <p class="emo">Impression : <strong>très forte</strong> (la fête, la peur, l'enfance…)</p>
      </article>
    </div>

    <h3>La hiérarchie : ce qu'on lit en premier</h3>
    <p>Pour guider le lecteur, on joue sur la <strong>taille</strong> et la <strong>graisse</strong> (l'épaisseur des lettres). L'œil lit d'abord ce qui est le plus gros et le plus épais.</p>
    <div class="hier" aria-label="Exemple de hiérarchie : un titre, un sous-titre, un texte, une source">
      <span class="h1">Sauvons l'eau</span>
      <span class="h2">1 personne sur 4 n'a pas d'eau potable</span>
      <span class="h3">Fermer le robinet en se brossant les dents économise jusqu'à 12 litres d'eau.</span>
      <span class="h4">Source : à citer dans ton infographie</span>
    </div>

    <h3>3 règles pour être lisible</h3>
    <div class="regles">
      <div><b>2 polices maximum</b>Une pour les titres, une pour le texte. Au-delà, l'affiche devient brouillonne.</div>
      <div><b>Pas de longs textes difficiles</b>Les MAJUSCULES, l'<em>italique</em> et les polices décoratives fatiguent les yeux sur un long texte.</div>
      <div><b>Assez grand, assez contrasté</b>Souviens-toi du groupe 1 de l'activité conceptuelle : sur une affiche, au moins 72 points pour un titre, 36 pour le texte.</div>
    </div>
  </section>

  <!-- 3. À écrire dans le cahier -->
  <section id="a-ecrire" data-menu="À écrire" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>✏️</i> À écrire dans le cahier</p>
    <div class="cahier">
      <h3 id="t-cahier">Chapitre 2 · La typographie</h3>
      <p>Il existe 4 familles de polices : <strong>avec empattement, bâton, manuscrite et décorative</strong>. Chacune fait ressentir quelque chose (sérieux, modernité, douceur, fête…).</p>
      <p>Pour créer une <strong>hiérarchie</strong>, je joue sur la taille et la graisse : le plus important est le plus gros et le plus épais.</p>
      <p>Règle d'or : <strong>2 polices maximum</strong>, et une police lisible pour le texte.</p>
    </div>
  </section>

  <!-- 4. Exercices sur le site -->
  <section id="exercices" data-menu="Exercices" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Exercices sur le site</p>
    <h2 id="t-exos">À toi de jouer</h2>
    <p><span class="score"></span></p>

    <div class="exo" data-type="associer" data-options="Avec empattement|Bâton|Manuscrite|Décorative" data-explication="Tu reconnais les 4 familles.">
      <p class="q">1. À quelle famille appartient chaque police ?</p>
      <ol>
        <li data-reponse="Manuscrite"><span class="ech f-script">Merci beaucoup</span></li>
        <li data-reponse="Avec empattement"><span class="ech f-serif">Merci beaucoup</span></li>
        <li data-reponse="Décorative"><span class="ech f-peur">Merci beaucoup</span></li>
        <li data-reponse="Bâton"><span class="ech f-sans">Merci beaucoup</span></li>
      </ol>
    </div>

    <div class="exo" data-type="qcm" data-explication="Pour un message de sécurité, il faut être lu vite et de loin : une police bâton, grasse, sans fantaisie.">
      <p class="q">2. Pour une affiche « Attention : sol glissant » dans un couloir, quelle police choisir ?</p>
      <div class="choix">
        <button data-indice="Elle attire l'œil, mais elle fait penser à un film d'horreur et se lit mal de loin."><span class="ech f-peur">Attention : sol glissant</span>A</button>
        <button data-indice="Jolie, mais une écriture à la main se lit lentement. Ici, il faut comprendre en une seconde."><span class="ech f-script">Attention : sol glissant</span>B</button>
        <button data-ok><span class="ech f-sans" style="font-weight:700">Attention : sol glissant</span>C</button>
      </div>
    </div>

    <div class="exo" data-type="qcm" data-explication="L'écriture manuscrite donne l'impression d'un message personnel, écrit avec le cœur.">
      <p class="q">3. Une carte pour dire merci à ta grand-mère : quelle police fait ressentir le plus de douceur ?</p>
      <div class="choix">
        <button data-indice="Cette police technique paraît froide, comme un message d'ordinateur."><span class="ech f-mono">Merci Mamie</span>A</button>
        <button data-ok><span class="ech f-script" style="font-size:1.7rem">Merci Mamie</span>B</button>
        <button data-indice="Elle fait plutôt peur ! Ce n'est pas l'émotion voulue."><span class="ech f-peur">Merci Mamie</span>C</button>
      </div>
    </div>

    <div class="exo" data-type="ordre" data-explication="Du plus important au moins important : c'est la hiérarchie.">
      <p class="q">4. Remets les textes d'une infographie dans l'ordre de la hiérarchie : du plus gros (lu en premier) au plus petit.</p>
      <ol>
        <li>Le titre : « Sauvons l'eau »</li>
        <li>Le chiffre clé : « 1 personne sur 4 n'a pas d'eau potable »</li>
        <li>Le texte d'explication</li>
        <li>La source</li>
      </ol>
    </div>

    <div class="exo" data-type="vraifaux">
      <p class="q">5. Vrai ou faux ?</p>
      <ol>
        <li data-reponse="faux" data-explication="Au-delà de 2 polices, l'affiche paraît désordonnée et se lit mal.">Plus on met de polices différentes, plus l'affiche est réussie.</li>
        <li data-reponse="vrai" data-explication="En majuscules, tous les mots ont la même forme de rectangle : l'œil les reconnaît moins vite.">Un long texte en MAJUSCULES est plus difficile à lire.</li>
        <li data-reponse="faux" data-explication="La manuscrite est réservée aux titres courts : sur un long texte, elle fatigue les yeux.">Une police manuscrite est idéale pour un long paragraphe.</li>
        <li data-reponse="vrai" data-explication="Le gras crée une hiérarchie : il attire l'œil sur l'essentiel.">Le gras sert à faire ressortir les mots importants.</li>
      </ol>
    </div>
  </section>

  <!-- 5. Exercice dans le cahier -->
  <section id="exercice-cahier" data-menu="Exercice cahier" class="bloc" aria-labelledby="t-cahier2">
    <p class="etiquette"><i>📓</i> Exercice dans le cahier</p>
    <h2 id="t-cahier2">Mon prénom en trois émotions</h2>
    <div class="consigne">
      <ol>
        <li>Écris ton prénom <strong>3 fois</strong>, en grand, sur trois lignes.</li>
        <li>Ligne 1 : un prénom <strong>joyeux</strong>. Ligne 2 : un prénom <strong>en colère</strong>. Ligne 3 : un prénom <strong>qui a peur</strong>.</li>
        <li>Invente la forme des lettres : épaisses ou fines, rondes ou pointues, droites ou penchées, serrées ou espacées…</li>
        <li>À côté de chaque ligne, note la <strong>famille</strong> la plus proche et explique ton choix en une phrase.</li>
      </ol>
      <p><strong>Test :</strong> cache les mots « joyeux », « colère » et « peur », puis montre tes prénoms à un voisin. Retrouve-t-il les trois émotions ?</p>
    </div>
  </section>

  <!-- 6. Pour aller plus loin -->
  <section id="plus-loin" data-menu="Pour aller plus loin" class="bloc">
    <details class="loin">
      <summary><span>🚀</span> Pour aller plus loin</summary>
      <div class="dedans">
        <p><strong>L'interlignage et l'espacement</strong> : l'espace entre les lignes et entre les lettres change aussi la lecture.</p>
        <div class="demo-espace">
          <p style="line-height:1.05;letter-spacing:-.03em">Texte serré : les lignes se touchent presque, on se sent étouffé et la lecture est difficile.</p>
          <p style="line-height:1.9;letter-spacing:.03em">Texte aéré : les lignes respirent, on lit facilement et l'on se sent calme.</p>
        </div>
        <p><strong>Les droits des polices</strong> : une police est une création, elle a un auteur. Pour tes projets, choisis des polices <strong>libres</strong> (par exemple sur Google Fonts) ou celles déjà installées dans Canva et Word.</p>
        <p><strong>Une police pour mieux lire</strong> : la police <em class="f-atk">Atkinson Hyperlegible</em> a été dessinée pour les personnes qui voient mal. Compare ses lettres <span class="f-atk" style="font-size:1.3rem">I l 1</span> : elles ne se ressemblent pas, pour ne jamais être confondues.</p>
      </div>
    </details>
  </section>
""" + bilan([
    "nommer et reconnaître les 4 familles de polices ;",
    "choisir une police selon l'émotion à faire ressentir ;",
    "créer une hiérarchie avec la taille et la graisse ;",
    "appliquer la règle des 2 polices maximum."], "une police se lit… et se ressent.")

open(sys.argv[1], "w").write(page(2, "La typographie", "La <span>typographie</span>", "environ 1 h", contenu,
     "family=Playfair+Display:wght@600&family=Caveat:wght@600&family=Creepster&family=Fredoka:wght@600&family=Atkinson+Hyperlegible", style))
