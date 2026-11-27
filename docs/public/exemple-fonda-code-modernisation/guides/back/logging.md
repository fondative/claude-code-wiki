# Logging des Actions Métier

Ce guide établit les conventions pour logger les actions métier avec des messages statiques, des détails contextuels et les niveaux de gravité appropriés.

## BACK-LOG-01 — Messages statiques pour la recherche

Les messages de log doivent être statiques pour permettre le filtrage et la recherche efficace :

```php
// CORRECT - Message statique
$this->logger->info('User authentication attempt', ['user_id' => $userId, 'email' => $email]);

// INCORRECT - Message dynamique
$this->logger->info("User $email authentication attempt with ID $userId");
```

## BACK-LOG-02 — Détails dans le contexte

Les informations variables vont dans le contexte, pas dans le message :

```php
// CORRECT - Détails en contexte
$this->logger->error('User not found', ['user_id' => $userId, 'requested_by' => $currentUser->getId()]);

// INCORRECT - Détails dans le message
$this->logger->error("User not found: $userId");
```

## BACK-LOG-03 — Niveau de gravité approprié

Utilisez les niveaux PSR-3 selon la criticité :

- **EMERGENCY** : Système inutilisable
- **CRITICAL** : Erreurs critiques nécessitant une action immédiate
- **ERROR** : Erreurs d'exécution qui ne nécessitent pas d'action immédiate
- **WARNING** : Comportements exceptionnels mais pas des erreurs
- **NOTICE** : Événements normaux mais significatifs
- **INFO** : Messages informatifs généraux
- **DEBUG** : Informations de débogage détaillées

## BACK-LOG-04 — Injection du logger

```php
use Psr\Log\LoggerInterface;

class UserService
{
    public function __construct(
        private LoggerInterface $logger,
        private UserRepository $userRepository
    ) {}
}
```

## BACK-LOG-05 — Logging par type d'action métier : actions de création

```php
public function createUser(CreateUserDto $dto): User
{
    $this->logger->info('User creation started', [
        'email' => $dto->email,
        'created_by' => $this->security->getUser()?->getId()
    ]);
    
    try {
        $user = new User($dto->email, $dto->password);
        $this->userRepository->save($user);
        
        $this->logger->info('User creation completed', [
            'user_id' => $user->getId(),
            'email' => $user->getEmail()
        ]);
        
        return $user;
    } catch (\Exception $e) {
        $this->logger->error('User creation failed', [
            'email' => $dto->email,
            'error' => $e->getMessage(),
            'error_class' => get_class($e)
        ]);
        throw $e;
    }
}
```

## BACK-LOG-06 — Logging par type d'action métier : actions de recherche/lecture

```php
public function findUser(string $userId): User
{
    $this->logger->debug('User search initiated', ['user_id' => $userId]);
    
    $user = $this->userRepository->find($userId);
    
    if (!$user) {
        $this->logger->notice('User not found', [
            'user_id' => $userId,
            'searched_by' => $this->security->getUser()?->getId()
        ]);
        throw new NotFoundException('user_not_found', 'User not found');
    }
    
    $this->logger->debug('User found successfully', [
        'user_id' => $user->getId(),
        'email' => $user->getEmail()
    ]);
    
    return $user;
}
```

## BACK-LOG-07 — Logging par type d'action métier : actions de modification

```php
public function updateUser(string $userId, UpdateUserDto $dto): User
{
    $this->logger->info('User update started', [
        'user_id' => $userId,
        'updated_fields' => array_keys(get_object_vars($dto)),
        'updated_by' => $this->security->getUser()?->getId()
    ]);
    
    $user = $this->findUser($userId);
    $originalEmail = $user->getEmail();
    
    $user->update($dto);
    $this->userRepository->save($user);
    
    $this->logger->info('User update completed', [
        'user_id' => $user->getId(),
        'original_email' => $originalEmail,
        'new_email' => $user->getEmail(),
        'changed_fields' => array_keys(get_object_vars($dto))
    ]);
    
    return $user;
}
```

## BACK-LOG-08 — Logging par type d'action métier : actions de suppression

```php
public function deleteUser(string $userId): void
{
    $this->logger->info('User deletion started', [
        'user_id' => $userId,
        'deleted_by' => $this->security->getUser()?->getId()
    ]);
    
    $user = $this->findUser($userId);
    
    // Vérifications métier
    if ($user->hasActiveAds()) {
        $this->logger->warning('User deletion blocked due to active ads', [
            'user_id' => $userId,
            'active_ads_count' => $user->getActiveAdsCount()
        ]);
        throw new DomainException('user_has_active_ads', 'Cannot delete user with active ads');
    }
    
    $this->userRepository->remove($user);
    
    $this->logger->info('User deletion completed', [
        'user_id' => $userId,
        'email' => $user->getEmail()
    ]);
}
```

## BACK-LOG-09 — Logging par type d'action métier : actions d'authentification

```php
public function authenticateUser(string $email, string $password): User
{
    $this->logger->info('User authentication attempt', [
        'email' => $email,
        'ip_address' => $this->request->getClientIp(),
        'user_agent' => $this->request->headers->get('User-Agent')
    ]);
    
    $user = $this->userRepository->findByEmail($email);
    
    if (!$user) {
        $this->logger->warning('Authentication failed - user not found', [
            'email' => $email,
            'ip_address' => $this->request->getClientIp()
        ]);
        throw new AuthenticationException('invalid_credentials', 'Invalid email or password');
    }
    
    if (!$this->passwordHasher->verify($user->getPassword(), $password)) {
        $this->logger->warning('Authentication failed - invalid password', [
            'user_id' => $user->getId(),
            'email' => $email,
            'ip_address' => $this->request->getClientIp()
        ]);
        throw new AuthenticationException('invalid_credentials', 'Invalid email or password');
    }
    
    $this->logger->info('User authentication successful', [
        'user_id' => $user->getId(),
        'email' => $user->getEmail(),
        'ip_address' => $this->request->getClientIp()
    ]);
    
    return $user;
}
```

## BACK-LOG-10 — Logging par type d'action métier : actions de validation métier

```php
public function validateBusinessRule(string $userId, array $data): bool
{
    $this->logger->info('Business rule validation started', [
        'rule_type' => 'ad_publication_limit',
        'user_id' => $userId,
        'data' => $data
    ]);
    
    $user = $this->findUser($userId);
    $activeAdsCount = $user->getActiveAdsCount();
    
    if ($activeAdsCount >= self::MAX_ACTIVE_ADS) {
        $this->logger->notice('Business rule validation failed', [
            'rule_type' => 'ad_publication_limit',
            'user_id' => $userId,
            'current_count' => $activeAdsCount,
            'max_allowed' => self::MAX_ACTIVE_ADS,
            'reason' => 'limit_exceeded'
        ]);
        
        throw new DomainException('ad_limit_exceeded', 'User cannot publish more than 10 active ads');
    }
    
    $this->logger->info('Business rule validation passed', [
        'rule_type' => 'ad_publication_limit',
        'user_id' => $userId,
        'current_count' => $activeAdsCount,
        'max_allowed' => self::MAX_ACTIVE_ADS
    ]);
    
    return true;
}
```

## BACK-LOG-11 — Pattern de gravité : DEBUG — traçabilité détaillée

```php
$this->logger->debug('Database query executed', [
    'query' => $query,
    'parameters' => $parameters,
    'execution_time_ms' => $executionTime
]);
```

## BACK-LOG-12 — Pattern de gravité : INFO — actions métier importantes

```php
$this->logger->info('Payment processed successfully', [
    'payment_id' => $payment->getId(),
    'amount' => $payment->getAmount(),
    'user_id' => $payment->getUserId(),
    'method' => $payment->getMethod()
]);
```

## BACK-LOG-13 — Pattern de gravité : NOTICE — événements inhabituels mais normaux

```php
$this->logger->notice('User account locked after failed attempts', [
    'user_id' => $userId,
    'failed_attempts' => $attempts,
    'lock_duration_minutes' => $lockDuration
]);
```

## BACK-LOG-14 — Pattern de gravité : WARNING — problèmes potentiels

```php
$this->logger->warning('High memory usage detected', [
    'memory_usage_mb' => memory_get_usage(true) / 1024 / 1024,
    'memory_limit' => ini_get('memory_limit'),
    'process_id' => getmypid()
]);
```

## BACK-LOG-15 — Pattern de gravité : ERROR — erreurs d'exécution

```php
$this->logger->error('External API call failed', [
    'api_endpoint' => $endpoint,
    'http_status' => $response->getStatusCode(),
    'error_response' => $response->getContent(false),
    'retry_count' => $retryCount
]);
```

## BACK-LOG-16 — Pattern de gravité : CRITICAL — erreurs critiques

```php
$this->logger->critical('Database connection lost', [
    'database_host' => $host,
    'database_name' => $dbName,
    'error_message' => $exception->getMessage(),
    'connection_attempts' => $attempts
]);
```

## BACK-LOG-17 — Pattern de gravité : EMERGENCY — système inutilisable

```php
$this->logger->emergency('Application unable to start', [
    'error_type' => 'configuration_error',
    'missing_config' => $missingConfig,
    'environment' => $_ENV['APP_ENV']
]);
```

## BACK-LOG-18 — Logging des erreurs métier : avec détails contextuels

```php
public function transferFunds(string $fromUserId, string $toUserId, float $amount): void
{
    $this->logger->info('Fund transfer initiated', [
        'from_user_id' => $fromUserId,
        'to_user_id' => $toUserId,
        'amount' => $amount,
        'currency' => 'EUR'
    ]);
    
    $fromUser = $this->findUser($fromUserId);
    $toUser = $this->findUser($toUserId);
    
    if ($fromUser->getBalance() < $amount) {
        $this->logger->notice('Fund transfer failed due to insufficient balance', [
            'from_user_id' => $fromUserId,
            'requested_amount' => $amount,
            'available_balance' => $fromUser->getBalance(),
            'deficit' => $amount - $fromUser->getBalance()
        ]);
        
        throw new DomainException('insufficient_balance', 'Account balance too low for this operation');
    }
    
    // Transfer logic...
    
    $this->logger->info('Fund transfer completed successfully', [
        'from_user_id' => $fromUserId,
        'to_user_id' => $toUserId,
        'amount' => $amount,
        'from_new_balance' => $fromUser->getBalance(),
        'to_new_balance' => $toUser->getBalance()
    ]);
}
```

## BACK-LOG-19 — Bonne pratique : cohérence des messages

Établissez des conventions de nommage :

```php
// Actions CRUD
'User creation started' / 'User creation completed' / 'User creation failed'
'User update started' / 'User update completed' / 'User update failed'
'User deletion started' / 'User deletion completed' / 'User deletion failed'

// Validations
'Business rule validation started' / 'Business rule validation passed' / 'Business rule validation failed'

// Recherches
'User search initiated' / 'User found successfully' / 'User not found'
```

## BACK-LOG-20 — Bonne pratique : contexte pertinent

Incluez toujours les identifiants nécessaires :

```php
// CORRECT - Contexte complet
$this->logger->info('Ad published successfully', [
    'ad_id' => $ad->getId(),
    'user_id' => $ad->getUserId(),
    'category_id' => $ad->getCategoryId(),
    'title' => $ad->getTitle(),
    'price' => $ad->getPrice()
]);
```

## BACK-LOG-21 — Bonne pratique : éviter les informations sensibles

Ne loggez jamais de données sensibles :

```php
// CORRECT - Pas de données sensibles
$this->logger->info('Password changed successfully', [
    'user_id' => $userId,
    'changed_by' => $this->security->getUser()?->getId()
]);

// INCORRECT - Données sensibles
$this->logger->info('Password changed', [
    'user_id' => $userId,
    'old_password' => $oldPassword, // Sensible
    'new_password' => $newPassword  // Sensible
]);
```

## BACK-LOG-22 — Bonne pratique : performance et debugging

Utilisez DEBUG pour les informations de performance :

```php
$startTime = microtime(true);

// ... opération ...

$executionTime = (microtime(true) - $startTime) * 1000;

$this->logger->debug('Complex operation completed', [
    'operation_type' => 'user_data_aggregation',
    'user_id' => $userId,
    'execution_time_ms' => round($executionTime, 2),
    'memory_usage_mb' => round(memory_get_usage(true) / 1024 / 1024, 2)
]);
```

## BACK-LOG-23 — Configuration des niveaux de log

En développement, affichez tous les niveaux :
```yaml
# config/packages/dev/monolog.yaml
monolog:
    handlers:
        main:
            type: stream
            path: "%kernel.logs_dir%/%kernel.environment%.log"
            level: debug
```

En production, limitez aux niveaux pertinents :
```yaml
# config/packages/prod/monolog.yaml
monolog:
    handlers:
        main:
            type: stream
            path: "%kernel.logs_dir%/%kernel.environment%.log"
            level: info
```

## BACK-LOG-24 — Recherche et filtrage des logs

Avec des messages statiques, vous pouvez facilement filtrer :

```bash
# Rechercher toutes les créations d'utilisateurs
grep "User creation" var/log/prod.log

# Rechercher les échecs d'authentification
grep "Authentication failed" var/log/prod.log

# Rechercher les erreurs d'un utilisateur spécifique
grep '"user_id":"123"' var/log/prod.log

# Rechercher par niveau de gravité
grep '"level":"ERROR"' var/log/prod.log
```
