"""Génère les pages Projet du PEI 1 (Expression des émotions, infographie) : projet.html (accueil) + projet-a/b/c/d.html.
Lancer depuis fr/pei1/design-graphique : python3 ../../../outils/generation/projet.py
Structure calquée sur les projets U1&2 de l'enseignant (une page par critère, découpée par tâche, point d'arrêt en fin de critère).
Intitulés officiels : projet U1&2 PEI-1 « Mon défi ATL » (A.i, A.ii, B.i, B.ii, C.ii, C.iii, D.i, D.ii)
et objectifs de 1re année des évaluations U3 (A.iii, A.iv, B.iii, B.iv).
Textes courts (11-12 ans). Le fil rouge (Ama, l'infographie sur le sommeil) est dans un AUTRE contexte que les défis des élèves."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from projet_criteres import Unite, tableau, vf

src = open("activite-conceptuelle.html", encoding="utf-8").read()
integre = re.search(r"<script>/\* Dans une iframe.*?</script>", src, re.S).group(0)

CH = {1:("01-elements.html","Les éléments"),2:("02-typographie.html","La typographie"),3:("03-couleur.html","La couleur"),
      4:("04-composition.html","La composition"),5:("05-images.html","Les images"),6:("06-paint-net.html","Paint.net"),
      7:("07-mise-en-page.html","Canva et Word"),8:("08-infographie.html","L'infographie"),9:("09-recherche.html","La recherche"),
      10:("10-cahier-des-charges.html","Le cahier des charges")}

PAGES = [("projet.html","","Le projet","la mission, les étapes"),
         ("projet-a.html","A","Rechercher","2 h"),
         ("projet-b.html","B","Concevoir","2 h"),
         ("projet-c.html","C","Réaliser","4 h"),
         ("projet-d.html","D","Évaluer et rendre","1 h 30 + 30 min")]

DECO = '<svg class="calage" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="11" fill="none" stroke="#F7F3EA" stroke-width="1.5"/><path d="M20 2v36M2 20h36" stroke="#F7F3EA" stroke-width="1.5"/></svg>'

U = Unite(niveau=1, titre_unite="Expression des émotions", deco=DECO,
          css=["base.css","themes/atelier-graphique.css","exercices.css","menus.css"],
          integre=integre, chapitres=CH, pages=PAGES, fil_nom="Exemple d'Ama")

def ch(n): return f'<a class="hors-sites" href="{CH[n][0]}">chapitre {n}</a><span class="dans-sites">chapitre {n} · {CH[n][1]}</span>'

OFF = {"A.i":"Expliquer et justifier la nécessité d'une solution à un problème.",
 "A.ii":"Énoncer et classer par ordre de priorité les recherches principales et secondaires nécessaires pour développer une solution au problème.",
 "A.iii":"Décrire les caractéristiques principales d'un produit existant servant d'inspiration pour trouver une solution au problème.",
 "A.iv":"Présenter les principales conclusions des recherches pertinentes qu'ils ont menées.",
 "B.i":"Élaborer une liste de critères de réussite pour la solution.",
 "B.ii":"Présenter des idées de conception faisables, qui peuvent être correctement interprétées par d'autres.",
 "B.iii":"Présenter la conception retenue.",
 "B.iv":"Créer un dessin ou un schéma de planification qui présente les principaux détails pour réaliser la solution retenue.",
 "C.ii":"Faire preuve d'excellentes compétences techniques lors de la création de la solution.",
 "C.iii":"Suivre le plan pour créer la solution, qui fonctionne comme prévu.",
 "D.i":"Concevoir des méthodes de test pour mesurer le degré de réussite de la solution.",
 "D.ii":"Expliquer le degré de réussite de la solution."}
MOTS = {"A.i":"décrire mon problème précis et mon client, expliquer et justifier son besoin, et choisir l'émotion.",
 "A.ii":"faire mon plan de recherche, avec 2 sources fiables, et dire quelle question compte le plus.",
 "A.iii":"analyser une infographie qui existe avec la grille du cours.",
 "A.iv":"écrire mon énoncé de projet : quoi, pour qui, pourquoi, avec quel outil.",
 "B.i":"écrire mon cahier des charges : ma fonction principale et des contraintes que je peux vérifier.",
 "B.ii":"dessiner 3 croquis vraiment différents, annotés.",
 "B.iii":"choisir un croquis et dire pourquoi.",
 "B.iv":"faire ma maquette annotée : couleurs, polices, tailles.",
 "C.ii":"préparer mes images dans Paint.net et assembler mon infographie dans Canva ou Word, avec soin.",
 "C.iii":"suivre mon plan de travail et noter chaque changement avec sa raison.",
 "D.i":"tester mon infographie sur de vrais lecteurs de mon public.",
 "D.ii":"dire, avec les réponses des lecteurs et mon cahier des charges, si j'ai réussi, et comment améliorer."}

def T(code, titre, html, modele=None, piege=None, exemple=None):
    return dict(code=code, titre=titre, officiel=OFF[code], mots=MOTS[code], html=html, modele=modele, piege=piege, exemple=exemple)

accueil = dict(
 fichier="projet.html",
 h1="Le projet : <span>mon infographie</span>",
 lead="<strong>Ta mission :</strong> créer une <strong>infographie de sensibilisation</strong> sur un défi mondial, pour un public de tous âges, et provoquer une émotion : inquiétude, espoir ou envie d'agir.",
 lettre="""<p class="de">De : l'équipe de la semaine de sensibilisation · À : les designers de la classe</p>
<p>Bonjour,</p>
<p>Pour notre semaine de sensibilisation, nous voulons afficher des <strong>infographies</strong> dans le collège. Chacune parle d'un <strong>défi mondial</strong> et doit faire <strong>ressentir</strong> quelque chose : de l'inquiétude, de l'espoir ou l'envie d'agir.</p>
<p>Choisissez votre défi :</p>
<ul class="defis"><li>💧 L'eau</li><li>♻️ Les déchets plastiques</li><li>🍎 Le gaspillage alimentaire</li><li>🦋 La biodiversité</li><li>⚡ L'énergie</li><li>🤝 Le harcèlement</li></ul>
<p>Format vertical, réalisé dans Canva (ou Word), avec des images libres de droits et une source. Merci !</p>""",
 cours=f"""<p>Les cours sont tes outils. Tu t'en sers quand une tâche te le demande.</p>
<ul><li><strong>Les bases du design graphique</strong> : {ch(1)}, {ch(2)}, {ch(3)}, {ch(4)}.</li>
<li><strong>Les images et les outils</strong> : {ch(5)}, {ch(6)}, {ch(7)}.</li>
<li><strong>Le projet</strong> : {ch(8)}, {ch(9)}, {ch(10)}.</li></ul>""",
 etapes=[("projet-a.html","A","Rechercher · 2 h","Mon problème, mon plan de recherche, une infographie analysée, mon énoncé."),
         ("projet-b.html","B","Concevoir · 2 h","Mon cahier des charges, 3 croquis, mon choix, ma maquette."),
         ("projet-c.html","C","Réaliser · 4 h","Mes images, mon infographie dans Canva ou Word, mes changements."),
         ("projet-d.html","D","Évaluer et rendre · 2 h","Mes tests, ma réussite, mes améliorations, le dépôt.")],
 taches=[dict(code=k, officiel=OFF[k], mots=MOTS[k]) for k in OFF],
 evaluation="""<p>Chaque page se termine par un <strong>point d'arrêt</strong> : tu vérifies ta checklist avant de passer à la suite.</p>
<div class="sommative"><h3>🎯 L'évaluation finale (1 h 30)</h3><p>À la fin du projet, tu présentes ton infographie et ton portfolio. Ton enseignant te donnera la date.</p></div>""",
 portfolio="""<p>Ton <strong>portfolio</strong> est un document de présentation (Google Slides recommandé, PowerPoint accepté) avec <strong>une diapositive par aspect</strong>. Tu en remplis quelques-unes à chaque point d'arrêt. Ton enseignant te donne le modèle.</p>
<p>Ce site <strong>n'enregistre rien</strong> : les cases à cocher servent seulement à te guider.</p>""",
 fil_rouge=("Ama et l'infographie sur le sommeil", """<p>Chaque tâche montre un exemple <strong>sur un autre sujet</strong> que les défis de la liste. Ama crée une infographie <strong>« Dors mieux, apprends mieux »</strong> pour les élèves de 6e, qui se couchent tard avec leur téléphone. Elle veut leur donner <strong>envie d'agir</strong>.</p>
<p>Son sujet n'est pas le tien : regarde <strong>comment</strong> elle fait, puis fais-le avec ton défi.</p>"""),
)

A = dict(fichier="projet-a.html", lettre="A", titre="Rechercher", icone="🔎", etiquette="Étape 1 · 2 h · critère A",
 intro="Tu choisis ton défi, tu cherches des faits, tu regardes une vraie infographie. À la fin, tu sais ce que tu vas créer.",
 taches=[
  T("A.i","Mon problème, mon public, mon émotion",
    """<p>Écris un texte en <strong>quatre parties</strong>.</p>
<ol><li><strong>Le problème.</strong> Dans ton défi mondial, choisis <strong>un problème précis</strong> : que se passe-t-il, où ? Appuie-toi sur <strong>un fait, un chiffre ou une observation</strong>.</li>
<li><strong>Mon client.</strong> Décris <strong>un seul public précis</strong> : qui (âge, classe), ses habitudes, et <strong>comment le problème le touche</strong>.</li>
<li><strong>Le besoin, expliqué et justifié.</strong> <em>Expliquer</em> : « Mon public a besoin de… ». <em>Justifier</em> : « C'est important, parce que si rien ne change… ».</li>
<li><strong>L'émotion.</strong> Quelle émotion veux-tu provoquer (inquiétude, espoir, envie d'agir), et pourquoi elle peut faire agir ton public. Fais le lien avec l'énoncé de recherche : <em>pour une communication efficace, la forme est aussi importante que le message</em>.</li></ol>""",
    modele="<p><strong>Le problème :</strong> … (fait, chiffre ou observation). <strong>Mon client :</strong> … Le problème le touche, parce que … <strong>Le besoin :</strong> Mon public a besoin de … C'est important, parce que si rien ne change, … <strong>L'émotion :</strong> … parce que …</p>",
    piege="Le problème seul ne suffit pas. Sans <strong>client décrit</strong> et sans <strong>besoin expliqué et justifié</strong>, A.i n'est pas complet.",
    exemple="""<p><strong>Le problème :</strong> beaucoup d'élèves de 6e se couchent après 23 h avec leur téléphone. Dans ma classe, 18 élèves sur 25 disent regarder un écran au lit.</p>
<p><strong>Mon client :</strong> les élèves de 6e du collège (11 ans). Le matin, ils s'endorment en classe et oublient leurs leçons.</p>
<p><strong>Le besoin :</strong> ils ont besoin de comprendre pourquoi le sommeil compte et de connaître 3 gestes simples. C'est important, parce que si rien ne change, leurs notes et leur santé vont baisser.</p>
<p><strong>L'émotion :</strong> l'envie d'agir, parce qu'un geste facile à faire dès ce soir donne envie d'essayer.</p>"""),
  T("A.ii","Mon plan de recherche",
    f"""<p>Écris <strong>une question par partie</strong> de ton infographie : les causes, les conséquences, un chiffre, des gestes. Trouve <strong>2 sources fiables</strong> (nom, titre, année). Puis dis quelle question compte le plus. Le générateur du {ch(9)} t'aide.</p>""",
    modele=tableau(["Ma question","Où chercher","Ce que j'ai trouvé","Source (nom, année)"], 4),
    piege="Un chiffre sans source ne compte pas : note toujours d'où il vient."),
  T("A.iii","J'analyse une infographie qui existe",
    f"""<p>Prends une vraie infographie et remplis la grille du {ch(8)} : le titre, le chiffre clé, les pictogrammes, les couleurs, la source. Qu'est-ce que tu veux reprendre ?</p>"""),
  T("A.iv","Mon énoncé de projet",
    """<p>En 2 ou 3 phrases : ce que tu vas créer, <strong>pour qui</strong>, <strong>pourquoi</strong>, avec quel outil.</p>""",
    exemple="<p>« Je vais créer une infographie verticale pour les élèves de 6e sur le sommeil. Elle montrera trois gestes simples pour dormir plus. Je la réaliserai avec Canva. »</p>"),
 ],
 exo_titre="Petit test, puis ta checklist.",
 exo=vf("Bonne idée ou pas ?", [
   ("Mon public : « tout le monde ».", "faux", "Choisis un seul public."),
   ("J'ai noté le nom et l'année de mes 2 sources.", "vrai", "Une source fiable se cite."),
   ("Mon problème : « la pollution ».", "faux", "Trop large : quoi, qui, où ?"),
   ("Mon énoncé dit avec quel outil je vais travailler.", "vrai", "Quoi, pour qui, pourquoi, avec quel outil.")]),
 diapos=["Diapo « Mon problème et mon public »","Diapo « Ma recherche » (faits, chiffres, sources)","Diapo « Mon analyse d'un exemple »","Diapo « Mon énoncé de projet »"],
 check=["J'ai un <strong>problème précis</strong>, avec un fait ou un chiffre.","Mon <strong>client</strong> est décrit : qui, comment le problème le touche.","Le <strong>besoin</strong> est <strong>expliqué</strong> et <strong>justifié</strong> (« si rien ne change… »).","Mes questions cherchent les <strong>causes</strong>, les <strong>conséquences</strong>, un <strong>chiffre</strong> et des <strong>gestes</strong>.","J'ai noté <strong>2 sources fiables</strong> avec leur année.","J'ai rempli la grille pour <strong>une infographie existante</strong>.","Mon énoncé dit <strong>quoi, pour qui, pourquoi, avec quel outil</strong>."],
 rappels=(8, 9))

B = dict(fichier="projet-b.html", lettre="B", titre="Concevoir", icone="✏️", etiquette="Étape 2 · 2 h · critère B",
 intro="Tu écris tes règles, tu dessines 3 idées à la main, tu choisis, puis tu fais ta maquette au propre.",
 taches=[
  T("B.i","Mon cahier des charges",
    f"""<p>Ta <strong>fonction principale</strong> en une phrase, puis tes <strong>contraintes</strong> : public, contenu obligatoire, forme graphique, format et technique, temps, émotion ({ch(10)}).</p>""",
    modele="<p>Mon infographie doit faire comprendre … à … pour …</p>" + tableau(["Catégorie","Ma contrainte"], 3),
    piege="« Elle doit être jolie » ne se vérifie pas. « 3 couleurs maximum » se vérifie : je compte."),
  T("B.ii","Trois croquis différents",
    """<p>Dessine <strong>trois croquis</strong> à la main, vraiment différents : autre place pour le titre, autre ordre des blocs, autres pictogrammes. Annote chacun : couleurs, polices, blocs.</p>"""),
  T("B.iii","Mon choix",
    """<p>Garde un croquis et donne <strong>au moins 2 raisons</strong> tirées de ton cahier des charges.</p>""",
    exemple="<p>« Je choisis le croquis n° 2 : le chiffre clé est en haut, très grand (hiérarchie), et les trois gestes sont alignés à gauche, faciles à lire pour des 6e. »</p>"),
  T("B.iv","Ma maquette annotée",
    f"""<p>Redessine le croquis choisi <strong>au propre</strong> : couleurs (codes), polices, tailles, place de chaque bloc. Avec ta maquette, tu sais déjà quoi faire devant l'ordinateur. La checklist du {ch(10)} t'aide.</p>"""),
 ],
 exo_titre="Petit test, puis ta checklist.",
 exo=vf("Contrainte vérifiable ?", [
   ("3 couleurs maximum.", "vrai", "Je compte les couleurs."),
   ("Des couleurs sympas.", "faux", "On ne peut pas répondre par oui ou non."),
   ("Une source en bas de l'infographie.", "vrai", "Je regarde si elle y est."),
   ("Elle doit plaire.", "faux", "À qui ? Comment le vérifier ?")]),
 diapos=["Diapo « Mon cahier des charges »","Diapo « Mes trois croquis » (photos)","Diapo « Mon choix et mes raisons »","Diapo « Ma maquette annotée »"],
 check=["Mon cahier des charges liste <strong>3 couleurs</strong> et <strong>2 polices</strong>.","Chaque contrainte se vérifie par <strong>oui ou non</strong>.","Mes trois croquis sont <strong>vraiment différents</strong> et annotés.","Mon choix donne <strong>2 raisons</strong> liées au cahier des charges.","Ma maquette indique couleurs, polices et tailles."],
 rappels=(10, 3, 4))

C = dict(fichier="projet-c.html", lettre="C", titre="Réaliser", icone="🛠️", etiquette="Étape 3 · 4 h · critère C",
 intro="Tu passes à l'ordinateur avec ta maquette à côté de toi. Tu prépares les images, tu assembles, tu exportes.",
 taches=[
  T("C.ii","Je fabrique mon infographie",
    f"""<ol><li><strong>Mes images</strong> dans Paint.net : recadrées, détourées, au bon format ({ch(5)}, {ch(6)}).</li>
<li><strong>Mon infographie</strong> dans Canva (ou Word) : blocs alignés sur une grille, titre, chiffre clé, pictogrammes de même style, source ({ch(7)}).</li>
<li><strong>L'export</strong> en PDF et en PNG.</li></ol>""",
    piege="Une image avec un fond transparent s'enregistre en PNG, pas en JPG."),
  T("C.iii","Je suis mon plan",
    """<p>Avant de commencer, écris ton <strong>plan de travail</strong> : les étapes dans l'ordre. Quand tu t'écartes de ta maquette, note <strong>quoi</strong> et <strong>pourquoi</strong> dans ton journal.</p>""",
    modele=tableau(["Ce que j'ai changé","Pourquoi"], 2),
    exemple="<p>« J'ai changé la police du titre : elle était trop fine sur le fond bleu nuit (contraste). »</p>"),
 ],
 exo_titre="Petit test, puis ta checklist.",
 exo=vf("Bonne pratique ou pas ?", [
   ("J'utilise une image trouvée sur Internet sans savoir si elle est libre.", "faux", "Images libres de droits, ou les tiennes."),
   ("J'aligne mes blocs sur une grille.", "vrai", "C'est la règle de la composition."),
   ("Je mélange des pictogrammes de styles différents.", "faux", "Même style partout (répétition)."),
   ("Je note pourquoi j'ai changé une couleur.", "vrai", "Un changement se justifie.")]),
 diapos=["Diapo « Mon plan de travail »","Diapo « Ma réalisation » (captures à 2 ou 3 moments)","Diapo « Mes changements justifiés »"],
 check=["Mon plan de travail est écrit <strong>avant</strong> de commencer.","Mes images sont <strong>nettes</strong> et dans le bon format.","Mes blocs sont <strong>alignés</strong> sur une grille.","Il y a un <strong>titre</strong>, un <strong>chiffre clé</strong>, des <strong>pictogrammes</strong> de même style et une <strong>source</strong>.","J'ai exporté en <strong>PDF</strong> et en <strong>PNG</strong>, et noté au moins un changement."],
 rappels=(5, 6, 7))

D = dict(fichier="projet-d.html", lettre="D", titre="Évaluer et rendre", icone="🧪", etiquette="Étape 4 · 1 h 30 · critère D",
 intro="Tu montres ton infographie à de vrais lecteurs. Leurs réponses te disent si elle marche.",
 taches=[
  T("D.i","Mes tests",
    """<p>Montre ton infographie pendant <strong>5 secondes</strong> à 2 ou 3 lecteurs de ton public. Puis pose 3 questions : De quoi ça parle ? Que retiens-tu ? Qu'as-tu ressenti ?</p>""",
    modele=tableau(["Question","Lecteur 1","Lecteur 2","Lecteur 3"], 3)),
  T("D.ii","Ai-je réussi ?",
    """<p>Reprends ton cahier des charges <strong>ligne par ligne</strong> : oui ou non. Puis propose <strong>2 améliorations</strong> que tu ferais avec plus de temps.</p>""",
    exemple="<p>« Deux lecteurs sur trois ont retenu le chiffre clé, mais personne n'a vu la source. Je l'écrirais un peu plus gros. »</p>"),
 ],
 extra="""
  <section id="rendre-portfolio" data-menu="Rendre le portfolio" class="bloc tache" aria-labelledby="t-rendre-p">
    <p class="etiquette"><i>📦</i> 30 min · dépôt</p>
    <h2 id="t-rendre-p">Rendre le portfolio</h2>
    <p>Relis ton portfolio <strong>à voix haute</strong>. Ajoute une diapo de titre, ton infographie finale (PDF et PNG) et tes sources. Dépose-le avec un nom clair : <code>Nom_Prénom_Infographie</code>. Vérifie qu'il s'ouvre.</p>
  </section>""",
 exo_titre="Petit test, puis ta checklist.",
 exo=vf("Bonne évaluation ou pas ?", [
   ("J'ai réussi parce que mon infographie est belle.", "faux", "Il faut une preuve : les réponses des lecteurs."),
   ("2 lecteurs sur 3 ont ressenti l'émotion choisie.", "vrai", "Un chiffre, relié au cahier des charges."),
   ("J'écris le nom de mes lecteurs.", "faux", "Réponses sans noms."),
   ("Mes améliorations viennent de mes tests.", "vrai", "Elles sont justifiées.")]),
 diapos=["Diapo « Mes tests » (réponses, sans noms)","Diapo « Mon évaluation du cahier des charges »","Diapo « Mes améliorations »","Diapo de titre, « Mon infographie finale » et « Mes sources »"],
 check=["J'ai testé avec au moins <strong>2 vrais lecteurs</strong> de mon public, sans noter leurs noms.","J'ai coché mon cahier des charges <strong>ligne par ligne</strong>.","J'ai écrit <strong>2 améliorations</strong> précises.","Mon fichier s'appelle <strong>Nom_Prénom_Infographie</strong> et il est <strong>déposé</strong>.","Je peux présenter mon infographie en <strong>2 minutes</strong>."],
 rappels=(10,))

U.ecrire("projet.html", U.page_accueil(accueil))
for c in (A, B, C, D):
    U.ecrire(c["fichier"], U.page_critere(c))
