# Démarrage

## TODOLIST-GEN-01 — Installer : dépendances, `DATABASE_URL`, base, migrations

Documenté par le README (`README.md:13-46`). Prérequis : PHP 8.3 ou plus avec l'extension `pdo_sqlite`, Composer, la CLI Symfony (`README.md:6-11`). Le fichier `.env` n'est pas versionné : il se crée sur chaque poste.

```bash
composer install
# .env : DATABASE_URL="sqlite:///%kernel.project_dir%/var/data.db"
php bin/console doctrine:database:create
php bin/console doctrine:migrations:migrate
```

## TODOLIST-GEN-02 — Lancer en local par `symfony serve`

Documenté par le README (`README.md:48-52`). Aucune route ne répond sur `/` : la liste des tâches est à `/task` (`src/Controller/TaskController.php:14`).

```bash
symfony serve
```

## TODOLIST-GEN-03 — Générer le code par le maker

`symfony/maker-bundle` est installé en développement (`composer.json:76-78`, `config/bundles.php:7`), et le README documente ses commandes (`README.md:60-80`) ; le CRUD existant en est issu. Le code généré se garde et s'adapte ensuite aux règles de ce guide (libellés en français, TODOLIST-TPL-06 ; contraintes de validation, TODOLIST-DTO-03).

```bash
php bin/console make:entity Task
php bin/console make:migration
php bin/console make:crud Task
```
