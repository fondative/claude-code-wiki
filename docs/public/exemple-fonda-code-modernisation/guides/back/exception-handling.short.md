# Exception Handling

## BACK-EXC-01 — Architecture : composants principaux

Le système repose sur trois éléments : `ExceptionInterface` (contrat commun), `ExceptionSubscriber` (gestionnaire centralisé), et les classes d'exceptions dans `src/Exception/`. Toute exception personnalisée implémente `ExceptionInterface`.

## BACK-EXC-02 — Architecture : interface ExceptionInterface

`ExceptionInterface` étend `\Throwable` et expose `getErrorType()`, `getErrorCode()`, `getHttpStatusCode()`, `getDetails()` et `getSeverity()`. Ces méthodes permettent au subscriber de formater la réponse JSON uniformément.

## BACK-EXC-03 — Architecture : ErrorMessages — centralisation des messages

La classe `ErrorMessages` mappe les codes d'erreur (`user_not_found`, `invalid_credentials`) vers leurs messages lisibles. Ne pas écrire les messages directement dans le `throw` ; utiliser un code descriptif.

## BACK-EXC-04 — Fonctionnement du traitement des exceptions

L'`ExceptionSubscriber` écoute `KernelEvents::EXCEPTION` et `ConsoleEvents::ERROR`. Il encapsule les exceptions non-personnalisées dans `InternalException`, résout les messages via `ErrorMessages`, formate la réponse JSON et logue avec le niveau adapté.

## BACK-EXC-05 — Flux de traitement des exceptions

Le Service lance une exception avec un code et des détails optionnels. Le Subscriber capture, résout le message, et produit la réponse JSON avec le bon code HTTP. Aucune gestion manuelle dans le Controller n'est nécessaire.

```php
throw new NotFoundException('user_not_found', ['user_id' => 123456]);
// → JSON 404 : { "type": "not_found_error", "code": "user_not_found", ... }
```

## BACK-EXC-06 — Type d'exception : AuthenticationException

HTTP 401. Gravité DEBUG (non loggé en production). À utiliser pour les identifiants invalides, tokens expirés. Passer des détails comme `expired_at` ou `attempted_email`.

## BACK-EXC-07 — Type d'exception : BadRequestException

HTTP 400. Gravité NOTICE. Pour les données de requête malformées ou les erreurs de validation technique (format JSON invalide, content-type incorrect).

## BACK-EXC-08 — Type d'exception : DomainException

HTTP 422. Gravité NOTICE. Pour toute violation de règle métier : solde insuffisant, limite dépassée, transition d'état invalide. C'est l'exception la plus courante dans la couche Service.

## BACK-EXC-09 — Type d'exception : ConflictException

HTTP 409. Gravité NOTICE. Pour les ressources dupliquées (email déjà existant) ou les conflits de version en mise à jour concurrente.

## BACK-EXC-10 — Type d'exception : ForbiddenException

HTTP 403. Gravité ERROR. Pour les accès refusés par manque de permission. Inclure `required_role` et `user_role` dans les détails pour faciliter le diagnostic.

## BACK-EXC-11 — Type d'exception : NotFoundException

HTTP 404. Gravité NOTICE. Pour toute entité absente de la base. Toujours inclure l'identifiant recherché dans les détails (`user_id`, `category_id`, etc.).

## BACK-EXC-12 — Type d'exception : ValidationException

HTTP 422. Gravité NOTICE. Lancée automatiquement par le `DtoResolver` lors de la validation DTO. Ne pas la lancer manuellement sauf pour des validations personnalisées. La réponse inclut automatiquement les violations détaillées.

## BACK-EXC-13 — Type d'exception : InternalException

HTTP 500. Gravité ERROR. Encapsule automatiquement toutes les exceptions non-personnalisées. Ne lancer manuellement que pour des erreurs système explicites (`database_error`, etc.).

## BACK-EXC-14 — Format de réponse des exceptions

Toutes les exceptions produisent `{ "type", "code", "message" }`. Les détails optionnels ajoutent une clé `"details"`. `ValidationException` ajoute automatiquement `"details.violations"` avec les champs et messages d'erreur.

## BACK-EXC-15 — ExceptionSubscriber : événements gérés

Le Subscriber enregistre trois listeners sur `KernelEvents::EXCEPTION` (priorités -10, 0, 10) pour l'encapsulation interne, le formatage JSON et le logging. Il écoute aussi `ConsoleEvents::ERROR` pour le logging en mode console.

## BACK-EXC-16 — ExceptionSubscriber : gestion des exceptions internes

Les exceptions `SecurityExceptionInterface` et `HttpExceptionInterface` ne sont pas encapsulées. Toute autre exception non-personnalisée est wrappée dans `InternalException` pour garantir une réponse JSON cohérente.

## BACK-EXC-17 — Utilisation dans les services : sélection d'exception appropriée

Choisir le type le plus spécifique : `NotFoundException` pour les entités absentes, `DomainException` pour les règles métier, `ConflictException` pour les doublons. Ne jamais utiliser `\Exception` générique.

## BACK-EXC-18 — Utilisation dans les services : usage dans la couche service

Toutes les exceptions sont lancées depuis la couche Service, jamais depuis le Controller. Le Controller se contente d'appeler le Service et de retourner la réponse ; le Subscriber gère le reste.

## BACK-EXC-19 — Bonne pratique : codes d'erreur

Les codes sont en `snake_case` et décrivent précisément l'erreur (`invalid_email_format`, `email_already_exists`). Éviter les codes génériques comme `error1` ou `auth_fail`.

## BACK-EXC-20 — Bonne pratique : messages d'erreur

Ne pas écrire les messages dans le `throw` ; ils sont résolus automatiquement depuis `ErrorMessages`. Concentrer l'effort sur des détails contextuels utiles au debugging (`user_id`, `current_balance`, etc.).

## BACK-EXC-21 — Bonne pratique : éviter Try-Catch

Ne pas entourer les appels Service de try-catch dans les Controllers. L'`ExceptionSubscriber` traite tout automatiquement, y compris `ValidationException`. Un try-catch dans un Controller est un anti-pattern.

## BACK-EXC-22 — Bonne pratique : validation DTO automatique

Le `DtoResolver` valide automatiquement le DTO avant d'appeler le Controller. Ne pas appeler `$validator->validate()` manuellement ; cela duplique une vérification déjà faite.

## BACK-EXC-23 — Comportement de logging : niveaux par type d'exception

`AuthenticationException` → DEBUG, `ForbiddenException` et `InternalException` → ERROR, tous les autres → NOTICE. Le niveau est défini par `getSeverity()` sur chaque classe d'exception.

## BACK-EXC-24 — Comportement de logging : contexte de logging

Le contexte inclut `type`, `code`, `httpStatusCode` et `stackTrace`. Pour les exceptions HTTP client, `httpResponse` est ajouté automatiquement depuis la réponse précédente.
