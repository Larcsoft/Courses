"""Chapter 1 · Propaganda then, fake news now.  Depuis en/myp4/database-game : python3 ../../../outils/generation/myp4/ch1.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import *

PROCEDES = tableau(["Technique", "In the novel", "Today"], [
    ["🔁 <strong>Repeat</strong> a slogan", "The sheep bleat “Four legs good, two legs bad!” to drown out the debates.", "The same message copied thousands of times by fake accounts."],
    ["✏️ <strong>Rewrite</strong> the past", "Squealer changes the rules on the barn wall at night (document 1).", "A retouched photo or quote, a video cut to change its meaning."],
    ["🎯 Blame a <strong>scapegoat</strong>", "Everything that goes wrong is the fault of Snowball, who was driven off the farm.", "Blaming a whole group for a problem."],
    ["📊 Drown people in <strong>numbers</strong>", "Squealer reads out lists of figures that prove everything is getting better.", "A “shock figure” with no source, or a misleading graph."],
    ["😨 Create <strong>fear</strong>", "“Do you want Jones to come back?” silences every criticism.", "An alarming headline that makes you share before checking."],
])

INDICES = tableau(["Where to look", "Possible clue of a generated or edited image"], [
    ["✋ Hands, teeth, ears", "extra or melted fingers, jewellery blending into the skin"],
    ["🔤 Text in the image", "distorted letters, signs that make no sense"],
    ["💡 Light and shadows", "shadows going in different directions, impossible reflections"],
    ["🧱 Background", "melting objects, straight lines that wave, a “copy-pasted” crowd"],
    ["✨ Overall look", "skin too smooth, everything perfect, “too good to be true” style"],
])

contenu = f'''
{section("commencer", "Getting started", "Getting started", "💬", "Who changed the barn wall?", f"""
    <p class="lead">In the conceptual activity, you saw that the rules on the barn wall change during the night, and that Squealer “rewrites the past to his advantage”. Orwell was writing in 1945, but John Auchter's cartoon (2021) shows the same danger on social media.</p>
    <p class="consigne large"><strong>Your quiz will have to help students understand this message.</strong> To write good questions, you first need to recognise manipulated information, in the novel and today.</p>""")}
{section("essentiel", "Key ideas", "Key ideas", "💡", "Propaganda, fake news, generated content", mode_emploi([
    ("Propaganda", "An organised message that makes people think or act in a certain way, for the benefit of whoever spreads it."),
    ("Fake news", "False or misleading information, shared on purpose or by mistake."),
    ("AI-generated content", "A text, image, voice or video made by a program, which can imitate reality."),
    ("My reflex", "Before believing or sharing: who? when? where from? does another source confirm it?"),
  ]))}
{section("procedes", "Techniques", "", "", "1 · Propaganda techniques, then and now", PROCEDES, niveau=2)}
{section("indices", "Spotting AI", "", "", "2 · Spotting an AI-generated image", INDICES + """
    <p class="prose">⚠️ These clues <strong>disappear</strong> as the tools improve. An image with no flaws is therefore not proof. What always works is the <strong>method</strong> below.</p>""", niveau=2)}
{section("methode", "The method", "", "", "3 · The 5-question method", mode_emploi([
    ("Who is publishing?", "A well-known account, a news outlet, a stranger? How long has the account existed?"),
    ("When and where?", "Do the date and place match what is shown?"),
    ("Where does the image come from?", "A reverse image search finds the first time it was published."),
    ("Who else says it?", "Do two serious, independent sources confirm it?"),
    ("How does it make me feel?", "Very strong anger or fear: this is the moment to slow down."),
  ]), niveau=2)}
{cahier("Propaganda and fake news", [
    "<strong>Propaganda</strong>: an organised message that makes people think or act in a certain way.",
    "Five techniques: <strong>repeat, rewrite the past, blame a scapegoat, drown people in numbers, create fear</strong>.",
    "An AI-generated image may have flaws (hands, text, shadows), but <strong>no flaws proves nothing</strong>.",
    "My method: <strong>who? when and where? where does the image come from? who else says it? how does it make me feel?</strong>",
  ])}
{exercices(
    associer("Which propaganda technique?", ["Repeat", "Rewrite the past", "Scapegoat", "Create fear"], [
        ("“Four legs good, two legs bad!”", "Repeat"),
        ("“No animal shall sleep in a bed… with sheets”", "Rewrite the past"),
        ("“It's Snowball's fault again!”", "Scapegoat"),
        ("“Do you want Jones to come back?”", "Create fear")]),
    vraifaux("True or false?", [
        ("An image with no flaws must be a real photo.", False, "Recent tools produce images with no visible flaws: you need to check the source."),
        ("A reverse image search can find the first time an image was published.", True, "It is one of the best reflexes."),
        ("Information shared by lots of people must be true.", False, "Repetition is precisely a propaganda technique."),
        ("A message that makes me very angry should be checked before I share it.", True, "Strong emotions push us to share without thinking.")]),
    qcm("In the novel, who is the “master of propaganda”?", ["Boxer", "Squealer", "Old Major"], 1, "Squealer, Napoleon's spokesperson, convinces every animal and changes the laws at night."),
    ordre("Put the method in a logical order.", ["Who is publishing?", "When and where?", "Where does the image come from?", "Who else says it?"], "Start from the source, then trace it back to its origin and cross-check."),
  )}
{ex_cahier("Three questions for my future quiz", [
    "Choose <strong>two techniques</strong> from the table.",
    "For each one, write a quiz question that links <strong>the novel</strong> and <strong>today</strong>, with the right answer and two believable wrong answers.",
    "Write a third question, “<strong>Real or manipulated?</strong>”, based on an invented example of a social media post.",
    "For each question, note the <strong>source</strong> that lets you check the right answer. These questions will go into your database in chapter 4.",
  ])}
{plus_loin(
    ("Games that train you against fake news", "<p>Researchers have created games where the player makes fake news themselves, to learn to recognise the tricks. It works like a “vaccine”: you train on a small dose. Your quiz can draw on this idea.</p>"),
    ("The final slogan", "<p>At the end of the novel, only one rule is left on the wall: “All animals are equal, but some animals are more equal than others.” Explain in one sentence why this rule contradicts itself.</p>"),
  )}
{bilan([
    "define propaganda and fake news;",
    "recognise five propaganda techniques in the novel and today;",
    "list clues of an AI-generated image, and their limits;",
    "apply the 5-question method before sharing."
  ], "content can look perfect and still be false: I check the source, not just the appearance.")}
'''
chapitre(1, "01-propaganda.html", "Propaganda and fake news", "Propaganda then, <span>fake news</span> now", "about 1 h", contenu)
