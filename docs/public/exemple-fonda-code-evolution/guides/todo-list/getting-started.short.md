# Démarrage

## TODOLIST-GEN-01 — Installer : dépendances, `DATABASE_URL`, base, migrations

`composer install`, renseigner `DATABASE_URL` (SQLite) dans `.env`, puis `php bin/console doctrine:database:create` et `php bin/console doctrine:migrations:migrate`.

## TODOLIST-GEN-02 — Lancer en local par `symfony serve`

Le serveur de développement se lance par `symfony serve` ; l'application répond sous `/task`.

## TODOLIST-GEN-03 — Générer le code par le maker

Contrôleur, entité, CRUD et migration se génèrent par `php bin/console make:controller`, `make:entity`, `make:crud`, `make:migration`, puis le code produit s'adapte aux règles du guide.
