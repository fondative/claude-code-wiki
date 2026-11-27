# Standards de Code

## BACK-STD-01 — Conventions de nommage des classes

- **PascalCase** pour les classes : `UserService`, `OrderController`
- **Suffixes explicites** : `Controller`, `Service`, `Repository`, `Dto`, `Exception`

## BACK-STD-02 — Conventions de nommage des méthodes et propriétés

- **camelCase** : `getUserById()`, `$firstName`
- **Méthodes booléennes** : préfixe `is`, `has`, `can` → `isActive()`, `hasRole()`

## BACK-STD-03 — Conventions de nommage des constantes

- **UPPER_SNAKE_CASE** : `MAX_RETRY_COUNT`, `DEFAULT_TIMEOUT`

## BACK-STD-04 — Conventions de nommage des fichiers et dossiers

- **PascalCase** pour les fichiers de classes
- **kebab-case** pour la documentation : `code-standards.md`

## BACK-STD-05 — Standards PSR

- **PSR-1** : Conventions de codage de base
- **PSR-12** : Style de codage étendu
- **PSR-4** : Autoloading

## BACK-STD-06 — Indentation et espaces

- **4 espaces** pour l'indentation (pas de tabs)
- **Ligne vide** après les déclarations de namespace et use
- **Pas d'espaces** en fin de ligne

## BACK-STD-07 — Longueur de ligne

- **120 caractères maximum** par ligne
- **Retours à la ligne** pour les longues signatures de méthodes

## BACK-STD-08 — Accolades

```php
// Classes and methods
class UserService
{
    public function createUser(): User
    {
        // ...
    }
}

// Control structures
if ($condition) {
    // ...
} elseif ($otherCondition) {
    // ...
} else {
    // ...
}
```

## BACK-STD-09 — Imports et use statements

- **Triés alphabétiquement**
- **Groupés** : classes PHP, puis vendor, puis App
- **Une ligne par import**
- **Toujours utiliser les use statements** au lieu des noms de classes entièrement qualifiés

```php
use Doctrine\ORM\EntityManagerInterface;
use Symfony\Component\HttpFoundation\Response;
use App\Entity\User;
use App\Service\UserService;
```

## BACK-STD-10 — Documentation PHPDoc

- **PHPDoc obligatoire** pour toutes les méthodes publiques
- **Types de retour** explicites
- **Descriptions** claires et concises

## BACK-STD-11 — Commentaires

- **Commentaires inline en anglais** uniquement
- **Éviter les commentaires évidents** qui répètent le code
- **Expliquer le pourquoi**, pas le quoi

```php
/**
 * Creates a new user account
 *
 * @param string $email User email address
 * @param string $password Plain text password
 * @return User Created user entity
 * @throws InvalidArgumentException When email is invalid
 */
public function createUser(string $email, string $password): User
{
    // ...
}
```

## BACK-STD-12 — Linting & Formatting avec PHP_CodeSniffer

### PHP_CodeSniffer

Configuration dans `phpcs.xml.dist` :
```xml
<rule ref="PSR12"/>
<file>src/</file>
<file>tests/</file>
```

## BACK-STD-13 — Convention d'écriture des Entities

```php
#[ORM\Entity(repositoryClass: UserRepository::class)]
class User
{
    #[ORM\Column]
    private ?string $email = null;
    
    public function getEmail(): ?string
    {
        return $this->email;
    }
}
```

## BACK-STD-14 — Convention d'écriture des Controllers

```php
class UserController extends AbstractController
{
    #[Route('/api/users/{id}', methods: ['GET'])]
    public function show(User $user): Response
    {
        return $this->json($user);
    }
}
```

## BACK-STD-15 — Convention d'écriture des Services

```php
readonly class UserService
{
    public function __construct(
        private EntityManagerInterface $em,
        private UserRepository $userRepository
    ) {}
}
```

## BACK-STD-16 — Convention d'écriture des DTOs

```php
class CreateUserDto
{
    #[Assert\NotBlank]
    #[Assert\Email]
    public string $email;
    
    #[Assert\Length(min: 8)]
    public string $password;
}
```

## BACK-STD-17 — Checklist de Code Review

### Checklist
- [ ] Respect des conventions PSR-12
- [ ] Documentation PHPDoc complète
- [ ] Tests unitaires écrits
- [ ] Pas de code dupliqué
- [ ] Gestion d'erreurs appropriée
- [ ] Sécurité (validation, sanitisation)
- [ ] Performance (N+1 queries évitées)
