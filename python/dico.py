#!/usr/bin/env python3
eleve ={"nom":"Massoud", "age":21, "ville":"ouagadougou"}
print(eleve["nom"])
eleve["niveau"] = "master"
for cle, valeur in eleve.items():
    print(f"{cle} : {valeur}")
print(eleve.get("telephone", "inconnu"))
