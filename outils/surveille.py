#!/usr/bin/env python3
"""Vérifie l'état de services systemd et ajoute le résultat, horodaté, à un journal."""
import os
import subprocess
import sys
from datetime import datetime

JOURNAL = os.path.expanduser("~/projet-cloud-devops/notes/surveille.log")


def etat_service(nom):
    # La commande est une liste de mots : un nom comme "cron; ls" reste un seul mot.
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
    etat = etat_service(nom)
    maintenant = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ligne = f"{maintenant} {nom} {etat}"
    print(ligne)
    lignes.append(ligne)
    if etat != "active":
        code = 1  # un seul service inactif suffit pour signaler un problème

# Le dossier notes/ est ignoré par Git : il n'existe pas après un clone.
os.makedirs(os.path.dirname(JOURNAL), exist_ok=True)
with open(JOURNAL, "a") as f:  # "a" ajoute à la suite et garde l'historique
    for ligne in lignes:
        f.write(ligne + "\n")
os.chmod(JOURNAL, 0o600)
sys.exit(code)
