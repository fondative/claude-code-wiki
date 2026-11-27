# Base de Données et Données de Test

Ce guide couvre la gestion du schéma de base de données via les migrations Doctrine et la création de données de test avec les fixtures. Les migrations permettent de versionner et synchroniser les changements de structure de base de données, tandis que les fixtures fournissent des données cohérentes pour le développement et les tests.

## BACK-DB-01 — Workflow complet : génération de migration

Après chaque création ou modification d'entité, il faut générer une migration pour mettre à jour la base de données et créer/mettre à jour les fixtures correspondantes pour avoir des données de test réalistes.

Après avoir créé ou modifié une entité :

```bash
# Générer la migration
php bin/console doctrine:migrations:diff

# Vérifier le fichier de migration généré
ls migrations/

# Exécuter la migration
php bin/console doctrine:migrations:migrate
```

## BACK-DB-02 — Workflow complet : création des fixtures

Pour chaque entité, créez un fichier de fixtures séparé dans `src/DataFixtures/` :

```bash
# Structure recommandée
src/DataFixtures/
├── UserFixtures.php
├── CategoryFixtures.php
├── ProductFixtures.php
└── OrderFixtures.php
```

## BACK-DB-03 — Fixture de base

```php
<?php

namespace App\DataFixtures;

use App\Entity\User;
use Doctrine\Bundle\FixturesBundle\Fixture;
use Doctrine\Persistence\ObjectManager;
use Symfony\Component\PasswordHasher\Hasher\UserPasswordHasherInterface;

class UserFixtures extends Fixture
{
    public const USER_REFERENCE = 'user_';

    public function __construct(private UserPasswordHasherInterface $passwordHasher)
    {
    }

    public function load(ObjectManager $manager): void
    {
        // Create test users
        for ($i = 1; $i <= 10; $i++) {
            $user = new User();
            $user->setEmail("user{$i}@example.com");
            $user->setFirstName("User{$i}");
            $user->setLastName("Lastname{$i}");
            
            // Hasher le mot de passe
            $hashedPassword = $this->passwordHasher->hashPassword($user, 'password123');
            $user->setPassword($hashedPassword);
            
            $user->setIsActive(true);

            $manager->persist($user);
            
            // Add reference for other fixtures
            $this->addReference(self::USER_REFERENCE . $i, $user);
        }

        $manager->flush();
    }
}
```

## BACK-DB-04 — Fixture avec dépendances

```php
<?php

namespace App\DataFixtures;

use App\Entity\Product;
use App\Entity\User;
use Doctrine\Bundle\FixturesBundle\Fixture;
use Doctrine\Common\DataFixtures\DependentFixtureInterface;
use Doctrine\Persistence\ObjectManager;

class ProductFixtures extends Fixture implements DependentFixtureInterface
{
    public const PRODUCT_REFERENCE = 'product_';

    public function load(ObjectManager $manager): void
    {
        $categories = [
            'Electronics', 'Clothing', 'Books', 'Home & Garden', 'Sports'
        ];

        for ($i = 1; $i <= 50; $i++) {
            $product = new Product();
            $product->setName("Product {$i}");
            $product->setDescription("Description for product {$i}");
            $product->setPrice(mt_rand(10, 500));
            $product->setIsActive(mt_rand(0, 1) === 1);
            
            // Get a random user as owner
            $userRef = UserFixtures::USER_REFERENCE . mt_rand(1, 10);
            /** @var User $owner */
            $owner = $this->getReference($userRef);
            $product->setOwner($owner);

            $manager->persist($product);
            
            // Add reference for other fixtures
            $this->addReference(self::PRODUCT_REFERENCE . $i, $product);
        }

        $manager->flush();
    }

    public function getDependencies(): array
    {
        return [
            UserFixtures::class,
        ];
    }
}
```

## BACK-DB-05 — Fixture avec relations complexes

```php
<?php

namespace App\DataFixtures;

use App\Entity\Order;
use App\Entity\OrderItem;
use App\Entity\Product;
use App\Entity\User;
use Doctrine\Bundle\FixturesBundle\Fixture;
use Doctrine\Common\DataFixtures\DependentFixtureInterface;
use Doctrine\Persistence\ObjectManager;

class OrderFixtures extends Fixture implements DependentFixtureInterface
{
    public function load(ObjectManager $manager): void
    {
        $statuses = ['pending', 'confirmed', 'shipped', 'delivered'];

        for ($i = 1; $i <= 20; $i++) {
            // Create the order
            $order = new Order();
            $order->setOrderNumber("ORD-" . str_pad($i, 6, '0', STR_PAD_LEFT));
            $order->setStatus($statuses[array_rand($statuses)]);
            $order->setCreatedAt(new \DateTimeImmutable('-' . mt_rand(1, 90) . ' days'));

            // Assign to a random user
            $userRef = UserFixtures::USER_REFERENCE . mt_rand(1, 10);
            /** @var User $customer */
            $customer = $this->getReference($userRef);
            $order->setCustomer($customer);

            // Add items to the order
            $itemCount = mt_rand(1, 5);
            $totalPrice = 0;

            for ($j = 1; $j <= $itemCount; $j++) {
                $orderItem = new OrderItem();
                
                // Random product
                $productRef = ProductFixtures::PRODUCT_REFERENCE . mt_rand(1, 50);
                /** @var Product $product */
                $product = $this->getReference($productRef);
                
                $quantity = mt_rand(1, 3);
                $price = $product->getPrice();

                $orderItem->setProduct($product);
                $orderItem->setQuantity($quantity);
                $orderItem->setUnitPrice($price);
                $orderItem->setTotalPrice($price * $quantity);

                $order->addOrderItem($orderItem);
                $totalPrice += $orderItem->getTotalPrice();

                $manager->persist($orderItem);
            }

            $order->setTotalPrice($totalPrice);
            $manager->persist($order);
        }

        $manager->flush();
    }

    public function getDependencies(): array
    {
        return [
            UserFixtures::class,
            ProductFixtures::class,
        ];
    }
}
```

## BACK-DB-06 — Fixtures avec groupes

```php
<?php

namespace App\DataFixtures;

use App\Entity\User;
use Doctrine\Bundle\FixturesBundle\Fixture;
use Doctrine\Bundle\FixturesBundle\FixtureGroupInterface;
use Doctrine\Persistence\ObjectManager;

class AdminUserFixtures extends Fixture implements FixtureGroupInterface
{
    public function load(ObjectManager $manager): void
    {
        $admin = new User();
        $admin->setEmail('admin@example.com');
        $admin->setFirstName('Admin');
        $admin->setLastName('User');
        $admin->setRoles(['ROLE_ADMIN']);
        $admin->setIsActive(true);

        $manager->persist($admin);
        $manager->flush();
    }

    public static function getGroups(): array
    {
        return ['admin', 'production'];
    }
}
```

## BACK-DB-07 — Commandes : chargement des fixtures

```bash
# Charger toutes les fixtures (recrée la DB)
php bin/console doctrine:fixtures:load

# Ajouter les fixtures sans recréer (append)
php bin/console doctrine:fixtures:load --append

# Charger seulement un groupe
php bin/console doctrine:fixtures:load --group=admin

# Charger plusieurs groupes
php bin/console doctrine:fixtures:load --group=admin --group=test

# Mode dry-run pour voir ce qui sera exécuté
php bin/console doctrine:fixtures:load --dry-run

# Purger avec une stratégie spécifique
php bin/console doctrine:fixtures:load --purge-with-truncate
```

## BACK-DB-08 — Commandes : reset complet de la base

```bash
# Supprimer la base de données
php bin/console doctrine:database:drop --force

# Recréer la base de données
php bin/console doctrine:database:create

# Exécuter toutes les migrations
php bin/console doctrine:migrations:migrate --no-interaction

# Charger les fixtures
php bin/console doctrine:fixtures:load --no-interaction
```

## BACK-DB-09 — Bonne pratique : organisation des fichiers

```php
// CORRECT - Un fichier par entité principale
src/DataFixtures/
├── UserFixtures.php          // Utilisateurs de base
├── CategoryFixtures.php      // Catégories
├── ProductFixtures.php       // Produits
├── OrderFixtures.php         // Commandes
└── AdminFixtures.php         // Données admin spéciales

// INCORRECT - Tout dans un seul fichier
src/DataFixtures/
└── AppFixtures.php           // All data mixed together
```

## BACK-DB-10 — Bonne pratique : références et constantes

```php
// CORRECT - Constants for references
class UserFixtures extends Fixture
{
    public const USER_REFERENCE = 'user_';
    public const ADMIN_USER_REFERENCE = 'admin_user';

    public function load(ObjectManager $manager): void
    {
        // ...
        $this->addReference(self::USER_REFERENCE . $i, $user);
    }
}

// INCORRECT - Hardcoded strings
$this->addReference('user_' . $i, $user);
```

## BACK-DB-11 — Bonne pratique : gestion des dépendances

```php
// CORRECT - Explicit dependencies
class ProductFixtures extends Fixture implements DependentFixtureInterface
{
    public function getDependencies(): array
    {
        return [
            UserFixtures::class,
            CategoryFixtures::class,
        ];
    }
}

// INCORRECT - No dependency management
// Peut causer des erreurs si l'ordre de chargement n'est pas bon
```
