"""Données d'exemple communes (chapitres 2 à 4, 9, 10 et fichiers de départ). Noms de la traduction française de Jean Quéval."""
PERSONNAGES = [  # id, nom, espèce, rôle dans le roman, ce qu'il représente
    ("P1", "Napoléon", "cochon", "chef qui prend tout le pouvoir", "Staline"),
    ("P2", "Boule de Neige", "cochon", "inventif, chassé de la ferme", "Trotski"),
    ("P3", "Brille-Babil", "cochon", "porte-parole, maître de la propagande", "la propagande du régime"),
    ("P4", "Sage l'Ancien", "cochon", "rêve de la révolution, meurt au début", "Karl Marx"),
    ("P5", "Malabar", "cheval", "travaille sans relâche, trahi à la fin", "les travailleurs"),
    ("P6", "Les moutons", "mouton", "répètent les slogans", "la foule qui répète sans réfléchir"),
    ("P7", "Moïse", "corbeau", "promet un paradis après la mort", "la religion utilisée par le pouvoir"),
    ("P8", "M. Jones", "humain", "fermier chassé par les animaux", "le tsar Nicolas II"),
]
QUESTIONS = [  # id, énoncé, bonne réponse, mauvaise 1, mauvaise 2, thème, id personnage
    ("Q1", "Qui modifie la nuit les règles du mur de la grange ?", "Brille-Babil", "Malabar", "Moïse", "propagande", "P3"),
    ("Q2", "Quel slogan répètent les moutons ?", "Quatre pattes, oui ! Deux pattes, non !", "Tous au moulin !", "Vive Jones !", "propagande", "P6"),
    ("Q3", "Qui est accusé de tous les malheurs après avoir été chassé ?", "Boule de Neige", "Napoléon", "Benjamin", "propagande", "P2"),
    ("Q4", "Quelle est la devise de Malabar ?", "Je vais travailler plus dur", "Chacun pour soi", "Jamais le dimanche", "société", "P5"),
    ("Q5", "Quel personnage historique Napoléon représente-t-il ?", "Staline", "Lénine", "Napoléon Bonaparte", "histoire", "P1"),
    ("Q6", "Que promet Moïse aux animaux ?", "Un paradis après la mort", "Un nouveau moulin", "Plus de nourriture demain", "société", "P7"),
    ("Q7", "Qui raconte le rêve d'une ferme sans hommes ?", "Sage l'Ancien", "Napoléon", "M. Jones", "histoire", "P4"),
    ("Q8", "Qui est chassé de la ferme au début du roman ?", "M. Jones", "Boule de Neige", "Malabar", "histoire", "P8"),
]
