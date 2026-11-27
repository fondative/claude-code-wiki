# Créer un Controller

Les controllers API utilisent les DTOs pour la validation automatique et le ControllerHelper pour les réponses standardisées. Chaque controller suit une architecture REST avec délégation complète à la couche service.

## BACK-CTL-01 — Structure d'un controller de base

### Controller simple avec CRUD

```php
<?php

namespace App\Controller;

use App\Dto\CreateUserDto;
use App\Dto\SearchDto;
use App\Dto\UpdateUserDto;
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

    #[Route('/api/users', methods: ['GET'])]
    public function search(SearchDto $dto): JsonResponse
    {
        $paginator = $this->userService->searchUsers($dto);
        
        return $this->controllerHelper->okCollectionResponse($paginator);
    }

    #[Route('/api/users/{id}', methods: ['GET'])]
    public function show(string $id): JsonResponse
    {
        $user = $this->userService->getUserById($id);
        
        return $this->controllerHelper->okResponse($user);
    }

    #[Route('/api/users', methods: ['POST'])]
    public function create(CreateUserDto $dto): JsonResponse
    {
        $user = $this->userService->createUser($dto);
        
        return $this->controllerHelper->createdResponse($user);
    }

    #[Route('/api/users/{id}', methods: ['PUT', 'PATCH'])]
    public function update(string $id, UpdateUserDto $dto): JsonResponse
    {
        $user = $this->userService->updateUser($id, $dto);
        
        return $this->controllerHelper->okResponse($user);
    }

    #[Route('/api/users/{id}', methods: ['DELETE'])]
    public function delete(string $id): JsonResponse
    {
        $this->userService->deleteUser($id);
        
        return $this->controllerHelper->noContentResponse();
    }
}
```

## BACK-CTL-02 — ControllerHelper - Gestion des réponses

Le ControllerHelper standardise toutes les réponses API avec sérialisation automatique et support des paramètres expand.

### Méthodes disponibles

#### okResponse - Réponse simple (200)

```php
public function okResponse(mixed $data, array $serializationContext = []): JsonResponse
```

```php
// Basic response
return $this->controllerHelper->okResponse($user);

// With custom serialization context
return $this->controllerHelper->okResponse($user, [
    'groups' => ['detailed'],
    'max_depth' => 2
]);
```

#### okCollectionResponse - Collection paginée (200)

```php
public function okCollectionResponse(Paginator $paginator, array $serializationContext = []): JsonResponse
```

```php
$paginator = $this->userService->searchUsers($searchDto);
return $this->controllerHelper->okCollectionResponse($paginator);

// Response generated automatically:
{
  "data": [...],
  "meta": {
    "page": 1,
    "count": 20,
    "total": 150
  }
}
```

#### createdResponse - Ressource créée (201)

```php
public function createdResponse(mixed $data, array $serializationContext = []): JsonResponse
```

```php
$user = $this->userService->createUser($dto);
return $this->controllerHelper->createdResponse($user);
```

#### noContentResponse - Aucun contenu (204)

```php
public function noContentResponse(): JsonResponse
```

```php
$this->userService->deleteUser($id);
return $this->controllerHelper->noContentResponse();
```

## BACK-CTL-03 — Paramètre expand

Le ControllerHelper supporte automatiquement le paramètre `expand` pour contrôler l'inclusion des relations dans les réponses.

### Utilisation côté client

```bash
# Réponse de base (groupes 'default' uniquement)
GET /api/users/123

# Inclure la catégorie
GET /api/users/123?expand=category

# Inclure plusieurs relations
GET /api/users/123?expand=category,orders,profile

# Dans une collection
GET /api/users?expand=category,orders
```

### Configuration dans les entités

Les groupes expand correspondent aux groupes de sérialisation des entités :

```php
class User
{
    #[Groups(['default'])]
    private ?string $email = null;

    #[Groups(['category'])]  // Used with ?expand=category
    private ?Category $category = null;

    #[Groups(['orders'])]    // Used with ?expand=orders
    private Collection $orders;
}
```

## BACK-CTL-04 — Filtrage et pagination avec SearchDto

```php
#[Route('/api/products', methods: ['GET'])]
public function search(SearchDto $dto): JsonResponse
{
    // SearchDto automatically contains:
    // - $dto->getFilter() : filters parsed from filter[key]=value
    // - $dto->getOrderBy() : sorting parsed from orderBy[field]=direction  
    // - $dto->getPage() / getLimit() : parsed pagination
    // - $dto->getOffset() : calculated automatically
    
    $paginator = $this->productService->searchProducts($dto);
    
    return $this->controllerHelper->okCollectionResponse($paginator);
}
```

### Utilisation côté client

```bash
# Pagination
GET /api/users?page=2&limit=20

# Filtrage par fieldName définis dans le Repository
GET /api/users?filter[email]=john@example.com
GET /api/users?filter[firstName]=John&filter[isActive]=true

# Filtres avec relations (selon configuration Repository)
GET /api/products?filter[category.name]=Electronics&filter[owner.email]=john@example.com

# Tri par fieldName définis dans le Repository
GET /api/users?orderBy[firstName]=asc&orderBy[createdAt]=desc

# Expansion de relations
GET /api/users?expand=profile,orders&filter[isActive]=true
```

**Important** : Les clés utilisées dans `filter[key]` et `orderBy[key]` correspondent exactement aux `fieldName` définis dans `getFilterMapping()` et `getOrderMapping()` du Repository correspondant.

## BACK-CTL-05 — Controllers avec upload de fichiers

```php
use App\Dto\UploadAvatarDto;

#[Route('/api/users/{id}/avatar', methods: ['POST'])]
public function uploadAvatar(string $id, UploadAvatarDto $dto): JsonResponse
{
    $user = $this->userService->uploadAvatar($id, $dto);
    
    return $this->controllerHelper->okResponse($user);
}
```

## BACK-CTL-06 — Controllers avec création en lot avec BodyContentArrayDto

```php
use App\Dto\CreateUsersDto;

#[Route('/api/users/bulk', methods: ['POST'])]
public function createBulk(CreateUsersDto $dto): JsonResponse
{
    // BodyContentArrayDto allows processing an array of JSON objects
    // Payload example: [{"email": "user1@test.com", "firstName": "User1"}, {"email": "user2@test.com", "firstName": "User2"}]
    $users = $this->userService->createMultipleUsers($dto->getList());
    
    return $this->controllerHelper->createdResponse($users);
}
```

## BACK-CTL-07 — Controllers avec relations

### Ressources imbriquées

```php
class CategoryProductController extends AbstractController
{
    public function __construct(
        private ControllerHelper $controllerHelper,
        private ProductService $productService
    ) {}

    #[Route('/api/categories/{categoryId}/products', methods: ['GET'])]
    public function index(string $categoryId, SearchDto $dto): JsonResponse
    {
        // The service handles parent ID injection
        $paginator = $this->productService->searchProductsByCategory($categoryId, $dto);
        
        return $this->controllerHelper->okCollectionResponse($paginator);
    }

    #[Route('/api/categories/{categoryId}/products', methods: ['POST'])]
    public function create(string $categoryId, CreateProductDto $dto): JsonResponse
    {
        $product = $this->productService->createProduct($categoryId, $dto);
        
        return $this->controllerHelper->createdResponse($product);
    }
}
```

### Actions personnalisées

```php
class UserController extends AbstractController
{
    #[Route('/api/users/{id}/password', methods: ['POST'])]
    public function changePassword(string $id, ChangePasswordDto $dto): JsonResponse
    {
        $this->userService->changePassword($id, $dto);
        
        return $this->controllerHelper->noContentResponse();
    }

    #[Route('/api/users/{id}/activate', methods: ['POST'])]
    public function activate(string $id): JsonResponse
    {
        $user = $this->userService->activateUser($id);
        
        return $this->controllerHelper->okResponse($user);
    }

    #[Route('/api/users/{id}/deactivate', methods: ['POST'])]
    public function deactivate(string $id): JsonResponse
    {
        $user = $this->userService->deactivateUser($id);
        
        return $this->controllerHelper->okResponse($user);
    }
}
```

## BACK-CTL-08 — Pattern de réponse standardisé

### Réponse simple

```json
{
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "email": "user@example.com",
  "firstName": "John",
  "lastName": "Doe",
  "createdAt": "2023-01-01T00:00:00Z"
}
```

### Réponse avec expand

```json
// GET /api/users/123?expand=category,orders
{
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "email": "user@example.com",
  "firstName": "John",
  "lastName": "Doe",
  "category": {
    "id": "456e7890-e89b-12d3-a456-426614174001",
    "name": "Premium"
  },
  "orders": [
    {
      "id": "789e0123-e89b-12d3-a456-426614174002",
      "total": 99.99,
      "status": "completed"
    }
  ],
  "createdAt": "2023-01-01T00:00:00Z"
}
```

### Réponse de collection

```json
{
  "data": [
    {
      "id": "123e4567-e89b-12d3-a456-426614174000",
      "email": "user1@example.com",
      "firstName": "John",
      "lastName": "Doe"
    },
    {
      "id": "456e7890-e89b-12d3-a456-426614174001",
      "email": "user2@example.com",
      "firstName": "Jane",
      "lastName": "Smith"
    }
  ],
  "meta": {
    "page": 1,
    "count": 2,
    "total": 150
  }
}
```

## BACK-CTL-09 — Conventions de routing : routes sans préfixe

```php
// CORRECT - Complete route without prefix
#[Route('/api/users', methods: ['GET'])]
#[Route('/api/users/{id}', methods: ['GET'])]
#[Route('/api/users', methods: ['POST'])]
#[Route('/api/users/{id}', methods: ['PUT', 'PATCH'])]
#[Route('/api/users/{id}', methods: ['DELETE'])]

// Custom actions
#[Route('/api/users/{id}/activate', methods: ['POST'])]
```

## BACK-CTL-10 — Conventions de routing : routes sans nom

```php
// CORRECT - No name parameter
#[Route('/api/users', methods: ['GET'])]

// INCORRECT - Avoid name parameter
#[Route('/api/users', name: 'api_users_index', methods: ['GET'])]
```

## BACK-CTL-11 — Conventions de routing : méthodes du controller

```php
// Actions REST standard
public function search()    // GET /api/users (avec SearchDto)
public function show()      // GET /api/users/{id}
public function create()    // POST /api/users
public function update()    // PUT/PATCH /api/users/{id}
public function delete()    // DELETE /api/users/{id}

// Business actions
public function activate()
public function deactivate()
public function changePassword()
```

## BACK-CTL-12 — Exemple complet avec conventions

### Controller complet respectant les conventions

```php
<?php

namespace App\Controller;

use App\Dto\ChangePasswordDto;
use App\Dto\CreateUserDto;
use App\Dto\SearchDto;
use App\Dto\UpdateUserDto;
use App\Dto\UploadAvatarDto;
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

    #[Route('/api/users', methods: ['GET'])]
    public function search(SearchDto $dto): JsonResponse
    {
        $paginator = $this->userService->searchUsers($dto);
        
        return $this->controllerHelper->okCollectionResponse($paginator);
    }

    #[Route('/api/users/{id}', methods: ['GET'])]
    public function show(string $id): JsonResponse
    {
        $user = $this->userService->getUserById($id);
        
        return $this->controllerHelper->okResponse($user);
    }

    #[Route('/api/users', methods: ['POST'])]
    public function create(CreateUserDto $dto): JsonResponse
    {
        $user = $this->userService->createUser($dto);
        
        return $this->controllerHelper->createdResponse($user);
    }

    #[Route('/api/users/{id}', methods: ['PUT', 'PATCH'])]
    public function update(string $id, UpdateUserDto $dto): JsonResponse
    {
        $user = $this->userService->updateUser($id, $dto);
        
        return $this->controllerHelper->okResponse($user);
    }

    #[Route('/api/users/{id}', methods: ['DELETE'])]
    public function delete(string $id): JsonResponse
    {
        $this->userService->deleteUser($id);
        
        return $this->controllerHelper->noContentResponse();
    }

    #[Route('/api/users/{id}/avatar', methods: ['POST'])]
    public function uploadAvatar(string $id, UploadAvatarDto $dto): JsonResponse
    {
        $user = $this->userService->uploadAvatar($id, $dto);
        
        return $this->controllerHelper->okResponse($user);
    }

    #[Route('/api/users/{id}/password', methods: ['POST'])]
    public function changePassword(string $id, ChangePasswordDto $dto): JsonResponse
    {
        $this->userService->changePassword($id, $dto);
        
        return $this->controllerHelper->noContentResponse();
    }

    #[Route('/api/users/{id}/activate', methods: ['POST'])]
    public function activate(string $id): JsonResponse
    {
        $user = $this->userService->activateUser($id);
        
        return $this->controllerHelper->okResponse($user);
    }
}
```

## BACK-CTL-13 — Conventions API REST : méthodes HTTP et status codes

| Action | Méthode | Route | Status Code | Réponse |
|--------|---------|-------|-------------|---------|
| Lister/Rechercher | `GET` | `/api/resources` | `200 OK` | Collection paginée |
| Afficher une ressource | `GET` | `/api/resources/{id}` | `200 OK` | Ressource simple |
| Créer une ressource | `POST` | `/api/resources` | `201 Created` | Ressource créée |
| Mettre à jour | `PUT/PATCH` | `/api/resources/{id}` | `200 OK` | Ressource mise à jour |
| Supprimer | `DELETE` | `/api/resources/{id}` | `204 No Content` | Aucun contenu |

### Actions métier personnalisées

```php
// Actions sur ressource existante - POST
#[Route('/api/users/{id}/activate', methods: ['POST'])]      // 200 OK
#[Route('/api/users/{id}/deactivate', methods: ['POST'])]    // 200 OK
#[Route('/api/users/{id}/password', methods: ['POST'])]      // 204 No Content

// Sous-ressources
#[Route('/api/users/{id}/orders', methods: ['GET'])]         // 200 OK (collection)
#[Route('/api/users/{id}/avatar', methods: ['POST'])]        // 200 OK (upload)

// Bulk operations
#[Route('/api/users/bulk', methods: ['POST'])]               // 201 Created (creation)
#[Route('/api/users/bulk', methods: ['DELETE'])]             // 204 No Content (suppression)
```

### Correspondance méthodes ControllerHelper

```php
// GET - Collection
return $this->controllerHelper->okCollectionResponse($paginator);     // 200 OK

// GET - Ressource unique
return $this->controllerHelper->okResponse($entity);                  // 200 OK

// POST - Creation
return $this->controllerHelper->createdResponse($entity);             // 201 Created

// PUT/PATCH - Update
return $this->controllerHelper->okResponse($entity);                  // 200 OK

// DELETE - Suppression
return $this->controllerHelper->noContentResponse();                  // 204 No Content

// POST - Business action with result
return $this->controllerHelper->okResponse($entity);                  // 200 OK

// POST - Business action without result
return $this->controllerHelper->noContentResponse();                  // 204 No Content
```

## BACK-CTL-14 — Bonnes pratiques d'architecture REST

- Utiliser les méthodes HTTP appropriées selon l'action
- Respecter les codes de statut HTTP standards
- Routes RESTful cohérentes (`/api/resources`, `/api/resources/{id}`)
- Actions métier via POST sur routes explicites (`/api/resources/{id}/action`)

## BACK-CTL-15 — Bonnes pratiques d'implémentation Controller

- Utiliser le ControllerHelper pour toutes les réponses
- Injecter ControllerHelper et Service via le constructeur
- Utiliser les DTOs pour toutes les entrées
- Déléguer toute la logique métier au service
- Garder les controllers légers
- Utiliser des noms d'actions explicites

## BACK-CTL-16 — Bonnes pratiques de conventions techniques

- Pas de préfixes de route dans les classes
- Pas de paramètre `name` dans les routes
- Mettre à jour l'API specification après chaque modification

## BACK-CTL-17 — À éviter dans les controllers

- Validation manuelle dans les controllers
- Logique métier dans les controllers  
- Réponses JSON manuelles
- Accès direct à Request (utiliser les DTOs)
- Status codes inappropriés (ex: 200 pour une création)
- Routes non-RESTful (`/api/getUserById/{id}`)
- Oublier de mettre à jour la spécification API
