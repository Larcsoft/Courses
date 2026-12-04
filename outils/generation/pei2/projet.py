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
 "A.iii":"analyser un site ou une application qui protège ses utilisateurs.",
 "A.iv":"résumer mon site en 2 ou 3 phrases : quoi, pour qui, pourquoi.",
 "B.i":"écrire ce que mon site doit respecter, avec des contraintes que je pourrai vérifier.",
 "B.ii":"dessiner 3 pages d'accueil vraiment différentes, que d'autres comprennent.",
 "B.iii":"choisir un croquis, dire pourquoi, et faire ma maquette annotée.",
 "C.ii":"fabriquer mes pages avec les composants, puis dans VS Code, avec soin.",
 "C.iii":"suivre mon plan et ma maquette, obtenir 4 pages qui marchent, noter mes changements.",
 "D.i":"prévoir des tests avec de vrais utilisateurs, qui donnent des chiffres.",
 "D.ii":"dire, avec mes chiffres, ce qui respecte ou non mon cahier des charges.",
 "D.iii":"proposer 2 améliorations précises.",
 "D.iv":"dire si mon site rapproche et protège les membres de ma communauté."}

def T(code, titre, html, modele=None, piege=None, exemple=None, attendu=None):
    return dict(code=code, titre=titre, officiel=OFF[code], mots=MOTS[code], html=html, modele=modele, piege=piege, exemple=exemple, attendu=attendu)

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

A = dict(fichier="projet-a.html", lettre="A", titre="Recherche et analyse", icone="🔎", etiquette="A. Recherche et analyse",
 avant='\n  <section id="avant-a-i" data-menu="Avant A.i · Ma passion et mes problèmes" class="bloc tache" aria-labelledby="t-avant-a-i">\n    <p class="etiquette"><i>🔎</i> A. Recherche et analyse</p>\n    <h2 id="t-avant-a-i">Avant A.i · Ma passion créative et mes problèmes</h2>\n    <p>Une <strong>passion créative</strong>, c\'est une activité où tu <strong>crées quelque chose</strong>. Par exemple :</p>\n    <ul class="passions"><li>🎵 la création musicale</li><li>🎤 le chant, le slam, le rap</li><li>⚽ un sport précis : freestyle, skate, gymnastique</li><li>💃 la danse</li><li>🎨 la peinture</li><li>✏️ le dessin, le manga, la BD</li><li>🔨 le bricolage</li><li>🧵 la couture, la mode</li><li>💇 les tresses, la coiffure</li><li>🍰 la cuisine, la pâtisserie</li><li>📷 la photo</li><li>🎬 la vidéo, le montage</li><li>✍️ l\'écriture, les contes</li><li>🌱 le jardinage</li><li>🎲 inventer des jeux</li><li>💻 coder un jeu</li></ul>\n    <p class="question-cle">❓ <strong>Pose-toi la question :</strong> quel problème peut m\'amener à créer un site internet sur ma passion créative ?</p>\n    <p>Voici 22 problèmes, rangés en 5 familles. Ouvre chaque famille. Lis chaque problème et demande-toi : <em>est-ce que je l\'ai déjà vécu, ou vu chez quelqu\'un ?</em></p>\n    <div class="familles"><details><summary>😶 Je suis seul(e) avec ma passion</summary><ul><li>Personne autour de moi ne pratique ma passion.</li><li>Je ne sais pas où trouver d\'autres jeunes qui ont la même passion.</li><li>Les nouveaux du club ne connaissent personne et restent dans leur coin.</li><li>Ma famille ou mes amis ne comprennent pas ma passion.</li></ul></details><details><summary>🙈 Je n\'ose pas montrer mes créations</summary><ul><li>Quand je poste une création, personne ne répond.</li><li>J\'ai peur d\'être jugé(e), alors je garde mes créations pour moi.</li><li>Mes créations sont copiées ou reprises sans mon nom.</li><li>Les commentaires parlent de moi, pas de ma création.</li></ul></details><details><summary>😠 On se moque, on m\'exclut</summary><ul><li>On se moque de moi à cause de ma passion.</li><li>Des préjugés : « la couture, c\'est pour les filles », « la danse, ce n\'est pas pour les garçons ».</li><li>Je reçois des messages méchants en privé.</li><li>On m\'a retiré(e) du groupe, ou on ne m\'invite pas.</li><li>On se moque de mon physique dans mes vidéos de danse ou de sport.</li></ul></details><details><summary>📚 J\'ai du mal à apprendre et à progresser</summary><ul><li>Les tutoriels sont en anglais ou trop difficiles pour moi.</li><li>Sur Internet, les conseils sont faux ou se contredisent.</li><li>Je ne sais pas par où commencer.</li><li>Le matériel est cher, et je ne sais pas comment faire avec ce que j\'ai.</li><li>Personne ne me dit ce que je peux améliorer.</li></ul></details><details><summary>⚠️ Le groupe en ligne n\'est pas sûr</summary><ul><li>Le groupe n\'a pas de règles, chacun fait ce qu\'il veut.</li><li>Quand quelqu\'un est blessé, personne ne sait à qui parler.</li><li>Des inconnus demandent des photos, une adresse ou un numéro.</li><li>On partage des défis dangereux (figures risquées, outils mal utilisés).</li></ul></details></div>\n    <ol class="consigne">\n    <li><strong>Note</strong> ta passion créative.</li>\n    <li><strong>Note</strong> les 1 à 3 problèmes qui te parlent le plus. Tu peux aussi écrire <strong>ton propre problème</strong>.</li>\n    <li><strong>Sélectionne</strong> le problème que tu veux résoudre avec ton site : c\'est le point de départ de A.i.</li></ol>\n    <p class="piege">⚠️ Ici, ce sont des <strong>problèmes</strong> : ce qui ne va pas aujourd\'hui. Le <strong>besoin</strong> (« mon client a besoin d\'une solution pour… »), tu l\'écriras en A.i.</p>\n  </section>',
 intro="Tu comprends le problème, tu cherches, tu regardes ce qui existe. Puis tu résumes ton site en quelques phrases.",
 taches=[
  T("A.i","Mon problème précis",
    """<p>Tu écris un texte en <strong>quatre parties</strong>. Repars de ton projet 4.1 de l'activité conceptuelle.</p>
<ol><li><strong>Ma passion créative.</strong> Choisis une activité où tu <strong>crées quelque chose</strong> : dessin, musique, cuisine, couture, photo, danse, BD, code… Regarder des séries ou jouer à un jeu ne compte pas : tu ne crées rien.</li>
<li><strong>Le problème qui me pousse à agir.</strong> Dans le groupe en ligne de cette passion, que se passe-t-il ? Où (quel groupe, quelle application) ? Appuie-toi sur <strong>un fait, un chiffre ou une observation</strong>.</li>
<li><strong>Mon client.</strong> Relis le problème que tu as choisi, puis réponds dans l'ordre :
<ul><li>Qui est la <strong>première personne</strong> qui vit ce problème ? Regarde bien comment ta phrase commence.</li>
<li>Qui d'autre le vit <strong>comme cette personne</strong> ? (même âge, même passion, même groupe)</li>
<li><strong>Décris</strong> ton client : qui (âge, classe), ce qu'il crée, comment il utilise le groupe en ligne, et <strong>comment le problème le touche</strong>.</li></ul></li>
<li><strong>Le besoin, expliqué et justifié.</strong> <em>Expliquer</em> : « Mon client a besoin d'une solution pour… ». <em>Justifier</em> : « C'est important, parce que si rien ne change… ». Fais le lien avec l'énoncé de recherche : <em>Internet permet de renforcer les liens communautaires</em>.</li></ol>""",
    modele="<p><strong>1. Ma passion créative :</strong> … Je crée …</p><p><strong>2. Le problème qui me pousse à agir :</strong> Dans … (groupe, application), … (fait, chiffre ou observation).</p><p><strong>3. Mon client :</strong> La première personne qui vit ce problème, c'est … D'autres le vivent aussi : … (qui, âge, ce qu'ils créent). Le problème nous touche, parce que …</p><p><strong>4. Le besoin :</strong> Mon client a besoin d'une solution pour … C'est important, parce que si rien ne change, … Un site peut renforcer les liens de notre communauté, parce que …</p>",
    piege="Le problème seul ne suffit pas. Sans <strong>client décrit</strong> et sans <strong>besoin expliqué et justifié</strong>, l'aspect A.i n'est pas complet.",
    exemple="""<p><strong>Ma passion créative :</strong> je dessine des BD. Je crée des planches de 4 cases.</p>
<p><strong>Le problème qui me pousse à agir :</strong> dans le groupe WhatsApp du club BD, les nouveaux de 6e qui postent leurs premières planches ne reçoivent aucune réponse, ou des moqueries. Ce trimestre, 3 nouveaux sur 5 ont quitté le groupe.</p>
<p><strong>Mon client :</strong> la première personne qui a vécu ce problème, c'est moi. En arrivant en 6e, j'ai posté ma première planche et personne n'a répondu. D'autres le vivent comme moi : les nouveaux élèves de 6e (11 ans) qui dessinent. Ils ne connaissent encore personne au collège, et le groupe est leur premier contact avec le club. Après une moquerie, ils n'osent plus montrer leurs dessins.</p>
<p><strong>Le besoin :</strong> ils ont besoin d'un endroit où partager leurs planches, recevoir des commentaires bienveillants et savoir à qui parler. C'est important, parce que si rien ne change, ils arrêteront de dessiner et resteront seuls. Un site avec des règles claires peut renforcer les liens entre anciens et nouveaux.</p>"""),
  T("A.ii","Mon plan de recherche",
    f"""<p class="question-cle">❓ <strong>Pour faire un site simple en HTML, que dois-je rechercher ?</strong> Reprends la démarche du {ch(10)} et suis les 5 étapes dans l'ordre.</p>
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
    modele=tableau(["N°","Ma question","Pour quelle page","Texte, image ou vidéo ?","Principale ou secondaire","Rang (1 = la plus importante)","Où chercher"], 4)
      + "<p><strong>Sous le tableau :</strong></p><p>Résultat n° 1 : … Source : …</p><p>Résultat n° 2 : … Source : …</p><p>…</p><p><strong>Ma hiérarchie :</strong> la recherche n° … est au rang 1, parce que sans elle … La recherche n° … est au dernier rang, parce que …</p>",
    attendu="<p>Dans ton fascicule : la carte mentale de ton site, le tableau numéroté, puis <strong>tous les résultats</strong> de tes recherches, numérotés comme le tableau, avec leurs sources, et ta hiérarchie justifiée.</p>",
    piege="<strong>Le tableau ne suffit pas.</strong> Un plan sans résultats n'est pas une recherche. Chaque ligne du tableau doit avoir son résultat, avec le même numéro, sous le tableau et dans ton fascicule. Et pas de noms dans les réponses de ton enquête.",
    exemple="""<p><strong>Carte mentale :</strong> au centre « Le coin des nouveaux dessinateurs ». Branche « Ma passion » : 3 planches, les étapes d'une BD, une vidéo de technique. Branche « Nos règles » : 3 règles, le bouton signaler. Branche « Besoin d'aide ? » : à qui parler au collège.</p>
<p><strong>Ligne 2 du tableau :</strong> « Quelles sont les étapes pour faire une planche de BD ? » · Ma passion · texte et vidéo · secondaire · rang 4 · une vidéo de tutoriel, le CDI.</p>
<p><strong>Ma hiérarchie :</strong> « La recherche n° 1 (que vivent les nouveaux quand ils postent ?) est au rang 1 : sans elle, je ne sais pas de quoi protéger mes clients. La recherche n° 5 (les couleurs du site) est au dernier rang : elle rend le site agréable, mais ne protège personne. »</p>
<p><strong>Résultat n° 2 :</strong> « 1. le scénario, 2. le crayonné, 3. l'encrage, 4. la couleur. » Vidéo : lien de la chaîne, autorisée pour un usage scolaire. Source : la chaîne, 2024.</p>"""),
  T("A.iii","J'analyse un site qui existe",
    """<p>Choisis un site ou une application que des jeunes utilisent. Réponds à trois questions :</p>
<ol><li>Comment protège-t-il ses utilisateurs (règles, bouton signaler, aide) ?</li><li>Qu'est-ce qui est facile à trouver ?</li><li>Qu'est-ce que je reprends pour mon site ?</li></ol>"""),
  T("A.iv","Mon énoncé de projet",
    """<p>En 2 ou 3 phrases : ce que tu vas créer, <strong>pour qui</strong>, <strong>pourquoi</strong>, avec quels outils.</p>""",
    modele="<p>Je vais créer un site de 4 pages pour … Ils pourront … Le site leur dira … Je le fabriquerai avec …</p>",
    exemple="<p>« Je vais créer un site de 4 pages pour les nouveaux élèves de 6e. Ils trouveront les clubs et un encadré « À qui parler ? ». Je le fabriquerai avec les composants, puis dans VS Code. »</p>"),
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
 check=["Ma passion est <strong>créative</strong> : je crée quelque chose.","Mon problème dit <strong>quoi et où</strong>, avec <strong>un fait ou un chiffre</strong>.","J'ai trouvé <strong>la première personne</strong> qui vit le problème, puis les autres qui le vivent comme elle.","Mon <strong>client</strong> est décrit : qui, ce qu'il crée, comment le problème le touche.","Le <strong>besoin</strong> est <strong>expliqué</strong> (« a besoin de… ») et <strong>justifié</strong> (« si rien ne change… »).","J'ai fait la <strong>carte mentale</strong> de mon site : une branche par page.","J'ai cherché les <strong>textes, images et vidéos</strong> de chaque page.","Chaque ligne de mon tableau est <strong>numérotée</strong> et a son <strong>résultat</strong> sous le tableau, avec sa source.","Mes recherches sont <strong>hiérarchisées</strong> : principales ou secondaires, avec un <strong>rang</strong>, et le rang 1 et le dernier sont justifiés.","Tous mes résultats sont <strong>dans mon fascicule</strong>.","J'ai analysé <strong>un site existant</strong>.","Mon énoncé dit <strong>quoi, pour qui, pourquoi</strong>."],
 rappels=(10, 7))

B = dict(fichier="projet-b.html", lettre="B", titre="Développement des idées", icone="✏️", etiquette="B. Développement des idées",
 intro="Tu écris ce que ton site doit respecter, tu dessines 3 idées, tu choisis, puis tu fais le plan de ta page.",
 taches=[
  T("B.i","Mon cahier des charges",
    f"""<p>D'abord la <strong>fonction principale</strong>, toujours avec le même modèle. Puis <strong>une contrainte par catégorie</strong> : public, contenu, sécurité et respect, navigation, forme graphique, technique, test ({ch(11)}).</p>""",
    modele="<p>Mon site doit permettre à … de … en se sentant respecté(e)s et en sécurité.</p>" + tableau(["Catégorie","Ma contrainte (vérifiable)"], 3),
    piege="« Le site doit être joli » ne se vérifie pas. « 2 couleurs + 1 fond » se vérifie."),
  T("B.ii","Trois croquis différents",
    """<p>Dessine à la main <strong>trois pages d'accueil</strong> vraiment différentes : un autre ordre des boîtes, une autre place pour l'aide, d'autres composants. Écris le nom de chaque boîte.</p>""",
    exemple="<p>Croquis 1 : le menu à gauche. Croquis 2 : l'encadré « À qui parler ? » tout en haut. Croquis 3 : des cartes pour les clubs, l'aide en bas.</p>"),
  T("B.iii","Mon choix et ma maquette",
    f"""<p>Garde un croquis et donne <strong>2 raisons</strong> tirées de ton cahier des charges. Puis fais :</p>
<ul><li>le <strong>plan du site</strong> : les 4 pages, leurs noms de fichiers, les liens du menu ({ch(6)}) ;</li>
<li>la <strong>maquette annotée</strong> : une boîte par composant, avec son nom, sa couleur et son contenu.</li></ul>""",
    exemple="<p>« Je choisis le croquis n° 2 : l'aide se voit sans faire défiler (contrainte de test), et le menu est en haut de chaque page (navigation). »</p>"),
 ],
 exo_titre="Petit test, puis ta checklist.",
 exo=vf("Contrainte vérifiable ?", [
   ("Le même menu sur les 4 pages.", "vrai", "On regarde les 4 pages."),
   ("Le site est sécurisé.", "faux", "Dis quoi exactement : « aucun nom de famille, aucune photo de visage »."),
   ("3 élèves sur 3 trouvent l'aide en moins de 10 secondes.", "vrai", "On teste avec un chronomètre."),
   ("Le site plaît à tout le monde.", "faux", "Impossible à vérifier.")]),
 diapos=["Diapo « Mon cahier des charges »","Diapo « Mes trois croquis » (photos)","Diapo « Mon choix »","Diapo « Le plan de mon site et ma maquette »"],
 check=["Ma fonction principale suit le <strong>modèle</strong>.","Chaque contrainte se vérifie par <strong>oui ou non</strong>.","Mes trois croquis sont <strong>vraiment différents</strong>.","Mon choix donne <strong>2 raisons</strong> tirées du cahier des charges.","Ma maquette nomme <strong>chaque composant</strong>."],
 rappels=(11, 6, 5))

C = dict(fichier="projet-c.html", lettre="C", titre="Création", icone="🛠️", etiquette="C. Création",
 intro="Tu fabriques tes 4 pages en suivant ta maquette. Quand tu changes quelque chose, tu le notes.",
 taches=[
  T("C.ii","Je fabrique mes pages",
    f"""<p>Pour chaque page :</p>
<ol><li>assemble les composants dans l'{EDIT}, dans l'ordre de ta maquette ;</li>
<li>enregistre la page dans ton dossier <code>mon-site</code> ;</li>
<li>termine-la dans <strong>VS Code</strong> : textes, couleurs, liens du menu.</li></ol>
<p>La boîte à messages bienveillants de la classe ({ch(8)}, {ch(9)}) alimente ta page « Messages ».</p>""",
    piege="Noms de fichiers sans espace ni accent : <code>nos-regles.html</code>, pas <code>Nos règles.html</code>."),
  T("C.iii","Je suis mon plan",
    """<p>Écris d'abord ton <strong>plan de travail</strong> : les étapes dans l'ordre, page par page. À la fin de chaque séance, coche ce qui est fait. Quand tu t'écartes de ta maquette, note <strong>quoi</strong> et <strong>pourquoi</strong>.</p>""",
    modele=tableau(["Date","Ce que j'ai changé","Pourquoi"], 2),
    exemple="<p>« J'ai mis l'encadré « À qui parler ? » tout en haut de la page Clubs : en bas, on ne le voyait pas sur un téléphone. »</p>"),
 ],
 exo_titre="Petit test, puis ta checklist.",
 exo=vf("Bonne pratique ou pas ?", [
   ("Je mets une photo de mon ami sans lui demander.", "faux", "Pas de photo de visage : images à toi ou libres, avec l'auteur."),
   ("Tous mes fichiers sont dans le dossier mon-site.", "vrai", "Sinon les liens ne marchent pas."),
   ("Je clique sur chaque lien du menu pour vérifier.", "vrai", "Un lien cassé, c'est une page perdue."),
   ("Je change ma maquette sans rien noter.", "faux", "Note quoi et pourquoi.")]),
 diapos=["Diapo « Mon plan de travail »","Diapo « Ma réalisation » (captures à 2 ou 3 moments)","Diapo « Mes modifications justifiées »"],
 check=["Mon plan de travail est écrit <strong>avant</strong> de commencer.","Mes fichiers sont nommés <strong>sans espace ni accent</strong>, dans un seul dossier.","Le même menu est sur chaque page et <strong>tous les liens marchent</strong>.","Aucune <strong>donnée personnelle</strong> ; chaque image est à moi ou libre, avec son auteur.","J'ai noté au moins <strong>un changement</strong> avec sa raison."],
 rappels=(2, 3, 4, 5, 6, 7))

D = dict(fichier="projet-d.html", lettre="D", titre="Évaluation", icone="🧪", etiquette="D. Évaluation",
 intro="Tu fais utiliser ton site à de vrais élèves, tu notes les résultats, et tu juges ton site avec ces chiffres.",
 taches=[
  T("D.i","Mes tests",
    """<p>Fais utiliser ton site à <strong>2 ou 3 élèves</strong> de ta communauté. Donne-leur des missions et mesure :</p>
<ul><li>trouver l'aide (combien de secondes ?) ;</li><li>passer d'une page à l'autre (réussi ou non ?) ;</li><li>lire les règles (combien en retiennent-ils ?).</li></ul>""",
    modele=tableau(["Mission","Élève 1","Élève 2","Élève 3"], 3)),
  T("D.ii","Mon site réussit-il ?",
    """<p>Reprends <strong>chaque contrainte</strong> de ton cahier des charges : oui ou non, avec la preuve.</p>""",
    exemple="<p>« 3 élèves sur 3 ont trouvé « À qui parler ? » en moins de 10 secondes : oui. Mais 2 sur 3 n'ont pas compris le lien « Clubs » : non. »</p>"),
  T("D.iii","Mes améliorations",
    """<p>Propose <strong>2 changements précis</strong> que tu ferais avec plus de temps, chacun justifié par un test.</p>""",
    exemple="<p>« J'écrirais « Les clubs du collège » à la place de « Clubs », parce que 2 testeurs sur 3 ne l'ont pas compris. »</p>"),
  T("D.iv","L'impact de mon site",
    """<p>Ton site aide-t-il à <strong>rapprocher</strong> les membres et à les <strong>protéger</strong> du harcèlement ? Réponds avec les résultats de tes tests et ce qu'ont dit les testeurs.</p>"""),
 ],
 extra="""
  <section id="conseil" data-menu="Ma proposition" class="bloc tache" aria-labelledby="t-conseil">
    <p class="etiquette"><i>📣</i> Projet communautaire</p>
    <h2 id="t-conseil">Ma proposition au conseil des élèves</h2>
    <p>Propose au conseil des élèves comment faire des groupes de classe en ligne un lieu qui <strong>rapproche tous les élèves</strong>, en t'appuyant sur ton site. Tu dois pouvoir la présenter en 2 minutes.</p>
  </section>""",
 exo_titre="Petit test, puis ta checklist. Ensuite, relis et dépose ton portfolio et ton dossier mon-site.",
 exo=vf("Bonne évaluation ou pas ?", [
   ("Mon site est réussi parce que je le trouve beau.", "faux", "Il faut une preuve : un test, un chiffre."),
   ("2 testeurs sur 3 ont trouvé les règles en moins de 10 secondes.", "vrai", "Un chiffre, relié à une contrainte."),
   ("J'écris le nom de mes testeurs dans mon portfolio.", "faux", "Résultats sans noms."),
   ("Mes améliorations viennent de mes tests.", "vrai", "C'est ce qui les rend justifiées.")]),
 diapos=["Diapo « Mes tests » (résultats, sans noms)","Diapo « Mon évaluation du cahier des charges »","Diapo « Mes améliorations »","Diapo « L'impact de mon site »","Diapo « Ma proposition au conseil des élèves »","Diapo « Mes sources »"],
 check=["J'ai testé avec au moins <strong>2 vrais utilisateurs</strong>, sans noter leurs noms.","J'ai vérifié mon cahier des charges <strong>ligne par ligne</strong>.","J'ai écrit <strong>2 améliorations</strong> précises.","Ma proposition s'appuie sur <strong>mon site</strong>.","Mon portfolio et mon dossier <code>mon-site</code> sont <strong>déposés</strong>."],
 rappels=(11, 7))

U.ecrire("projet.html", U.page_accueil(accueil))
for c in (A, B, C, D):
    U.ecrire(c["fichier"], U.page_critere(c))
