# Conventions Test First pour la logique métier

Écrire les tests **avant** l'implémentation pour la logique métier uniquement. Cette approche Test First garantit que la logique métier est correctement implémentée et testée en se concentrant sur les spécifications comportementales.

**Test First pour la logique métier** : Écrire les tests comportementaux avant le code, uniquement pour les services et la logique des contrôleurs. L'accent est mis sur la validation des spécifications métier. Les DTOs et infrastructure peuvent être implémentés directement.

## BACK-TDD-01 — Scope : composants à tester en priorité (Test First)

- **Services métier**
- **Controllers**
- **Repositories**
- **Validators métier** (logique de validation business)
- **Calculateurs** (PriceCalculator, TaxCalculator)

## BACK-TDD-02 — Scope : composants sans Test First obligatoire

- **Routes et configuration** (tests fonctionnels après implémentation)
- **Configuration** (services.yaml, routes.yaml)
- **ExceptionSubscriber** (tests d'intégration)

## BACK-TDD-03 — Scope : composants à NE PAS tester

- **Entités**
- **DTOs**
- **Mappers**

## BACK-TDD-04 — Architecture du projet et flux de test

D'après `docs/development/architecture.md`, le flux est :
```
HTTP Request → Controller → DTO → Service → Repository → Entity
HTTP Response ← Controller ← ControllerHelper ← Service ← Entity
```

**Composants à tester en priorité :**
- **Service Layer** : Orchestration de la logique métier et validation des règles business
- **Controllers** : Logique d'orchestration et gestion des cas métier
- **Mappers** : Transformation unidirectionnelle DTO → Entity

## BACK-TDD-05 — Étape 1 : identifier la logique métier

Avant de coder, demandez-vous :
- Cette classe/méthode contient-elle de la logique métier ?
- Y a-t-il des règles de validation/calcul/transformation ?
- Cette logique peut-elle être testée unitairement ?

## BACK-TDD-06 — Étape 2 : écrire les tests de comportement pour un service

Écrivez directement les tests de comportement pour les services.

```php
namespace App\Tests\Unit\Service;

use App\Entity\User;
use App\Service\UserService;
use App\Repository\UserRepositoryInterface;
use App\Dto\CreateUserDto;
use App\Exception\DomainException;
use PHPUnit\Framework\TestCase;
use Doctrine\ORM\EntityManagerInterface;

class UserServiceTest extends TestCase
{
    private UserService $userService;
    private UserRepositoryInterface $userRepository;
    private EntityManagerInterface $entityManager;
    
    protected function setUp(): void
    {
        $this->userRepository = $this->createMock(UserRepositoryInterface::class);
        $this->entityManager = $this->createMock(EntityManagerInterface::class);
        
        $this->userService = new UserService(
            $this->userRepository,
            $this->entityManager
        );
    }
    
    public function testCreateUserWithValidData(): void
    {
        $dto = new CreateUserDto();
        $dto->firstName = 'John';
        $dto->email = 'john@example.com';
        
        $this->userRepository->expects($this->once())
            ->method('emailExists')
            ->with('john@example.com')
            ->willReturn(false);
            
        $this->entityManager->expects($this->once())
            ->method('persist')
            ->with($this->isInstanceOf(User::class));
            
        $this->entityManager->expects($this->once())
            ->method('flush');
        
        $user = $this->userService->createUser($dto);
        
        $this->assertEquals('John', $user->getFirstName());
        $this->assertEquals('john@example.com', $user->getEmail());
    }
    
    public function testCreateUserWithExistingEmail(): void
    {
        $dto = new CreateUserDto();
        $dto->email = 'existing@example.com';
        
        $this->userRepository->expects($this->once())
            ->method('emailExists')
            ->with('existing@example.com')
            ->willReturn(true);
        
        $this->expectException(DomainException::class);
        $this->expectExceptionMessage('email_already_exists');
        
        $this->userService->createUser($dto);
    }
}
```

## BACK-TDD-07 — Étape 3 : implémenter le service pour satisfaire les spécifications

```php
namespace App\Service;

use App\Entity\User;
use App\Dto\CreateUserDto;
use App\Repository\UserRepositoryInterface;
use App\Exception\DomainException;
use Doctrine\ORM\EntityManagerInterface;

class UserService
{
    public function __construct(
        private UserRepositoryInterface $userRepository,
        private EntityManagerInterface $entityManager
    ) {}
    
    public function createUser(CreateUserDto $dto): User
    {
        // Business validation
        if ($this->userRepository->emailExists($dto->email)) {
            throw new DomainException('email_already_exists', 'Email already exists');
        }
        
        // Entity creation
        $user = new User();
        $user->setFirstName($dto->firstName);
        $user->setEmail($dto->email);
        
        // Persistence
        $this->entityManager->persist($user);
        $this->entityManager->flush();
        
        return $user;
    }
}
```

## BACK-TDD-08 — Exemple pratique : service de mise à jour d'utilisateur

```php
namespace App\Tests\Unit\Service;

class UserServiceTest extends TestCase
{
    public function testUpdateUserWithValidData(): void
    {
        $userId = 'uuid-123';
        $existingUser = new User();
        $existingUser->setEmail('old@example.com');
        
        $dto = new UpdateUserDto();
        $dto->firstName = 'John';
        $dto->email = 'new@example.com';
        
        $this->userRepository->expects($this->once())
            ->method('findById')
            ->with($userId)
            ->willReturn($existingUser);
            
        $this->userRepository->expects($this->once())
            ->method('emailExists')
            ->with('new@example.com')
            ->willReturn(false);
        
        $user = $this->userService->updateUser($userId, $dto);
        
        $this->assertEquals('John', $user->getFirstName());
        $this->assertEquals('new@example.com', $user->getEmail());
    }
    
    public function testUpdateUserNotFound(): void
    {
        $this->userRepository->expects($this->once())
            ->method('findById')
            ->with('invalid-id')
            ->willReturn(null);
        
        $this->expectException(NotFoundException::class);
        
        $this->userService->updateUser('invalid-id', new UpdateUserDto());
    }
}
```

## BACK-TDD-09 — Exemple pratique : tests de Controller (logique métier uniquement)

```php
namespace App\Tests\Unit\Controller;

use App\Controller\UserController;
use App\Service\UserService;
use App\Dto\CreateUserDto;
use App\Entity\User;
use App\Helper\ControllerHelper;
use PHPUnit\Framework\TestCase;
use Symfony\Component\HttpFoundation\JsonResponse;

class UserControllerTest extends TestCase
{
    private UserController $controller;
    private UserService $userService;
    private ControllerHelper $controllerHelper;
    
    protected function setUp(): void
    {
        $this->userService = $this->createMock(UserService::class);
        $this->controllerHelper = $this->createMock(ControllerHelper::class);
        
        $this->controller = new UserController();
        $this->controller->setUserService($this->userService);
        $this->controller->setControllerHelper($this->controllerHelper);
    }
    
    public function testCreateUserSuccess(): void
    {
        $dto = new CreateUserDto();
        $user = new User();
        
        $this->userService->expects($this->once())
            ->method('createUser')
            ->with($dto)
            ->willReturn($user);
            
        $expectedResponse = new JsonResponse(['id' => 'uuid'], 201);
        $this->controllerHelper->expects($this->once())
            ->method('createdResponse')
            ->with($user)
            ->willReturn($expectedResponse);
        
        $response = $this->controller->create($dto);
        
        $this->assertEquals(201, $response->getStatusCode());
    }
}
```

## BACK-TDD-10 — Exemple pratique : tests de Mapper

```php
namespace App\Tests\Unit\Mapper;

use App\Mapper\UserMapper;
use App\Entity\User;
use App\Dto\UpdateUserDto;
use PHPUnit\Framework\TestCase;

class UserMapperTest extends TestCase
{
    private UserMapper $mapper;
    
    protected function setUp(): void
    {
        $this->mapper = new UserMapper();
    }
    
    public function testMapUpdateUserDtoToUser(): void
    {
        $user = new User();
        $user->setFirstName('Old Name');
        $user->setEmail('old@example.com');
        
        $dto = new UpdateUserDto();
        $dto->firstName = 'New Name';
        $dto->email = null; // Should not be updated
        
        $result = $this->mapper->mapUpdateUserDtoToUser($dto, $user);
        
        $this->assertEquals('New Name', $result->getFirstName());
        $this->assertEquals('old@example.com', $result->getEmail()); // Unchanged
    }
    
    public function testMapWithNullValues(): void
    {
        // Test that null values don't modify the entity
        $user = new User();
        $user->setFirstName('Existing');
        
        $dto = new UpdateUserDto();
        $dto->firstName = null;
        
        $result = $this->mapper->mapUpdateUserDtoToUser($dto, $user);
        
        $this->assertEquals('Existing', $result->getFirstName());
    }
}
```

## BACK-TDD-11 — Bonne pratique : nommage des tests

- `testCreateUserWithValidData()` - Cas nominal
- `testCreateUserWithExistingEmail()` - Cas d'erreur métier
- `testUpdateUserNotFound()` - Cas d'erreur de ressource
- `testSearchUsersWithFilters()` - Cas avec paramètres

## BACK-TDD-12 — Bonne pratique : cas de tests à couvrir pour les services

1. **Cas nominal** : Fonctionnement normal avec données valides
2. **Validations métier** : Email unique, permissions, contraintes business
3. **Cas d'erreur** : Ressources introuvables, données invalides
4. **Interactions repository** : Vérifier les appels aux repositories
5. **Transactions** : Vérifier persist/flush si applicable

## BACK-TDD-13 — Anti-pattern : tests trop couplés à l'implémentation

```php
// MAUVAIS - Teste l'ordre des appels repository
public function testCallsRepositoryInSpecificOrder(): void
{
    // Too coupled to internal implementation
}

// BON - Teste le comportement métier
public function testCreateUserSavesWithCorrectData(): void
{
    // Tests result and important interactions
}
```

## BACK-TDD-14 — Anti-pattern : tests sans validation des interactions

```php
// MAUVAIS - N'assure pas que le repository est appelé
public function testCreateUser(): void
{
    $result = $this->service->createUser($dto);
    $this->assertInstanceOf(User::class, $result);
}

// BON - Vérifie les interactions critiques
public function testCreateUserCallsRepository(): void
{
    $this->repository->expects($this->once())
        ->method('emailExists');
    
    $this->service->createUser($dto);
}
```

## BACK-TDD-15 — Workflow Test First recommandé

1. **Identifier** la logique métier et ses spécifications (service/controller)
2. **Spécifier** les comportements attendus via les tests (cas nominal + cas d'erreur)
3. **Implémenter** la solution complète pour satisfaire les spécifications
4. **Valider** que tous les comportements fonctionnent correctement
5. **Tests fonctionnels** pour l'intégration complète

**Caractéristiques de l'approche :**
- Implémentation complète acceptable dès le premier passage
- Focus sur les spécifications métier
- Flexibilité dans l'ordre d'écriture des tests (regroupement logique possible)

Cette approche Test First garantit que votre logique métier dans les services et contrôleurs est solide et testée, en suivant l'architecture modulaire du projet avec une approche pragmatique.
