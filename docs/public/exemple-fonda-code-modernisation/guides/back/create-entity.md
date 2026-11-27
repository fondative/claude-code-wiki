# Créer une Entité

Guide pour créer une nouvelle entité Doctrine avec relations, contraintes de validation et groupes de sérialisation.

## BACK-ENT-01 — Étapes de création

### 1. Générer l'entité de base

```bash
php bin/console make:entity
```

### 2. Structure d'entité type

```php
<?php

namespace App\Entity;

use App\Repository\UserRepository;
use Doctrine\DBAL\Types\Types;
use Doctrine\ORM\Mapping as ORM;
use Symfony\Component\Serializer\Annotation\Groups;
use Symfony\Component\Validator\Constraints as Assert;
use Symfony\Component\Uid\Uuid;

#[ORM\Entity(repositoryClass: UserRepository::class)]
#[ORM\Table(name: 'users')]
#[ORM\HasLifecycleCallbacks]
class User
{
    #[ORM\Id]
    #[ORM\Column(type: 'uuid', unique: true)]
    #[Groups(['default'])]
    private ?Uuid $id = null;

    #[ORM\Column(length: 180, unique: true)]
    #[Assert\NotBlank]
    #[Assert\Email]
    #[Groups(['default'])]
    private ?string $email = null;

    #[ORM\Column]
    #[Assert\NotBlank]
    #[Assert\Length(min: 8)]
    private ?string $password = null;

    #[ORM\Column]
    #[Groups(['default'])]
    private bool $isActive = true;

    #[ORM\Column]
    #[Groups(['default'])]
    private \DateTimeImmutable $createdAt;

    #[ORM\Column(nullable: true)]
    #[Groups(['default'])]
    private ?\DateTimeImmutable $updatedAt = null;

    public function __construct()
    {
        $this->id = Uuid::v4();
        $this->createdAt = new \DateTimeImmutable();
    }

    // Getters et setters...
    
    #[ORM\PreUpdate]
    public function setUpdatedAtValue(): void
    {
        $this->updatedAt = new \DateTimeImmutable();
    }
}
```

### 3. Conventions de nommage

#### Propriétés
- **camelCase** : `firstName`, `isActive`
- **Types nullable** : `?string $email = null`
- **Dates** : Utiliser `\DateTimeImmutable`

#### Relations
- **ManyToOne/OneToOne** : nom au singulier
- **OneToMany/ManyToMany** : nom au pluriel

```php
// ManyToOne
#[ORM\ManyToOne(targetEntity: Category::class)]
#[Groups(['category'])]
private ?Category $category = null;

// OneToMany
#[ORM\OneToMany(mappedBy: 'user', targetEntity: Order::class)]
#[Groups(['orders'])]
private Collection $orders;
```

## BACK-ENT-02 — Relations ManyToOne

```php
#[ORM\ManyToOne(targetEntity: Category::class, inversedBy: 'products')]
#[ORM\JoinColumn(nullable: false)]
#[Groups(['category'])]
private ?Category $category = null;

public function getCategory(): ?Category
{
    return $this->category;
}

public function setCategory(?Category $category): static
{
    $this->category = $category;
    return $this;
}
```

## BACK-ENT-03 — Relations OneToMany

```php
use Doctrine\Common\Collections\ArrayCollection;
use Doctrine\Common\Collections\Collection;

#[ORM\OneToMany(mappedBy: 'category', targetEntity: Product::class)]
#[Groups(['products'])]
private Collection $products;

public function __construct()
{
    $this->products = new ArrayCollection();
}

/**
 * @return Collection<int, Product>
 */
public function getProducts(): Collection
{
    return $this->products;
}

public function addProduct(Product $product): static
{
    if (!$this->products->contains($product)) {
        $this->products->add($product);
        $product->setCategory($this);
    }
    return $this;
}

public function removeProduct(Product $product): static
{
    if ($this->products->removeElement($product)) {
        if ($product->getCategory() === $this) {
            $product->setCategory(null);
        }
    }
    return $this;
}
```

## BACK-ENT-04 — Relations ManyToMany

```php
#[ORM\ManyToMany(targetEntity: Tag::class)]
#[ORM\JoinTable(name: 'product_tags')]
#[Groups(['tags'])]
private Collection $tags;

public function __construct()
{
    $this->tags = new ArrayCollection();
}

/**
 * @return Collection<int, Tag>
 */
public function getTags(): Collection
{
    return $this->tags;
}

public function addTag(Tag $tag): static
{
    if (!$this->tags->contains($tag)) {
        $this->tags->add($tag);
    }
    return $this;
}

public function removeTag(Tag $tag): static
{
    $this->tags->removeElement($tag);
    return $this;
}
```

## BACK-ENT-05 — Groupes de sérialisation

### Conventions
- `default` : Attributs simples (id, nom, email, etc.)
- `{entity_name}` : Pour relations ManyToOne/OneToOne
- `{entity_name_plural}` : Pour relations OneToMany/ManyToMany

```php
#[Groups(['default'])]
private ?string $name = null;

#[Groups(['user'])]  // Relation to User
private ?User $owner = null;

#[Groups(['products'])]  // Product collection
private Collection $products;
```

## BACK-ENT-06 — Contraintes de validation de base

```php
use Symfony\Component\Validator\Constraints as Assert;

#[Assert\NotBlank]
#[Assert\Length(max: 255)]
private ?string $name = null;

#[Assert\Email]
#[Assert\NotBlank]
private ?string $email = null;

#[Assert\Range(min: 0, max: 999999.99)]
private ?float $price = null;

#[Assert\Choice(choices: ['pending', 'completed', 'cancelled'])]
private ?string $status = null;
```

## BACK-ENT-07 — Validation personnalisée

```php
use Symfony\Component\Validator\Constraints as Assert;

#[Assert\Callback]
public function validate(\Symfony\Component\Validator\Context\ExecutionContextInterface $context): void
{
    if ($this->startDate && $this->endDate && $this->startDate > $this->endDate) {
        $context->buildViolation('End date must be after start date.')
            ->atPath('endDate')
            ->addViolation();
    }
}
```

## BACK-ENT-08 — Index et contraintes de base de données

```php
#[ORM\Entity]
#[ORM\Table(name: 'users')]
#[ORM\Index(columns: ['email'], name: 'user_email_idx')]
#[ORM\Index(columns: ['created_at'], name: 'user_created_idx')]
#[ORM\UniqueConstraint(columns: ['email'], name: 'user_email_unique')]
class User
{
    // ...
}
```

## BACK-ENT-09 — Lifecycle Callbacks

```php
use Doctrine\ORM\Mapping as ORM;

#[ORM\HasLifecycleCallbacks]
class User
{
    #[ORM\PrePersist]
    public function setCreatedAtValue(): void
    {
        if ($this->createdAt === null) {
            $this->createdAt = new \DateTimeImmutable();
        }
    }

    #[ORM\PreUpdate]
    public function setUpdatedAtValue(): void
    {
        $this->updatedAt = new \DateTimeImmutable();
    }

    #[ORM\PrePersist]
    #[ORM\PreUpdate]
    public function generateSlug(): void
    {
        if ($this->slug === null) {
            $this->slug = strtolower(trim(preg_replace('/[^A-Za-z0-9-]+/', '-', $this->name)));
        }
    }
}
```

## BACK-ENT-10 — Exemple complet : Entité Product

```php
<?php

namespace App\Entity;

use App\Repository\ProductRepository;
use Doctrine\Common\Collections\ArrayCollection;
use Doctrine\Common\Collections\Collection;
use Doctrine\DBAL\Types\Types;
use Doctrine\ORM\Mapping as ORM;
use Symfony\Component\Serializer\Annotation\Groups;
use Symfony\Component\Validator\Constraints as Assert;
use Symfony\Component\Uid\Uuid;

#[ORM\Entity(repositoryClass: ProductRepository::class)]
#[ORM\Table(name: 'products')]
#[ORM\Index(columns: ['name'], name: 'product_name_idx')]
#[ORM\Index(columns: ['price'], name: 'product_price_idx')]
#[ORM\HasLifecycleCallbacks]
class Product
{
    #[ORM\Id]
    #[ORM\Column(type: 'uuid', unique: true)]
    #[Groups(['default'])]
    private ?Uuid $id = null;

    #[ORM\Column(length: 255)]
    #[Assert\NotBlank]
    #[Assert\Length(max: 255)]
    #[Groups(['default'])]
    private ?string $name = null;

    #[ORM\Column(type: Types::TEXT, nullable: true)]
    #[Groups(['default'])]
    private ?string $description = null;

    #[ORM\Column(type: Types::DECIMAL, precision: 10, scale: 2)]
    #[Assert\NotNull]
    #[Assert\Range(min: 0, max: 999999.99)]
    #[Groups(['default'])]
    private ?string $price = null;

    #[ORM\Column]
    #[Groups(['default'])]
    private bool $isActive = true;

    #[ORM\ManyToOne(targetEntity: Category::class, inversedBy: 'products')]
    #[ORM\JoinColumn(nullable: false)]
    #[Assert\NotNull]
    #[Groups(['category'])]
    private ?Category $category = null;

    #[ORM\ManyToMany(targetEntity: Tag::class)]
    #[ORM\JoinTable(name: 'product_tags')]
    #[Groups(['tags'])]
    private Collection $tags;

    #[ORM\Column]
    #[Groups(['default'])]
    private \DateTimeImmutable $createdAt;

    #[ORM\Column(nullable: true)]
    #[Groups(['default'])]
    private ?\DateTimeImmutable $updatedAt = null;

    public function __construct()
    {
        $this->id = Uuid::v4();
        $this->createdAt = new \DateTimeImmutable();
        $this->tags = new ArrayCollection();
    }

    // Getters et setters...

    #[ORM\PreUpdate]
    public function setUpdatedAtValue(): void
    {
        $this->updatedAt = new \DateTimeImmutable();
    }
}
```

## BACK-ENT-11 — Après création de l'entité

### 1. Générer la migration

```bash
php bin/console make:migration
```

### 2. Vérifier la migration générée

```php
// migrations/VersionXXXX.php
public function up(Schema $schema): void
{
    $this->addSql('CREATE TABLE products (...)');
}
```

### 3. Exécuter la migration

```bash
php bin/console doctrine:migrations:migrate
```

### 4. Créer des fixtures (optionnel)

```bash
php bin/console make:fixtures ProductFixtures
```

## BACK-ENT-12 — Utiliser les UUIDs comme clés primaires

Utiliser UUIDs comme clés primaires. Ne pas utiliser l'auto-increment pour les IDs en API.

## BACK-ENT-13 — Indexer les colonnes de recherche fréquente

Ajouter des index sur les colonnes de recherche fréquente via `#[ORM\Index]` sur la classe.

## BACK-ENT-14 — Utiliser DateTimeImmutable pour les dates

Utiliser `DateTimeImmutable` pour toutes les propriétés de type date.

## BACK-ENT-15 — Définir des groupes de sérialisation cohérents

Définir des groupes de sérialisation cohérents : `default` pour les attributs simples, `{entity_name}` pour les relations ManyToOne/OneToOne, `{entity_name_plural}` pour les relations OneToMany/ManyToMany.

## BACK-ENT-16 — Ajouter des contraintes de validation appropriées

Ajouter des contraintes de validation appropriées sur chaque propriété.

## BACK-ENT-17 — Ne pas exposer de propriétés publiques

Éviter les propriétés publiques. Toujours utiliser des getters/setters.

## BACK-ENT-18 — Définir un propriétaire pour les relations bidirectionnelles

Éviter les relations bidirectionnelles sans propriétaire défini. Toujours spécifier `inversedBy` et `mappedBy`.

## BACK-ENT-19 — Réfléchir avant d'utiliser cascade persist/remove

Éviter cascade persist/remove sans réflexion. Évaluer l'impact sur les données liées.

## BACK-ENT-20 — Séparer la logique métier de l'entité

Éviter de mélanger logique métier et entité. La logique métier appartient aux services.

## Prochaines Étapes

1. **Base de données** : Consulter [Base de Données et Données de Test](database-setup.md) pour plus de détails sur la migration et les fixtures
2. **Repository** : Voir [Créer un Repository](create-repository.md) pour créer le repository de l'entité
