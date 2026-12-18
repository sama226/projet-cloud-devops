#!/usr/bin/env python3
import sys

print("Script :",sys.argv[0])
print("Nombre d'arguments :",len(sys.argv) -1)
for i, arg in enumerate(sys.argv[1:], start=1):
    print(f"Argument {i} : {arg}")
