#!/usr/bin/env python3
def salut (nom):
    return f"Salut {nom},bienvenue sur Python"

def est_pair(n):
    return n % 2 ==0

def table(n):
    for i in range (1,11):
        print(f"{i} x {n} = {i * n}")

print(salut("Massoud"))
print(est_pair(7))
table(6)
