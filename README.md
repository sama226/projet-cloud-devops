# projet-cloud-devops

Projet fil rouge de formation en cloud computing et DevOps, avec une orientation sécurité.
Il rassemble des scripts Bash, des scripts Python et trois outils testés pour administrer
une machine Linux (Ubuntu sous WSL2), puis servira de base aux étapes suivantes : cloud,
conteneurs, CI/CD, Terraform et Kubernetes.

## Sommaire
- [Contenu du dépôt](#contenu-du-dépôt)
- [Prérequis et installation](#prérequis-et-installation)
- [Les trois outils](#les-trois-outils)
- [Tests](#tests)
- [Scripts Bash](#scripts-bash)
- [Scripts Python](#scripts-python)
- [Sécurité](#sécurité)
- [Avancement et feuille de route](#avancement-et-feuille-de-route)
- [Auteur](#auteur)

## Contenu du dépôt

```
projet-cloud-devops/
├── README.md
├── .gitignore
├── scripts/    12 scripts Bash (fichiers, processus, services, réseau)
├── python/     19 scripts Python (bases, fichiers, arguments, subprocess, JSON)
└── outils/     3 outils Python et leur script de tests (tests.sh)
```

## Prérequis et installation

- Ubuntu (testé sous WSL2 avec systemd activé)
- Bash et Python 3
- `systemctl` et `journalctl` pour la surveillance des services et l'analyse des journaux
- Git, pour récupérer le projet

Le projet doit se trouver dans `~/projet-cloud-devops` : certains scripts y écrivent leurs rapports.

```bash
git clone https://github.com/sama226/projet-cloud-devops.git ~/projet-cloud-devops
cd ~/projet-cloud-devops
chmod +x outils/*.py outils/tests.sh
```

## Les trois outils

Chaque outil vérifie ses arguments, affiche un message clair en cas d'erreur et renvoie un
**code de sortie** : `0` si tout s'est bien passé, `1` sinon. Un autre programme (script, `cron`,
pipeline CI/CD) peut donc lire le résultat sans analyser le texte.

### `outils/sauvegarde.py`

Copie un dossier dans `~/sauvegardes/NOM_AAAA-MM-JJ_HH-MM-SS`. La date et l'heure rendent chaque
sauvegarde unique. Le dossier de destination n'est lisible que par son propriétaire.

```bash
python3 outils/sauvegarde.py ~/projet-cloud-devops/scripts
# Sauvegarde creee : /home/utilisateur/sauvegardes/scripts_2026-12-22_10-40-24

python3 outils/sauvegarde.py dossier ~/ma-destination   # destination au choix
```

L'outil refuse : un argument absent, un dossier inexistant, une source qui est un fichier, et une
destination située dans le dossier à sauvegarder (ce qui recopierait la copie dans la copie).

### `outils/surveille.py`

Vérifie l'état d'un ou plusieurs services systemd, affiche le résultat avec l'heure et l'ajoute à
`notes/surveille.log` (le journal garde l'historique). Renvoie `1` si au moins un service n'est pas actif.

```bash
python3 outils/surveille.py cron ssh
# 2026-12-22 10:50:25 cron active
# 2026-12-22 10:50:25 ssh inactive
echo $?    # 1 : ssh n'est pas actif
```

Le nom du service est transmis à `systemctl` sous forme de liste de mots (jamais dans une commande
shell) : un nom piégé comme `"cron;ls"` reste un simple nom introuvable et ne lance aucune commande.

### `outils/analyse_logs.py`

Lit les dernières lignes du journal système (200 par défaut) et affiche les cinq programmes qui
écrivent le plus.

```bash
python3 outils/analyse_logs.py 1000
# Analyse des 1000 dernieres lignes
#   453  kernel
#   220  systemd
#   114  wsl-pro-service
#   114  ubuntu-insights
#    21  chronyd
```

Un argument qui n'est pas un nombre affiche l'usage et renvoie `1`.

## Tests

`outils/tests.sh` lance les outils et deux scripts Python (`existe.py`, `bilan.py`) avec des cas
valides et invalides, compare chaque code de sortie au code attendu, puis affiche `OK`, `ECHEC` ou
`IGNORE` (par exemple si `cron` n'est pas actif sur la machine).

```bash
./outils/tests.sh
echo $?    # 0 si tous les tests réussissent
```

Le script crée un dossier temporaire pour les sauvegardes de test et le supprime à la fin.

## Scripts Bash

Dossier `scripts/`, à lancer avec `./scripts/nom.sh` (après `chmod +x`).

| Script | Rôle |
|---|---|
| `bonjour.sh` | variables, date et dossier courant |
| `saisie.sh` | lecture d'une saisie au clavier (`read`) |
| `args.sh` | nom du script, arguments reçus et leur nombre |
| `nombre.sh` | compare un nombre à un seuil (`if / else`) |
| `existe.sh` | dit si un nom est un fichier, un dossier ou n'existe pas ; plusieurs noms, code de sortie |
| `boucle.sh` | boucles `for` et `while` |
| `fonction.sh` | définition et appel de fonctions |
| `sauvegarde.sh` | copie datée d'un dossier |
| `bilan.sh` | liste un dossier et compte ses éléments |
| `etat.sh` | date, nombre de processus, disque et dernières lignes du journal |
| `audit.sh` | rapport système dans un fichier ; code de sortie selon l'état d'un service |
| `reseau.sh` | IP, passerelle, test Internet par IP puis par nom (DNS) ; code de sortie |

## Scripts Python

Dossier `python/`, à lancer avec `python3 python/nom.py`.

| Thème | Scripts |
|---|---|
| Bases | `bonjour.py`, `saisie.py`, `nombre.py`, `boucle.py`, `table.py`, `pair_impair.py` |
| Listes, dictionnaires, fonctions | `liste.py`, `dico.py`, `fonction.py`, `moyenne.py` |
| Fichiers et erreurs | `fichier.py`, `saisie_sure.py`, `compte_ligne.py` |
| Arguments et système de fichiers | `args.py`, `existe.py`, `bilan.py` |
| Commandes système et JSON | `commande.py`, `json_demo.py`, `audit.py` |

`audit.py` écrit un rapport au format JSON (date, utilisateur, processus, disque, état d'un service,
erreurs du journal) dans `notes/`, avec les droits `600`. Il renvoie `0` si le service demandé
(`cron` par défaut) est actif, `1` sinon.

## Sécurité

- Aucun secret (clé, mot de passe, jeton) n'est stocké dans ce dépôt.
- Le `.gitignore` exclut les clés (`*.key`, `*.pem`, `id_ed25519*`), les journaux (`*.log`),
  les rapports (`audit_*`, `rapport.txt`), le dossier `notes/` et les fichiers générés par Python.
- Les commandes sont toujours transmises à `subprocess` sous forme de liste, jamais avec `shell=True`.
- Les rapports et journaux sont créés avec des droits restreints (`600`), les sauvegardes dans un
  dossier en `700`.
- L'authentification à GitHub se fait par clé SSH protégée par une phrase secrète, avec la
  double authentification activée sur le compte.

## Avancement et feuille de route

- [x] Installation de Linux (Ubuntu sous WSL)
- [x] Bases de Linux : navigation, fichiers, permissions, processus, services, utilisateurs, journaux
- [x] Réseau et SSH sous Linux
- [x] Git et GitHub : branches, pull requests, authentification par clé SSH
- [x] Bash et Python pour l'automatisation
- [x] Outils testés : sauvegarde, surveillance de services, analyse des journaux
- [ ] Fondamentaux du cloud
- [ ] Docker et CI/CD
- [ ] Terraform
- [ ] Kubernetes et supervision

| Phase | Période |
|---|---|
| 1. Linux, Bash, Git, Python (terminée, tag `phase1`) | 9 nov. → 27 déc. 2026 |
| 2. Fondamentaux du cloud | 28 déc. 2026 → 24 janv. 2027 |
| 3. Docker et CI/CD | 25 janv. → 28 févr. 2027 |
| 4. Terraform | 1er → 21 mars 2027 |
| 5. Kubernetes et supervision | 22 mars → 25 avr. 2027 |

## Auteur

Massoud OUEDRAOGO, étudiant en réseaux et télécommunications, formation en cybersécurité, cloud et DevOps.
GitHub : [sama226](https://github.com/sama226)
