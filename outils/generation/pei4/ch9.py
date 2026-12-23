"""Chapitre 9 · L'algorithme du jeu : la boucle de jeu.  Depuis fr/pei4/jeu-base-de-donnees : python3 ../../../outils/generation/pei4/ch9.py"""
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import *
from donnees import QUESTIONS, PERSONNAGES

REP = {p[0]: p[4] for p in PERSONNAGES}
NOMS = {p[0]: p[1] for p in PERSONNAGES}
DATA = [{"e": q[1], "b": q[2], "m": [q[3], q[4]], "x": f"{NOMS[q[6]]} représente {REP[q[6]]}."} for q in QUESTIONS]

PSEUDO = '''score ← 0
vies ← 3
mélanger la liste des questions
POUR chaque question de la liste
    SI vies = 0 ALORS arrêter
    afficher l'énoncé et les 3 réponses dans un ordre au hasard
    attendre la réponse du joueur
    SI réponse = bonne réponse ALORS
        score ← score + 1
    SINON
        vies ← vies − 1
    afficher l'explication
FIN POUR
afficher le score'''

PY = '''import random

questions = [
    {"enonce": "Qui modifie la nuit les règles du mur ?", "bonne": "Brille-Babil", "mauvaises": ["Malabar", "Moïse"]},
    {"enonce": "Quel personnage historique Napoléon représente-t-il ?", "bonne": "Staline", "mauvaises": ["Lénine", "Napoléon Bonaparte"]},
]   # au chapitre 10, cette liste viendra de la base en ligne

score = 0
vies = 3
random.shuffle(questions)                       # hasard : l'ordre des questions

for q in questions:
    if vies == 0:
        break
    print(q["enonce"])
    choix = [q["bonne"]] + q["mauvaises"]
    random.shuffle(choix)                       # hasard : l'ordre des réponses
    for numero, texte in enumerate(choix, start=1):
        print(numero, "-", texte)
    reponse = input("Ta réponse (1, 2 ou 3) : ")
    if choix[int(reponse) - 1] == q["bonne"]:   # condition
        score = score + 1
        print("Bravo !")
    else:
        vies = vies - 1
        print("Raté, c'était :", q["bonne"])

print("Score final :", score)'''

JEU = '''<div class="jeu-demo" id="jeu-demo">
  <div class="jd-ecran">
    <p class="jd-q" id="jd-q">Clique sur « Nouvelle partie ».</p>
    <div class="jd-choix" id="jd-choix"></div>
    <p class="jd-msg" id="jd-msg" aria-live="polite"></p>
    <button type="button" class="jd-go" id="jd-go">Nouvelle partie</button>
  </div>
  <div class="jd-vars" aria-label="Les variables du programme">
    <h4>Les variables, en direct</h4>
    <dl><dt>score</dt><dd id="v-score">–</dd><dt>vies</dt><dd id="v-vies">–</dd><dt>question n°</dt><dd id="v-num">–</dd><dt>bonne réponse</dt><dd id="v-bonne">–</dd></dl>
    <h4>Ligne de l'algorithme</h4>
    <p id="v-ligne" class="mono">–</p>
  </div>
</div>'''

SCRIPT = "<script>window.QUIZ_DEMO = " + json.dumps(DATA, ensure_ascii=False) + r""";
(function(){
  var Q = window.QUIZ_DEMO, liste = [], i = 0, score = 0, vies = 3;
  var $ = function(id){ return document.getElementById(id); };
  function melanger(t){ for(var k = t.length - 1; k > 0; k--){ var j = Math.floor(Math.random() * (k + 1)), x = t[k]; t[k] = t[j]; t[j] = x; } return t; }
  function vars(ligne){ $("v-score").textContent = score; $("v-vies").textContent = vies; $("v-num").textContent = (i + 1) + " / " + liste.length; $("v-bonne").textContent = liste[i] ? liste[i].b : "–"; $("v-ligne").textContent = ligne; }
  function fin(){ $("jd-q").textContent = "Partie terminée !"; $("jd-choix").innerHTML = ""; $("jd-msg").textContent = "Score final : " + score + (vies === 0 ? " (plus de vies)" : ""); $("v-ligne").textContent = "afficher le score"; $("jd-go").hidden = false; }
  function montrer(){
    if(vies === 0 || i >= liste.length){ fin(); return; }
    var q = liste[i], choix = melanger([q.b].concat(q.m));
    $("jd-q").textContent = q.e; $("jd-msg").textContent = "";
    $("jd-choix").innerHTML = "";
    choix.forEach(function(c){
      var b = document.createElement("button"); b.type = "button"; b.textContent = c;
      b.onclick = function(){
        var ok = c === q.b;
        if(ok){ score++; } else { vies--; }
        [].forEach.call($("jd-choix").children, function(x){ x.disabled = true; if(x.textContent === q.b) x.classList.add("ok"); else if(x === b) x.classList.add("ko"); });
        $("jd-msg").textContent = (ok ? "✓ Bravo ! " : "✗ Raté. ") + q.x;
        vars(ok ? "score ← score + 1" : "vies ← vies − 1");
        var s = document.createElement("button"); s.type = "button"; s.className = "jd-suite"; s.textContent = "Question suivante →";
        s.onclick = function(){ i++; montrer(); }; $("jd-msg").appendChild(document.createElement("br")); $("jd-msg").appendChild(s);
      };
      $("jd-choix").appendChild(b);
    });
    vars("afficher l'énoncé et les 3 réponses");
  }
  $("jd-go").onclick = function(){ liste = melanger(Q.slice()).slice(0, 6); i = 0; score = 0; vies = 3; $("jd-go").hidden = true; vars("mélanger la liste des questions"); montrer(); };
})();
</script>"""

STYLE = """.jeu-demo{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);gap:16px;max-width:980px}
@media (max-width:800px){.jeu-demo{grid-template-columns:1fr}}
.jd-ecran{background:#204394;color:#fff;border-radius:16px;padding:20px;display:grid;gap:12px;align-content:start}
.jd-q{font-size:1.25rem;font-weight:700;margin:0}
.jd-choix{display:grid;gap:8px}.jd-choix button,.jd-go,.jd-suite{font:inherit;border:0;border-radius:10px;padding:12px;background:#fff;color:#204394;font-weight:700;cursor:pointer;min-height:48px}
.jd-choix button.ok{background:#1E7F46;color:#fff}.jd-choix button.ok::before{content:"✓ "}.jd-choix button.ko{background:#B3261E;color:#fff}.jd-choix button.ko::before{content:"✗ "}
.jd-go{background:#1479AD;color:#fff;justify-self:start;padding:12px 20px}.jd-suite{margin-top:8px;background:#1479AD;color:#fff}
.jd-msg{margin:0;min-height:1.5em}
.jd-vars{background:#fff;box-shadow:var(--ombre);border-radius:16px;padding:16px 18px}
.jd-vars h4{margin:0 0 8px}.jd-vars dl{display:grid;grid-template-columns:auto 1fr;gap:6px 14px;margin:0 0 14px;font-family:var(--f-mono)}
.jd-vars dt{color:var(--muted)}.jd-vars dd{margin:0;font-weight:700;color:#0B6E99}"""

contenu = f'''
{section("commencer", "Pour commencer", "Pour commencer", "💬", "Ce que fait le jeu, pas à pas", f"""
    <p class="lead">Joue une partie ci-dessous et regarde le panneau de droite : ce sont les <strong>variables</strong> du programme. Chaque clic fait avancer l'<strong>algorithme</strong>, la recette que suit l'ordinateur.</p>
    {JEU}""")}
{section("essentiel", "L'essentiel", "L'essentiel", "💡", "Les 4 briques de tout jeu", mode_emploi([
    ("Les variables", "Des boîtes avec un nom qui gardent une valeur qui change : score, vies, numéro de la question."),
    ("La boucle", "On répète la même suite d'actions pour chaque question, tant que la partie n'est pas finie."),
    ("La condition", "SI la réponse est la bonne ALORS +1 au score SINON −1 vie."),
    ("Le hasard", "Un nombre tiré au sort mélange les questions et l'ordre des réponses : chaque partie est différente."),
  ]))}
{section("algorithme", "L'algorithme", "", "", "1 · L'algorithme en pseudo-code", pre(PSEUDO) + '<p class="prose">💡 C\'est la <strong>boucle de jeu</strong> de ton prototype papier (chapitre 6), écrite pour un ordinateur. Dessine-la aussi en <strong>organigramme</strong> : losange pour une condition, rectangle pour une action, flèche qui remonte pour la boucle.</p>', niveau=2)}
{section("python", "En Python", "", "", "2 · Le même algorithme en Python", pre(PY) + '<p class="prose">Ce programme marche sur ordinateur (Thonny, IDLE) et sur iPhone ou iPad avec <strong>Pyto</strong>. Repère les 4 briques : <code>score</code> et <code>vies</code> (variables), <code>for</code> (boucle), <code>if … else</code> (condition), <code>random.shuffle</code> (hasard).</p>', niveau=2)}
{section("thunkable", "Dans Thunkable", "", "", "3 · Les mêmes briques dans Thunkable", tableau(["Brique", "Python", "Blocs Thunkable"], [
    ["Variable", "<code>score = 0</code>", "« initialize app variable score to 0 »"],
    ["Modifier", "<code>score = score + 1</code>", "« set app variable score to … + 1 »"],
    ["Condition", "<code>if … else</code>", "bloc « if … do … else »"],
    ["Hasard", "<code>random.randint(1, 8)</code>", "« random integer from 1 to 8 »"],
    ["Boucle", "<code>for q in questions</code>", "pas de boucle : un écran par question, et le bouton « Suivant » relance l'affichage"],
  ]) + '<p class="prose">Sur téléphone, la boucle est souvent faite par les <strong>événements</strong> : « quand on touche le bouton » remplace « attendre la réponse ».</p>', niveau=2)}
{cahier("La boucle de jeu", [
    "Un <strong>algorithme</strong> est une suite d'instructions précises ; un <strong>programme</strong> l'écrit dans un langage (Python, blocs).",
    "<strong>Variable</strong> : une boîte nommée dont la valeur change (score, vies).",
    "<strong>Boucle</strong> : répéter ; <strong>condition</strong> : SI … ALORS … SINON ; <strong>hasard</strong> : tirer au sort.",
    "L'<strong>algorithme</strong> de mon jeu fait partie de mes plans (B.iv). Le plan d'action (C.i) dit qui fait quoi, et quand.",
  ])}
{exercices(
    associer("Quelle brique ?", ["Variable", "Boucle", "Condition", "Hasard"], [
        ("vies ← 3", "Variable"), ("POUR chaque question", "Boucle"), ("SI réponse = bonne réponse", "Condition"), ("mélanger la liste", "Hasard")]),
    qcm("Le joueur a 1 vie et se trompe. Que vaut <code>vies</code> ensuite ?", ["1", "0", "−1"], 1, "vies ← vies − 1 : 1 − 1 = 0, et la partie s'arrête."),
    ordre("Remets un tour de jeu dans l'ordre.", ["Afficher l'énoncé et les réponses", "Attendre la réponse du joueur", "Comparer avec la bonne réponse", "Mettre à jour le score ou les vies", "Afficher l'explication"]),
    vraifaux("Vrai ou faux ?", [
        ("Sans hasard, toutes les parties se ressemblent.", True, "Le hasard rend chaque partie différente."),
        ("Les questions doivent être écrites dans le programme.", False, "Elles viennent de la base de données : on les change sans toucher au code."),
    ]),
  )}
{ex_cahier("L'algorithme de mon jeu", [
    "Liste les <strong>variables</strong> de ton jeu, avec leur valeur au départ.",
    "Écris l'algorithme de ton jeu en <strong>pseudo-code</strong>, puis dessine-le en <strong>organigramme</strong>.",
    "Repère dans ton algorithme les 4 briques (variable, boucle, condition, hasard).",
    "Écris ton <strong>plan de réalisation</strong> : les étapes dans l'ordre, avec le temps prévu pour chacune (critère C ii).",
  ])}
{plus_loin(
    ("Quand le joueur tape « bonjour »", "<p>Dans le programme Python, <code>int(reponse)</code> plante si le joueur tape autre chose qu'un nombre. Ajoute une condition : <code>if reponse not in (\"1\", \"2\", \"3\"):</code> pour redemander.</p>"),
    ("Un bonus de rapidité", "<p>Ajoute une variable <code>debut = time.time()</code> avant la question, et donne +2 au lieu de +1 si le joueur répond en moins de 5 secondes.</p>"),
  )}
{bilan([
    "reconnaître les variables, la boucle, la condition et le hasard ;",
    "écrire l'algorithme de mon jeu en pseudo-code et en organigramme ;",
    "lire le même algorithme en Python et en blocs Thunkable."
  ], "un jeu, c'est une boucle : montrer, attendre, comparer, mettre à jour, recommencer.")}
'''
html_page = page("9. La boucle de jeu", "L'algorithme du jeu : <span>la boucle de jeu</span>", "environ 2 h", contenu, partie="cours", chapitre=9,
                 css_extra=("boite-composants.css",), style=STYLE)
ecrire("09-boucle-de-jeu.html", html_page.replace("</body>", SCRIPT + "\n</body>"))
