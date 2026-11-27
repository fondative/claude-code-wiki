# Guide TodoList

## Convention de chargement

Chaque fichier listé dans ce manifest est une version condensée (`*.short.md`) : règles avec IDs stables, descriptions concises, sans exemples de code détaillés.

**Pour chaque fichier `X.short.md`, une version complète `X.md` existe au même emplacement.** Elle contient les exemples de code, les cas particuliers, les explications détaillées et les patterns d'implémentation — les IDs des règles sont identiques dans les deux versions.

**Charger la version complète `X.md` uniquement si :**
- Un exemple de code ou un pattern d'implémentation est nécessaire pour préciser une tâche
- Une règle citée manque de contexte pour être appliquée correctement
- Une décision technique dépend d'un détail non visible dans la version condensée

Dans les autres cas, la version condensée suffit pour la planification et la citation des règles.

---

| Fichier | Préfixe ID | Scope | Description |
|---|---|---|---|
| code-standards.short.md | TODOLIST-STD | * | Espaces de noms, nommage des classes, typage, imports, langue du code |
| architecture.short.md | TODOLIST-ARC | * | Dossiers par type technique, injection automatique des services, pas de couche de services |
| create-controller.short.md | TODOLIST-CTL | controller, endpoint, route | Contrôleurs Symfony : routes par attributs, noms de routes, cycle d'un formulaire, suppression, filtres |
| create-form.short.md | TODOLIST-DTO | form, dto, input | Formulaires Symfony : classe `<Entité>Type`, protection CSRF, contraintes de validation, valeurs fermées |
| create-entity.short.md | TODOLIST-ENT | entity, model | Entités Doctrine : mapping par attributs, colonnes, accesseurs, énumérations |
| create-repository.short.md | TODOLIST-REP | repository, entity, db | Repositories Doctrine : classe de base, requêtes nommées au QueryBuilder |
| database-setup.short.md | TODOLIST-DB | db, migration, entity | Connexion SQLite, migrations Doctrine et leur cycle |
| templates.short.md | TODOLIST-TPL | template, page, layout | Templates Twig : organisation, héritage, liens, fragments, échappement, langue des libellés |
| styling.short.md | TODOLIST-STY | style, theme, template | Feuille de style globale unique |
| testing.short.md | TODOLIST-TST | test-unit, test-integration, test-e2e | Tests PHPUnit : organisation, environnement, classe de base fonctionnelle, tests unitaires, envoi des formulaires, assertions |
| getting-started.short.md | TODOLIST-GEN | * | Installation, lancement et génération de code par le maker |

## Commandes

tests : `php bin/phpunit` (exige `pdo_sqlite` ; sur un poste qui ne l'a pas : `docker run --rm --user $(id -u):$(id -g) -v "$PWD":/app -w /app php:8.3-cli php bin/phpunit`) ; lint : `php bin/console lint:twig templates && php bin/console lint:yaml config && php bin/console lint:container` ; typage : aucun
