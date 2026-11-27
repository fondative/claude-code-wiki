# Base de données et migrations

## TODOLIST-DB-01 — Connexion par `DATABASE_URL`, base SQLite

La base se configure par la seule variable `DATABASE_URL` (en local : `sqlite:///%kernel.project_dir%/var/data.db`), jamais en dur dans `doctrine.yaml` ; la base de référence est SQLite.

## TODOLIST-DB-02 — Les migrations vivent dans `migrations/`, espace de noms `DoctrineMigrations`

Une migration est une classe `Version<horodatage>` de `migrations/`, dans l'espace de noms `DoctrineMigrations` — jamais sous `App\`, que l'autoload chargerait.

## TODOLIST-DB-03 — Tout changement de schéma passe par une migration générée

Modifier l'entité, générer la migration par `php bin/console make:migration`, puis l'appliquer par `php bin/console doctrine:migrations:migrate` ; le schéma ne se modifie pas à la main.

## TODOLIST-DB-04 — Le SQL des migrations est compatible SQLite

La base de référence étant SQLite, le SQL d'une migration — généré ou complété à la main — s'exécute sur SQLite.
