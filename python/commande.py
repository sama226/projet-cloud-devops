#!/usr/bin/env python3 
import subprocess

r = subprocess.run(["date"], capture_output=True, text=True)
print("Sortie :",r.stdout.strip())
print("Code :",r.returncode)

r = subprocess.run(["ls", "/dossierquiexistepas"], capture_output=True, text=True)
print("Code  :",r.returncode)
print("Erreur :",r.stderr.strip())

r = subprocess.run (["systemctl", "is-active", "cron"], capture_output=True, text=True)
print ("cron   :", r.stdout.strip(), "(code", r.returncode,  ")")
