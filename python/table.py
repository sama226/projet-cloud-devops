#!/usr/bin/env python3
def table(n):
    for i in range (1, 11):
        print(f"{i} x {n} = {i*n}")
        
nombre = input ( "La table de multiplication de quel nombre voulez vous ?")
a = int (nombre) 

print(f"VOICI LA TABLE DE MULTIPLICATION DU NOMBRE {a}")
table(a) 

