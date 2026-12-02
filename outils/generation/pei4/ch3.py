"""Chapitre 3 · Concevoir une base de données avec Merise (simplifiée).  Depuis fr/pei4/jeu-base-de-donnees : python3 ../../../outils/generation/pei4/ch3.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import *

def entite(x, y, nom, props, cle, couleur="#204394"):
    h = 34 + 22 * len(props)
    t = f'<g><rect x="{x}" y="{y}" width="190" height="{h}" rx="10" fill="#fff" stroke="{couleur}" stroke-width="2.5"/>'
    t += f'<rect x="{x}" y="{y}" width="190" height="30" rx="10" fill="{couleur}"/><rect x="{x}" y="{y+20}" width="190" height="10" fill="{couleur}"/>'
    t += f'<text x="{x+95}" y="{y+21}" text-anchor="middle" fill="#fff" font-weight="700" font-size="15">{nom}</text>'
    for i, p in enumerate(props):
        deco = ' text-decoration="underline" font-weight="700"' if p == cle else ''
        t += f'<text x="{x+12}" y="{y+52+22*i}" font-size="14"{deco}>{p}</text>'
    return t + '</g>'

def asso(x, y, nom):
    return f'<g><ellipse cx="{x}" cy="{y}" rx="62" ry="26" fill="#FFF3E2" stroke="#E07B12" stroke-width="2.5"/><text x="{x}" y="{y+5}" text-anchor="middle" font-size="14" font-weight="700">{nom}</text></g>'

def card(x, y, t):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="14" font-weight="700" fill="#A35405">{t}</text>'

MCD = f'''<figure class="schema-mcd"><svg viewBox="0 0 980 300" role="img" aria-label="Modèle conceptuel : THÈME (0,n) CONTIENT (1,1) QUESTION (1,n) CONCERNE (0,n) PERSONNAGE" font-family="Roboto, sans-serif">
<line x1="200" y1="80" x2="238" y2="80" stroke="#555" stroke-width="2"/>
<line x1="362" y1="80" x2="460" y2="80" stroke="#555" stroke-width="2"/>
<polyline points="555,174 555,235 578,235" fill="none" stroke="#555" stroke-width="2"/>
<line x1="702" y1="235" x2="770" y2="235" stroke="#555" stroke-width="2"/>
{entite(10, 40, "THÈME", ["IDThème", "Libellé"], "IDThème", "#0E87B5")}
{asso(300, 80, "CONTIENT")}
{entite(460, 30, "QUESTION", ["IDQuestion", "Énoncé", "BonneRéponse", "Mauvaise1", "Mauvaise2"], "IDQuestion")}
{asso(640, 235, "CONCERNE")}
{entite(770, 160, "PERSONNAGE", ["IDPersonnage", "Nom", "Espèce", "Représente"], "IDPersonnage", "#2E8B57")}
{card(219, 70, "0,n")}{card(440, 70, "1,1")}{card(578, 200, "1,n")}{card(745, 225, "0,n")}
</svg><figcaption>Le modèle conceptuel (MCD) d'un quiz sur <em>La Ferme des animaux</em>. Les identifiants sont soulignés.</figcaption></figure>'''

contenu = f'''
{section("commencer", "Pour commencer", "Pour commencer", "💬", "On dessine avant de construire", f"""
    <p class="lead">Un architecte ne commence pas par poser des briques : il dessine un plan. Pour une base de données, c'est pareil. La méthode <strong>Merise</strong>, inventée en France dans les années 1970, sert à dessiner le plan d'une base avant de la construire.</p>
    <p class="consigne large">Au chapitre 2, une question pouvait concerner <strong>deux personnages</strong>. Avec une seule colonne IDPersonnage, impossible. Le plan Merise va résoudre ce problème.</p>""")}
{section("essentiel", "L'essentiel", "L'essentiel", "💡", "Merise en 4 étapes", mode_emploi([
    ("1. Le dictionnaire des données", "La liste de toutes les informations à garder : énoncé, bonne réponse, nom du personnage…"),
    ("2. Les entités", "On regroupe ces informations par « chose » : QUESTION, PERSONNAGE, THÈME. Chacune a un identifiant."),
    ("3. Les associations et cardinalités", "On relie les entités par un verbe (CONCERNE) et on dit combien de fois (0, 1 ou n)."),
    ("4. Les tables", "On traduit le dessin en tables, avec des clés primaires et des clés étrangères."),
  ]))}
{section("vocabulaire", "Le vocabulaire", "", "", "1 · Le vocabulaire de Merise", tableau(["Mot", "Ce que ça veut dire", "Exemple"], [
    ["<strong>Entité</strong>", "une sorte de chose dont on garde des informations", "PERSONNAGE"],
    ["<strong>Propriété</strong>", "une information sur l'entité", "Nom, Espèce"],
    ["<strong>Identifiant</strong>", "la propriété unique qui distingue chaque élément (soulignée)", "<u>IDPersonnage</u>"],
    ["<strong>Association</strong>", "un lien entre deux entités, nommé par un verbe", "une question CONCERNE un personnage"],
    ["<strong>Cardinalité</strong>", "le nombre minimum et maximum de liens (0,1 ou 1,n…)", "une question concerne 1 à n personnages : <strong>1,n</strong>"],
  ]), niveau=2)}
{section("mcd", "Le schéma (MCD)", "", "", "2 · Le schéma du quiz (modèle conceptuel)", MCD + """
    <p class="prose">On lit chaque cardinalité <strong>depuis l'entité</strong> : « une QUESTION est contenue dans <strong>1 et 1 seul</strong> thème (1,1) » ; « un THÈME contient <strong>0 à n</strong> questions (0,n) » ; « une QUESTION concerne <strong>1 à n</strong> personnages (1,n) » ; « un PERSONNAGE est concerné par <strong>0 à n</strong> questions (0,n) ».</p>""", niveau=2)}
{section("tables", "Du schéma aux tables", "", "", "3 · Du schéma aux tables : deux règles", tableau(["Cas", "Règle", "Résultat"], [
    ["Un côté <strong>1,1</strong> (THÈME — QUESTION)", "L'identifiant de l'autre entité descend dans la table du côté 1,1 : c'est une <strong>clé étrangère</strong>.", "Question(<u>IDQuestion</u>, Énoncé, BonneRéponse, Mauvaise1, Mauvaise2, #IDThème)"],
    ["<strong>n</strong> des deux côtés (QUESTION — PERSONNAGE)", "L'association devient une <strong>table de liaison</strong> qui contient les deux identifiants.", "Concerner(<u>#IDQuestion</u>, <u>#IDPersonnage</u>)"],
  ]) + """
    <p class="prose">Résultat : 4 tables. Thème(<u>IDThème</u>, Libellé) · Personnage(<u>IDPersonnage</u>, Nom, Espèce, Représente) · Question(<u>IDQuestion</u>, …, #IDThème) · Concerner(<u>#IDQuestion</u>, <u>#IDPersonnage</u>). Le « # » marque une clé étrangère.</p>
    <p class="prose">✅ La question « Qui chasse Boule de Neige ? » a maintenant <strong>deux lignes</strong> dans Concerner : (Q9, P1) et (Q9, P2).</p>""", niveau=2)}
{cahier("Merise simplifiée", [
    "Merise = dessiner le <strong>plan</strong> de la base avant de la construire.",
    "<strong>Entité</strong> (une sorte de chose), <strong>propriété</strong> (une information), <strong>identifiant</strong> (unique, souligné).",
    "<strong>Association</strong> = un verbe entre deux entités ; <strong>cardinalités</strong> = minimum et maximum (0,1 / 1,1 / 0,n / 1,n).",
    "Règle 1 : côté <strong>1,1</strong> → clé étrangère. Règle 2 : <strong>n des deux côtés</strong> → table de liaison.",
  ])}
{exercices(
    associer("Entité, propriété ou association ?", ["Entité", "Propriété", "Association"], [
        ("PERSONNAGE", "Entité"), ("Espèce", "Propriété"), ("CONCERNE", "Association"), ("THÈME", "Entité"), ("Énoncé", "Propriété")]),
    qcm("Une question appartient à un seul thème. Quelle cardinalité côté QUESTION ?", ["0,n", "1,1", "1,n"], 1, "Minimum 1, maximum 1."),
    qcm("QUESTION et PERSONNAGE ont « n » des deux côtés. Que devient l'association ?", ["Une colonne dans Personnage", "Une table de liaison", "Rien, on la supprime"], 1, "La table de liaison contient les deux identifiants."),
    ordre("Remets la méthode Merise dans l'ordre.", ["Faire le dictionnaire des données", "Regrouper en entités avec un identifiant", "Relier par des associations et des cardinalités", "Traduire en tables avec des clés"]),
  )}
{ex_cahier("Le plan de MA base", [
    "Écris le dictionnaire des données de ton quiz (au moins 10 informations).",
    "Regroupe-les en <strong>3 ou 4 entités</strong>, avec leurs identifiants soulignés. Tu peux ajouter LIEU, ÉVÉNEMENT ou CHAPITRE.",
    "Dessine ton MCD avec les associations et les <strong>cardinalités</strong>, en écrivant la phrase de lecture de chacune.",
    "Traduis-le en tables avec les deux règles. Ce plan va dans ton portfolio (critère C) et sera construit dans Access au chapitre 4.",
  ])}
{plus_loin(
    ("Les joueurs et les scores", "<p>Pour un quiz en ligne, ajoute JOUEUR(<u>IDJoueur</u>, Pseudo) et PARTIE. Un joueur joue 0 à n parties ; une partie est jouée par 1 et 1 seul joueur. Quelle règle s'applique ? Pense à n'utiliser que des pseudos : jamais de vrais noms.</p>"),
    ("Pourquoi « simplifiée » ?", "<p>La vraie méthode Merise a d'autres étapes (règles de gestion, modèle physique, traitements). Nous gardons l'essentiel : MCD puis tables.</p>"),
  )}
{bilan([
    "écrire un dictionnaire des données ;",
    "dessiner un MCD avec entités, associations et cardinalités ;",
    "traduire un MCD en tables avec clés primaires, clés étrangères et table de liaison."
  ], "côté 1,1 → clé étrangère ; n des deux côtés → table de liaison.")}
'''
chapitre(3, "03-merise.html", "Merise", "Concevoir une base avec <span>Merise</span>", "environ 1 h 30", contenu,
         style=".schema-mcd{margin:0;max-width:960px}.schema-mcd svg{width:100%;height:auto;background:#fff;border-radius:12px;box-shadow:var(--ombre)}.schema-mcd figcaption{font-size:.9rem;color:var(--muted);margin-top:6px}")
