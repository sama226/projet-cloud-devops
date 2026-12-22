#!/usr/bin/env python3
import os
import subprocess
import sys
from datetime import datetime

JOURNAL = os.path.expanduser("~/projet-cloud-devops/notes/surveille.log")


def etat_service(nom):
    resultat = subprocess.run(
        ["systemctl", "is-active", nom], capture_output=True, text=True
    )
    return resultat.stdout.strip()


if len(sys.argv) < 2:
    print("Usage : python3 surveille.py service [service2 ...]")
    sys.exit(1)

code = 0
lignes = []
for nom in sys.argv[1:]:
    etat = etat_service(nom) # appeler etat_service avec nom
    maintenant = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ligne = f"{maintenant} {nom} {etat}"
    print(ligne)
    lignes.append(ligne)
    if etat != "active":
        code = 1  # au moins un service n'est pas actif : code d'erreur

with open(JOURNAL, "a") as f:
    for ligne in lignes:
        f.write(ligne + "\n")
os.chmod(JOURNAL, 0o600)
sys.exit(code)
