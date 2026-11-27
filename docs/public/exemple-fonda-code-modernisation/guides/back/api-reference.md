# API Reference

**URL de base (développement)** : `http://localhost:8000/api`

L'API utilise une architecture REST avec authentification JWT. Toutes les réponses sont au format JSON avec une structure standardisée.

## BACK-API-01 — JWT Authentication

L'API utilise des tokens JWT pour l'authentification. Vous devez inclure le token dans l'en-tête `Authorization` de vos requêtes :

```http
Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...
```

## BACK-API-02 — Liste des Endpoints

*Les endpoints seront documentés ici au fur et à mesure de leur implémentation.*

## BACK-API-03 — Format de réponse simple (200 OK)

```json
{
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "email": "user@example.com",
  "firstName": "John",
  "lastName": "Doe",
  "createdAt": "2023-01-01T00:00:00Z"
}
```

## BACK-API-04 — Format de collection paginée (200 OK)

```json
{
  "data": [
    {
      "id": "123e4567-e89b-12d3-a456-426614174000",
      "email": "user@example.com",
      "firstName": "John"
    }
  ],
  "meta": {
    "page": 1,
    "count": 20,
    "total": 150
  }
}
```

## BACK-API-05 — Filtrage et Pagination

### Paramètres de requête

- `page` : Numéro de page (défaut: 1)
- `limit` : Nombre d'éléments par page (défaut: 20)
- `filter[field]` : Filtrage par champ
- `orderBy[field]` : Tri par champ (asc/desc)
- `expand` : Inclusion de relations

### Exemples

```http
# Pagination
GET /api/users?page=2&limit=20

# Filtrage
GET /api/users?filter[email]=john@example.com&filter[isActive]=true

# Tri
GET /api/users?orderBy[firstName]=asc&orderBy[createdAt]=desc

# Relations
GET /api/users?expand=profile,orders
```

## BACK-API-06 — Structure d'erreur standard

```json
{
  "type": "error_type",
  "code": "error_code",
  "message": "Human readable message"
}
```

## BACK-API-07 — Erreur de validation (422)

```json
{
  "type": "validation_error",
  "code": "invalid_request_data",
  "message": "Request data is invalid",
  "details": {
    "violations" : [
      {
        "parameter": "email",
        "message": "Please provide a valid email address"
      }
    ]
  }
}
```

## BACK-API-08 — Codes d'erreur communs

| Code HTTP | Type | Description |
|-----------|------|-------------|
| 400 | `request_error` | Requête malformée |
| 401 | `authentication_error` | Token manquant ou invalide |
| 403 | `forbidden` | Permissions insuffisantes |
| 404 | `not_found_error` | Ressource non trouvée |
| 422 | `validation_error` | Erreur de validation |
| 422 | `domain_error` | Violation de règle métier |
| 500 | `internal_error` | Erreur serveur |

## BACK-API-09 — GET /api/resources

Récupère une liste paginée de ressources avec support de filtrage et tri.

**Paramètres de requête** :
- `page` : Numéro de page (optionnel)
- `limit` : Taille de page (optionnel)
- `filter[field]` : Filtres (optionnel)
- `orderBy[field]` : Tri (optionnel)
- `expand` : Relations à inclure (optionnel)

**Réponse** : `200 OK`
```json
{
  "data": [...],
  "meta": {
    "page": 1,
    "count": 20,
    "total": 150
  }
}
```

## BACK-API-10 — GET /api/resources/{id}

Récupère une ressource spécifique par son ID.

**Paramètres** :
- `id` : Identifiant UUID de la ressource

**Paramètres de requête** :
- `expand` : Relations à inclure (optionnel)

**Réponses** :
- `200 OK` : Ressource trouvée
- `404 Not Found` : Ressource non trouvée

## BACK-API-11 — POST /api/resources

Crée une nouvelle ressource.

**Corps de requête** : JSON avec les données de la ressource

**Réponses** :
- `201 Created` : Ressource créée avec succès
- `422 Unprocessable Entity` : Erreur de validation

## BACK-API-12 — PUT /api/resources/{id}

Met à jour une ressource existante.

**Paramètres** :
- `id` : Identifiant UUID de la ressource

**Corps de requête** : JSON avec les données à mettre à jour

**Réponses** :
- `200 OK` : Ressource mise à jour
- `404 Not Found` : Ressource non trouvée
- `422 Unprocessable Entity` : Erreur de validation

## BACK-API-13 — DELETE /api/resources/{id}

Supprime une ressource.

**Paramètres** :
- `id` : Identifiant UUID de la ressource

**Réponses** :
- `204 No Content` : Ressource supprimée
- `404 Not Found` : Ressource non trouvée

## BACK-API-14 — POST /api/resources/{id}/action

Action métier spécifique sur une ressource.

**Paramètres** :
- `id` : Identifiant UUID de la ressource

**Corps de requête** : JSON avec les paramètres de l'action (si nécessaire)

**Réponses** :
- `200 OK` : Action exécutée avec retour de données
- `204 No Content` : Action exécutée sans retour de données
