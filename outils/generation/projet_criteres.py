"""Pages Projet découpées : une page d'accueil + une page par critère (A, B, C, D).
Module commun aux unités PEI 3 et PEI 4 (outils/generation/pei3/projet.py, outils/generation/pei4/projet.py).

Chaque page critère contient : ce qu'on regarde pour noter, un pas à pas expliqué (avec modèles à recopier),
un exemple complet dans un AUTRE contexte que le projet (pour éviter le recopiage), un petit exercice,
les diapositives du portfolio, la checklist et les rappels du cours. Rien n'est enregistré."""
import re

STYLE = """
.rail{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:14px 18px;margin:0 0 6px}
.rail ol{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(112px,1fr));gap:8px}
.rail li{position:relative;padding:44px 10px 8px 10px;font-size:.92rem;border-radius:10px;background:var(--paper)}
.rail li b.n{position:absolute;left:10px;top:8px;width:30px;height:30px;border-radius:50%;background:#204394;color:#fff;display:grid;place-items:center;font-weight:700}
.rail li[aria-current]{outline:3px solid var(--accent);background:var(--accent-soft)}
.rail a,.rail span.dans-sites{font-weight:700;color:inherit;text-decoration:none;display:block}
.rail small{display:block;color:var(--muted);font-weight:400}
.objectifs{width:100%;border-collapse:collapse;background:#fff;box-shadow:var(--ombre);border-radius:var(--r);overflow:hidden;font-size:.96rem}
.objectifs th,.objectifs td{padding:10px 12px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
.objectifs th{background:#204394;color:#fff}
.objectifs td:first-child{font-family:"Roboto Mono",monospace;font-weight:700;white-space:nowrap}
.pas{list-style:none;margin:0;padding:0;display:grid;gap:14px;counter-reset:p}
.pas>li{counter-increment:p;background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:14px 18px 14px 62px;position:relative;display:grid;gap:8px}
.pas>li::before{content:counter(p);position:absolute;left:16px;top:14px;width:32px;height:32px;border-radius:50%;background:var(--accent);color:#fff;display:grid;place-items:center;font-weight:700}
.pas h3{margin:0}
.passions{display:flex;flex-wrap:wrap;gap:8px;list-style:none;padding:0;margin:0}
.passions li{background:var(--paper);border-radius:999px;padding:4px 12px;font-size:.95rem}
.question-cle{background:var(--accent-soft);border-left:5px solid var(--accent);border-radius:8px;padding:10px 14px;font-size:1.08rem}
.familles{display:grid;gap:8px}
.familles details{background:#fff;box-shadow:var(--ombre);border-radius:10px;padding:8px 14px}
.familles summary{cursor:pointer;font-weight:700}
.familles ul{margin:6px 0 2px}
.methode{background:#EEF1F8;border-left:5px solid #204394;border-radius:8px;padding:8px 12px}
.consigne{display:grid;gap:10px;margin:0;padding-left:1.3em}
.consigne ul{margin:4px 0 0}
.attendu{background:#EEF6EF;border-left:5px solid #2E8B57;border-radius:8px;padding:8px 12px}
.attendu h3{margin:0 0 4px;font-size:1rem}
.attendu p{margin:0}
.pas p{margin:0}
.modele{border:2px dashed var(--line);border-radius:12px;padding:10px 12px;background:var(--paper);display:grid;gap:6px;overflow-x:auto}
.modele .ct{font-family:"Roboto Mono",monospace;font-size:.72rem;letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}
.modele table{border-collapse:collapse;width:100%;background:#fff;font-size:.92rem}
.modele th,.modele td{border:1px solid var(--line);padding:6px 8px;text-align:left;vertical-align:top}
.modele th{background:#EEF1F8}
.modele td.v{height:1.8em}
.piege{font-size:.95rem;background:#EAF6FD;border-left:5px solid #25AAE2;border-radius:8px;padding:8px 12px}
.ailleurs{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:14px 18px;display:grid;gap:10px;border-top:6px solid #0E87B5}
.ailleurs .contexte{background:#E6F4FA;border-radius:10px;padding:8px 12px;font-size:.95rem}
.ailleurs h3{margin:.4rem 0 0}
.ailleurs table{border-collapse:collapse;width:100%;font-size:.92rem}
.ailleurs th,.ailleurs td{border:1px solid var(--line);padding:6px 8px;text-align:left;vertical-align:top}
.ailleurs th{background:#EEF1F8}
.ailleurs summary{cursor:pointer;font-weight:700;color:#0E5F80}
details.ailleurs{border-top:0;border-left:6px solid #0E87B5}
details.ailleurs[open] summary{margin-bottom:6px}
.officiel{font-size:.92rem;color:var(--muted);font-style:italic;margin:0}
.lettre{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:16px 20px;border-left:6px solid #204394;display:grid;gap:8px}
.lettre p{margin:0}
.lettre .de{font-size:.9rem;color:var(--muted)}
.tache{display:grid;gap:12px}
.arret{display:grid;gap:12px;background:#EAF0FB;border-radius:var(--r);padding:16px 18px;border:2px solid #204394}
.arret>p{margin:0}
.tache>p{margin:0}
.ailleurs pre{background:var(--paper);border-radius:8px;padding:10px 12px;overflow-x:auto;font-size:.88rem;margin:0}
.diapos,.liste-ctrl,.etapes-projet li{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:14px 18px}
.diapos h3,.liste-ctrl h3{margin:0 0 6px}
.diapos ul{margin:0;padding-left:1.3rem;display:grid;gap:6px}
.diapos{border-left:5px solid #25AAE2}
.liste-ctrl{display:grid;gap:8px}
.liste-ctrl label{display:flex;gap:8px;align-items:flex-start}
.liste-ctrl .prog{font-family:"Roboto Mono",monospace;font-size:.85rem;color:var(--muted)}
.liste-ctrl.fini{background:#E5F4EA}
.rappel{font-size:.95rem;color:var(--muted)}
.rappel a{font-weight:600}
.sommative{background:#204394;color:#fff;border-radius:var(--r);padding:14px 18px}
.sommative h3{margin:0 0 4px;color:#fff}
.etapes-projet{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:12px}
.etapes-projet li{display:grid;gap:6px;border-top:6px solid #204394}
.etapes-projet li:nth-child(2){border-top-color:#0E87B5}.etapes-projet li:nth-child(3){border-top-color:#25AAE2}.etapes-projet li:nth-child(4){border-top-color:#2E56AD}
.etapes-projet h3{margin:0}
.etapes-projet ul{margin:0;padding-left:1.2rem;font-size:.95rem}
.etapes-projet a,.etapes-projet .dans-sites{font-weight:700}
#intro .defis{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:10px;margin:0;padding:0;list-style:none}
#intro .defis li{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:10px 14px;font-weight:700;border-top:5px solid var(--accent)}
#intro .defis li:nth-child(3n+2){border-top-color:#0E87B5}#intro .defis li:nth-child(3n){border-top-color:#25AAE2}
.suite-projet{display:flex;flex-wrap:wrap;gap:10px;justify-content:space-between}
.suite-projet a,.suite-projet .dans-sites{background:#204394;color:#fff;border-radius:999px;padding:.45rem 1rem;font-weight:700;text-decoration:none}
.suite-projet .dans-sites{background:transparent;color:#204394;border:2px solid #204394}
/* Pages tournées vers le portfolio (aucune interactivité) */
.mot-consigne{background:#fff;box-shadow:var(--ombre);border-left:6px solid #204394;padding:12px 16px;display:grid;gap:8px}
.mot-consigne h3,.faire h3,.ecrire-fascicule h3,.exemple-methode h3,.aide h3{margin:0;font-size:1.02rem}
.mot-consigne dl{margin:0;display:grid;gap:8px}
.mot-consigne dt{font-weight:700;color:#204394}
.mot-consigne dd{margin:0 0 0 1rem}
.mot-consigne dd p{margin:0 0 4px}
.mot-consigne .methode-mot{font-size:.95rem;color:#1F2937}
.faire{display:grid;gap:8px}
.ecrire-fascicule{background:#EEF6EF;border-left:6px solid #2E8B57;padding:10px 14px;display:grid;gap:4px}
.ecrire-fascicule p{margin:0}
.exemple-methode{background:#fff;box-shadow:var(--ombre);border-left:6px solid #0E87B5;padding:12px 16px;display:grid;gap:10px}
.exemple-methode .contexte{background:#E6F4FA;padding:8px 12px;font-size:.95rem;margin:0}
.exemple-methode .ligne{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,1fr);gap:14px;align-items:start;border-top:1px solid var(--line);padding-top:8px}
.exemple-methode .ligne p{margin:0}
.exemple-methode .note{font-size:.88rem;color:#0E5F80;border-left:3px solid #25AAE2;padding-left:8px}
.exemple-methode .note b{display:block;font-size:.72rem;letter-spacing:.08em;text-transform:uppercase}
.exemple-methode .regle{margin:0;font-weight:600}
@media (max-width:640px){.exemple-methode .ligne{grid-template-columns:1fr}}
.aide{background:#F4F1FA;border:2px dashed #8C7BC0;padding:12px 16px;display:grid;gap:10px}
.aide .bandeau-aide{margin:0;background:#E6E0F4;padding:6px 10px;font-size:.95rem;color:#3E2F73}
.aide .familles-ouvertes{display:grid;gap:6px}
.aide .familles-ouvertes h4{margin:6px 0 0;font-size:.98rem}
.aide .familles-ouvertes ul{margin:2px 0 0}
.aide .modele{background:#fff}
"""

SCRIPT = """
<script>
/* Les checklists comptent les cases cochées (rien n'est enregistré) */
document.querySelectorAll(".liste-ctrl").forEach(function(l){
  var c = l.querySelectorAll("input"), p = l.querySelector(".prog");
  function maj(){ var n = [].filter.call(c, function(x){ return x.checked; }).length;
    p.textContent = n + " / " + c.length; l.classList.toggle("fini", n === c.length); }
  l.addEventListener("change", maj); maj();
});
</script>"""


def lien(fichier, texte, nom_sites):
    """Lien entre pages : vrai lien hors Google Sites, texte « page … » dans Google Sites (mode intégré)."""
    return f'<a class="hors-sites" href="{fichier}">{texte}</a><span class="dans-sites">{nom_sites}</span>'


TEXTES = {
 "fr": dict(lang="fr", prog="PEI", chapitre="chapitre", projet="Projet", accueil="Accueil", page="page", rappel="🔁 Besoin d'un rappel ?",
   rail="Les pages du projet", suivante="Page suivante", checklist="✅ Ma checklist", ouvrir="Ouvrir →",
   tache="Tâche", officiel="Intitulé officiel", mots="Avec mes mots : je suis capable de…",
   client_m="La lettre du client", defi="Le défi", cours_m="Avant de commencer", cours_h="Les cours qui t'aident",
   etapes_m="Les étapes", etapes_h="Quatre étapes, une page chacune", eval_m="Ce qui sera évalué",
   port_m="Mon portfolio", port_h="Un seul document pour tout garder", fil_m="Le fil rouge",
   modele="✍️ Modèle à recopier dans mon portfolio", cycle="du cycle de design :", arret_m="Point d'arrêt",
   arret_e="Point d'arrêt · fin du critère", arret_h="Avant de passer à la suite", diapos="🖼️ Dans mon portfolio (une diapositive par aspect)"),
 "en": dict(lang="en", prog="MYP", chapitre="chapter", projet="Project", accueil="Home", page="page", rappel="🔁 Need a reminder?",
   rail="The project pages", suivante="Next page", checklist="✅ My checklist", ouvrir="Open →",
   tache="Strand", officiel="Official wording", mots="In my own words: I can…",
   client_m="The client's letter", defi="The challenge", cours_m="Before you start", cours_h="The lessons that help you",
   etapes_m="The steps", etapes_h="Four steps, one page each", eval_m="What will be assessed",
   port_m="My portfolio", port_h="One single document to keep everything", fil_m="The common thread",
   modele="✍️ Template to copy into my portfolio", cycle="of the design cycle:", arret_m="Checkpoint",
   arret_e="Checkpoint · end of criterion", arret_h="Before you move on", diapos="🖼️ In my portfolio (one slide per aspect)"),
}

class Unite:
    def __init__(self, *, niveau, titre_unite, deco, css, integre, chapitres, pages, fil_nom, lang="fr"):
        self.t = TEXTES[lang]
        self.niveau, self.titre_unite, self.deco, self.css, self.integre = niveau, titre_unite, deco, css, integre
        self.chapitres = chapitres          # {n: (fichier, nom)}
        self.pages = pages                  # [(fichier, lettre ou "", libellé, sous-titre)]
        self.fil_nom = fil_nom              # libellé des exemples dépliables, ex. « Exemple de Séna et Komi »

    # ---------- briques ----------
    def rappel(self, *nums):
        if not nums: return ""
        l = ", ".join(lien(self.chapitres[n][0], f"{self.t['chapitre']} {n}", f"{self.t['chapitre']} {n} · {self.chapitres[n][1]}") for n in nums)
        return f'<p class="rappel">{self.t["rappel"]} {l}.</p>'

    def nom_page(self, lettre):
        q = "« " if self.t["lang"] == "fr" else "“"; r = " »" if self.t["lang"] == "fr" else "”"
        return f"{self.t['page']} {q}{self.t['projet']} · {lettre or self.t['accueil']}{r}"

    def rail(self, ici):
        lis = []
        for f, lettre, lib, sous in self.pages:
            cur = ' aria-current="page"' if f == ici else ""
            n = lettre or "★"
            lis.append(f'<li{cur}><b class="n">{n}</b>{lien(f, lib, self.nom_page(lettre))}<small>{sous}</small></li>')
        return '<nav class="rail" aria-label="' + self.t["rail"] + '"><ol>' + "".join(lis) + "</ol></nav>"

    def suite(self, ici):
        fs = [p[0] for p in self.pages]; i = fs.index(ici); out = []
        if i > 0:
            p = self.pages[i-1]; out.append(lien(p[0], "← " + p[2], "← " + self.nom_page(p[1])))
        else: out.append("<span></span>")
        if i < len(fs) - 1:
            p = self.pages[i+1]; out.append(lien(p[0], p[2] + " →", self.nom_page(p[1]) + " →"))
        return '<nav class="suite-projet" aria-label="' + self.t["suivante"] + '">' + "".join(out) + "</nav>"

    def checklist(self, items):
        cases = "\n".join(f'      <label><input type="checkbox"> <span>{i}</span></label>' for i in items)
        return f'''    <div class="liste-ctrl">
      <h3>{self.t["checklist"]} <span class="prog"></span></h3>
{cases}
    </div>'''

    # ---------- page ----------
    def html(self, fichier, titre_page, h1, contenu, avec_exos=False):
        links = "\n".join(f'<link rel="stylesheet" href="../../../commun/{c}">' for c in self.css)
        exo = '<script src="../../../commun/exercices.js"></script>' if avec_exos else ""
        return f'''<!doctype html>
<html lang="{self.t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titre_page} · {self.titre_unite} · Design {self.t['prog']} {self.niveau}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{links}
{self.integre}
<style>{STYLE}</style>
</head>
<body>
<header class="board">
  <div class="board-in">
    <nav class="unite" data-partie="projet"></nav>
    {self.deco}
    <div>
      <p class="silk">Design {self.t['prog']} {self.niveau} · {self.titre_unite} · {self.t['projet']}</p>
      <h1>{h1}</h1>
    </div>
  </div>
</header>
<div class="avec-sections">
<nav class="sections"></nav>
<main class="chapitre projet">
{self.rail(fichier)}
{contenu}
{self.suite(fichier)}
</main>
</div>
<script src="unite.js"></script>
<script src="../../../commun/menus.js"></script>
{exo}
{SCRIPT}
</body>
</html>
'''

    def table_eval(self, taches):
        rows = "\n".join(f'<tr><td>{t["code"]}</td><td>{t["officiel"]}</td><td>{t["mots"]}</td></tr>' for t in taches)
        return f'''<table class="objectifs">
      <thead><tr><th>{self.t["tache"]}</th><th>{self.t["officiel"]}</th><th>{self.t["mots"]}</th></tr></thead>
      <tbody>
{rows}
      </tbody>
    </table>'''

    def page_accueil(self, d):
        T = self.t
        """d : fichier, h1, lead, lettre (html), cours (html), etapes [(fichier, lettre, titre, texte)], taches, evaluation (html), fil_rouge (titre, html), portfolio (html), defis (html, optionnel)"""
        et = "\n".join(f'      <li><h3>{l} · {t}</h3><p>{x}</p>{lien(f, self.t["ouvrir"], self.nom_page(l))}</li>' for f, l, t, x in d["etapes"])
        contenu = f'''
  <p class="lead">{d["lead"]}</p>
  <section id="client" data-menu="{T["client_m"]}" class="bloc" aria-labelledby="t-client">
    <p class="etiquette"><i>✉️</i> {T["defi"]}</p>
    <h2 id="t-client">{T["client_m"]}</h2>
    <div class="lettre">{d["lettre"]}</div>
    {d.get("defis", "")}
  </section>
  <section id="cours" data-menu="{T["cours_m"]}" class="bloc" aria-labelledby="t-cours">
    <p class="etiquette"><i>📚</i> {T["cours_m"]}</p>
    <h2 id="t-cours">{T["cours_h"]}</h2>
    {d["cours"]}
  </section>
  <section id="etapes" data-menu="{T["etapes_m"]}" class="bloc" aria-labelledby="t-etapes">
    <p class="etiquette"><i>🧭</i> {T["etapes_m"]}</p>
    <h2 id="t-etapes">{T["etapes_h"]}</h2>
    <ol class="etapes-projet">
{et}
    </ol>
  </section>
  <section id="evaluation" data-menu="{T["eval_m"]}" class="bloc" aria-labelledby="t-eval">
    <p class="etiquette"><i>🎯</i> {T["eval_m"]}</p>
    <h2 id="t-eval">{T["eval_m"]}</h2>
    {d["evaluation"]}
    {self.table_eval(d["taches"])}
  </section>
  <section id="portfolio" data-menu="{T["port_m"]}" class="bloc" aria-labelledby="t-port">
    <p class="etiquette"><i>🗂️</i> {T["port_m"]}</p>
    <h2 id="t-port">{T["port_h"]}</h2>
    {d["portfolio"]}
  </section>
  <section id="fil-rouge" data-menu="{T["fil_m"]}" class="bloc" aria-labelledby="t-fil">
    <p class="etiquette"><i>🧵</i> {T["fil_m"]}</p>
    <h2 id="t-fil">{d["fil_rouge"][0]}</h2>
    <div class="ailleurs">{d["fil_rouge"][1]}</div>
  </section>'''
        return self.html(d["fichier"], T["projet"], d["h1"], contenu)

    def page_critere(self, c):
        T = self.t
        """c : fichier, lettre, titre, intro, taches [{code, titre, officiel, mots, html, modele, piege, exemple}], extra (html), exo_titre, exo, diapos, check, rappels"""
        secs = []
        for t in c["taches"]:
            m = f'<div class="modele"><span class="ct">{T["modele"]}</span>{t["modele"]}</div>' if t.get("modele") else ""
            pg = f'<p class="piege">⚠️ {t["piege"]}</p>' if t.get("piege") else ""
            ex = f'<details class="ailleurs"><summary>💡 {self.fil_nom}</summary>{t["exemple"]}</details>' if t.get("exemple") else ""
            at = f'<div class="attendu"><h3>📦 À mettre dans mon fascicule</h3>{t["attendu"]}</div>' if t.get("attendu") else ""
            ident = t["code"].lower().replace(".", "-")
            if t.get("mots_consigne"):
                secs.append(self.tache_portfolio(c, t, ident)); continue
            secs.append(f'''
  <section id="{ident}" data-menu="{t["code"]} · {t["titre"]}" class="bloc tache" aria-labelledby="t-{ident}">
    <p class="etiquette"><i>{c["icone"]}</i> {c["etiquette"]}</p>
    <h2 id="t-{ident}">{t["code"]} · {t["titre"]}</h2>
    <p class="officiel">{T["tache"]} {t["code"]} {T["cycle"]} {t["officiel"]}</p>
    {t["html"]}
    {m}
    {at}
    {pg}
    {ex}
  </section>''')
        diapos = "\n".join(f"        <li>{d}</li>" for d in c["diapos"])
        contenu = f'''
  <p class="lead">{c["intro"]}</p>
{c.get("avant", "")}
{"".join(secs)}
{c.get("extra", "")}
  <section id="arret" data-menu="{T["arret_m"]}" class="bloc arret" aria-labelledby="t-arret">
    <p class="etiquette"><i>🛑</i> {T["arret_e"]} {c["lettre"]}</p>
    <h2 id="t-arret">{T["arret_h"]}</h2>
    <p>{c["exo_titre"]}</p>
    {c["exo"]}
    <div class="diapos">
      <h3>{T["diapos"]}</h3>
      <ul>
{diapos}
      </ul>
    </div>
{self.checklist(c["check"])}
    {self.rappel(*c["rappels"])}
  </section>'''
        h1 = f'{c["lettre"]}. <span>{c["titre"]}</span>'
        return self.html(c["fichier"], f'{T["projet"]} · {c["lettre"]}. {c["titre"]}', h1, contenu, avec_exos=True)

    def tache_portfolio(self, c, t, ident):
        """Aspect tourné vers le portfolio : mots de la consigne, ce que je fais, ce que j'écris dans mon fascicule,
        un exemple qui APPLIQUE la méthode (annotée en marge), puis l'aide à part (autre couleur). Aucune case, aucun exercice."""
        mots = "".join(f'<dt>{m}</dt><dd><p>{d}</p><p class="methode-mot"><strong>Méthode :</strong> {meth}</p></dd>' for m, d, meth in t["mots_consigne"])
        lignes = "".join(f'<div class="ligne"><p>{txt}</p><p class="note"><b>Méthode appliquée</b>{note}</p></div>' for txt, note in t["exemple_methode"])
        aide = ""
        if t.get("aide"):
            aide = f'''<div class="aide"><h3>🤝 Aide (si tu bloques)</h3>
    <p class="bandeau-aide">Cette aide est à part. Si tu t'en sers, l'aspect {t["code"]} n'est qu'<strong>à moitié acquis</strong> : tu l'as réussi avec de l'aide. Le but est d'y arriver seul(e) au prochain projet.</p>
    {t["aide"]}</div>'''
        return f'''
  <section id="{ident}" data-menu="{t["code"]} · {t["titre"]}" class="bloc tache" aria-labelledby="t-{ident}">
    <p class="etiquette"><i>{c["icone"]}</i> {c["etiquette"]}</p>
    <h2 id="t-{ident}">{t["code"]} · {t["titre"]}</h2>
    <p class="officiel">{self.t["tache"]} {t["code"]} {self.t["cycle"]} {t["officiel"]}</p>
    <div class="mot-consigne"><h3>🔤 Les mots de la consigne : ce qu'ils te demandent</h3><dl>{mots}</dl></div>
    <div class="faire"><h3>🧭 Ce que tu fais</h3>{t["html"]}</div>
    <div class="ecrire-fascicule"><h3>✍️ Dans ton fascicule</h3>{t["fascicule"]}</div>
    {f'<p class="piege">⚠️ {t["piege"]}</p>' if t.get("piege") else ""}
    <div class="exemple-methode"><h3>💡 Un exemple qui applique la méthode</h3>
    <p class="contexte">{t["exemple_contexte"]}</p>
    {lignes}
    <p class="regle">👉 {t["exemple_regle"]}</p></div>
    {t.get("renvoi", "")}
    {aide}
  </section>'''

    def ecrire(self, fichier, html):
        assert not re.search(r"(sites|docs|drive|classroom)\.google\.com|arc-en-ciel", html), fichier
        open(fichier, "w", encoding="utf-8").write(html)
        print("écrit", fichier)


def tableau(entetes, lignes=2):
    """Tableau vide à recopier dans le portfolio."""
    th = "".join(f"<th>{e}</th>" for e in entetes)
    td = "".join("<tr>" + "".join('<td class="v"></td>' for _ in entetes) + "</tr>" for _ in range(lignes))
    return f"<table><thead><tr>{th}</tr></thead><tbody>{td}</tbody></table>"


def vf(titre, items):
    """Petit vrai/faux du point d'arrêt (commun/exercices.js). items : (affirmation, "vrai"|"faux", explication)."""
    lis = "".join(f'<li data-reponse="{r}" data-explication="{e}">{t}</li>' for t, r, e in items)
    return f'<div class="exo" data-type="vraifaux"><p class="q">{titre}</p><ol>{lis}</ol></div>'
