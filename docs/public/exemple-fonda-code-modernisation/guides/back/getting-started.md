# Guide de Démarrage

## Prérequis

- **Docker** et **Docker Compose V2**

## BACK-GEN-01 — Configuration de l'environnement

```bash
# Définir les variables d'environnement pour Docker
export USER_ID=$(id -u)
export GROUP_ID=$(id -g)
```

## BACK-GEN-02 — Construction de l'image de l'application

```bash
# Construire l'image app pour la première fois
docker compose build app
```

## BACK-GEN-03 — Démarrage avec Docker

```bash
# Lancer tous les services
docker compose up -d

# Vérifier que les services sont lancés
docker compose ps
```

## BACK-GEN-04 — Configuration de la base de données

```bash
# Créer la base de données si elle n'existe pas
docker compose exec app php bin/console doctrine:database:create --if-not-exists

# Exécuter les migrations
docker compose exec app php bin/console doctrine:migrations:migrate --no-interaction

# Charger les fixtures de développement (optionnel)
docker compose exec app php bin/console doctrine:fixtures:load --no-interaction

# Créer la base de données de test
docker compose exec app php bin/console doctrine:database:create --env=test --if-not-exists

# Migrations pour les tests
docker compose exec app php bin/console doctrine:migrations:migrate --env=test --no-interaction
```

L'API est maintenant accessible sur :
- **API** : http://localhost:8000
- **Adminer** (interface DB) : http://localhost:8080
- **MailPit** (emails) : http://localhost:8025

## BACK-GEN-05 — Service Application (app)

- **Image** : php:8.5-fpm-alpine
- **Port** : Interne (via nginx)
- **Description** : Application Symfony PHP
- **Volumes** : Code source monté

## BACK-GEN-06 — Service Nginx

- **Image** : nginx:1.29-alpine
- **Port** : 8000
- **Description** : Serveur web proxy vers l'application PHP
- **URL** : http://localhost:8000

## BACK-GEN-07 — Service PostgreSQL (db)

- **Image** : postgres:16-alpine
- **Port** : 5432
- **Database** : app_db
- **User** : postgres
- **Password** : postgres
- **Host** : db (dans Docker) / localhost (depuis l'hôte)

## BACK-GEN-08 — Service Adminer

- **Port** : 8080
- **Description** : Interface web pour la base de données
- **URL** : http://localhost:8080
- **Login automatique** : Configuré avec les identifiants DB

## BACK-GEN-09 — Service MailPit

- **Port SMTP** : 1025
- **Port Web** : 8025
- **Description** : Serveur de mail de développement
- **Interface** : http://localhost:8025

## BACK-GEN-10 — Commandes Docker

```bash
# Démarrer les services
docker compose up -d

# Arrêter les services
docker compose down

# Voir les logs
docker compose logs -f app

# Entrer dans le conteneur app (sh seulement, alpine)
docker compose exec app sh

# Entrer dans le conteneur nginx (sh seulement, alpine)
docker compose exec nginx sh

# Redémarrer un service
docker compose restart app

# Rebuild l'application
docker compose build app
```

## BACK-GEN-11 — Commandes Symfony (toujours via Docker)

**Important** : Toutes les commandes PHP/Composer doivent être exécutées via `docker compose exec app`

```bash
# Commandes Symfony
docker compose exec app php bin/console cache:clear
docker compose exec app php bin/console doctrine:schema:validate
docker compose exec app php bin/console debug:router
docker compose exec app php bin/console debug:container

# Installation/mise à jour des dépendances
docker compose exec app composer install
docker compose exec app composer update
docker compose exec app composer require package/name

# Tests
docker compose exec app php bin/phpunit
docker compose exec app php bin/phpunit --testsuite=Unit
docker compose exec app php bin/phpunit --coverage-html coverage/

# Base de données
docker compose exec app php bin/console doctrine:database:create --env=test
docker compose exec app php bin/console doctrine:migrations:migrate --env=test --no-interaction
docker compose exec app php bin/console doctrine:fixtures:load --env=test --no-interaction
```

## BACK-GEN-12 — Workflow de développement avec Docker

**Workflow de développement typique :**

```bash
# 1. Démarrer l'environnement
docker compose up -d

# 2. Installer/mettre à jour les dépendances
docker compose exec app composer install

# 3. Préparer la base de données
docker compose exec app php bin/console doctrine:migrations:migrate --no-interaction
docker compose exec app php bin/console doctrine:fixtures:load --no-interaction

# 4. Lancer les tests
docker compose exec app php bin/phpunit

# 5. Développer avec auto-reload
# Les fichiers sont montés en volume, les changements sont automatiques

# 6. Commandes utiles pendant le développement
docker compose exec app php bin/console cache:clear
docker compose exec app composer dump-autoload
```

## BACK-GEN-13 — Port déjà utilisé

```bash
# Vérifier les ports utilisés
sudo netstat -tulpn | grep :8000

# Modifier les ports dans docker-compose.yml si nécessaire
```

## BACK-GEN-14 — Permissions Docker

```bash
# S'assurer que USER_ID et GROUP_ID sont définis
echo $USER_ID $GROUP_ID

# Redéfinir si nécessaire
export USER_ID=$(id -u)
export GROUP_ID=$(id -g)

# Rebuild avec les nouveaux IDs
docker compose build app
```

## BACK-GEN-15 — Base de données inaccessible

```bash
# Vérifier la santé du service PostgreSQL
docker compose ps db

# Voir les logs PostgreSQL
docker compose logs db

# Redémarrer si nécessaire
docker compose restart db
```

## BACK-GEN-16 — Application ne démarre pas

```bash
# Voir les logs de l'application
docker compose logs app

# Vérifier les permissions dans le conteneur
docker compose exec app ls -la /home/appuser/app

# Reconstruire l'image
docker compose build --no-cache app
```

## BACK-GEN-17 — Problèmes de dépendances Composer

```bash
# Supprimer le cache Composer et réinstaller
docker compose exec app composer clear-cache
docker compose exec app rm -rf vendor/
docker compose exec app composer install
```

## BACK-GEN-18 — Variables Docker

```bash
# Définir avant docker compose up
export USER_ID=$(id -u)
export GROUP_ID=$(id -g)
```

## BACK-GEN-19 — Prochaines Étapes

1. **Configuration** : Consulter [Architecture](architecture.md) pour comprendre la structure
2. **Développement** : Voir [Cycle de Vie d'une Requête](request-lifecycle.md)

L'application est maintenant prête pour le développement !

## BACK-GEN-20 — Notes Importantes

- **Jamais de commandes PHP/Composer directes** : Toujours passer par `docker compose exec app`
- **Auto-reload** : Les fichiers sont montés en volume, pas besoin de rebuild pour les changements de code
- **Permissions** : Configurées automatiquement via USER_ID/GROUP_ID
- **Premier lancement** : Penser à `docker compose build app` avant le premier `up`
