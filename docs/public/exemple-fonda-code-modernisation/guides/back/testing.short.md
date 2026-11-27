# Testing Guidelines

## BACK-TST-01 — Tests unitaires dans tests/Unit/ : PHPUnit\TestCase, sans DB
Scope : validators, calculateurs, helpers, utilitaires (fonctions pures). Classe de base : `PHPUnit\Framework\TestCase`. Pas de DB, pas de mocking complexe. Convention : `{ClassName}Test.php`.

## BACK-TST-02 — Tests d'intégration dans tests/Integration/ : KernelTestCase, vraie DB
Scope : services, repositories complexes, EventSubscribers. Classe : `KernelTestCase`. Vraies dépendances DB et services core. Mocks autorisés uniquement pour services externes (APIs, emails). Convention : `{FeatureName}IntegrationTest.php`.

## BACK-TST-03 — Tests fonctionnels dans tests/Functional/ : WebTestCase, HTTP complet
Scope : controllers, authentification, workflows utilisateur. Classe : `WebTestCase`. Requêtes HTTP complètes avec vraie logique métier. Fixtures purgées et rechargées dans `setUp()`. Convention : `{ControllerName}ControllerTest.php`.

## BACK-TST-04 — Convention de nommage des classes de test
Format : `{ClassName}Test`. Exemple : `UserService` → `UserServiceTest`.

## BACK-TST-05 — Convention de nommage des méthodes de test
Format : `test{Action}With{Condition}()`. Nominal : `testCreateUserWithValidData()`. Erreur : `testCreateUserWithExistingEmail()`. Ressource manquante : `testUpdateUserNotFound()`.

## BACK-TST-06 — Pattern AAA (Arrange-Act-Assert) obligatoire
Structurer chaque test en trois phases commentées : Arrange (préparer), Act (exécuter), Assert (vérifier). Un seul concept par test.

## BACK-TST-07 — Data Providers pour tests paramétrés
Utiliser `@dataProvider` pour tester plusieurs cas avec la même logique. Le provider retourne un tableau associatif de cas nommés.

## BACK-TST-08 — Commandes d'exécution
`php bin/phpunit`, `--testsuite=Unit`, `--filter testMethodName`, `--stop-on-failure`, `--display-all-issues`.

## BACK-TST-09 — Couverture de code
`php bin/phpunit --coverage-html coverage/`, `--coverage-text`. Nécessite XDEBUG (`XDEBUG_MODE=coverage`) ou PCOV.

## BACK-TST-10 — Base de données de test séparée
Configurer `DATABASE_URL` dans `.env.test`. Initialiser avec `doctrine:database:create --env=test` puis migrer.

## BACK-TST-11 — Reset entre tests d'intégration : rollback par transaction
Ouvrir une transaction dans `setUp()` via `$this->entityManager->beginTransaction()` et faire `rollback()` dans `tearDown()`.

## BACK-TST-12 — Reset entre tests fonctionnels : purge et fixtures dans setUp()
Appeler `doctrine:fixtures:load --no-interaction --purge-with-truncate` dans `setUp()` via l'`Application` Symfony.

## BACK-TST-13 — Assertions de base PHPUnit
`assertTrue`, `assertFalse`, `assertEquals`, `assertSame`, `assertNull`, `assertInstanceOf`, `assertCount`.

## BACK-TST-14 — Assertions Symfony/API
`assertResponseIsSuccessful()`, `assertResponseStatusCodeSame(201)`, `assertResponseHeaderSame()`, `assertJsonContains()`.

## BACK-TST-15 — Assertions d'exceptions
`$this->expectException(Class::class)` et `$this->expectExceptionMessage('...')` avant le code qui doit lever l'exception.

## BACK-TST-16 — Résolution : service non public en test
Dans `config/services.yaml`, ajouter `when@test: services: _defaults: public: true` ou rendre public le service spécifique.

## BACK-TST-17 — Résolution : service sans classe définie
Déclarer le service complet avec `class:` et `arguments:` dans `when@test`, pas seulement `public: true`.

## BACK-TST-18 — Ce qu'il faut tester
Tests d'intégration : services (vraie DB), repositories complexes. Tests fonctionnels : controllers. Tests unitaires : validators, calculateurs, helpers.

## BACK-TST-19 — Ce qu'il ne faut PAS tester
Entités (getters/setters simples), DTOs sans logique, Mappers de mapping simple, Repositories CRUD basiques.

## BACK-TST-20 — Temps d'exécution cibles
Unitaires < 5s, Intégration < 30s, Fonctionnels < 2min, Suite complète < 5min.

## BACK-TST-21 — Bonnes pratiques : à faire
AAA pattern, un concept par test, noms descriptifs, fixtures pour les données, tester les cas limites, tester en contexte réel (pas mocké pour la logique métier).

## BACK-TST-22 — Bonnes pratiques : à éviter
Tests dépendants, modification d'état global, hardcoding de valeurs de production, tester des détails d'implémentation, mocker la logique métier core.
