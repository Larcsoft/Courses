"""Importe l'activité conceptuelle de Yao (fiche élève v5) dans le gabarit du site.
Usage (depuis fr/pei3/robots) : python3 ac_import.py "<fiche eleve.html>" activite-conceptuelle.html
Le contenu est repris tel quel ; seules les phrases qui annoncent l'ancienne tâche finale (bande-annonce) sont adaptées au tournoi de robots (liste ADAPT)."""
import re, sys, html as H

src = open(sys.argv[1], encoding="utf-8").read()
body = src[src.find("<main>")+6:src.find("</main>")]

IDS = {"s1":("induction","Induction",None,"🔍"),"s2":("exploration","Exploration",None,"🧭"),
       "s3":("g1","G1 · Le cinéma parlant","2","🎞️"),"s4":("g2","G2 · Le smartphone","2","📱"),
       "s5":("g3","G3 · Nollywood","2","🎬"),"s6":("g4","G4 · Le montage numérique","2","✂️"),
       "s7":("questions","Questions",None,"❓"),"s8":("tri-partage","Tri et partage",None,"🗣️"),
       "s9":("projets","Projets",None,"🚀"),"s10":("bibliographie","Bibliographie",None,"📚")}

def sec(m):
    sid = m.group(1); nid, menu, niv, ico = IDS[sid]
    cls = "bloc-ac groupe" if niv else "bloc-ac"
    n = f' data-niveau="{niv}"' if niv else ""
    return f'<section id="{nid}" data-menu="{H.escape(menu)}"{n} class="{cls}">'
body = re.sub(r'<section id="(s\d+)">', sec, body)
# icônes du titre -> émoji ; autres icônes Material supprimées
def h2(m):
    return m.group(0)
for sid,(nid,menu,niv,ico) in IDS.items():
    body = re.sub(r'(<section id="%s"[^>]*><h2>)<span class="badge"><span class="icon" aria-hidden="true">[^<]*</span></span>' % nid,
                  r'\1<i aria-hidden="true">%s</i>' % ico, body)
body = re.sub(r'<span class="icon" aria-hidden="true">[^<]*</span>', '', body)
# image du document 1 : fichier au lieu de data URI
body = re.sub(r'<figure style="[^"]*"><figcaption style="[^"]*">', '<figure class="doc"><figcaption>', body)
body = re.sub(r'src="data:image/png;base64,[^"]*"([^>]*?) style="[^"]*"', r'src="images/U3-document1-deux-methodes.png" loading="lazy"\1', body)
body = body.replace('<div style="font-family:Arial,sans-serif;font-size:9pt;font-style:italic;opacity:.75">', '<div class="credit">')

ADAPT = [
 ("Votre tâche finale sera une bande-annonce de 3 minutes. <strong>Indiquer</strong> sur votre cahier, pour chaque méthode, combien de personnes et combien de temps il faudrait à peu près pour la réaliser",
  "Votre tâche finale sera de programmer et d&#x27;équiper un robot pour un tournoi, et d&#x27;en filmer la présentation. <strong>Indiquer</strong> sur votre cahier, pour chaque méthode, combien de personnes et combien de temps il faudrait à peu près pour filmer une vidéo de 3 minutes de votre robot"),
]
for a, b in ADAPT:
    assert a in body, a[:40]
    body = body.replace(a, b)
# Partie 4 : projets adaptés au tournoi de robots
p4 = re.search(r'(<section id="projets"[^>]*><h2>.*?</h2>)(.*?)(</section>)', body, re.S)
nouveau = ('<div class="prose"><p><strong>4.1 — Projet de design :</strong> Dans cette unité, vous allez vivre vous-mêmes deux innovations : '
 'programmer un robot <strong>dans un simulateur</strong> avant de l&#x27;essayer pour de vrai, et fabriquer un instrument <strong>en impression 3D</strong> ou à la main. '
 'Par deux, <strong>indiquer</strong> pour chaque cas la méthode que vous pensez la plus efficace et pourquoi. Vous vérifierez vos réponses à la fin du projet, avec vos propres mesures.</p></div>'
 '<div class="prose"><p><strong>4.2 — Projet communautaire :</strong> Une association de jeunes de Lomé veut faire connaître ses actions, mais elle pense qu&#x27;il faut une équipe de télévision et beaucoup d&#x27;argent pour faire une vidéo. '
 '<strong>Présenter</strong> à cette association une méthode de production simple (smartphone, montage sur ordinateur), inspirée des sources de l&#x27;activité, avec ses avantages et ses limites.</p></div>')
body = body[:p4.start(2)] + nouveau + body[p4.end(2):]

TETE = open(__file__.replace("ac_import.py", "ac_tete.html"), encoding="utf-8").read()
PIED = """
<section class="bilan" aria-label="Et ensuite">
  <h2>✅ Et ensuite ?</h2>
  <p>Tu as vu comment les innovations ont changé la manière de fabriquer les films. Dans le cours, tu vas te servir toi-même de deux innovations : le simulateur et l'impression 3D, pour préparer ton robot.</p>
  <div class="suite"><span>La suite : <strong>le cours</strong></span><a class="hors-sites" href="cours.html">Ouvrir le cours →</a><span class="dans-sites">Clique sur « Cours » dans le menu du site</span></div>
</section>
</main>
</div>
<script src="unite.js"></script>
<script src="../../../commun/menus.js"></script>
</body>
</html>
"""
open(sys.argv[2], "w", encoding="utf-8").write(TETE + body.strip() + "\n" + PIED)
