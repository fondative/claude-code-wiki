# Créer un Mapper

Les Mappers sont responsables de la transformation des données entre les DTOs et les Entities. Ils encapsulent la logique de mapping et gèrent les transformations complexes comme le hashage de mot de passe ou la génération de tokens.

## BACK-MAP-01 — Localisation et structure

Créez vos Mappers dans `src/Mapper/` avec la convention de nommage `{Entity}Mapper`.

```php
<?php

namespace App\Mapper;

class UserMapper
{
    public function __construct(
        private UserPasswordHasherInterface $passwordHasher,
        private SomeOtherService $service
    ) {
    }
}
```

## BACK-MAP-02 — Convention de nommage des méthodes

Utilisez des noms de méthodes descriptifs suivant le pattern `map{DtoName}To{Entity}` :

```php
public function mapRegisterDtoToUser(RegisterDto $dto, User $user): User
public function mapUpdateUserDtoToUser(UpdateUserDto $dto, User $user): User
public function mapCreateProductDtoToProduct(CreateProductDto $dto, Product $product): Product
```

## BACK-MAP-03 — Exemple complet de méthodes de mapping

```php
<?php

namespace App\Mapper;

use App\Dto\User\RegisterDto;
use App\Dto\User\UpdateUserDto;
use App\Entity\User;
use Symfony\Component\PasswordHasher\Hasher\UserPasswordHasherInterface;

class UserMapper
{
    public function __construct(private UserPasswordHasherInterface $passwordHasher)
    {
    }

    public function mapRegisterDtoToUser(RegisterDto $registerDto, User $user): User
    {
        $hashedPassword = $this->passwordHasher->hashPassword(
            $user,
            $registerDto->password
        );
        
        $user->setEmail($registerDto->email);
        $user->setFirstName($registerDto->firstName);
        $user->setLastName($registerDto->lastName);
        $user->setPassword($hashedPassword);
        
        $user->setIsActive(false);
        $user->setActivationToken($this->generateActivationToken());
        $user->setActivationTokenExpiresAt(new \DateTimeImmutable('+7 days'));

        return $user;
    }

    public function mapUpdateUserDtoToUser(UpdateUserDto $dto, User $user): User
    {
        if ($dto->firstName !== null) {
            $user->setFirstName($dto->firstName);
        }
        
        if ($dto->lastName !== null) {
            $user->setLastName($dto->lastName);
        }
        
        if ($dto->email !== null) {
            $user->setEmail($dto->email);
        }

        return $user;
    }

    private function generateActivationToken(): string
    {
        return bin2hex(random_bytes(32));
    }
}
```

## BACK-MAP-04 — Injection de dépendances

Les Mappers peuvent injecter des services nécessaires aux transformations :

```php
public function __construct(
    private UserPasswordHasherInterface $passwordHasher,
    private SluggerInterface $slugger,
    private FileManagerInterface $fileManager
) {
}

public function mapCreateProductDtoToProduct(CreateProductDto $dto, Product $product): Product
{
    $product->setName($dto->name);
    $product->setDescription($dto->description);
    $product->setSlug($this->slugger->slug($dto->name));
    
    if ($dto->imageFile !== null) {
        $imagePath = $this->fileManager->upload($dto->imageFile, 'products');
        $product->setImagePath($imagePath);
    }

    return $product;
}
```

## BACK-MAP-05 — Gestion des propriétés nullables

Pour les DTOs de mise à jour avec propriétés nullables, vérifiez toujours la nullité avant l'assignation :

```php
public function mapUpdateProductDtoToProduct(UpdateProductDto $dto, Product $product): Product
{
    if ($dto->name !== null) {
        $product->setName($dto->name);
        $product->setSlug($this->slugger->slug($dto->name));
    }
    
    if ($dto->description !== null) {
        $product->setDescription($dto->description);
    }
    
    if ($dto->price !== null) {
        $product->setPrice($dto->price);
    }

    return $product;
}
```

## BACK-MAP-06 — Gestion des relations ManyToOne

```php
public function mapCreateOrderDtoToOrder(CreateOrderDto $dto, Order $order): Order
{
    $order->setQuantity($dto->quantity);
    
    // Relation defined via ID in the DTO
    if ($dto->productId !== null) {
        $product = $this->productRepository->find($dto->productId);
        if (!$product) {
            throw new NotFoundException('product_not_found', 'Product not found');
        }
        $order->setProduct($product);
    }

    return $order;
}
```

## BACK-MAP-07 — Gestion des relations OneToMany/ManyToMany

```php
public function mapUpdateUserDtoToUser(UpdateUserDto $dto, User $user): User
{
    // Autres mappings...
    
    if ($dto->roleIds !== null) {
        $user->getRoles()->clear();
        
        foreach ($dto->roleIds as $roleId) {
            $role = $this->roleRepository->find($roleId);
            if (!$role) {
                throw new NotFoundException('role_not_found', "Role {$roleId} not found");
            }
            $user->addRole($role);
        }
    }

    return $user;
}
```

## BACK-MAP-08 — Utilisation dans les services

```php
<?php

namespace App\Service;

use App\Dto\User\RegisterDto;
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

    public function createUser(RegisterDto $registerDto): User
    {
        $user = new User();
        
        // Use mapper for transformation
        $this->userMapper->mapRegisterDtoToUser($registerDto, $user);
        
        $this->entityManager->persist($user);
        $this->entityManager->flush();

        return $user;
    }
}
```

## BACK-MAP-09 — Séparation des responsabilités

```php
// CORRECT - Mapper focuses on transformation
public function mapRegisterDtoToUser(RegisterDto $dto, User $user): User
{
    $hashedPassword = $this->passwordHasher->hashPassword($user, $dto->password);
    $user->setPassword($hashedPassword);
    // ... other mappings
    return $user;
}

// INCORRECT - No business logic in the mapper
public function mapRegisterDtoToUser(RegisterDto $dto, User $user): User
{
    // Business validation should be done in the service
    if ($this->userRepository->findByEmail($dto->email)) {
        throw new DomainException('email_exists', 'Email already exists');
    }
    
    $user->setEmail($dto->email);
    return $user;
}
```

## BACK-MAP-10 — Méthodes privées utilitaires

```php
public function mapCreateUserDtoToUser(CreateUserDto $dto, User $user): User
{
    $user->setEmail($dto->email);
    $user->setPassword($this->hashPassword($user, $dto->password));
    $user->setActivationToken($this->generateActivationToken());
    
    return $user;
}

private function hashPassword(User $user, string $plainPassword): string
{
    return $this->passwordHasher->hashPassword($user, $plainPassword);
}

private function generateActivationToken(): string
{
    return bin2hex(random_bytes(32));
}
```

## BACK-MAP-11 — Retourner l'entité modifiée

Retournez toujours l'entité modifiée pour un chaînage fluide :

```php
// CORRECT
public function mapUpdateUserDtoToUser(UpdateUserDto $dto, User $user): User
{
    // ... mappings
    return $user;
}

// INCORRECT
public function mapUpdateUserDtoToUser(UpdateUserDto $dto, User $user): void
{
    // ... mappings
}
```
