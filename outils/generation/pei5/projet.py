"""Génère Projet-A à Projet-D et L-exemple-suivi (cours Arduino, Le projet). Régénère aussi les pages de methode.py.
Lancer depuis fr/pei5/arduino-esp32 : python3 ../../../outils/generation/pei5/projet.py
Descripteurs : guide de design, 5e année, dits avec des mots plus simples ('' : niveau non décrit par le guide)."""
from methode import page, tab, encadre, koffi

EVAL = {
"A.i": ["indique qu'il y a un problème à résoudre pour une personne précise.", "résume le problème et le besoin d'une solution pour cette personne.", "explique le problème et le besoin d'une solution pour cette personne.", "explique et justifie le problème et le besoin d'une solution pour cette personne."],
"A.ii": ["", "résume, avec de l'aide, un plan avec des recherches primaires et secondaires.", "construit, avec de l'aide, un plan qui classe les recherches primaires et secondaires par priorité.", "construit seul un plan détaillé, qui classe les recherches primaires et secondaires par priorité."],
"A.iii": ["", "analyse un produit existant qui peut l'inspirer.", "analyse plusieurs produits existants qui peuvent l'inspirer.", "analyse en détail plusieurs produits existants qui peuvent l'inspirer."],
"A.iv": ["écrit un énoncé simple, qui indique ce que la recherche a trouvé.", "écrit un énoncé qui résume l'analyse de ses recherches.", "écrit un énoncé qui explique l'analyse de ses recherches.", "écrit un énoncé détaillé, qui récapitule l'analyse de ses recherches."],
"B.i": ["énumère quelques points simples pour son système.", "énumère quelques critères de réussite.", "écrit un cahier des charges qui résume les critères de réussite.", "écrit un cahier des charges détaillé, qui explique les critères de réussite à partir de ses recherches."],
"B.ii": ["présente une idée que les autres peuvent comprendre.", "présente quelques idées réalisables, avec un croquis ou des annotations.", "développe plusieurs idées réalisables, avec des croquis et des annotations.", "développe plusieurs idées réalisables, avec des annotations détaillées que les autres comprennent bien."],
"B.iii": ["", "justifie son choix en citant le cahier des charges.", "présente l'idée retenue et justifie son choix avec le cahier des charges.", "présente l'idée retenue et justifie pleinement son choix, avec un regard critique et des références détaillées au cahier des charges."],
"B.iv": ["fait un organigramme incomplet.", "fait un organigramme, ou liste ce que chaque service doit faire.", "fait un organigramme précis et liste ce que chaque service doit faire.", "fait un organigramme précis et détaillé, et résume ce que chaque service fait et donne aux autres."],
"C.i": ["", "écrit un plan avec quelques détails, que les autres ont du mal à suivre.", "écrit un plan logique, avec le temps et les ressources, que les autres peuvent suivre.", "écrit un plan détaillé et logique, qui utilise bien le temps et les ressources, et que les autres peuvent suivre."],
"C.ii": ["montre des compétences techniques de base.", "montre des compétences techniques satisfaisantes.", "montre de bonnes compétences techniques.", "montre d'excellentes compétences techniques."],
"C.iii": ["crée un système qui marche mal, présenté de façon incomplète.", "crée un système qui marche en partie, présenté de façon convenable.", "crée un système qui marche comme prévu, bien présenté.", "suit son plan et crée un système qui marche comme prévu, bien présenté."],
"C.iv": ["", "résume les changements faits à la conception et au plan.", "décrit les changements faits à la conception et au plan.", "justifie pleinement les changements faits à la conception et au plan."],
"D.i": ["prépare un test pour savoir si le système marche.", "prépare un test adapté, qui donne des données.", "prépare des tests adaptés, qui donnent des données.", "prépare des tests détaillés et adaptés, qui donnent des données."],
"D.ii": ["indique si le système est une réussite.", "résume la réussite du système par rapport au cahier des charges, avec des tests.", "explique la réussite du système par rapport au cahier des charges, avec des tests.", "évalue avec un regard critique la réussite du système par rapport au cahier des charges, avec des tests faits en vraie situation."],
"D.iii": ["", "résume comment le système pourrait être amélioré.", "décrit comment le système pourrait être amélioré.", "explique comment le système pourrait être amélioré."],
"D.iv": ["", "résume les effets du système sur son client.", "explique, avec de l'aide, les effets du système sur son client.", "explique les effets du système sur son client."]}

STYLE = '''<style>
.cah{border:2px solid #0E4A42;border-left-width:12px;padding:12px 16px 6px;margin:18px 0;background:#fff}
.cah>.titre{margin:0 0 6px;font-weight:700;color:#0E4A42}.cah h3{margin:14px 0 6px}
.cah .tab{margin:0 0 14px}.cah .vide table{min-width:560px}.cah .vide td{height:2.7em;background:#fff!important}.cah .vide td:first-child{font-weight:700}
.imp{font:inherit;font-weight:700;min-height:44px;padding:8px 16px;border:2px solid #0E4A42;background:#fff;color:#0E4A42;cursor:pointer;margin:0 0 10px}.imp:hover{background:#E3ECE7}
.ev{border:1.5px solid var(--line);margin:14px 0 0}.ev summary{min-height:44px;padding:10px 14px;font-weight:700;cursor:pointer}.ev>div{padding:0 14px 14px}
.niv{display:grid;gap:8px}.niv button,.niv p{display:grid;grid-template-columns:52px minmax(0,1fr);gap:10px;text-align:left;font:inherit;color:#14211E;background:#fff;border:1.5px solid #0E4A42;padding:9px 12px;margin:0;max-width:none}
.niv button{cursor:pointer;min-height:44px}.niv button[aria-pressed=true]{background:#0E4A42;color:#fff}.niv p{border:1px dashed #7C8A85;color:#4B5A55}
.ou{font-size:.95rem}.fil{border-left:4px solid #1E7F46;margin:14px 0;padding:2px 0 2px 16px}
@media(max-width:700px){.cah{padding:10px 10px 4px}}
@media print{.cah tr{break-inside:avoid}.imp,.ev{display:none}.cah .vide table{min-width:0}.cah .vide td{height:14mm}
body.une .board,body.une nav.rail,body.une footer,body.une main>section:not(.impr1),body.une .impr1>:not(.cah):not(h2){display:none!important}body.une .page{display:block;padding:0;margin:0;max-width:none}}
</style>'''
SCRIPT = '''<script>
document.querySelectorAll(".imp").forEach(function(b){b.onclick=function(){var s=b.closest("section");s.classList.add("impr1");document.body.classList.add("une");print()}});
addEventListener("afterprint",function(){document.body.classList.remove("une");document.querySelectorAll(".impr1").forEach(function(s){s.classList.remove("impr1")})});
document.querySelectorAll(".niv").forEach(function(d){var c="arduino-eval-"+d.dataset.a,v=null,o=d.closest(".ev").querySelector(".choix");try{v=localStorage.getItem(c)}catch(e){}
function m(){d.querySelectorAll("button").forEach(function(b){b.setAttribute("aria-pressed",b.dataset.v===v)});o.textContent=v?" : niveau "+v:""}m();
d.onclick=function(e){var b=e.target.closest("button");if(!b)return;v=v===b.dataset.v?null:b.dataset.v;try{v?localStorage.setItem(c,v):localStorage.removeItem(c)}catch(e){}m()}});
</script>'''

def ol(*x): return "<ol>" + "".join(f"<li>{i}</li>" for i in x) + "</ol>"
def vide(titre, cols, n=3, prem=None):
    "Un tableau à recopier : colonnes (nom, largeur, aide) et lignes vides."
    L = prem or [""] * n
    return (f"<h3>{titre}</h3>" if titre else "") + '<div class="tab vide"><table><colgroup>' + "".join(f'<col style="width:{w}%">' for _, w in cols) + "</colgroup><thead><tr>" + "".join(f"<th>{c}</th>" for c, _ in cols) + "</tr></thead><tbody>" + "".join(f"<tr><td>{p}</td>" + "<td></td>" * (len(cols) - 1) + "</tr>" for p in L) + "</tbody></table></div>"
def cahier(html, imp=True):
    return '<div class="cah"><p class="titre">✎ À écrire dans ton cahier</p>' + html + "</div>" + ('<button class="imp" type="button">Imprimer les tableaux vides</button>' if imp else "")
def phrases(*x): return "<ul>" + "".join(f"<li>{i}</li>" for i in x) + "</ul>"
def asp(k, titre, but, methode, etapes, corps):
    n = "".join(f'<button type="button" data-v="{v}" aria-pressed="false"><b>{v}</b><span>L\'élève {EVAL[k][i]}</span></button>' if EVAL[k][i] else f"<p><b>{v}</b><span>Le guide ne décrit pas ce niveau pour {k}. Ton travail reste à commencer ou à compléter.</span></p>" for i, v in enumerate(("1-2", "3-4", "5-6", "7-8")))
    ou = f'<p class="ou"><strong>La méthode :</strong> {methode}</p>' if methode else ""
    return (k.replace(".", "-").lower(), f"{k} · {titre}", f"<p>{but}</p>{ou}<h3>Ce que tu fais</h3>{etapes}{corps}"
      f'<details class="ev"><summary>Évalue ton {k}<span class="choix"></span></summary><div><p>Choisis le niveau qui décrit ton travail aujourd\'hui. Relis ensuite la phrase du niveau au-dessus : elle te dit quoi améliorer.</p><div class="niv" data-a="{k}">{n}</div></div></details>')
def lien(f, t): return f'<a href="{f}.html">{t}</a>'
def projet(f, t, d, s, script=""): page(f, t, d, s, SCRIPT + script, pied="", plus=STYLE, rub="Le projet")
CAH = encadre("retenir", "Où écrire ?", "<p>Tu écris dans ton cahier ou sur un autre support, pas sur cette page. Recopie les colonnes de chaque tableau, ou imprime les tableaux vides.</p>")
ORG = '<link rel="stylesheet" href="../../../commun/organigramme.css"><script src="../../../commun/organigramme.js"></script>'

projet("Projet-A", "A · Rechercher et analyser", "Comprendre un vrai problème, puis dire ce que tu vas créer.", [
 asp("A.i", "Le problème et le besoin", "Montre un vrai problème : quelque chose qui ne va pas, pour une personne précise. Cette personne est ton client.", lien("Enonce-du-projet", "Justifier le besoin"),
  ol("Choisis ton client. C'est une vraie personne, que tu peux rencontrer.", "Observe ce qui ne va pas, avec le lieu et le moment.", "Trouve une preuve : une mesure, une observation ou un document.", "Écris le problème, puis le besoin."),
  CAH + cahier(vide("Mon problème", [("Question", 40), ("Ma réponse", 60)], prem=["Qui a le problème ?", "Quel est le problème, et d'où vient-il ?", "Quelle preuve ai-je ?", "Quelle est la conséquence pour cette personne ?", "Pourquoi faut-il un système ?"]) + "<h3>Mon paragraphe</h3>" + phrases("Mon client est… Son problème est…", "Je le sais parce que…", "À cause de cela, …", "Mon client a besoin de…"))),
 asp("A.ii", "Le plan de recherche", "Prépare tes recherches avant de commencer. Tu y trouveras aussi tes fonctions.", lien("Plan-de-recherche", "Le plan de recherche") + ", puis " + lien("Fonctions-et-sous-systemes", "Fonctions et sous-systèmes"),
  ol("Remplis ton plan de départ : besoins, ergonomie, sécurité, énergie, budget, produits existants.", "Cherche les besoins de ton client et classe-les.", "Cherche des fonctions, puis garde F1, F2 et F3 au maximum.", "Ajoute une ligne de recherche pour chaque fonction.", "Écris le résultat de <strong>chaque</strong> recherche.", "Raconte une journée de ton client, puis fais-la relire."),
  cahier(vide("1. Mon plan de recherche", [("No", 6), ("Sur quoi chercher ?", 24), ("Type et numéro (RP-1, RS-1…)", 17), ("Pourquoi ? Sans cette réponse, je ne peux pas…", 29), ("Priorité (1, 2 ou 3)", 11), ("Date", 13)], 5)
   + vide("2. Mes fonctions", [("Fonction", 28), ("Besoin important ?", 24), ("Faisable en 5 V ?", 24), ("Sans danger ?", 24)], prem=["F1", "F2", "F3"])
   + vide("3. Mes résultats", [("Recherche", 16), ("Ce que j'ai appris", 42), ("Ce que je dois faire", 42)], 5)
   + vide("4. La journée de mon client", [("Moment", 13), ("Mon client", 33), ("Le système", 37), ("Fonctions", 17)], 5))),
 asp("A.iii", "Les produits existants", "Regarde ce qui existe déjà. Chaque produit t'apprend quelque chose pour ta solution.", lien("Enonce-du-projet", "Comparer des produits"),
  ol("Choisis trois produits différents.", "Compare-les avec la même grille.", "Écris ce que tu retiens de chacun.", "Écris ce que ta solution doit respecter. S'il n'y a rien à dire, écris RAS (rien à signaler)."),
  cahier(vide("1. Mes trois produits", [("Ma grille", 28), ("Produit 1", 24), ("Produit 2", 24), ("Produit 3", 24)], prem=["Ce qu'il fait", "Répond à F1, F2, F3 ?", "Ergonomie", "Énergie et sécurité", "Prix et source", "Limite pour mon client", "Ce que je retiens"])
   + vide("2. Ce que ma solution doit respecter", [("Domaine", 22), ("Ma solution doit…", 39), ("Parce que…", 39)], prem=["Énergie", "Capteurs", "Actions et affichage", "Place", "Sécurité", "Budget"]))),
 asp("A.iv", "L'énoncé du projet", "Résume ta recherche, puis dis ce que tu vas créer. Ne nomme encore aucun composant.", lien("Enonce-du-projet", "Écrire l'énoncé"),
  ol("Relis A.i, tes résultats et ton analyse des produits.", "Écris les quatre parties avec tes propres mots.", "Après chaque information, note le numéro de la recherche entre crochets : [RP-1].", "Fais lire ton énoncé à quelqu'un qui ne connaît pas ton projet."),
  cahier("<h3>Mon énoncé</h3>" + phrases("<strong>Pour qui et pourquoi.</strong> …", "<strong>Ce que ma recherche m'a appris.</strong> …", "<strong>Ce que les produits m'ont appris.</strong> …", "<strong>Ce que je vais créer.</strong> Un système qui… (F1), … (F2) et … (F3)."), False)),
])

C5 = [("Repère", 18), ("Contrainte : … doit …", 34), ("Niveau exigé", 23), ("Test", 25)]
projet("Projet-B", "B · Développer des idées", "Écrire tes contraintes, chercher plusieurs idées, choisir, puis découper le travail.", [
 asp("B.i", "Le cahier des charges", "Écris ce que ton système doit réussir, sous-système par sous-système. C'est avec ces tableaux que tu testeras ton système à la fin.", lien("Cahier-des-charges", "Le cahier des charges"),
  ol("Remplis la fiche du projet.", "Écris la fonction principale de chaque sous-système.", "Fais une pieuvre par sous-système.", "Remplis les cinq tableaux.", "Sous chaque tableau, justifie tes niveaux."),
  cahier(vide("La fiche du projet", [("À remplir", 34), ("Ma réponse", 66)], prem=["Nom du projet", "Pour qui ?", "Besoin", "Fonctions F1, F2, F3", "Lieu"])
   + vide("Tableau 1 : Alimentation", C5, prem=["1.1", "1.2"]) + vide("Tableau 2 : Capteurs", C5, prem=["2.1", "2.2"]) + vide("Tableau 3 : Traitement et communication", C5, prem=["3.1", "3.2", "3.3"])
   + vide("Tableau 4 : Boîtier", C5, prem=["4.1", "4.2", "4.3"]) + vide("Tableau 5 : L'ensemble", C5, prem=["E.1 budget", "E.2 sécurité", "E.3 test global", "E.4 besoin"])
   + "<p>Ajoute des lignes si tu en as besoin. Sous chaque tableau, écris : « J'ai choisi ces niveaux parce que… »</p>")),
 asp("B.ii", "Les idées", "Dessine au moins deux idées vraiment différentes. Montre sur chaque dessin où tu réponds à tes contraintes.", lien("Idees", "Les idées"),
  ol("Cherche au moins deux solutions pour chaque travail.", "Pour chaque idée, dessine le croquis, la vue en coupe et l'algorithme.", "Colle le numéro de la contrainte sur la pièce qui y répond. Une pastille de couleur montre le sous-système.", "Sous chaque croquis, explique chaque repère."),
  cahier(vide("1. Mes composants", [("Travail à faire", 28), ("Solution possible 1", 24), ("Solution possible 2", 24), ("Repères à vérifier", 24)], 4)
   + "<h3>2. Mon idée A, puis mon idée B</h3>" + phrases("Le croquis, avec le nom des pièces, les câbles et les repères.", "La vue en coupe du boîtier, avec les dimensions en cm.", "L'algorithme, avec « Si… alors… sinon… ».")
   + vide("Sous chaque croquis", [("Repère", 24), ("Comment mon idée y répond", 76)], 6))),
 asp("B.iii", "L'idée retenue", "Compare tes idées avec tes contraintes, puis justifie ton choix.", lien("Idees", "Comparer et choisir"),
  ol("Compare tes idées, repère par repère.", "Demande l'avis de ton client.", "Redessine l'idée choisie au propre, avec ses annotations.", "Justifie ton choix. Dis aussi ce qui reste à améliorer."),
  cahier(vide("1. Ma comparaison", [("Repère", 24), ("Idée A : oui ou non, parce que…", 38), ("Idée B : oui ou non, parce que…", 38)], 5) + "<h3>2. Mon choix</h3>" + phrases("Je choisis l'idée… parce qu'elle répond à… (repères).", "Je n'ai pas gardé l'idée… parce que…", "Mon client en pense que…", "Le point faible de mon idée est…"))),
 asp("B.iv", "L'organigramme de création", "Découpe ton travail en services. Montre lesquels se suivent et lesquels avancent en même temps.", lien("Organigramme-de-creation", "L'organigramme de création"),
  ol("Liste les parties de ton idée, puis remplis les cinq colonnes ci-dessous.", "Vérifie le dessin : il se fait tout seul sous le tableau.", "Recopie ton organigramme dans ton cahier.", "Dessine les plans précis : le schéma de branchement, le boîtier en cm et l'algorithme.", "Ne note ni le temps ni les personnes : ils viennent en C.i."),
  '<h3>Dessine ton organigramme ici</h3><div class="orga-moi" data-cle="arduino-esp32"></div>' + cahier(phrases("Mon organigramme de création.", "Mon schéma de branchement : chaque composant, chaque broche, chaque fil.", "Mon dessin du boîtier, avec les dimensions.", "Mon algorithme."), False)),
], ORG)

projet("Projet-C", "C · Créer la solution", "Organiser le travail, tester chaque pièce, assembler, et noter les changements.", [
 asp("C.i", "Le plan d'action", "Reprends les services de ton organigramme. Ajoute le temps, les personnes et les ressources.", lien("Plan-d-action", "Le plan d'action"),
  ol("Reprends tes services avec le bouton.", "Complète la séance, la personne, les ressources et « Finie quand… ».", "Fais relire : une autre équipe doit pouvoir suivre ton plan.", "Recopie ou imprime ton plan pour ton cahier."),
  '<h3>Prépare ton plan ici</h3><div class="plan-moi" data-cle="arduino-esp32"></div>'),
 asp("C.ii", "Les compétences techniques", "Montre que tu sais utiliser chaque composant et chaque outil.", lien("Preparer-ton-atelier", "Préparer son atelier") + ", " + lien("Atelier-Arduino-ESP32", "La carte et le programme") + ", " + lien("Apprivoiser-un-composant", "Apprivoiser un composant"),
  ol("Teste chaque composant <strong>seul</strong>, avec un petit programme.", "Note ce que tu as branché, ce que tu as vu et ce que tu as corrigé.", "Réunis ensuite les fichiers, un par un. Teste après chaque ajout."),
  encadre("erreur", "Sécurité", "<p>Ton système marche en 5 V au plus. Débranche la carte avant de changer un fil. Ne branche jamais ton montage sur le secteur, et montre-le à ton enseignant avant l'essai.</p>")
  + cahier(vide("Mes essais", [("Composant", 20), ("Broches", 16), ("Ce que je veux vérifier", 22), ("Ce qui s'est passé", 21), ("Ce que j'ai corrigé", 21)], 4) + "<p>Ajoute une photo de chaque montage et une capture du programme.</p>")),
 asp("C.iii", "Le système fini", "Assemble le circuit et le boîtier, puis vérifie que tout marche ensemble.", lien("Organigramme-de-creation", "Réunir les fichiers"),
  ol("Fais marcher F1 du début à la fin, puis F2, puis F3.", "Passe sur l'alimentation prévue, sans l'ordinateur.", "Installe tout dans le boîtier.", "Prends des photos : de face, ouvert, puis installé chez ton client."),
  cahier(vide("Avant de fermer le boîtier", [("À vérifier", 60), ("Oui ou non", 14), ("À corriger", 26)], prem=["F1, F2 et F3 marchent sur le chargeur ou les piles.", "Le programme a un seul setup() et un seul loop().", "Aucun fil ne bouge quand je secoue doucement.", "Les câbles des capteurs passent par leurs ouvertures.", "Je peux rouvrir le boîtier sans le casser.", "Mon enseignant a contrôlé la sécurité."]))),
 asp("C.iv", "Le journal des changements", "Compare ce qui était prévu et ce que tu as fait. Un changement bien justifié n'est pas une faute.", "",
  ol("Écris une ligne à la fin de chaque séance.", "Si tu changes ton idée ou ton plan, écris pourquoi.", "Corrige aussi le dessin ou le plan concerné."),
  cahier(vide("Mon journal", [("Séance", 11), ("Ce qui était prévu", 22), ("Ce que j'ai fait", 22), ("Ce que j'ai changé", 21), ("Pourquoi", 24)], 6))),
], ORG)

projet("Projet-D", "D · Évaluer", "Tester chaque contrainte, dire ce qui est réussi, puis proposer des améliorations.", [
 asp("D.i", "Les tests", "Prépare un test pour chaque contrainte. Tu connais déjà ces tests : ils sont dans ton cahier des charges.", lien("Cahier-des-charges", "Écrire les contraintes"),
  ol("Reprends les cinq tableaux de B.i.", "Pour chaque contrainte, écris comment faire le test, avec quoi, et combien de fois.", "Fais les tests des sous-systèmes 1 à 4, puis ceux de l'ensemble.", "Fais au moins un test avec ton vrai client, sans l'aider."),
  cahier(vide("Mes tests", [("Repère", 15), ("Ce que je fais, étape par étape", 35), ("Matériel", 16), ("Nombre d'essais", 14), ("Réussi si…", 20)], 6))),
 asp("D.ii", "Le bilan", "Dis si chaque contrainte est respectée, et donne la preuve.", "",
  ol("Ajoute à tes cinq tableaux les colonnes « Résultat mesuré » et « Résultat : oui ou non ».", "Écris la preuve : une mesure, une photo ou une phrase de ton client.", "Si le résultat est non, explique pourquoi.", "Termine par une conclusion : ton système répond-il au besoin ?"),
  cahier(vide("Mes résultats", [("Repère", 16), ("Niveau exigé", 20), ("Résultat mesuré", 22), ("Résultat : oui ou non", 16), ("Preuve ou explication", 26)], 6) + "<h3>Ma conclusion</h3>" + phrases("Mon système respecte … contraintes sur …", "Il réussit surtout…, parce que…", "Il ne réussit pas encore…, parce que…"))),
 asp("D.iii", "Les améliorations", "Pars d'un résultat de test, jamais d'une simple envie.", "",
  ol("Reprends les résultats « non », et les remarques de ton client.", "Propose un changement précis pour chacun.", "Dis quel sous-système et quel dessin il faut modifier."),
  cahier(vide("Mes améliorations", [("Résultat ou remarque", 28), ("Ce que je change", 28), ("Sous-système et dessin à modifier", 22), ("Ce que cela apportera", 22)], 3))),
 asp("D.iv", "L'effet sur ton client", "Reviens au problème du début : est-ce que quelque chose a changé pour ton client ?", "",
  ol("Relis ton A.i et ta contrainte E.4 besoin.", "Compare la situation avant et après, avec des chiffres.", "Demande à ton client ce qui a changé pour lui.", "Donne une limite, ou un effet que tu n'attendais pas."),
  cahier(vide("Avant et après", [("Ce que je compare", 34), ("Avant", 22), ("Après", 22), ("Ce que cela montre", 22)], 3) + "<h3>Mon paragraphe</h3>" + phrases("Avant, mon client…", "Maintenant, …, parce que…", "Mais il reste…"))),
])

E1 = lambda k, t, h: (k.replace(".", "-").lower(), f"{k} · {t}", h)
page("L-exemple-suivi.html".replace(".html", ""), "L'exemple suivi", "Suivre une seule contrainte du système de Koffi, de la recherche jusqu'au test.", [
 ("but", "Pourquoi suivre une contrainte ?", "<p>Dans un bon projet, rien n'arrive par hasard. Chaque contrainte vient d'une recherche. Elle se retrouve ensuite dans le dessin, dans le programme et dans un test. On dit que l'on peut la <strong>suivre</strong>.</p><p>Voici le chemin de la contrainte <strong>3.4 rapidité</strong> du système de Koffi. À chaque étape, regarde ce qui vient de l'étape d'avant.</p>"),
 E1("A.i", "Le problème", "<p>Koffi oublie son climatiseur quand il sort. L'appareil marche 2 heures par jour dans une chambre vide. Il y pense, mais <strong>trop tard</strong>.</p>"),
 E1("A.ii", "La recherche", "<p>La question pour F2 : <strong>combien de temps a-t-on pour l'avertir ?</strong> Une recherche primaire, RP-3, consiste à chronométrer 10 sorties. Résultat : il est parti <strong>5 à 8 s</strong> après avoir ouvert la porte.</p>"),
 E1("A.iii", "Les produits", "<p>La mini-alarme de porte sonne dès l'ouverture : c'est assez rapide. Mais elle sonne aussi quand le climatiseur est éteint. L'équipe retient qu'il faut être rapide <strong>et</strong> sonner au bon moment.</p>"),
 E1("B.i", "La contrainte", tab([("Repère", 18), ("Contrainte", 34), ("Niveau exigé", 24), ("Test", 24)], [("3.4 rapidité", "Le système doit avertir Koffi avant qu'il soit parti (F2).", "Moins de 2 s après l'ouverture de la porte", "10 sorties, au chronomètre")]) + "<p>Pourquoi 2 s ? Koffi part au plus tôt après 5 s. Il lui reste donc 3 s pour entendre, comprendre et se retourner.</p>"),
 E1("B.ii", "L'idée", "<p>Sur le croquis, la pastille <strong>3.4</strong> est collée sur le buzzer. Dessous, l'équipe écrit : « Un buzzer sonne dès que la porte s'ouvre. » Dans l'algorithme, cela devient : « Si la porte s'ouvre et si le climatiseur marche, alors sonner. »</p>"),
 E1("B.iv", "L'organigramme", "<p>Cette contrainte est vérifiée par le service <strong>Alerte</strong>. Il attend deux autres services : la porte et la mesure du climatiseur.</p>"),
 E1("C.i", "Le plan d'action", "<p>À la séance 4, l'élève A fait la tâche « Sonner au bon moment ». À la séance 6, toute l'équipe teste F2 avec le système assemblé.</p>"),
 E1("C.iv", "Un changement", "<p>À la séance 6, l'alerte arrive 3 s après l'ouverture. La cause : le programme attendait 3 s avec <code>delay(3000)</code> entre deux mesures. Pendant ce temps, il ne regardait pas la porte.</p><p>L'équipe enlève <code>delay()</code> et compte le temps avec <code>millis()</code>. La carte regarde maintenant la porte sans arrêt. Elle note ce changement dans son journal, avec la raison.</p>"),
 E1("D.i", "Le test", "<p>Koffi sort 10 fois, climatiseur allumé. Un camarade démarre le chronomètre quand la porte s'ouvre et l'arrête quand le buzzer sonne.</p>"),
 E1("D.ii", "Le résultat", tab([("Repère", 18), ("Niveau exigé", 24), ("Résultat mesuré", 34), ("Résultat : oui ou non", 24)], [("3.4 rapidité", "Moins de 2 s", "Moins de 1 s, 10 fois sur 10", "<strong>Oui</strong>")]) + "<p>La boucle est fermée : le test répond à la question posée dans la recherche.</p>"),
 ("toi", "À toi de vérifier", "<p>Choisis une de tes contraintes. Peux-tu la suivre de la même façon ?</p><ul><li>De quelle recherche vient-elle ?</li><li>Où est son repère sur mon croquis ?</li><li>Quel service la vérifie ?</li><li>Quel test me donne la réponse ?</li></ul><p>S'il manque une réponse, tu sais quelle partie de ton projet compléter.</p>"),
], pied="Koffi, ses chiffres et ses essais sont inventés.", rub="Le projet", plus="<style>main>section{padding-top:16px!important;padding-bottom:12px!important}</style>")
