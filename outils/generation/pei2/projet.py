"""Génère les pages Projet du PEI 2 (Interactions, sites web) : projet.html (accueil) + projet-a/b/c/d.html.
Lancer depuis fr/pei2/sites-web : python3 ../../../outils/generation/pei2/projet.py
Structure calquée sur les projets U1&2 de l'enseignant (une page par critère, découpée par tâche, point d'arrêt en fin de critère).
Intitulés officiels repris du projet U1&2 PEI-2 « Mon spot ODD » (descripteurs de 3e année).
Textes courts : élèves de 12-13 ans débutants. Le fil rouge (Kossi, le site d'accueil des nouveaux) est dans un AUTRE contexte."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from projet_criteres import Unite, tableau, vf

src = open("activite-conceptuelle.html", encoding="utf-8").read()
integre = re.search(r"<script>/\* Dans une iframe.*?</script>", src, re.S).group(0)

CH = {1:("01-site-web.html","Un site web"),2:("02-html.html","HTML"),3:("03-css.html","CSS"),4:("04-boites.html","Boîtes"),
      5:("05-composants.html","Composants"),6:("06-plusieurs-pages.html","Plusieurs pages"),7:("07-vivre-ensemble.html","Vivre ensemble"),
      8:("08-boitier.html","Boîtier"),9:("09-tinkercad.html","Tinkercad"),10:("10-recherche.html","Recherche"),11:("11-cahier-des-charges.html","Cahier des charges")}

PAGES = [("projet.html","","Le projet","la mission, les étapes"),
         ("projet-a.html","A","Recherche et analyse","problème, recherche, énoncé"),
         ("projet-b.html","B","Développement des idées","cahier des charges, croquis, maquette"),
         ("projet-c.html","C","Création","mes 4 pages"),
         ("projet-d.html","D","Évaluation","tests, réussite, conseil des élèves")]

U = Unite(niveau=2, titre_unite="Interactions", deco='<span class="balise-deco" aria-hidden="true">&lt;/&gt;</span>',
          css=["base.css","themes/atelier-graphique.css","exercices.css","menus.css","themes/atelier-web.css"],
          integre=integre, chapitres=CH, pages=PAGES, fil_nom="Exemple de Kossi")

def ch(n): return f'<a class="hors-sites" href="{CH[n][0]}">chapitre {n}</a><span class="dans-sites">chapitre {n} · {CH[n][1]}</span>'
def page(f, t, nom): return f'<a class="hors-sites" href="{f}">{t}</a><span class="dans-sites">page « {nom} »</span>'
EDIT = page("editeur.html", "éditeur", "Éditeur")
BOITE = page("boite-a-composants.html", "boîte à composants", "Boîte à composants")

OFF = {"A.i":"Expliquer et justifier la nécessité d'une solution à un problème.",
 "A.ii":"Construire un plan de recherche, qui énonce et classe par ordre de priorité les recherches principales et secondaires nécessaires pour développer une solution.",
 "A.iii":"Analyser un groupe de produits similaires qui inspirent une solution au problème.",
 "A.iv":"Élaborer un dossier de conception (design brief) qui présente l'analyse des recherches pertinentes.",
 "B.i":"Élaborer un cahier des charges (design specification) qui énonce les critères de réussite de la conception d'une solution, à partir des données recueillies.",
 "B.ii":"Présenter une gamme d'idées de conception réalisables, qui peuvent être correctement interprétées par d'autres.",
 "B.iii":"Présenter la conception choisie et exposer les raisons de sa sélection.",
 "C.ii":"Faire preuve d'excellentes compétences techniques lors de la création de la solution.",
 "C.iii":"Suivre le plan pour créer la solution, qui fonctionne comme prévu.",
 "D.i":"Décrire des méthodes de test détaillées et pertinentes, qui génèrent des données exactes, pour mesurer la réussite de la solution.",
 "D.ii":"Expliquer la réussite de la solution par rapport au cahier des charges.",
 "D.iii":"Décrire comment la solution pourrait être améliorée.",
 "D.iv":"Décrire l'impact de la solution sur le client ou le public cible."}
MOTS = {"A.i":"choisir ma passion créative, décrire le problème qui me pousse à agir, décrire mon client, puis expliquer et justifier son besoin.",
 "A.ii":"faire la carte mentale de mon site, chercher les contenus de chaque page (textes, images, vidéos), numéroter mon tableau, classer mes recherches par ordre de priorité et présenter tous mes résultats en dessous.",
 "A.iii":"analyser 2 ou 3 sites ou applications où des jeunes partagent leurs créations, et dire ce que je reprends et ce que j'évite.",
 "A.iv":"résumer mes recherches sur une fiche « mon site » : client, besoin, pages, règles, ambiance, outils.",
 "B.i":"écrire ce que mon site doit respecter, avec des contraintes que je pourrai vérifier.",
 "B.ii":"dessiner 3 pages d'accueil vraiment différentes, que d'autres comprennent.",
 "B.iii":"choisir un croquis, dire pourquoi, et faire ma maquette annotée.",
 "C.ii":"fabriquer mes pages avec les composants, puis dans VS Code, avec soin.",
 "C.iii":"suivre mon plan et ma maquette, obtenir 4 pages qui marchent, noter mes changements.",
 "D.i":"prévoir des tests avec de vrais utilisateurs, qui donnent des chiffres.",
 "D.ii":"dire, avec mes chiffres, ce qui respecte ou non mon cahier des charges.",
 "D.iii":"proposer 2 améliorations précises.",
 "D.iv":"dire si mon site rapproche et protège les membres de ma communauté."}

def T(code, titre, html, modele=None, piege=None, exemple=None, attendu=None, niveaux=None, **portfolio):
    """portfolio (pages tournées vers le fascicule) : mots_consigne, fascicule, exemple_contexte, exemple_methode, exemple_regle, renvoi, aide."""
    return dict(code=code, titre=titre, officiel=OFF[code], mots=MOTS[code], html=html, modele=modele, piege=piege, exemple=exemple, attendu=attendu, **portfolio)

accueil = dict(
 fichier="projet.html",
 h1="Le projet : <span>mon site</span>",
 lead="<strong>Ta mission :</strong> créer un <strong>site internet qui protège les utilisateurs du harcèlement</strong>, pour une communauté en ligne, en suivant le cycle de design de A à D.",
 lettre="""<p class="de">De : le conseil des élèves · À : les designers de la classe</p>
<p>Bonjour,</p>
<p>Dans nos groupes en ligne, certains élèves sont blessés par des moqueries ou mis à l'écart. Nous voulons des <strong>sites où chacun se sent respecté et en sécurité</strong>.</p>
<p>Chaque site parle d'une <strong>passion créative</strong>, une activité où l'on <strong>crée quelque chose</strong> (dessin, musique, cuisine, couture, photo, danse, BD…), et a <strong>4 pages</strong> :</p>
<ul><li>🏠 <strong>Accueil</strong></li><li>🎨 <strong>Ma passion</strong></li><li>🤝 <strong>Nos règles</strong>, avec un encadré « Besoin d'aide ? »</li><li>💛 <strong>Messages</strong> bienveillants</li></ul>
<p>Pas de nom de famille, pas d'adresse, pas de photo de visage. À la fin, venez nous proposer vos idées pour que nos groupes en ligne rapprochent tous les élèves. Merci !</p>""",
 defis="<p><strong>Énoncé de recherche :</strong> Internet permet de renforcer les liens communautaires.</p><div class=\"sommative\"><h3>🎯 Temps fort</h3><p>Présentation au ministère de l'Économie numérique. Ton enseignant te donnera la date.</p></div>",
 cours=f"""<p>Les cours sont tes outils. Tu t'en sers quand une tâche te le demande.</p>
<ul><li><strong>Fabriquer une page</strong> : {ch(2)}, {ch(3)}, {ch(4)}, {ch(5)}, la {BOITE} et l'{EDIT}.</li>
<li><strong>Relier les pages</strong> : {ch(6)}.</li>
<li><strong>Bien vivre ensemble en ligne</strong> : {ch(7)}.</li>
<li><strong>Chercher, puis écrire le cahier des charges</strong> : {ch(10)}, {ch(11)}.</li>
<li><strong>La boîte à messages de la classe</strong> : {ch(8)}, {ch(9)}.</li></ul>""",
 etapes=[("projet-a.html","A","Recherche et analyse","Mon problème, mes recherches, un site analysé, mon énoncé."),
         ("projet-b.html","B","Développement des idées","Mon cahier des charges, 3 croquis, mon choix, ma maquette."),
         ("projet-c.html","C","Création","Mes 4 pages, avec les composants puis VS Code."),
         ("projet-d.html","D","Évaluation","Mes tests, ma réussite, l'impact, ma proposition.")],
 taches=[dict(code=k, officiel=OFF[k], mots=MOTS[k]) for k in OFF],
 evaluation="<p>Chaque élève est évalué <strong>seul</strong>, sur son site et son portfolio. Chaque page se termine par un <strong>point d'arrêt</strong> : tu vérifies ta checklist avant de passer à la suite.</p>",
 portfolio="""<p>Ton <strong>portfolio</strong> est un document de présentation avec <strong>une diapositive par aspect</strong>. Tu en remplis quelques-unes à chaque point d'arrêt. Ton enseignant te donne le modèle.</p>
<p>Ce site <strong>n'enregistre rien</strong> : les cases à cocher servent seulement à te guider.</p>""",
 fil_rouge=("Kossi et le site des nouveaux", """<p>Chaque tâche montre un exemple <strong>dans un autre contexte</strong>. Kossi fait un site pour les <strong>nouveaux élèves</strong> du collège, qui se sentent seuls les premières semaines. Kossi dessine des <strong>BD</strong> : c'est sa passion créative. Son site présente le collège, les clubs, et dit à qui parler.</p>
<p>Son sujet n'est pas le tien : regarde <strong>comment</strong> il fait, puis fais-le pour ta passion et ta communauté.</p>"""),
)

def F(*labels):
    return "".join(f'<span class="champ">{l}</span>' for l in labels)
def R(n, typ, titre, html):
    return f'<div class="recherche"><b class="type">Recherche {n} · {typ}</b><p><strong>{titre}</strong></p>{html}</div>'

A = dict(fichier="projet-a.html", lettre="A", titre="Recherche et analyse", icone="🔎", etiquette="A. Recherche et analyse",
 avant='\n  <section id="avant-a-i" data-menu="Avant A.i · Ma passion et mes problèmes" class="bloc tache" aria-labelledby="t-avant-a-i">\n    <p class="etiquette"><i>🔎</i> A. Recherche et analyse</p>\n    <h2 id="t-avant-a-i">Avant A.i · Ma passion créative et mes problèmes</h2>\n    <div class="aide">\n    <h3>🤝 Aide pour démarrer A.i</h3>\n    <p class="bandeau-aide">Cette partie est une aide, pas un cours. Si tu choisis ton problème dans cette liste, l\'aspect A.i n\'est qu\'<strong>à moitié acquis</strong> : au prochain projet, essaie de trouver ton problème seul(e).</p>\n    <p>Une <strong>passion créative</strong>, c\'est une activité où tu <strong>crées quelque chose</strong>. Par exemple :</p>\n    <ul class="passions"><li>🎵 la création musicale</li><li>🎤 le chant, le slam, le rap</li><li>⚽ un sport précis : freestyle, skate, gymnastique</li><li>💃 la danse</li><li>🎨 la peinture</li><li>✏️ le dessin, le manga, la BD</li><li>🔨 le bricolage</li><li>🧵 la couture, la mode</li><li>💇 les tresses, la coiffure</li><li>🍰 la cuisine, la pâtisserie</li><li>📷 la photo</li><li>🎬 la vidéo, le montage</li><li>✍️ l\'écriture, les contes</li><li>🌱 le jardinage</li><li>🎲 inventer des jeux</li><li>💻 coder un jeu</li></ul>\n    <p class="question-cle">❓ <strong>Pose-toi la question :</strong> quel problème peut m\'amener à créer un site internet sur ma passion créative ?</p>\n    <p>Voici 22 problèmes, rangés en 5 familles. Lis chaque problème et demande-toi : <em>est-ce que je l\'ai déjà vécu, ou vu chez quelqu\'un ?</em></p>\n    <div class="familles-ouvertes"><h4>😶 Je suis seul(e) avec ma passion</h4><ul><li>Personne autour de moi ne pratique ma passion.</li><li>Je ne sais pas où trouver d\'autres jeunes qui ont la même passion.</li><li>Les nouveaux du club ne connaissent personne et restent dans leur coin.</li><li>Ma famille ou mes amis ne comprennent pas ma passion.</li></ul><h4>🙈 Je n\'ose pas montrer mes créations</h4><ul><li>Quand je poste une création, personne ne répond.</li><li>J\'ai peur d\'être jugé(e), alors je garde mes créations pour moi.</li><li>Mes créations sont copiées ou reprises sans mon nom.</li><li>Les commentaires parlent de moi, pas de ma création.</li></ul><h4>😠 On se moque, on m\'exclut</h4><ul><li>On se moque de moi à cause de ma passion.</li><li>Des préjugés : « la couture, c\'est pour les filles », « la danse, ce n\'est pas pour les garçons ».</li><li>Je reçois des messages méchants en privé.</li><li>On m\'a retiré(e) du groupe, ou on ne m\'invite pas.</li><li>On se moque de mon physique dans mes vidéos de danse ou de sport.</li></ul><h4>📚 J\'ai du mal à apprendre et à progresser</h4><ul><li>Les tutoriels sont en anglais ou trop difficiles pour moi.</li><li>Sur Internet, les conseils sont faux ou se contredisent.</li><li>Je ne sais pas par où commencer.</li><li>Le matériel est cher, et je ne sais pas comment faire avec ce que j\'ai.</li><li>Personne ne me dit ce que je peux améliorer.</li></ul><h4>⚠️ Le groupe en ligne n\'est pas sûr</h4><ul><li>Le groupe n\'a pas de règles, chacun fait ce qu\'il veut.</li><li>Quand quelqu\'un est blessé, personne ne sait à qui parler.</li><li>Des inconnus demandent des photos, une adresse ou un numéro.</li><li>On partage des défis dangereux (figures risquées, outils mal utilisés).</li></ul></div>\n    <ol class="consigne">\n    <li><strong>Note</strong> ta passion créative dans ton fascicule.</li>\n    <li><strong>Note</strong> les 1 à 3 problèmes qui te parlent le plus. Tu peux aussi écrire <strong>ton propre problème</strong>.</li>\n    <li><strong>Sélectionne</strong> le problème que tu veux résoudre avec ton site : c\'est le point de départ de A.i.</li></ol>\n    </div>\n    <p class="piege">⚠️ Ici, ce sont des <strong>problèmes</strong> : ce qui ne va pas aujourd\'hui. Le <strong>besoin</strong> (« mon client a besoin d\'une solution pour… »), tu l\'écriras en A.i.</p>\n  </section>',
 intro="Tu comprends le problème, tu cherches, tu regardes ce qui existe. Puis tu résumes ton site en quelques phrases.",
 taches=[
  T("A.i","Mon problème précis",
    f"""<p>Tu écris un texte en <strong>cinq parties</strong>. Repars de ton projet 4.1 de l'activité conceptuelle.</p>
<ol><li><strong>Ma passion créative.</strong> Choisis une activité où tu <strong>crées quelque chose</strong> : dessin, musique, cuisine, couture, photo, danse, BD, code… Regarder des séries ou jouer à un jeu ne compte pas : tu ne crées rien.</li>
<li><strong>Le problème qui me pousse à agir.</strong> Dans le groupe en ligne de cette passion, que se passe-t-il ? Où (quel groupe, quelle application) ? Appuie-toi sur <strong>un fait, un chiffre ou une observation</strong>.</li>
<li><strong>Mon client.</strong> Relis le problème que tu as choisi, puis réponds dans l'ordre :
<ul><li>Qui est la <strong>première personne</strong> qui vit ce problème ? Regarde bien comment ta phrase commence.</li>
<li>Qui d'autre le vit <strong>comme cette personne</strong> ? (même âge, même passion, même groupe)</li>
<li><strong>Décris</strong> ton client : qui (âge, classe), ce qu'il crée, comment il utilise le groupe en ligne, et <strong>comment le problème le touche</strong>.</li></ul></li>
<li><strong>Le besoin, expliqué et justifié.</strong> <em>Expliquer</em> : « Mon client a besoin d'une solution pour… ». <em>Justifier</em> : « C'est important, parce que si rien ne change… », avec des sources qui prouvent tes raisons et ce qui peut arriver si le besoin n'est pas satisfait.</li>
<li><strong>Mon problème et l'énoncé de recherche.</strong> Pour finir, <em>explique</em> en quoi résoudre ce problème (concevoir une solution) permet d'explorer l'énoncé de recherche : <em>Internet permet de renforcer les liens communautaires</em>.</li></ol>""",
    piege="Le problème seul ne suffit pas. Sans <strong>client décrit</strong> et sans <strong>besoin expliqué et justifié</strong>, l'aspect A.i n'est pas complet.",
    mots_consigne=[
     ("Décrire", "Donner un compte rendu détaillé d'une situation : on doit pouvoir se la représenter.",
      "réponds à <em>qui ? quoi ? où ? quand ? comment ?</em> avec des faits précis, sans donner encore ton avis. Tu décris le problème, puis ton client."),
     ("Expliquer", "Donner un compte rendu détaillé, avec les raisons ou les causes.",
      "a. un <strong>argument</strong> (« mon client a besoin de… ») ; b. la ou les <strong>raisons</strong> (« parce que… ») ; c. un ou des <strong>exemples détaillés</strong> (« par exemple, … »)."),
     ("Justifier", "Expliquer, puis donner des preuves de la ou des raisons.",
      "trouver des <strong>sources pertinentes</strong> qui prouvent tes raisons.<br><strong>Cas particulier, justifier un besoin :</strong> expliquer le besoin, puis trouver des sources pertinentes qui prouvent les raisons <em>et</em> ce qui peut arriver si le besoin n'est pas satisfait.")],
    fascicule="<p>Écris ton texte en <strong>5 parties</strong>, avec tes mots et en phrases complètes, sur la diapositive <strong>« Mon problème et ma communauté »</strong> de ton fascicule. Rien ne s'écrit sur ce site.</p>",
    exemple_contexte="Kossi ne fait pas le même site que toi : il fait le site d'accueil des nouveaux élèves dessinateurs. Regarde <strong>comment</strong> il applique la méthode, pas <strong>ce qu'il</strong> écrit.",
    exemple_methode=[
     ("<strong>Ma passion créative :</strong> je dessine des BD. Je crée des planches de 4 cases.",
      "<em>Décrire</em> : il dit ce qu'il <strong>crée</strong>, pas seulement ce qu'il aime."),
     ("<strong>Le problème qui me pousse à agir :</strong> dans le groupe WhatsApp du club BD, les nouveaux de 6e qui postent leurs premières planches ne reçoivent aucune réponse, ou des moqueries. Ce trimestre, 3 nouveaux sur 5 ont quitté le groupe.",
      "<em>Décrire</em> : où (le groupe WhatsApp du club), quoi (aucune réponse, des moqueries). <em>Justifier</em> : un chiffre sert de preuve (3 sur 5)."),
     ("<strong>Mon client :</strong> la première personne qui a vécu ce problème, c'est moi. En arrivant en 6e, j'ai posté ma première planche et personne n'a répondu.",
      "<em>Décrire le client</em> : il part de lui-même, le premier qui a vécu le problème."),
     ("D'autres le vivent comme moi : les nouveaux élèves de 6e (11 ans) qui dessinent. Ils ne connaissent encore personne au collège, et le groupe est leur premier contact avec le club. Après une moquerie, ils n'osent plus montrer leurs dessins.",
      "<em>Décrire le client</em> : puis ceux qui le vivent comme lui : âge, ce qu'ils créent, comment ils utilisent le groupe, <strong>comment le problème les touche</strong>."),
     ("<strong>Le besoin :</strong> ils ont besoin d'un endroit où partager leurs planches, recevoir des commentaires bienveillants et savoir à qui parler, parce que le groupe actuel n'a ni règles ni adulte vers qui se tourner. Par exemple, quand Malik a reçu « c'est nul, arrête » sous sa première planche, personne n'a réagi et il a quitté le groupe le soir même.",
      "<em>Expliquer</em> : a. l'argument (« ils ont besoin de… ») ; b. la raison (« parce que… ») ; c. un exemple détaillé (Malik)."),
     ("C'est important, parce que si rien ne change, ils arrêteront de dessiner et resteront seuls. Les 3 nouveaux qui ont quitté le groupe m'ont dit qu'ils ne montraient plus leurs dessins à personne (mon enquête auprès des 5 nouveaux, novembre). La conseillère d'éducation du collège m'a expliqué qu'un élève qui reste seul les premières semaines a plus de mal à s'intégrer toute l'année (entretien, décembre).",
      "<em>Justifier un besoin</em> : il explique, puis il prouve la raison et ce qui arrive si rien ne change avec deux sources pertinentes (son enquête, un entretien)."),
     ("<strong>Mon problème et l'énoncé de recherche :</strong> en concevant un site pour accueillir les nouveaux dessinateurs, je peux vérifier si Internet renforce vraiment les liens d'une communauté, parce que mon site devra relier des élèves qui ne se connaissent pas encore. Par exemple, si un nouveau de 6e reçoit trois commentaires bienveillants d'anciens sur sa première planche, il entre dans le club au lieu d'en partir.",
      "<em>Expliquer</em> : a. l'argument (concevoir le site permet d'explorer l'énoncé) ; b. la raison (relier des élèves qui ne se connaissent pas) ; c. un exemple détaillé (le nouveau de 6e)."),
    ],
    exemple_regle="La méthode ne s'écrit pas dans ta réponse : elle s'<strong>applique</strong>. Kossi n'écrit jamais « je décris », « j'explique » ou « je justifie » : il le fait. Les notes en marge sont pour toi, pas pour ton fascicule.",
    renvoi=f'<p class="rappel">📘 Besoin de revoir ? Dans le cours : le {ch(10)} (« Du problème au plan de recherche »). À part, dans l\'activité conceptuelle : ton projet 4.1.</p>',
    aide='<p>Si tu ne sais pas comment commencer tes phrases, tu peux t\'appuyer sur ce modèle. Remplace les … par tes propres mots.</p><div class="modele"><span class="ct">✍️ Débuts de phrases</span>'+"""<p><strong>1. Ma passion créative :</strong> … Je crée …</p><p><strong>2. Le problème qui me pousse à agir :</strong> Dans … (groupe, application), … (fait, chiffre ou observation).</p><p><strong>3. Mon client :</strong> La première personne qui vit ce problème, c'est … D'autres le vivent aussi : … (qui, âge, ce qu'ils créent). Le problème nous touche, parce que …</p><p><strong>4. Le besoin :</strong> Mon client a besoin d'une solution pour … C'est important, parce que si rien ne change, … (source : …).</p><p><strong>5. Mon problème et l'énoncé de recherche :</strong> En concevant une solution à ce problème, je peux explorer l'idée qu'Internet renforce les liens communautaires, parce que … Par exemple, …</p>"""+'</div>'),
  T("A.ii","Mon plan de recherche",
    f"""<p class="question-cle">❓ <strong>Pour faire un site simple en HTML, que dois-je rechercher ?</strong> Reprends la démarche du {ch(10)} et suis les 5 étapes dans l'ordre.</p>
<p class="methode">📘 <strong>La méthode est dans le cours :</strong> {page("methodologie.html", "méthodologie", "Méthodologie")}, étapes 1 à 5.</p>
<ol class="consigne">
<li><strong>La structure : la carte mentale de mon site.</strong> Commence par le début. Au centre, le nom de ton site. Autour, une branche par page : 🏠 Accueil, 🎨 Ma passion, 🤝 Nos règles, 💛 Messages, et l'encadré 🆘 « Besoin d'aide ? ». Au bout de chaque branche, <strong>énumère</strong> ce que la page doit contenir ({ch(1)}, {ch(6)}).</li>
<li><strong>Les contenus à rechercher, page par page.</strong> Pour chaque page de ta carte mentale, demande-toi ce qu'il te faut :
<ul><li>📝 des <strong>textes</strong> : informations, règles, conseils, chiffres ;</li>
<li>🖼️ des <strong>images</strong> : les tiennes, ou libres de droits avec leur auteur ;</li>
<li>🎬 des <strong>vidéos</strong> : un lien, avec le nom de la chaîne et l'autorisation de l'utiliser.</li></ul>
N'oublie pas ta <strong>petite enquête</strong> (3 questions posées à 5 membres de ta communauté) et les <strong>sites qui existent</strong> (A.iii).</li>
<li><strong>Mon plan de recherche : le tableau.</strong> <strong>Numérote</strong> chaque ligne : une ligne = une question.</li>
<li><strong>La hiérarchie : je classe mes recherches par ordre de priorité.</strong>
<ul><li><strong>Identifie</strong> pour chaque recherche si elle est <strong>principale</strong> (sans elle, mon site ne peut pas exister ou ne protège pas) ou <strong>secondaire</strong> (elle améliore mon site).</li>
<li><strong>Classe</strong> toutes tes recherches de la plus importante (rang 1) à la moins importante : les principales d'abord, puis les secondaires. Écris le rang dans le tableau.</li>
<li><strong>Justifie</strong> le rang 1 et le dernier rang : « Cette recherche passe en premier, parce que sans elle… ».</li></ul></li>
<li><strong>Mes résultats, sous le tableau.</strong> Pour chaque numéro du tableau, dans l'ordre des rangs, <strong>présente</strong> ce que tu as trouvé : le texte résumé avec tes mots, l'image collée, le lien de la vidéo, et <strong>la source</strong>.</li></ol>""",
    piege="<strong>Le tableau ne suffit pas.</strong> Un plan sans résultats n'est pas une recherche. Chaque ligne du tableau doit avoir son résultat, avec le même numéro, sous le tableau et dans ton fascicule. Et pas de noms dans les réponses de ton enquête.",
    mots_consigne=[
     ("Construire", "Présenter des informations sous une forme schématique ou logique.",
      "d'abord la <strong>structure</strong> (la carte mentale du site), puis le <strong>tableau numéroté</strong>."),
     ("Énoncer", "Donner une réponse précise et brève, sans explication.",
      "une seule question par ligne, courte et claire, qui dit ce que tu cherches."),
     ("Classer par ordre de priorité", "Ranger de la plus importante à la moins importante.",
      "d'abord <strong>principale</strong> ou <strong>secondaire</strong>, puis un <strong>rang</strong> (1 = la plus importante)."),
     ("Justifier", "Expliquer, puis donner des preuves de la ou des raisons.",
      "trouver des <strong>sources pertinentes</strong> qui prouvent tes raisons."),
     ("Présenter", "Montrer clairement, pour que l'on puisse lire et vérifier.",
      "chaque résultat porte <strong>le numéro du tableau</strong> et <strong>sa source</strong>.")],
    fascicule="<p>Dans ton fascicule, page A.ii : la <strong>carte mentale</strong> de ton site, les contenus page par page, le <strong>tableau numéroté</strong>, ton classement justifié, puis <strong>tous les résultats</strong>, numérotés comme le tableau, avec leurs sources. Rien ne s'écrit sur ce site.</p>",
    exemple_contexte="Kossi ne fait pas le même site que toi : il fait le site d'accueil des nouveaux élèves dessinateurs. Regarde <strong>comment</strong> il applique la méthode, pas <strong>ce qu'il</strong> écrit.",
    exemple_methode=[
     ("<strong>Carte mentale :</strong> au centre « Le coin des nouveaux dessinateurs ». Branche « Ma passion » : 3 planches, les étapes d'une BD, une vidéo de technique. Branche « Nos règles » : 3 règles, le bouton signaler. Branche « Besoin d'aide ? » : à qui parler au collège.",
      "<em>Construire</em> : la structure d'abord, une branche par page, puis ce que chaque page contient."),
     ("<strong>Ligne 2 du tableau :</strong> « Quelles sont les étapes pour faire une planche de BD ? » · Ma passion · texte et vidéo · secondaire · rang 4 · une vidéo de tutoriel, le CDI.",
      "<em>Énoncer</em> : une question courte par ligne, numérotée. <em>Classer</em> : secondaire, rang 4."),
     ("<strong>Ma hiérarchie :</strong> « La recherche n° 1 (que vivent les nouveaux quand ils postent ?) est au rang 1 : sans elle, je ne sais pas de quoi protéger mes clients ; mon enquête le montre, 3 nouveaux sur 5 ont quitté le groupe après leur premier message. La recherche n° 5 (les couleurs du site) est au dernier rang : elle rend le site agréable, mais ne protège personne. »",
      "<em>Classer</em> puis <em>justifier</em> : le premier et le dernier rang, chacun avec sa raison, et une source (son enquête) qui prouve la raison du rang 1."),
     ("<strong>Résultat n° 2 :</strong> « 1. le scénario, 2. le crayonné, 3. l'encrage, 4. la couleur. » Vidéo : lien de la chaîne, autorisée pour un usage scolaire. Source : la chaîne, 2024.",
      "<em>Présenter</em> : le même numéro que dans le tableau, le résultat avec ses mots, et la source."),
    ],
    exemple_regle="La méthode ne s'écrit pas dans ta réponse : elle s'<strong>applique</strong>. Kossi n'écrit jamais « je construis » ou « je classe » : il le fait. Les notes en marge sont pour toi, pas pour ton fascicule.",
    renvoi=f'<p class="rappel">📘 Besoin de revoir ? Dans le cours : la {page("methodologie.html", "méthodologie", "Méthodologie")} (étapes 1 à 5) et le {ch(10)}.</p>',
    aide='<p>Si tu ne sais pas comment organiser ton tableau ou commencer tes phrases, tu peux t\'appuyer sur ce modèle.</p><div class="modele"><span class="ct">✍️ Modèle de tableau et débuts de phrases</span>'+tableau(["N°","Ma question","Pour quelle page","Texte, image ou vidéo ?","Principale ou secondaire","Rang (1 = la plus importante)","Où chercher"], 4)
      + "<p><strong>Sous le tableau :</strong></p><p>Résultat n° 1 : … Source : …</p><p>Résultat n° 2 : … Source : …</p><p>…</p><p><strong>Ma hiérarchie :</strong> la recherche n° … est au rang 1, parce que sans elle … La recherche n° … est au dernier rang, parce que …</p>"+'</div>'),
  T("A.iii","J'analyse un site qui existe",
    f"""<p><strong>Sélectionne</strong> <strong>2 ou 3</strong> sites ou applications que des jeunes utilisent pour partager leurs créations (forum, galerie, application de dessin, de musique…). Pour chacun, <strong>analyse</strong> :</p>
<ol class="consigne">
<li><strong>Qui</strong> l'utilise, et pour créer quoi ?</li>
<li>Comment il <strong>protège</strong> ses utilisateurs : règles, bouton signaler, bloquer, modération, aide ?</li>
<li>La <strong>navigation</strong> : qu'est-ce qui est facile ou difficile à trouver ?</li>
<li>La <strong>forme graphique</strong> : couleurs, polices, images.</li>
<li>Ce que je <strong>reprends</strong> et ce que j'<strong>évite</strong> pour mon site, et pourquoi.</li></ol>""",
    modele=tableau(["Je regarde","Site 1 :","Site 2 :","Site 3 :"], 5),
    attendu="<p>Une grille d'analyse de 2 ou 3 sites, et une conclusion : ce que je reprends, ce que j'évite.</p>",
    exemple="<p>« Sur la galerie en ligne que j'ai analysée, chaque dessin a un bouton « signaler » et les commentaires sont relus avant d'être publiés. Je reprends l'idée des règles affichées à côté des commentaires. J'évite le menu caché derrière une icône : mes nouveaux de 6e ne le trouveraient pas. »</p>"),
  T("A.iv","Mon énoncé de projet",
    f"""<p>C'est ton <strong>dossier de conception</strong> : il <strong>résume</strong> tes recherches sur une seule fiche. Il te servira de point de départ en B.</p>
<ol class="consigne">
<li>Ma passion créative et mon client.</li>
<li>Le problème et le besoin, avec le chiffre le plus fort de mes recherches.</li>
<li>Mon message en une phrase : ce que mon client doit ressentir sur mon site.</li>
<li>Les 4 pages et ce que chacune contient (Accueil, Ma passion, Nos règles, Messages).</li>
<li>Mes 3 règles et mon encadré « Besoin d'aide ? ».</li>
<li>Mon ambiance graphique : couleurs, polices.</li>
<li>Ce que je reprends des sites analysés.</li>
<li>Mes outils : composants, éditeur, VS Code.</li></ol>""",
    modele="<p>Je vais créer un site de 4 pages pour … qui … Mon site leur permettra de … en se sentant respectés et en sécurité, parce que … (chiffre). Mes règles : … L'aide : … Mon ambiance : … Je le fabriquerai avec …</p>",
    attendu="<p>La fiche « mon site », cohérente avec les recherches A.i à A.iii.</p>",
    exemple="<p>« Je vais créer un site de 4 pages pour les nouveaux de 6e qui dessinent des BD. Ils pourront partager leurs planches et recevoir des commentaires bienveillants. 4 nouveaux sur 6 n'ont jamais eu de réponse. Mes règles : on commente le dessin, pas la personne ; on dit une chose réussie avant un conseil ; on signale une moquerie. Couleurs : bleu nuit, jaune, blanc. Je le fabriquerai avec les composants, puis dans VS Code. »</p>"),
 ],
 exo_titre="Petit test, puis ta checklist.",
 exo=vf("Bonne pratique ou pas ?", [
   ("Ma passion : regarder des séries.", "faux", "Choisis une passion où tu crées quelque chose."),
   ("Mon problème : « Internet, c'est dangereux ».", "faux", "Trop vague : dis quoi, où, avec un fait."),
   ("Mon client : « tout le monde ».", "faux", "Décris une seule personne ou un seul groupe précis."),
   ("Mon tableau de recherche est rempli : c'est suffisant.", "faux", "Sous le tableau, il faut tous les résultats, numérotés, avec leurs sources."),
   ("Je commence par la carte mentale de mon site.", "vrai", "La structure d'abord, puis les contenus de chaque page."),
   ("J'écris le prénom des élèves qui ont répondu à mon enquête.", "faux", "Pas de noms : on garde les réponses seulement."),
   ("Mon énoncé dit pour qui est mon site.", "vrai", "Quoi, pour qui, pourquoi.")]),
 diapos=["Diapo « Mon problème et ma communauté »","Diapo « Ma recherche » (enquête, sources)","Diapo « Mon analyse d'un site existant »","Diapo « Mon énoncé de projet »"],
 check=["Ma passion est <strong>créative</strong> : je crée quelque chose.","Mon problème dit <strong>quoi et où</strong>, avec <strong>un fait ou un chiffre</strong>.","J'ai trouvé <strong>la première personne</strong> qui vit le problème, puis les autres qui le vivent comme elle.","Mon <strong>client</strong> est décrit : qui, ce qu'il crée, comment le problème le touche.","Le <strong>besoin</strong> est <strong>expliqué</strong> (« a besoin de… ») et <strong>justifié</strong> (« si rien ne change… »).","J'ai fait la <strong>carte mentale</strong> de mon site : une branche par page.","J'ai cherché les <strong>textes, images et vidéos</strong> de chaque page.","Chaque ligne de mon tableau est <strong>numérotée</strong> et a son <strong>résultat</strong> sous le tableau, avec sa source.","Mes recherches sont <strong>hiérarchisées</strong> : principales ou secondaires, avec un <strong>rang</strong>, et le rang 1 et le dernier sont justifiés.","Tous mes résultats sont <strong>dans mon fascicule</strong>.","J'ai analysé <strong>2 ou 3 sites</strong> : ce que je reprends, ce que j'évite.","Ma fiche « mon site » contient les <strong>8 points</strong>."],
 rappels=(10, 7))

B = dict(fichier="projet-b.html", lettre="B", titre="Développement des idées", icone="✏️", etiquette="B. Développement des idées",
 intro="Tu écris ce que ton site doit respecter, tu dessines 3 idées, tu choisis en justifiant, puis tu fais le plan de ton site et ta maquette.",
 taches=[
  T("B.i","Mon cahier des charges",
    f"""<ol class="consigne">
<li><strong>Énonce</strong> ta <strong>fonction principale</strong> avec le modèle.</li>
<li><strong>Énonce</strong> les <strong>2 critères obligatoires</strong> :
<ul><li>Mon site a 4 pages reliées par le même menu : Accueil, Ma passion, Nos règles, Messages.</li>
<li>Il ne montre aucune donnée personnelle : pas de nom de famille, pas d'adresse, pas de photo de visage.</li></ul></li>
<li><strong>Développe</strong> au moins <strong>5 autres critères</strong>, un par catégorie : public, contenu, sécurité et respect, navigation, forme graphique, technique, test ({ch(11)}). Tu peux ajouter un critère à toi.</li>
<li>Pour chaque critère, <strong>identifie</strong> la recherche d'où il vient et <strong>comment tu le vérifieras</strong> en D.</li></ol>
<p>Idées de critères : l'encadré « Besoin d'aide ? » se voit sans faire défiler · 3 règles maximum, en phrases courtes · 3 couleurs maximum · chaque image a son auteur · 3 testeurs sur 3 trouvent l'aide en moins de 10 secondes · les noms de fichiers sont sans espace ni accent.</p>""",
    modele="<p>Mon site doit permettre à … de … en se sentant respecté(e)s et en sécurité.</p>" + tableau(["N°","Catégorie","Mon critère (vérifiable)","Vient de la recherche…","Je le vérifierai en…"], 7),
    attendu="<p>La fonction principale et la liste numérotée d'au moins 7 critères, dont les 2 obligatoires.</p>",
    piege="« Le site doit être joli » ne se vérifie pas. « 3 couleurs maximum » se vérifie : je compte.",
    exemple="<p>« Critère 5 (sécurité et respect) : chaque page Messages rappelle la règle « on commente le dessin, pas la personne ». Il vient de mon enquête (recherche 1). Je le vérifierai en ouvrant la page. »</p>"),
  T("B.ii","Trois croquis différents",
    """<ol class="consigne">
<li><strong>Présente</strong> à la main <strong>trois pages d'accueil</strong> vraiment différentes : un autre ordre des boîtes, une autre place pour l'aide, d'autres composants.</li>
<li><strong>Annote</strong> chaque croquis : le nom de chaque boîte (composant), les couleurs, les polices, le texte principal.</li>
<li>Sous chaque croquis, <strong>énonce</strong> son point fort et son point faible par rapport à ton cahier des charges.</li></ol>""",
    attendu="<p>Trois croquis annotés, qu'une autre personne peut comprendre sans explication, avec un point fort et un point faible chacun.</p>",
    piege="Fais lire tes croquis à un camarade : s'il ne comprend pas où est l'aide ou le menu, ajoute des annotations.",
    exemple="<p>Croquis 1 : le menu à gauche, la galerie au centre (fort : on voit les planches ; faible : l'aide est en bas). Croquis 2 : l'encadré « À qui parler ? » tout en haut (fort : aide visible ; faible : moins de place pour les dessins). Croquis 3 : des cartes pour chaque planche, les règles à droite.</p>"),
  T("B.iii","Mon choix et ma maquette",
    f"""<ol class="consigne">
<li><strong>Sélectionne</strong> un croquis et <strong>justifie</strong> ton choix <strong>critère par critère</strong> : lesquels il respecte mieux que les autres croquis.</li>
<li><strong>Présente</strong> le <strong>plan du site</strong> : les 4 pages, leurs noms de fichiers, les liens du menu ({ch(6)}).</li>
<li><strong>Présente</strong> la <strong>maquette annotée</strong> de chaque page : une boîte par composant, avec son nom, sa couleur et son contenu ({ch(5)}).</li></ol>""",
    modele=tableau(["Critère","Croquis 1","Croquis 2","Croquis 3"], 4),
    attendu="<p>Le choix justifié critère par critère, le plan du site et la maquette annotée des 4 pages.</p>",
    exemple="<p>« Je choisis le croquis n° 2 : l'aide se voit sans faire défiler (critère 6, les croquis 1 et 3 ne le respectent pas), et le menu est en haut de chaque page (critère 1). »</p>"),
 ],
 exo_titre="Petit test, puis ta checklist.",
 exo=vf("Contrainte vérifiable ?", [
   ("Le même menu sur les 4 pages.", "vrai", "On regarde les 4 pages."),
   ("Le site est sécurisé.", "faux", "Dis quoi exactement : « aucun nom de famille, aucune photo de visage »."),
   ("3 élèves sur 3 trouvent l'aide en moins de 10 secondes.", "vrai", "On teste avec un chronomètre."),
   ("Le site plaît à tout le monde.", "faux", "Impossible à vérifier.")]),
 diapos=["Diapo « Mon cahier des charges »","Diapo « Mes trois croquis » (photos)","Diapo « Mon choix »","Diapo « Le plan de mon site et ma maquette »"],
 check=["Ma fonction principale suit le <strong>modèle</strong>.","J'ai les <strong>2 critères obligatoires</strong> et au moins <strong>5 autres</strong>.","Chaque critère se vérifie par <strong>oui ou non</strong> et vient d'une recherche.","Mes trois croquis sont <strong>vraiment différents</strong> et annotés.","Mon choix est justifié <strong>critère par critère</strong>.","Mon plan du site et ma maquette couvrent les <strong>4 pages</strong>."],
 rappels=(11, 6, 5))

C = dict(fichier="projet-c.html", lettre="C", titre="Création", icone="🛠️", etiquette="C. Création",
 intro="Tu fabriques tes 4 pages en suivant ta maquette, étape par étape. Quand tu changes quelque chose, tu le notes.",
 taches=[
  T("C.ii","Je fabrique mes pages",
    f"""<p><strong>Crée</strong> ton site en suivant ces étapes, dans l'ordre.</p>
<ol class="consigne">
<li>Crée le dossier <code>mon-site</code> et un sous-dossier <code>images</code>.</li>
<li>Prépare tes images : les tiennes ou libres de droits, renommées sans espace ni accent, avec leur auteur noté.</li>
<li>Assemble la page d'accueil dans l'{EDIT} avec les composants de ta maquette ({BOITE}).</li>
<li>Règle les couleurs et les polices de ton cahier des charges ({ch(3)}).</li>
<li>Enregistre la page sous <code>accueil.html</code>, puis fais les 3 autres pages ({ch(6)}).</li>
<li>Termine chaque page dans <strong>VS Code</strong> : textes, liens du menu, texte alternatif des images ({ch(2)}, {ch(4)}).</li>
<li>Ajoute l'encadré « Besoin d'aide ? » et tes règles sur la page « Nos règles » ({ch(7)}).</li>
<li>Remplis la page « Messages » avec les messages de la boîte à messages bienveillants de la classe ({ch(8)}, {ch(9)}).</li>
<li>Clique sur chaque lien et ouvre le site sur un téléphone.</li></ol>""",
    attendu="<p>Le dossier <code>mon-site</code> complet : 4 pages HTML, les images, et des captures à 2 ou 3 moments du travail.</p>",
    piege="Noms de fichiers sans espace ni accent : <code>nos-regles.html</code>, pas <code>Nos règles.html</code>."),
  T("C.iii","Je suis mon plan",
    """<ol class="consigne">
<li>Avant de commencer, <strong>écris ton plan de travail</strong> : les étapes dans l'ordre, page par page, avec la séance prévue.</li>
<li>À la fin de <strong>chaque séance</strong>, <strong>documente</strong> ce que tu as fait.</li>
<li>Quand tu t'écartes de ta maquette, <strong>explique</strong> quoi et pourquoi.</li>
<li>À la fin, <strong>vérifie</strong> que ton site fonctionne comme prévu : 4 pages, tous les liens, l'aide visible.</li></ol>""",
    modele=tableau(["Séance","Ce que j'ai fait","Ce que j'ai changé","Pourquoi"], 3),
    attendu="<p>Le plan de travail, le journal de création (une ligne par séance) et la vérification finale.</p>",
    exemple="<p>« Séance 3 : j'ai mis l'encadré « À qui parler ? » tout en haut de la page Messages : en bas, on ne le voyait pas sur un téléphone. »</p>"),
 ],
 exo_titre="Petit test, puis ta checklist.",
 exo=vf("Bonne pratique ou pas ?", [
   ("Je mets une photo de mon ami sans lui demander.", "faux", "Pas de photo de visage : images à toi ou libres, avec l'auteur."),
   ("Tous mes fichiers sont dans le dossier mon-site.", "vrai", "Sinon les liens ne marchent pas."),
   ("Je clique sur chaque lien du menu pour vérifier.", "vrai", "Un lien cassé, c'est une page perdue."),
   ("Je change ma maquette sans rien noter.", "faux", "Note quoi et pourquoi.")]),
 diapos=["Diapo « Mon plan de travail »","Diapo « Ma réalisation » (captures à 2 ou 3 moments)","Diapo « Mes modifications justifiées »"],
 check=["Mon plan de travail est écrit <strong>avant</strong> de commencer.","J'ai suivi les <strong>9 étapes</strong> dans l'ordre.","Mes fichiers sont nommés <strong>sans espace ni accent</strong>, dans un seul dossier.","Le même menu est sur chaque page et <strong>tous les liens marchent</strong>.","Aucune <strong>donnée personnelle</strong> ; chaque image est à moi ou libre, avec son auteur.","Mon journal a <strong>une ligne par séance</strong>, avec les changements et leur raison."],
 rappels=(2, 3, 4, 5, 6, 7))

D = dict(fichier="projet-d.html", lettre="D", titre="Évaluation", icone="🧪", etiquette="D. Évaluation",
 intro="Tu prévois tes tests, tu fais utiliser ton site à de vrais membres de ta communauté, puis tu juges ton site avec ces données.",
 taches=[
  T("D.i","Mes tests",
    """<ol class="consigne">
<li><strong>Décris</strong> au moins <strong>3 tests</strong>, choisis dans la liste. Prévois-les <strong>avant</strong> de fabriquer ton site.</li>
<li><strong>Identifie</strong> qui testera (des membres de ta communauté) et combien de personnes.</li>
<li><strong>Explique</strong> quelles données chaque test donne, et quel critère du cahier des charges il vérifie.</li></ol>
<p><strong>Tests possibles :</strong></p>
<ul><li>Chronométrer le temps pour trouver l'encadré « Besoin d'aide ? ».</li>
<li>Donner une mission (« va sur la page Nos règles ») et compter les réussites.</li>
<li>Demander de redire les règles après lecture, et compter les règles retenues.</li>
<li>Demander avant puis après la visite : « Oserais-tu poster ta création dans ce groupe ? » (oui, non, peut-être).</li>
<li>Comparer le site au cahier des charges, critère par critère.</li>
<li>Ouvrir le site sur un téléphone et cliquer sur chaque lien.</li></ul>
<p><strong>Si ton client ne peut pas tester :</strong> <strong>explique</strong> pourquoi, et choisis des personnes proches (même âge, même passion), en le signalant.</p>""",
    modele=tableau(["Test","Qui, combien","Données recueillies","Critère vérifié"], 3),
    attendu="<p>Les tests choisis, le public de test et les données attendues.</p>"),
  T("D.ii","Mon site réussit-il ?",
    """<ol class="consigne">
<li><strong>Évalue</strong> chaque critère du cahier des charges : <strong>Oui ou Non</strong>, avec une <strong>preuve</strong> (une mesure, un comptage, une réponse de testeur).</li>
<li><strong>Présente</strong> tes données : nombre de testeurs, résultats de chaque test, réponses avant et après.</li>
<li><strong>Explique</strong> ce qui a bien marché et ce qui n'a pas marché, et <strong>pourquoi</strong>.</li></ol>""",
    modele=tableau(["N°","Mon critère","Oui / Non","Ma preuve"], 4),
    attendu="<p>Un tableau de vérification du cahier des charges, les données des tests et un texte d'explication.</p>",
    exemple="<p>« Critère 6 : oui, 3 nouveaux sur 3 ont trouvé « À qui parler ? » en moins de 10 secondes. Critère 3 : non, 2 sur 3 n'ont pas compris le lien « Galerie », parce que le mot ne dit pas qu'on peut y poster. »</p>"),
  T("D.iii","Mes améliorations",
    """<p><strong>Décris</strong> <strong>2 changements précis</strong> que tu ferais avec plus de temps. Pour chacun : ce qui ne marche pas (avec la donnée du test), ce que tu changerais, et le critère qui serait mieux respecté.</p>""",
    modele=tableau(["Ce qui ne marche pas (donnée)","Ce que je changerais","Critère mieux respecté"], 2),
    exemple="<p>« J'écrirais « Poste ta planche » à la place de « Galerie », parce que 2 testeurs sur 3 ne l'ont pas compris (critère 3). »</p>"),
  T("D.iv","L'impact de mon site",
    """<p><strong>Décris</strong> l'impact de ton site sur ton client : l'aide-t-il à <strong>créer</strong> et à <strong>partager</strong> sans peur ? Le <strong>rapproche</strong>-t-il des autres membres ? Le <strong>protège</strong>-t-il du harcèlement ?</p>
<ul><li>Appuie-toi sur tes données : les réponses avant et après la visite.</li>
<li>Cite ce qu'ont dit les testeurs (sans noms).</li>
<li>Relie ta réponse à l'énoncé de recherche : <em>Internet permet de renforcer les liens communautaires</em>.</li></ul>""",
    exemple="<p>« Avant la visite, 1 nouveau sur 3 osait poster une planche ; après, 3 sur 3. Un testeur a dit : « Je sais à qui parler si on se moque. » Mon site peut rapprocher anciens et nouveaux, mais seulement si les anciens respectent les règles. »</p>"),
 ],
 extra="""
  <section id="conseil" data-menu="Ma proposition" class="bloc tache" aria-labelledby="t-conseil">
    <p class="etiquette"><i>📣</i> Projet communautaire</p>
    <h2 id="t-conseil">Ma proposition au conseil des élèves</h2>
    <p>Propose au conseil des élèves comment faire des groupes de classe en ligne un lieu qui <strong>rapproche tous les élèves</strong>, en t'appuyant sur ton site et sur tes données. Tu dois pouvoir la présenter en 2 minutes.</p>
  </section>""",
 exo_titre="Petit test, puis ta checklist. Ensuite, relis et dépose ton portfolio et ton dossier mon-site.",
 exo=vf("Bonne évaluation ou pas ?", [
   ("Mon site est réussi parce que je le trouve beau.", "faux", "Il faut une preuve : un test, un chiffre."),
   ("2 testeurs sur 3 ont trouvé les règles en moins de 10 secondes.", "vrai", "Un chiffre, relié à un critère."),
   ("J'écris le nom de mes testeurs dans mon portfolio.", "faux", "Résultats sans noms."),
   ("Mes améliorations viennent de mes tests.", "vrai", "C'est ce qui les rend justifiées.")]),
 diapos=["Diapo « Mes tests » (résultats, sans noms)","Diapo « Mon évaluation du cahier des charges »","Diapo « Mes améliorations »","Diapo « L'impact de mon site »","Diapo « Ma proposition au conseil des élèves »","Diapo « Mes sources »"],
 check=["J'ai prévu <strong>3 tests</strong> avant de fabriquer, avec qui et combien.","J'ai testé avec au moins <strong>3 vrais utilisateurs</strong>, sans noter leurs noms.","J'ai vérifié mon cahier des charges <strong>critère par critère</strong>, avec une preuve.","J'ai écrit <strong>2 améliorations</strong> justifiées par mes tests.","J'ai décrit l'<strong>impact</strong> avec mes données avant/après.","Mon portfolio et mon dossier <code>mon-site</code> sont <strong>déposés</strong>."],
 rappels=(11, 7))

U.ecrire("projet.html", U.page_accueil(accueil))
for c in (A, B, C, D):
    U.ecrire(c["fichier"], U.page_critere(c))
