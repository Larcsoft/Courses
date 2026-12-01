import sys, os, math; sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan

# Smiley vectoriel (repère 0-100) : utilisé partout dans la page
SMILE = 'M28.35 57.5 A25 25 0 0 0 71.65 57.5'
def smiley_vec():
    return ('<circle cx="50" cy="50" r="44" fill="#F2C705" stroke="#1B1F2E" stroke-width="3"/>'
            '<circle cx="35" cy="38" r="6" fill="#1B1F2E"/><circle cx="65" cy="38" r="6" fill="#1B1F2E"/>'
            f'<path d="{SMILE}" fill="none" stroke="#1B1F2E" stroke-width="5" stroke-linecap="round"/>')

def smiley_pix(n=20):
    """Le même smiley échantillonné sur une grille n × n : une vraie image matricielle."""
    s = 100 / n; out = []
    for j in range(n):
        for i in range(n):
            x, y = (i + .5) * s, (j + .5) * s
            d = math.hypot(x - 50, y - 50)
            col = None
            if d <= 45.5: col = "#F2C705"
            if 41 < d <= 46.5: col = "#1B1F2E"
            if math.hypot(x - 35, y - 38) <= 6.5 or math.hypot(x - 65, y - 38) <= 6.5: col = "#1B1F2E"
            a = math.degrees(math.atan2(y - 45, x - 50))
            if 22 <= a <= 158 and abs(math.hypot(x - 50, y - 45) - 25) <= 4: col = "#1B1F2E"
            if col: out.append(f'<rect x="{i*s:.2f}" y="{j*s:.2f}" width="{s+.05:.2f}" height="{s+.05:.2f}" fill="{col}"/>')
    return '<g shape-rendering="crispEdges">' + "".join(out) + "</g>"

style = """
.zoom{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:16px;display:grid;gap:14px}
.zoom .paire{display:grid;grid-template-columns:repeat(2,minmax(0,240px));gap:20px;justify-content:center}
.zoom figure{margin:0;display:grid;gap:6px;text-align:center;font-weight:600}
.zoom canvas,.zoom svg{width:100%;aspect-ratio:1;height:auto;border-radius:12px;background:#F4F6FA;display:block}
.zoom label{display:flex;gap:12px;align-items:center;justify-content:center;font-weight:600}
.zoom input[type=range]{width:min(320px,60vw);accent-color:#E07B12}
.zoom .info{text-align:center;color:var(--muted)}
.deux-types{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px}
table.formats{width:100%;border-collapse:collapse;background:#fff;box-shadow:var(--ombre);border-radius:var(--r);overflow:hidden}
table.formats th,table.formats td{padding:10px 12px;text-align:left;border-bottom:1px solid #E6E9F0;vertical-align:top}
table.formats th{background:#204394;color:#fff;font-weight:600}
table.formats td:first-child{font-family:"Roboto Mono",monospace;font-weight:700;color:#204394}
.tableau-wrap{overflow-x:auto}
"""

contenu = """
  <section id="commencer" data-menu="Pour commencer" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Pour commencer</p>
    <h2 id="t-accroche">Pourquoi l'une devient-elle floue ?</h2>
    <div class="accroche">
      <figure>
        <svg viewBox="0 0 100 100" role="img" aria-label="Smiley agrandi fait de petits carrés visibles">""" + smiley_pix() + """</svg>
        <figcaption>Image A, agrandie 10 fois</figcaption>
      </figure>
      <figure>
        <svg viewBox="0 0 100 100" role="img" aria-label="Smiley agrandi, toujours parfaitement net">""" + smiley_vec() + """</svg>
        <figcaption>Image B, agrandie 10 fois</figcaption>
      </figure>
      <p class="question">Au départ, les deux smileys étaient identiques et tout petits. Une fois agrandie, l'image A montre des <strong>escaliers</strong> et des petits carrés, alors que l'image B reste <strong>parfaitement nette</strong>. Elles ne sont pas fabriquées de la même façon : c'est ce que tu vas découvrir.</p>
    </div>
  </section>

  <section id="essentiel" data-menu="L'essentiel" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> L'essentiel</p>
    <h2 id="t-essentiel">Deux familles d'images</h2>
    <div class="deux-types">
      <article class="carte">
        <h3><b>1</b> L'image matricielle</h3>
        <svg viewBox="0 0 100 60" aria-hidden="true"><g transform="translate(20 0) scale(.6)">""" + smiley_pix(20) + """</g></svg>
        <p>Elle est faite d'une grille de <strong>pixels</strong> : de tout petits carrés d'une seule couleur. Si on l'agrandit trop, on voit les carrés : elle se <strong>pixellise</strong>.</p>
        <p class="emo">Exemples : les <strong>photos</strong>, les captures d'écran, les dessins faits dans <strong>Paint.net</strong></p>
      </article>
      <article class="carte">
        <h3><b>2</b> L'image vectorielle</h3>
        <svg viewBox="0 0 100 60" aria-hidden="true"><g transform="translate(20 0) scale(.6)">""" + smiley_vec() + """</g></svg>
        <p>Elle est faite de <strong>formes calculées</strong> par l'ordinateur : des lignes, des courbes et des couleurs. On peut l'agrandir autant qu'on veut, elle reste <strong>nette</strong>.</p>
        <p class="emo">Exemples : les <strong>logos</strong>, les <strong>pictogrammes</strong>, les icônes et les formes de <strong>Canva</strong></p>
      </article>
    </div>

    <div class="zoom">
      <p><strong>🔍 Le zoom</strong> : déplace le curseur pour agrandir les deux images en même temps.</p>
      <div class="paire">
        <figure><canvas id="z-pix" width="480" height="480" aria-label="Image matricielle agrandie"></canvas>Matricielle</figure>
        <figure><svg id="z-vec" viewBox="0 0 100 100" aria-label="Image vectorielle agrandie">""" + smiley_vec() + """</svg>Vectorielle</figure>
      </div>
      <label>Zoom <input type="range" id="z-niveau" min="1" max="10" step="1" value="1"> <output id="z-val">× 1</output></label>
      <p class="info" id="z-info" aria-live="polite"></p>
    </div>

    <h3>La résolution</h3>
    <p>La <strong>résolution</strong>, c'est le nombre de pixels d'une image : sa largeur × sa hauteur. Par exemple, une photo de <strong>4000 × 3000 pixels</strong> contient 12 millions de pixels. Plus il y a de pixels, plus on peut agrandir ou imprimer l'image sans qu'elle devienne floue… mais plus le fichier est <strong>lourd</strong>.</p>

    <h3>Les formats d'image</h3>
    <p>Le <strong>format</strong> se lit à la fin du nom du fichier, après le point : <code>affiche.png</code>, <code>photo.jpg</code>.</p>
    <div class="tableau-wrap">
      <table class="formats">
        <thead><tr><th>Format</th><th>Famille</th><th>À utiliser pour…</th><th>Fond transparent ?</th></tr></thead>
        <tbody>
          <tr><td>JPG</td><td>matricielle</td><td>les <strong>photos</strong> (fichier léger)</td><td>non</td></tr>
          <tr><td>PNG</td><td>matricielle</td><td>les images avec du <strong>texte</strong>, les captures d'écran, les logos détourés</td><td><strong>oui</strong></td></tr>
          <tr><td>GIF</td><td>matricielle</td><td>les petites <strong>animations</strong> qui tournent en boucle</td><td>oui (simple)</td></tr>
          <tr><td>SVG</td><td>vectorielle</td><td>les <strong>logos</strong>, icônes et pictogrammes</td><td><strong>oui</strong></td></tr>
          <tr><td>PDF</td><td>document (les deux)</td><td>le document <strong>final</strong> à imprimer ou à rendre</td><td>–</td></tr>
        </tbody>
      </table>
    </div>
  </section>

  <section id="a-ecrire" data-menu="À écrire" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>✏️</i> À écrire dans le cahier</p>
    <div class="cahier">
      <h3 id="t-cahier">Chapitre 5 · Les images numériques</h3>
      <p>Une image <strong>matricielle</strong> est une grille de <strong>pixels</strong> (photos, Paint.net). Trop agrandie, elle se pixellise.</p>
      <p>Une image <strong>vectorielle</strong> est faite de formes calculées (logos, pictogrammes, Canva). Elle reste nette à toutes les tailles.</p>
      <p>La <strong>résolution</strong> est le nombre de pixels : largeur × hauteur.</p>
      <p>Formats : <strong>JPG</strong> pour les photos, <strong>PNG</strong> pour la transparence, <strong>GIF</strong> pour les animations, <strong>SVG</strong> pour les logos, <strong>PDF</strong> pour le document final.</p>
    </div>
  </section>

  <section id="exercices" data-menu="Exercices" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Exercices sur le site</p>
    <h2 id="t-exos">À toi de jouer</h2>
    <p><span class="score"></span></p>

    <div class="exo" data-type="qcm" data-explication="Une image vectorielle reste nette, même agrandie sur 3 mètres.">
      <p class="q">1. Le logo de ton club doit être imprimé sur une banderole de 3 mètres. Quel type d'image faut-il ?</p>
      <div class="choix">
        <button data-indice="Une image matricielle agrandie à 3 mètres deviendrait floue et pixellisée.">Une image matricielle</button>
        <button data-ok>Une image vectorielle</button>
        <button data-indice="Une capture d'écran est une petite image matricielle : elle serait très floue.">Une capture d'écran du logo</button>
      </div>
    </div>

    <div class="exo" data-type="associer" data-options="JPG|PNG|GIF|SVG|PDF" data-explication="Chaque format a son métier : choisis-le selon ce que tu veux faire de l'image.">
      <p class="q">2. Quel format choisir pour…</p>
      <ol>
        <li data-reponse="JPG">une photo de vacances à envoyer à ta famille</li>
        <li data-reponse="PNG">un logo détouré, sans fond, à poser sur ton affiche Canva</li>
        <li data-reponse="GIF">une petite animation qui tourne en boucle</li>
        <li data-reponse="SVG">une icône qui doit rester nette à toutes les tailles</li>
        <li data-reponse="PDF">ton infographie finale, à imprimer et à rendre</li>
      </ol>
    </div>

    <div class="exo" data-type="qcm" data-explication="4000 × 3000 = 12 millions de pixels : assez de détails pour un grand tirage.">
      <p class="q">3. Laquelle de ces photos donnera la meilleure qualité imprimée en grand ?</p>
      <div class="choix">
        <button data-indice="200 × 150, c'est à peine 30 000 pixels : imprimée en grand, elle sera floue.">200 × 150 pixels</button>
        <button data-indice="800 × 600, c'est bien pour un écran, mais trop peu pour un grand tirage.">800 × 600 pixels</button>
        <button data-ok>4000 × 3000 pixels</button>
      </div>
    </div>

    <div class="exo" data-type="vraifaux">
      <p class="q">4. Vrai ou faux ?</p>
      <ol>
        <li data-reponse="vrai" data-explication="Un appareil photo enregistre une grille de pixels.">Une photo prise avec un téléphone est une image matricielle.</li>
        <li data-reponse="faux" data-explication="Le JPG n'a pas de transparence : le fond devient blanc. Utilise le PNG.">Le format JPG garde le fond transparent.</li>
        <li data-reponse="vrai" data-explication="Chaque pixel prend de la place dans le fichier.">Plus une image a de pixels, plus le fichier est lourd.</li>
        <li data-reponse="faux" data-explication="Agrandir n'ajoute pas de détails : l'ordinateur grossit les pixels qui existent déjà.">Agrandir une petite photo dans Paint.net la rend plus nette.</li>
      </ol>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Exercice cahier" class="bloc" aria-labelledby="t-cahier2">
    <p class="etiquette"><i>📓</i> Exercice dans le cahier</p>
    <h2 id="t-cahier2">La chasse aux images</h2>
    <div class="consigne">
      <ol>
        <li>Recopie le tableau des formats (Format, Famille, À utiliser pour…, Transparent ?).</li>
        <li>Ajoute une dernière colonne : <strong>« Dans mon infographie »</strong>. Pour chaque format, écris une image de ton futur projet qui l'utilisera, ou « non utilisé ».</li>
        <li>Autour de toi (affiches du collège, écran, emballages), trouve <strong>3 images</strong>. Pour chacune, écris si elle est plutôt <strong>matricielle</strong> ou <strong>vectorielle</strong>, et pourquoi.</li>
      </ol>
      <p><strong>Défi :</strong> dessine sur du papier quadrillé un pictogramme de 10 × 10 carreaux, en coloriant chaque carreau d'une seule couleur. Tu viens de faire une image matricielle de 100 pixels !</p>
    </div>
  </section>

  <section id="plus-loin" data-menu="Pour aller plus loin" class="bloc">
    <details class="loin">
      <summary><span>🚀</span> Pour aller plus loin</summary>
      <div class="dedans">
        <p><strong>Le poids d'un fichier</strong> se mesure en octets : un <strong>Ko</strong> (kilo-octet) vaut environ mille octets, un <strong>Mo</strong> (méga-octet) environ un million. Une photo de téléphone pèse souvent 3 à 5 Mo ; un pictogramme SVG, quelques Ko seulement.</p>
        <p><strong>La compression</strong> : pour alléger une photo, le JPG supprime des détails que l'œil remarque peu. Si on compresse trop, des petits pâtés apparaissent autour des contours. Le PNG, lui, compresse sans rien perdre, mais pèse plus lourd.</p>
        <p><strong>L'impression</strong> : un imprimeur demande souvent <strong>300 ppp</strong> (pixels par pouce). Pour une feuille A4, il faut donc environ 2480 × 3508 pixels.</p>
        <p><strong>Vectoriser</strong> : certains logiciels savent transformer une image matricielle en image vectorielle en traçant ses contours. Cela marche bien pour un logo simple, mal pour une photo.</p>
      </div>
    </details>
  </section>
""" + bilan([
    "expliquer ce qu'est un pixel ;",
    "distinguer une image matricielle d'une image vectorielle ;",
    "dire ce qu'est la résolution d'une image ;",
    "choisir le bon format : JPG, PNG, GIF, SVG ou PDF."], "une photo est faite de pixels, un logo de formes ; on choisit le format selon l'usage.") + """
<script>
/* Zoom comparé : le même smiley en pixels (canevas) et en vecteurs (SVG) */
(function(){
  var N = 100, cible = document.getElementById("z-pix"), svg = document.getElementById("z-vec");
  var curseur = document.getElementById("z-niveau"), val = document.getElementById("z-val"), info = document.getElementById("z-info");
  var source = document.createElement("canvas"); source.width = N; source.height = N;
  var s = source.getContext("2d");
  s.fillStyle = "#F2C705"; s.strokeStyle = "#1B1F2E"; s.lineWidth = 3;
  s.beginPath(); s.arc(50, 50, 44, 0, 2 * Math.PI); s.fill(); s.stroke();
  s.fillStyle = "#1B1F2E";
  s.beginPath(); s.arc(35, 38, 6, 0, 2 * Math.PI); s.fill();
  s.beginPath(); s.arc(65, 38, 6, 0, 2 * Math.PI); s.fill();
  s.lineWidth = 5; s.lineCap = "round"; s.stroke(new Path2D("M28.35 57.5 A25 25 0 0 0 71.65 57.5"));
  var c = cible.getContext("2d");
  function maj(){
    var z = +curseur.value, taille = N / z, x = 36 - taille / 2, y = 42 - taille / 2;
    if (z === 1) { x = 0; y = 0; }
    x = Math.max(0, Math.min(N - taille, x)); y = Math.max(0, Math.min(N - taille, y));
    c.imageSmoothingEnabled = false;
    c.fillStyle = "#F4F6FA"; c.fillRect(0, 0, cible.width, cible.height);
    c.drawImage(source, x, y, taille, taille, 0, 0, cible.width, cible.height);
    svg.setAttribute("viewBox", x + " " + y + " " + taille + " " + taille);
    val.textContent = "× " + z;
    info.textContent = z === 1 ? "À cette taille, les deux images se ressemblent." :
      "Tu vois " + Math.round(taille) + " × " + Math.round(taille) + " pixels de l'image matricielle : chaque carré est un pixel. L'image vectorielle, elle, est recalculée et reste nette.";
  }
  curseur.addEventListener("input", maj); maj();
})();
</script>"""

open(sys.argv[1], "w").write(page(5, "Les images numériques", "Les images <span>numériques</span>", "environ 1 h", contenu, "", style))
