#!/bin/bash
echo "Entrez un nombre"
read n
if [ "$n" -gt 10 ];then
   echo "plus  grand que 10"
else
   echo "10 ou moins"
fi
