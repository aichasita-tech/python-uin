# TP15 - Outil de veille d'une salle informatique

Commandes (depuis ce dossier) :
- `uv run preparer` crée le dossier `depots` avec 12 fichiers d'essai (deux sont mal nommés)
- `uv run veille --simulation` montre ce qui serait fait, sans rien déplacer
- `uv run veille --garder 2 --equipements equipements.csv` range, sauvegarde (2 archives
  gardées) et teste les machines avec ping
- `uv run veille --help` liste toutes les options
- code de retour : 0 si tout s'est bien passé, 1 si le dossier des dépôts est introuvable
  (`echo $?`, ou `echo $LASTEXITCODE` sous PowerShell), 2 si une option est incorrecte

Vérifier : `uv run ruff check`, `uv run mypy src tests`, `uv run pytest`

## Partie E : la ligne de crontab
Créer d'abord le dossier du journal (le shell ouvre `cron.log` avant de lancer la commande) :
`mkdir -p journaux`, puis `crontab -e` et ajouter la ligne suivante, en remplaçant les
chemins par les vôtres (`which uv` donne celui de uv) :

    */2 * * * * cd /home/VOTRE_NOM/CHEMIN/tp15_veille && /home/VOTRE_NOM/.local/bin/uv run veille --garder 2 --equipements equipements.csv >> journaux/cron.log 2>&1

Après les essais : `crontab -r` retire la table.
(Je n'ai pas pu essayer cron dans mon environnement de travail : c'est à toi de tester cette
partie sur ta machine, puis de recopier ici la ligne que tu as réellement utilisée.)

## Partie F : questions
**1. Le script peut-il être relancé sans dégât ? Que se passe-t-il pour un fichier du même nom ?**
Oui. Un fichier déjà rangé n'est plus dans `depots`, donc une deuxième exécution ne le
touche pas (test `test_relancer_le_rangement_ne_cause_aucun_degat`). Chaque exécution
ajoute une archive, mais la rotation en garde un nombre limité. Si un fichier du même
nom existe déjà dans `classement/<matricule>/`, le nouveau est refusé et reste dans
`depots` : on n'écrase jamais un travail déjà classé
(test `test_un_travail_deja_classe_n_est_jamais_ecrase`).

**2. Quelle ligne serait dangereuse si la valeur d'une option était vide ?**
Une valeur vide devient `Path("")`, qui désigne le dossier courant. Avec `--classement ""`,
les travaux seraient rangés dans des sous-dossiers du dossier courant et la sauvegarde
archiverait tout le projet. Avec un `--garder` nul ou négatif, la purge pourrait supprimer
des archives par erreur. Protection : à la lecture des options, `dossier` refuse un chemin
vide et `entier_positif` refuse un nombre inférieur à 1 (argparse s'arrête avec le code 2
avant que rien ne soit touché) ; `purger` refuse aussi `garder < 1` ; `repond_au_ping`
refuse une adresse vide ou qui commence par un tiret.

**3. Deux tests de `ranger_depots` avec `tmp_path`**
Dans `tests/test_rangement.py` : `test_les_fichiers_bien_nommes_sont_ranges_par_matricule`
et `test_la_simulation_ne_deplace_rien` (j'en ai ajouté deux autres : relance et non-écrasement).
