# Créer un DTO

## BACK-DTO-01 — QueryDto - Paramètres de query string

Implémenter `QueryDto` pour les requêtes GET dont les paramètres viennent de l'URL. Chaque propriété publique correspond à un paramètre de query string, avec des contraintes `#[Assert\*]` directement sur la propriété.

## BACK-DTO-02 — SearchDto - Recherche et pagination

Utiliser directement la classe `SearchDto` de base sans l'étendre. Elle gère automatiquement `filter[key]=value`, `orderBy[field]=direction`, `page`, `limit` et `offset`. Les clés correspondent aux `fieldName` du Repository.

## BACK-DTO-03 — BodyContentDto - Données JSON du body

Implémenter `BodyContentDto` pour les requêtes POST, PUT, PATCH avec du contenu JSON. Le `DtoResolver` désérialise automatiquement le body JSON vers les propriétés publiques.

```php
class CreateUserDto implements BodyContentDto
{
    #[Assert\NotBlank]
    #[Assert\Email]
    public ?string $email = null;

    #[Assert\Length(min: 8)]
    public ?string $password = null;
}
```

## BACK-DTO-04 — BodyContentArrayDto - Tableaux d'objets JSON

Implémenter `BodyContentArrayDto` pour traiter un tableau d'objets JSON en bulk. Déclarer `getClassname()` pour indiquer le type d'item, et `getList()` / `setList()` pour accéder au tableau.

## BACK-DTO-05 — MultipartDto - Upload de fichiers

Implémenter `MultipartDto` pour les requêtes `multipart/form-data`. Les fichiers uploadés sont typés `UploadedFile` et validés avec `#[Assert\File]`.

## BACK-DTO-06 — Propriétés nullables obligatoires

Toutes les propriétés doivent être déclarées `?type` avec valeur par défaut `null`. Une propriété non nullable provoque une erreur lors de la désérialisation si le champ est absent du payload.

```php
// CORRECT
public ?string $email = null;

// INCORRECT - Risk of uninitialized error
public string $email;
```

## BACK-DTO-07 — Méthodes de transformation

Ajouter des méthodes de transformation pour convertir les données brutes (ex. string → DateTimeImmutable). Ces méthodes encapsulent la logique de conversion sans alourdir le service.

## BACK-DTO-08 — Validation conditionnelle avec Callback

Utiliser `#[Assert\Callback]` pour exprimer des règles de validation inter-champs. La méthode annotée reçoit un `ExecutionContextInterface` et ajoute des violations via `buildViolation()`.

## BACK-DTO-09 — Validation de collections

Pour valider un tableau d'objets imbriqués, combiner `#[Assert\Valid]` (valide chaque élément) et `#[Assert\Count]` (contrôle le nombre d'éléments). Chaque item est lui-même un DTO avec ses propres contraintes.

## BACK-DTO-10 — Utilisation dans les controllers

Les DTOs sont injectés directement en paramètre des actions de controller. Le `DtoResolver` gère la désérialisation et la validation avant l'appel de la méthode.

## BACK-DTO-11 — DTO de création complète

Un DTO de création implémente `BodyContentDto` et déclare toutes les propriétés avec les contraintes `#[Assert\NotBlank]` sur les champs obligatoires. Les champs optionnels restent nullables sans contrainte `NotBlank`.

## BACK-DTO-12 — DTO de mise à jour partielle

Un DTO de mise à jour implémente `BodyContentDto` comme le DTO de création, mais sans contraintes `NotBlank`. Toutes les propriétés sont optionnelles pour supporter les mises à jour partielles.

## BACK-DTO-13 — DTO de requête GET avec ID

Implémenter `QueryDto` pour les GET paramétrés. Les champs de sélection de vue ou de comportement (`$view`, `$includeInactive`) ont des valeurs par défaut explicites.

## BACK-DTO-14 — Organisation des DTOs

Les DTOs sont organisés sous `src/Dto/` dans des sous-dossiers par domaine fonctionnel (`User/`, `Auth/`, `Product/`, `Order/`). Les interfaces de base (`BodyContentDto`, `QueryDto`, etc.) et `SearchDto` restent à la racine de `Dto/`.

## BACK-DTO-15 — À faire dans les DTOs

Toujours déclarer les propriétés nullables avec `null` par défaut. Utiliser l'interface appropriée selon le type de requête. Ajouter des contraintes précises. Créer des méthodes de transformation pour les types complexes. Utiliser `SearchDto` directement sans l'étendre.

## BACK-DTO-16 — À éviter dans les DTOs

Ne pas créer de propriétés non nullables. Ne pas faire de validation manuelle dans les controllers. Ne pas créer de DTOs de réponse (utiliser les entités avec `ControllerHelper`). Ne pas utiliser le pattern Factory (désérialisation automatique). Ne pas mélanger plusieurs interfaces sur un même DTO.
