# Créer un Service

Les Services contiennent la logique métier de l'application. Ils orchestrent les interactions entre les Repository, Mapper et gèrent la validation des données. Les Services sont le point central où se déroulent les règles business.

## BACK-SVC-01 — Structure de base

```php
<?php

namespace App\Service;

use App\Entity\User;
use App\Mapper\UserMapper;
use App\Repository\UserRepository;
use Doctrine\ORM\EntityManagerInterface;

class UserService
{
    public function __construct(
        private EntityManagerInterface $entityManager,
        private UserRepository $userRepository,
        private UserMapper $userMapper
    ) {
    }
}
```

## BACK-SVC-02 — Injection de dépendances : dépendances standard

```php
public function __construct(
    private EntityManagerInterface $entityManager,
    private UserRepository $userRepository,
    private UserMapper $userMapper
) {
}
```

## BACK-SVC-03 — Injection de dépendances : dépendances supplémentaires selon les besoins

```php
public function __construct(
    private EntityManagerInterface $entityManager,
    private UserRepository $userRepository,
    private UserMapper $userMapper,
    private EventDispatcherInterface $eventDispatcher,
    private LoggerInterface $logger,
    private ValidatorInterface $validator
) {
}
```

## BACK-SVC-04 — Opérations CRUD : création d'entité

```php
public function createUser(CreateUserDto $createUserDto): User
{
    // Business validation
    if ($this->userRepository->emailExists($createUserDto->email)) {
        throw new DomainException('email_already_exists', 'Email address already exists');
    }

    $user = new User();
    $this->userMapper->mapCreateUserDtoToUser($createUserDto, $user);

    $this->entityManager->persist($user);
    $this->entityManager->flush();

    return $user;
}
```

## BACK-SVC-05 — Opérations CRUD : lecture d'entité

```php
public function findUser(string $id): User
{
    $user = $this->userRepository->find($id);
    
    if (!$user) {
        throw new NotFoundException('user_not_found', 'User not found');
    }

    return $user;
}

public function findUserByEmail(string $email): User
{
    $user = $this->userRepository->findByEmail($email);
    
    if (!$user) {
        throw new NotFoundException('user_not_found', 'User with this email not found');
    }

    return $user;
}
```

## BACK-SVC-06 — Opérations CRUD : mise à jour d'entité

```php
public function updateUser(string $id, UpdateUserDto $updateUserDto): User
{
    $user = $this->findUser($id);

    // Business validation if email changes
    if ($updateUserDto->email !== null && $updateUserDto->email !== $user->getEmail()) {
        if ($this->userRepository->emailExists($updateUserDto->email)) {
            throw new DomainException('email_already_exists', 'Email address already exists');
        }
    }

    $this->userMapper->mapUpdateUserDtoToUser($updateUserDto, $user);

    $this->entityManager->flush();

    return $user;
}
```

## BACK-SVC-07 — Opérations CRUD : suppression d'entité

```php
public function deleteUser(string $id): void
{
    $user = $this->findUser($id);

    // Business validation before deletion
    if ($user->hasActiveOrders()) {
        throw new DomainException('cannot_delete_user_with_orders', 'Cannot delete user with active orders');
    }

    $this->entityManager->remove($user);
    $this->entityManager->flush();
}
```

## BACK-SVC-08 — Service avec recherche avancée

```php
<?php

namespace App\Service;

use App\Dto\SearchDto;
use App\Entity\Product;
use App\Mapper\ProductMapper;
use App\Repository\ProductRepository;
use Doctrine\ORM\EntityManagerInterface;
use Doctrine\ORM\Tools\Pagination\Paginator;

class ProductService
{
    public function __construct(
        private EntityManagerInterface $entityManager,
        private ProductRepository $productRepository,
        private ProductMapper $productMapper
    ) {
    }

    public function searchProducts(SearchDto $searchDto): Paginator
    {
        return $this->productRepository->findWithCriteria(
            $searchDto->getFilter(),
            $searchDto->getOrderBy(),
            $searchDto->getLimit(),
            $searchDto->getOffset()
        );
    }

    public function createProduct(CreateProductDto $createProductDto): Product
    {
        // Business validation
        if ($this->productRepository->findByName($createProductDto->name)) {
            throw new DomainException('product_name_exists', 'Product with this name already exists');
        }

        $product = new Product();
        $this->productMapper->mapCreateProductDtoToProduct($createProductDto, $product);

        $this->entityManager->persist($product);
        $this->entityManager->flush();

        return $product;
    }

    public function findProduct(string $id): Product
    {
        $product = $this->productRepository->find($id);
        
        if (!$product) {
            throw new NotFoundException('product_not_found', 'Product not found');
        }

        return $product;
    }

    public function updateProduct(string $id, UpdateProductDto $updateProductDto): Product
    {
        $product = $this->findProduct($id);

        $this->productMapper->mapUpdateProductDtoToProduct($updateProductDto, $product);

        $this->entityManager->flush();

        return $product;
    }

    public function deleteProduct(string $id): void
    {
        $product = $this->findProduct($id);

        $this->entityManager->remove($product);
        $this->entityManager->flush();
    }
}
```

## BACK-SVC-09 — Gestion des exceptions métier : validation de données

```php
public function activateUser(string $id): User
{
    $user = $this->findUser($id);

    if ($user->isActive()) {
        throw new DomainException('user_already_active', 'User is already active');
    }

    if ($user->isActivationTokenExpired()) {
        throw new DomainException('activation_token_expired', 'Activation token has expired');
    }

    $user->setIsActive(true);
    $user->setActivationToken(null);
    $user->setActivationTokenExpiresAt(null);

    $this->entityManager->flush();

    return $user;
}
```

## BACK-SVC-10 — Gestion des exceptions métier : validation de règles métier complexes

```php
public function transferProduct(string $productId, string $newOwnerId): Product
{
    $product = $this->findProduct($productId);
    $newOwner = $this->findUser($newOwnerId);

    // Business validation
    if (!$product->isTransferable()) {
        throw new DomainException('product_not_transferable', 'Product cannot be transferred');
    }

    if ($newOwner->getId() === $product->getOwner()->getId()) {
        throw new DomainException('same_owner', 'Cannot transfer to the same owner');
    }

    if (!$newOwner->canOwnProducts()) {
        throw new DomainException('owner_cannot_receive', 'New owner cannot receive products');
    }

    $product->setOwner($newOwner);
    $product->setTransferredAt(new \DateTimeImmutable());

    $this->entityManager->flush();

    return $product;
}
```

## BACK-SVC-11 — Service avec relations

```php
public function addProductToCategory(string $productId, string $categoryId): Product
{
    $product = $this->findProduct($productId);
    $category = $this->categoryService->findCategory($categoryId);

    // Business validation
    if ($product->getCategory() === $category) {
        throw new DomainException('product_already_in_category', 'Product is already in this category');
    }

    if (!$category->canAcceptProducts()) {
        throw new DomainException('category_cannot_accept_products', 'Category cannot accept new products');
    }

    $product->setCategory($category);
    
    $this->entityManager->flush();

    return $product;
}
```

## BACK-SVC-12 — Service avec événements

```php
public function publishProduct(string $id): Product
{
    $product = $this->findProduct($id);

    // Business validation
    if ($product->isPublished()) {
        throw new DomainException('product_already_published', 'Product is already published');
    }

    if (!$product->isReadyForPublication()) {
        throw new DomainException('product_not_ready', 'Product is not ready for publication');
    }

    $product->setStatus('published');
    $product->setPublishedAt(new \DateTimeImmutable());

    $this->entityManager->flush();

    // Trigger an event
    $this->eventDispatcher->dispatch(new ProductPublishedEvent($product));

    return $product;
}
```

## BACK-SVC-13 — Service avec logging

```php
public function deleteUser(string $id): void
{
    $user = $this->findUser($id);

    $this->logger->info('Deleting user', [
        'userId' => $user->getId(),
        'email' => $user->getEmail()
    ]);

    // Business validation
    if ($user->hasActiveOrders()) {
        $this->logger->warning('Attempted to delete user with active orders', [
            'userId' => $user->getId()
        ]);
        throw new DomainException('cannot_delete_user_with_orders', 'Cannot delete user with active orders');
    }

    $this->entityManager->remove($user);
    $this->entityManager->flush();

    $this->logger->info('User deleted successfully', [
        'userId' => $user->getId()
    ]);
}
```

## BACK-SVC-14 — Service avec transactions

```php
public function transferProductOwnership(string $productId, string $newOwnerId): Product
{
    return $this->entityManager->transactional(function () use ($productId, $newOwnerId) {
        $product = $this->findProduct($productId);
        $newOwner = $this->findUser($newOwnerId);
        $oldOwner = $product->getOwner();

        // Business validation
        if (!$product->isTransferable()) {
            throw new DomainException('product_not_transferable', 'Product cannot be transferred');
        }

        // Operations in transaction
        $product->setOwner($newOwner);
        $product->setTransferredAt(new \DateTimeImmutable());

        // Update counters
        $oldOwner->decrementProductCount();
        $newOwner->incrementProductCount();

        // Create transfer history
        $transferHistory = new ProductTransferHistory($product, $oldOwner, $newOwner);
        $this->entityManager->persist($transferHistory);

        return $product;
    });
}
```

## BACK-SVC-15 — Bonne pratique : séparation des responsabilités

```php
// CORRECT - Service focuses on business logic
public function createUser(CreateUserDto $createUserDto): User
{
    // Business validation
    if ($this->userRepository->emailExists($createUserDto->email)) {
        throw new DomainException('email_already_exists', 'Email already exists');
    }

    // Mapping via le Mapper
    $user = new User();
    $this->userMapper->mapCreateUserDtoToUser($createUserDto, $user);

    // Persistance
    $this->entityManager->persist($user);
    $this->entityManager->flush();

    return $user;
}

// INCORRECT - Service ne doit pas faire le mapping
public function createUser(CreateUserDto $createUserDto): User
{
    $user = new User();
    $user->setEmail($createUserDto->email);
    $user->setFirstName($createUserDto->firstName);
    // ... mapping direct
}
```

## BACK-SVC-16 — Bonne pratique : gestion d'erreur appropriée

```php
// CORRECT - Specific exceptions according to context
public function findUser(string $id): User
{
    $user = $this->userRepository->find($id);
    
    if (!$user) {
        throw new NotFoundException('user_not_found', 'User not found');
    }

    return $user;
}

public function activateUser(string $id): User
{
    $user = $this->findUser($id);

    if ($user->isActive()) {
        throw new DomainException('user_already_active', 'User is already active');
    }
    
    // ... logique d'activation
}

// INCORRECT - Generic exceptions
public function findUser(string $id): User
{
    $user = $this->userRepository->find($id);
    
    if (!$user) {
        throw new \Exception('User not found');
    }

    return $user;
}
```

## BACK-SVC-17 — Bonne pratique : méthodes de service focalisées

```php
// CORRECT - One method = one responsibility
public function createUser(CreateUserDto $createUserDto): User
public function updateUser(string $id, UpdateUserDto $updateUserDto): User
public function deleteUser(string $id): void
public function activateUser(string $id): User

// CORRECT - Dedicated search service
public function searchUsers(SearchDto $searchDto): Paginator

// INCORRECT - Method too general
public function handleUser(string $action, array $data): mixed
```

## BACK-SVC-18 — Bonne pratique : validation avant action

```php
// CORRECT - Business validation before operation
public function publishProduct(string $id): Product
{
    $product = $this->findProduct($id);

    if ($product->isPublished()) {
        throw new DomainException('product_already_published', 'Already published');
    }

    if (!$product->isReadyForPublication()) {
        throw new DomainException('product_not_ready', 'Not ready for publication');
    }

    // ... publication logic
}
```
