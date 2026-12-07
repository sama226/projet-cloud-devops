#!/bin/bash
code=0

echo "== Adresse IP =="
ip -br a show eth0

echo "== Passerelle par defaut =="
ip route | grep default

echo "== Test Internet (IP) =="
if ping -c 1 -W 2 8.8.8.8 > /dev/null 2>&1; then
  echo "8.8.8.8 : repond"
else
  echo "8.8.8.8 : ne repond pas"
  code=1
fi

echo "== Test DNS =="
if getent hosts google.com > /dev/null 2>&1; then
  echo "google.com : nom resolu"
else
  echo "google.com : nom non resolu"
  code=1
fi

