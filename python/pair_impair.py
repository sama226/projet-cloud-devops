#!/usr/bin/env python3
nombre = input ("entrez un nombre svp  ? ")
n = int(nombre) 
reste = n % 2
if reste == 0:
    print( f"{n} est un nombre paire")
else :
    print (f"{n} est un nombre impaire") 
