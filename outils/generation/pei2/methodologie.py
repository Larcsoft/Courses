"""Méthodologie (espace du cours) : de l'idée d'un site à un projet clair et spécifiable.
Depuis fr/pei2/sites-web : python3 ../../../outils/generation/pei2/methodologie.py  → methodologie.html
Demande de l'enseignant (2026-12-04). Exemple fil rouge : Awa et la pâtisserie (autre contexte que celui des élèves)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan, ecrire, tableau

def ch(n, nom, f):
    return f'<a class="hors-sites" href="{f}">chapitre {n}</a><span class="dans-sites">chapitre {n} · {nom}</span>'

def etape(n, ident, menu, titre, question, faire, exemple, piege=""):
    pg = f'<p class="piege">⚠️ {piege}</p>' if piege else ""
    return f'''
  <section id="{ident}" data-menu="{n}. {menu}" class="bloc" aria-labelledby="t-{ident}">
    <p class="etiquette"><i>🧭</i> Étape {n}</p>
    <h2 id="t-{ident}">{titre}</h2>
    <p class="consigne large">❓ {question}</p>
    {faire}
    {pg}
    <details class="ailleurs" open><summary>💡 Exemple d'Awa</summary>{exemple}</details>
  </section>'''

CHAINE = """<ol class="mode-emploi">
<li><b>La structure</b>La carte mentale de mon site.</li>
<li><b>Les contenus</b>Textes, images, vidéos, page par page.</li>
<li><b>Le plan de recherche</b>Un tableau, chaque ligne numérotée.</li>
<li><b>La hiérarchie</b>Principale ou secondaire, un rang, une justification.</li>
<li><b>Les résultats</b>Sous le tableau, avec les sources.</li>
</ol>"""

E = []
PLAN = tableau(["N°","Ma question","Pour quelle page","Texte, image ou vidéo ?","Principale ou secondaire","Rang","Où chercher"], [["1","…","…","…","…","…","…"],["2","…","…","…","…","…","…"],["3","…","…","…","…","…","…"]], classe="journal plan-vide")
E.append(etape(1, "structure", "La structure", "La structure : la carte mentale de mon site",
  "Je commence par le début : la structure de mon site.",
  f"<p><strong>Dessine</strong> la carte mentale de ton site. Au centre, le nom du site. Autour, une branche par page : 🏠 Accueil, 🎨 Ma passion, 🤝 Nos règles, 💛 Messages, et l'encadré 🆘 « Besoin d'aide ? ». Au bout de chaque branche, <strong>énumère</strong> ce que la page doit contenir ({ch(1,'Un site web','01-site-web.html')}, {ch(6,'Plusieurs pages','06-plusieurs-pages.html')}).</p>",
  "<p>Au centre : « Les petits pâtissiers ». Ma passion → 3 recettes faciles, les erreurs fréquentes, une vidéo de technique. Nos règles → 3 règles, le bouton signaler. Messages → les encouragements. Besoin d'aide → à qui parler au collège.</p>"))
E.append(etape(2, "contenus", "Les contenus", "Les contenus à rechercher, page par page",
  "Pour remplir chaque page de ma carte mentale, qu'est-ce qu'il me manque ?",
  "<p>Pour chaque branche, <strong>énumère</strong> ce qu'il te faut et écris <strong>une question de recherche</strong> :</p><ul><li>📝 des <strong>textes</strong> : informations, règles, conseils, chiffres ;</li><li>🖼️ des <strong>images</strong> : les tiennes, ou libres de droits avec leur auteur ;</li><li>🎬 des <strong>vidéos</strong> : un lien, le nom de la chaîne, l'autorisation de l'utiliser.</li></ul><p>Ajoute une <strong>petite enquête</strong> (3 questions à 5 membres de ta communauté) et l'analyse de <strong>sites qui existent</strong>.</p>",
  "<p>Page Ma passion : « Quelles sont les 3 erreurs les plus fréquentes des débutants en pâtisserie ? » (texte), « Quelle vidéo montre bien comment monter des blancs en neige ? » (vidéo).</p>"))
E.append(etape(3, "plan", "Le plan de recherche", "Le plan de recherche : le tableau numéroté",
  "Où vais-je chercher chaque réponse ?",
  PLAN + f"<p><strong>Numérote</strong> chaque ligne. Pour « où chercher », pense aux 4 sources du {ch(10,'Recherche','10-recherche.html')} : un organisme sérieux, une petite enquête, une personne du collège, un site qui existe.</p>",
  "<p>Ligne 1 : « Que vivent les débutants quand ils postent un essai raté ? » · Accueil · texte · principale · rang 1 · enquête auprès de 5 élèves.</p>"))
E.append(etape(4, "hierarchie", "La hiérarchie", "La hiérarchie : classer mes recherches par ordre de priorité",
  "Sans quelle réponse mon site ne peut-il pas exister ?",
  "<ul><li><strong>Identifie</strong> chaque recherche : <strong>principale</strong> (sans elle, mon site ne peut pas exister ou ne protège pas) ou <strong>secondaire</strong> (elle améliore mon site).</li><li><strong>Classe</strong> toutes tes recherches de la plus importante (rang 1) à la moins importante : les principales d'abord.</li><li><strong>Justifie</strong> le rang 1 et le dernier rang.</li></ul>",
  "<p>« La recherche n° 1 est au rang 1 : sans elle, je ne sais pas de quoi protéger mes clients. La recherche sur les couleurs est au dernier rang : elle rend le site agréable, mais ne protège personne. »</p>"))
E.append(etape(5, "resultats", "Les résultats", "Mes résultats, sous le tableau",
  "Qu'est-ce que j'ai trouvé, et d'où ça vient ?",
  "<p>Pour chaque numéro du tableau, dans l'ordre des rangs, <strong>présente</strong> ce que tu as trouvé : le texte résumé avec tes mots, l'image collée, le lien de la vidéo, et <strong>la source</strong> (nom, année). Tout va dans ton <strong>fascicule</strong>.</p>",
  "<p>« Résultat n° 1 : 4 élèves sur 5 n'ont jamais posté un essai raté, par peur des moqueries. Source : mon enquête, 5 élèves de 5e, novembre 2026. »</p>",
  piege="<strong>Le tableau ne suffit pas.</strong> Un plan sans résultats n'est pas une recherche : chaque ligne numérotée doit avoir son résultat."))

contenu = f'''
  <section id="commencer" data-menu="Pour commencer" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>🧭</i> Méthodologie</p>
    <h2 id="t-accroche">J'ai l'idée d'un site à faire sur un sujet</h2>
    <p class="consigne large"><strong>Quelles recherches faire pour transformer cette idée en projet clair et spécifiable ?</strong></p>
    <p class="lead">Tu as une idée de site, sur ta passion, et le problème que ton site doit résoudre. Pour en faire un projet clair et spécifiable, tu dois savoir <strong>quoi rechercher</strong>, dans quel ordre, et comment présenter tes résultats. Suis les 5 étapes dans l'ordre.</p>
    <p class="consigne large">❓ Pour faire un site simple en HTML, que dois-je rechercher ?</p>
  </section>

  <section id="essentiel" data-menu="L'essentiel" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> L'essentiel</p>
    <h2 id="t-essentiel">Mon plan de recherche, en 5 étapes</h2>
    {CHAINE}
    <p>L'exemple d'Awa parle de pâtisserie : son sujet n'est pas le tien. Regarde <strong>comment</strong> elle fait, puis fais-le avec ta passion.</p>
  </section>
{"".join(E)}

  <section id="a-ecrire" data-menu="Dans mon fascicule" class="bloc" aria-labelledby="t-ecrire">
    <p class="etiquette"><i>📦</i> Dans mon fascicule</p>
    <h2 id="t-ecrire">Ce que je garde</h2>
    <ul>
      <li>La carte mentale de mon site, le tableau numéroté et hiérarchisé, et <strong>tous mes résultats</strong> avec leurs sources.</li>
      <li>Ma hiérarchie justifiée : le rang 1 et le dernier rang.</li>
    </ul>
  </section>
{bilan([
    "commencer par la structure de mon site (carte mentale) ;",
    "chercher les textes, images et vidéos de chaque page ;",
    "numéroter mon plan de recherche ;",
    "hiérarchiser mes recherches : principale ou secondaire, rang, justification ;",
    "présenter tous mes résultats sous le tableau, avec leurs sources."
  ], "le tableau ne suffit pas : une recherche, c'est un résultat, avec sa source.")}
'''

ecrire("methodologie.html", page("Méthodologie · Le plan de recherche", "Méthodologie : <span>le plan de recherche</span>",
    "méthodologie", contenu, partie="cours", css_extra=("boite-composants.css",),
    style="""table.plan-vide td{height:2.4em;color:var(--muted)}
.passions{display:flex;flex-wrap:wrap;gap:8px;list-style:none;padding:0;margin:0}
.passions li{background:var(--paper);border-radius:999px;padding:4px 12px;font-size:.95rem}
.familles{display:grid;gap:8px;margin:8px 0}
.familles details{background:#fff;box-shadow:var(--ombre);border-radius:10px;padding:8px 14px}
.familles summary{cursor:pointer;font-weight:700}
.familles ul{margin:6px 0 2px}"""))
