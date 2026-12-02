"""Chapitre 2 · Ranger les données : les tableaux croisés (Excel).  Depuis fr/pei4/jeu-base-de-donnees : python3 ../../../outils/generation/pei4/ch2.py"""
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import *
from donnees import PERSONNAGES, QUESTIONS

MAL_RANGE = tableau(["Question", "Bonne réponse", "Personnage", "Espèce", "Représente"], [
    ["Qui modifie la nuit les règles du mur ?", "Brille-Babil", "Brille-Babil", "cochon", "la propagande"],
    ["Qui parle aux animaux pour les convaincre ?", "Brille-Babil", "<mark>Brille Babil</mark>", "cochon", "la propagande"],
    ["Quel chiffre lit Brille-Babil ?", "…", "Brille-Babil", "<mark>cheval</mark>", "<mark>Staline</mark>"],
])

PERSOS = tableau(["IDPersonnage", "Nom", "Espèce", "Représente"], [[p[0], p[1], p[2], p[4]] for p in PERSONNAGES[:5]], classe="journal t-perso")
QUEST = tableau(["IDQuestion", "Énoncé", "Bonne réponse", "IDPersonnage"], [[q[0], q[1], q[2], q[6]] for q in QUESTIONS[:5]], classe="journal t-quest")

contenu = f'''
{section("commencer", "Pour commencer", "Pour commencer", "💬", "Un seul grand tableau, c'est simple… jusqu'à quand ?", f"""
    <p class="lead">Pour ton quiz, tu vas noter des dizaines de questions sur les personnages du roman. Le plus simple semble être <strong>un seul grand tableau</strong> : une ligne par question, avec tout ce qu'on sait du personnage. Regarde ce qui arrive après quelques lignes :</p>
    {MAL_RANGE}
    <p class="consigne large">Trouve les <strong>trois erreurs</strong> surlignées. Pourquoi sont-elles apparues ? Que faudrait-il corriger si on apprenait une nouvelle information sur Brille-Babil ?</p>""")}
{section("essentiel", "L'essentiel", "L'essentiel", "💡", "Une information, un seul endroit", mode_emploi([
    ("Un tableau par « chose »", "Une feuille Personnages, une feuille Questions : chacune décrit une seule sorte de chose."),
    ("Une clé par ligne", "Chaque ligne a un identifiant unique (P1, Q1…) qui ne change jamais : c'est la clé."),
    ("On relie par la clé", "La question ne recopie pas le personnage : elle note seulement son identifiant (P3)."),
    ("On croise", "Une formule va chercher les informations dans l'autre tableau grâce à la clé."),
  ]))}
{section("deux-tableaux", "Deux tableaux reliés", "", "", "1 · Deux tableaux reliés par une clé", f"""
    <p>Clique sur une ligne du tableau <strong>Questions</strong> : la ligne du personnage correspondant s'allume dans le tableau <strong>Personnages</strong>. C'est exactement ce que fait la formule <code>RECHERCHEX</code>.</p>
    <div class="duo croise">
      <div><h4>Feuille « Questions »</h4>{QUEST}</div>
      <div><h4>Feuille « Personnages »</h4>{PERSOS}</div>
    </div>
    <p class="prose" id="explique-croise" aria-live="polite">👆 Choisis une question.</p>""", niveau=2)}
{section("formule", "La formule RECHERCHEX", "", "", "2 · La formule qui croise les tableaux", f"""
    <p>Dans la feuille Questions, en colonne E, on veut afficher le nom du personnage sans le recopier :</p>
    {pre('=RECHERCHEX(D2;Personnages!A:A;Personnages!B:B)')}
    {tableau(["Morceau", "Ce qu'il veut dire"], [
        ["<code>D2</code>", "la clé que je cherche (par exemple P3)"],
        ["<code>Personnages!A:A</code>", "où la chercher : la colonne des identifiants de la feuille Personnages"],
        ["<code>Personnages!B:B</code>", "ce que je veux récupérer : la colonne des noms"],
    ])}
    <p class="prose">💡 Si on corrige « Brille-Babil » une seule fois dans la feuille Personnages, <strong>toutes</strong> les questions sont à jour. Sur une version ancienne d'Excel, utilise <code>RECHERCHEV(D2;Personnages!A:D;2;FAUX)</code>.</p>""", niveau=2)}
{section("fichier", "Le fichier de départ", "", "", "3 · Le fichier de départ", """
    <p>Télécharge le classeur <a href="fichiers/ferme-des-animaux-depart.xlsx" download>ferme-des-animaux-depart.xlsx</a>. La feuille « Tout-en-un » est volontairement mal rangée : à toi de la découper en deux feuilles reliées.</p>""", niveau=2)}
{cahier("Les tableaux croisés", [
    "Un grand tableau unique crée des <strong>doublons</strong> et des <strong>contradictions</strong>.",
    "Règle : <strong>un tableau par sorte de chose</strong>, <strong>une information à un seul endroit</strong>.",
    "La <strong>clé</strong> (identifiant) est unique pour chaque ligne et ne change jamais.",
    "<code>RECHERCHEX(clé ; colonne où chercher ; colonne à renvoyer)</code> croise deux tableaux.",
  ])}
{exercices(
    qcm("Pourquoi « Brille Babil » sans trait d'union pose-t-il problème ?", ["C'est une faute d'orthographe sans importance", "L'ordinateur croit que c'est un autre personnage", "Excel refuse de l'écrire"], 1, "Pour l'ordinateur, deux textes différents = deux personnages différents."),
    vraifaux("Vrai ou faux ?", [
        ("Deux personnages peuvent avoir la même clé.", False, "La clé est unique : c'est ce qui permet de retrouver une ligne sans hésiter."),
        ("Le nom d'un personnage peut servir de clé sans risque.", False, "Un nom peut être mal écrit ou changer ; on préfère un identifiant (P1, P2…)."),
        ("Avec deux tableaux reliés, une correction se fait à un seul endroit.", True, "C'est tout l'intérêt."),
    ]),
    associer("Dans quelle feuille ranger chaque information ?", ["Personnages", "Questions"], [
        ("L'espèce de Malabar", "Personnages"), ("La bonne réponse de Q4", "Questions"),
        ("Ce que représente Napoléon", "Personnages"), ("L'énoncé d'une question", "Questions")]),
    qcm("Dans <code>=RECHERCHEX(D2;Personnages!A:A;Personnages!B:B)</code>, que contient D2 ?", ["Le nom du personnage", "La clé du personnage (P3…)", "La bonne réponse"], 1, "On cherche à partir de la clé."),
  )}
{ex_cahier("Découper le tableau mal rangé", [
    "Ouvre le fichier de départ et repère <strong>toutes</strong> les informations répétées.",
    "Crée une feuille <strong>Personnages</strong> (une ligne par personnage, avec sa clé P1, P2…) et une feuille <strong>Questions</strong> (avec la colonne IDPersonnage).",
    "Dans Questions, ajoute une colonne « Nom du personnage » calculée avec <code>RECHERCHEX</code>.",
    "Corrige un nom dans Personnages et vérifie que toutes les questions changent. Note ce que tu observes.",
  ])}
{plus_loin(
    ("Et si une question parle de deux personnages ?", "<p>« Qui chasse Boule de Neige ? » concerne Napoléon <em>et</em> Boule de Neige. Une seule colonne IDPersonnage ne suffit plus. Garde cette question en tête : le chapitre 3 donne la solution (la table de liaison).</p>"),
    ("Les tableaux croisés dynamiques", "<p>Insertion &gt; Tableau croisé dynamique compte les questions par thème ou par personnage en quelques clics : utile pour vérifier que ton quiz est équilibré.</p>"),
  )}
{bilan([
    "expliquer pourquoi un tableau unique crée des erreurs ;",
    "ranger des données dans deux tableaux reliés par une clé ;",
    "utiliser RECHERCHEX pour croiser deux tableaux."
  ], "une information à un seul endroit, et des clés pour relier les tableaux.")}
'''

SCRIPT = """<script>
(function(){
  var q = document.querySelectorAll('.t-quest tbody tr'), p = document.querySelectorAll('.t-perso tbody tr'), out = document.getElementById('explique-croise');
  q.forEach(function(tr){
    tr.tabIndex = 0; tr.style.cursor = 'pointer';
    function choisir(){
      var cle = tr.cells[3].textContent.trim(), trouve = null;
      q.forEach(function(x){ x.classList.toggle('allume', x === tr); });
      p.forEach(function(x){ var ok = x.cells[0].textContent.trim() === cle; x.classList.toggle('allume', ok); if(ok) trouve = x; });
      out.innerHTML = trouve ? 'La question <b>' + tr.cells[0].textContent + '</b> contient la clé <b>' + cle + '</b>. Dans Personnages, la clé ' + cle + ' donne <b>' + trouve.cells[1].textContent + '</b> (' + trouve.cells[2].textContent + ', représente ' + trouve.cells[3].textContent + ').'
                         : 'La clé <b>' + cle + '</b> n\\'est pas dans ce morceau du tableau Personnages.';
    }
    tr.addEventListener('click', choisir);
    tr.addEventListener('keydown', function(e){ if(e.key === 'Enter' || e.key === ' '){ e.preventDefault(); choisir(); } });
  });
})();
</script>"""

STYLE = """.croise h4{margin:0 0 6px}.croise tr.allume td{background:#FFF3D6;font-weight:600}.croise .t-quest tr:hover td{background:#EEF3FB}
mark{background:#FFE08A;padding:0 .2em;border-radius:3px}"""

html_page = page("2. Les tableaux croisés", "Ranger les données : <span>les tableaux croisés</span>", "environ 1 h 30", contenu, partie="cours", chapitre=2,
                 css_extra=("boite-composants.css",), style=STYLE)
ecrire("02-tableaux-croises.html", html_page.replace("</body>", SCRIPT + "\n</body>"))
