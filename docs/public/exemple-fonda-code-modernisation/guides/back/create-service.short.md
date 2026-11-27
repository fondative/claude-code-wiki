# Créer un Service

## BACK-SVC-01 — Structure de base

Un Service est une classe PHP dans `App\Service` recevant ses dépendances par constructeur. Il orchestre Repository, Mapper et EntityManager pour exécuter la logique métier.

```php
class UserService
{
    public function __construct(
        private EntityManagerInterface $entityManager,
        private UserRepository $userRepository,
        private UserMapper $userMapper
    ) {}
}
```

## BACK-SVC-02 — Injection de dépendances : dépendances standard

Les trois dépendances de base sont `EntityManagerInterface`, le Repository et le Mapper de l'entité. Ces trois injectables couvrent la majorité des cas d'usage CRUD.

## BACK-SVC-03 — Injection de dépendances : dépendances supplémentaires selon les besoins

Ajoutez `EventDispatcherInterface`, `LoggerInterface` ou `ValidatorInterface` uniquement si la méthode en a besoin. Ne pas les injecter par défaut.

## BACK-SVC-04 — Opérations CRUD : création d'entité

Valider les règles métier avant de persister, puis déléguer le mapping au Mapper. Appeler `persist()` + `flush()` et retourner l'entité.

```php
$user = new User();
$this->userMapper->mapCreateUserDtoToUser($createUserDto, $user);
$this->entityManager->persist($user);
$this->entityManager->flush();
```

## BACK-SVC-05 — Opérations CRUD : lecture d'entité

Toujours vérifier l'existence de l'entité et lancer `NotFoundException` si absente. Ne jamais retourner `null` depuis un Service.

```php
$user = $this->userRepository->find($id);
if (!$user) {
    throw new NotFoundException('user_not_found', 'User not found');
}
```

## BACK-SVC-06 — Opérations CRUD : mise à jour d'entité

Récupérer l'entité via `findUser()` (qui gère déjà le 404), appliquer les validations métier sur les changements, puis déléguer au Mapper avant `flush()`.

## BACK-SVC-07 — Opérations CRUD : suppression d'entité

Vérifier les contraintes métier avant la suppression (ex. commandes actives). Lancer une `DomainException` si la suppression est interdite, sinon `remove()` + `flush()`.

## BACK-SVC-08 — Service avec recherche avancée

Déléguer entièrement la construction de requête au Repository via `findWithCriteria()`. Le Service passe les critères du `SearchDto` sans reformater les données.

```php
public function searchProducts(SearchDto $searchDto): Paginator
{
    return $this->productRepository->findWithCriteria(
        $searchDto->getFilter(), $searchDto->getOrderBy(),
        $searchDto->getLimit(), $searchDto->getOffset()
    );
}
```

## BACK-SVC-09 — Gestion des exceptions métier : validation de données

Contrôler l'état de l'entité avant toute mutation. Chaque état invalide lève une `DomainException` avec un code d'erreur spécifique avant toute modification.

## BACK-SVC-10 — Gestion des exceptions métier : validation de règles métier complexes

Pour les opérations multi-entités, valider chaque contrainte séparément avec un code d'erreur distinct. Les vérifications précèdent toujours les mutations.

## BACK-SVC-11 — Service avec relations

Récupérer les entités liées via leurs Services respectifs. Valider la compatibilité avant d'établir la relation, puis `flush()`.

## BACK-SVC-12 — Service avec événements

Dispatcher l'événement après le `flush()` pour garantir la cohérence de la base. L'`EventDispatcherInterface` est injecté dans le constructeur.

## BACK-SVC-13 — Service avec logging

Logger les actions significatives (démarrage, résultat, erreur) avec le contexte minimal (`userId`, etc.). Les warnings précèdent les exceptions levées.

## BACK-SVC-14 — Service avec transactions

Utiliser `$entityManager->transactional()` pour les opérations multi-entités devant être atomiques. Le rollback est automatique en cas d'exception.

```php
return $this->entityManager->transactional(function () use ($productId, $newOwnerId) {
    // toutes les mutations ici
});
```

## BACK-SVC-15 — Bonne pratique : séparation des responsabilités

Le Service ne fait jamais de mapping direct (pas de `setEmail()`, `setFirstName()`). Tout mapping passe par le Mapper dédié.

## BACK-SVC-16 — Bonne pratique : gestion d'erreur appropriée

Utiliser `NotFoundException` pour les entités absentes, `DomainException` pour les violations métier. Ne jamais lancer `\Exception` générique.

## BACK-SVC-17 — Bonne pratique : méthodes de service focalisées

Une méthode = une responsabilité. Éviter les méthodes génériques comme `handleUser(string $action, array $data)`. Préférer `createUser()`, `updateUser()`, `deleteUser()`.

## BACK-SVC-18 — Bonne pratique : validation avant action

Toutes les validations métier s'effectuent en tête de méthode, avant toute mutation de l'entité ou appel à la base de données.
