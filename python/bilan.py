#!/usr/bin/env python3
import os
import sys

if len(sys.argv) != 2:
    print("Usage : python3 bilan.py dossier")
    sys.exit(1)

dossier = sys.argv[1]
if not os.path.isdir(dossier):
    pass   # A COMPLETER : message d'erreur puis sys.exit(1)

elements = sorted(os.listdir(dossier))
for nom in elements:
    pass   # A COMPLETER : afficher "Fichier : " et le chemin complet (os.path.join)
print(f"Nombre d'elements : {len(elements)}")
