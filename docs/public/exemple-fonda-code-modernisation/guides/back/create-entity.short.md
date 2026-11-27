# Créer une Entité

## BACK-ENT-01 — Étapes de création

Générer l'entité avec `php bin/console make:entity`. Définir les propriétés en camelCase avec types nullable. Initialiser l'UUID et `createdAt` dans le constructeur. Utiliser `#[ORM\HasLifecycleCallbacks]` pour automatiser `updatedAt`.

## BACK-ENT-02 — Relations ManyToOne

Nommer la propriété au singulier. Utiliser `inversedBy` pour la relation bidirectionnelle. Spécifier `nullable: false` sur `JoinColumn` si la relation est obligatoire.

```php
#[ORM\ManyToOne(targetEntity: Category::class, inversedBy: 'products')]
#[ORM\JoinColumn(nullable: false)]
#[Groups(['category'])]
private ?Category $category = null;
```

## BACK-ENT-03 — Relations OneToMany

Nommer la propriété au pluriel. Initialiser la collection avec `new ArrayCollection()` dans le constructeur. Implémenter `add{Entity}` et `remove{Entity}` avec vérification de contenance.

## BACK-ENT-04 — Relations ManyToMany

Nommer la propriété au pluriel. Définir `JoinTable` avec un nom explicite. Initialiser avec `new ArrayCollection()` dans le constructeur.

```php
#[ORM\ManyToMany(targetEntity: Tag::class)]
#[ORM\JoinTable(name: 'product_tags')]
#[Groups(['tags'])]
private Collection $tags;
```

## BACK-ENT-05 — Groupes de sérialisation

Utiliser `default` pour les attributs simples, `{entity_name}` pour les relations ManyToOne/OneToOne, `{entity_name_plural}` pour les relations OneToMany/ManyToMany. Ne jamais exposer le mot de passe dans un groupe.

## BACK-ENT-06 — Contraintes de validation de base

Annoter chaque propriété avec les contraintes Symfony Validator : `#[Assert\NotBlank]`, `#[Assert\Email]`, `#[Assert\Length]`, `#[Assert\Range]`, `#[Assert\Choice]`. Combiner plusieurs contraintes sur une même propriété si nécessaire.

## BACK-ENT-07 — Validation personnalisée

Utiliser `#[Assert\Callback]` pour les validations multi-champs (ex. cohérence de dates). La méthode reçoit un `ExecutionContextInterface` et appelle `buildViolation()->atPath()->addViolation()`.

## BACK-ENT-08 — Index et contraintes de base de données

Déclarer `#[ORM\Index]` et `#[ORM\UniqueConstraint]` directement sur la classe pour les colonnes fréquemment recherchées ou devant être uniques.

```php
#[ORM\Index(columns: ['email'], name: 'user_email_idx')]
#[ORM\UniqueConstraint(columns: ['email'], name: 'user_email_unique')]
```

## BACK-ENT-09 — Lifecycle Callbacks

Utiliser `#[ORM\PrePersist]` pour initialiser `createdAt` et `#[ORM\PreUpdate]` pour mettre à jour `updatedAt`. Annoter la classe avec `#[ORM\HasLifecycleCallbacks]`.

## BACK-ENT-10 — Exemple complet : Entité Product

Voir le fichier complet `create-entity.md` pour l'exemple de l'entité `Product` avec UUID, relations, groupes de sérialisation et lifecycle callbacks.

## BACK-ENT-11 — Après création de l'entité

Générer la migration avec `php bin/console make:migration`, vérifier le SQL généré, puis appliquer avec `php bin/console doctrine:migrations:migrate`. Créer des fixtures si nécessaire avec `make:fixtures`.

## BACK-ENT-12 — Utiliser les UUIDs comme clés primaires

Toujours utiliser `Uuid::v4()` comme clé primaire dans les APIs. Ne pas utiliser l'auto-increment qui expose des informations sur le volume de données.

## BACK-ENT-13 — Indexer les colonnes de recherche fréquente

Ajouter `#[ORM\Index]` sur toute colonne utilisée dans des `WHERE`, `ORDER BY` ou `JOIN` fréquents pour maintenir les performances.

## BACK-ENT-14 — Utiliser DateTimeImmutable pour les dates

Déclarer toutes les propriétés de type date en `\DateTimeImmutable` pour éviter les mutations accidentelles.

## BACK-ENT-15 — Définir des groupes de sérialisation cohérents

Appliquer la convention `default` / `{entity_name}` / `{entity_name_plural}` de façon uniforme sur toutes les entités du projet.

## BACK-ENT-16 — Ajouter des contraintes de validation appropriées

Chaque propriété exposée en API doit porter ses contraintes de validation Symfony pour garantir l'intégrité des données avant persistance.

## BACK-ENT-17 — Ne pas exposer de propriétés publiques

Toutes les propriétés doivent être `private`. Exposer uniquement via des getters/setters typés.

## BACK-ENT-18 — Définir un propriétaire pour les relations bidirectionnelles

Toujours préciser `inversedBy` côté propriétaire et `mappedBy` côté inverse pour éviter les incohérences de persistance.

## BACK-ENT-19 — Réfléchir avant d'utiliser cascade persist/remove

N'activer `cascade: ['persist']` ou `cascade: ['remove']` qu'après avoir évalué l'impact sur les données liées et les performances.

## BACK-ENT-20 — Séparer la logique métier de l'entité

L'entité ne contient que des données et des lifecycle callbacks. Toute logique métier (validation domaine, calculs) appartient aux services ou aux mappers.
