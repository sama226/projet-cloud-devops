#!/usr/bin/env python3
import subprocess
import sys

nombre = 200
if len(sys.argv) == 2:
    try:
        nombre = int(sys.argv[1])
    except ValueError:
        print("Usage : python3 analyse_logs.py [nombre_de_lignes]")
        sys.exit(1)

resultat = subprocess.run(
    ["journalctl", "-n", str(nombre), "--no-pager"],
    capture_output=True, text=True,
)
if resultat.returncode != 0:
    print("Impossible de lire le journal")
    sys.exit(1)

compteurs = {}
for ligne in resultat.stdout.splitlines():
    mots = ligne.split()
    if len(mots) < 5:
        continue
    programme = mots[4].split("[")[0].rstrip(":")
    compteurs[programme] = compteurs.get(programme, 0) + 1   # ce qu'il y avait deja (get, defaut 0) plus 1

print(f"Analyse des {nombre} dernieres lignes")
for programme in sorted(compteurs, key=compteurs.get, reverse=True)[:5]:
    print(f"{compteurs[programme]:5d}  {programme}")
