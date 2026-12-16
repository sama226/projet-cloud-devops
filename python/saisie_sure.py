#!/usr/bin/env python3
while True:
     texte = input ("Entrez un nombre :")
     try:
           n = int(texte)
           break
     except ValueError:
            print("ce n'est pas un nombre,recommencez")
print(f"vous avez entré {n}")
