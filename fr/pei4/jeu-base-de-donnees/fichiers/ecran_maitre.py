"""Écran maître du quiz buzzer (chapitre 10) : l'ordinateur affiche la question, les téléphones répondent.
Marche avec Python sur ordinateur (Thonny, IDLE) ou avec Pyto sur iPhone / iPad. Il faut le module requests.
Ton professeur te donne l'adresse et la clé publique de la classe. Pseudos seulement : aucun vrai nom."""
import time
import requests

URL = "https://VOTRE-PROJET.supabase.co/rest/v1/"   # adresse donnée par le professeur
CLE = "CLE-PUBLIQUE-DE-LA-CLASSE"                    # clé publique donnée par le professeur
GROUPE = "G1"                                        # ton groupe
ENTETES = {"apikey": CLE, "Authorization": "Bearer " + CLE, "Content-Type": "application/json"}
DUREE = 15                                           # secondes pour répondre

def lire(table, filtre=""):
    r = requests.get(URL + table + "?select=*" + filtre, headers=ENTETES, timeout=10)
    r.raise_for_status()
    return r.json()

def question_en_cours(numero):
    # Les téléphones lisent cette ligne chaque seconde pour savoir quelle question afficher.
    requests.patch(URL + "partie?groupe=eq." + GROUPE, headers=ENTETES, json={"question_id": numero}, timeout=10)

questions = lire("questions", "&groupe=eq." + GROUPE)
scores = {}
for q in questions:
    question_en_cours(q["id"])
    print("\n" + "=" * 50)
    print(q["enonce"])
    print("=" * 50)
    fin = time.time() + DUREE
    while time.time() < fin:
        print("Encore", int(fin - time.time()), "s", end="\r")
        time.sleep(1)
    reponses = lire("buzz", "&groupe=eq." + GROUPE + "&question_id=eq." + str(q["id"]) + "&order=instant.asc")
    for r in reponses:
        if r["reponse"] == q["bonne_reponse"]:
            scores[r["pseudo"]] = scores.get(r["pseudo"], 0) + 1
    print("Bonne réponse :", q["bonne_reponse"])

question_en_cours(None)
print("\nClassement :")
for pseudo, points in sorted(scores.items(), key=lambda x: -x[1]):
    print(pseudo, ":", points)
