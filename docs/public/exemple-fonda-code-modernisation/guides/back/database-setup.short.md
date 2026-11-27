# Base de Données et Données de Test

## BACK-DB-01 — Générer une migration après chaque modification d'entité
Après toute création ou modification d'entité : `php bin/console doctrine:migrations:diff` pour générer, puis `doctrine:migrations:migrate` pour exécuter. Vérifier le fichier généré avant de l'exécuter.

## BACK-DB-02 — Un fichier de fixtures par entité principale dans src/DataFixtures/
Chaque entité principale a son propre fichier de fixtures : `UserFixtures.php`, `ProductFixtures.php`, etc. Ne pas tout mettre dans un seul fichier `AppFixtures.php`.

## BACK-DB-03 — Structure d'une fixture de base
Étendre `Fixture`, implémenter `load(ObjectManager $manager)`, créer les entités, appeler `$manager->persist()` et `$manager->flush()`. Utiliser `$this->addReference()` pour les rendre accessibles aux fixtures dépendantes.

## BACK-DB-04 — Fixture avec dépendances : implémenter DependentFixtureInterface
Implémenter `DependentFixtureInterface` et déclarer `getDependencies()` retournant les classes de fixtures requises. Utiliser `$this->getReference()` pour accéder aux entités des fixtures parentes.

## BACK-DB-05 — Fixture avec relations complexes
Pour les relations imbriquées (commandes avec items), créer les entités enfants dans la même boucle, les persister individuellement, et les ajouter à l'entité parente avant le flush final.

## BACK-DB-06 — Fixtures avec groupes : implémenter FixtureGroupInterface
`FixtureGroupInterface` permet de charger des sous-ensembles de fixtures. `getGroups()` retourne les noms de groupes (`admin`, `production`, etc.).

## BACK-DB-07 — Commandes de chargement des fixtures
`doctrine:fixtures:load` (recrée la DB), `--append` (sans purge), `--group=admin` (groupe spécifique), `--dry-run` (vérification), `--purge-with-truncate` (purge par truncate).

## BACK-DB-08 — Reset complet de la base
Séquence : `doctrine:database:drop --force` → `doctrine:database:create` → `doctrine:migrations:migrate --no-interaction` → `doctrine:fixtures:load --no-interaction`.

## BACK-DB-09 — Un fichier par entité principale
```
src/DataFixtures/
├── UserFixtures.php     // CORRECT
└── AppFixtures.php      // INCORRECT - tout mélangé
```

## BACK-DB-10 — Références en constantes publiques
Déclarer `public const USER_REFERENCE = 'user_';` et utiliser `self::USER_REFERENCE . $i` pour les références. Ne pas hardcoder les chaînes de référence.

## BACK-DB-11 — Dépendances explicites avec DependentFixtureInterface
Déclarer toutes les dépendances dans `getDependencies()`. Ne pas compter sur un ordre de chargement implicite.
