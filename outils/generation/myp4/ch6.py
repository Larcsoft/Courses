"""Chapter 6 · Game rules: mechanics and balance (paper prototype).  Depuis en/myp4/database-game : python3 ../../../outils/generation/myp4/ch6.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import *

MECA = tableau(["Mechanic", "What the player does", "Idea for Animal Farm"], [
    ["❓ Answer", "choose from 3 answers", "the heart of your quiz"],
    ["⏱️ Race against the clock", "answer before time runs out", "10 seconds per question, bonus for answering fast"],
    ["❤️ Lives", "lose a life for each mistake", "3 lives, like the 3 rules on the barn wall"],
    ["🎲 Chance", "roll a die, draw a card", "the windmill spins and chooses the theme"],
    ["🗺️ Move forward", "move a piece on a board", "cross the farm from the barn to the windmill"],
    ["🃏 Collect", "win cards or badges", "gather the 7 commandments"],
    ["⚔️ Compete", "play against another player", "the pigs against the other animals"],
])

contenu = f'''
{section("commencer", "Getting started", "Getting started", "💬", "A quiz is more than a list of questions", f"""
    <p class="lead">Ten questions in a row is a test, not a game. What makes people want to play are the <strong>rules</strong>: what you can win, lose, risk. Today, you invent the rules of your game and <strong>test them on paper</strong>, before writing a single line of code.</p>
    <p class="consigne large">Your game can be a <strong>board game</strong> (with the cards printed from Access) or a <strong>video game</strong>. In both cases, the rules are designed in the same way.</p>""")}
{section("essentiel", "Key ideas", "Key ideas", "💡", "The 4 ingredients of a game", mode_emploi([
    ("A goal", "What you must do to win: 20 points, reach the windmill, keep one life."),
    ("Mechanics", "The player's actions: answer, roll, move, collect."),
    ("Rules", "What is allowed, what is forbidden, and what happens after each action."),
    ("Balance", "Not too easy, not too hard, not too long: you want to play again."),
  ]))}
{section("mecaniques", "Mechanics", "", "", "1 · Choosing your mechanics", MECA + '<p class="prose">Choose <strong>2 or 3 mechanics</strong>, no more. Each one must serve your goal: helping players understand the message of the novel.</p>', niveau=2)}
{section("equilibre", "Balance", "", "", "2 · Balancing the game", tableau(["Setting", "Too little", "Too much", "How to adjust"], [
    ["Difficulty", "players get bored", "players give up", "start easy, then increase (levels 1, 2, 3 in your database)"],
    ["Chance", "the best player always wins", "knowledge is useless", "chance chooses the theme, not the winner"],
    ["Length", "no time to understand", "players lose interest", "a game of about 5 minutes"],
    ["Reward", "no wish to carry on", "points no longer mean anything", "+1 per right answer, limited speed bonus"],
  ]) + '<p class="prose">💡 Your database helps with balance: a <strong>Level</strong> field (1, 2, 3) in the Question table lets you draw the easy questions first.</p>', niveau=2)}
{section("prototype", "Paper prototype", "", "", "3 · The paper prototype and the test", mode_emploi([
    ("Write the rules", "One page at most: goal, materials, how a turn works, end of the game."),
    ("Make it quickly", "Cut-out cards, a die, counters, or screens drawn on paper."),
    ("Let others play", "Another group plays without you explaining: only with your rules page."),
    ("Note and correct", "What blocks, what bores, what makes people laugh. Change one rule, play again."),
  ]), niveau=2)}
{cahier("Game rules", [
    "A game = <strong>a goal</strong>, <strong>mechanics</strong>, <strong>rules</strong>, <strong>balance</strong>.",
    "I choose <strong>2 or 3 mechanics</strong> that serve the message of the novel.",
    "Balance can be adjusted: increasing difficulty, limited chance, short length, fair reward.",
    "I test my rules on <strong>paper</strong> before programming.",
  ])}
{exercices(
    associer("Goal, mechanic or rule?", ["Goal", "Mechanic", "Rule"], [
        ("Reach the windmill first", "Goal"), ("Roll the die", "Mechanic"),
        ("A wrong answer moves you back 2 squares", "Rule"), ("Collect the 7 commandments", "Goal")]),
    qcm("Players give up after 2 minutes. What should you change first?", ["Add colours", "Make the first questions easier", "Add 20 questions"], 1, "Increasing difficulty keeps players playing."),
    vraifaux("True or false?", [
        ("The more mechanics, the better the game.", False, "2 or 3 well-chosen mechanics are enough."),
        ("A paper prototype can be tested in 15 minutes.", True, "That is the point: you correct quickly, without coding."),
        ("During the test, I explain the rules out loud.", False, "Testers only have your rules page, like real players."),
    ]),
  )}
{ex_cahier("My paper prototype", [
    "Write the <strong>goal</strong> and choose <strong>2 or 3 mechanics</strong>, explaining how they serve the message of the novel.",
    "Write your <strong>rules page</strong>.",
    "Make the prototype and have it tested by another group; write down <strong>3 observations</strong>.",
    "Change at least <strong>one rule</strong> and explain why (you can reuse this in B and D).",
  ])}
{plus_loin(
    ("The game loop", "<p>Every game repeats a loop: <em>the game shows → the player acts → the game responds → start again</em>. Draw the loop of your game: it will become your algorithm in chapter 9.</p>"),
  )}
{bilan([
    "describe a game by its goal, mechanics, rules and balance;",
    "choose mechanics that serve the message;",
    "test rules with a paper prototype and improve them."
  ], "test the rules on paper before programming: correcting a sheet of paper costs less than correcting a program.")}
'''
chapitre(6, "06-game-rules.html", "Game rules", "Game rules: <span>mechanics and balance</span>", "about 2 h", contenu)
