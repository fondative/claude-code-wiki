# Exception Handling

Le système de gestion d'exceptions centralise le traitement des erreurs avec des types d'exceptions spécifiques, une conversion automatique en réponses JSON standardisées, et un logging approprié.

## BACK-EXC-01 — Architecture : composants principaux

| Composant | Rôle | Localisation |
|-----------|------|--------------|
| `ExceptionInterface` | Interface de base pour toutes les exceptions personnalisées | `src/Exception/ExceptionInterface.php` |
| `ExceptionSubscriber` | Gestionnaire centralisé et logger d'exceptions | `src/EventSubscriber/ExceptionSubscriber.php` |
| Exceptions personnalisées | Types d'exceptions spécifiques pour différents scénarios d'erreur | `src/Exception/*.php` |

## BACK-EXC-02 — Architecture : interface ExceptionInterface

```php
interface ExceptionInterface extends \Throwable
{
    public function getErrorType(): string;
    public function getErrorCode(): string;
    public function getHttpStatusCode(): int;
    public function getPrevious(): ?\Throwable;
    public function getDetails(): array;
    public function getSeverity(): string; // 'error'|'warning'|'notice'|'info'
}
```

## BACK-EXC-03 — Architecture : ErrorMessages — centralisation des messages

La classe `ErrorMessages` centralise tous les messages d'erreur de l'application :

```php
class ErrorMessages
{
    private const MESSAGES = [
        'user_not_found' => 'User not found',
        'invalid_credentials' => 'Invalid email or password',
        'email_already_exists' => 'Email address already registered',
        // ... autres codes d'erreur
    ];
    
    public static function getMessage(string $errorCode): string;
}
```

## BACK-EXC-04 — Fonctionnement du traitement des exceptions

L'`ExceptionSubscriber` traite automatiquement toutes les exceptions via ces étapes :

1. **Détection** : Écoute les événements `KernelEvents::EXCEPTION` et `ConsoleEvents::ERROR`
2. **Encapsulation interne** : Encapsule les exceptions non-personnalisées dans `InternalException` (sauf exceptions de sécurité/HTTP)
3. **Résolution des messages** : Récupère les messages d'erreur depuis la classe `ErrorMessages` basée sur le code d'erreur
4. **Formatage des réponses** : Convertit les exceptions personnalisées en réponses JSON standardisées avec détails optionnels
5. **Logging** : Enregistre les exceptions avec les niveaux de gravité et contextes appropriés

## BACK-EXC-05 — Flux de traitement des exceptions

```php
// 1. Service throws an exception with optional details
throw new NotFoundException('user_not_found', ['user_id' => 123456]);

// 2. ExceptionSubscriber capture, récupère le message depuis ErrorMessages et formate
{
    "type": "not_found_error",
    "code": "user_not_found", 
    "message": "User not found",
    "details": {
        "user_id": 123456
    }
}

// 3. HTTP response with appropriate status code (404)
```

## BACK-EXC-06 — Type d'exception : AuthenticationException

**Statut HTTP** : 401 Unauthorized  
**Type d'erreur** : `authentication_error`  
**Gravité** : LogLevel::DEBUG

**Utilisation** : Échecs d'authentification, identifiants invalides, tokens expirés

```php
// Invalid login credentials
throw new AuthenticationException('invalid_credentials');

// JWT token expired with details
throw new AuthenticationException('token_expired', ['expired_at' => '2024-01-15T10:30:00Z']);
```

## BACK-EXC-07 — Type d'exception : BadRequestException

**Statut HTTP** : 400 Bad Request  
**Type d'erreur** : `request_error`  
**Gravité** : LogLevel::NOTICE

**Utilisation** : Données de requête invalides, requêtes malformées, erreurs de validation technique

```php
// Invalid request format
throw new BadRequestException('invalid_format');

// Technical validation error with details
throw new BadRequestException('invalid_json', ['content_type' => 'text/plain']);
```

## BACK-EXC-08 — Type d'exception : DomainException

**Statut HTTP** : 422 Unprocessable Entity  
**Type d'erreur** : `domain_error`  
**Gravité** : LogLevel::NOTICE

**Utilisation** : Violations de logique métier, règles domaine, contraintes fonctionnelles

```php
// Business rule violation with details
throw new DomainException('insufficient_balance', ['current_balance' => 50.00, 'required_amount' => 75.00]);

// Domain constraint with context
throw new DomainException('ad_limit_exceeded', ['current_ads' => 10, 'max_allowed' => 10]);

// State transition error
throw new DomainException('invalid_status_transition', ['current_status' => 'expired', 'target_status' => 'active']);
```

## BACK-EXC-09 — Type d'exception : ConflictException

**Statut HTTP** : 409 Conflict  
**Type d'erreur** : `domain_error`  
**Gravité** : LogLevel::NOTICE

**Utilisation** : Conflits avec l'état actuel du serveur, ressources dupliquées, violations d'unicité

```php
// Duplicate unique resource
throw new ConflictException('email_already_exists', ['email' => 'user@example.com']);

// Version conflict in concurrent update
throw new ConflictException('version_conflict', ['current_version' => 2, 'expected_version' => 1]);
```

## BACK-EXC-10 — Type d'exception : ForbiddenException

**Statut HTTP** : 403 Forbidden  
**Type d'erreur** : `forbidden`  
**Gravité** : LogLevel::ERROR

**Utilisation** : Échecs d'autorisation, permissions insuffisantes, accès refusé

```php
// User lacks required permissions with details
throw new ForbiddenException('insufficient_permissions', ['required_role' => 'admin', 'user_role' => 'user']);

// Resource access denied
throw new ForbiddenException('access_denied', ['resource_id' => 123, 'user_id' => 456]);
```

## BACK-EXC-11 — Type d'exception : NotFoundException

**Statut HTTP** : 404 Not Found  
**Type d'erreur** : `not_found_error`  
**Gravité** : LogLevel::NOTICE

**Utilisation** : Ressource non trouvée, entité n'existe pas

```php
// Entity not found with details
throw new NotFoundException('user_not_found', ['user_id' => 123456]);

// Related entity missing
throw new NotFoundException('category_not_found', ['category_id' => 789]);
```

## BACK-EXC-12 — Type d'exception : ValidationException

**Statut HTTP** : 422 Unprocessable Entity  
**Type d'erreur** : `validation_error`  
**Gravité** : LogLevel::NOTICE

**Utilisation** : Échecs de validation (lancée automatiquement par la validation DTO)

```php
// Created automatically from DTO validation failures via DtoResolver
// Manual creation for custom validations
$violations = new ConstraintViolationList([/* violations */]);
throw new ValidationException($violations, 'custom_validation');
```

**La réponse inclut automatiquement les violations dans les détails** :
```json
{
    "type": "validation_error",
    "code": "invalid_request_data",
    "message": "Request data is invalid",
    "details": {
        "violations" : [
            {
                "parameter": "email",
                "message": "Please provide a valid email address"
            }
        ]
    }
}
```

## BACK-EXC-13 — Type d'exception : InternalException

**Statut HTTP** : 500 Internal Server Error  
**Type d'erreur** : `internal_error`  
**Gravité** : LogLevel::ERROR

**Utilisation** : Encapsule automatiquement les exceptions inattendues, erreurs système

```php
// Created automatically by ExceptionSubscriber for non-custom exceptions
// Manual creation for unexpected system errors
throw new InternalException('internal_error', [], $previousException);

// Database error with context
throw new InternalException('database_error', ['table' => 'users', 'operation' => 'insert']);
```

## BACK-EXC-14 — Format de réponse des exceptions

Toutes les exceptions personnalisées retournent cette structure JSON standardisée :

**Réponse standard** :
```json
{
    "type": "error_type",
    "code": "error_code", 
    "message": "Message récupéré automatiquement depuis ErrorMessages"
}
```

**Réponse avec détails optionnels** :
```json
{
    "type": "not_found_error",
    "code": "user_not_found",
    "message": "User not found",
    "details": {
        "user_id": 123456
    }
}
```

**ValidationException inclut automatiquement les violations** :
```json
{
    "type": "validation_error",
    "code": "invalid_request_data",
    "message": "Request data is invalid",
    "details": {
        "violations" : [
            {
                "parameter": "field_name",
                "message": "Validation error message"
            }
        ]
    }
}
```

## BACK-EXC-15 — ExceptionSubscriber : événements gérés

```php
public static function getSubscribedEvents(): array
{
    return [
        KernelEvents::EXCEPTION => [
            ['handleInternalException', -10],  // Wraps non-custom exceptions
            ['handleException', 0],            // Format JSON response
            ['logException', 10],              // Log the exception
        ],
        ConsoleEvents::ERROR => [
            ['logException', 10]               // Log for console commands
        ]
    ];
}
```

## BACK-EXC-16 — ExceptionSubscriber : gestion des exceptions internes

```php
public function handleInternalException(ExceptionEvent $event): void
{
    $exception = $event->getThrowable();

    // Do not encapsulate security or HTTP exceptions
    if ($exception instanceof SecurityExceptionInterface || 
        $exception instanceof HttpExceptionInterface) {
        return;
    }

    // Wrap non-custom exceptions in InternalException
    if (!is_subclass_of($exception, ExceptionInterface::class)) {
        throw new InternalException($exception);
    }
}
```

## BACK-EXC-17 — Utilisation dans les services : sélection d'exception appropriée

Choisissez le type d'exception le plus spécifique pour votre cas d'usage :

```php
// CORRECT - Specific exception for error type with details
throw new NotFoundException('user_not_found', ['user_id' => 123456]);

// CORRECT - Domain rule violation with context
throw new DomainException('insufficient_balance', ['current_balance' => 50.00, 'required_amount' => 75.00]);

// INCORRECT - Generic exception
throw new \Exception('User not found');
```

## BACK-EXC-18 — Utilisation dans les services : usage dans la couche service

Gérez les exceptions dans la couche service, pas dans les controllers :

```php
// CORRECT - Service handles business logic and exceptions with details
class UserService
{
    public function findUser(string $id): User
    {
        $user = $this->userRepository->find($id);
        if (!$user) {
            throw new NotFoundException('user_not_found', ['user_id' => $id]);
        }
        return $user;
    }
    
    public function activateUser(string $id): User
    {
        $user = $this->findUser($id);
        
        if ($user->isExpired()) {
            throw new DomainException('cannot_activate_expired_user', [
                'user_id' => $id,
                'expired_at' => $user->getExpiredAt()->format('Y-m-d H:i:s')
            ]);
        }
        
        $user->setActive(true);
        $this->userRepository->save($user);
        
        return $user;
    }
}

// CORRECT - Controller delegates to service
class UserController extends AbstractController
{
    #[Route('/api/users/{id}', methods: ['GET'])]
    public function show(string $id): JsonResponse
    {
        $user = $this->userService->findUser($id); // Exception thrown here
        return $this->controllerHelper->okResponse($user);
    }
    
    #[Route('/api/users/{id}/activate', methods: ['POST'])]
    public function activate(string $id): JsonResponse
    {
        $user = $this->userService->activateUser($id); // Exception thrown here
        return $this->controllerHelper->okResponse($user);
    }
}
```

## BACK-EXC-19 — Bonne pratique : codes d'erreur

Utilisez des codes d'erreur descriptifs et cohérents :

```php
// CORRECT - Descriptive and consistent with details
throw new BadRequestException('invalid_email_format', ['provided_email' => 'invalid@email']);
throw new ConflictException('email_already_exists', ['email' => 'user@example.com']);

// INCORRECT - Generic or inconsistent codes
throw new BadRequestException('error1');
```

## BACK-EXC-20 — Bonne pratique : messages d'erreur

Les messages sont automatiquement récupérés depuis `ErrorMessages`. Concentrez-vous sur des détails contextuels utiles :

```php
// CORRECT - Clear code with helpful details
throw new AuthenticationException('invalid_credentials', ['attempted_email' => $email]);

// CORRECT - Descriptive error code (message automatically resolved)
throw new NotFoundException('user_not_found', ['user_id' => $id]);

// INCORRECT - Generic code without context
throw new AuthenticationException('auth_fail');
```

## BACK-EXC-21 — Bonne pratique : éviter Try-Catch

Laissez l'`ExceptionSubscriber` gérer automatiquement les exceptions :

```php
// CORRECT - Let ExceptionSubscriber handle
#[Route('/api/users', methods: ['POST'])]
public function create(CreateUserDto $dto): JsonResponse
{
    // La validation se fait automatiquement via DTO
    // Business logic throws necessary exceptions
    $user = $this->userService->createUser($dto);
    return $this->controllerHelper->createdResponse($user);
}

// INCORRECT - Try-catch inutile
#[Route('/api/users', methods: ['POST'])]
public function create(CreateUserDto $dto): JsonResponse
{
    try {
        $user = $this->userService->createUser($dto);
        return $this->controllerHelper->createdResponse($user);
    } catch (ValidationException $e) {
        // ExceptionSubscriber already handles this
        return new JsonResponse(['error' => $e->getMessage()], 422);
    }
}
```

## BACK-EXC-22 — Bonne pratique : validation DTO automatique

Le DtoResolver lance automatiquement ValidationException :

```php
// CORRECT - Automatic validation
#[Route('/api/users', methods: ['POST'])]
public function create(CreateUserDto $dto): JsonResponse
{
    // DTO is already validated, otherwise automatic ValidationException
    $user = $this->userService->createUser($dto);
    return $this->controllerHelper->createdResponse($user);
}

// INCORRECT - Unnecessary manual validation
#[Route('/api/users', methods: ['POST'])]
public function create(CreateUserDto $dto, ValidatorInterface $validator): JsonResponse
{
    $violations = $validator->validate($dto);
    if (count($violations) > 0) {
        // DtoResolver already does this automatically
        throw new ValidationException($violations);
    }
}
```

## BACK-EXC-23 — Comportement de logging : niveaux par type d'exception

L'`ExceptionSubscriber` enregistre automatiquement toutes les exceptions avec la gravité appropriée selon la méthode `getSeverity()` :

- **AuthenticationException** : LogLevel::DEBUG (pas enregistré en production)
- **BadRequestException** : LogLevel::NOTICE  
- **ConflictException** : LogLevel::NOTICE
- **DomainException** : LogLevel::NOTICE
- **ForbiddenException** : LogLevel::ERROR
- **InternalException** : LogLevel::ERROR (par défaut)
- **NotFoundException** : LogLevel::NOTICE
- **ValidationException** : LogLevel::NOTICE

## BACK-EXC-24 — Comportement de logging : contexte de logging

```php
$context = [
    'type' => $exception->getErrorType(),
    'code' => $exception->getErrorCode(),
    'httpStatusCode' => $exception->getHttpStatusCode(),
    'stackTrace' => $exception->getTraceAsString()
];

// For HTTP client exceptions
if ($previous && is_subclass_of($previous, HttpClientExceptionInterface::class)) {
    $context += [
        'httpResponse' => $previous->getResponse()->getContent(false)
    ];
}
```
