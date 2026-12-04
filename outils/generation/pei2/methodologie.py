"""Méthodologie (espace du cours) : de l'idée d'un site à un projet clair et spécifiable.
Depuis fr/pei2/sites-web : python3 ../../../outils/generation/pei2/methodologie.py  → methodologie.html
Demande de l'enseignant (2026-12-04). Exemple fil rouge : Awa et la pâtisserie (autre contexte que celui des élèves)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan, ecrire, tableau

def ch(n, nom, f):
    return f'<a class="hors-sites" href="{f}">chapitre {n}</a><span class="dans-sites">chapitre {n} · {nom}</span>'

def etape(n, ident, menu, titre, question, faire, exemple, piege=""):
    pg = f'<p class="piege">⚠️ {piege}</p>' if piege else ""
    return f'''
  <section id="{ident}" data-menu="{n}. {menu}" class="bloc" aria-labelledby="t-{ident}">
    <p class="etiquette"><i>🧭</i> Étape {n}</p>
    <h2 id="t-{ident}">{titre}</h2>
    <p class="consigne large">❓ {question}</p>
    {faire}
    {pg}
    <details class="ailleurs" open><summary>💡 Exemple d'Awa</summary>{exemple}</details>
  </section>'''

CHAINE = """<ol class="mode-emploi">
<li><b>Mon idée</b>Un site sur ma passion créative.</li>
<li><b>Le problème</b>Ce qui ne va pas aujourd'hui.</li>
<li><b>Le client</b>Qui vit ce problème ? Moi d'abord.</li>
<li><b>Le besoin</b>Expliqué et justifié.</li>
<li><b>La structure</b>La carte mentale de mon site.</li>
<li><b>Les contenus</b>Textes, images, vidéos, page par page.</li>
<li><b>Le plan de recherche</b>Un tableau, chaque ligne numérotée.</li>
<li><b>La hiérarchie</b>Principale ou secondaire, un rang, une justification.</li>
<li><b>Les résultats</b>Sous le tableau, avec les sources.</li>
<li><b>Les sites qui existent</b>Ce que je reprends, ce que j'évite.</li>
<li><b>Le projet spécifiable</b>Chaque résultat devient un critère vérifiable.</li>
</ol>"""

E = []
E.append(etape(1, "idee", "Mon idée", "Mon idée en une phrase",
  "De quoi veux-tu parler, et qu'est-ce que tu crées ?",
  "<p><strong>Écris</strong> ton idée en une phrase : « Je veux faire un site sur … ». Vérifie que c'est une <strong>passion créative</strong> : une activité où tu <strong>crées quelque chose</strong>. Par exemple :</p><ul class='passions'><li>🎵 la création musicale</li><li>🎤 le chant, le slam, le rap</li><li>⚽ un sport précis : freestyle, skate, gymnastique</li><li>💃 la danse</li><li>🎨 la peinture</li><li>✏️ le dessin, le manga, la BD</li><li>🔨 le bricolage</li><li>🧵 la couture, la mode</li><li>💇 les tresses, la coiffure</li><li>🍰 la cuisine, la pâtisserie</li><li>📷 la photo</li><li>🎬 la vidéo, le montage</li><li>✍️ l'écriture, les contes</li><li>🌱 le jardinage</li><li>🎲 inventer des jeux</li><li>💻 coder un jeu</li></ul><p>Regarder des séries ou jouer à un jeu ne compte pas : tu ne crées rien.</p><p>Une idée n'est pas encore un projet : on ne sait pas encore <em>pour qui</em>, ni <em>pourquoi</em>.</p>",
  "<p>« Je veux faire un site sur la pâtisserie. Je crée des gâteaux et des biscuits. »</p>"))
E.append(etape(2, "probleme", "Le problème", "De l'idée au problème",
  "Quel problème peut m'amener à créer un site internet sur ma passion créative ?",
  "<p>Voici 22 problèmes, rangés en 5 familles. Ouvre chaque famille. Lis chaque problème et demande-toi : <em>est-ce que je l'ai déjà vécu, ou vu chez quelqu'un ?</em></p><div class='familles'><details><summary>😶 Je suis seul(e) avec ma passion</summary><ul><li>Personne autour de moi ne pratique ma passion.</li><li>Je ne sais pas où trouver d'autres jeunes qui ont la même passion.</li><li>Les nouveaux du club ne connaissent personne et restent dans leur coin.</li><li>Ma famille ou mes amis ne comprennent pas ma passion.</li></ul></details><details><summary>🙈 Je n'ose pas montrer mes créations</summary><ul><li>Quand je poste une création, personne ne répond.</li><li>J'ai peur d'être jugé(e), alors je garde mes créations pour moi.</li><li>Mes créations sont copiées ou reprises sans mon nom.</li><li>Les commentaires parlent de moi, pas de ma création.</li></ul></details><details><summary>😠 On se moque, on m'exclut</summary><ul><li>On se moque de moi à cause de ma passion.</li><li>Des préjugés : « la couture, c'est pour les filles », « la danse, ce n'est pas pour les garçons ».</li><li>Je reçois des messages méchants en privé.</li><li>On m'a retiré(e) du groupe, ou on ne m'invite pas.</li><li>On se moque de mon physique dans mes vidéos de danse ou de sport.</li></ul></details><details><summary>📚 J'ai du mal à apprendre et à progresser</summary><ul><li>Les tutoriels sont en anglais ou trop difficiles pour moi.</li><li>Sur Internet, les conseils sont faux ou se contredisent.</li><li>Je ne sais pas par où commencer.</li><li>Le matériel est cher, et je ne sais pas comment faire avec ce que j'ai.</li><li>Personne ne me dit ce que je peux améliorer.</li></ul></details><details><summary>⚠️ Le groupe en ligne n'est pas sûr</summary><ul><li>Le groupe n'a pas de règles, chacun fait ce qu'il veut.</li><li>Quand quelqu'un est blessé, personne ne sait à qui parler.</li><li>Des inconnus demandent des photos, une adresse ou un numéro.</li><li>On partage des défis dangereux (figures risquées, outils mal utilisés).</li></ul></details></div><p><strong>Note</strong> les 1 à 3 problèmes qui te parlent le plus (ou ton propre problème), puis <strong>sélectionne</strong> celui que tu veux résoudre avec ton site. <strong>Décris</strong>-le :</p><ul><li><strong>quoi</strong> : qu'est-ce qui ne va pas ?</li><li><strong>où</strong> : dans quel groupe, quelle application ?</li><li><strong>un fait</strong> : un chiffre, une observation, une réponse d'élève.</li></ul>",
  "<p>« Quand je poste la photo d'un gâteau raté dans le groupe de la classe, on se moque. Le mois dernier, 2 élèves ont quitté le groupe après des moqueries sur leurs recettes. »</p>",
  piege="Ici, c'est un <strong>problème</strong> (ce qui ne va pas), pas encore un besoin."))
E.append(etape(3, "client", "Le client", "Qui vit ce problème ?",
  "Qui est la première personne qui vit ce problème ? Regarde bien comment ta phrase commence.",
  "<ol><li><strong>Identifie</strong> la première personne qui vit le problème.</li><li><strong>Identifie</strong> qui d'autre le vit comme elle (même âge, même passion, même groupe).</li><li><strong>Décris</strong> ton client : âge, classe, ce qu'il crée, comment il utilise le groupe en ligne, comment le problème le touche.</li></ol>",
  "<p>« La première personne qui vit ce problème, c'est moi. D'autres le vivent comme moi : les élèves de 5e (12 ans) qui débutent en pâtisserie et partagent leurs essais. Après une moquerie, ils n'osent plus poster. »</p>"))
E.append(etape(4, "besoin", "Le besoin", "Le besoin, expliqué et justifié",
  "De quoi mon client a-t-il besoin, et pourquoi c'est important ?",
  "<ul><li><strong>Explique</strong> : « Mon client a besoin d'une solution pour… ».</li><li><strong>Justifie</strong> : « C'est important, parce que si rien ne change… ».</li><li><strong>Relie</strong> à l'énoncé de recherche : <em>Internet permet de renforcer les liens communautaires</em>.</li></ul>",
  "<p>« Ils ont besoin d'un endroit où partager leurs essais, ratés compris, et recevoir des conseils gentils. Si rien ne change, ils arrêteront la pâtisserie et resteront seuls avec leur passion. »</p>"))
E.append(etape(5, "structure", "La structure", "La structure : la carte mentale de mon site",
  "Pour faire un site simple en HTML, que dois-je rechercher ? Je commence par le début : la structure.",
  f"<p><strong>Dessine</strong> la carte mentale de ton site. Au centre, le nom du site. Autour, une branche par page : 🏠 Accueil, 🎨 Ma passion, 🤝 Nos règles, 💛 Messages, et l'encadré 🆘 « Besoin d'aide ? ». Au bout de chaque branche, <strong>énumère</strong> ce que la page doit contenir ({ch(1,'Un site web','01-site-web.html')}, {ch(6,'Plusieurs pages','06-plusieurs-pages.html')}).</p>",
  "<p>Au centre : « Les petits pâtissiers ». Ma passion → 3 recettes faciles, les erreurs fréquentes, une vidéo de technique. Nos règles → 3 règles, le bouton signaler. Messages → les encouragements. Besoin d'aide → à qui parler au collège.</p>"))
E.append(etape(6, "contenus", "Les contenus", "Les contenus à rechercher, page par page",
  "Pour remplir chaque page de ma carte mentale, qu'est-ce qu'il me manque ?",
  "<p>Pour chaque branche, <strong>énumère</strong> ce qu'il te faut et écris <strong>une question de recherche</strong> :</p><ul><li>📝 des <strong>textes</strong> : informations, règles, conseils, chiffres ;</li><li>🖼️ des <strong>images</strong> : les tiennes, ou libres de droits avec leur auteur ;</li><li>🎬 des <strong>vidéos</strong> : un lien, le nom de la chaîne, l'autorisation de l'utiliser.</li></ul><p>Ajoute une <strong>petite enquête</strong> (3 questions à 5 membres de ta communauté) et l'analyse de <strong>sites qui existent</strong>.</p>",
  "<p>Page Ma passion : « Quelles sont les 3 erreurs les plus fréquentes des débutants en pâtisserie ? » (texte), « Quelle vidéo montre bien comment monter des blancs en neige ? » (vidéo).</p>"))
PLAN = tableau(["N°","Ma question","Pour quelle page","Texte, image ou vidéo ?","Principale ou secondaire","Rang","Où chercher"], [["1","…","…","…","…","…","…"],["2","…","…","…","…","…","…"],["3","…","…","…","…","…","…"]], classe="journal plan-vide")
E.append(etape(7, "plan", "Le plan de recherche", "Le plan de recherche : le tableau numéroté",
  "Où vais-je chercher chaque réponse ?",
  PLAN + f"<p><strong>Numérote</strong> chaque ligne. Pour « où chercher », pense aux 4 sources du {ch(10,'Recherche','10-recherche.html')} : un organisme sérieux, une petite enquête, une personne du collège, un site qui existe.</p>",
  "<p>Ligne 1 : « Que vivent les débutants quand ils postent un essai raté ? » · Accueil · texte · principale · rang 1 · enquête auprès de 5 élèves.</p>"))
E.append(etape(8, "hierarchie", "La hiérarchie", "La hiérarchie : classer mes recherches par ordre de priorité",
  "Sans quelle réponse mon site ne peut-il pas exister ?",
  "<ul><li><strong>Identifie</strong> chaque recherche : <strong>principale</strong> (sans elle, mon site ne peut pas exister ou ne protège pas) ou <strong>secondaire</strong> (elle améliore mon site).</li><li><strong>Classe</strong> toutes tes recherches de la plus importante (rang 1) à la moins importante : les principales d'abord.</li><li><strong>Justifie</strong> le rang 1 et le dernier rang.</li></ul>",
  "<p>« La recherche n° 1 est au rang 1 : sans elle, je ne sais pas de quoi protéger mes clients. La recherche sur les couleurs est au dernier rang : elle rend le site agréable, mais ne protège personne. »</p>"))
E.append(etape(9, "resultats", "Les résultats", "Mes résultats, sous le tableau",
  "Qu'est-ce que j'ai trouvé, et d'où ça vient ?",
  "<p>Pour chaque numéro du tableau, dans l'ordre des rangs, <strong>présente</strong> ce que tu as trouvé : le texte résumé avec tes mots, l'image collée, le lien de la vidéo, et <strong>la source</strong> (nom, année). Tout va dans ton <strong>fascicule</strong>.</p>",
  "<p>« Résultat n° 1 : 4 élèves sur 5 n'ont jamais posté un essai raté, par peur des moqueries. Source : mon enquête, 5 élèves de 5e, novembre 2026. »</p>",
  piege="<strong>Le tableau ne suffit pas.</strong> Un plan sans résultats n'est pas une recherche : chaque ligne numérotée doit avoir son résultat."))
E.append(etape(10, "existants", "Les sites qui existent", "Analyser des sites qui existent",
  "Comment d'autres sites font-ils, et qu'est-ce que je reprends ?",
  "<p><strong>Analyse</strong> 2 ou 3 sites ou applications où des jeunes partagent leurs créations : qui l'utilise, comment il protège ses utilisateurs, ce qui est facile à trouver, sa forme graphique, ce que je reprends et ce que j'évite.</p>",
  "<p>« Un site de recettes affiche les règles des commentaires juste au-dessus du champ de saisie. Je reprends cette idée. »</p>"))
SPEC = tableau(["Mon résultat","Ce qu'il m'apprend","Le critère vérifiable de mon cahier des charges"], [
  ["n° 1 : 4 élèves sur 5 n'osent pas poster un essai raté","il faut rassurer avant de poster","Les règles des commentaires sont visibles sur la page Messages, au-dessus des messages."],
  ["n° 3 : on ne sait pas à qui parler au collège","l'aide doit se trouver vite","3 testeurs sur 3 trouvent « Besoin d'aide ? » en moins de 10 secondes."]])
E.append(etape(11, "specifiable", "Le projet spécifiable", "De mes résultats à un projet clair et spécifiable",
  "Comment mes recherches deviennent-elles des critères que je pourrai vérifier ?",
  SPEC + f"<p>Un projet est <strong>clair</strong> quand on sait quoi, pour qui, pourquoi. Il est <strong>spécifiable</strong> quand chaque résultat de recherche devient un <strong>critère vérifiable</strong> par oui ou non ({ch(11,'Cahier des charges','11-cahier-des-charges.html')}). Termine par ton énoncé de projet : quoi, pour qui, pourquoi, avec quels outils.</p>",
  "<p>« Je vais créer un site de 4 pages pour les débutants en pâtisserie de 5e. Ils pourront partager leurs essais et recevoir des conseils gentils, parce que 4 sur 5 n'osent pas poster. Je le fabriquerai avec les composants, puis dans VS Code. »</p>"))

contenu = f'''
  <section id="commencer" data-menu="Pour commencer" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>🧭</i> Méthodologie</p>
    <h2 id="t-accroche">J'ai l'idée d'un site à faire sur un sujet</h2>
    <p class="consigne large"><strong>Quelles recherches faire pour transformer cette idée en projet clair et spécifiable ?</strong></p>
    <p class="lead">Une idée, c'est un début. Un projet, c'est une idée dont on connaît le problème, le client, le besoin, le contenu, et les critères pour vérifier qu'on a réussi. Suis les 11 étapes dans l'ordre : à la fin, tu sais exactement quoi faire pour ton projet.</p>
  </section>

  <section id="essentiel" data-menu="L'essentiel" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> L'essentiel</p>
    <h2 id="t-essentiel">De l'idée au projet, en 11 étapes</h2>
    {CHAINE}
    <p>L'exemple d'Awa parle de pâtisserie : son sujet n'est pas le tien. Regarde <strong>comment</strong> elle fait, puis fais-le avec ta passion.</p>
  </section>
{"".join(E)}

  <section id="a-ecrire" data-menu="Dans mon fascicule" class="bloc" aria-labelledby="t-ecrire">
    <p class="etiquette"><i>📦</i> Dans mon fascicule</p>
    <h2 id="t-ecrire">Ce que je garde</h2>
    <ul>
      <li>Mon idée, mon problème, mon client, mon besoin.</li>
      <li>La carte mentale de mon site, le tableau numéroté et hiérarchisé, et <strong>tous mes résultats</strong> avec leurs sources.</li>
      <li>Mon analyse de 2 ou 3 sites.</li>
      <li>Mon énoncé de projet et mes premiers critères vérifiables.</li>
    </ul>
  </section>
{bilan([
    "transformer mon idée en problème, puis trouver le client et son besoin ;",
    "commencer par la structure de mon site (carte mentale) ;",
    "chercher les textes, images et vidéos de chaque page ;",
    "numéroter et hiérarchiser mon plan de recherche, puis présenter tous mes résultats ;",
    "transformer mes résultats en critères vérifiables."
  ], "une idée devient un projet quand chaque recherche se transforme en critère que je peux vérifier.")}
'''

ecrire("methodologie.html", page("Méthodologie · De l'idée au projet", "Méthodologie : <span>de l'idée au projet</span>",
    "méthodologie", contenu, partie="cours", css_extra=("boite-composants.css",),
    style="""table.plan-vide td{height:2.4em;color:var(--muted)}
.passions{display:flex;flex-wrap:wrap;gap:8px;list-style:none;padding:0;margin:0}
.passions li{background:var(--paper);border-radius:999px;padding:4px 12px;font-size:.95rem}
.familles{display:grid;gap:8px;margin:8px 0}
.familles details{background:#fff;box-shadow:var(--ombre);border-radius:10px;padding:8px 14px}
.familles summary{cursor:pointer;font-weight:700}
.familles ul{margin:6px 0 2px}"""))
