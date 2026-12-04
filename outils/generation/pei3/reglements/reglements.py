"""Génère les 4 règlements de la mission rover (HTML puis PDF avec Chromium).
Usage : python3 reglements.py DOSSIER_SORTIE  (écrit des .html ; pdf.js les imprime en PDF)"""
import sys, os

CSS = """
@page{size:A4;margin:16mm 15mm}
*{box-sizing:border-box}
body{font-family:Roboto,Arial,sans-serif;color:#1B2440;font-size:10.5pt;line-height:1.45;margin:0}
header{background:#204394;color:#fff;border-radius:10px;padding:14px 18px;display:flex;justify-content:space-between;align-items:center}
header .sur{font-size:9pt;letter-spacing:.12em;text-transform:uppercase;opacity:.85}
header h1{margin:2px 0 0;font-size:20pt}
header .num{background:#E07B12;border-radius:50%;width:54px;height:54px;display:flex;align-items:center;justify-content:center;font-size:22pt;font-weight:700}
.resume{background:#F4F6FA;border-left:5px solid #E07B12;padding:9px 14px;margin:12px 0;border-radius:0 8px 8px 0}
h2{color:#204394;font-size:12.5pt;margin:14px 0 4px;border-bottom:2px solid #25AAE2;padding-bottom:2px}
ul,ol{margin:4px 0;padding-left:20px}li{margin:2px 0}
table{width:100%;border-collapse:collapse;margin:6px 0}
th,td{border:1px solid #C9D0DE;padding:5px 8px;text-align:left;vertical-align:top}
th{background:#204394;color:#fff}td.pts{text-align:center;font-weight:700;width:70px}
tr.total td{background:#FFF4E5;font-weight:700}
.plan{text-align:center;margin:6px 0}.plan svg{width:100%;max-height:78mm}
.att{background:#FFF4E5;border:1px solid #E07B12;border-radius:8px;padding:7px 12px;margin:8px 0}
footer{margin-top:12px;font-size:8.5pt;color:#5A6275;border-top:1px solid #C9D0DE;padding-top:5px}
.saut{page-break-before:always}
"""

COMMUN_ROVER = """
<h2>Article 2 · Le rover</h2>
<ul>
  <li>Le rover est un robot de la classe (mBot2 ou ELEGOO), programmé par l'équipe.</li>
  <li>Équipé de ses instruments, il tient dans une boîte de <b>25 cm × 25 cm</b>, <b>30 cm de haut</b>.</li>
  <li>Les instruments sont fixés sans colle sur le robot et se retirent en moins de 2 minutes.</li>
  <li>Aucun instrument ne cache le capteur à ultrasons, les capteurs du dessous ou l'écran.</li>
  <li>La batterie est chargée avant le passage.</li>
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
    s += f'<rect x="40" y="{H/2-150}" width="300" height="300" fill="none" stroke="#204394" stroke-width="8" stroke-dasharray="24 14"/><text x="190" y="{H/2+20}" font-size="56" text-anchor="middle" fill="#204394">Départ</text>'
    s += f'<rect x="450" y="80" width="{W-340-450-80}" height="{H-160}" fill="none" stroke="#5d3a24" stroke-width="6" stroke-dasharray="10 12"/>'
    for x, y, r in [(700, 400, 90), (900, 1050, 120), (1250, 650, 100), (1550, 300, 80), (1700, 1000, 110), (1950, 600, 75), (1150, 1200, 70)]:
        s += roche(x, y, r, True)
    s += f'<text x="{(450+W-420)/2}" y="60" font-size="52" text-anchor="middle" fill="#5d3a24">zone des roches (placées au hasard)</text>'
    s += cote(0, -110, W, -110, "2,40 m", 0, -25) + cote(W+90, 0, W+90, H, "", 0, 0)
    s += f'<text x="{W+130}" y="{H/2}" font-size="64" fill="#1B2440" transform="rotate(90 {W+130} {H/2})" text-anchor="middle">1,40 m</text>'
    s += cote(W-340, H+90, W, H+90, "34 cm", 0, 80) + cote(450, H+90, 0, H+90, "45 cm", 0, 80)
    return s + '</svg>'

def plan_echantillon():
    W, H = 2000, 1400
    s = f'<svg viewBox="-160 -200 {W+320} {H+520}" xmlns="http://www.w3.org/2000/svg">{DEFS}'
    s += f'<rect x="0" y="0" width="{W}" height="{H}" fill="{SABLE}" stroke="#7a4a2e" stroke-width="20"/>'
    # base en bas à gauche (repère y vers le bas)
    s += f'<rect x="0" y="{H-420}" width="420" height="420" fill="#0a84ff"/><text x="210" y="{H-190}" font-size="70" fill="#fff" text-anchor="middle" font-weight="700">BASE</text>'
    s += f'<rect x="1100" y="{H-1200}" width="650" height="700" fill="none" stroke="#E07B12" stroke-width="8" stroke-dasharray="24 14"/><text x="1425" y="{H-1240}" font-size="52" text-anchor="middle" fill="#A35405">zone de l\'échantillon</text>'
    s += f'<rect x="1400" y="{H-880}" width="80" height="80" fill="#c8a47a" stroke="#7a5a36" stroke-width="6"/>'
    for x, y, r in [(800, 700, 110), (1350, 300, 90), (500, 1100, 80)]:
        s += roche(x, H - y, r)
    s += f'<rect x="0" y="{H+40}" width="{W}" height="120" fill="#F4F6FA" stroke="#204394" stroke-width="5"/><text x="{W/2}" y="{H+120}" font-size="56" text-anchor="middle" fill="#204394">zone du pilote (derrière le terrain)</text>'
    s += cote(0, -110, W, -110, "2,00 m", 0, -25)
    s += f'<line x1="{W+90}" y1="0" x2="{W+90}" y2="{H}" stroke="#1B2440" stroke-width="5" marker-start="url(#m)" marker-end="url(#m)"/><text x="{W+130}" y="{H/2}" font-size="64" fill="#1B2440" transform="rotate(90 {W+130} {H/2})" text-anchor="middle">1,40 m</text>'
    s += cote(0, H+230, 420, H+230, "42 cm", 0, 75)
    return s + '</svg>'

def plan_signal():
    W, H = 1400, 1000
    s = f'<svg viewBox="-160 -200 {W+320} {H+420}" xmlns="http://www.w3.org/2000/svg">{DEFS}'
    s += f'<rect x="0" y="0" width="{W}" height="{H}" fill="{SABLE}" stroke="#7a4a2e" stroke-width="20"/>'
    s += f'<rect x="450" y="250" width="500" height="500" fill="#0a84ff"/><text x="700" y="290" dy="40" font-size="56" fill="#fff" text-anchor="middle" font-weight="700">BASE</text>'
    s += f'<g transform="translate(700 520)"><rect x="-75" y="-60" width="150" height="120" rx="16" fill="#2f7de1"/><path d="M0 -95 L18 -65 L-18 -65z" fill="#1B2440"/></g>'
    s += f'<text x="700" y="{H-60}" font-size="52" text-anchor="middle" fill="#5d3a24">jury et public de ce côté</text>'
    s += cote(0, -110, W, -110, "1,40 m", 0, -25) + cote(450, H+90, 950, H+90, "50 cm", 0, 80)
    s += f'<line x1="{W+90}" y1="0" x2="{W+90}" y2="{H}" stroke="#1B2440" stroke-width="5" marker-start="url(#m)" marker-end="url(#m)"/><text x="{W+130}" y="{H/2}" font-size="64" fill="#1B2440" transform="rotate(90 {W+130} {H/2})" text-anchor="middle">1,00 m</text>'
    return s + '</svg>'

def bareme(lignes):
    total = sum(p for _, p in lignes)
    t = '<table><tr><th>Ce qui rapporte des points</th><th>Points</th></tr>'
    t += ''.join(f'<tr><td>{l}</td><td class="pts">{p if p > 0 else ""}</td></tr>' if p >= 0 else f'<tr><td>{l}</td><td class="pts">{p}</td></tr>' for l, p in lignes)
    return t + f'<tr class="total"><td>Total</td><td class="pts">{total} pts</td></tr></table>'

def doc(n, titre, resume, corps):
    return f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Mission rover · Règlement {n} · {titre}</title><style>{CSS}</style></head><body>
<header><div><div class="sur">Mission rover · Sauver la base martienne · Règlement</div><h1>{titre}</h1></div><div class="num">{n}</div></header>
<p class="resume">{resume}</p>
{corps}
<footer>Design PEI 3 · Cinéma et héros · Défi d'entraînement de la classe. Les dimensions sont celles du simulateur du cours. En cas de doute, l'arbitre (le professeur) décide.</footer>
</body></html>'''

R = {}
R["1-champ-de-roches"] = doc(1, "La traversée du champ de roches",
 "Le rover part seul, sans pilote, traverse un champ de roches placées au hasard et s'arrête dans la base bleue.", f"""
<h2>Article 1 · Le terrain</h2>
<div class="plan">{plan_roches()}</div>
<ul>
  <li>Terrain de <b>2,40 m × 1,40 m</b>, entouré d'un rebord. Sol clair (couleur sable).</li>
  <li><b>Base</b> : bande bleue de 34 cm de large, sur tout le côté droit.</li>
  <li><b>Départ</b> : carré de 30 cm au milieu du côté gauche. Le rover y est posé, l'avant tourné vers la base.</li>
  <li><b>Roches</b> : de 7 à 13 objets de 14 à 26 cm de diamètre et d'au moins 10 cm de haut, posés dans la zone des roches. Il reste toujours au moins 19 cm entre deux roches.</li>
  <li><b>Les roches sont replacées au hasard avant chaque essai</b>, par l'arbitre, à l'aide de dés. L'équipe ne connaît pas leur place avant le départ.</li>
</ul>
{COMMUN_ROVER}
<h2 class="saut">Article 3 · Le déroulement</h2>
<ol>
  <li>L'équipe pose le rover dans le carré de départ. L'arbitre place les roches.</li>
  <li>Au signal de l'arbitre, un membre de l'équipe lance le programme (un seul appui). Le chronomètre démarre.</li>
  <li>Ensuite, <b>personne ne touche le rover</b> : pas de télécommande, pas de câble.</li>
  <li>L'essai s'arrête quand le rover est arrêté dans la base, au bout de <b>2 minutes</b>, ou sur décision de l'arbitre.</li>
  <li>Chaque équipe a <b>2 essais</b>. On garde le meilleur.</li>
</ol>
<h2>Article 4 · Les points</h2>
{bareme([("Le rover atteint la base (ses deux roues dans la zone bleue)", 10),
         ("Le rover s'arrête seul dans la base et y reste", 3),
         ("Le rover affiche « Base atteinte » (ou un message équivalent) sur son écran", 2),
         ("Temps : moins de 60 s : 5 pts · de 60 à 90 s : 3 pts · de 90 à 120 s : 1 pt", 5)])}
<p><b>Pénalité :</b> −1 point par choc contre une roche ou contre le rebord (5 points de pénalité au plus).</p>
<h2>Article 5 · Cas particuliers</h2>
<ul>
  <li>Une roche déplacée par le rover reste où elle est.</li>
  <li>Le rover qui sort du terrain ou qui est touché par un membre de l'équipe : essai terminé, 0 point pour cet essai.</li>
  <li>Le rover qui ne bouge plus pendant 15 secondes : l'essai s'arrête, les points déjà gagnés comptent.</li>
</ul>
<p class="att">Le rover ne connaît pas la place des roches : seul son <b>capteur à ultrasons</b> peut les voir. Un programme qui fait « avancer de 50 cm, tourner à gauche… » ne marchera pas deux fois.</p>
""")

R["2-echantillon"] = doc(2, "L'échantillon",
 "Le pilote conduit le rover à la télécommande jusqu'à l'échantillon, le ramasse avec un instrument et le rapporte dans la base.", f"""
<h2>Article 1 · Le terrain</h2>
<div class="plan">{plan_echantillon()}</div>
<ul>
  <li>Terrain de <b>2,00 m × 1,40 m</b>, entouré d'un rebord. Sol clair.</li>
  <li><b>Base</b> : carré bleu de 42 cm dans le coin en bas à gauche. Le rover part de la base.</li>
  <li><b>Trois roches fixes</b> (plan ci-dessus), de 16 à 22 cm de diamètre.</li>
  <li><b>L'échantillon</b> : un cube de <b>8 cm</b> de côté, en carton, de 100 g au plus. L'arbitre le pose au hasard dans la zone de l'échantillon, avant chaque essai.</li>
</ul>
{COMMUN_ROVER}
<ul><li>Pour cette épreuve, le rover porte un <b>instrument pour ramasser</b> (pelle, pince, fourche…). Il peut être fixe ou bougé par <b>un servomoteur au plus</b>.</li></ul>
<h2 class="saut">Article 3 · Le déroulement</h2>
<ol>
  <li>Le <b>pilote</b> reste dans la zone du pilote, derrière le terrain. Il pilote avec la télécommande (clavier, tablette ou téléphone).</li>
  <li>Le pilote peut lancer des <b>actions préprogrammées</b> (une touche = une suite d'actions).</li>
  <li>Un <b>copilote</b> peut guider le pilote à voix haute. Il ne touche ni le rover ni la télécommande.</li>
  <li>L'essai dure <b>3 minutes</b> au plus. Il s'arrête quand l'échantillon est posé dans la base et que le rover s'en est écarté.</li>
  <li>Chaque équipe a <b>2 essais</b>. On garde le meilleur.</li>
</ol>
<h2>Article 4 · Les points</h2>
{bareme([("Le rover touche l'échantillon", 3),
         ("Le rover soulève ou retient l'échantillon et le déplace d'au moins 20 cm", 5),
         ("L'échantillon est posé <b>entièrement</b> dans la base, et le rover ne le touche plus", 8),
         ("Temps : moins de 90 s : 4 pts · de 90 à 150 s : 2 pts", 4)])}
<p><b>Pénalité :</b> −1 point par choc contre une roche (3 points de pénalité au plus).</p>
<h2>Article 5 · Cas particuliers</h2>
<ul>
  <li>L'échantillon tombe : il reste où il est, le pilote peut le reprendre.</li>
  <li>Le rover est bloqué : l'équipe peut demander à le reposer dans la base (−2 points). L'échantillon revient à sa place de départ.</li>
  <li>Une main touche l'échantillon : essai terminé.</li>
</ul>
<p class="att">L'échantillon est placé au hasard : il faut un instrument qui le ramasse <b>quel que soit l'angle</b> d'arrivée du rover.</p>
""")

R["3-signal"] = doc(3, "Le signal",
 "Arrivé à la base, le rover envoie à la base un signal de lumières, de sons et de petits mouvements, en rythme.", f"""
<h2>Article 1 · Le terrain</h2>
<div class="plan">{plan_signal()}</div>
<ul>
  <li>Terrain de <b>1,40 m × 1,00 m</b>. La base est un carré bleu de <b>50 cm</b> au centre.</li>
  <li>Le rover est posé au centre de la base, l'avant tourné vers le fond du terrain.</li>
  <li>L'arbitre fait entendre un <b>battement régulier : 100 battements par minute</b> (un métronome), du début à la fin.</li>
</ul>
{COMMUN_ROVER}
<h2 class="saut">Article 3 · Le déroulement</h2>
<ol>
  <li>L'équipe annonce au jury ce que veut dire son signal (exemple : « Mission réussie, échantillon à bord »).</li>
  <li>Au signal de l'arbitre, un membre de l'équipe lance le programme (un seul appui). Personne ne touche ensuite le rover.</li>
  <li>Le signal dure <b>entre 10 et 20 secondes</b>.</li>
  <li>Le rover reste dans la base pendant tout le signal (il peut tourner, avancer et reculer un peu).</li>
  <li>Chaque équipe a <b>2 essais</b>. On garde le meilleur.</li>
</ol>
<h2>Article 4 · Les points</h2>
{bareme([("Au moins 3 couleurs différentes sur les LED", 3),
         ("Au moins 3 notes différentes", 3),
         ("En rythme : chaque changement tombe sur un battement (jury : 0 à 6)", 6),
         ("Au moins un mouvement du rover, sans sortir de la base", 2),
         ("Une fin claire : LED éteintes ou fixes, sons arrêtés, rover immobile", 2),
         ("Le signal est facile à reconnaître et à retenir (jury : 0 à 4)", 4)])}
<p><b>Pénalités :</b> signal de moins de 10 s ou de plus de 20 s : −2 points. Rover sorti de la base : −2 points.</p>
<p class="att">« En rythme » ne veut pas dire « vite ». Une note trop longue décale tout ce qui suit : vérifie la durée de chaque note.</p>
""")

R["4-habillage"] = doc(4, "L'habillage du rover",
 "Le jury note l'allure, la solidité et la fabrication du rover équipé, ainsi que son dossier de dessins cotés.", f"""
<h2>Article 1 · Ce qui est présenté</h2>
<ul>
  <li>Le <b>rover équipé</b> de ses instruments et de son habillage, tel qu'il a passé les épreuves 1 à 3.</li>
  <li>Un <b>dossier</b> : pour chaque pièce ajoutée, un <b>dessin coté</b> (fait à la main ou avec Tinkercad ou FreeCAD) et une ligne qui dit comment elle a été fabriquée (à la main ou en impression 3D).</li>
  <li>Une <b>présentation orale</b> d'une minute par l'équipe.</li>
</ul>
{COMMUN_ROVER}
<ul><li>L'habillage peut être en carton, en papier, en tissu, en bois léger ou imprimé en 3D. Il ne doit pas gêner les roues.</li></ul>
<h2>Article 3 · Le déroulement</h2>
<ol>
  <li>L'équipe pose le rover et le dossier sur la table du jury.</li>
  <li>Le jury fait le <b>test de solidité</b> : il soulève le rover, le pose, puis le fait rouler sur 1 m. Rien ne doit tomber.</li>
  <li>Le jury retire et remet un instrument avec l'équipe : moins de 2 minutes.</li>
  <li>L'équipe présente son rover en une minute.</li>
</ol>
<h2 class="saut">Article 4 · Les points (grille du jury)</h2>
{bareme([("Solidité : rien ne tombe au test", 4),
         ("Capteurs, écran, interrupteur et prise libres", 3),
         ("Allure : le rover est reconnaissable et donne une identité à l'équipe", 4),
         ("Fixations propres et démontables en moins de 2 minutes", 3),
         ("Dossier : un dessin coté juste et lisible pour chaque pièce ajoutée", 4),
         ("Présentation orale claire, en une minute", 2)])}
<p><b>Pénalité :</b> rover équipé plus grand que la boîte de 25 × 25 × 30 cm : −3 points.</p>
<h2>Article 5 · Classement de la mission</h2>
<p>Le classement de la mission additionne les 4 épreuves (80 points). En cas d'égalité, l'équipe la plus rapide à l'épreuve 1 passe devant.</p>
<p class="att">Un beau rover qui perd une pièce au premier virage ne sert à rien à la base : pense <b>solide</b> avant de penser joli.</p>
""")

out = sys.argv[1]; os.makedirs(out, exist_ok=True)
for k, v in R.items():
    open(os.path.join(out, f"reglement-{k}.html"), "w", encoding="utf-8").write(v)
print("ok", list(R))
