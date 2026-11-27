# Mocking Strategies

Les doubles de test (mocks, stubs, spies) permettent d'isoler le code testé de ses dépendances. Utilisez-les pour créer des tests rapides, fiables et prévisibles.

## BACK-MOC-01 — Quand utiliser les mocks selon le type de test

- **Tests unitaires** : Mocker TOUTES les dépendances externes
- **Tests d'intégration** : Mocker uniquement les services externes (API, emails)
- **Tests fonctionnels** : Minimal mocking, utiliser la vraie infrastructure

## BACK-MOC-02 — Mock (avec expectations)

Vérifie que certaines méthodes sont appelées avec des paramètres spécifiques.

```php
$repository = $this->createMock(UserRepository::class);
$repository->expects($this->once())
    ->method('save')
    ->with($this->isInstanceOf(User::class));
```

## BACK-MOC-03 — Stub (sans expectations)

Retourne des valeurs prédéfinies sans vérifier les appels.

```php
$repository = $this->createStub(UserRepository::class);
$repository->method('findById')
    ->willReturn(new User());
```

## BACK-MOC-04 — Spy (vérification avec expects)

Vérifier les interactions avec expects().

```php
$repository = $this->createMock(UserRepository::class);
$repository->expects($this->once())
    ->method('save')
    ->with($this->anything());

// ... test code execution
// Verifications are done automatically
```

## BACK-MOC-05 — Mocking de EntityManagerInterface

```php
$entityManager = $this->createMock(EntityManagerInterface::class);
$entityManager->expects($this->once())
    ->method('persist')
    ->with($this->isInstanceOf(User::class));
    
$entityManager->expects($this->once())
    ->method('flush');
```

## BACK-MOC-06 — Mocking d'un repository personnalisé

```php
$userRepository = $this->createMock(UserRepository::class);

// Mock a method that returns a user
$userRepository->method('findByEmail')
    ->with('test@example.com')
    ->willReturn($expectedUser);

// Mock a method that can return null
$userRepository->method('find')
    ->with(999)
    ->willReturn(null);

// Mock a method that returns a collection
$userRepository->method('findActiveUsers')
    ->willReturn([$user1, $user2]);
```

## BACK-MOC-07 — Mocking de ValidatorInterface

```php
$validator = $this->createMock(ValidatorInterface::class);

// Case without validation errors
$validator->method('validate')
    ->willReturn(new ConstraintViolationList());

// Case with validation errors
$violations = new ConstraintViolationList();
$violations->add(new ConstraintViolation('Email is required', null, [], '', 'email', ''));
$validator->method('validate')
    ->willReturn($violations);
```

## BACK-MOC-08 — Mocking de SerializerInterface

```php
$serializer = $this->createMock(SerializerInterface::class);
$serializer->method('serialize')
    ->with($this->anything(), 'json', ['groups' => ['default']])
    ->willReturn('{"id": 1, "email": "test@example.com"}');

$serializer->method('deserialize')
    ->with($this->isString(), CreateUserDto::class, 'json')
    ->willReturn($createUserDto);
```

## BACK-MOC-09 — Mocking de LoggerInterface

**Recommandé - NullLogger** :
```php
use Psr\Log\NullLogger;

protected function setUp(): void
{
    $userRepository = $this->createMock(UserRepository::class);
    $logger = new NullLogger();
    
    $this->userService = new UserService($userRepository, $logger);
}
```

**Alternative - Mock si vérification nécessaire** :
```php
$logger = $this->createMock(LoggerInterface::class);
$logger->expects($this->once())
    ->method('info')
    ->with('User created', ['user_id' => 123]);
```

## BACK-MOC-10 — Pattern avancé : callback pour validation complexe

```php
$repository = $this->createMock(UserRepository::class);
$repository->expects($this->once())
    ->method('save')
    ->with($this->callback(function ($user) {
        return $user instanceof User 
            && $user->getEmail() === 'test@example.com'
            && $user->isActive() === true;
    }));
```

## BACK-MOC-11 — Pattern avancé : retours consécutifs

```php
$repository = $this->createMock(UserRepository::class);
$repository->method('findById')
    ->willReturnOnConsecutiveCalls(
        null,           // First call returns null
        $existingUser   // Second call returns a user
    );
```

## BACK-MOC-12 — Pattern avancé : exceptions mockées

```php
$repository = $this->createMock(UserRepository::class);
$repository->method('save')
    ->willThrowException(new \Exception('Database connection failed'));
```

## BACK-MOC-13 — Pattern avancé : arguments complexes

```php
$repository = $this->createMock(UserRepository::class);
$repository->method('findBy')
    ->with(
        ['active' => true],           // Criteria
        ['createdAt' => 'DESC'],      // Sort  
        10,                           // Limit
        0                             // Offset
    )
    ->willReturn($users);
```

## BACK-MOC-14 — Exemple complet : test unitaire d'un service

```php
namespace App\Tests\Unit\Service;

use App\Entity\User;
use App\Repository\UserRepository;
use App\Service\UserService;
use App\Service\EmailService;
use PHPUnit\Framework\TestCase;
use Symfony\Component\Validator\ConstraintViolationList;
use Symfony\Component\Validator\Validator\ValidatorInterface;

class UserServiceTest extends TestCase
{
    private UserRepository $userRepository;
    private ValidatorInterface $validator;
    private EmailService $emailService;
    private UserService $userService;

    protected function setUp(): void
    {
        $this->userRepository = $this->createMock(UserRepository::class);
        $this->validator = $this->createMock(ValidatorInterface::class);
        $this->emailService = $this->createMock(EmailService::class);
        
        $this->userService = new UserService(
            $this->userRepository,
            $this->validator,
            $this->emailService
        );
    }

    public function testCreateUserWithValidData(): void
    {
        $email = 'test@example.com';
        $password = 'password123';
        
        $this->validator->method('validate')
            ->willReturn(new ConstraintViolationList());
            
        $this->userRepository->method('findByEmail')
            ->with($email)
            ->willReturn(null);
            
        $this->userRepository->expects($this->once())
            ->method('save')
            ->with($this->callback(function ($user) use ($email) {
                return $user instanceof User && $user->getEmail() === $email;
            }));
            
        $this->emailService->expects($this->once())
            ->method('sendWelcomeEmail')
            ->with($this->isInstanceOf(User::class));

        $user = $this->userService->createUser($email, $password);

        $this->assertEquals($email, $user->getEmail());
        $this->assertNotEmpty($user->getPassword());
    }

    public function testCreateUserWithExistingEmailThrowsException(): void
    {
        $email = 'existing@example.com';
        $existingUser = new User();
        $existingUser->setEmail($email);
        
        $this->userRepository->method('findByEmail')
            ->with($email)
            ->willReturn($existingUser);

        $this->expectException(\InvalidArgumentException::class);
        $this->expectExceptionMessage('User already exists');

        $this->userService->createUser($email, 'password123');
    }
}
```

## BACK-MOC-15 — Exemple complet : test avec mock partiel (Partial Mock)

```php
public function testServiceWithPartialMock(): void
{
    // Create a partial mock that keeps certain real methods
    $service = $this->getMockBuilder(UserService::class)
        ->onlyMethods(['sendEmail'])  // Only this method will be mocked
        ->setConstructorArgs([$this->userRepository])
        ->getMock();
        
    $service->expects($this->once())
        ->method('sendEmail')
        ->willReturn(true);

    // Other methods work normally
    $result = $service->processUser($user);
    
    $this->assertTrue($result);
}
```

## BACK-MOC-16 — Mocks réutilisés comme stubs

Quand un mock créé dans le setUp() est utilisé avec expectations dans certains tests et comme simple stub dans d'autres, ajoutez l'attribut `#[AllowMockObjectsWithoutExpectations]` sur les tests sans expectations :

```php
#[AllowMockObjectsWithoutExpectations]
public function testWithoutExpectations(): void
{
    // Le mock du setUp() est utilisé uniquement comme stub ici
    $this->mockService->method('getData')->willReturn($data);
    // Test logic...
}
```

## BACK-MOC-17 — Anti-pattern : over-mocking

```php
// MAUVAIS : Mocker des objets simples
$dateTime = $this->createMock(\DateTime::class);

// MIEUX : Utiliser l'objet réel
$dateTime = new \DateTime('2023-01-01');
```

## BACK-MOC-18 — Anti-pattern : mocks trop spécifiques

```php
// MAUVAIS : Mock trop couplé à l'implémentation
$repository->expects($this->exactly(3))
    ->method('save');

// MIEUX : Mock centré sur le comportement
$repository->expects($this->atLeastOnce())
    ->method('save');
```

## BACK-MOC-19 — Anti-pattern : mocks en tests d'intégration

```php
// MAUVAIS : Mocker Doctrine en test d'intégration
$entityManager = $this->createMock(EntityManagerInterface::class);

// MIEUX : Utiliser la vraie base de données de test
$entityManager = static::getContainer()->get('doctrine')->getManager();
```

## BACK-MOC-20 — Annotations de type pour propriétés mockées/stubées

Typer les propriétés de test avec des union types pour refléter qu'elles peuvent être des mocks ou des stubs :

```php
use PHPUnit\Framework\MockObject\MockObject;
use PHPUnit\Framework\MockObject\Stub;

class UserServiceTest extends TestCase
{
    private UserRepository|MockObject|Stub $userRepository;
    private EmailService|MockObject $emailService;
    private LoggerInterface|Stub $logger;
}
```

## BACK-MOC-21 — Outil : factory pour mocks répétitifs

```php
class MockFactory
{
    public static function createUserRepositoryMock(TestCase $testCase): UserRepository
    {
        $mock = $testCase->createMock(UserRepository::class);
        $mock->method('save')->willReturn(true);
        $mock->method('flush')->willReturn(null);
        
        return $mock;
    }
}
```

## BACK-MOC-22 — Outil : trait pour mocks communs

```php
trait MockHelperTrait
{
    protected function mockValidatorWithoutErrors(): ValidatorInterface
    {
        $validator = $this->createMock(ValidatorInterface::class);
        $validator->method('validate')
            ->willReturn(new ConstraintViolationList());
            
        return $validator;
    }
    
    protected function mockValidatorWithErrors(array $errors): ValidatorInterface
    {
        $violations = new ConstraintViolationList();
        foreach ($errors as $field => $message) {
            $violations->add(new ConstraintViolation($message, null, [], '', $field, ''));
        }
        
        $validator = $this->createMock(ValidatorInterface::class);
        $validator->method('validate')->willReturn($violations);
        
        return $validator;
    }
}
```
