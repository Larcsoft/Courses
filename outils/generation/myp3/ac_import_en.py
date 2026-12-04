"""MYP 3 : importe la fiche élève ANGLAISE de l'enseignant (MYP-3 - Cinema and heroes - student sheet.html) dans le gabarit du site.
Usage (depuis en/myp3/robots) : python3 ../../../outils/generation/myp3/ac_import_en.py "<student sheet.html>" conceptual-activity.html
Le contenu est repris tel quel ; seules les phrases qui annoncent l'ancienne tâche finale (bande-annonce) sont adaptées au tournoi de robots,
comme pour le PEI 3 (ADAPT et partie 4). Le lien vers le Google Site de l'école est retiré (dépôt public)."""
import re, sys, html as H

src = open(sys.argv[1], encoding="utf-8").read()
body = src[src.find("<main>")+6:src.find("</main>")]

IDS = {"s1":("induction","Induction",None,"🔍"),"s2":("exploration","Exploration",None,"🧭"),
       "s3":("g1","G1 · Talking pictures","2","🎞️"),"s4":("g2","G2 · The smartphone","2","📱"),
       "s5":("g3","G3 · Nollywood","2","🎬"),"s6":("g4","G4 · Digital editing","2","✂️"),
       "s7":("questions","Questions",None,"❓"),"s8":("tri-partage","Sorting and sharing",None,"🗣️"),
       "s9":("projets","Projects",None,"🚀"),"s10":("bibliographie","Bibliography",None,"📚")}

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
body = re.sub(r'src="data:image/png;base64,[^"]*"([^>]*?) style="[^"]*"', r'src="images/U3-document1-two-methods.png" loading="lazy"\1', body)
body = body.replace('<div style="font-family:Arial,sans-serif;font-size:9pt;font-style:italic;opacity:.75">', '<div class="credit">')

ADAPT = [
 ("Your final task will be a 3-minute trailer. <strong>State</strong> in your notebook, for each method, roughly how many people and how much time you would need to make it",
  "Your final task will be to program and equip a robot for a tournament, and to film its presentation. <strong>State</strong> in your notebook, for each method, roughly how many people and how much time you would need to film a 3-minute video of your robot"),
]
for a, b in ADAPT:
    assert a in body, a[:40]
    body = body.replace(a, b)
# Part 4: projects adapted to the robot tournament (as in the PEI 3 version)
p4 = re.search(r'(<section id="projets"[^>]*><h2>.*?</h2>)(.*?)(</section>)', body, re.S)
nouveau = ('<div class="prose"><p><strong>4.1 — Design project:</strong> In this unit, you will experience two innovations yourselves: '
 'programming a robot <strong>in a simulator</strong> before trying it for real, and making a tool <strong>by 3D printing</strong> or by hand. '
 'In pairs, <strong>state</strong> for each case the method you think is the most efficient and why. You will check your answers at the end of the project, with your own measurements.</p></div>'
 '<div class="prose"><p><strong>4.2 — Community project:</strong> A youth association in Lomé wants to make its actions known (cleaning the neighbourhood, access to water), but it thinks you need a television crew and a lot of money to make a video. '
 '<strong>Present</strong> to this association a simple production method (smartphone, editing on a computer), inspired by the sources of the activity, with its advantages and its limits.</p></div>')
body = body[:p4.start(2)] + nouveau + body[p4.end(2):]
# Public repository: no link to the school's Google Site
body = re.sub(r'<a[^>]*sites\.google\.com[^>]*>.*?</a>', '', body, flags=re.S)

TETE = open(__file__.replace("ac_import_en.py", "ac_tete_en.html"), encoding="utf-8").read()
PIED = """
<section class="bilan" aria-label="What next">
  <h2>✅ What next?</h2>
  <p>You have seen how innovations changed the way films are made. In the course, you will use two innovations yourself, the simulator and 3D printing, to prepare your robot.</p>
  <div class="suite"><span>Next: <strong>the course</strong></span><a class="hors-sites" href="course.html">Open the course →</a><span class="dans-sites">Click “Course” in the site menu</span></div>
</section>
</main>
</div>
<script src="unite.js"></script>
<script src="../../../commun/menus.js"></script>
</body>
</html>
"""
html = TETE + body.strip() + "\n" + PIED
assert not re.search(r"(sites|docs|drive|classroom)\.google\.com|arc-en-ciel", html)
open(sys.argv[2], "w", encoding="utf-8").write(html)
