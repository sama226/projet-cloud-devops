#!/bin/bash
echo "votre nom svp "
read n
salut() {
echo "Salut $n,bienvenue sur linux"
}
salut "$n"


