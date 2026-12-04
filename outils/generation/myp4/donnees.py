"""Données d'exemple communes (chapitres 2 à 4, 9, 10 et fichiers de départ). Noms anglais d'origine (George Orwell, Animal Farm)."""
PERSONNAGES = [  # id, name, species, role in the novel, what it represents
    ("P1", "Napoleon", "pig", "leader who takes all the power", "Stalin"),
    ("P2", "Snowball", "pig", "inventive, driven off the farm", "Trotsky"),
    ("P3", "Squealer", "pig", "spokesperson, master of propaganda", "the regime's propaganda"),
    ("P4", "Old Major", "pig", "dreams of the revolution, dies at the start", "Karl Marx"),
    ("P5", "Boxer", "horse", "works tirelessly, betrayed at the end", "the workers"),
    ("P6", "The sheep", "sheep", "repeat the slogans", "the crowd that repeats without thinking"),
    ("P7", "Moses", "raven", "promises a paradise after death", "religion used by those in power"),
    ("P8", "Mr Jones", "human", "farmer driven out by the animals", "Tsar Nicholas II"),
]
QUESTIONS = [  # id, question, right answer, wrong 1, wrong 2, theme, character id
    ("Q1", "Who changes the rules on the barn wall at night?", "Squealer", "Boxer", "Moses", "propaganda", "P3"),
    ("Q2", "Which slogan do the sheep repeat?", "Four legs good, two legs bad!", "Everyone to the windmill!", "Long live Jones!", "propaganda", "P6"),
    ("Q3", "Who is blamed for every misfortune after being driven out?", "Snowball", "Napoleon", "Benjamin", "propaganda", "P2"),
    ("Q4", "What is Boxer's motto?", "I will work harder", "Every animal for himself", "Never on Sundays", "society", "P5"),
    ("Q5", "Which historical figure does Napoleon represent?", "Stalin", "Lenin", "Napoleon Bonaparte", "history", "P1"),
    ("Q6", "What does Moses promise the animals?", "A paradise after death", "A new windmill", "More food tomorrow", "society", "P7"),
    ("Q7", "Who tells the dream of a farm without humans?", "Old Major", "Napoleon", "Mr Jones", "history", "P4"),
    ("Q8", "Who is driven off the farm at the start of the novel?", "Mr Jones", "Snowball", "Boxer", "history", "P8"),
]
