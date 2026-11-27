# API Reference

## BACK-API-01 — JWT Authentication

L'API s'authentifie via tokens JWT transmis dans l'en-tête `Authorization: Bearer <token>`. L'URL de base en développement est `http://localhost:8000/api`. Toutes les réponses sont au format JSON avec une structure standardisée.

## BACK-API-02 — Liste des Endpoints

Les endpoints sont documentés au fur et à mesure de leur implémentation. Se référer à la Swagger UI (`http://localhost:8081`) pour la liste à jour.

## BACK-API-03 — Format de réponse simple (200 OK)

Une ressource unique est retournée directement comme objet JSON avec ses propriétés à la racine (id, email, firstName, lastName, createdAt, etc.).

## BACK-API-04 — Format de collection paginée (200 OK)

Les collections sont encapsulées dans `{ "data": [...], "meta": { "page", "count", "total" } }`. Le champ `meta` indique toujours la page courante, le nombre d'éléments retournés et le total disponible.

## BACK-API-05 — Filtrage et Pagination

Cinq paramètres de query string sont disponibles : `page` (défaut: 1), `limit` (défaut: 20), `filter[field]`, `orderBy[field]` (asc/desc), et `expand` pour inclure les relations. Ces paramètres sont cumulables dans une même requête.

## BACK-API-06 — Structure d'erreur standard

Toutes les erreurs suivent le format `{ "type", "code", "message" }`. Les erreurs de validation (422) ajoutent un champ `details.violations` avec le paramètre en faute et un message lisible.

## BACK-API-07 — Erreur de validation (422)

Les erreurs de validation retournent un `type: "validation_error"`, `code: "invalid_request_data"`, et un tableau `details.violations` listant chaque champ invalide avec son message d'erreur.

## BACK-API-08 — Codes d'erreur communs

Sept codes HTTP sont utilisés : 400 (`request_error`), 401 (`authentication_error`), 403 (`forbidden`), 404 (`not_found_error`), 422 (`validation_error` ou `domain_error`), 500 (`internal_error`). Le type JSON précise la nature de l'erreur.

## BACK-API-09 — GET /api/resources

Retourne une collection paginée avec support de filtrage, tri et expansion des relations. Tous les paramètres de query (`page`, `limit`, `filter[field]`, `orderBy[field]`, `expand`) sont optionnels. Réponse `200 OK` avec structure `data`/`meta`.

## BACK-API-10 — GET /api/resources/{id}

Retourne une ressource par son UUID. Accepte le paramètre `expand` pour inclure les relations. Répond `200 OK` si trouvée, `404 Not Found` sinon.

## BACK-API-11 — POST /api/resources

Crée une nouvelle ressource à partir d'un corps JSON. Répond `201 Created` en cas de succès, `422 Unprocessable Entity` en cas d'erreur de validation.

## BACK-API-12 — PUT /api/resources/{id}

Met à jour une ressource existante par son UUID via un corps JSON. Répond `200 OK`, `404 Not Found` si la ressource n'existe pas, ou `422` en cas d'erreur de validation.

## BACK-API-13 — DELETE /api/resources/{id}

Supprime une ressource par son UUID. Répond `204 No Content` en cas de succès, `404 Not Found` si la ressource n'existe pas.

## BACK-API-14 — POST /api/resources/{id}/action

Exécute une action métier spécifique sur une ressource. Répond `200 OK` si l'action retourne des données, `204 No Content` si elle n'en retourne pas.
