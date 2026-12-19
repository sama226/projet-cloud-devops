#!/usr/bin/env python3
import os
import sys

if len(sys.argv) != 2:
    print("Usage : python3 bilan.py dossier")
    sys.exit(1)

dossier = sys.argv[1]
if not os.path.isdir(dossier):
    print(f"Erreur : {dossier} n'existe pas ou n'est pas un dossier")
    sys.exit(1)

elements = sorted(os.listdir(dossier))
for nom in elements:
    print("Fichier :", os.path.join(dossier, nom))
print(f"Nombre d'elements : {len(elements)}")
