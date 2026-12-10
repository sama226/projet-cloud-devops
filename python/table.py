#!/usr/bin/env python3

nombre = input ( "La table de multiplication de quel nombre voulez vous ?")
n = int (nombre) 
print (f"VOICI LA TABLE DE MULTIPLICATION DU NOMBRE {n}")
compteur = 0
while  compteur <= 10:
      resultat = compteur * n
      print  (f"on a  {compteur} x {n} = {resultat}")
      compteur += 1
