# Débogage

## BACK-DBG-01 — Symfony Profiler

- **URL de débogage** : `/_profiler` en mode dev
- **Informations disponibles** : requêtes DB, performance, logs, events
- **Activation** : Automatique en environnement de développement

## BACK-DBG-02 — Logs

```bash
# Logs en temps réel
tail -f var/log/dev.log

# Logs spécifiques
grep "ERROR" var/log/dev.log
```

## BACK-DBG-03 — Xdebug (si configuré)

- **Breakpoints** dans l'IDE
- **Step debugging** 
- **Variable inspection**

## BACK-DBG-04 — Commandes Doctrine

```bash
# Vérifier le schéma
php bin/console doctrine:schema:validate

# Voir les requétes SQL
php bin/console doctrine:query:sql "SELECT * FROM users"

# Debug d'une entité
php bin/console doctrine:mapping:info App\\Entity\\User
```

## BACK-DBG-05 — Commandes Services

```bash
# Lister tous les services
php bin/console debug:container

# Debug d'un service spécifique
php bin/console debug:container App\\Service\\UserService

# Autowiring debug
php bin/console debug:autowiring User
```

## BACK-DBG-06 — Commandes Routes

```bash
# Lister toutes les routes
php bin/console debug:router

# Debug d'une route spécifique
php bin/console debug:router api_users_create
```

## BACK-DBG-07 — Dump et DD

```php
// Dans le code
dump($variable); // Affiche la variable
dd($variable);   // Display and stop execution

// Dans Twig
{{ dump(variable) }}
```

## BACK-DBG-08 — Assertions pour le développement

```php
assert($user instanceof User, 'Expected User entity');
assert(count($items) > 0, 'Items array should not be empty');
```

## BACK-DBG-09 — Logging personnalisé

```php
use Psr\Log\LoggerInterface;

class UserService
{
    public function __construct(
        private LoggerInterface $logger
    ) {}
    
    public function createUser(string $email): User
    {
        $this->logger->info('Creating user', ['email' => $email]);
        // ...
        $this->logger->debug('User created', ['user_id' => $user->getId()]);
        
        return $user;
    }
}
```

## BACK-DBG-10 — Doctrine Query Log

```yaml
# config/packages/dev/doctrine.yaml
doctrine:
    dbal:
        logging: true
        profiling_collect_backtrace: true
```

## BACK-DBG-11 — Memory usage

```php
echo memory_get_usage(true) . " bytes\n";
echo memory_get_peak_usage(true) . " peak bytes\n";
```

## BACK-DBG-12 — Symfony Stopwatch

```php
use Symfony\Component\Stopwatch\Stopwatch;

$stopwatch = new Stopwatch();
$stopwatch->start('expensive_operation');
// ... code to measure
$event = $stopwatch->stop('expensive_operation');

echo $event->getDuration() . " ms\n";
```

## BACK-DBG-13 — Débogage des erreurs de validation

```php
// Dans un controller ou service
use Symfony\Component\Validator\Validator\ValidatorInterface;

$violations = $this->validator->validate($dto);
if (count($violations) > 0) {
    dump($violations); // Voir les erreurs de validation
}
```

## BACK-DBG-14 — Débogage des erreurs de sérialisation

```php
// Serialization test
try {
    $json = $this->serializer->serialize($entity, 'json', ['groups' => ['default']]);
    dump($json);
} catch (\Exception $e) {
    dump($e->getMessage());
}
```

## BACK-DBG-15 — Problèmes d'injection de dépendance

```bash
# Vérifier les services privés/publics
php bin/console debug:container --show-private
```

## BACK-DBG-16 — Base de données de test

```bash
# Reset de la base de test
php bin/console doctrine:database:drop --force --env=test
php bin/console doctrine:database:create --env=test
php bin/console doctrine:migrations:migrate --no-interaction --env=test
```

## BACK-DBG-17 — Tests avec débogage

```bash
# Tests avec output détaillé
php bin/phpunit --debug --verbose
```

## BACK-DBG-18 — Adminer

- **URL** : http://localhost:9001
- **Accés direct** é la base PostgreSQL
- **Requétes SQL** en temps réel

## BACK-DBG-19 — Mailpit

- **URL** : http://localhost:8025
- **Capture** tous les emails sortants
- **Debug** des templates d'email

## BACK-DBG-20 — API Documentation (Swagger UI)

- **Swagger UI** : http://localhost:8081
- **Test direct** des endpoints
- **Validation** des réponses
