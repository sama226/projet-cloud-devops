#!/usr/bin/env python3
import os
import shutil
import sys
from datetime import datetime

if len(sys.argv) not in (2, 3):
    print("Usage : python3 sauvegarde.py dossier [destination]")
    sys.exit(1)

source = os.path.abspath(sys.argv[1])
if len(sys.argv) == 3:
    destination = os.path.abspath(sys.argv[2])
else:
    destination = os.path.expanduser("~/sauvegardes")

if not os.path.isdir(source):
    print(f"Erreur : {source} n'est pas un dossier")
    sys.exit(1)

if destination == source or destination.startswith(source + os.sep):
    print("Erreur : la destination ne doit pas etre dans le dossier a sauvegarder")
    sys.exit(1)

horodatage = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
nom = os.path.basename(source)   # le nom du dossier source : os.path.basename(source)
cible = os.path.join(destination, f"{nom}_{horodatage}")

try:
    os.makedirs(destination, exist_ok=True)
    os.chmod(destination, 0o700)
    shutil.copytree(source, cible)
except OSError as erreur:
    print(f"Erreur pendant la sauvegarde : {erreur}")
    sys.exit(1)

print(f"Sauvegarde  : {cible}")  # afficher : Sauvegarde creee : suivi du chemin cible
sys.exit(0)
