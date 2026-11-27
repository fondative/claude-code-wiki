# Guide de Démarrage

## BACK-GEN-01 — Configuration de l'environnement

Avant toute opération Docker, exporter `USER_ID=$(id -u)` et `GROUP_ID=$(id -g)` dans le shell. Ces variables sont requises pour que les permissions des fichiers dans le conteneur correspondent à l'utilisateur hôte.

## BACK-GEN-02 — Construction de l'image de l'application

Lancer `docker compose build app` pour construire l'image PHP lors du premier démarrage ou après modification du Dockerfile. Cette étape est requise une seule fois avant le premier `docker compose up`.

## BACK-GEN-03 — Démarrage avec Docker

`docker compose up -d` démarre tous les services en arrière-plan. Vérifier leur état avec `docker compose ps`. L'ensemble de l'infrastructure (app, nginx, db, adminer, mailpit) est démarré en une seule commande.

## BACK-GEN-04 — Configuration de la base de données

Enchaîner quatre commandes après le premier démarrage : `doctrine:database:create`, `doctrine:migrations:migrate`, optionnellement `doctrine:fixtures:load`, puis répéter create et migrate avec `--env=test` pour la base de test. L'API est ensuite accessible sur `http://localhost:8000`.

## BACK-GEN-05 — Service Application (app)

Le service `app` exécute PHP 8.5 FPM Alpine. Le code source est monté en volume, ce qui permet l'auto-reload sans rebuild. Il communique avec nginx via FastCGI en interne.

## BACK-GEN-06 — Service Nginx

Le service `nginx` (image 1.29-alpine) expose le port 8000 et sert de proxy vers le service PHP. C'est le point d'entrée HTTP de l'application accessible à `http://localhost:8000`.

## BACK-GEN-07 — Service PostgreSQL (db)

PostgreSQL 16-alpine tourne sur le port 5432. La base `app_db` est accessible avec les credentials `postgres`/`postgres`, via le hostname `db` depuis les autres conteneurs ou `localhost` depuis l'hôte.

## BACK-GEN-08 — Service Adminer

Adminer est disponible sur `http://localhost:8080` avec login automatique configuré sur la base PostgreSQL. C'est l'interface web de gestion de la base de données en développement.

## BACK-GEN-09 — Service MailPit

MailPit capture tous les emails sortants sans les envoyer. L'interface web est sur `http://localhost:8025`, le serveur SMTP écoute sur le port 1025. Indispensable pour tester les fonctionnalités d'envoi d'email.

## BACK-GEN-10 — Commandes Docker

Les commandes essentielles sont `up -d`, `down`, `logs -f app`, `exec app sh`, `restart app` et `build app`. Toutes opèrent sur le `docker-compose.yml` du projet sans paramètre supplémentaire.

## BACK-GEN-11 — Commandes Symfony (toujours via Docker)

Toutes les commandes PHP et Composer doivent passer par `docker compose exec app`. Les commandes courantes couvrent Symfony (`cache:clear`, `debug:router`), Composer (`install`, `require`), les tests (`php bin/phpunit`) et la base de données (`doctrine:migrations:migrate`).

## BACK-GEN-12 — Workflow de développement avec Docker

Le workflow standard en six étapes : `up -d` → `composer install` → `migrations:migrate` + `fixtures:load` → `phpunit` → développement avec auto-reload → `cache:clear` et `dump-autoload` si nécessaire. Les modifications de code sont immédiatement disponibles grâce au volume monté.

## BACK-GEN-13 — Port déjà utilisé

En cas de conflit de port, identifier le processus bloquant avec `sudo netstat -tulpn | grep :8000` puis modifier le port correspondant dans `docker-compose.yml`.

## BACK-GEN-14 — Permissions Docker

Si les fichiers créés dans le conteneur appartiennent à root, vérifier que `USER_ID` et `GROUP_ID` sont exportés avant `docker compose up`. Re-définir les variables et relancer `docker compose build app` pour reconstruire avec les bons IDs.

## BACK-GEN-15 — Base de données inaccessible

Vérifier l'état du service avec `docker compose ps db`. Consulter les logs avec `docker compose logs db`. Si le service est en erreur, `docker compose restart db` suffit généralement à le remettre en route.

## BACK-GEN-16 — Application ne démarre pas

Consulter `docker compose logs app` pour identifier l'erreur. Vérifier les permissions avec `ls -la` dans le conteneur. En dernier recours, `docker compose build --no-cache app` reconstruit l'image complètement.

## BACK-GEN-17 — Problèmes de dépendances Composer

En cas de conflits ou erreurs Composer, vider le cache avec `composer clear-cache`, supprimer `vendor/` et relancer `composer install`. Cette séquence résout la majorité des problèmes de dépendances corrompues.

## BACK-GEN-18 — Variables Docker

`USER_ID` et `GROUP_ID` doivent être exportés dans le shell avant chaque session de travail si elles ne sont pas persistées dans le profil shell. Les définir systématiquement avant `docker compose up`.

## BACK-GEN-19 — Prochaines Étapes

Après l'installation, consulter [Architecture](architecture.md) pour comprendre la structure du projet et [Cycle de Vie d'une Requête](request-lifecycle.md) pour comprendre comment développer de nouveaux endpoints.

## BACK-GEN-20 — Notes Importantes

Ne jamais exécuter de commandes PHP ou Composer directement sur l'hôte : toujours passer par `docker compose exec app`. Le premier lancement nécessite impérativement `docker compose build app`. Les permissions sont gérées automatiquement via USER_ID/GROUP_ID.
