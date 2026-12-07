#!/bin/bash
if [ $# -eq 0 ]; then
  echo "Usage : ./existe.sh nom [nom2 ...]"
  exit 1
fi

code=0
for nom in "$@"; do
  if [ -f "$nom" ]; then
    echo "$nom : c'est un fichier"
  elif [ -d "$nom" ]; then
    echo "$nom : c'est un dossier"
  elif [ -e "$nom" ]; then
    echo "$nom : existe (ni fichier ordinaire, ni dossier)"
  else
    echo "$nom : n'existe pas"
    code=1
  fi
done
exit $code

