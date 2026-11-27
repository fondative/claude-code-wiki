# Créer un Repository

Les Repositories gèrent l'accès aux données et les requêtes personnalisées. Tous les repositories étendent `AbstractSearchableRepository` qui fournit automatiquement le filtrage, tri et pagination via la méthode `findWithCriteria()`.

## BACK-REP-01 — Méthode findWithCriteria()

`AbstractSearchableRepository` fournit la méthode principale pour recherche, filtrage et pagination :

```php
public function findWithCriteria(
    array $filter = [],
    array $orderBy = [],
    ?int $limit = null,
    ?int $offset = null
): Paginator
```

Cette méthode utilise les configurations `getFilterMapping()` et `getOrderMapping()` définies dans chaque repository pour appliquer automatiquement les filtres et tri.

## BACK-REP-02 — Structure de base

```php
<?php

namespace App\Repository;

use App\Entity\User;
use Doctrine\Persistence\ManagerRegistry;

/**
 * @extends AbstractSearchableRepository<User>
 */
class UserRepository extends AbstractSearchableRepository
{
    public function __construct(ManagerRegistry $registry)
    {
        parent::__construct($registry, User::class);
    }

    protected function getFilterMapping(): array
    {
        return [
            'email' => ['field' => 'email', 'operator' => '='],
            'firstName' => ['field' => 'firstName', 'operator' => 'LIKE', 'transform' => 'wrap_percent'],
            'lastName' => ['field' => 'lastName', 'operator' => 'LIKE', 'transform' => 'wrap_percent'],
            'isActive' => ['field' => 'isActive', 'operator' => '=', 'transform' => 'boolean'],
        ];
    }

    protected function getOrderMapping(): array
    {
        return [
            'email' => 'email',
            'firstName' => 'firstName',
            'lastName' => 'lastName',
            'createdAt' => 'createdAt',
        ];
    }
}
```

## BACK-REP-03 — Filtres de base dans getFilterMapping()

```php
protected function getFilterMapping(): array
{
    return [
        // Exact match
        'status' => ['field' => 'status', 'operator' => '='],
        
        // Partial search with LIKE
        'name' => ['field' => 'name', 'operator' => 'LIKE', 'transform' => 'wrap_percent'],
        
        // Numeric comparisons
        'price' => ['field' => 'price', 'operator' => '>=', 'transform' => 'float'],
        'maxPrice' => ['field' => 'price', 'operator' => '<=', 'transform' => 'float'],
        
        // Boolean filters
        'isActive' => ['field' => 'isActive', 'operator' => '=', 'transform' => 'boolean'],
        
        // Date filters
        'createdAfter' => ['field' => 'createdAt', 'operator' => '>=', 'transform' => 'datetime'],
        'createdBefore' => ['field' => 'createdAt', 'operator' => '<=', 'transform' => 'datetime'],
    ];
}
```

**Syntaxe** : `'fieldName' => ['field' => 'entityField', 'operator' => 'OPERATOR', 'transform' => 'TRANSFORM']`

- **fieldName** : Clé utilisée dans l'URL (`filter[fieldName]=value`)
- **field** : Nom de la propriété dans l'entité
- **operator** : Opérateur SQL à utiliser
- **transform** : Transformation à appliquer à la valeur (optionnel)

### Opérateurs disponibles

| Opérateur | Description | Exemple |
|-----------|-------------|---------|
| `=` | Correspondance exacte | `status = 'active'` |
| `LIKE` | Recherche partielle | `name LIKE '%search%'` |
| `>=` | Supérieur ou égal | `price >= 100` |
| `<=` | Inférieur ou égal | `price <= 500` |
| `>` | Supérieur à | `createdAt > '2024-01-01'` |
| `<` | Inférieur à | `updatedAt < '2024-12-31'` |
| `IN` | Valeurs multiples | `status IN ('active', 'pending')` |

### Transformations de valeurs

| Transform | Description | Exemple |
|-----------|-------------|---------|
| `wrap_percent` | Ajoute % pour LIKE | `'john'` → `'%john%'` |
| `datetime` | Convertit en DateTime | `'2024-01-01'` → `DateTime object` |
| `boolean` | Convertit en boolean | `'true'` → `true` |
| `integer` | Convertit en int | `'123'` → `123` |
| `float` | Convertit en float | `'99.99'` → `99.99` |
| `uuid` | Valide et convertit en Uuid | `'A1B2C3D4-...'` → `Uuid object` |

## BACK-REP-04 — Filtres avec relations

```php
protected function getFilterMapping(): array
{
    return [
        // Filter on ManyToOne relation
        'category.name' => [
            'field' => 'name', 
            'operator' => 'LIKE', 
            'transform' => 'wrap_percent',
            'join' => ['alias' => 'cat', 'field' => 'category']
        ],
        
        // Filter by relation ID
        'ownerId' => [
            'field' => 'id', 
            'operator' => '=', 
            'transform' => 'uuid',
            'join' => ['alias' => 'owner', 'field' => 'owner']
        ],
        
        // Filter by owner email
        'owner.email' => [
            'field' => 'email', 
            'operator' => '=',
            'join' => ['alias' => 'owner', 'field' => 'owner']
        ],
    ];
}
```

## BACK-REP-05 — Filtres avec opérateur IN

Pour filtrer avec valeurs multiples :

```php
protected function getFilterMapping(): array
{
    return [
        // Multiple statuses
        'statuses' => ['field' => 'status', 'operator' => 'IN'],
        
        // Multiple relation IDs
        'categoryIds' => [
            'field' => 'id', 
            'operator' => 'IN', 
            'transform' => 'uuid',
            'join' => ['alias' => 'cat', 'field' => 'category']
        ],
        
        // Multiple owner IDs
        'ownerIds' => [
            'field' => 'id', 
            'operator' => 'IN', 
            'transform' => 'uuid',
            'join' => ['alias' => 'owner', 'field' => 'owner']
        ],
    ];
}
```

## BACK-REP-06 — Tri simple dans getOrderMapping()

```php
protected function getOrderMapping(): array
{
    return [
        'name' => 'name',
        'price' => 'price',
        'createdAt' => 'createdAt',
        'isActive' => 'isActive',
    ];
}
```

## BACK-REP-07 — Tri avec relations

```php
protected function getOrderMapping(): array
{
    return [
        'name' => 'name',
        'price' => 'price',
        'createdAt' => 'createdAt',
        
        // Sort by relation field
        'category.name' => [
            'field' => 'name',
            'join' => ['alias' => 'cat', 'field' => 'category']
        ],
        
        'owner.email' => [
            'field' => 'email',
            'join' => ['alias' => 'owner', 'field' => 'owner']
        ],
    ];
}
```

## BACK-REP-08 — Requêtes personnalisées

Ajoutez des méthodes spécifiques métier en complément de `findWithCriteria()` :

```php
<?php

namespace App\Repository;

use App\Entity\User;
use Doctrine\Persistence\ManagerRegistry;

class UserRepository extends AbstractSearchableRepository
{
    public function __construct(ManagerRegistry $registry)
    {
        parent::__construct($registry, User::class);
    }

    protected function getFilterMapping(): array
    {
        return [
            'email' => ['field' => 'email', 'operator' => '='],
            'firstName' => ['field' => 'firstName', 'operator' => 'LIKE', 'transform' => 'wrap_percent'],
            'lastName' => ['field' => 'lastName', 'operator' => 'LIKE', 'transform' => 'wrap_percent'],
            'isActive' => ['field' => 'isActive', 'operator' => '=', 'transform' => 'boolean'],
            'createdAfter' => ['field' => 'createdAt', 'operator' => '>=', 'transform' => 'datetime'],
            'createdBefore' => ['field' => 'createdAt', 'operator' => '<=', 'transform' => 'datetime'],
        ];
    }

    protected function getOrderMapping(): array
    {
        return [
            'email' => 'email',
            'firstName' => 'firstName',
            'lastName' => 'lastName',
            'createdAt' => 'createdAt',
            'isActive' => 'isActive',
        ];
    }

    public function findByEmail(string $email): ?User
    {
        return $this->findOneBy(['email' => $email]);
    }

    public function findByActivationToken(string $activationToken): ?User
    {
        return $this->findOneBy(['activationToken' => $activationToken]);
    }

    public function emailExists(string $email): bool
    {
        $qb = $this->createQueryBuilder('u')
            ->select('COUNT(u.id)')
            ->where('u.email = :email')
            ->setParameter('email', $email);

        return (int) $qb->getQuery()->getSingleScalarResult() > 0;
    }

    public function findActiveUsers(): array
    {
        return $this->findBy(['isActive' => true]);
    }

    public function findUsersWithExpiredActivationTokens(int $daysSinceCreation = 7): array
    {
        $expiredDate = new \DateTimeImmutable("-{$daysSinceCreation} days");

        $qb = $this->createQueryBuilder('u')
            ->where('u.isActive = :isActive')
            ->andWhere('u.activationToken IS NOT NULL')
            ->andWhere('u.createdAt < :expiredDate')
            ->setParameter('isActive', false)
            ->setParameter('expiredDate', $expiredDate);

        return $qb->getQuery()->getResult();
    }
}
```

## BACK-REP-09 — Exemple complet avec relations

```php
<?php

namespace App\Repository;

use App\Entity\Product;
use Doctrine\Persistence\ManagerRegistry;

/**
 * @extends AbstractSearchableRepository<Product>
 */
class ProductRepository extends AbstractSearchableRepository
{
    public function __construct(ManagerRegistry $registry)
    {
        parent::__construct($registry, Product::class);
    }

    protected function getFilterMapping(): array
    {
        return [
            // Filtres de base
            'name' => ['field' => 'name', 'operator' => 'LIKE', 'transform' => 'wrap_percent'],
            'status' => ['field' => 'status', 'operator' => '='],
            'statuses' => ['field' => 'status', 'operator' => 'IN'],
            'price' => ['field' => 'price', 'operator' => '>=', 'transform' => 'float'],
            'maxPrice' => ['field' => 'price', 'operator' => '<=', 'transform' => 'float'],
            'isActive' => ['field' => 'isActive', 'operator' => '=', 'transform' => 'boolean'],
            
            // Filters with relations
            'category.name' => [
                'field' => 'name', 
                'operator' => 'LIKE', 
                'transform' => 'wrap_percent',
                'join' => ['alias' => 'cat', 'field' => 'category']
            ],
            'owner.email' => [
                'field' => 'email', 
                'operator' => '=',
                'join' => ['alias' => 'owner', 'field' => 'owner']
            ],
            'ownerId' => [
                'field' => 'id', 
                'operator' => '=', 
                'transform' => 'uuid',
                'join' => ['alias' => 'owner', 'field' => 'owner']
            ],
            'ownerIds' => [
                'field' => 'id', 
                'operator' => 'IN', 
                'transform' => 'uuid',
                'join' => ['alias' => 'owner', 'field' => 'owner']
            ],
        ];
    }

    protected function getOrderMapping(): array
    {
        return [
            'name' => 'name',
            'price' => 'price',
            'createdAt' => 'createdAt',
            'category.name' => [
                'field' => 'name',
                'join' => ['alias' => 'cat', 'field' => 'category']
            ],
            'owner.email' => [
                'field' => 'email',
                'join' => ['alias' => 'owner', 'field' => 'owner']
            ],
        ];
    }

    public function findByOwner(string $ownerId): array
    {
        return $this->findBy(['owner' => $ownerId]);
    }

    public function findActiveProducts(): array
    {
        return $this->findBy(['isActive' => true]);
    }
}
```

## BACK-REP-10 — Repository avec interfaces spécialisées

Pour des repositories avec besoins spécifiques :

```php
<?php

namespace App\Repository;

use App\Entity\User;
use Doctrine\Persistence\ManagerRegistry;
use Symfony\Component\Security\Core\Exception\UnsupportedUserException;
use Symfony\Component\Security\Core\User\PasswordAuthenticatedUserInterface;
use Symfony\Component\Security\Core\User\PasswordUpgraderInterface;

/**
 * @extends AbstractSearchableRepository<User>
 * @implements PasswordUpgraderInterface<PasswordAuthenticatedUserInterface>
 */
class UserRepository extends AbstractSearchableRepository implements PasswordUpgraderInterface
{
    public function __construct(ManagerRegistry $registry)
    {
        parent::__construct($registry, User::class);
    }

    // getFilterMapping() et getOrderMapping()...

    public function upgradePassword(PasswordAuthenticatedUserInterface $user, string $newHashedPassword): void
    {
        if (!$user instanceof User) {
            throw new UnsupportedUserException(sprintf('Instances of "%s" are not supported.', $user::class));
        }

        $user->setPassword($newHashedPassword);
        $this->getEntityManager()->persist($user);
        $this->getEntityManager()->flush();
    }
}
```

## BACK-REP-11 — Nommage descriptif des filtres

```php
// CORRECT - Descriptive names
'createdAfter' => ['field' => 'createdAt', 'operator' => '>=', 'transform' => 'datetime'],
'createdBefore' => ['field' => 'createdAt', 'operator' => '<=', 'transform' => 'datetime'],
'maxPrice' => ['field' => 'price', 'operator' => '<=', 'transform' => 'float'],

// INCORRECT - Generic names
'date1' => ['field' => 'createdAt', 'operator' => '>=', 'transform' => 'datetime'],
'filter1' => ['field' => 'price', 'operator' => '<=', 'transform' => 'float'],
```

## BACK-REP-12 — Méthodes métier spécifiques

```php
// CORRECT - Domain-specific methods
public function findByEmail(string $email): ?User
public function emailExists(string $email): bool
public function findActiveUsers(): array

// CORRECT - Specific complex queries
public function findUsersWithExpiredActivationTokens(int $daysSinceCreation = 7): array
```
