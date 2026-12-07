#!/bin/bash
service="${1:-cron}"
rapport="$HOME/projet-cloud-devops/notes/audit_$(date +%Y-%m-%d).txt"

echo "== Audit du $(date) par $(whoami) ==" > "$rapport"

echo "== Duree de fonctionnement ==" >> "$rapport"
uptime -p >> "$rapport"

echo "== Nombre de processus ==" >> "$rapport"
echo $(( $(ps aux | wc -l) - 1 )) >> "$rapport"

echo "== 3 plus gros consommateurs de memoire ==" >> "$rapport"
ps aux --sort=-%mem | head -n 4 >> "$rapport"

echo "== Memoire ==" >> "$rapport"
free -h >> "$rapport"

echo "== Disque ==" >> "$rapport"
df -h / >> "$rapport"

echo "== Service $service ==" >> "$rapport"
etat=$(systemctl is-active "$service")
echo "$service : $etat" >> "$rapport"

echo "== Services actifs ==" >> "$rapport"
systemctl list-units --type=service --state=running --no-legend | wc -l >> "$rapport"

echo "== 5 dernieres erreurs ==" >> "$rapport"
journalctl -p err -n 5 --no-pager >> "$rapport"

echo "== Paquet tree ==" >> "$rapport"
if dpkg -s tree > /dev/null 2>&1; then
  echo "tree : installe" >> "$rapport"
else
  echo "tree : non installe" >> "$rapport"
fi

chmod 600 "$rapport"

if [ "$etat" = "active" ]; then
  exit 0
else
  exit 1
fi
