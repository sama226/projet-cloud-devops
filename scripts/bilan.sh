#!/bin/bash
i=$1
if [ $# -eq 0 ];then
   echo "USAGE : ./bilan.sh dossier"
  exit 1
fi
if [ ! -d "$1" ];then
echo "$1 n'existe pas ou n'est pas un dossier"
exit 1
fi
compteur=0
for f in "$1"/*; do
   [ -e "$f" ] || continue
   echo " fichier : $f "
compteur=$((compteur + 1))
done
   echo " ce dossier contient : $compteur "

