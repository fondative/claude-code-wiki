# Créer un Controller

## BACK-CTL-01 — Structure d'un controller de base

Chaque controller étend `AbstractController` et injecte `ControllerHelper` et le `Service` métier via le constructeur. Les actions CRUD standards sont `search`, `show`, `create`, `update`, `delete`.

## BACK-CTL-02 — ControllerHelper - Gestion des réponses

Le `ControllerHelper` est le seul moyen de retourner des réponses. Il offre quatre méthodes : `okResponse()` (200), `okCollectionResponse()` (200 paginé), `createdResponse()` (201), `noContentResponse()` (204).

```php
return $this->controllerHelper->okResponse($user);
return $this->controllerHelper->okCollectionResponse($paginator);
return $this->controllerHelper->createdResponse($user);
return $this->controllerHelper->noContentResponse();
```

## BACK-CTL-03 — Paramètre expand

Le paramètre `?expand=relation1,relation2` est géré automatiquement par le `ControllerHelper`. Les groupes de sérialisation des entités doivent correspondre aux noms de relations passés dans le paramètre `expand`.

## BACK-CTL-04 — Filtrage et pagination avec SearchDto

`SearchDto` est injecté directement dans les actions `search`. Il parse automatiquement `filter[key]=value`, `orderBy[field]=direction`, `page` et `limit`. Les clés de filtres correspondent aux `fieldName` déclarés dans le Repository.

## BACK-CTL-05 — Controllers avec upload de fichiers

Pour l'upload, injecter un DTO implémentant `MultipartDto` (ex. `UploadAvatarDto`). Retourner la ressource mise à jour avec `okResponse()`.

## BACK-CTL-06 — Controllers avec création en lot avec BodyContentArrayDto

Pour les opérations bulk, injecter un DTO implémentant `BodyContentArrayDto`. Appeler `$dto->getList()` pour obtenir le tableau d'objets désérialisés. Retourner avec `createdResponse()`.

## BACK-CTL-07 — Controllers avec relations

Les ressources imbriquées (`/api/categories/{categoryId}/products`) reçoivent l'ID parent en paramètre de route et le transmettent au service. Les actions personnalisées (activate, deactivate) s'expriment en POST sur des routes explicites.

## BACK-CTL-08 — Pattern de réponse standardisé

Les réponses simples retournent l'objet directement. Les collections ont la structure `{ "data": [...], "meta": { "page", "count", "total" } }`. Le paramètre `expand` enrichit la réponse avec les relations demandées.

## BACK-CTL-09 — Conventions de routing : routes sans préfixe

Chaque route est déclarée en chemin complet sur la méthode. Aucun préfixe de route sur la classe controller.

```php
#[Route('/api/users', methods: ['GET'])]
#[Route('/api/users/{id}', methods: ['GET'])]
```

## BACK-CTL-10 — Conventions de routing : routes sans nom

Ne jamais utiliser le paramètre `name` dans l'attribut `#[Route]`. Les routes sont identifiées uniquement par leur chemin et leur méthode HTTP.

## BACK-CTL-11 — Conventions de routing : méthodes du controller

Les noms de méthodes suivent les conventions REST : `search`, `show`, `create`, `update`, `delete`. Les actions métier utilisent des noms explicites : `activate`, `deactivate`, `changePassword`.

## BACK-CTL-12 — Exemple complet avec conventions

Voir le fichier source pour le controller complet `UserController` incluant CRUD, upload d'avatar, changement de mot de passe et activation.

## BACK-CTL-13 — Conventions API REST : méthodes HTTP et status codes

GET liste → 200, GET ressource → 200, POST création → 201, PUT/PATCH → 200, DELETE → 204. Les actions métier POST retournent 200 si elles produisent une ressource, 204 sinon. Les opérations bulk POST → 201, DELETE → 204.

## BACK-CTL-14 — Bonnes pratiques d'architecture REST

Utiliser les méthodes HTTP selon leur sémantique. Routes RESTful cohérentes en `/api/resources/{id}`. Actions métier via POST sur routes explicites `/api/resources/{id}/action`.

## BACK-CTL-15 — Bonnes pratiques d'implémentation Controller

Toujours passer par le `ControllerHelper` pour les réponses. Injecter les dépendances via le constructeur. Utiliser les DTOs pour toutes les entrées. Déléguer toute logique métier au service.

## BACK-CTL-16 — Bonnes pratiques de conventions techniques

Pas de préfixes de route sur les classes. Pas de paramètre `name` dans les routes. Mettre à jour la spécification API après chaque modification.

## BACK-CTL-17 — À éviter dans les controllers

Ne pas faire de validation manuelle, de logique métier, de réponses JSON manuelles, ni d'accès direct à `Request`. Ne pas utiliser des status codes inappropriés ni des routes non-RESTful. Ne pas oublier de mettre à jour la spécification API.
