"""Chapitre 10 · Une base en ligne pour plusieurs appareils (Supabase, Thunkable, Python).  Depuis fr/pei4/jeu-base-de-donnees : python3 ../../../outils/generation/pei4/ch10.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import *

SCHEMA = '''<figure class="reseau"><svg viewBox="0 0 900 260" role="img" aria-label="Access sert à concevoir. La base est copiée dans Supabase, en ligne. Le téléphone (Thunkable) et l'ordinateur (Python) lisent et écrivent dans Supabase." font-family="Roboto, sans-serif">
<rect x="20" y="90" width="170" height="80" rx="12" fill="#fff" stroke="#A4373A" stroke-width="2.5"/><text x="105" y="125" text-anchor="middle" font-weight="700">Access</text><text x="105" y="148" text-anchor="middle" font-size="13">je conçois et je teste</text>
<path d="M190 130 H320" stroke="#555" stroke-width="2.5" marker-end="url(#f)"/><text x="255" y="120" text-anchor="middle" font-size="13">export CSV</text>
<rect x="320" y="70" width="230" height="120" rx="60" fill="#E5F4EA" stroke="#1E7F46" stroke-width="2.5"/><text x="435" y="120" text-anchor="middle" font-weight="700">Supabase</text><text x="435" y="143" text-anchor="middle" font-size="13">la base en ligne</text><text x="435" y="162" text-anchor="middle" font-size="13">(langage SQL)</text>
<path d="M550 105 L690 55" stroke="#555" stroke-width="2.5" marker-end="url(#f)" marker-start="url(#f)"/><path d="M550 155 L690 205" stroke="#555" stroke-width="2.5" marker-end="url(#f)" marker-start="url(#f)"/>
<rect x="690" y="20" width="190" height="70" rx="12" fill="#fff" stroke="#204394" stroke-width="2.5"/><text x="785" y="50" text-anchor="middle" font-weight="700">📱 Téléphone</text><text x="785" y="72" text-anchor="middle" font-size="13">Thunkable</text>
<rect x="690" y="170" width="190" height="70" rx="12" fill="#fff" stroke="#204394" stroke-width="2.5"/><text x="785" y="200" text-anchor="middle" font-weight="700">🖥️ Ordinateur</text><text x="785" y="222" text-anchor="middle" font-size="13">Python (ou Pyto)</text>
<defs><marker id="f" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#555"/></marker></defs>
</svg><figcaption>Access sert à concevoir ; Supabase sert la base en ligne à tous les appareils.</figcaption></figure>'''

PY = '''import requests

URL = "https://VOTRE-PROJET.supabase.co/rest/v1/"    # donnée par le professeur
CLE = "CLE-PUBLIQUE-DE-LA-CLASSE"                     # donnée par le professeur
ENTETES = {"apikey": CLE, "Authorization": "Bearer " + CLE}

# Lire les questions de mon groupe
reponse = requests.get(URL + "questions?select=*&groupe=eq.G3", headers=ENTETES)
questions = reponse.json()        # une liste de dictionnaires
print(len(questions), "questions reçues")
print(questions[0]["enonce"])

# Enregistrer un score (pseudo seulement)
requests.post(URL + "scores", headers=ENTETES, json={"pseudo": "Malabar42", "score": 7, "groupe": "G3"})'''

contenu = f'''
{section("commencer", "Pour commencer", "Pour commencer", "💬", "Ta base Access ne sort pas de l'ordinateur", f"""
    <p class="lead">Ta base Access vit dans un fichier, sur un ordinateur. Un téléphone ne peut pas l'ouvrir. Pour qu'un jeu sur téléphone utilise tes questions, ou pour que <strong>plusieurs appareils jouent ensemble</strong>, il faut une base <strong>en ligne</strong>.</p>
    {SCHEMA}""")}
{section("essentiel", "L'essentiel", "L'essentiel", "💡", "Une base en ligne, comment ça marche ?", mode_emploi([
    ("Un serveur garde la base", "Supabase héberge une base de données en ligne, avec les mêmes tables que ton plan Merise."),
    ("On lui parle par une adresse", "Chaque table a une adresse web : …/rest/v1/questions. C'est une API."),
    ("Lire = GET, écrire = POST", "GET demande des lignes ; POST en ajoute une (un score, une réponse)."),
    ("Une clé ouvre la porte", "La clé publique de la classe autorise seulement ce que le professeur a permis."),
  ]))}
{section("copier", "1 · Copier la base", "", "", "1 · Passer d'Access à Supabase", mode_emploi([
    ("Renommer les champs", "Dans Access, sans accents ni espaces : enonce, bonne_reponse, mauvaise1, mauvaise2, theme, groupe."),
    ("Exporter", "Clic droit sur la table &gt; Exporter &gt; Fichier texte, séparateur virgule, avec les noms des champs, en UTF-8."),
    ("Importer", "Dans Supabase, ton professeur (ou toi, s'il t'a donné l'accès) importe le fichier CSV dans la table <code>questions</code>."),
    ("Vérifier", "Les accents sont-ils corrects ? Le nombre de lignes est-il le même ?"),
  ]), niveau=2)}
{section("thunkable", "2 · Dans Thunkable", "", "", "2 · Lire les questions dans Thunkable", tableau(["Étape", "Dans Thunkable"], [
    ["Ajouter le composant", "Composant <strong>Web API</strong> (non visible), nommé <code>BaseQuiz</code>."],
    ["Régler l'adresse", "URL : <code>https://VOTRE-PROJET.supabase.co/rest/v1/questions?select=*&amp;groupe=eq.G3</code>"],
    ["Régler les en-têtes", "Headers : un objet avec <code>apikey</code> et <code>Authorization</code> = <code>Bearer</code> + la clé."],
    ["Appeler", "« call BaseQuiz's Get » au démarrage de l'écran ; la réponse est une liste."],
    ["Lire une question", "« get property enonce of object » sur l'élément n° (numéro de la question) de la liste."],
    ["Envoyer un score", "« call BaseQuiz's Post » avec l'adresse …/scores et un objet pseudo, score, groupe."],
  ]) + '<p class="prose">🛟 <strong>Pas de réseau ?</strong> Garde une copie de 5 questions dans une <em>Local Table</em> de Thunkable et utilise-la si l\'appel échoue.</p><p class="prose">📵 <strong>Pas de téléphone ?</strong> L\'aperçu web de Thunkable fonctionne sur l\'ordinateur.</p>', niveau=2)}
{section("python", "3 · En Python", "", "", "3 · Lire et écrire en Python (ordinateur ou Pyto)", pre(PY) + '<p class="prose">Remplace la liste écrite à la main du chapitre 9 par <code>questions</code> : ton jeu Python utilise maintenant la même base que le téléphone.</p>', niveau=2)}
{section("multi", "4 · Plusieurs appareils", "", "", "4 · Défi : un jeu sur plusieurs appareils", f"""
    <p>Principe du <strong>quiz buzzer</strong> : l'ordinateur (l'<strong>écran maître</strong>) affiche la question en grand ; chaque joueur répond sur son téléphone (la <strong>manette</strong>). Les deux ne se parlent pas directement : ils passent par la base.</p>
    {tableau(["Qui", "Fait quoi", "Table utilisée"], [
        ["🖥️ Écran maître (Python)", "écrit le numéro de la question en cours, puis lit les réponses chaque seconde et affiche le classement", "<code>partie</code>, <code>buzz</code>"],
        ["📱 Manette (Thunkable)", "lit la question en cours chaque seconde (composant Timer) et envoie la réponse du joueur", "<code>partie</code>, <code>buzz</code>"],
    ])}
    <p class="prose">📥 Le programme de départ de l'écran maître : <a href="fichiers/ecran_maitre.py" download>ecran_maitre.py</a>. Ton professeur te donne l'adresse et la clé de la classe.</p>""", niveau=2)}
{section("securite", "5 · Sécurité", "", "", "5 · Sécurité et données personnelles", mode_emploi([
    ("Des pseudos, jamais de vrais noms", "Ni nom, ni photo, ni âge, ni classe dans la base."),
    ("La clé publique n'est pas un mot de passe", "Elle est visible dans l'application : la base n'autorise donc que lire les questions et ajouter un score ou une réponse."),
    ("Rien de secret", "Ne mets dans la base que ce que tout le monde peut voir."),
  ]), niveau=2)}
{cahier("La base en ligne", [
    "Une base <strong>en ligne</strong> est hébergée sur un serveur ; plusieurs appareils l'utilisent en même temps.",
    "On lui parle par une <strong>API</strong> : une adresse par table, <strong>GET</strong> pour lire, <strong>POST</strong> pour ajouter.",
    "Access sert à <strong>concevoir</strong> ; Supabase sert la base au téléphone et à l'ordinateur.",
    "<strong>Pseudos seulement</strong>, aucune donnée personnelle ; la clé publique n'ouvre que ce qui est permis.",
  ])}
{exercices(
    associer("GET ou POST ?", ["GET", "POST"], [
        ("Récupérer les questions du groupe G3", "GET"), ("Enregistrer le score d'une partie", "POST"),
        ("Afficher le classement", "GET"), ("Envoyer la réponse d'un joueur", "POST")]),
    qcm("Pourquoi le téléphone ne peut-il pas lire directement la base Access ?", ["Access est trop lent", "Le fichier Access est sur un ordinateur, pas en ligne", "Thunkable n'aime pas les bases de données"], 1, "Il faut une base hébergée en ligne, accessible par une adresse."),
    vraifaux("Vrai ou faux ?", [
        ("Je peux enregistrer le vrai prénom des joueurs dans le classement.", False, "Pseudos seulement : la base est en ligne."),
        ("L'écran maître et les manettes passent par la même base.", True, "C'est la base qui les relie."),
        ("Si le réseau tombe, une copie locale de quelques questions permet de jouer quand même.", True, "C'est le plan de secours."),
    ]),
  )}
{ex_cahier("Ma base en ligne", [
    "Prépare l'export de ta table Question (noms de champs sans accents) et vérifie l'import avec ton professeur.",
    "Fais afficher <strong>une question</strong> de la base en ligne dans ton jeu (Thunkable ou Python). Capture d'écran dans ton portfolio.",
    "Enregistre <strong>un score</strong> avec un pseudo et vérifie qu'il apparaît dans la base.",
    "Note dans ton journal ce qui n'a pas marché du premier coup et comment tu l'as réglé (critère C iii).",
  ])}
{plus_loin(
    ("Le SQL derrière l'adresse", "<p><code>questions?select=*&amp;groupe=eq.G3</code> veut dire, en SQL : <code>SELECT * FROM questions WHERE groupe = 'G3';</code>. C'est le même langage qu'au chapitre 4.</p>"),
    ("Le temps réel", "<p>Lire la base chaque seconde marche pour une classe. Les grands jeux en ligne utilisent un « canal temps réel » qui prévient les appareils dès qu'une ligne change.</p>"),
  )}
{bilan([
    "expliquer pourquoi un jeu sur plusieurs appareils a besoin d'une base en ligne ;",
    "lire des questions (GET) et enregistrer un score (POST) ;",
    "protéger les joueurs avec des pseudos et une clé limitée."
  ], "la base en ligne est le point de rendez-vous de tous les appareils.")}
'''
chapitre(10, "10-base-en-ligne.html", "Une base en ligne", "Une base en ligne pour <span>plusieurs appareils</span>", "environ 2 h", contenu,
         style=".reseau{margin:0;max-width:920px}.reseau svg{width:100%;height:auto;background:#fff;border-radius:12px;box-shadow:var(--ombre)}.reseau figcaption{font-size:.9rem;color:var(--muted);margin-top:6px}")
