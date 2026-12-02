"""Fichiers de départ : fichiers/ferme-des-animaux-depart.xlsx (chapitre 2) et fichiers/ecran_maitre.py (chapitre 10).
Depuis fr/pei4/jeu-base-de-donnees : python3 ../../../outils/generation/pei4/fichiers.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from donnees import PERSONNAGES, QUESTIONS

P = {p[0]: p for p in PERSONNAGES}
wb = Workbook()
ws = wb.active; ws.title = "Tout-en-un"
ws.append(["Question", "Bonne réponse", "Mauvaise 1", "Mauvaise 2", "Thème", "Personnage", "Espèce", "Rôle", "Représente"])
lignes = [[q[1], q[2], q[3], q[4], q[5], P[q[6]][1], P[q[6]][2], P[q[6]][3], P[q[6]][4]] for q in QUESTIONS]
# Erreurs volontaires (à trouver par les élèves)
lignes.append(["Qui lit des listes de chiffres pour dire que tout va mieux ?", "Brille Babil", "Benjamin", "Malabar", "propagande", "Brille Babil", "cochon", "porte-parole", "la propagande du régime"])
lignes.append(["Qui fait taire les animaux avec « Voulez-vous que Jones revienne ? »", "Brille-Babil", "Moïse", "Douce", "Propagande", "Brille-Babil", "cheval", "porte-parole, maître de la propagande", "Staline"])
for l in lignes: ws.append(l)
for c in ws[1]: c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="204394")
for col, w in zip("ABCDEFGHI", [52, 30, 20, 20, 12, 16, 10, 34, 30]): ws.column_dimensions[col].width = w
ws.freeze_panes = "A2"
c = wb.create_sheet("Consignes")
for t in ["Chapitre 2 · Ranger les données : les tableaux croisés",
          "1. Repère les informations répétées et les erreurs de la feuille « Tout-en-un » (il y en a au moins 4).",
          "2. Crée une feuille « Personnages » : une ligne par personnage, avec une clé (P1, P2…).",
          "3. Crée une feuille « Questions » : une ligne par question, avec une colonne IDPersonnage (la clé du personnage).",
          "4. Dans Questions, ajoute une colonne « Nom du personnage » : =RECHERCHEX(F2;Personnages!A:A;Personnages!B:B)",
          "5. Corrige un nom dans Personnages et vérifie que toutes les questions changent.",
          "Noms des personnages : traduction française de Jean Quéval."]:
    c.append([t])
c["A1"].font = Font(bold=True, size=13); c.column_dimensions["A"].width = 110
os.makedirs("fichiers", exist_ok=True)
wb.save("fichiers/ferme-des-animaux-depart.xlsx"); print("écrit : fichiers/ferme-des-animaux-depart.xlsx")

open("fichiers/ecran_maitre.py", "w", encoding="utf-8").write('''"""Écran maître du quiz buzzer (chapitre 10) : l'ordinateur affiche la question, les téléphones répondent.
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
    print("\\n" + "=" * 50)
    print(q["enonce"])
    print("=" * 50)
    fin = time.time() + DUREE
    while time.time() < fin:
        print("Encore", int(fin - time.time()), "s", end="\\r")
        time.sleep(1)
    reponses = lire("buzz", "&groupe=eq." + GROUPE + "&question_id=eq." + str(q["id"]) + "&order=instant.asc")
    for r in reponses:
        if r["reponse"] == q["bonne_reponse"]:
            scores[r["pseudo"]] = scores.get(r["pseudo"], 0) + 1
    print("Bonne réponse :", q["bonne_reponse"])

question_en_cours(None)
print("\\nClassement :")
for pseudo, points in sorted(scores.items(), key=lambda x: -x[1]):
    print(pseudo, ":", points)
''')
print("écrit : fichiers/ecran_maitre.py")
