# Base de données et migrations

## TODOLIST-DB-01 — Connexion par `DATABASE_URL`, base SQLite

`config/packages/doctrine.yaml:3` lit l'URL de connexion dans `DATABASE_URL`. Le README documente SQLite comme base du projet et la valeur à donner (`README.md:11`, `README.md:35-38`) ; la migration existante est écrite pour SQLite (`AUTOINCREMENT`, `CLOB`, `migrations/Version20250218203342.php:23`). Le fichier `.env` n'est pas versionné : chaque poste fournit sa valeur.

```ini
DATABASE_URL="sqlite:///%kernel.project_dir%/var/data.db"
```

## TODOLIST-DB-02 — Les migrations vivent dans `migrations/`, espace de noms `DoctrineMigrations`

`config/packages/doctrine_migrations.yaml:2-5` fixe le dossier et l'espace de noms ; le commentaire de la configuration rappelle qu'il doit rester distinct de `App\Migrations`, les migrations ne devant pas être chargées par l'autoload.

Exemple du projet : `migrations/Version20250218203342.php:5` (`namespace DoctrineMigrations;`), `:13` (`final class Version20250218203342 extends AbstractMigration`).

## TODOLIST-DB-03 — Tout changement de schéma passe par une migration générée

Le README documente le cycle (`README.md:69-76`) : générer la migration depuis l'écart entre les entités et la base, puis l'appliquer. La migration porte le passage (`up()`) et son retour (`down()`).

```bash
php bin/console make:migration
php bin/console doctrine:migrations:migrate
```

Exemple du projet : `migrations/Version20250218203342.php:20-30` (`up()` crée la table, `down()` la supprime).

## TODOLIST-DB-04 — Le SQL des migrations est compatible SQLite

Le README fait de SQLite la base du projet (`README.md:11`, `README.md:86`), et la migration existante en emploie la syntaxe (`INTEGER PRIMARY KEY AUTOINCREMENT`, `CLOB`, `migrations/Version20250218203342.php:23`). Une migration générée par `make:migration` sur la base SQLite l'est d'office ; un SQL ajouté ou modifié à la main doit l'être aussi, et se vérifie par `doctrine:migrations:migrate` sur cette base.
