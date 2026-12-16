#!/usr/bin/env python3
def pair(n):
   return n % 2 == 0

nombre = input ("entrez un nombre svp  ? ")
reste = int(nombre) 

if pair(reste):
    print( f"{reste} est un nombre paire")
else :
    print (f"{reste} est un nombre impaire") 
