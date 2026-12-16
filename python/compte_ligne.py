#!/usr/bin/env python3
nom = input("Nom du fichier : ")
try:
    with open(nom) as f:
        nombre = 0
        for ligne in f:
            nombre += 1
    print(f"{nom} contient {nombre} lignes")
except FileNotFoundError:
    print(f"Le fichier {nom} n'existe pas")
except PermissionError:
     print(f"Pas le droit de lire{nom}")
