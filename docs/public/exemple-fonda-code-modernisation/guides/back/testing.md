# Testing Guidelines

La stratégie de test suit une approche pyramide avec des tests unitaires, d'intégration et fonctionnels utilisant PHPUnit. L'objectif est de tester la logique métier en contexte réel via les tests d'intégration et fonctionnels.

## BACK-TST-01 — Tests unitaires (`tests/Unit/`)

- **Objectif** : Tester des fonctions pures et classes sans dépendances
- **Scope** : Validators, Calculateurs, Helpers, Utilitaires
- **Base classe** : `PHPUnit\Framework\TestCase`
- **Caractéristiques** : Pas de DB, pas de mocking complexe
- **Convention** : `{ClassName}Test.php`

## BACK-TST-02 — Tests d'intégration (`tests/Integration/`)

- **Objectif** : Tester la logique métier avec vraies dépendances core
- **Scope** : Services, Repositories (requêtes complexes), EventSubscribers
- **Base classe** : `Symfony\Bundle\FrameworkBundle\Test\KernelTestCase`
- **Vraies dépendances** : DB de test, services métier core
- **Mocks autorisés** : Services externes (APIs, emails, webhooks)
- **Convention** : `{FeatureName}IntegrationTest.php`

## BACK-TST-03 — Tests fonctionnels (`tests/Functional/`)

- **Objectif** : Tester les workflows complets bout en bout
- **Scope** : Controllers, authentification, autorisation, scénarios utilisateur
- **Base classe** : `Symfony\Bundle\FrameworkBundle\Test\WebTestCase`
- **Simulation** : Requêtes HTTP complètes avec vraie logique métier
- **Fixtures** : Purge et rechargement automatique avant chaque test
- **Convention** : `{ControllerName}ControllerTest.php`

## BACK-TST-04 — Conventions de nommage des classes de test

- **Format** : `{ClassName}Test`
- **Exemples** : `UserService` → `UserServiceTest`

## BACK-TST-05 — Conventions de nommage des méthodes de test

- **Format** : `test{Action}With{Condition}()`
- **Cas nominal** : `testCreateUserWithValidData()`
- **Cas d'erreur** : `testCreateUserWithExistingEmail()`
- **Ressource manquante** : `testUpdateUserNotFound()`

## BACK-TST-06 — Structure des tests (AAA Pattern)

Utilisez le pattern **Arrange-Act-Assert** pour structurer vos tests :

```php
public function testCreateUserWithValidData(): void
{
    // Prepare the data
    $email = 'test@example.com';
    $password = 'password123';
    
    // Execute the action
    $user = new User($email, $password);
    
    // Verify the result
    $this->assertEquals($email, $user->getEmail());
    $this->assertNotEmpty($user->getPassword());
}
```

## BACK-TST-07 — Data Providers pour tests paramétrés

```php
/**
 * @dataProvider emailProvider
 */
public function testValidateEmailWithVariousFormats(string $email, bool $expected): void
{
    $validator = new EmailValidator();
    $result = $validator->isValid($email);
    
    $this->assertEquals($expected, $result);
}

public function emailProvider(): array
{
    return [
        'valid email' => ['valid@email.com', true],
        'invalid format' => ['invalid.email', false],
        'empty email' => ['', false],
        'email with spaces' => ['user @example.com', false],
        'missing domain' => ['user@', false],
        'missing local part' => ['@example.com', false],
    ];
}
```

## BACK-TST-08 — Commandes d'exécution des tests

```bash
# Tous les tests
php bin/phpunit

# Suite spécifique
php bin/phpunit --testsuite=Unit
php bin/phpunit --testsuite=Functional

# Fichier spécifique
php bin/phpunit tests/Unit/Service/UserServiceTest.php

# Test spécifique avec filtre
php bin/phpunit --filter testCreateUserWithValidData

# Mode debug (informations de débogage détaillées)
php bin/phpunit --debug

# Arrêter à la première erreur
php bin/phpunit --stop-on-failure

# Afficher les notices PHPUnit (warnings, deprecated, etc.)
php bin/phpunit --display-phpunit-notices

# Afficher toutes les issues (notices, warnings, deprecations)
php bin/phpunit --display-all-issues

# Combinaisons utiles pour le debug
php bin/phpunit --display-phpunit-notices --debug
php bin/phpunit --display-all-issues --stop-on-failure
```

## BACK-TST-09 — Commandes de couverture de code

```bash
# Rapport HTML
php bin/phpunit --coverage-html coverage/

# Rapport console
php bin/phpunit --coverage-text

# Avec XDEBUG
XDEBUG_MODE=coverage php bin/phpunit --coverage-html coverage/

# Avec PCOV
php -d pcov.enabled=1 bin/phpunit --coverage-html coverage/
```

## BACK-TST-10 — Configuration de la base de données de test

```env
DATABASE_URL="postgresql://user:password@db:5432/fitconnect_test"
```

Initialisation :

```bash
# Créer la base de données de test
php bin/console doctrine:database:create --env=test

# Exécuter les migrations
php bin/console doctrine:migrations:migrate --env=test --no-interaction

# Charger les fixtures (optionnel)
php bin/console doctrine:fixtures:load --env=test --no-interaction
```

## BACK-TST-11 — Reset de la base entre les tests d'intégration (transactions)

```php
protected function setUp(): void
{
    self::bootKernel();
    
    $this->entityManager = static::getContainer()
        ->get('doctrine')
        ->getManager();
        
    // Utiliser les transactions pour un reset rapide
    $this->entityManager->beginTransaction();
}

protected function tearDown(): void
{
    $this->entityManager->rollback();
    $this->entityManager->close();
    parent::tearDown();
}
```

## BACK-TST-12 — Reset de la base entre les tests fonctionnels (fixtures)

```php
use Symfony\Bundle\FrameworkBundle\Console\Application;
use Symfony\Component\Console\Input\StringInput;

protected function setUp(): void
{
    $this->client = static::createClient();
    $this->loadFixtures();
}

private function loadFixtures(): void
{
    $application = new Application($this->client->getKernel());
    $application->setAutoExit(false);
    
    // Purger et recharger les fixtures
    $application->run(new StringInput('doctrine:fixtures:load --no-interaction --purge-with-truncate'));
}
```

## BACK-TST-13 — Assertions de base

```php
$this->assertTrue($condition);
$this->assertFalse($condition);
$this->assertEquals($expected, $actual);
$this->assertSame($expected, $actual); // Comparaison stricte
$this->assertNull($value);
$this->assertNotNull($value);
$this->assertInstanceOf(User::class, $user);
$this->assertCount(5, $collection);
```

## BACK-TST-14 — Assertions Symfony/API

```php
$this->assertResponseIsSuccessful(); // Status 2xx
$this->assertResponseStatusCodeSame(201);
$this->assertResponseHeaderSame('Content-Type', 'application/json');
$this->assertJsonContains(['email' => 'test@example.com']);
$this->assertEmailCount(1); // Avec Symfony Mailer
$this->assertSelectorExists('.class-name');
$this->assertSelectorTextContains('h1', 'Title');
```

## BACK-TST-15 — Assertions d'exceptions

```php
$this->expectException(\InvalidArgumentException::class);
$this->expectExceptionMessage('Invalid email format');

// Code qui doit lever l'exception
$service->validateEmail('invalid');
```

## BACK-TST-16 — Résolution : service non public en environnement de test

Si vous rencontrez l'erreur "The service X is not public", rendez le service public en environnement de test :

**config/services.yaml** :
```yaml
services:
    # Configuration par défaut
    _defaults:
        autowire: true
        autoconfigure: true

when@test:
    services:
        _defaults:
            public: true
            
        # Ou pour un service spécifique
        App\Service\YourService:
            public: true
```

**Utilisation dans le test** :
```php
class YourServiceTest extends KernelTestCase
{
    private YourService $service;
    
    protected function setUp(): void
    {
        self::bootKernel();
        $this->service = static::getContainer()->get(YourService::class);
    }
}
```

## BACK-TST-17 — Résolution : service sans classe définie

Si vous rencontrez l'erreur `The definition for "service_name" has no class`, cela indique qu'un service est déclaré dans la configuration mais sans spécifier sa classe ou ses arguments.

**Problème** : Service déclaré incomplet
```yaml
# Configuration incomplète
when@test:
    services:
        security.user.provider.concrete.app_user_provider:
            public: true  # Manque la classe et les arguments
```

**Solution** : Définition complète du service
```yaml
# Configuration complète
when@test:
    services:
        security.user.provider.concrete.app_user_provider:
            class: Symfony\Bridge\Doctrine\Security\User\EntityUserProvider
            arguments:
                - '@doctrine'              # Service ManagerRegistry
                - 'App\Entity\User'        # Classe de l'entité
                - 'email'                  # Propriété d'identification
            public: true
```

## BACK-TST-18 — Éléments à tester

- **Tests d'intégration** : Services (logique métier), Repositories complexes
  - Vraies dépendances : DB, services core
  - Mocks : Services externes (APIs, emails, webhooks)
- **Tests fonctionnels** : Controllers (workflows complets)
- **Tests unitaires** : Validators, Calculateurs, Helpers (fonctions pures)

## BACK-TST-19 — Éléments à NE PAS tester

- **Entités** : Classes simples (getters/setters)
- **DTOs** : Classes simples sans logique
- **Mappers** : Mapping "bête" sans intelligence
- **Repositories simples** : Méthodes CRUD basiques

## BACK-TST-20 — Temps d'exécution cibles

- **Tests unitaires** : < 5 secondes
- **Tests d'intégration** : < 30 secondes  
- **Tests fonctionnels** : < 2 minutes
- **Suite complète** : < 5 minutes

## BACK-TST-21 — Bonnes pratiques : à faire

- Suivre le pattern AAA (Arrange-Act-Assert)
- Un seul concept par test
- Noms de test descriptifs suivant le format `test{Action}With{Condition}()`
- Utiliser des fixtures pour les données de test
- Tester les cas limites et d'erreur
- Tester la logique métier en contexte réel (pas mockée)

## BACK-TST-22 — Bonnes pratiques : à éviter

- Tests dépendants entre eux
- Tests qui modifient l'état global
- Hardcoder des valeurs de production
- Tester des détails d'implémentation
- Tests trop longs ou complexes
- Tester des classes "bêtes" (DTOs/Mappers/Entités simples)
- Mocker la logique métier core (préférer le contexte réel)
- Ignorer les tests qui échouent
