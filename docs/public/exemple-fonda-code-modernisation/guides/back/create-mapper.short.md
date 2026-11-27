# Créer un Mapper

## BACK-MAP-01 — Localisation et structure

Placer les Mappers dans `src/Mapper/` et les nommer `{Entity}Mapper`. Injecter les services nécessaires via le constructeur. Le Mapper est un service Symfony standard auto-câblé.

## BACK-MAP-02 — Convention de nommage des méthodes

Suivre le pattern `map{DtoName}To{Entity}` pour toutes les méthodes publiques. Ce nommage rend explicite la source et la destination de la transformation.

```php
public function mapRegisterDtoToUser(RegisterDto $dto, User $user): User
public function mapUpdateUserDtoToUser(UpdateUserDto $dto, User $user): User
```

## BACK-MAP-03 — Exemple complet de méthodes de mapping

Voir `create-mapper.md` pour l'exemple complet du `UserMapper` avec `mapRegisterDtoToUser` (hashage mot de passe, token d'activation) et `mapUpdateUserDtoToUser` (propriétés nullables).

## BACK-MAP-04 — Injection de dépendances

Injecter tout service requis par les transformations : `UserPasswordHasherInterface`, `SluggerInterface`, `FileManagerInterface`, repositories. Ne pas injecter l'`EntityManager` — la persistance appartient au service.

## BACK-MAP-05 — Gestion des propriétés nullables

Pour les DTOs de mise à jour partiels, tester `!== null` avant chaque assignation pour ne pas écraser les valeurs existantes avec `null`.

```php
if ($dto->name !== null) {
    $product->setName($dto->name);
    $product->setSlug($this->slugger->slug($dto->name));
}
```

## BACK-MAP-06 — Gestion des relations ManyToOne

Résoudre l'entité liée via son repository à partir de l'ID fourni dans le DTO. Lever une `NotFoundException` si l'entité n'existe pas.

```php
$product = $this->productRepository->find($dto->productId);
if (!$product) {
    throw new NotFoundException('product_not_found', 'Product not found');
}
$order->setProduct($product);
```

## BACK-MAP-07 — Gestion des relations OneToMany/ManyToMany

Appeler `clear()` sur la collection avant de la repeupler pour garantir la cohérence. Itérer sur les IDs du DTO et lever une `NotFoundException` pour chaque ID invalide.

## BACK-MAP-08 — Utilisation dans les services

Instancier l'entité dans le service, la passer au mapper, puis persister. Le mapper ne touche jamais à l'`EntityManager`.

```php
$user = new User();
$this->userMapper->mapRegisterDtoToUser($registerDto, $user);
$this->entityManager->persist($user);
$this->entityManager->flush();
```

## BACK-MAP-09 — Séparation des responsabilités

Le mapper ne contient que de la transformation de données. Aucune validation métier (unicité email, règles domaine) ne doit s'y trouver — ces vérifications appartiennent au service appelant.

## BACK-MAP-10 — Méthodes privées utilitaires

Extraire les opérations réutilisables (hashage, génération de token) en méthodes `private` pour éviter la duplication et clarifier les méthodes publiques.

## BACK-MAP-11 — Retourner l'entité modifiée

Toujours déclarer le type de retour `Entity` et retourner `$entity` en fin de méthode. Ne jamais déclarer `void`. Cela permet le chaînage et clarifie l'intention.
