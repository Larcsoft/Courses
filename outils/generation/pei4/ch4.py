"""Chapitre 4 · Construire la base dans Access (tables, relations, requêtes, quiz, cartes).  Depuis fr/pei4/jeu-base-de-donnees : python3 ../../../outils/generation/pei4/ch4.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import *

def etapes(liste):
    return '<ol class="etapes-access">' + "".join(f"<li><b>{t}</b><span>{d}</span></li>" for t, d in liste) + "</ol>"

contenu = f'''
{section("commencer", "Pour commencer", "Pour commencer", "💬", "Du plan à la vraie base", f"""
    <p class="lead">Au chapitre 3, tu as dessiné le plan de ta base. Aujourd'hui, tu la <strong>construis</strong> dans Microsoft Access, puis tu t'en sers deux fois : pour un <strong>quiz à l'écran</strong> et pour imprimer des <strong>cartes questions</strong> (utiles pour un jeu de plateau).</p>
    <p class="prose">📥 Ton professeur te donne une <strong>base modèle</strong> qui contient déjà les tables Thème et Personnage. Tu ajoutes Question et Concerner, les relations, la requête et le quiz.</p>""")}
{section("essentiel", "L'essentiel", "L'essentiel", "💡", "Les 4 objets d'Access", mode_emploi([
    ("Les tables", "Elles gardent les données. Une table = une entité de ton plan."),
    ("Les relations", "Elles relient les tables par les clés et empêchent les erreurs (intégrité référentielle)."),
    ("Les requêtes", "Elles posent une question à la base : « toutes les questions du thème propagande »."),
    ("Formulaires et états", "Le formulaire sert à jouer ou saisir à l'écran ; l'état sert à imprimer."),
  ]))}
{section("tables", "1 · Les tables", "", "", "1 · Créer les tables", etapes([
    ("Créer &gt; Création de table", "Écris le nom de chaque champ de ton plan et choisis son type : les formats de ta 4<sup>e</sup> étape Merise : <strong>NuméroAuto</strong> pour les clés primaires, <strong>Texte court</strong> (Varchar), <strong>Texte long</strong> (Text), <strong>Numérique</strong> (Integer), <strong>Oui/Non</strong> (Boolean)."),
    ("Clé primaire", "Sélectionne le champ IdQuestion et clique sur <strong>Clé primaire</strong> (la petite clé)."),
    ("Clé étrangère", "Ref_IdThème dans Question est de type <strong>Numérique (Entier long)</strong>, comme le NuméroAuto IdThème qu'il désigne."),
    ("Table de liaison", "Concerner a deux champs, Ref_IdQuestion et Ref_IdPersonnage ; sélectionne les deux puis clique sur Clé primaire."),
    ("Enregistrer", "Nomme les tables comme dans ton plan : Question, Concerner."),
]), niveau=2)}
{section("relations", "2 · Les relations", "", "", "2 · Relier les tables", etapes([
    ("Outils de base de données &gt; Relations", "Ajoute les 4 tables."),
    ("Glisser une clé sur l'autre", "Fais glisser IdThème de Thème vers Ref_IdThème de Question."),
    ("Intégrité référentielle", "Coche <strong>Appliquer l'intégrité référentielle</strong> : Access refusera une question avec un thème qui n'existe pas."),
    ("Vérifier", "Les liens affichent « 1 » et « ∞ » : c'est la traduction des cardinalités de ton MCD."),
]), niveau=2)}
{section("saisie", "3 · Saisir et importer", "", "", "3 · Remplir la base", """
    <p>Tu peux saisir dans la feuille de données (double-clic sur la table), ou <strong>importer</strong> ta feuille Excel du chapitre 2 : <em>Données externes &gt; Nouvelle source de données &gt; À partir d'un fichier &gt; Excel</em>, puis « Ajouter une copie des enregistrements à la table ».</p>
    <p class="prose">✅ Vérifie chaque question : la bonne réponse est-elle juste et sourcée ? Les deux mauvaises réponses sont-elles crédibles ? Une question écrite avec l'aide d'une IA doit être <strong>vérifiée</strong> dans le roman ou une source sérieuse (chapitre 1).</p>""", niveau=2)}
{section("requete", "4 · Une requête", "", "", "4 · Poser une question à la base : la requête", f"""
    <p><em>Créer &gt; Création de requête</em>, ajoute Question et Thème, double-clique sur les champs à afficher, puis écris un <strong>critère</strong> sous NomThème : <code>"propagande"</code>. Clique sur <strong>Exécuter</strong>.</p>
    <p>En <em>Mode SQL</em>, Access montre la même requête écrite dans le langage des bases de données :</p>
    {pre('''SELECT Question.Énoncé, Question.BonneRéponse
FROM Thème INNER JOIN Question ON Thème.IdThème = Question.Ref_IdThème
WHERE Thème.NomThème = "propagande";''')}
    <p class="prose">💡 Ce langage, le <strong>SQL</strong>, est le même partout : Access, SQLite, ou la base en ligne du chapitre 10.</p>""", niveau=2)}
{section("quiz", "5 · Le quiz Access", "", "", "5 · Un quiz dans Access", etapes([
    ("Créer &gt; Formulaire", "Sélectionne ta requête puis crée un formulaire : il affiche une question à la fois."),
    ("Une zone de réponse", "En mode Création, ajoute une <strong>zone de texte</strong> nommée <code>txtReponse</code> et un <strong>bouton</strong> « Vérifier »."),
    ("La macro du bouton", "Propriétés du bouton &gt; Sur clic &gt; Générateur de macro. Ajoute un bloc <strong>Si</strong> : <code>[txtReponse]=[BonneRéponse]</code> → <strong>ZoneMessage</strong> « Bravo ! » ; Sinon → ZoneMessage « Raté ». Puis <strong>AtteindreEnregistrement</strong> Suivant."),
    ("Tester", "Passe en mode Formulaire et joue. Note ce qui ne marche pas : majuscules, espaces, accents…"),
]), niveau=2)}
{section("cartes", "6 · Les cartes", "", "", "6 · Imprimer des cartes questions (jeu de plateau)", """
    <p><em>Créer &gt; Étiquettes</em> : choisis un format (par exemple 2 × 4 par page), place l'énoncé en haut et le thème en bas. Pour le verso, crée un deuxième état avec la bonne réponse. Tu obtiens un jeu de cartes <strong>imprimé à partir de ta base</strong> : si tu corriges une question, tu réimprimes.</p>""", niveau=2)}
{cahier("Access", [
    "<strong>Table</strong> = garde les données ; <strong>relation</strong> = relie par les clés ; <strong>requête</strong> = pose une question ; <strong>formulaire</strong> = écran ; <strong>état</strong> = impression.",
    "Une clé étrangère (Ref_…) est <strong>Numérique</strong> quand la clé primaire qu'elle désigne est un NuméroAuto.",
    "<strong>L'intégrité référentielle</strong> empêche de relier à quelque chose qui n'existe pas.",
    "Le <strong>SQL</strong> (SELECT … FROM … WHERE …) est le langage commun des bases de données.",
  ])}
{exercices(
    associer("Quel objet Access utiliser ?", ["Table", "Requête", "Formulaire", "État"], [
        ("Garder la liste des personnages", "Table"), ("Afficher les questions du thème « histoire »", "Requête"),
        ("Jouer au quiz à l'écran", "Formulaire"), ("Imprimer les cartes", "État")]),
    qcm("Access refuse d'enregistrer une question avec Ref_IdThème = 9. Pourquoi ?", ["La table est pleine", "Le thème 9 n'existe pas et l'intégrité référentielle est appliquée", "Les clés doivent être écrites en majuscules"], 1, "C'est exactement le rôle de l'intégrité référentielle."),
    vraifaux("Vrai ou faux ?", [
        ("Dans Concerner, la clé primaire est faite de deux champs.", True, "Le couple (Ref_IdQuestion, Ref_IdPersonnage) est unique."),
        ("Le SQL ne marche que dans Access.", False, "C'est le langage commun des bases de données (SQLite, PostgreSQL…)."),
        ("Une question trouvée avec une IA peut aller directement dans la base.", False, "On vérifie toujours dans le roman ou une source sérieuse."),
    ]),
    ordre("Remets la construction dans l'ordre.", ["Créer les tables et les clés primaires", "Relier les tables", "Saisir ou importer les données", "Créer la requête puis le formulaire"]),
  )}
{ex_cahier("Ma base Access", [
    "Construis les tables de ton plan (chapitre 3) et fais une <strong>capture des relations</strong>.",
    "Saisis au moins <strong>12 questions</strong> vérifiées (3 thèmes, au moins 4 personnages).",
    "Crée une requête avec un critère et colle son <strong>SQL</strong> dans ton portfolio.",
    "Crée le quiz ou les cartes, teste-le avec un camarade et note <strong>deux problèmes</strong> rencontrés et comment tu les as réglés (critère C).",
  ])}
{plus_loin(
    ("Un ordre au hasard", "<p>Dans la requête, ajoute un champ calculé <code>Hasard: Rnd([IdQuestion])</code> et trie dessus. Le hasard d'Access a ses limites : au chapitre 9, tu programmeras un vrai tirage au sort.</p>"),
    ("Accepter les majuscules et les espaces", "<p>Remplace la condition par <code>Trim(LCase([txtReponse]))=Trim(LCase([BonneRéponse]))</code> : on compare en minuscules, sans espaces au début ni à la fin.</p>"),
  )}
{bilan([
    "créer des tables avec des clés primaires et étrangères ;",
    "relier les tables avec l'intégrité référentielle ;",
    "écrire une requête et lire son SQL ;",
    "faire un quiz ou des cartes à partir de ma base."
  ], "une base bien construite sert à plusieurs produits : un quiz à l'écran, des cartes imprimées, et bientôt un jeu sur téléphone.")}
'''
chapitre(4, "04-access.html", "Access", "Construire la base dans <span>Access</span>", "environ 2 h", contenu,
         style=""".etapes-access{list-style:none;margin:0;padding:0;display:grid;gap:10px;counter-reset:a;max-width:var(--prose)}
.etapes-access li{counter-increment:a;display:grid;grid-template-columns:2.2rem 1fr;gap:4px 12px;background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:12px 14px}
.etapes-access li::before{content:counter(a);grid-row:span 2;width:2rem;height:2rem;border-radius:50%;display:grid;place-items:center;background:var(--pcb);color:#fff;font-weight:700}
.etapes-access b{font-family:var(--f-mono);font-size:.9rem}""")
