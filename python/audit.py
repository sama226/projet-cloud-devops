#!/usr/bin/env python3
import getpass
import json
import os
import shutil
import subprocess
import sys
from datetime import datetime


def lancer(commande):
    """Lance une commande (une LISTE de mots), renvoie (code, sortie)."""
    resultat = subprocess.run(commande, capture_output=True, text=True)
    return resultat.returncode, resultat.stdout.strip()


service = sys.argv[1] if len(sys.argv) > 1 else "cron"
rapport = {}

rapport["date"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
rapport["utilisateur"] = getpass.getuser()
_, rapport["uptime"] = lancer(["uptime", "-p"])

# Nombre de processus (sans la ligne d'en-tete)
_, sortie = lancer(["ps", "aux"])
rapport["processus"] = len(sortie.splitlines()) - 1

# Espace disque de "/" en Go
GO = 1024 ** 3
total, utilise, libre = shutil.disk_usage("/")
rapport["disque"] = {
    "total_go": round(total / GO, 1),
    "utilise_go": round(utilise / GO, 1),
    "libre_go": round(libre / GO, 1),
}

# Etat du service
_, etat = lancer(["systemctl", "is-active", service])
rapport["service"] = {"nom": service, "etat": etat}

# Paquet tree installe ?
code, _ = lancer(["dpkg", "-s", "tree"])
rapport["tree_installe"] = (code == 0)

# 5 dernieres erreurs du journal
_, sortie = lancer(["journalctl", "-p", "err", "-n", "5", "--no-pager"])
rapport["erreurs"] = sortie.splitlines()

# Ecriture du rapport (droits 600)
chemin = os.path.expanduser(
    f"~/projet-cloud-devops/notes/audit_{datetime.now():%Y-%m-%d}.json"
)
osmakedirs(os.path.dirname(chemin), exist_ok=True)
with open(chemin, "w") as f:
    json.dump(rapport, f, indent=2, ensure_ascii=False)
os.chmod(chemin, 0o600)
print(f"Rapport ecrit : {chemin}")

sys.exit(0 if rapport["service"]["etat"] == "active" else 1)
