#!/usr/bin/env python3
with open("fruits_test.txt", "w") as f:
     f.write("pomme\n")
     f.write("banane\n")

with open("fruits_test.txt") as f:
     for ligne in f:
         print(ligne.strip())
