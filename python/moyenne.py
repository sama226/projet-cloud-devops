#!/usr/bin/env python3
 
notes = {"maths": 18, "telecoms": 16, "physique": 14, "anglais": 8, "chimie": 10}
valeurs = list(notes.values())
maximum = max(valeurs)
print(f"votre notes maxi est {maximum}")
minimum = min(valeurs)
print(f"votre notes mini est {minimum}")
resume = sum(valeurs)
longeur = len(valeurs)
moyenne = resume/longeur
print(f"votre moyenne est {moyenne:.2f}")

for matiere, note in notes.items():
    print(f"{matiere} :{note}")
