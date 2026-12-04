exec(open('/tmp/claude-0/tr/p2ren.py').read())
ALT='Two messaging screens. Discussion A, “Lawson family”: the grandmother in Kara sends a voice message, Koffi in Paris a photo of the baby, Aunt Edem in Montréal sends her share for Ama&#x27;s school fees, Ama in Lomé says thank you. Discussion B, “MYP 2 B – School”: Yao asks for page 45, Afi sends it; an unknown account makes fun of a photo of Sena, several students laugh, then “Sena left the group”.'
EN = [
'Presentation · Interactions · Design MYP 2',
'<span class="balise-deco" aria-hidden="true" style="position:absolute;right:16px;top:14px;font-family:var(--f-mono);font-size:2rem;color:rgba(255,255,255,.35)">&lt;/&gt;</span>',
"Design MYP 2 · Units 3 and 4 · Unit presentation",
'<span>Interactions</span>',
'Statement of inquiry and concepts',
'Statement of inquiry',
'The Internet helps to strengthen community links.',
'<span>Key concept</span><b>Communities</b>',
'<span>Related concept</span><b>Collaboration</b>',
'<span>Global context</span><b>Identities and relationships</b>',
'<i>🏁</i> Final task',
'A <strong>website that protects users from harassment</strong>.',
'Assessed on criteria <strong>A, B, C and D</strong>.',
"<i>🧭</i> The unit path",
"<i>💭</i> Conceptual activity questions",
"<span><strong>Identify</strong> in your source the community (the people connected to each other) and the Internet tool it uses.</span>",
"<span><strong>Describe</strong> what this tool changes in the links between the members: what they can do together, or what pushes them apart.</span>",
'<span><strong>Explain</strong>, with two arguments taken from your source, under what conditions the Internet strengthens the links of this community instead of weakening them.</span>',
'<i>🔁</i> Design cycle',
"<b>Inquiring and analysing</b><small>Understand the problem and the need, research.</small><br><em>Starts with the conceptual activity</em>",
'<b>Developing ideas</b><small>Design specification, ideas, justified choice.</small>',
'<b>Creating the solution</b><small>Plan, make, adjust.</small>',
"<b>Evaluating</b><small>Test, measure the impact, improve.</small>",
ALT,
'<i>🔎</i> Conceptual activity',
"2 × 45 min · 4 expert groups",
'<span><b>G1</b>Family at a distance</span><span><b>G2</b>The online tontine</span>\n        <span><b>G3</b>Connected farmers</span><span><b>G4</b>Cyberbullying</span>',
'<a class="lien-btn" id="lien-activite" href="activite-conceptuelle.html">Open the activity →</a>',
'<i>📚</i> Unit content',
'Virtual communities',
'Social networks',
'Programming a site: HTML, CSS, components',
"<strong>Highlight:</strong> presentation to the Ministry of the Digital Economy.",
'<i>🤝</i> Community project',
'Propose to the student council a way to make class chat groups a place that brings all students closer, using the website.',
]
_POST=POST
def POST(out):
    out=_POST(out)
    R=[('activite:   ["2 × 45 min", "Découvrir, en groupes d\'experts, quand Internet rapproche une communauté et quand il l\'affaiblit."]','activite:   ["2 × 45 min", "Discover, in expert groups, when the Internet brings a community closer and when it weakens it."]'),
    ('cours:      ["≈ 1 h par chapitre", "Comment marche un site, HTML, CSS, boîtes, composants, plusieurs pages, vivre ensemble en ligne."]','cours:      ["≈ 1 h per chapter", "How a site works, HTML, CSS, boxes, components, several pages, living together online."]'),
    ('composants: ["", "Les pièces toutes prêtes de ton site : en-tête, menu, cartes, règles, messages…"]','composants: ["", "The ready-made pieces of your site: header, menu, cards, rules, messages…"]'),
    ('editeur:    ["", "Assembler ta page bloc par bloc, puis passer dans VS Code."]','editeur:    ["", "Put your page together block by block, then move to VS Code."]'),
    ('projet:     ["", "Concevoir ton site qui protège du harcèlement, en suivant le cycle de design, de A à D."]','projet:     ["", "Design your site that protects from bullying, following the design cycle, from A to D."]'),
    ('<span class="go">Ouvrir →</span>','<span class="go">Open →</span>'),('<span>Bientôt</span>','<span>Coming soon</span>'),
    ('l.textContent = "Activité : bientôt en ligne";','l.textContent = "Activity: online soon";'),
    ('images/u3-doc1-deux-discussions.png','images/u3-doc1-two-chats.png')]
    for a,b in R:
        assert a in out, a[:50]; out=out.replace(a,b)
    return out
