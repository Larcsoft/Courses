"""Imports the teacher's English conceptual activity (student sheet) into the site template (MYP 3, Cinema and heroes).
Usage (from en/myp3/robots): python3 ../../../outils/generation/myp3/ac_import.py "<student sheet.html>" conceptual-activity.html
Same as the French version (outils/generation/pei3/ac_import.py): content kept as is; only the sentences announcing the old
final task (3-minute trailer) are adapted to the robot tournament (step 2 of the induction, part 4). Never the teacher's sheet or answer key."""
import re, sys, html as H

src = open(sys.argv[1], encoding="utf-8").read()
body = src[src.find("<main>")+6:src.find("</main>")]

IDS = {"s1":("induction","Induction",None,"🔍"),"s2":("exploration","Exploration",None,"🧭"),
       "s3":("g1","G1 · Talking pictures","2","🎞️"),"s4":("g2","G2 · The smartphone","2","📱"),
       "s5":("g3","G3 · Nollywood","2","🎬"),"s6":("g4","G4 · Digital editing","2","✂️"),
       "s7":("questions","Questions",None,"❓"),"s8":("sorting-sharing","Sorting and sharing",None,"🗣️"),
       "s9":("projects","Projects",None,"🚀"),"s10":("bibliography","Bibliography",None,"📚")}

def sec(m):
    sid = m.group(1); nid, menu, niv, ico = IDS[sid]
    cls = "bloc-ac groupe" if niv else "bloc-ac"
    n = f' data-niveau="{niv}"' if niv else ""
    return f'<section id="{nid}" data-menu="{H.escape(menu)}"{n} class="{cls}">'
body = re.sub(r'<section id="(s\d+)">', sec, body)
for sid,(nid,menu,niv,ico) in IDS.items():
    body = re.sub(r'(<section id="%s"[^>]*><h2>)<span class="badge"><span class="icon" aria-hidden="true">[^<]*</span></span>' % nid,
                  r'\1<i aria-hidden="true">%s</i>' % ico, body)
body = re.sub(r'<span class="icon" aria-hidden="true">[^<]*</span>', '', body)
# internal links to the old section ids
for sid,(nid,*_) in IDS.items():
    body = body.replace(f'href="#{sid}"', f'href="#{nid}"')
# document 1 image: file instead of data URI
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
p4 = re.search(r'(<section id="projects"[^>]*><h2>.*?</h2>)(.*?)(</section>)', body, re.S)
new = ('<div class="prose"><p><strong>4.1 — Design project:</strong> In this unit, you will live two innovations yourselves: '
 'programming a robot <strong>in a simulator</strong> before trying it for real, and making an instrument <strong>by 3D printing</strong> or by hand. '
 'In pairs, <strong>state</strong> for each case the method you think is the most efficient, and why. You will check your answers at the end of the project, with your own measurements.</p></div>'
 '<div class="prose"><p><strong>4.2 — Community project:</strong> A youth association in Lomé wants to make its actions known (cleaning the neighbourhood, access to water), but it thinks you need a television crew and a lot of money to make a video. '
 '<strong>Present</strong> to this association a simple production method (smartphone, editing on a computer), inspired by the sources of the activity, with its advantages and its limits.</p></div>')
body = body[:p4.start(2)] + new + body[p4.end(2):]
assert "arc-en-ciel" not in body

HEAD = open(__file__.replace("ac_import.py", "ac_head.html"), encoding="utf-8").read()
FOOT = """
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
open(sys.argv[2], "w", encoding="utf-8").write(HEAD + body.strip() + "\n" + FOOT)
