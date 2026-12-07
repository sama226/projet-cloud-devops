#!/bin/bash
sauvegarde(){
  source="$1"
  if [ ! -d "$source" ];then
  echo "Erreur :$source n'est pas un dossier"
  return 1
  fi
  date_jour=$(date +%Y-%m-%d)
  cp -r "$source" "$HOME/sauvegarde-$date_jour"
  echo " Sauvegarde creee : $HOME/sauvegarde-$date_jour"
}
sauvegarde "$1"
