# API Integration

## FRONT-API-01 — Configuration de Base : Client Principal (API Interne)

Wrapper fetch personnalisé dans `lib/api-client.ts`. URL de base via `VITE_API_BASE_URL`, headers JSON par défaut, gestion d'erreurs via `ApiError`, timeout 10s. Importer l'instance préconfigurée `apiClient`.

## FRONT-API-02 — Configuration de Base : Authentification JWT

Le token JWT est injecté automatiquement sur toutes les requêtes. Pour les endpoints publics, passer `{ skipAuth: true }`. Voir `authentication.md` pour la configuration complète des intercepteurs.

## FRONT-API-03 — Clients Multiples : Création de Clients Additionnels

Instancier `new ApiClient(baseUrl, headers)` pour chaque API externe. Nommer les fichiers `lib/external-api-client.ts`, `lib/analytics-client.ts`. Ne pas réutiliser `apiClient` pour les API tierces.

## FRONT-API-04 — Clients Multiples : Authentification Différenciée par Client

JWT automatique sur le client principal. Clés API ou tokens spécifiques configurés via `addRequestInterceptor` sur chaque client additionnel.

## FRONT-API-05 — Clients Multiples : Configuration Avancée par Client

Timeout et headers surchargeables par requête via le troisième argument. Utiliser `timeout: 30000` pour les endpoints lents, `'Content-Type': 'multipart/form-data'` pour les uploads.

## FRONT-API-06 — Patterns d'Usage : Structure des API par Ressource

Un fichier par ressource dans `api/`. Dossier `api/external/` pour les services tiers. Chaque fichier exporte un objet nommé `[resource]Api` avec les méthodes CRUD typées.

## FRONT-API-07 — Pattern CRUD Standard

Un objet exporté par ressource avec les méthodes `getAll`, `getById`, `create`, `update`, `delete`. Chaque méthode est typée avec les DTOs correspondants.

```typescript
export const productApi = {
  getAll: async (params?: SearchParams) => { ... },
  getById: async (id: string) => { ... },
  create: async (dto: CreateProductDto) => { ... },
}
```

## FRONT-API-08 — Patterns d'Usage : Actions Métier Personnalisées

Actions POST sur des ressources existantes regroupées dans un objet `[resource]Actions` séparé : `activate`, `deactivate`, `customAction`. URL pattern : `/{resource}/{id}/{action}`.

## FRONT-API-09 — Patterns d'Usage : Combinaison d'APIs Multiples

Combiner plusieurs clients dans un même fichier de ressource. Utiliser `Promise.all` pour les appels parallèles. Les méthodes de combination exposent un type de retour unifié.

## FRONT-API-10 — Gestion d'Erreurs : Types d'Erreurs Standardisés

Structure uniforme : `type` (catégorie), `code` (identifiant précis), `message` (lisible), `details` (contexte optionnel). Les erreurs 422 distinguent validation technique et violation de règle métier.

## FRONT-API-11 — Gestion d'Erreurs : Codes HTTP et Types d'Erreurs

400 `request_error`, 401 `authentication_error`, 403 `forbidden_error`, 404 `not_found_error`, 409 `domain_error`, 422 `validation_error` ou `domain_error`, 500 `internal_error`.

## FRONT-API-12 — Gestion d'Erreurs : Handlers Centralisés

Utiliser `handleApiError(error, { 404: 'msg', 403: 'msg' })` pour les cas courants. `handleFormErrors(error, setError)` pour React Hook Form. Dans les mutations React Query, switcher sur `error.type` puis `error.code` pour une gestion granulaire.

## FRONT-API-13 — Recherche et Pagination : Paramètres de Recherche Unifiés

Interface `SearchParams` définie dans `types/api.ts` : `page`, `limit`, `filter` (objet), `orderBy` (objet), `expand` (relations). Utilisée de façon uniforme sur tous les `getAll`.

## FRONT-API-14 — Recherche et Pagination : Formats de Réponses

Collections paginées : `{ data: [...], meta: { page, count, total } }`. Ressources uniques : objet plat avec `id` et `createdAt`. Pas de wrapper supplémentaire.

## FRONT-API-15 — Recherche et Pagination : Hook React Query Optimisé

`useResourceSearch<T>(resourceApi, searchParams)` avec `keepPreviousData: true` pour éviter le flash de contenu pendant la pagination. Query key incluant `searchParams` pour le cache par combinaison de filtres.
