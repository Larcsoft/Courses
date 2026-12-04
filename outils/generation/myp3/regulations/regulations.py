"""Generates the 4 rules of the rover mission in English (MYP 3), from the French version (outils/generation/pei3/reglements).
Usage: python3 regulations.py OUTPUT_FOLDER  (writes .html files; print them to PDF with Chrome:
  google-chrome --headless=new --no-pdf-header-footer --print-to-pdf=rules-1-rock-field.pdf rules-1-rock-field.html)"""
import sys, os

CSS = """
@page{size:A4;margin:16mm 15mm}
*{box-sizing:border-box}
body{font-family:Roboto,Arial,sans-serif;color:#1B2440;font-size:10.5pt;line-height:1.45;margin:0}
header{background:#204394;color:#fff;border-radius:10px;padding:14px 18px;display:flex;justify-content:space-between;align-items:center}
header .sur{font-size:9pt;letter-spacing:.12em;text-transform:uppercase;opacity:.85}
header h1{margin:2px 0 0;font-size:20pt}
header .num{background:#25AAE2;border-radius:50%;width:54px;height:54px;display:flex;align-items:center;justify-content:center;font-size:22pt;font-weight:700}
.resume{background:#F4F6FA;border-left:5px solid #25AAE2;padding:9px 14px;margin:12px 0;border-radius:0 8px 8px 0}
h2{color:#204394;font-size:12.5pt;margin:14px 0 4px;border-bottom:2px solid #25AAE2;padding-bottom:2px}
ul,ol{margin:4px 0;padding-left:20px}li{margin:2px 0}
table{width:100%;border-collapse:collapse;margin:6px 0}
th,td{border:1px solid #C9D0DE;padding:5px 8px;text-align:left;vertical-align:top}
th{background:#204394;color:#fff}td.pts{text-align:center;font-weight:700;width:70px}
tr.total td{background:#FFF4E5;font-weight:700}
.plan{text-align:center;margin:6px 0}.plan svg{width:100%;max-height:78mm}
.att{background:#FFF4E5;border:1px solid #25AAE2;border-radius:8px;padding:7px 12px;margin:8px 0}
footer{margin-top:12px;font-size:8.5pt;color:#5A6275;border-top:1px solid #C9D0DE;padding-top:5px}
.saut{page-break-before:always}
"""

COMMUN_ROVER = """
<h2>Article 2 · The rover</h2>
<ul>
  <li>The rover is a class robot (mBot2 or ELEGOO), programmed by the team.</li>
  <li>With its instruments, it fits in a box of <b>25 cm × 25 cm</b>, <b>30 cm high</b>.</li>
  <li>The instruments are fixed to the robot without glue and can be removed in less than 2 minutes.</li>
  <li>No instrument hides the ultrasonic sensor, the sensors underneath or the screen.</li>
  <li>The battery is charged before the run.</li>
</ul>"""

def cote(x1, y1, x2, y2, txt, dx=0, dy=0):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#1B2440" stroke-width="5" marker-start="url(#m)" marker-end="url(#m)"/><text x="{(x1+x2)/2+dx}" y="{(y1+y2)/2+dy}" font-size="64" text-anchor="middle" fill="#1B2440">{txt}</text>'

DEFS = '<defs><marker id="m" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#1B2440"/></marker></defs>'
SABLE = '#e8c9a0'

def roche(x, y, r, pointille=False):
    st = 'fill="none" stroke="#5d3a24" stroke-width="8" stroke-dasharray="20 14"' if pointille else 'fill="#8a5a3c" stroke="#5d3a24" stroke-width="6"'
    return f'<circle cx="{x}" cy="{y}" r="{r}" {st}/>'

def plan_roches():
    W, H = 2400, 1400
    s = f'<svg viewBox="-160 -200 {W+320} {H+420}" xmlns="http://www.w3.org/2000/svg">{DEFS}'
    s += f'<rect x="0" y="0" width="{W}" height="{H}" fill="{SABLE}" stroke="#7a4a2e" stroke-width="20"/>'
    s += f'<rect x="{W-340}" y="0" width="340" height="{H}" fill="#0a84ff"/><text x="{W-170}" y="{H/2}" font-size="70" fill="#fff" text-anchor="middle" font-weight="700">BASE</text>'
    s += f'<rect x="40" y="{H/2-150}" width="300" height="300" fill="none" stroke="#204394" stroke-width="8" stroke-dasharray="24 14"/><text x="190" y="{H/2+20}" font-size="56" text-anchor="middle" fill="#204394">Start</text>'
    s += f'<rect x="450" y="80" width="{W-340-450-80}" height="{H-160}" fill="none" stroke="#5d3a24" stroke-width="6" stroke-dasharray="10 12"/>'
    for x, y, r in [(700, 400, 90), (900, 1050, 120), (1250, 650, 100), (1550, 300, 80), (1700, 1000, 110), (1950, 600, 75), (1150, 1200, 70)]:
        s += roche(x, y, r, True)
    s += f'<text x="{(450+W-420)/2}" y="60" font-size="52" text-anchor="middle" fill="#5d3a24">rock zone (placed at random)</text>'
    s += cote(0, -110, W, -110, "2.40 m", 0, -25) + cote(W+90, 0, W+90, H, "", 0, 0)
    s += f'<text x="{W+130}" y="{H/2}" font-size="64" fill="#1B2440" transform="rotate(90 {W+130} {H/2})" text-anchor="middle">1.40 m</text>'
    s += cote(W-340, H+90, W, H+90, "34 cm", 0, 80) + cote(450, H+90, 0, H+90, "45 cm", 0, 80)
    return s + '</svg>'

def plan_echantillon():
    W, H = 2000, 1400
    s = f'<svg viewBox="-160 -200 {W+320} {H+520}" xmlns="http://www.w3.org/2000/svg">{DEFS}'
    s += f'<rect x="0" y="0" width="{W}" height="{H}" fill="{SABLE}" stroke="#7a4a2e" stroke-width="20"/>'
    # base bottom left (y axis pointing down)
    s += f'<rect x="0" y="{H-420}" width="420" height="420" fill="#0a84ff"/><text x="210" y="{H-190}" font-size="70" fill="#fff" text-anchor="middle" font-weight="700">BASE</text>'
    s += f'<rect x="1100" y="{H-1200}" width="650" height="700" fill="none" stroke="#25AAE2" stroke-width="8" stroke-dasharray="24 14"/><text x="1425" y="{H-1240}" font-size="52" text-anchor="middle" fill="#0B6E99">sample zone</text>'
    s += f'<rect x="1400" y="{H-880}" width="80" height="80" fill="#c8a47a" stroke="#7a5a36" stroke-width="6"/>'
    for x, y, r in [(800, 700, 110), (1350, 300, 90), (500, 1100, 80)]:
        s += roche(x, H - y, r)
    s += f'<rect x="0" y="{H+40}" width="{W}" height="120" fill="#F4F6FA" stroke="#204394" stroke-width="5"/><text x="{W/2}" y="{H+120}" font-size="56" text-anchor="middle" fill="#204394">driver zone (behind the field)</text>'
    s += cote(0, -110, W, -110, "2.00 m", 0, -25)
    s += f'<line x1="{W+90}" y1="0" x2="{W+90}" y2="{H}" stroke="#1B2440" stroke-width="5" marker-start="url(#m)" marker-end="url(#m)"/><text x="{W+130}" y="{H/2}" font-size="64" fill="#1B2440" transform="rotate(90 {W+130} {H/2})" text-anchor="middle">1.40 m</text>'
    s += cote(0, H+230, 420, H+230, "42 cm", 0, 75)
    return s + '</svg>'

def plan_signal():
    W, H = 1400, 1000
    s = f'<svg viewBox="-160 -200 {W+320} {H+420}" xmlns="http://www.w3.org/2000/svg">{DEFS}'
    s += f'<rect x="0" y="0" width="{W}" height="{H}" fill="{SABLE}" stroke="#7a4a2e" stroke-width="20"/>'
    s += f'<rect x="450" y="250" width="500" height="500" fill="#0a84ff"/><text x="700" y="290" dy="40" font-size="56" fill="#fff" text-anchor="middle" font-weight="700">BASE</text>'
    s += f'<g transform="translate(700 520)"><rect x="-75" y="-60" width="150" height="120" rx="16" fill="#2f7de1"/><path d="M0 -95 L18 -65 L-18 -65z" fill="#1B2440"/></g>'
    s += f'<text x="700" y="{H-60}" font-size="52" text-anchor="middle" fill="#5d3a24">jury and audience on this side</text>'
    s += cote(0, -110, W, -110, "1.40 m", 0, -25) + cote(450, H+90, 950, H+90, "50 cm", 0, 80)
    s += f'<line x1="{W+90}" y1="0" x2="{W+90}" y2="{H}" stroke="#1B2440" stroke-width="5" marker-start="url(#m)" marker-end="url(#m)"/><text x="{W+130}" y="{H/2}" font-size="64" fill="#1B2440" transform="rotate(90 {W+130} {H/2})" text-anchor="middle">1.00 m</text>'
    return s + '</svg>'

def bareme(lignes):
    total = sum(p for _, p in lignes)
    t = '<table><tr><th>What scores points</th><th>Points</th></tr>'
    t += ''.join(f'<tr><td>{l}</td><td class="pts">{p if p > 0 else ""}</td></tr>' if p >= 0 else f'<tr><td>{l}</td><td class="pts">{p}</td></tr>' for l, p in lignes)
    return t + f'<tr class="total"><td>Total</td><td class="pts">{total} pts</td></tr></table>'

def doc(n, titre, resume, corps):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Rover mission · Rules {n} · {titre}</title><style>{CSS}</style></head><body>
<header><div><div class="sur">Rover mission · Save the Mars base · Rules</div><h1>{titre}</h1></div><div class="num">{n}</div></header>
<p class="resume">{resume}</p>
{corps}
<footer>Design MYP 3 · Cinema and heroes · Class training challenge. The dimensions are those of the course simulator. If in doubt, the referee (the teacher) decides.</footer>
</body></html>'''

R = {}
R["1-rock-field"] = doc(1, "Crossing the rock field",
 "The rover sets off on its own, with no driver, crosses a field of randomly placed rocks and stops in the blue base.", f"""
<h2>Article 1 · The field</h2>
<div class="plan">{plan_roches()}</div>
<ul>
  <li>Field of <b>2.40 m × 1.40 m</b>, with a border. Light floor (sand colour).</li>
  <li><b>Base</b>: blue strip 34 cm wide, along the whole right side.</li>
  <li><b>Start</b>: 30 cm square in the middle of the left side. The rover is placed there, front facing the base.</li>
  <li><b>Rocks</b>: 7 to 13 objects, 14 to 26 cm in diameter and at least 10 cm high, placed in the rock zone. There are always at least 19 cm between two rocks.</li>
  <li><b>The rocks are placed again at random before each run</b>, by the referee, using dice. The team does not know where they are before the start.</li>
</ul>
{COMMUN_ROVER}
<h2 class="saut">Article 3 · How it works</h2>
<ol>
  <li>The team places the rover in the start square. The referee places the rocks.</li>
  <li>At the referee's signal, one team member starts the program (one press only). The stopwatch starts.</li>
  <li>After that, <b>nobody touches the rover</b>: no remote control, no cable.</li>
  <li>The run stops when the rover has stopped in the base, after <b>2 minutes</b>, or when the referee decides.</li>
  <li>Each team has <b>2 runs</b>. The best one counts.</li>
</ol>
<h2>Article 4 · Points</h2>
{bareme([("The rover reaches the base (both wheels in the blue zone)", 10),
         ("The rover stops on its own in the base and stays there", 3),
         ("The rover shows “Base reached” (or a similar message) on its screen", 2),
         ("Time: under 60 s: 5 pts · 60 to 90 s: 3 pts · 90 to 120 s: 1 pt", 5)])}
<p><b>Penalty:</b> −1 point for each bump against a rock or the border (5 penalty points at most).</p>
<h2>Article 5 · Special cases</h2>
<ul>
  <li>A rock moved by the rover stays where it is.</li>
  <li>A rover that leaves the field or is touched by a team member: run over, 0 points for this run.</li>
  <li>A rover that does not move for 15 seconds: the run stops, the points already scored count.</li>
</ul>
<p class="att">The rover does not know where the rocks are: only its <b>ultrasonic sensor</b> can see them. A program that says “move forward 50 cm, turn left…” will not work twice.</p>
""")

R["2-sample"] = doc(2, "The sample",
 "The driver drives the rover with the remote control to the sample, picks it up with an instrument and brings it back to the base.", f"""
<h2>Article 1 · The field</h2>
<div class="plan">{plan_echantillon()}</div>
<ul>
  <li>Field of <b>2.00 m × 1.40 m</b>, with a border. Light floor.</li>
  <li><b>Base</b>: 42 cm blue square in the bottom-left corner. The rover starts from the base.</li>
  <li><b>Three fixed rocks</b> (plan above), 16 to 22 cm in diameter.</li>
  <li><b>The sample</b>: a cardboard cube with <b>8 cm</b> sides, weighing 100 g at most. The referee places it at random in the sample zone before each run.</li>
</ul>
{COMMUN_ROVER}
<ul><li>For this event, the rover carries an <b>instrument to pick up</b> the sample (scoop, gripper, fork…). It can be fixed or moved by <b>one servo motor at most</b>.</li></ul>
<h2 class="saut">Article 3 · How it works</h2>
<ol>
  <li>The <b>driver</b> stays in the driver zone, behind the field, and drives with the remote control (keyboard, tablet or phone).</li>
  <li>The driver can start <b>pre-programmed actions</b> (one button = a sequence of actions).</li>
  <li>A <b>co-driver</b> can guide the driver out loud. They touch neither the rover nor the remote control.</li>
  <li>The run lasts <b>3 minutes</b> at most. It stops when the sample is in the base and the rover has moved away from it.</li>
  <li>Each team has <b>2 runs</b>. The best one counts.</li>
</ol>
<h2>Article 4 · Points</h2>
{bareme([("The rover touches the sample", 3),
         ("The rover lifts or holds the sample and moves it at least 20 cm", 5),
         ("The sample is <b>entirely</b> inside the base, and the rover no longer touches it", 8),
         ("Time: under 90 s: 4 pts · 90 to 150 s: 2 pts", 4)])}
<p><b>Penalty:</b> −1 point for each bump against a rock (3 penalty points at most).</p>
<h2>Article 5 · Special cases</h2>
<ul>
  <li>The sample falls: it stays where it is, the driver can pick it up again.</li>
  <li>The rover is stuck: the team can ask to put it back in the base (−2 points). The sample goes back to its starting place.</li>
  <li>A hand touches the sample: run over.</li>
</ul>
<p class="att">The sample is placed at random: you need an instrument that picks it up <b>whatever the angle</b> at which the rover arrives.</p>
""")

R["3-signal"] = doc(3, "The signal",
 "Once at the base, the rover sends the base a signal of lights, sounds and small movements, in rhythm.", f"""
<h2>Article 1 · The field</h2>
<div class="plan">{plan_signal()}</div>
<ul>
  <li>Field of <b>1.40 m × 1.00 m</b>. The base is a <b>50 cm</b> blue square in the centre.</li>
  <li>The rover is placed in the centre of the base, front facing the back of the field.</li>
  <li>The referee plays a <b>regular beat: 100 beats per minute</b> (a metronome), from start to finish.</li>
</ul>
{COMMUN_ROVER}
<h2 class="saut">Article 3 · How it works</h2>
<ol>
  <li>The team tells the jury what its signal means (example: “Mission accomplished, sample on board”).</li>
  <li>At the referee's signal, one team member starts the program (one press only). Nobody touches the rover after that.</li>
  <li>The signal lasts <b>between 10 and 20 seconds</b>.</li>
  <li>The rover stays in the base during the whole signal (it may turn, and move forward and back a little).</li>
  <li>Each team has <b>2 runs</b>. The best one counts.</li>
</ol>
<h2>Article 4 · Points</h2>
{bareme([("At least 3 different colours on the LEDs", 3),
         ("At least 3 different notes", 3),
         ("In rhythm: each change falls on a beat (jury: 0 to 6)", 6),
         ("At least one movement of the rover, without leaving the base", 2),
         ("A clear ending: LEDs off or steady, sounds stopped, rover still", 2),
         ("The signal is easy to recognise and remember (jury: 0 to 4)", 4)])}
<p><b>Penalties:</b> signal shorter than 10 s or longer than 20 s: −2 points. Rover out of the base: −2 points.</p>
<p class="att">“In rhythm” does not mean “fast”. A note that is too long shifts everything after it: check the length of each note.</p>
""")

R["4-look"] = doc(4, "The look of the rover",
 "The jury marks the look, the strength and the making of the equipped rover, as well as its file of dimensioned drawings.", f"""
<h2>Article 1 · What is presented</h2>
<ul>
  <li>The <b>equipped rover</b> with its instruments and its covering, as it took part in events 1 to 3.</li>
  <li>A <b>file</b>: for each added part, a <b>dimensioned drawing</b> (by hand or with Tinkercad or FreeCAD) and one line saying how it was made (by hand or by 3D printing).</li>
  <li>A one-minute <b>oral presentation</b> by the team.</li>
</ul>
{COMMUN_ROVER}
<ul><li>The covering can be made of cardboard, paper, fabric, light wood or 3D printed. It must not get in the way of the wheels.</li></ul>
<h2>Article 3 · How it works</h2>
<ol>
  <li>The team puts the rover and the file on the jury's table.</li>
  <li>The jury does the <b>strength test</b>: it lifts the rover, puts it down, then rolls it for 1 m. Nothing must fall off.</li>
  <li>The jury removes and refits an instrument with the team: less than 2 minutes.</li>
  <li>The team presents its rover in one minute.</li>
</ol>
<h2 class="saut">Article 4 · Points (jury grid)</h2>
{bareme([("Strength: nothing falls off during the test", 4),
         ("Sensors, screen, switch and socket left free", 3),
         ("Look: the rover is recognisable and gives the team an identity", 4),
         ("Clean fixings, removable in less than 2 minutes", 3),
         ("File: a correct, readable dimensioned drawing for each added part", 4),
         ("Clear oral presentation, in one minute", 2)])}
<p><b>Penalty:</b> equipped rover bigger than the 25 × 25 × 30 cm box: −3 points.</p>
<h2>Article 5 · Mission ranking</h2>
<p>The mission ranking adds up the 4 events (80 points). If there is a tie, the fastest team in event 1 goes first.</p>
<p class="att">A beautiful rover that loses a part at the first turn is of no use to the base: think <b>strong</b> before you think pretty.</p>
""")

out = sys.argv[1]; os.makedirs(out, exist_ok=True)
for k, v in R.items():
    open(os.path.join(out, f"rules-{k}.html"), "w", encoding="utf-8").write(v)
print("ok", list(R))
