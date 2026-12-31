"""Génère les étapes 7 et 8 du parcours Arduino & ESP32 (PEI-5) : Organigramme-de-creation.html et Plan-d-action.html.
Lancer depuis fr/pei5/arduino-esp32 : python3 ../../../outils/generation/pei5/organigramme_plan.py
Le style vient de Cahier-des-charges.html (étape 6). Les deux pages partagent les mêmes services et les mêmes tâches :
l'organigramme est conceptuel (ni temps, ni personnes), le plan d'action ajoute l'ordre, les séances, les personnes et les ressources."""
import json, re

SRC = open("Cahier-des-charges.html", encoding="utf-8").read()
TETE = SRC[:SRC.index("</head>")]
FIL = [("Preparer-ton-atelier.html", "Prépare ton atelier"), ("Atelier-Arduino-ESP32.html", "Atelier Arduino &amp; ESP32"),
       ("Apprivoiser-un-composant.html", "Apprivoiser un composant"), ("Plan-de-recherche.html", "Mener sa recherche"),
       ("Enonce-du-projet.html", "Énoncé du projet"), ("Cahier-des-charges.html", "Cahier des charges"),
       ("Organigramme-de-creation.html", "Organigramme de création"), ("Plan-d-action.html", "Plan d'action")]

SERVICES = [
 ("Design", "Fixer les règles communes ; Placer chaque élément dans la chambre", "", "reglages.h, les règles communes"),
 ("Porte", "Tester le contact seul ; Repérer chaque ouverture", "1", "porte.ino, le moment où Koffi sort"),
 ("Mesure du climatiseur", "Tester la sonde seule ; Décider : en marche ou à l’arrêt", "1", "mesure.ino, l’état du climatiseur"),
 ("Affichage", "Tester l’écran seul ; Organiser ce que l’écran montre", "1", "affichage.ino, ce que Koffi lit"),
 ("Boîtier", "Dessiner le boîtier ; Fabriquer le boîtier", "1", "Le boîtier, la protection du système"),
 ("Alerte", "Tester le buzzer seul ; Sonner au bon moment", "2, 3", "alerte.ino, l’avertissement à la sortie"),
 ("Coût", "Compter le temps de marche ; Calculer le coût du jour", "3, 4", "cout.ino, ce que la journée a coûté"),
 ("Assemblage du prototype", "Réunir les fichiers et les composants ; Tester chaque fonction ; Corriger", "6, 7", "alerte-clim.ino, un prototype testé"),
 ("Assemblage final", "Installer le prototype dans le boîtier ; Fixer le système chez Koffi ; Vérifier les critères", "5, 8", "Le système complet"),
]
# ordre, service, tâche, séance, qui, ressources, finie quand
PLAN = [
 ("1", "Design", "Fixer les règles communes", "1", "Toute l’équipe", "Cahier des charges", "reglages.h contient les seuils, les durées et le prix du kWh."),
 ("1", "Design", "Placer chaque élément dans la chambre", "1", "Toute l’équipe", "Croquis, mètre", "Le trajet de chaque câble est mesuré. Aucun ne traverse le passage."),
 ("2", "Porte", "Tester le contact seul", "2", "Élève A", "Carte no 1, contact magnétique", "Le moniteur série dit « ouverte » ou « fermée »."),
 ("2", "Porte", "Repérer chaque ouverture", "3", "Élève A", "Carte no 1, contact magnétique", "10 ouvertures sont comptées 10 fois, sans doublon."),
 ("2", "Mesure du climatiseur", "Tester la sonde seule", "2", "Élève B", "Carte no 2, sonde, résistance 4,7 kΩ", "La température s’affiche dans le moniteur série."),
 ("2", "Mesure du climatiseur", "Décider : en marche ou à l’arrêt", "3", "Élève B", "Carte no 2, sonde, eau fraîche", "L’état change au bon seuil, 10 fois sur 10."),
 ("2", "Affichage", "Tester l’écran seul", "2", "Élève C", "Carte no 3, écran", "Un message s’affiche sur les deux lignes."),
 ("2", "Affichage", "Organiser ce que l’écran montre", "3", "Élève C", "Carte no 3, écran", "Un camarade trouve le coût en moins de 5 s."),
 ("2", "Boîtier", "Dessiner le boîtier", "2", "Élève D", "Règle, dimensions des composants", "Le dessin fait au plus 15 × 10 × 5 cm."),
 ("2", "Boîtier", "Fabriquer le boîtier", "3 et 4", "Élève D", "Carton épais, cutter, colle", "Tous les composants entrent et l’écran se voit."),
 ("3", "Alerte", "Tester le buzzer seul", "4", "Élève A", "Carte no 1, buzzer", "Le son s’entend à 3 m."),
 ("3", "Alerte", "Sonner au bon moment", "4", "Élève A", "mesure.ino, porte.ino", "Le buzzer sonne seulement si le climatiseur marche."),
 ("3", "Coût", "Compter le temps de marche", "4", "Élèves B et C", "mesure.ino, chronomètre", "La durée est la même que celle du chronomètre."),
 ("3", "Coût", "Calculer le coût du jour", "4", "Élèves B et C", "affichage.ino, calculatrice", "Le coût affiché est égal au calcul fait à la main."),
 ("4", "Assemblage du prototype", "Réunir les fichiers et les composants", "5", "Élèves A et B", "Carte no 1, tous les composants", "Le programme a un seul setup() et un seul loop(), et il se téléverse sans erreur."),
 ("4", "Assemblage du prototype", "Tester chaque fonction", "6", "Toute l’équipe", "Cahier des charges", "F1, F2 et F3 ont chacune un résultat noté."),
 ("4", "Assemblage du prototype", "Corriger", "6", "Toute l’équipe", "Liste des erreurs", "Chaque fonction ratée est testée de nouveau."),
 ("5", "Assemblage final", "Installer le prototype dans le boîtier", "7", "Élèves C et D", "Boîtier, attaches", "Rien ne bouge quand on secoue doucement le boîtier."),
 ("5", "Assemblage final", "Fixer le système chez Koffi", "Hors classe", "Toute l’équipe", "Adhésif, attaches de câble", "L’enseignant a contrôlé la sécurité avant l’essai."),
 ("5", "Assemblage final", "Vérifier les critères", "8, après 7 jours d’essai", "Toute l’équipe", "Cahier des charges, notes de Koffi", "Chaque critère a sa réponse : oui ou non."),
]
attendu = [(s, t.strip()) for s, ts, _, _ in SERVICES for t in ts.split(" ; ")]
assert attendu == [(l[1], l[2]) for l in PLAN], "le plan ne reprend pas exactement l'organigramme"


def tab(cols, lignes, mini=640):
    """cols : [(titre, largeur en %)]"""
    return (f'<div class="tab"><table style="min-width:{mini}px"><colgroup>' + "".join(f'<col style="width:{w}%">' for _, w in cols)
            + "</colgroup><thead><tr>" + "".join(f"<th>{t}</th>" for t, _ in cols) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in l) + "</tr>" for l in lignes) + "</tbody></table></div>")


def encadre(genre, titre, html):
    return f'<aside class="encadre {genre}"><p class="etiquette">{titre}</p>{html}</aside>'


def fil(ici):
    lis = "".join(f'\n        <li><a href="{f}"' + (' aria-current="page"' if f == ici else "") + f'><b>{i}</b><span class="t">{t}</span></a></li>' for i, (f, t) in enumerate(FIL, 1))
    return f'<nav class="fil" aria-label="Parcours du cours">\n      <ol class="parcours">\n        <li><a class="som" href="index.html">Sommaire</a></li>{lis}\n      </ol>\n    </nav>'


def page(fichier, titre, desc, sections):
    tete = re.sub(r"<title>.*?</title>", f"<title>{titre}</title>", TETE)
    tete = tete.replace('<link rel="stylesheet" href="../../../commun/parcours.css">', '<link rel="stylesheet" href="../../../commun/parcours.css">\n<link rel="stylesheet" href="../../../commun/organigramme.css">')
    menu = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t, _ in sections)
    corps = "\n".join(f'<section id="{i}"><h2><span class="num">{n}.</span>{t}</h2>{h}</section>' for n, (i, t, h) in enumerate(sections, 1))
    corps = re.sub(r" (?=[:;?!»])|(?<=«) ", "\u00a0", corps)  # espaces insécables de la ponctuation
    html = f'''{tete}</head><body>
<header class="board"><div class="board-in">{fil(fichier)}<div class="pins">{"<i></i>" * 24}</div>
<p class="label">Arduino &amp; ESP32 · Méthode</p>
<h1>{titre.replace(" :", "&nbsp;:")}</h1><p class="desc">{desc}</p></div></header>
<div class="page"><nav class="rail"><p>Sommaire</p><ol>{menu}</ol></nav>
<main>{corps}
<footer>Koffi, ses chiffres et ses prix sont inventés.</footer></main></div>
<script src="../../../commun/organigramme.js"></script>
</body></html>
'''
    assert not re.search(r"(sites|docs|drive|classroom)\.google\.com|arc-en-ciel", html)
    open(fichier, "w", encoding="utf-8").write(html)
    print("écrit", fichier)


# Croquis annoté du concept retenu : le mur vu de face, le climatiseur à gauche, la porte à droite
def pastille(n, x, y): return f'<circle cx="{x}" cy="{y}" r="13" fill="#204394"/><text x="{x}" y="{y+5}" text-anchor="middle" font-size="15" font-weight="700" fill="#fff">{n}</text>'
CROQUIS = ('<div class="orga-cadre"><svg class="orga" viewBox="0 0 760 330" style="min-width:600px;max-width:760px" role="img" aria-label="Croquis du mur : la sonde est à la sortie d’air du climatiseur, son câble suit le haut du mur jusqu’au boîtier, posé entre le climatiseur et la porte. Le contact est en haut de la porte. Le chargeur est branché sur la prise, sous le boîtier.">'
 '<rect x="1" y="1" width="758" height="298" fill="#F4F9FC" stroke="#0E1A33"/><path d="M0 299H760" stroke="#0E1A33" stroke-width="3"/>'
 '<rect x="40" y="50" width="190" height="62" fill="#fff" stroke="#0E1A33" stroke-width="2"/><path d="M54 98H216" stroke="#0E1A33" stroke-width="3"/><text x="135" y="80" text-anchor="middle" font-size="16" fill="#0E1A33">Climatiseur</text>'
 '<rect x="600" y="70" width="110" height="229" fill="#fff" stroke="#0E1A33" stroke-width="2"/><circle cx="616" cy="190" r="5" fill="#0E1A33"/><text x="655" y="190" text-anchor="middle" font-size="16" fill="#0E1A33">Porte</text>'
 '<path d="M180 112V126H262V26H500V120" fill="none" stroke="#1479AD" stroke-width="4"/><rect x="174" y="102" width="12" height="22" fill="#1479AD"/>'
 '<path d="M545 135H575V60H628V70" fill="none" stroke="#1479AD" stroke-width="4"/><rect x="618" y="60" width="22" height="11" fill="#1479AD"/>'
 '<rect x="455" y="120" width="90" height="66" fill="#25AAE2" stroke="#0E1A33" stroke-width="2"/><rect x="467" y="130" width="66" height="24" fill="#fff" stroke="#0E1A33"/><text x="500" y="147" text-anchor="middle" font-size="13" fill="#0E1A33">216 FCFA</text>'
 '<path d="M500 186V240" stroke="#1479AD" stroke-width="4"/><rect x="484" y="240" width="32" height="26" fill="#fff" stroke="#0E1A33" stroke-width="2"/>'
 + pastille(1, 180, 146) + pastille(2, 660, 50) + pastille(3, 435, 152) + pastille(4, 540, 253)
 + '<text x="380" y="48" text-anchor="middle" font-size="15" fill="#0E1A33">câble fixé en haut du mur</text><text x="300" y="322" text-anchor="middle" font-size="15" fill="#0E1A33">3 m entre le climatiseur et la porte : aucun câble ne traverse le passage</text></svg></div>')

LOOP = '''<pre style="overflow-x:auto;background:#EEF3F0;border-left:5px solid #0E4A42;padding:12px 16px;margin:0 0 14px;font:.9rem/1.6 var(--f-mono)">void loop() {
  mesurerClimatiseur();   // mesure.ino
  surveillerPorte();      // porte.ino
  alerter();              // alerte.ino
  calculerCout();         // cout.ino
  afficher();             // affichage.ino
}</pre>'''

ORGA = '<div class="orga-ex"><script type="application/json">' + json.dumps(SERVICES, ensure_ascii=False) + "</script></div>"

page("Organigramme-de-creation.html", "Organigramme de création : découper le travail", "La suite de l'exemple de Koffi", [
 ("concept", "Avant de découper : la conception choisie",
  '<p>Tu as dessiné plusieurs idées. Tu as gardé celle qui respecte le mieux ton <a href="Cahier-des-charges.html">cahier des charges</a>. Présente-la avec un croquis annoté : ses parties, leur nom et leur rôle.</p>'
  '<h3>La conception choisie pour Koffi</h3>' + CROQUIS
  + tab([("No", 7), ("Partie", 33), ("Son rôle", 60)], [
    ("1", "<strong>Sonde de température</strong> étanche", "Repérer que le climatiseur marche (F1)."),
    ("2", "<strong>Contact magnétique</strong>", "Repérer que la porte s'ouvre (F2)."),
    ("3", "<strong>Boîtier</strong> : carte Arduino Uno, écran et buzzer", "Avertir Koffi (F2) et afficher le coût du jour (F3)."),
    ("4", "<strong>Chargeur 5 V</strong>", "Alimenter le système 7 jours de suite, sans toucher au climatiseur.")], 520)
  + "<p>Le programme est dans un dossier <code>alerte-clim</code>. Il est coupé en plusieurs fichiers, un par rôle : <code>reglages.h</code>, <code>mesure.ino</code>, <code>porte.ino</code>, <code>affichage.ino</code>, <code>alerte.ino</code>, <code>cout.ino</code>. Le fichier principal, <code>alerte-clim.ino</code>, les fait travailler ensemble.</p>"
  + encadre("commentaire", "Pourquoi cette idée", "<ul><li>Le son s'entend même quand Koffi a les mains prises et ne regarde pas l'écran.</li><li>La sonde touche seulement l'air qui sort : rien n'est relié au climatiseur ni au secteur.</li><li>Le boîtier est du même côté que la prise, et le câble de la sonde suit le haut du mur.</li></ul>")),
 ("service", "Un service, qu'est-ce que c'est ?",
  "<p>Un système comme celui de Koffi se découpe comme le travail d'une équipe. Chaque partie s'appelle un <strong>système</strong>, ou un <strong>service</strong> : la mesure, la porte, l'affichage, le boîtier… Un service fait ses tâches dans l'ordre, puis <strong>donne</strong> son résultat aux autres.</p>"
  + encadre("retenir", "La question à se poser", "<p>« De quels services ai-je besoin <strong>avant</strong> de commencer celui-ci ? »</p><ul><li>S'il attend un autre service, il vient après : ils travaillent <strong>en séquence</strong>.</li><li>Si deux services ne s'attendent pas, ils travaillent <strong>en parallèle</strong>, en même temps.</li></ul>")
  + "<ol><li><strong>Nomme</strong> tes services. Pars des fonctions, puis ajoute le design, le boîtier et l'assemblage.</li><li><strong>Écris</strong> les tâches de chaque service, dans l'ordre. Pour un composant, la première tâche est de <a href=\"Apprivoiser-un-composant.html\">le tester seul</a>.</li><li><strong>Relie</strong> les services avec la question ci-dessus.</li><li><strong>Note</strong> ce que chaque service donne : le nom du fichier ou de la pièce, et ce qu'il représente.</li></ol>"
  "<p>L'organigramme dit <strong>quoi</strong> faire et dans <strong>quel ordre</strong>. Il ne dit ni combien de temps, ni qui : ce sera le <a href=\"Plan-d-action.html\">plan d'action</a>.</p>"),
 ("exemple", "L'organigramme de création de Koffi", ORGA
  + encadre("commentaire", "À remarquer", "<ul><li>Les services 2, 3, 4 et 5 sont <strong>en parallèle</strong> : on peut tester la porte sans attendre la sonde.</li><li>L'alerte attend les services 2 et 3. Pour sonner au bon moment, elle doit savoir si la porte s'ouvre <strong>et</strong> si le climatiseur marche.</li><li>Le boîtier avance seul jusqu'à l'assemblage final : il a seulement besoin des dimensions fixées par le design.</li></ul>")),
 ("plans", "Les plans de tes services",
  "<p>L'organigramme montre tout le projet. Certains services ont aussi besoin d'un <strong>plan précis</strong> :</p>"
  + tab([("Service", 24), ("Le plan à dessiner", 38), ("Ce qu'il doit montrer", 38)], [
    ("Mesure, porte, affichage, alerte", "Le schéma de branchement", "Chaque composant, chaque broche, chaque fil."),
    ("Boîtier", "Le dessin coté, en cm", "Les dimensions et la place des ouvertures."),
    ("Alerte, coût", "L'algorithme", "Ce que le programme vérifie, dans l'ordre.")])
  + "<h3>Le branchement chez Koffi</h3>"
  + tab([("Composant", 34), ("Broche de la carte Uno", 28), ("Rôle", 38)], [
    ("Sonde de température", "2, avec une résistance de 4,7 kΩ entre le fil de données et le 5 V", "Entrée : la température de l'air"),
    ("Contact magnétique", "3 et GND", "Entrée : porte ouverte ou fermée"),
    ("Buzzer", "8 et GND", "Sortie : le son"),
    ("Écran à deux lignes (I2C)", "A4 (SDA) et A5 (SCL), 5 V et GND", "Sortie : l'état et le coût")])
  + "<h3>L'algorithme de l'alerte</h3><p>À chaque ouverture de la porte :</p><ol><li>Le climatiseur marche-t-il ?</li><li>Si oui, le buzzer sonne et l'écran affiche « Clim allumée ».</li><li>Si non, le système ne fait rien.</li></ol>"
  + "<h3>Le détail du service 8 : réunir les fichiers</h3>"
    "<p>Tous les fichiers sont dans le même dossier, <code>alerte-clim</code>. Le logiciel Arduino les réunit lui-même quand il compile : tu n'as rien à copier.</p>"
  + tab([("Fichier", 34), ("Ce qu'il contient", 66)], [
    ("<code>alerte-clim.ino</code>", "Le fichier principal : <code>#include \"reglages.h\"</code> en haut, puis le <strong>seul</strong> <code>setup()</code> et le <strong>seul</strong> <code>loop()</code> du projet."),
    ("<code>reglages.h</code>", "Les réglages et les variables que plusieurs fichiers utilisent."),
    ("Les cinq autres fichiers <code>.ino</code>", "Seulement des fonctions. Le <code>loop()</code> les appelle dans l'ordre.")], 480)
  + "<p>Le <code>loop()</code> du fichier principal reste donc très court :</p>" + LOOP
  + encadre("retenir", "Deux pièges à l'assemblage", "<ul><li><strong>Deux <code>loop()</code>.</strong> Quand tu testes un composant seul, ton programme a son propre <code>setup()</code> et son propre <code>loop()</code>. À l'assemblage, garde les fonctions et déplace le contenu du <code>setup()</code> dans le fichier principal. Sinon, le logiciel affiche une erreur.</li><li><strong>Un long <code>delay()</code>.</strong> Pendant cette attente, le système ne voit pas la porte s'ouvrir.</li></ul>")),
 ("toi", "À toi : ton organigramme",
  "<p>Remplis les <strong>cinq colonnes</strong>. Ton organigramme se dessine sous le tableau.</p>" + '<div class="orga-moi" data-cle="arduino-esp32"></div>'),
 ("questions", "Avant de continuer, demande-toi",
  "<ul><li>Est-ce que chaque fonction de mon cahier des charges est dans un service ?</li><li>Est-ce que chaque composant est testé seul avant l'assemblage ?</li><li>Est-ce que chaque flèche veut dire « j'ai besoin de ce résultat » ?</li><li>Est-ce que j'ai mis en parallèle tout ce qui peut l'être ?</li><li>Est-ce que chaque service dit ce qu'il donne, et ce que cela représente ?</li><li>Est-ce que quelqu'un d'autre comprend mon organigramme sans moi ?</li></ul><p><strong>Ensuite</strong> : ajoute le temps, les personnes et les ressources dans ton <a href=\"Plan-d-action.html\">plan d'action</a>.</p>"),
])

COLS = [("Ordre", 7), ("Service", 14), ("Tâche", 19), ("Séance", 9), ("Qui ?", 12), ("Ressources", 17), ("Finie quand…", 22)]
page("Plan-d-action.html", "Plan d'action : organiser la création", "La suite de l'exemple de Koffi", [
 ("but", "De l'organigramme au plan",
  "<p>Ton <a href=\"Organigramme-de-creation.html\">organigramme de création</a> dit quoi faire et dans quel ordre. Le plan d'action reprend <strong>les mêmes services et les mêmes tâches</strong>. Il ajoute ce qu'il faut pour les réaliser.</p>"
  + tab([("Colonne", 24), ("Ce que tu écris", 76)], [
    ("<strong>Ordre</strong>", "La place du service dans l'organigramme. Deux services en parallèle ont le même numéro."),
    ("<strong>Service, tâche</strong>", "Les mêmes noms que dans l'organigramme, une tâche par ligne."),
    ("<strong>Séance</strong>", "Quand tu fais la tâche."),
    ("<strong>Qui ?</strong>", "La personne responsable. Si tu travailles seul, laisse cette colonne vide."),
    ("<strong>Ressources</strong>", "Les composants, les outils et les fichiers nécessaires."),
    ("<strong>Finie quand…</strong>", "Le résultat qui prouve que la tâche est finie.")], 480)
  + encadre("retenir", "La règle", "<p>Une autre équipe doit pouvoir créer ton système en suivant seulement ton plan.</p>")),
 ("exemple", "Le plan d'action pour Koffi", "<p>L'équipe a quatre élèves et trois cartes.</p>" + tab(COLS, [(f'<strong>{l[0]}</strong>',) + l[1:] for l in PLAN], 735).replace('class="tab"', 'class="tab plan"')
  + encadre("commentaire", "À remarquer", "<ul><li>Aux séances 2 et 3, quatre services avancent en même temps. Il faut donc une carte par service qui programme : <strong>trois cartes</strong>. Avec une seule carte, utilise le simulateur ou fais les services l'un après l'autre.</li><li>Le boîtier peut prendre une séance de plus sans retarder les autres : personne ne l'attend avant la séance 7.</li><li>Si le service 3, la mesure du climatiseur, prend du retard, l'alerte <strong>et</strong> le coût attendent. C'est le service à surveiller.</li><li>« Finie quand… » donne un résultat que l'on voit ou que l'on mesure, jamais « quand ça marche ».</li></ul>")),
 ("toi", "À toi : ton plan d'action",
  "<p>Reprends d'abord tes services et tes tâches avec le bouton. Complète ensuite les colonnes <strong>Séance</strong>, <strong>Qui ?</strong>, <strong>Ressources</strong> et <strong>Finie quand…</strong></p>" + '<div class="plan-moi" data-cle="arduino-esp32"></div>'),
 ("questions", "Avant de continuer, demande-toi",
  "<ul><li>Est-ce que toutes les tâches de mon organigramme sont dans mon plan ?</li><li>Est-ce que l'ordre respecte les flèches de mon organigramme ?</li><li>Est-ce que deux services en parallèle ont besoin du même matériel au même moment ?</li><li>Est-ce que tous les composants sont disponibles, et leur prix respecte-t-il mon budget ?</li><li>Est-ce que j'ai prévu du temps pour tester et pour corriger ?</li><li>Est-ce que chaque tâche a un résultat que je peux vérifier ?</li></ul><p><strong>Ensuite</strong> : crée ton système en suivant ton plan. Si tu changes quelque chose, note quoi et pourquoi.</p>"),
])
