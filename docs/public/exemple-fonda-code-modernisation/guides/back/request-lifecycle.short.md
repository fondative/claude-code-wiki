# Cycle de Vie d'une Requête

## BACK-RLC-01 — Réception de la requête HTTP

Le router Symfony analyse l'URL, résout le controller et la méthode appropriés, et injecte les paramètres de route. Le controller déclare ses paramètres via des attributs `#[Route]` avec le DTO en signature de méthode.

## BACK-RLC-02 — Désérialisation et validation

Le DtoResolver désérialise automatiquement le body JSON, les query params et les fichiers uploadés vers le DTO correspondant, puis valide les contraintes déclarées. En cas d'échec, une `BadRequestException` est levée avec le détail des violations.

## BACK-RLC-03 — Traitement métier

Le Service orchestre la logique métier : validation des règles (unicité, permissions), appels au Repository pour la persistance via Doctrine ORM, et gestion des transactions. Le Repository centralise les requêtes, le filtrage et la pagination via `AbstractSearchableRepository`.

## BACK-RLC-04 — Transformation des données

Le Mapper applique une transformation unidirectionnelle DTO → Entity, en ne modifiant que les propriétés non-null pour supporter les mises à jour partielles. Des services peuvent être injectés dans le Mapper pour des transformations complexes (hashage, upload).

## BACK-RLC-05 — Sérialisation de la réponse

Le ControllerHelper sérialise l'Entity en JSON et applique le code HTTP approprié (`okResponse` → 200, `createdResponse` → 201, `noContentResponse` → 204). Il gère automatiquement la pagination pour les collections et l'expansion des relations via le paramètre `expand`.

## BACK-RLC-06 — Gestion des exceptions

L'ExceptionSubscriber centralise la conversion des exceptions en réponses JSON avec le code HTTP correct : `BadRequestException` → 400, `NotFoundException` → 404, `AuthenticationException` → 401, `InternalServerErrorException` → 500. Aucune gestion d'erreur n'est nécessaire dans les controllers.

## BACK-RLC-07 — Exemple concret : Mise à jour d'utilisateur

Un `PUT /api/users/{id}` traverse les 10 étapes du cycle : routing → désérialisation → validation métier (unicité email) → mapping DTO→Entity → flush → sérialisation JSON. Les erreurs (email existant, utilisateur introuvable, DTO invalide) sont capturées par l'ExceptionSubscriber et retournées en 400 ou 404.

## BACK-RLC-08 — Exemple avec recherche et pagination

Un `GET /api/users?filter[...]&orderBy[...]&page=2&expand=profile` est désérialisé en `SearchDto`, transmis au Repository qui applique les mappings de filtre/tri, retourne un `Paginator` Doctrine, et le ControllerHelper sérialise la collection paginée avec les relations expandées.
