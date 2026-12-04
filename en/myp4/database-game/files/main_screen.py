"""Main screen of the buzzer quiz (chapter 10): the computer shows the question, the phones answer.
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
    print("\n" + "=" * 50)
    print(q["question"])
    print("=" * 50)
    end = time.time() + TIME_LIMIT
    while time.time() < end:
        print("Still", int(end - time.time()), "s", end="\r")
        time.sleep(1)
    answers = read("buzz", "&team=eq." + TEAM + "&question_id=eq." + str(q["id"]) + "&order=sent_at.asc")
    for a in answers:
        if a["answer"] == q["right_answer"]:
            scores[a["username"]] = scores.get(a["username"], 0) + 1
    print("Right answer:", q["right_answer"])

current_question(None)
print("\nLeaderboard:")
for username, points in sorted(scores.items(), key=lambda x: -x[1]):
    print(username, ":", points)
