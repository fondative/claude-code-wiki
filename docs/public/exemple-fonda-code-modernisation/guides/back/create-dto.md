# Créer un DTO

Les Data Transfer Objects (DTOs) sont utilisés pour toutes les méthodes HTTP (GET, POST, PUT, PATCH, DELETE) et l'upload de fichiers. Le DtoResolver se charge automatiquement de la désérialisation et validation. Les réponses utilisent le ControllerHelper pour la sérialisation.

## BACK-DTO-01 — QueryDto - Paramètres de query string

Pour les requêtes GET avec paramètres dans l'URL.

```php
<?php

namespace App\Dto\User;

use App\Dto\QueryDto;
use Symfony\Component\Validator\Constraints as Assert;

class GetUserDto implements QueryDto
{
    #[Assert\Uuid(message: 'Invalid user ID')]
    public ?string $id = null;

    #[Assert\Choice(choices: ['active', 'inactive', 'all'])]
    public ?string $status = null;

    #[Assert\Range(min: 1, max: 100)]
    public ?int $limit = 20;

    #[Assert\Range(min: 0)]
    public ?int $offset = 0;
}
```

## BACK-DTO-02 — SearchDto - Recherche et pagination

Utilise directement la classe SearchDto de base qui contient déjà toute la logique de recherche, filtrage et pagination.

```php
// Utilisation directe dans le controller
#[Route('/api/users', methods: ['GET'])]
public function search(SearchDto $dto): JsonResponse
{
    // SearchDto contient automatiquement :
    // - $dto->getFilter() : filtres parsés depuis filter[key]=value
    // - $dto->getOrderBy() : tri parsé depuis orderBy[field]=direction  
    // - $dto->getPage() / getLimit() : pagination parsée
    // - $dto->getOffset() : calculé automatiquement
    
    $paginator = $this->userService->searchUsers($dto);
    
    return $this->controllerHelper->okCollectionResponse($paginator);
}
```

**Note** : Les clés utilisées dans `filter[key]` et `orderBy[key]` correspondent aux `fieldName` définis dans `getFilterMapping()` et `getOrderMapping()` du Repository.

## BACK-DTO-03 — BodyContentDto - Données JSON du body

Pour les requêtes POST, PUT, PATCH avec du contenu JSON.

```php
<?php

namespace App\Dto\User;

use App\Dto\BodyContentDto;
use Symfony\Component\Validator\Constraints as Assert;

class CreateUserDto implements BodyContentDto
{
    #[Assert\NotBlank(message: 'Email is required')]
    #[Assert\Email(message: 'Email must be valid')]
    public ?string $email = null;

    #[Assert\NotBlank(message: 'Password is required')]
    #[Assert\Length(min: 8, minMessage: 'Password must be at least 8 characters')]
    public ?string $password = null;

    public ?string $firstName = null;

    public ?string $lastName = null;
}
```

## BACK-DTO-04 — BodyContentArrayDto - Tableaux d'objets JSON

Pour traiter des tableaux d'objets JSON.

```php
<?php

namespace App\Dto\User;

use App\Dto\BodyContentArrayDto;

class CreateUsersDto implements BodyContentArrayDto
{
    /** @var array<int, CreateUserDto> */
    private array $list = [];

    public function getClassname(): string
    {
        return CreateUserDto::class;
    }

    /**
     * @return array<int, CreateUserDto>
     */
    public function getList(): array
    {
        return $this->list;
    }

    /**
     * @param array<int, CreateUserDto> $data
     */
    public function setList(array $data): void
    {
        $this->list = $data;
    }
}
```

## BACK-DTO-05 — MultipartDto - Upload de fichiers

Pour les requêtes avec upload de fichiers (multipart/form-data).

```php
<?php

namespace App\Dto\User;

use App\Dto\MultipartDto;
use Symfony\Component\HttpFoundation\File\UploadedFile;
use Symfony\Component\Validator\Constraints as Assert;

class UploadAvatarDto implements MultipartDto
{
    #[Assert\NotBlank]
    #[Assert\File(
        maxSize: '5M',
        mimeTypes: ['image/jpeg', 'image/png', 'image/gif'],
        mimeTypesMessage: 'Please upload a valid image (JPEG, PNG, GIF)'
    )]
    public ?UploadedFile $avatar = null;

    #[Assert\Length(max: 255)]
    public ?string $description = null;

    public ?bool $setAsDefault = false;
}
```

## BACK-DTO-06 — Propriétés nullables obligatoires

Toutes les propriétés doivent être nullables pour éviter les erreurs de variables non initialisées après la désérialisation.

```php
// CORRECT
public ?string $email = null;
public ?int $age = null;
public ?bool $isActive = null;
public ?array $tags = null;

// INCORRECT - Risk of uninitialized error
public string $email;
public int $age;
public bool $isActive;
```

## BACK-DTO-07 — Méthodes de transformation

Ajoutez des méthodes pour transformer ou valider les données complexes.

```php
class CreateEventDto implements BodyContentDto
{
    public ?string $startDate = null;
    public ?string $endDate = null;
    public ?string $visibility = 'public';

    public function getStartDate(): ?\DateTimeInterface
    {
        return $this->startDate ? new \DateTimeImmutable($this->startDate) : null;
    }

    public function getEndDate(): ?\DateTimeInterface
    {
        return $this->endDate ? new \DateTimeImmutable($this->endDate) : null;
    }

    public function isPublic(): bool
    {
        return $this->visibility === 'public';
    }
}
```

## BACK-DTO-08 — Validation conditionnelle avec Callback

```php
use Symfony\Component\Validator\Context\ExecutionContextInterface;

class CreateProductDto implements BodyContentDto
{
    public ?string $name = null;
    public ?float $price = null;
    public ?int $stock = null;
    public ?string $categoryId = null;

    #[Assert\Callback]
    public function validate(ExecutionContextInterface $context): void
    {
        if ($this->price !== null && $this->price > 1000 && $this->stock === null) {
            $context->buildViolation('Stock is required for expensive products.')
                ->atPath('stock')
                ->addViolation();
        }

        if ($this->name !== null && $this->categoryId === null) {
            $context->buildViolation('Category is required when name is provided.')
                ->atPath('categoryId')
                ->addViolation();
        }
    }
}
```

## BACK-DTO-09 — Validation de collections

```php
class CreateOrderDto implements BodyContentDto
{
    public ?string $customerId = null;

    /**
     * @var array<CreateOrderItemDto>|null
     */
    #[Assert\Valid]
    #[Assert\Count(min: 1, minMessage: 'Order must have at least one item')]
    public ?array $items = null;

    public ?string $notes = null;
}

class CreateOrderItemDto implements BodyContentDto
{
    #[Assert\NotBlank]
    #[Assert\Uuid]
    public ?string $productId = null;

    #[Assert\NotNull]
    #[Assert\Range(min: 1, max: 999)]
    public ?int $quantity = null;

    #[Assert\Range(min: 0)]
    public ?float $customPrice = null;
}
```

## BACK-DTO-10 — Utilisation dans les controllers

### Controller basique avec DTOs

```php
<?php

namespace App\Controller;

use App\Dto\User\CreateUserDto;
use App\Dto\User\UploadAvatarDto;
use App\Dto\SearchDto;
use App\Helper\ControllerHelper;
use App\Service\UserService;
use Symfony\Bundle\FrameworkBundle\Controller\AbstractController;
use Symfony\Component\HttpFoundation\JsonResponse;
use Symfony\Component\Routing\Annotation\Route;

class UserController extends AbstractController
{
    public function __construct(
        private ControllerHelper $controllerHelper,
        private UserService $userService
    ) {}

    #[Route('/api/users', methods: ['POST'])]
    public function create(CreateUserDto $dto): JsonResponse
    {
        $user = $this->userService->createUser($dto);
        
        return $this->controllerHelper->createdResponse($user);
    }

    #[Route('/api/users', methods: ['GET'])]
    public function search(SearchDto $dto): JsonResponse
    {
        $paginator = $this->userService->searchUsers($dto);
        
        return $this->controllerHelper->okCollectionResponse($paginator);
    }

    #[Route('/api/users/{id}/avatar', methods: ['POST'])]
    public function uploadAvatar(string $id, UploadAvatarDto $dto): JsonResponse
    {
        $user = $this->userService->uploadAvatar($id, $dto);
        
        return $this->controllerHelper->okResponse($user);
    }
}
```

## BACK-DTO-11 — DTO de création complète

```php
namespace App\Dto\User;

use App\Dto\BodyContentDto;
use Symfony\Component\Validator\Constraints as Assert;

class CreateUserDto implements BodyContentDto
{
    #[Assert\NotBlank]
    #[Assert\Email]
    public ?string $email = null;

    #[Assert\NotBlank]
    #[Assert\Length(min: 8)]
    public ?string $password = null;

    public ?string $firstName = null;
    public ?string $lastName = null;
    public ?string $phone = null;
    public ?bool $isActive = true;
}
```

## BACK-DTO-12 — DTO de mise à jour partielle

```php
namespace App\Dto\User;

use App\Dto\BodyContentDto;
use Symfony\Component\Validator\Constraints as Assert;

class UpdateUserDto implements BodyContentDto
{
    #[Assert\Email]
    public ?string $email = null;

    #[Assert\Length(min: 8)]
    public ?string $password = null;

    public ?string $firstName = null;
    public ?string $lastName = null;
    public ?string $phone = null;
    public ?bool $isActive = null;
}
```

## BACK-DTO-13 — DTO de requête GET avec ID

```php
namespace App\Dto\User;

use App\Dto\QueryDto;
use Symfony\Component\Validator\Constraints as Assert;

class GetUserDto implements QueryDto
{
    #[Assert\Uuid]
    public ?string $id = null;

    #[Assert\Choice(choices: ['basic', 'detailed', 'full'])]
    public ?string $view = 'basic';

    public ?bool $includeInactive = false;
}
```

## BACK-DTO-14 — Organisation des DTOs

Les DTOs doivent être organisés dans des sous-dossiers selon leur domaine fonctionnel :

```
src/
└── Dto/
    ├── BodyContentDto.php           # Interface de base
    ├── QueryDto.php                 # Interface de base
    ├── MultipartDto.php             # Interface de base
    ├── BodyContentArrayDto.php      # Interface de base
    ├── SearchDto.php                # Classe de base pour recherche
    ├── User/                        # DTOs relatifs aux utilisateurs
    │   ├── CreateUserDto.php
    │   ├── UpdateUserDto.php
    │   ├── GetUserDto.php
    │   ├── UploadAvatarDto.php
    │   └── CreateUsersDto.php
    ├── Auth/                        # DTOs d'authentification
    │   ├── LoginDto.php
    │   ├── RegisterUserDto.php
    │   ├── ForgotPasswordDto.php
    │   ├── ResetPasswordDto.php
    │   └── ChangePasswordDto.php
    ├── Product/                     # DTOs relatifs aux produits
    │   ├── CreateProductDto.php
    │   ├── UpdateProductDto.php
    │   └── CreateProductsDto.php
    └── Order/                       # DTOs relatifs aux commandes
        ├── CreateOrderDto.php
        ├── UpdateOrderDto.php
        └── CreateOrderItemDto.php
```

## BACK-DTO-15 — À faire dans les DTOs

- Toujours déclarer les propriétés comme nullables avec valeur par défaut `null`
- Utiliser les interfaces appropriées (BodyContentDto, QueryDto, etc.)
- Ajouter des contraintes de validation précises
- Créer des méthodes de transformation pour les types complexes
- Utiliser SearchDto directement
- Utiliser des méthodes helper pour transformer les données

## BACK-DTO-16 — À éviter dans les DTOs

- Propriétés non nullables sans valeur par défaut
- Validation manuelle dans les controllers
- Créer des DTOs de réponse (utiliser les entités avec ControllerHelper)
- Factory pattern pour les DTOs (désérialisation automatique)
- Logique métier complexe dans les DTOs
- Mélanger les types de DTOs (une interface par DTO)
