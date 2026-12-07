#!/bin/bash
for i in 1 2 3;do
echo "Tour $i"
done

for f in ~/projet-cloud-devops/notes/*;do 
echo "fichier :$f"
done
compteur=1
while [ $compteur -le 3 ]; do
echo "Compteur $compteur"
compteur=$((compteur + 1))
done
