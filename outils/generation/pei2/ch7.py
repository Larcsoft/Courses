"""Chapitre 7 · Bien vivre ensemble en ligne.  Depuis fr/pei2/sites-web : python3 ../../../outils/generation/pei2/ch7.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan, code, ecrire, tableau

PRIVE = tableau(["🟢 Je peux publier", "🔴 Je ne publie pas"], [
    ["mon prénom ou un pseudo", "mon nom de famille"],
    ["ma passion, mes dessins, mes astuces", "mon adresse, mon école, mon numéro de téléphone"],
    ["un avatar, un emoji, un dessin de moi", "une photo de mon visage"],
    ["une photo d'un ami <strong>s'il est d'accord</strong> (et ses parents)", "une photo de quelqu'un sans lui demander"],
])

IMAGES = tableau(["D'où vient l'image ?", "Je peux l'utiliser ?", "Ce que j'écris dessous"], [
    ["Je l'ai faite moi-même", "✅ oui", "« Dessin : moi »"],
    ["Un site d'images libres (Wikimedia Commons, Pixabay…)", "✅ oui, en citant l'auteur", "« Photo : Nom de l'auteur, Wikimedia Commons »"],
    ["Une image trouvée sur Google Images", "❌ non, elle appartient à quelqu'un", "je cherche une image libre à la place"],
])

contenu = f'''
  <section id="commencer" data-menu="Pour commencer" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Pour commencer</p>
    <h2 id="t-accroche">Ton site est une petite communauté</h2>
    <p class="lead">Sur ton site, d'autres personnes vont lire, regarder et laisser des messages. Une communauté en ligne marche bien quand chacun s'y sent <strong>respecté</strong> et <strong>en sécurité</strong>. C'est pour cela que ton site a une page « Nos règles » et une page « Messages ».</p>
    <div class="consigne large">
      <p><strong>Discute avec ton voisin (2 minutes).</strong> Sur un jeu, un réseau social ou un groupe de discussion, qu'est-ce qui t'a déjà fait plaisir ? Qu'est-ce qui t'a déjà mis mal à l'aise ?</p>
    </div>
  </section>

  <section id="essentiel" data-menu="L'essentiel" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> L'essentiel</p>
    <h2 id="t-essentiel">4 règles pour bien vivre ensemble en ligne</h2>
    <ol class="mode-emploi">
      <li><b>🤝 Je respecte les autres</b>Derrière chaque écran, il y a une vraie personne. Je n'écris rien que je n'oserais pas dire en face.</li>
      <li><b>💬 Je commente avec bienveillance</b>Je parle du travail, jamais de la personne. Je commence par ce qui est réussi, puis je propose une idée.</li>
      <li><b>🔒 Je protège ma vie privée</b>Et celle des autres. Ce qui est publié en ligne peut être copié et rester très longtemps.</li>
      <li><b>©️ Je respecte le travail des autres</b>Une image ou un texte appartient à son auteur. J'utilise des images libres et je cite l'auteur.</li>
    </ol>
  </section>

  <section id="vie-privee" data-menu="Ma vie privée" data-niveau="2" class="bloc" aria-labelledby="t-prive">
    <h3 id="t-prive" style="font-size:1.35rem">Ce que je publie, ce que je garde pour moi</h3>
    <p>Une <strong>donnée personnelle</strong> est une information qui permet de savoir qui tu es ou de te retrouver. Elle ne va pas sur ton site.</p>
    {PRIVE}
  </section>

  <section id="images" data-menu="Les images des autres" data-niveau="2" class="bloc" aria-labelledby="t-images">
    <h3 id="t-images" style="font-size:1.35rem">Puis-je mettre cette image sur mon site ?</h3>
    <p>Trouver une image sur Internet ne veut pas dire qu'elle est à tout le monde. C'est le <strong>droit d'auteur</strong> : celui qui a fait l'image décide qui peut l'utiliser.</p>
    {IMAGES}
    <p class="prose">💡 Le plus simple pour ton site : tes propres dessins, tes photos (sans visages), ou des emojis.</p>
  </section>

  <section id="commenter" data-menu="Bien commenter" data-niveau="2" class="bloc" aria-labelledby="t-comm">
    <h3 id="t-comm" style="font-size:1.35rem">Un commentaire utile en 2 temps</h3>
    <div class="duo">
      <div class="regle-exemple"><p><strong>❌ Pas utile, et blessant</strong></p><p class="prose">« Ton dessin est nul. »</p></div>
      <div class="regle-exemple"><p><strong>✅ Utile et bienveillant</strong></p><p class="prose">« J'aime beaucoup les couleurs du ciel. Peut-être que le chat pourrait être un peu plus grand ? »</p></div>
    </div>
    <p>1. Ce qui est <strong>réussi</strong>. 2. <strong>Une</strong> idée pour améliorer, sous forme de question ou de proposition.</p>
  </section>

  <section id="harcelement" data-menu="Le cyberharcèlement" data-niveau="2" class="bloc" aria-labelledby="t-harc">
    <h3 id="t-harc" style="font-size:1.35rem">Si ça se passe mal : le cyberharcèlement</h3>
    <p>Moqueries répétées, insultes, photos partagées pour humilier, mise à l'écart d'un groupe : c'est du <strong>harcèlement</strong>, et en ligne il suit la victime partout, même chez elle. Que tu en sois victime ou témoin :</p>
    <ol class="mode-emploi">
      <li><b>Je ne réponds pas</b>Répondre fait souvent durer le problème.</li>
      <li><b>Je garde une preuve</b>Une capture d'écran du message, avec la date.</li>
      <li><b>Je bloque et je signale</b>Sur le site ou l'application.</li>
      <li><b>J'en parle à un adulte de confiance</b>Parent, professeur, CPE, infirmière. En France, le numéro <strong>3018</strong> est gratuit et anonyme.</li>
    </ol>
    <p class="prose">Le témoin a un vrai pouvoir : ne pas rire, ne pas partager, soutenir la victime et prévenir un adulte.</p>
  </section>

  <section id="atelier" data-menu="Atelier : mes règles" class="bloc" aria-labelledby="t-atelier">
    <p class="etiquette"><i>⌨️</i> Atelier</p>
    <h2 id="t-atelier">Écris les règles de ta communauté</h2>
    <div class="consigne large">
      <ol>
        <li>Adapte les 4 règles à <strong>ta</strong> passion (une communauté de musiciens n'a pas tout à fait les mêmes règles qu'une communauté de joueurs).</li>
        <li>Ajoute une 5e règle : que fais-tu si tu vois quelqu'un se faire moquer ?</li>
        <li>Vérifie l'encadré « Besoin d'aide ? », puis copie ta page pour ton fichier <code>regles.html</code>.</li>
      </ol>
    </div>
    <div class="atelier" data-titre="Nos règles" data-composants="regle" data-simple data-hauteur="520"></div>
  </section>

  <section id="a-ecrire" data-menu="À écrire" class="bloc" aria-labelledby="t-ecrire">
    <p class="etiquette"><i>✏️</i> À écrire dans le cahier</p>
    <div class="cahier">
      <h3 id="t-ecrire">Bien vivre ensemble en ligne</h3>
      <ul>
        <li>Derrière chaque écran, il y a une vraie personne : je <strong>respecte</strong> et je commente le travail, pas la personne.</li>
        <li>Une <strong>donnée personnelle</strong> (nom, adresse, école, photo) ne se publie pas.</li>
        <li><strong>Droit d'auteur</strong> : une image appartient à son auteur ; j'utilise des images libres et je cite l'auteur.</li>
        <li>Cyberharcèlement : je ne réponds pas, je garde une preuve, je signale, j'en parle à un adulte.</li>
      </ul>
    </div>
  </section>

  <section id="exercices" data-menu="Exercices sur le site" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Exercices sur le site</p>
    <h2 id="t-exos">À toi de jouer</h2>
    <p><span class="score"></span></p>
    <div class="exos-grille">
      <div class="exo" data-type="associer" data-options="Je peux publier|Je ne publie pas">
        <p class="q">Sur ton site, publier ou pas ?</p>
        <ol>
          <li data-reponse="Je peux publier">Mon pseudo « Lili_dessine »</li>
          <li data-reponse="Je ne publie pas">Le nom de mon collège</li>
          <li data-reponse="Je peux publier">Le dessin de mon chat</li>
          <li data-reponse="Je ne publie pas">Une photo de classe</li>
        </ol>
      </div>
      <div class="exo" data-type="qcm" data-explication="Ce qui est réussi d'abord, puis une idée pour améliorer.">
        <p class="q">Quel commentaire est le plus utile ?</p>
        <div class="choix"><button>« Bof. »</button><button>« Trop beau !!! »</button><button data-ok>« Le décor est très réussi. Et si tu ajoutais une ombre sous le personnage ? »</button><button>« Moi je fais mieux. »</button></div>
      </div>
      <div class="exo" data-type="vraifaux">
        <p class="q">Vrai ou faux ?</p>
        <ol>
          <li data-reponse="faux" data-explication="Elle appartient à son auteur : il faut une image libre, et citer l'auteur.">Une image trouvée sur Google Images peut aller sur mon site.</li>
          <li data-reponse="vrai" data-explication="Il ne faut pas rire, ni partager : on soutient la victime et on prévient un adulte.">Un témoin de harcèlement peut aider la victime.</li>
          <li data-reponse="faux" data-explication="Ce qui est publié peut être copié avant d'être effacé.">Si j'efface un message, il disparaît forcément pour toujours.</li>
        </ol>
      </div>
      <div class="exo" data-type="ordre" data-explication="On ne répond pas, on garde une preuve, on signale, et on en parle.">
        <p class="q">Tu reçois des messages méchants. Remets dans l'ordre.</p>
        <ol>
          <li>Je ne réponds pas.</li>
          <li>Je fais une capture d'écran.</li>
          <li>Je bloque et je signale.</li>
          <li>J'en parle à un adulte de confiance.</li>
        </ol>
      </div>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Exercice dans le cahier" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>📓</i> Exercice dans le cahier</p>
    <h2 id="t-cahier">Trois situations</h2>
    <div class="consigne">
      <p>Pour chaque situation, écris en une ou deux phrases ce que tu fais, et pourquoi.</p>
      <ol>
        <li>Un camarade te demande de mettre sa photo sur ton site.</li>
        <li>Tu trouves une très belle image de dragon sur Internet, pour ta page « Ma passion ».</li>
        <li>Dans les messages de ton site, quelqu'un se moque du dessin d'un autre élève.</li>
      </ol>
    </div>
  </section>

  <section id="plus-loin" data-menu="Pour aller plus loin" class="bloc" aria-labelledby="t-loin">
    <p class="etiquette"><i>🚀</i> Pour aller plus loin</p>
    <details class="loin">
      <summary id="t-loin">Citer l'auteur d'une image dans le HTML</summary>
      <div class="dedans">
        <p>La balise <code>&lt;figure&gt;</code> regroupe une image et sa légende <code>&lt;figcaption&gt;</code> :</p>
        {code("""<figure>
  <img src="dragon.png" alt="Un dragon vert qui vole">
  <figcaption>Image : Nom de l'auteur, Wikimedia Commons</figcaption>
</figure>""")}
      </div>
    </details>
    <details class="loin">
      <summary>Les licences Creative Commons</summary>
      <div class="dedans">
        <p>Beaucoup d'images libres portent un petit code, comme <strong>CC BY</strong>. <strong>CC</strong> veut dire que l'auteur autorise à réutiliser son œuvre ; <strong>BY</strong> veut dire « à condition de citer son nom ».</p>
      </div>
    </details>
  </section>
{bilan([
    "dire ce que je peux publier et ce que je garde pour moi ;",
    "choisir une image que j'ai le droit d'utiliser et citer son auteur ;",
    "écrire un commentaire utile et bienveillant ;",
    "savoir quoi faire face au cyberharcèlement, comme victime ou comme témoin."
  ], "derrière chaque écran, il y a une vraie personne. Je protège ma vie privée, je respecte le travail des autres, et je parle à un adulte si ça se passe mal.")}
'''

STYLE = ".regle-exemple{background:var(--surface);border-radius:var(--r);box-shadow:var(--ombre);padding:14px 18px}"

ecrire("07-vivre-ensemble.html", page("7. Bien vivre ensemble en ligne", "Bien vivre ensemble <span>en ligne</span>",
    "environ 1 h", contenu, partie="cours", chapitre=7, css_extra=("boite-composants.css",), style=STYLE))
