# Cycle de Vie d'une Requête

Ce guide détaille le parcours complet d'une requête HTTP à travers l'architecture de l'API, de la réception à la réponse finale.

## BACK-RLC-01 — Réception de la requête HTTP

```
Client → Symfony Router → Controller
```

- Le router Symfony analyse l'URL et les paramètres de route
- Résolution du controller et de la méthode appropriés
- Injection des paramètres de route dans la méthode

```php
#[Route('/api/users/{id}', methods: ['PUT'])]
public function update(string $id, UpdateUserDto $dto): JsonResponse
```

## BACK-RLC-02 — Désérialisation et validation

```
Controller → DtoResolver → DTO validé
```

- Le DtoResolver désérialise automatiquement :
  - Données JSON du body (BodyContentDto)
  - Paramètres de query string (QueryDto, SearchDto)
  - Fichiers uploadés (MultipartDto)
- Validation automatique des contraintes du DTO
- En cas d'erreur : BadRequestException avec détails de validation

```php
class UpdateUserDto implements BodyContentDto
{
    #[NotBlank]
    public ?string $firstName = null;
    
    #[Email]
    public ?string $email = null;
}
```

## BACK-RLC-03 — Traitement métier

```
Controller → Service → Repository → Entity
```

**Dans le Service :**
- Validation des règles métier (email unique, permissions, etc.)
- Orchestration des opérations (création, mise à jour, suppression)
- Gestion des transactions si nécessaire

**Via le Repository :**
- Accès aux données via Doctrine ORM
- Requêtes personnalisées métier
- Filtrage et pagination avec AbstractSearchableRepository

**Avec les Entities :**
- Modèles de domaine avec logique métier
- Relations Doctrine (OneToMany, ManyToOne, etc.)
- Validation au niveau entité

```php
public function updateUser(string $id, UpdateUserDto $dto): User
{
    $user = $this->findUser($id);
    
    // Business validation
    if ($dto->email && $this->userRepository->emailExists($dto->email)) {
        throw new DomainException('email_already_exists', 'Email already exists');
    }
    
    // Transformation via Mapper
    $this->userMapper->mapUpdateUserDtoToUser($dto, $user);
    
    $this->entityManager->flush();
    
    return $user;
}
```

## BACK-RLC-04 — Transformation des données

```
Service → Mapper → Entity mise à jour
```

- Le Mapper transforme le DTO en mises à jour d'Entity
- Transformation unidirectionnelle DTO → Entity
- Gestion des propriétés nullables pour les mises à jour partielles
- Injection de services pour transformations complexes (hashage, upload, etc.)

```php
public function mapUpdateUserDtoToUser(UpdateUserDto $dto, User $user): User
{
    if ($dto->firstName !== null) {
        $user->setFirstName($dto->firstName);
    }
    
    if ($dto->email !== null) {
        $user->setEmail($dto->email);
    }
    
    return $user;
}
```

## BACK-RLC-05 — Sérialisation de la réponse

```
Service → Controller → ControllerHelper → JSON Response
```

- Le ControllerHelper sérialise automatiquement l'Entity en JSON
- Gestion du paramètre `expand` pour inclure les relations
- Application des codes de statut HTTP appropriés
- Pagination automatique pour les collections

```php
// Single resource
return $this->controllerHelper->okResponse($user);           // 200 OK

// Paginated collection  
return $this->controllerHelper->okCollectionResponse($paginator);  // 200 OK

// Creation
return $this->controllerHelper->createdResponse($user);      // 201 Created

// Deletion
return $this->controllerHelper->noContentResponse();        // 204 No Content
```

## BACK-RLC-06 — Gestion des exceptions

```
Exception → ExceptionSubscriber → JSON Error Response
```

L'ExceptionSubscriber capture et transforme toutes les exceptions :

```php
// Erreurs de validation DTO
BadRequestException → 400 Bad Request

// Erreurs métier
DomainException → 400 Bad Request

// Ressources introuvables  
NotFoundException → 404 Not Found

// Erreurs d'authentification
AuthenticationException → 401 Unauthorized

// System errors
InternalServerErrorException → 500 Internal Server Error
```

## BACK-RLC-07 — Exemple concret : Mise à jour d'utilisateur

```http
PUT /api/users/123e4567-e89b-12d3-a456-426614174000
Content-Type: application/json

{
  "firstName": "John",
  "email": "john.doe@example.com"
}
```

**Flux détaillé :**

1. **Router** → `UserController::update(string $id, UpdateUserDto $dto)`
2. **DtoResolver** → Désérialise JSON en `UpdateUserDto` + validation
3. **Controller** → `UserService::updateUser($id, $dto)`
4. **Service** → Vérifie que l'utilisateur existe
5. **Service** → Vérifie que l'email n'est pas déjà utilisé
6. **Service** → `UserMapper::mapUpdateUserDtoToUser($dto, $user)`
7. **Mapper** → Met à jour les propriétés de l'entité User
8. **Service** → `EntityManager::flush()`
9. **Controller** → `ControllerHelper::okResponse($user)`
10. **Client** ← `200 OK` + JSON User mis à jour

**En cas d'erreur :**

```php
// Email déjà existant
UserService → throw new DomainException('email_already_exists', 'Email already exists')
ExceptionSubscriber → 400 Bad Request

// Utilisateur introuvable  
UserService → throw new NotFoundException('user_not_found', 'User not found')
ExceptionSubscriber → 404 Not Found

// DTO invalide (email malformé)
DtoResolver → throw new BadRequestException('validation_failed', $violations)
ExceptionSubscriber → 400 Bad Request
```

## BACK-RLC-08 — Exemple avec recherche et pagination

```http
GET /api/users?filter[firstName]=John&orderBy[createdAt]=desc&page=2&limit=10&expand=profile
```

**Flux spécifique :**

1. **Router** → `UserController::search(SearchDto $dto)`
2. **DtoResolver** → Parse automatiquement les paramètres query en `SearchDto`
3. **Controller** → `UserService::searchUsers($dto)`
4. **Service** → `UserRepository::findWithCriteria($dto->getFilter(), $dto->getOrderBy(), ...)`
5. **Repository** → Applique filtres/tri selon `getFilterMapping()` et `getOrderMapping()`
6. **Repository** → Retourne un `Paginator` Doctrine
7. **Controller** → `ControllerHelper::okCollectionResponse($paginator)`
8. **ControllerHelper** → Sérialise avec expansion des relations (`expand=profile`)
9. **Client** ← `200 OK` + JSON collection paginée
