#!/bin/bash
echo "Etat du systeme : $(date +%d/%m/%Y_%H:%M)"
echo "Processus : $(( $(ps aux | wc -l) - 1 ))"
echo "Disque :"
df -h /
echo "Memoire :"
free -h
echo "Derniers journaux :"
