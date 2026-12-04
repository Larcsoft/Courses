"""Unit presentation (index.html) and conceptual activity (conceptual-activity.html), MYP 4 · Legacy (Animal Farm).
Texte repris tel quel des fichiers anglais de l'enseignant (Creation\\U3\\MYP-4 - Legacy : presentation et student sheet).
Jamais la fiche enseignant ni le corrigé : le dépôt est public.  Depuis en/myp4/database-game : python3 ../../../outils/generation/myp4/presentation.py"""
import os, sys, html
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import ecrire

UNITE = "Legacy"
ENONCE = "Artistic achievements make us reflect on our societies."

def tete(titre, style=""):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titre} · {UNITE} · Design MYP 4</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="../../../commun/base.css">
<link rel="stylesheet" href="../../../commun/themes/atelier-graphique.css">
<link rel="stylesheet" href="../../../commun/menus.css">
<script>/* Dans une iframe : mode « intégré » (le menu de Google Sites remplace le nôtre), sauf si l'adresse contient ?complet (tout le site dans une seule iframe) */
(function(){{var d=document.documentElement,c=/[?&]complet/.test(location.search);try{{if(c)sessionStorage.setItem("complet","1");else c=sessionStorage.getItem("complet")==="1"}}catch(e){{}}var f=true;try{{f=self!==top}}catch(e){{}}if(f&&!c)d.classList.add("integre")}})();</script>
{style}
</head>
<body>'''

def bandeau(partie, silk, h1):
    return f'''<header class="board">
  <div class="board-in">
    <nav class="unite" data-partie="{partie}"></nav>
    <span class="balise-deco" aria-hidden="true" style="position:absolute;right:16px;top:14px;font-family:var(--f-mono);font-size:2rem;color:rgba(255,255,255,.35)">▦</span>
    <div>
      <p class="silk">{silk}</p>
      <h1>{h1}</h1>
    </div>
  </div>
</header>'''

STYLE_PRES = r'''<style>
/* PEI 4 : 3 étapes dans le parcours */
.etapes-u{grid-template-columns:repeat(3,minmax(0,1fr))!important}
@media (max-width:900px){.etapes-u{grid-template-columns:1fr 1fr!important}}
@media (max-width:480px){.etapes-u{grid-template-columns:1fr!important}}
/* Présentation de l'unité : tableau de bord en tuiles */
.pres{max-width:1120px;margin:0 auto;padding:28px 16px 56px;display:grid;gap:18px;grid-template-columns:repeat(6,minmax(0,1fr))}
.tuile{background:var(--surface);border:1.5px solid var(--line);border-radius:var(--r);padding:18px;display:grid;gap:12px;align-content:start}
.tuile h2{font-size:1.25rem;display:flex;align-items:center;gap:10px}
.tuile h2 i{font-style:normal;width:2rem;height:2rem;border-radius:50%;display:grid;place-items:center;background:var(--accent-soft);font-size:1rem}
.t-enonce{grid-column:span 4;background:var(--pcb);color:var(--pcb-ink);border:0;padding:24px}
.t-enonce .k{font-family:var(--f-mono);font-size:.74rem;letter-spacing:.14em;text-transform:uppercase;color:var(--silk)}
.t-enonce blockquote{margin:0;font-family:var(--f-display);font-size:clamp(1.3rem,2.6vw,1.8rem);font-weight:700;line-height:1.25}
.t-enonce blockquote::before{content:"“";color:var(--jaune)}.t-enonce blockquote::after{content:"”";color:var(--jaune)}
.concepts{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.concepts div{background:rgba(255,255,255,.1);border-radius:10px;padding:10px 12px}
.concepts div.large{grid-column:1/-1}
.concepts b{display:block;font-size:1.1rem}
.concepts span{font-family:var(--f-mono);font-size:.7rem;letter-spacing:.12em;text-transform:uppercase;color:var(--silk)}
.t-tache{grid-column:span 2;background:var(--accent);color:#fff;border:0}
.t-tache h2 i{background:rgba(255,255,255,.25)}
.t-tache p{font-size:1.1rem}
/* parcours de l'unité */
.t-parcours{grid-column:1/-1}
.etapes-u{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;counter-reset:e}
.etapes-u li{counter-increment:e}
.etapes-u a,.etapes-u .bientot{height:100%;display:grid;gap:6px;align-content:start;padding:14px;border-radius:var(--r);border:1.5px solid var(--line);background:var(--paper);color:inherit;text-decoration:none;position:relative}
.etapes-u a:hover{border-color:var(--accent)}
.etapes-u b{font-family:var(--f-display);font-size:1.15rem}
.etapes-u b::before{content:counter(e) ". ";color:var(--accent-ink)}
.etapes-u .duree{font-family:var(--f-mono);font-size:.78rem;color:var(--muted)}
.etapes-u .go{font-weight:700;color:var(--accent-ink)}
.etapes-u .bientot{opacity:.6;border-style:dashed}
.t-questions{grid-column:span 3}
.t-questions ol{margin:0;padding:0;list-style:none;display:grid;gap:12px;counter-reset:q}
.t-questions li{counter-increment:q;display:grid;grid-template-columns:2rem 1fr;gap:10px}
.t-questions li::before{content:counter(q);width:1.8rem;height:1.8rem;border-radius:50%;display:grid;place-items:center;background:var(--pcb);color:#fff;font-weight:700}
.t-cycle{grid-column:span 3}
.cycle{list-style:none;margin:0;padding:0;display:grid;gap:10px}
.cycle li{display:grid;grid-template-columns:2.2rem 1fr;gap:10px;align-items:start}
.cycle li > span{width:2.2rem;height:2.2rem;border-radius:50%;display:grid;place-items:center;background:var(--pcb);color:#fff;font-weight:800;font-family:var(--f-display)}
.cycle b{display:block}
.cycle small{color:var(--muted)}
.cycle em{display:inline-block;font-style:normal;font-size:.8rem;background:var(--accent-soft);color:var(--accent-ink);border-radius:99px;padding:0 .6rem;margin-top:2px}
.t-contenu{grid-column:span 2}
.t-contenu ul{margin:0;padding:0;list-style:none;display:grid;gap:6px}
.t-contenu li::before{content:"✓ ";color:var(--ok);font-weight:700}
.t-ac{grid-column:span 4;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);align-items:center}
.t-ac img{width:100%;height:auto;border-radius:8px;border:1px solid var(--line)}
.groupes{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.groupes span{background:var(--paper);border-radius:8px;padding:6px 10px;font-weight:700}
.groupes span b{color:var(--accent-ink);margin-right:4px}
.t-comm{grid-column:1/-1;border-left:6px solid var(--cyan)}
.lien-btn{justify-self:start;display:inline-block;background:var(--pcb);color:#fff;text-decoration:none;font-weight:700;border-radius:999px;padding:.45rem 1.1rem}
.lien-btn.a-venir{opacity:.5;pointer-events:none}
@media (max-width:900px){
  .pres{grid-template-columns:1fr}
  .pres > *{grid-column:1/-1!important}
  .etapes-u{grid-template-columns:1fr 1fr}
  .t-ac{grid-template-columns:1fr}
}
@media (max-width:480px){.etapes-u{grid-template-columns:1fr}.concepts{grid-template-columns:1fr}}
</style>'''

QUESTIONS = [
    ("Identify", "the artistic achievement presented in your source (artist, date, art form) and the social issue it deals with."),
    ("Describe", "how the artist represents this issue (characters, symbols, materials, colours…)."),
    ("Explain", ", with two arguments taken from your source, what this achievement makes us understand about society."),
    ("Justify", ", with an example from your source, why the artist uses art (a story, an image, an object) rather than saying things directly."),
]
def q_txt(v, t):
    return f"<strong>{v}</strong>{'' if t.startswith(',') else ' '}{t}"

ALT_DOC1 = ("Two red barn walls. At the beginning: “Our rules: 1. No animal shall sleep in a bed. 2. No animal shall drink alcohol. 3. All animals are equal.”, "
    "with a cow, a horse and a sheep. Later, the same wall with additions in yellow: “… in a bed with sheets”, “… alcohol to excess”, "
    "“… equal but some animals are more equal than others”, with a pig and a dog.")
DOC1 = "images/u3-doc1-barn-wall.png"

SECOURS = [
 [
  "Animal Farm is a novella written by George Orwell, published in 1945. The book tells the story of a group of animals who live on a farm and overthrow their human farmer. The animals then establish their own government, led by the pigs. However, over time, the pigs begin to abuse their power and the other animals start to rebel.",
  "The book is an allegory for the Soviet Union, and it critiques the Stalinist regime. Orwell believed that Stalinism was a form of authoritarianism, where those in power abused their authority and oppressed the people. Though described as a ‘fairy story’, Animal Farm derives nearly all of its events and characters from real historical events or groups of people.",
  "Here’s a brief analysis of the key themes in George Orwell’s Animal Farm. <strong>The Soviet Union</strong> Animal Farm broadly attacks all forms of totalitarianism. However, it specifically targets the then Soviet Union, which, in the decades before and during World War Two, became a totalitarian state under Stalin. The first section of the book parallels the final years of the 19th century, where Russia was ruled by Tsar Nicholas II and his family. Like Mr. Jones, the Tsar was seen as decadent and uncaring that millions of Russians were starving and angry. Just as the animals overthrow their oppressors at Manor Farm, so did the Russian people overthrow the Tsar via the Russian Revolution.",
  "However, a democratic coalition of animals which represent Lenin (Old Major), Stalin (Napoleon) and Trotsky (Snowball) quickly gives way to the consolidation of power among the pigs. The pigs then establish themselves as the new ruling class and manipulate the other animals into bending to their will, to the extent that some even confess to, and are executed for, imaginary crimes. Moreover, the blame for the failings of the harvest and the destruction of the windmill are laid at the feet of external forces or characters, such as the exiled Snowball.",
  "Just like Napoleon with Animalism, Stalin eventually abandoned the founding principles of the Russian Revolution in pursuit of tyrannical rule and the consolidation of his own power. The pigs’ journey into violent government and the adoption of human behaviours and even clothing demonstrate that they have become the oppressors that the revolution was initially designed to overthrow."
 ],
 [
  "Guernica is a world-famous painting by Pablo Picasso. It is one of the world's greatest anti-war paintings. It is a very large painting (a mural) which shows the bombing of the Spanish town of Guernica in 1937 during the Spanish Civil War.",
  "The Spanish Republican government asked Pablo Picasso to paint a large mural for an art exhibition in Paris. It shows how people, as well as animals, all suffer because of the tragedies of war. The painting soon became so famous that it was seen as a world symbol for peace. The fame of the painting helped to bring the Spanish Civil War to an end.",
  "Guernica is navy blue, black and white, 3.5 metre (11 ft) tall and 7.8 metre (25.6 ft) wide, a mural-size canvas painted in oil. It hangs in the Museo Reina Sofía in Madrid.",
  "Guernica shows a large, open room with people and animals who are suffering. A bull stands over a woman crying over a dead child in her arms. A horse falls in terrible pain as it dies after being run through with a spear. A dead soldier lies under the horse, his arm has been chopped off, but the hand grasps a shattered sword from which a flower grows. A light bulb shines strongly like an evil eye (the Spanish word for \"light bulb\" is \"bombilla\" which sounds like \"bomb\"). A female figure floats in, holding a lamp which is a symbol of hope. There are many other smaller details in the painting.",
  "The painting soon travelled to many countries. It was seen in several towns in the United States during the 1940s and early 1950s. The Spanish dictator Francisco Franco wanted it to come to Spain, but Picasso said that he would not allow it to go to Spain until Spain became a democratic country. Picasso died in 1973. Franco died in 1975 and Spain became a democratic country. The painting went to Spain in 1981 and it now hangs in an art gallery, the Museo Reina Sofía, in Madrid."
 ],
 [
  "In the olden days (you know, only a couple of decades ago), editorial cartoonists could draw a guy in a frumpled suit and trench coat wearing a fedora with a card reading \"PRESS\" sticking out of the band to represent the news media. Maybe holding a pencil and notepad. Or a camera with an absurdly large flash. And it would be universally recognized as a journalist. Well, a newspaper reporter, but those were pretty much the same thing.",
  "Nowadays, none of that is nearly as clear cut. So for the cartoon, I drew a person dressed in general work attire and labeled her \"News Media.\" This leaves an uncomfortable amount of room for interpretation. What I intended by \"news media\" is straight-up journalism, reporting, the sharing of information as observed by a trained professional. What I didn't intend was cable news, talking heads, carnival barkers, and the like. Unfortunately, those are often conflated, which is one of the reasons why the media in general is held in such low regard.",
  "Conversely, my demonic \"Social Media\" guy is probably too specific. I mean, social media also includes pithy memes and cat videos, and I think those are lovely. But it has proven itself to be by far the best spreader of disinformation that the world has ever seen, and that's the part that isn't so lovely."
 ],
 [
  "The artist and his assistants flattened and folded aluminum bottle tops and tied them together using copper wire. The pieces were then arranged into interlocking forms, each section interrupted by multicolored vertical strips of smaller bottle tops to create contrast. The different sections of the sculpture are punctuated and textured yet unified by using the same material.",
  "El Anatsui was almost in high school when Ghana gained its independence from Britain. The surge of African pride, Ghanaian and Nigerian nationalism, and the desire to make something new out of elements of African culture after colonialism was a sentiment shared by many African artists in the mid-20th century.",
  "Anatsui’s work expresses the history of the transatlantic slave trade, the current daily realities of global trade systems, and the desire to create new cultural material in Africa. The bottle tops used in this sculpture are part of a present-day industry built on colonial trade routes for slave labor, sugar, and rum.",
  "Since 1974 El Anatsui (originally from Ghana) has lived in Nsukka, Nigeria, where he is an art educator at the University of Nigeria-Nsukka. Primarily a sculptor, the artist has been well-known in the African art community for decades, especially for his wood sculptures, many of which were made from discarded wood materials.",
  "“Recycling and reuse” is a theme that appears throughout his most recent body of work, for which he has received international recognition and acclaim. Clothlike metal sculptures are carefully constructed by hand using discarded bottle caps and liquor packaging and then pieced together to create large, draping sculptures. When hung on the wall, these sculptures appear to be shimmering veils or waving tapestries. The artist’s early works created from these types of materials were inspired by Ghanaian kente cloth; his sculptures evoke the colors and patterns of this traditional form of weaving. His work also calls attention to the social and economic history of West Africa, specifically Ghana, where liquor was once traded for enslaved human beings. Often this same liquor was made from sugar cane in the Caribbean that had been harvested by enslaved African people. The title Lines That Link Humanity suggests the interconnected histories, fates, and circumstances of people and cultures worldwide."
 ]
]

# ---------------------------------------------------------------- presentation
pres = tete("Presentation", STYLE_PRES) + bandeau("presentation", "Design MYP 4 · Unit 3 · Animal Farm · Unit presentation",
    "<span>Legacy</span>") + f"""

<main class="pres">

  <section class="tuile t-enonce" aria-label="Statement of inquiry and concepts">
    <p class="k">Statement of inquiry</p>
    <blockquote>{ENONCE}</blockquote>
    <div class="concepts">
      <div><span>Key concept</span><b>Communities</b></div>
      <div><span>Related concept</span><b>Perspective</b></div>
      <div class="large"><span>Global context</span><b>Orientation in space and time</b></div>
    </div>
  </section>

  <section class="tuile t-tache" aria-labelledby="t-tache">
    <h2 id="t-tache"><i>🏁</i> Final task</h2>
    <p>A <strong>design specification and a quiz</strong> linked to <em>Animal Farm</em>.</p>
    <p>Assessed on criteria <strong>A, B, C and D</strong>.</p>
  </section>

  <section class="tuile t-parcours" aria-labelledby="t-parcours">
    <h2 id="t-parcours"><i>🧭</i> The unit pathway</h2>
    <ol class="etapes-u" id="etapes-u"></ol>
  </section>

  <section class="tuile t-questions" aria-labelledby="t-questions">
    <h2 id="t-questions"><i>💭</i> Conceptual activity questions</h2>
    <ol>
{chr(10).join(f"      <li><span>{q_txt(v,t)}</span></li>" for v,t in QUESTIONS)}
    </ol>
  </section>

  <section class="tuile t-cycle" aria-labelledby="t-cycle">
    <h2 id="t-cycle"><i>🔁</i> The design cycle</h2>
    <ol class="cycle">
      <li><span>A</span><div><b>Inquiring and analysing</b><small>Understand the problem and the need, research.</small><br><em>Starts with the conceptual activity</em></div></li>
      <li><span>B</span><div><b>Developing ideas</b><small>Design specification, ideas, justified choice.</small></div></li>
      <li><span>C</span><div><b>Creating the solution</b><small>Plan, make, adjust.</small></div></li>
      <li><span>D</span><div><b>Evaluating</b><small>Test, measure the impact, improve.</small></div></li>
    </ol>
  </section>

  <section class="tuile t-ac" aria-labelledby="t-ac">
    <img src="{DOC1}" alt="{html.escape(ALT_DOC1)}" width="1400" height="630">
    <div style="display:grid;gap:12px">
      <h2 id="t-ac"><i>🔎</i> Conceptual activity</h2>
      <p class="mono" style="color:var(--muted);font-size:.85rem">2 × 45 min · 4 expert groups</p>
      <div class="groupes">
        <span><b>G1</b>The novel</span><span><b>G2</b>The painting</span>
        <span><b>G3</b>The press cartoon</span><span><b>G4</b>The sculpture</span>
      </div>
      <a class="lien-btn" id="lien-activite" href="conceptual-activity.html">Open the activity →</a>
    </div>
  </section>

  <section class="tuile t-contenu" aria-labelledby="t-contenu">
    <h2 id="t-contenu"><i>📚</i> Unit content</h2>
    <ul>
      <li>Databases: Access (SQLite and Python as an option)</li>
      <li>Programming: Thunkable</li>
      <li>Digital product: modelling</li>
      <li>Physical product: product design</li>
    </ul>
  </section>

  <section class="tuile t-comm" aria-labelledby="t-comm">
    <h2 id="t-comm"><i>🤝</i> Community project</h2>
    <p>Propose to the reading club a quiz that helps students understand a Togolese or African work that makes people reflect on society.</p>
  </section>

</main>
<script src="unite.js"></script>
<script src="../../../commun/menus.js"></script>
<script>
/* Les étapes du parcours suivent la liste de unite.js (même ordre que le menu horizontal) */
(function(){{
  var infos = {{
    activite: ["2 × 45 min", "Discover, in expert groups, how a novel, a painting, a press cartoon and a sculpture make us reflect on society."],
    cours:    ["11 chapters", "Propaganda and fake news, databases (Merise, Access), game rules, interfaces, algorithm, online database, animals in 3D."],
    projet:   ["", "Design your Animal Farm quiz by following the design cycle, from A to D."]
  }};
  var h = "";
  (window.UNITE ? UNITE.parties : []).forEach(function(p){{
    if(p.id === "presentation") return;
    var i = infos[p.id] || ["", ""];
    h += p.pret
      ? '<li><a href="' + p.fichier + '"><b>' + p.titre + '</b><span class="duree">' + i[0] + '</span><span>' + i[1] + '</span><span class="go">Open →</span></a></li>'
      : '<li><span class="bientot"><b>' + p.titre + '</b><span class="duree">' + i[0] + '</span><span>' + i[1] + '</span><span>Coming soon</span></span></li>';
  }});
  document.getElementById("etapes-u").innerHTML = h;
  var act = (window.UNITE ? UNITE.parties : []).filter(function(p){{ return p.id === "activite"; }})[0];
  if(act && !act.pret){{ var l = document.getElementById("lien-activite"); l.classList.add("a-venir"); l.textContent = "Activity: coming soon"; l.removeAttribute("href"); }}
}})();
</script>
</body>
</html>
"""
ecrire("index.html", pres)

# ---------------------------------------------------------------- conceptual activity
def prose(t): return f'<div class="prose"><p>{t}</p></div>'
def secours(paras): return '<div class="callout"><div class="ct">Backup text</div>' + "".join(f"<p>{p}</p>" for p in paras) + "</div>"
def lien(url, n): return f'<a href="{url}" target="_blank" rel="noopener noreferrer">Source no. {n}</a>'

SOURCES = [
 ("https://www.historyhit.com/culture/animal-farm-summary-and-themes/", "History Hit — “Animal Farm by George Orwell – Summary and Themes”"),
 ("https://simple.wikipedia.org/wiki/Guernica_(Picasso)", "Simple English Wikipedia — “Guernica (Picasso)”"),
 ("https://www.michiganpublic.org/opinion/2021-09-10/auchters-art-news-media-vs-social-media", "Michigan Public — “Auchter's Art: News media vs. social media” (John Auchter, 10 September 2021)"),
 ("https://learn.ncartmuseum.org/artwork/lines-that-link-humanity/", "North Carolina Museum of Art, NCMALearn — El Anatsui, “Lines That Link Humanity” (2008)"),
]

GROUPES = [
 ("g1", "📖", "The novel",
  "read the beginning of the article, from <strong>“Animal Farm is a novella…”</strong> to the end of the paragraph <strong>“Just like Napoleon with Animalism…”</strong> (one block, with the part “The Soviet Union”)", None),
 ("g2", "🎨", "The painting", "the whole article (5 paragraphs)", None),
 ("g3", "✒️", "The press cartoon",
  "look at the cartoon at the top of the page, then read the whole text under it, from <strong>“In the olden days…”</strong> to <strong>“…the part that isn't so lovely”</strong> (one block, 3 paragraphs).",
  "John Auchter, an American press cartoonist, explains his own cartoon."),
 ("g4", "🗿", "The sculpture",
  "read from <strong>“The artist and his assistants flattened…”</strong> to the end of the paragraph <strong>“Recycling and reuse is a theme…”</strong> (one block, 5 paragraphs).",
  "El Anatsui is a sculptor born in Ghana who lives in Nsukka, Nigeria."),
]

def groupe(i, g):
    gid, ico, nom, passage, aide = g
    url, titre = SOURCES[i]
    h = f'<section id="{gid}" data-menu="G{i+1} · {nom}" data-niveau="2" class="bloc-ac groupe"><h2><i aria-hidden="true">{ico}</i>Group {i+1} — {nom}</h2>'
    h += prose(f"<strong>Source:</strong> {lien(url, i+1)} — {titre}")
    h += prose(f"<strong>Passage to read:</strong> {passage}")
    if aide: h += prose(aide)
    h += prose("Read the whole passage below; it is also the backup text if the website cannot be reached.")
    return h + secours(SECOURS[i]) + "</section>"

ETAPES_PONT = [
 "Step 1 — Divide the page into two columns: on the left “In the work”, on the right “In society”. Write above them the link between them: “represents”.",
 "Step 2 — While a group's expert presents, <strong>identify</strong> the work in their source (title, artist, date, art form) and write it as the title of its row, in the group's colour (G1 to G4).",
 "Step 3 — On the same row, write on the left a symbol of the work (a character, an image, a material) and on the right what it represents in society.",
 "Step 4 — Connect the two with a “bridge” (an arc drawn in pencil) and write on it the word “represents”. You need at least one bridge per work.",
 "Step 5 — Under the map, write what the 4 works have in common, then a conclusion that starts with “So” and restates the statement of inquiry.",
 "Step 6 — Check the map: 4 works, at least 4 complete “represents” bridges, the common point and the conclusion.",
]

act = tete("Conceptual activity") + bandeau("activite", "Design MYP 4 · Legacy · 2 × 45 min · student sheet",
    "Conceptual activity: <span>art that makes us think</span>") + f"""
<div class="avec-sections">
<nav class="sections"></nav>
<main class="fiche">
<p class="lead"><strong>Statement of inquiry:</strong> {ENONCE}</p>

<section id="induction" data-menu="Induction" class="bloc-ac"><h2><i aria-hidden="true">🔍</i>Part 1 — induction</h2><figure class="doc"><figcaption>Document 1: the rules written on the barn wall, at the beginning and a few years later</figcaption><img src="{DOC1}" loading="lazy" alt="{html.escape(ALT_DOC1)}" width="1400" height="630"><div class="credit">Picture created for the activity (2026-11-23), after the rules of George Orwell's “Animal Farm” (1945)</div></figure>
{prose("<strong>Step 1 — What I see (7 min):</strong> In pairs, compare the two walls in document 1. <strong>Identify</strong> the words that were added, then <strong>state</strong> who benefits from these changes (the animals that appear on the second wall).")}
{prose("<strong>Step 2 — The challenge (5 min):</strong> This wall comes from a 1945 novel in which animals drive out their farmer to live as equals. <strong>Justify</strong> in your notebook, in one or two sentences, why a writer tells a story about animals to speak about humans, instead of writing directly what he thinks.")}
{prose("<strong>Step 3 — What I think (3 min):</strong> Read the statement of inquiry below: it is what you must remember at the end of the activity. <strong>List</strong> other artistic achievements (song, film, drawing…) that have made you think.")}
{prose("<strong>Statement of inquiry:</strong> " + ENONCE)}
{prose("On your own, <strong>list</strong> in your notebook what you know (“Before the activity, I know that…”), then <strong>state</strong> what you think about the statement (“I think that…”).")}</section>
<section id="exploration" data-menu="Exploration" class="bloc-ac"><h2><i aria-hidden="true">🧭</i>Part 2 — exploration</h2>{prose("Each group reads a different source and answers the same questions. Your group becomes the expert on its source:")}<ul class="checks">{"".join(f"<li><span>Group {i+1} — {g[2]}</span></li>" for i,g in enumerate(GROUPES))}</ul></section>
{chr(10).join(groupe(i,g) for i,g in enumerate(GROUPES))}
<section id="questions" data-menu="Questions" class="bloc-ac"><h2><i aria-hidden="true">❓</i>Questions (the same for all 4 groups)</h2>{"".join(f'<div class="qcard"><div class="qn">{n+1}</div><div><div class="qt">{q_txt(v,t)}</div></div></div>' for n,(v,t) in enumerate(QUESTIONS))}{prose("Write the answers in your notebook (or on your work medium); you will use them to present your source to the other groups.")}</section>
<section id="tri-partage" data-menu="Sorting and sharing" class="bloc-ac"><h2><i aria-hidden="true">🗣️</i>Part 3 — sorting and sharing</h2>{prose("Each group sends its expert to present its source to the class. Listen to each expert and, at the same time, <strong>construct</strong> the class bridge map: it is the result of the sharing.")}{prose("<strong>Bridge map:</strong> <strong>Construct</strong> a bridge map on a page of your notebook, following the steps below.")}<ul class="checks">{"".join(f"<li><span>{e}</span></li>" for e in ETAPES_PONT)}</ul>{prose("Write down in your notebook (or on your work medium) the synthesis given by the teacher.")}{prose("<strong>Analogy:</strong> <strong>Identify</strong> in another field (tales, proverbs, songs…) a way of making people reflect on society without naming it directly, and <strong>explain</strong> the similarity with an artistic achievement.")}{prose("<strong>Compare:</strong> Read again what you wrote at the start (“Before the activity, I know that…”, “I think that…”) and your answer to the challenge, then <strong>explain</strong> what has changed.")}</section>
<section id="projets" data-menu="Projects" class="bloc-ac"><h2><i aria-hidden="true">🚀</i>Part 4 — projects</h2>{prose("<strong>4.1 — Design project:</strong> In pairs, <strong>list</strong> three difficulties a student of your age may have in understanding the message of <em>Animal Farm</em> (vocabulary, history of the Russian Revolution, symbols…). <strong>Identify</strong> the one that a digital quiz could help to overcome: it is the starting point of the specifications of the final task.")}{prose("<strong>4.2 — Community project:</strong> The reading club of a school in Lomé wants to help students discover a Togolese or African work that makes people reflect on society (a book, a song, a sculpture, a film). <strong>Present</strong> to the club a proposal that reuses your quiz, so that students understand the message of this work.")}</section>
<section id="bibliographie" data-menu="Bibliography" class="bloc-ac"><h2><i aria-hidden="true">📚</i>Bibliography</h2><ul class="src">{"".join(f'<li><span><strong>[{i+1}]</strong> {t}. <a href="{u}" target="_blank" rel="noopener noreferrer">{html.escape(u)}</a>. Accessed 21 September 2026.</span></li>' for i,(u,t) in enumerate(SOURCES))}</ul></section>

<section class="bilan" aria-label="What next">
  <h2>✅ What next?</h2>
  <p>You have discovered how a work of art makes us reflect on society without saying it directly. In the course, you will learn to organise knowledge about <em>Animal Farm</em> in a database, then turn it into a quiz.</p>
  <div class="suite"><span>Next: <strong>the course</strong></span><a class="hors-sites" href="course.html">Open the course →</a><span class="dans-sites">Click “Course” in the site menu</span></div>
</section>
</main>
</div>
<script src="unite.js"></script>
<script src="../../../commun/menus.js"></script>
</body>
</html>
"""
ecrire("conceptual-activity.html", act)
