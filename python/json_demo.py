#!/usr/bin/env python3
import json
 
eleve = {"nom": "Massoud", "age": 21, "matieres": ["maths", "reseaux"], "inscrit": True}

print(json.dumps(eleve, indent=2, ensure_ascii=False))

with open("eleve_test.json", "w") as f:
     json.dump(eleve, f,indent=2, ensure_ascii=False)

with open ("eleve_test.json")  as f:
     relu = json.load (f)
print(relu["nom"], relu["matieres"][1])
