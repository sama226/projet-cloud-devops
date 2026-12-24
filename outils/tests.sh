#!/bin/bash
# tests.sh : lance les outils avec des cas valides et invalides
# et verifie leurs codes de sortie.
#
# Usage  : ./outils/tests.sh
# Retour : 0 si tous les tests reussissent, 1 sinon.

cd "$(dirname "$0")" || exit 1

total=0
echecs=0
ignores=0

# verifier CODE_ATTENDU "description" commande [arguments...]
verifier() {
  attendu="$1"
  description="$2"
  shift 2
  "$@" > /dev/null 2>&1
  obtenu=$?
  total=$((total + 1))
  if [ "$obtenu" -eq "$attendu" ]; then
    echo "OK      : $description"
  else
    echo "ECHEC   : $description (attendu $attendu, obtenu $obtenu)"
    echecs=$((echecs + 1))
  fi
}

# ignorer "description" "raison" : test impossible sur cette machine
ignorer() {
  echo "IGNORE  : $1 ($2)"
  ignores=$((ignores + 1))
}

# Dossier temporaire pour les sauvegardes de test, supprime a la fin.
DEST=$(mktemp -d)
trap 'if [ -n "$DEST" ] && [ -d "$DEST" ]; then rm -r -- "$DEST"; fi' EXIT

echo "== sauvegarde.py =="
verifier 1 "sans argument"                      python3 sauvegarde.py
verifier 1 "dossier inexistant"                 python3 sauvegarde.py dossier_absent
verifier 1 "source qui est un fichier"          python3 sauvegarde.py ../README.md
verifier 1 "destination dans la source"         python3 sauvegarde.py .. ../copie
verifier 0 "sauvegarde correcte"                python3 sauvegarde.py ../scripts "$DEST"
verifier 0 "un dossier de sauvegarde a ete cree" test "$(ls "$DEST" | wc -l)" -eq 1

echo "== surveille.py =="
verifier 1 "sans argument"                      python3 surveille.py
verifier 1 "service inexistant"                 python3 surveille.py servicequiexistepas
verifier 1 "nom piege (injection) refuse"       python3 surveille.py "cron;ls"
if systemctl is-active --quiet cron > /dev/null 2>&1; then
  verifier 0 "cron actif"                       python3 surveille.py cron
else
  ignorer "cron actif" "cron n'est pas actif ou systemctl est absent"
fi

echo "== analyse_logs.py =="
verifier 1 "argument non numerique"             python3 analyse_logs.py abc
if journalctl -n 1 --no-pager > /dev/null 2>&1; then
  verifier 0 "analyse par defaut"               python3 analyse_logs.py
  verifier 0 "analyse de 50 lignes"             python3 analyse_logs.py 50
  verifier 1 "nombre negatif"                   python3 analyse_logs.py -5
else
  ignorer "analyses du journal" "journalctl indisponible"
fi

echo "== existe.py =="
verifier 1 "sans argument"                      python3 ../python/existe.py
verifier 0 "un fichier"                         python3 ../python/existe.py ../README.md
verifier 0 "un dossier"                         python3 ../python/existe.py ..
verifier 1 "un nom inexistant"                  python3 ../python/existe.py rien

echo "== bilan.py =="
verifier 1 "sans argument"                      python3 ../python/bilan.py
verifier 0 "un dossier valide"                  python3 ../python/bilan.py ../scripts
verifier 1 "un dossier inexistant"              python3 ../python/bilan.py rien

echo
reussis=$((total - echecs))
echo "$reussis test(s) reussi(s) sur $total, $echecs echec(s), $ignores ignore(s)"
[ "$echecs" -eq 0 ]
