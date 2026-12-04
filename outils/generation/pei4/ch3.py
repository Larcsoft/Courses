"""Chapitre 3 · Concevoir une base de données : méthode Merise simplifiée (PEI-4), alignée sur le cours de l'enseignant
(information, formats, principes, 5 étapes, glossaire), avec l'exemple de La Ferme des animaux.
Depuis fr/pei4/jeu-base-de-donnees : python3 ../../../outils/generation/pei4/ch3.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import *

def entite(x, y, nom, attrs, cle, couleur="#204394", w=200):
    h = 34 + 22 * len(attrs)
    t = f'<g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#fff" stroke="{couleur}" stroke-width="2.5"/>'
    t += f'<rect x="{x}" y="{y}" width="{w}" height="30" rx="10" fill="{couleur}"/><rect x="{x}" y="{y+20}" width="{w}" height="10" fill="{couleur}"/>'
    t += f'<text x="{x+w/2}" y="{y+21}" text-anchor="middle" fill="#fff" font-weight="700" font-size="15">{nom}</text>'
    for i, a in enumerate(attrs):
        deco = ' text-decoration="underline" font-weight="700"' if a == cle else (' font-style="italic" fill="#0B6E99"' if a.startswith("Ref_") else '')
        t += f'<text x="{x+12}" y="{y+52+22*i}" font-size="14"{deco}>{a}</text>'
    return t + '</g>'

def asso(x, y, nom):
    return f'<g><ellipse cx="{x}" cy="{y}" rx="62" ry="26" fill="#FFF3E2" stroke="#25AAE2" stroke-width="2.5"/><text x="{x}" y="{y+5}" text-anchor="middle" font-size="14" font-weight="700">{nom}</text></g>'

def card(x, y, t):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="14" font-weight="700" fill="#0B6E99">{t}</text>'

MCD = f'''<figure class="schema"><svg viewBox="0 0 980 300" role="img" aria-label="MCD : THÈME (0,n) CONTIENT (1,1) QUESTION (1,n) CONCERNE (0,n) PERSONNAGE" font-family="Roboto, sans-serif">
<line x1="200" y1="80" x2="238" y2="80" stroke="#555" stroke-width="2"/><line x1="362" y1="80" x2="460" y2="80" stroke="#555" stroke-width="2"/>
<polyline points="555,174 555,235 578,235" fill="none" stroke="#555" stroke-width="2"/><line x1="702" y1="235" x2="770" y2="235" stroke="#555" stroke-width="2"/>
{entite(10, 40, "THÈME", ["IdThème", "NomThème"], "IdThème", "#0E87B5", 190)}
{asso(300, 80, "CONTIENT")}
{entite(460, 30, "QUESTION", ["IdQuestion", "Énoncé", "BonneRéponse", "Mauvaise1", "Mauvaise2"], "IdQuestion", w=190)}
{asso(640, 235, "CONCERNE")}
{entite(770, 160, "PERSONNAGE", ["IdPersonnage", "Nom", "Espèce", "Représente"], "IdPersonnage", "#2E8B57", 190)}
{card(219, 70, "0,n")}{card(440, 70, "1,1")}{card(578, 200, "1,n")}{card(745, 225, "0,n")}
</svg><figcaption>3<sup>e</sup> étape : le MCD du quiz. Les entités, leurs identifiants (soulignés) et leurs liens.</figcaption></figure>'''

MLD = f'''<figure class="schema"><svg viewBox="0 0 980 260" role="img" aria-label="MLD : tables Thème, Question avec Ref_IdThème, Concerner avec Ref_IdQuestion et Ref_IdPersonnage, Personnage. Des flèches relient chaque clé étrangère à la clé primaire qu'elle désigne." font-family="Roboto, sans-serif">
<defs><marker id="fl" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#0B6E99"/></marker></defs>
{entite(10, 20, "Thème", ["IdThème", "NomThème"], "IdThème", "#0E87B5", 170)}
{entite(250, 20, "Question", ["IdQuestion", "Énoncé", "BonneRéponse", "Mauvaise1", "Mauvaise2", "Ref_IdThème"], "IdQuestion", w=190)}
{entite(520, 60, "Concerner", ["Ref_IdQuestion", "Ref_IdPersonnage"], "", "#25AAE2", 190)}
{entite(780, 20, "Personnage", ["IdPersonnage", "Nom", "Espèce", "Représente"], "IdPersonnage", "#2E8B57", 190)}
<path d="M262 177 C 220 200, 200 120, 180 72" fill="none" stroke="#0B6E99" stroke-width="2" marker-end="url(#fl)"/>
<path d="M532 112 C 480 112, 470 72, 440 72" fill="none" stroke="#0B6E99" stroke-width="2" marker-end="url(#fl)"/>
<path d="M710 134 C 750 134, 750 72, 780 72" fill="none" stroke="#0B6E99" stroke-width="2" marker-end="url(#fl)"/>
</svg><figcaption>5<sup>e</sup> étape : le MLD. Chaque flèche part d'une clé étrangère (Ref_…) et montre la clé primaire qu'elle désigne.</figcaption></figure>'''

FORMATS = tableau(["Sorte d'information", "Format", "Dans Access", "Exemple dans le quiz"], [
    ["Texte court", "<code>Varchar(n)</code> (n ≤ 255)", "Texte court", "Nom du personnage, bonne réponse"],
    ["Texte long", "<code>Text</code>", "Texte long", "Résumé d'un chapitre, explication"],
    ["Nombre entier", "<code>Integer</code>", "Numérique (Entier long)", "Niveau de difficulté (1, 2, 3)"],
    ["Nombre réel", "<code>Float</code>", "Numérique (Réel double)", "Temps de réponse moyen (4,5 s)"],
    ["Date", "<code>DateTime</code>", "Date/Heure", "Date de publication du roman (1945)"],
    ["Oui / Non", "<code>Boolean</code> (1/0)", "Oui/Non", "Question vérifiée ?"],
    ["Image, son, vidéo", "<code>Blob</code> (binaire)", "Pièce jointe", "Image du personnage"],
    ["Identifiant", "Numérique auto", "NuméroAuto", "IdPersonnage (1, 2, 3…)"],
])

LISTE = tableau(["Information", "Pourquoi c'est important ?"], [
    ["Énoncé de la question", "c'est ce que le joueur lit"],
    ["Bonne réponse", "vérifier la réponse du joueur"],
    ["Deux mauvaises réponses", "proposer un choix (QCM)"],
    ["Thème (propagande, histoire, société)", "tirer des questions par thème, équilibrer le quiz"],
    ["Nom du personnage", "relier la question au roman"],
    ["Espèce du personnage", "afficher l'animal, le pion 3D"],
    ["Ce que représente le personnage", "afficher l'explication après la réponse"],
])

ATTR_P = tableau(["Attribut", "Format"], [["<u><strong>IdPersonnage</strong></u>", "Numérique auto (clé primaire)"], ["Nom", "Varchar(40)"], ["Espèce", "Varchar(20)"], ["Représente", "Varchar(80)"]])
ATTR_Q = tableau(["Attribut", "Format"], [["<u><strong>IdQuestion</strong></u>", "Numérique auto (clé primaire)"], ["Énoncé", "Varchar(150)"], ["BonneRéponse", "Varchar(60)"], ["Mauvaise1, Mauvaise2", "Varchar(60)"], ["Ref_IdThème", "Numérique (clé étrangère)"]])
EX_P = tableau(["IdPersonnage", "Nom", "Espèce", "Représente"], [["1", "Napoléon", "cochon", "Staline"], ["2", "Boule de Neige", "cochon", "Trotski"], ["3", "Brille-Babil", "cochon", "la propagande du régime"]])
EX_Q = tableau(["IdQuestion", "Énoncé", "BonneRéponse", "Ref_IdThème"], [["1", "Qui modifie la nuit les règles du mur ?", "Brille-Babil", "1"], ["2", "Qui est accusé de tous les malheurs ?", "Boule de Neige", "1"]])
EX_T = tableau(["IdThème", "NomThème"], [["1", "propagande"], ["2", "histoire"], ["3", "société"]])

contenu = f'''
{section("commencer", "Pour commencer", "Pour commencer", "💬", "On dessine avant de construire", f"""
    <p class="lead">Un architecte ne pose pas de briques avant d'avoir dessiné un plan. Pour une base de données, c'est pareil : la méthode <strong>Merise</strong>, créée en France dans les années 1970, sert à dessiner le plan d'une base avant de la construire. Nous en utilisons une version simplifiée, en 5 étapes.</p>
    <p class="consigne large">Au chapitre 2, tu as vu qu'un grand tableau unique crée des doublons et des erreurs. Merise donne une <strong>méthode</strong> pour les éviter à coup sûr.</p>""")}
{section("essentiel", "L'essentiel", "L'essentiel", "💡", "Merise simplifiée en 5 étapes", mode_emploi([
    ("1. Liste des informations", "Toutes les informations à garder, et pourquoi chacune est utile."),
    ("2. Les entités", "On regroupe les informations par « chose » décrite : QUESTION, PERSONNAGE, THÈME."),
    ("3. Le MCD", "Le modèle conceptuel : les entités et leurs liens, dessinés."),
    ("4. Les attributs avec leur format", "Pour chaque entité, ses attributs et leur format (Varchar, Integer…)."),
    ("5. Le MLD", "Le modèle logique : les tables, avec leurs clés primaires et étrangères."),
  ]))}

{section("information", "A. L'information", "", "", "A · Qu'est-ce qu'une information ?", """
    <p>Le dictionnaire Larousse dit : « Indication, renseignement, précision que l'on donne ou que l'on obtient sur quelqu'un ou quelque chose. » Une information contient :</p>
    <ul class="prose">
      <li>un <strong>qualifié</strong> : la personne, l'objet ou l'événement dont on parle ;</li>
      <li>un ou plusieurs <strong>qualifiants</strong> : les détails qu'on donne sur ce qualifié.</li>
    </ul>
    <div class="consigne large"><p><strong>Exemple :</strong> « Malabar est un cheval qui représente les travailleurs. » Qualifié : <strong>Malabar</strong>. Qualifiants : <strong>cheval</strong>, <strong>représente les travailleurs</strong>.</p></div>
    <p>En informatique, le <strong>qualifié</strong> devient une <strong>entité</strong> et les <strong>qualifiants</strong> deviennent des <strong>attributs</strong>.</p>
    <p class="prose">📁 <strong>Analogie :</strong> un classeur. Chaque onglet est une entité (Personnage, Question…). Dans chaque onglet, tu notes les attributs (Nom, Espèce…).</p>""", niveau=2)}
{section("formats", "Les formats", "", "", "A · Les formats des informations numériques", FORMATS + """
    <p class="prose">❓ <strong>À toi de réfléchir :</strong> pourquoi ne peut-on pas ranger une photo dans un attribut <code>Varchar</code> ?</p>""", niveau=2)}

{section("bdd", "B. Base de données", "", "", "B · Qu'est-ce qu'une base de données ?", """
    <p>Une <strong>base de données</strong> permet de <strong>stocker</strong> des informations, de les <strong>chercher</strong> rapidement, et de les <strong>modifier</strong> ou les <strong>supprimer</strong>. Elle concerne un domaine précis : ici, les connaissances sur <em>La Ferme des animaux</em>. Le logiciel qui la gère s'appelle un <strong>SGBDR</strong> (Access, MySQL, SQLite…).</p>""", niveau=2)}
{section("principes", "Les deux principes", "", "", "B · Les deux principes de conception", mode_emploi([
    ("Principe d'identification", "« Toute information doit avoir un identifiant unique. » C'est la clé primaire, comme ton numéro d'élève : deux personnages ne peuvent pas avoir le même IdPersonnage."),
    ("Principe d'unicité", "« L'information ne doit pas être répétée. » On n'écrit pas « Brille-Babil, cochon, propagande » dans chaque question : on l'écrit une fois dans la table Personnage."),
  ]) + """
    <div class="cartes">
      <div class="carte"><h3>🔑 Clé primaire</h3><p>Un numéro unique pour chaque ligne. Exemple : chaque personnage a un IdPersonnage différent.</p></div>
      <div class="carte"><h3>🔗 Clé étrangère</h3><p>Un lien vers une autre table. On la nomme <strong>Ref_</strong> + la clé qu'elle désigne : <code>Ref_IdThème = 1</code> veut dire « propagande » (voir la table Thème).</p></div>
    </div>
    <p class="prose">⚠️ Si tu as une table Thème, n'écris jamais « propagande » directement dans la table Question : tu violerais le principe d'unicité.</p>""", niveau=2)}

{section("etape1", "1re étape · Liste", "", "", "1<sup>re</sup> étape · La liste exhaustive des informations", """
    <p>Quelles informations veux-tu garder pour ton quiz ? Et lesquelles serviront à chercher une question ?</p>
""" + LISTE, niveau=2)}
{section("etape2", "2e étape · Entités", "", "", "2<sup>e</sup> étape · Identifier les entités", """
    <p>On cherche les <strong>qualifiés</strong> de la liste. Entité principale : <strong>QUESTION</strong>. Entités secondaires : <strong>PERSONNAGE</strong> et <strong>THÈME</strong>.</p>
    <ul class="prose"><li><strong>Thème</strong> : IdThème (clé primaire), NomThème</li><li><strong>Personnage</strong> : IdPersonnage (clé primaire), Nom, Espèce, Représente</li></ul>""", niveau=2)}
{section("etape3", "3e étape · MCD", "", "", "3<sup>e</sup> étape · Le modèle conceptuel des données (MCD)", """
    <p>On représente les entités et leurs liens : une <strong>QUESTION</strong> appartient à un <strong>THÈME</strong> ; une <strong>QUESTION</strong> concerne un ou plusieurs <strong>PERSONNAGES</strong>.</p>
""" + MCD + """
    <p class="prose">Les petits nombres sont les <strong>cardinalités</strong> : combien de fois, au minimum et au maximum, une entité participe au lien. « Une question appartient à <strong>1 et 1 seul</strong> thème (1,1) » ; « un thème contient <strong>0 à n</strong> questions (0,n) ».</p>""", niveau=2)}
{section("etape4", "4e étape · Attributs", "", "", "4<sup>e</sup> étape · Les attributs avec leur format", f"""
    <div class="duo"><div><h4>Table Personnage</h4>{ATTR_P}</div><div><h4>Table Question</h4>{ATTR_Q}</div></div>
    <p><strong>Exemple concret :</strong></p>
    <div class="duo"><div><h4>Question</h4>{EX_Q}</div><div><h4>Thème</h4>{EX_T}<h4 style="margin-top:12px">Personnage</h4>{EX_P}</div></div>
    <p class="prose">Dans la question 1, <code>Ref_IdThème = 1</code> renvoie à la ligne 1 de la table Thème : « propagande ». Le mot n'est écrit qu'<strong>une fois</strong>.</p>""", niveau=2)}
{section("etape5", "5e étape · MLD", "", "", "5<sup>e</sup> étape · Le modèle logique des données (MLD)", MLD + tableau(["Lien dans le MCD", "Règle", "Dans le MLD"], [
    ["un côté <strong>1,1</strong> (QUESTION — THÈME)", "la clé de l'autre entité devient une clé étrangère dans la table du côté 1,1", "Question(…, Ref_IdThème)"],
    ["<strong>n</strong> des deux côtés (QUESTION — PERSONNAGE)", "le lien devient une <strong>table de liaison</strong> avec les deux clés étrangères", "Concerner(Ref_IdQuestion, Ref_IdPersonnage)"],
  ]) + '<p class="prose">✅ La question « Qui chasse Boule de Neige ? » concerne Napoléon <em>et</em> Boule de Neige : elle a deux lignes dans Concerner, (9, 1) et (9, 2).</p>', niveau=2)}

{cahier("Merise simplifiée", [
    "Une information = un <strong>qualifié</strong> (→ entité) + des <strong>qualifiants</strong> (→ attributs).",
    "Formats : <strong>Varchar, Text, Integer, Float, DateTime, Boolean, Blob</strong>.",
    "Principe d'<strong>identification</strong> : un identifiant unique (clé primaire). Principe d'<strong>unicité</strong> : aucune information répétée.",
    "Clé étrangère = <strong>Ref_</strong> + la clé désignée (Ref_IdThème).",
    "5 étapes : <strong>liste des informations → entités → MCD → attributs avec format → MLD</strong>.",
  ])}
{exercices(
    associer("Qualifié ou qualifiant ? « Moïse est un corbeau qui promet un paradis. »", ["Qualifié", "Qualifiant"], [
        ("Moïse", "Qualifié"), ("corbeau", "Qualifiant"), ("promet un paradis", "Qualifiant")], "Le qualifié devient l'entité ; les qualifiants deviennent ses attributs."),
    associer("Quel format ?", ["Varchar", "Integer", "Boolean", "Blob"], [
        ("Le nom d'un personnage", "Varchar"), ("Le niveau de difficulté (1 à 3)", "Integer"),
        ("Question vérifiée : oui ou non", "Boolean"), ("L'image d'un personnage", "Blob")]),
    qcm("« Propagande » est écrit dans 30 questions. Quel principe est violé ?", ["Le principe d'identification", "Le principe d'unicité", "Aucun"], 1, "L'information est répétée : il faut une table Thème et une clé étrangère Ref_IdThème."),
    ordre("Remets les 5 étapes dans l'ordre.", ["Liste exhaustive des informations", "Identifier les entités", "Dessiner le MCD", "Donner les attributs avec leur format", "Écrire le MLD"]),
  )}
{ex_cahier("Le plan de MA base", [
    "Fais la <strong>liste exhaustive</strong> des informations de ton quiz (au moins 10), avec « pourquoi c'est important ».",
    "Repère les qualifiés : écris tes <strong>entités</strong> (3 ou 4) avec leur identifiant.",
    "Dessine ton <strong>MCD</strong> avec les liens et leurs cardinalités.",
    "Pour chaque entité, écris les <strong>attributs avec leur format</strong>, puis ton <strong>MLD</strong> avec les clés étrangères Ref_… Ce plan va dans ton portfolio (critère C) et sera construit dans Access au chapitre 4.",
  ])}
{section("glossaire", "Glossaire", "Glossaire", "📖", "Glossaire", tableau(["Mot", "Définition"], [
    ["Entité", "une « chose » à décrire (Personnage, Question)"],
    ["Attribut", "une caractéristique d'une entité (Nom, Espèce)"],
    ["Format", "le type d'une information (Varchar, Integer, Boolean…)"],
    ["Clé primaire", "identifiant unique d'une ligne (IdPersonnage)"],
    ["Clé étrangère", "lien vers une autre table (Ref_IdThème → IdThème)"],
    ["Cardinalité", "combien de fois, au minimum et au maximum, une entité participe à un lien (0,n ; 1,1)"],
    ["Table", "la représentation d'une entité avec tous ses attributs"],
    ["MCD / MLD", "modèle conceptuel (entités et liens) / modèle logique (tables et clés)"],
    ["SGBDR", "logiciel de base de données relationnelle (Access, MySQL, SQLite)"],
  ]))}
{bilan([
    "distinguer qualifié et qualifiants, entité et attributs ;",
    "choisir le format de chaque attribut ;",
    "appliquer les principes d'identification et d'unicité ;",
    "suivre les 5 étapes de Merise simplifiée jusqu'au MLD."
  ], "une information à un seul endroit, un identifiant unique pour chaque ligne, et des Ref_ pour relier les tables.")}
'''
chapitre(3, "03-merise.html", "Merise simplifiée", "Concevoir une base : <span>Merise simplifiée</span>", "environ 2 h", contenu,
         style=".schema{margin:0;max-width:980px}.schema svg{width:100%;height:auto;background:#fff;border-radius:12px;box-shadow:var(--ombre)}.schema figcaption{font-size:.9rem;color:var(--muted);margin-top:6px}.duo h4{margin:0 0 6px}")
