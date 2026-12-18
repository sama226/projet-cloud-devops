#!/usr/bin/env python3
import os
import sys

if len(sys.argv) == 1:
    print("Usage : python3 existe.py nom [nom2 ...]")
    sys.exit(1)

code = 0
for nom in sys.argv[1:]:
    if os.path.isfile(nom):
        print(f"{nom} : c'est un fichier")
    elif os.path.isdir(nom):
        pass   # A COMPLETER : afficher que c'est un dossier
    elif os.path.exists(nom):
        pass   # A COMPLETER : existe, ni fichier ordinaire ni dossier
    else:
        print(f"{nom} : n'existe pas")
        code = 1
sys.exit(code)
