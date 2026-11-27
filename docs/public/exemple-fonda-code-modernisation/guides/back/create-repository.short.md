# Créer un Repository

## BACK-REP-01 — Méthode findWithCriteria()

Tous les repositories étendent `AbstractSearchableRepository` et héritent de `findWithCriteria()` pour le filtrage, tri et pagination. La méthode accepte `filter`, `orderBy`, `limit` et `offset`, et retourne un `Paginator`. Elle s'appuie sur `getFilterMapping()` et `getOrderMapping()` définis dans chaque repository.

## BACK-REP-02 — Structure de base

Étendre `AbstractSearchableRepository`, appeler `parent::__construct($registry, Entity::class)` et implémenter `getFilterMapping()` et `getOrderMapping()`. Ajouter le docblock `@extends AbstractSearchableRepository<Entity>`.

```php
class UserRepository extends AbstractSearchableRepository
{
    public function __construct(ManagerRegistry $registry)
    {
        parent::__construct($registry, User::class);
    }
    protected function getFilterMapping(): array { /* ... */ }
    protected function getOrderMapping(): array { /* ... */ }
}
```

## BACK-REP-03 — Filtres de base dans getFilterMapping()

Chaque entrée mappe une clé URL à un champ d'entité avec un opérateur et une transformation optionnelle. Utiliser `=` pour les correspondances exactes, `LIKE` + `wrap_percent` pour les recherches partielles, et les transforms `boolean`, `datetime`, `float`, `integer`, `uuid` selon le type.

```php
'name'         => ['field' => 'name', 'operator' => 'LIKE', 'transform' => 'wrap_percent'],
'isActive'     => ['field' => 'isActive', 'operator' => '=', 'transform' => 'boolean'],
'createdAfter' => ['field' => 'createdAt', 'operator' => '>=', 'transform' => 'datetime'],
```

## BACK-REP-04 — Filtres avec relations

Ajouter une clé `join` avec `alias` et `field` pour filtrer sur une relation. Le même alias est réutilisé si plusieurs filtres portent sur la même relation.

```php
'category.name' => [
    'field' => 'name', 'operator' => 'LIKE', 'transform' => 'wrap_percent',
    'join' => ['alias' => 'cat', 'field' => 'category']
],
```

## BACK-REP-05 — Filtres avec opérateur IN

Utiliser l'opérateur `IN` pour accepter plusieurs valeurs (tableau). Combiner avec `transform: uuid` pour des listes d'identifiants.

```php
'statuses'    => ['field' => 'status', 'operator' => 'IN'],
'categoryIds' => ['field' => 'id', 'operator' => 'IN', 'transform' => 'uuid',
                  'join' => ['alias' => 'cat', 'field' => 'category']],
```

## BACK-REP-06 — Tri simple dans getOrderMapping()

Mapper les clés de tri URL aux noms de propriétés d'entité. La valeur est une simple chaîne pour les champs directs.

```php
protected function getOrderMapping(): array
{
    return ['name' => 'name', 'price' => 'price', 'createdAt' => 'createdAt'];
}
```

## BACK-REP-07 — Tri avec relations

Pour trier sur un champ de relation, utiliser un tableau avec `field` et `join` identique à la syntaxe des filtres avec relations.

```php
'category.name' => ['field' => 'name', 'join' => ['alias' => 'cat', 'field' => 'category']],
```

## BACK-REP-08 — Requêtes personnalisées

Ajouter des méthodes métier spécifiques en complément de `findWithCriteria()` pour les cas non couverts par le filtrage générique. Utiliser `createQueryBuilder()` pour les requêtes complexes.

## BACK-REP-09 — Exemple complet avec relations

Voir `create-repository.md` pour l'exemple `ProductRepository` combinant filtres de base, relations, opérateur IN et méthodes personnalisées.

## BACK-REP-10 — Repository avec interfaces spécialisées

Implémenter des interfaces Symfony supplémentaires (ex. `PasswordUpgraderInterface`) directement sur le repository lorsque l'entité le nécessite. Utiliser `getEntityManager()->persist()` et `flush()` dans ces méthodes.

## BACK-REP-11 — Nommage descriptif des filtres

Nommer les filtres selon leur sémantique métier (`createdAfter`, `maxPrice`) et non de façon générique (`date1`, `filter1`). La clé est celle utilisée dans l'URL : `filter[createdAfter]=2024-01-01`.

## BACK-REP-12 — Méthodes métier spécifiques

Exposer des méthodes à nom métier explicite (`findByEmail`, `emailExists`, `findActiveUsers`) plutôt que de surcharger `findWithCriteria` pour tous les cas. Réserver les QueryBuilders aux requêtes réellement complexes.
