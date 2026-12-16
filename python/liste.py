#!/usr/bin/env python3
fruits = ["pomme","banane","orange"]
print(fruits)
print(fruits[0],fruits[-1])
fruits.append("mangue")
print(len(fruits))
for fruit in fruits:
    print(f"Fruit :{fruit}")
print("banane" in fruits)
fruits.sort()
print(fruits)
print(",".join(fruits))
