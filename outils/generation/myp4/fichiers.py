"""Fichiers de départ (anglais) : files/animal-farm-starter.xlsx (chapter 2) et files/main_screen.py (chapter 10).
Depuis en/myp4/database-game : python3 ../../../outils/generation/myp4/fichiers.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from donnees import PERSONNAGES, QUESTIONS

P = {p[0]: p for p in PERSONNAGES}
wb = Workbook()
ws = wb.active; ws.title = "All-in-one"
ws.append(["Question", "Right answer", "Wrong 1", "Wrong 2", "Theme", "Character", "Species", "Role", "Represents"])
lignes = [[q[1], q[2], q[3], q[4], q[5], P[q[6]][1], P[q[6]][2], P[q[6]][3], P[q[6]][4]] for q in QUESTIONS]
# Deliberate mistakes (for students to find)
lignes.append(["Who reads out lists of figures to say that everything is getting better?", "Squeeler", "Benjamin", "Boxer", "propaganda", "Squeeler", "pig", "spokesperson", "the regime's propaganda"])
lignes.append(["Who silences the animals with “Do you want Jones to come back?”", "Squealer", "Moses", "Clover", "Propaganda", "Squealer", "horse", "spokesperson, master of propaganda", "Stalin"])
for l in lignes: ws.append(l)
for c in ws[1]: c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="204394")
for col, w in zip("ABCDEFGHI", [52, 30, 20, 20, 12, 16, 10, 34, 30]): ws.column_dimensions[col].width = w
ws.freeze_panes = "A2"
c = wb.create_sheet("Instructions")
for t in ["Chapter 2 · Organising data: cross-referenced tables",
          "1. Find the repeated information and the mistakes in the “All-in-one” sheet (there are at least 4).",
          "2. Create a “Characters” sheet: one row per character, with a key (P1, P2…).",
          "3. Create a “Questions” sheet: one row per question, with a CharacterID column (the character's key).",
          "4. In Questions, add a “Character name” column: =XLOOKUP(F2,Characters!A:A,Characters!B:B)",
          "5. Correct a name in Characters and check that all the questions change.",
          "Character names: George Orwell, Animal Farm (1945)."]:
    c.append([t])
c["A1"].font = Font(bold=True, size=13); c.column_dimensions["A"].width = 110
os.makedirs("files", exist_ok=True)
wb.save("files/animal-farm-starter.xlsx"); print("écrit : files/animal-farm-starter.xlsx")

open("files/main_screen.py", "w", encoding="utf-8").write('''"""Main screen of the buzzer quiz (chapter 10): the computer shows the question, the phones answer.
Works with Python on a computer (Thonny, IDLE) or with Pyto on iPhone / iPad. You need the requests module.
Your teacher gives you the class address and public key. Usernames only: no real names."""
import time
import requests

URL = "https://YOUR-PROJECT.supabase.co/rest/v1/"    # address given by the teacher
KEY = "CLASS-PUBLIC-KEY"                             # public key given by the teacher
TEAM = "G1"                                          # your team
HEADERS = {"apikey": KEY, "Authorization": "Bearer " + KEY, "Content-Type": "application/json"}
TIME_LIMIT = 15                                      # seconds to answer

def read(table, filter=""):
    r = requests.get(URL + table + "?select=*" + filter, headers=HEADERS, timeout=10)
    r.raise_for_status()
    return r.json()

def current_question(number):
    # The phones read this row every second to know which question to show.
    requests.patch(URL + "game?team=eq." + TEAM, headers=HEADERS, json={"question_id": number}, timeout=10)

questions = read("questions", "&team=eq." + TEAM)
scores = {}
for q in questions:
    current_question(q["id"])
    print("\\n" + "=" * 50)
    print(q["question"])
    print("=" * 50)
    end = time.time() + TIME_LIMIT
    while time.time() < end:
        print("Still", int(end - time.time()), "s", end="\\r")
        time.sleep(1)
    answers = read("buzz", "&team=eq." + TEAM + "&question_id=eq." + str(q["id"]) + "&order=sent_at.asc")
    for a in answers:
        if a["answer"] == q["right_answer"]:
            scores[a["username"]] = scores.get(a["username"], 0) + 1
    print("Right answer:", q["right_answer"])

current_question(None)
print("\\nLeaderboard:")
for username, points in sorted(scores.items(), key=lambda x: -x[1]):
    print(username, ":", points)
''')
print("écrit : files/main_screen.py")
