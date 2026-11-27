# API Integration

## FRONT-API-01 — Configuration de Base : Client Principal (API Interne)

Le projet utilise un wrapper fetch personnalisé situé dans `lib/api-client.ts` pour une meilleure performance et un contrôle plus fin des requêtes.

```typescript
import { apiClient } from '@/lib/api-client'; // Instance principale préconfigurée
```

**Configuration automatique :**
- URL de base via `VITE_API_BASE_URL`
- Headers par défaut (Content-Type: application/json)
- Gestion d'erreurs avec classe `ApiError`
- Support des timeouts (10s par défaut)

## FRONT-API-02 — Configuration de Base : Authentification JWT

Le client API gère automatiquement l'authentification JWT. Voir le guide **[Authentication](authentication.md)** pour la configuration complète.

```typescript
// Token ajouté automatiquement sur toutes les requêtes
const user = await apiClient.get('/user/profile');

// Endpoints publics (skipAuth évite l'ajout du token)
const stats = await apiClient.get('/public/stats', { skipAuth: true });
```

## FRONT-API-03 — Clients Multiples : Création de Clients Additionnels

```typescript
// lib/external-api-client.ts
import { ApiClient } from '@/lib/api-client'; // Classe ApiClient

// Instances de clients spécialisés
export const externalApiClient = new ApiClient('https://external-api.com/v1', {
  'X-API-Key': import.meta.env.VITE_EXTERNAL_API_KEY,
});

export const analyticsClient = new ApiClient('https://analytics.example.com', {
  'Content-Type': 'application/json',
  'X-Analytics-Key': import.meta.env.VITE_ANALYTICS_KEY,
});
```

## FRONT-API-04 — Clients Multiples : Authentification Différenciée par Client

```typescript
// API principale - JWT automatique (voir authentication.md pour l'implémentation)
// Intercepteur déjà configuré dans lib/api-client.ts

// API externe - Clé API avec headers personnalisés
externalApiClient.addRequestInterceptor((config) => {
  config.headers = { 
    ...config.headers, 
    'X-API-Key': import.meta.env.VITE_EXTERNAL_API_KEY 
  };
  return config;
});
```

## FRONT-API-05 — Clients Multiples : Configuration Avancée par Client

Chaque client peut avoir sa propre configuration :

```typescript
// Timeouts personnalisés
const { data } = await apiClient.get('/slow-endpoint', { 
  timeout: 30000 // 30 secondes
});

// Headers spécifiques par requête
const { data } = await apiClient.post('/upload', formData, {
  headers: { 'Content-Type': 'multipart/form-data' }
});
```

## FRONT-API-06 — Patterns d'Usage : Structure des API par Ressource

```
api/
├── product.ts            # { getAll, getById, create, update, delete }
├── auth.ts               # { login, register, logout, me }
├── user.ts               # User endpoints
└── external/
    ├── analytics.ts      # External analytics service
    └── payment.ts        # External payment service
```

## FRONT-API-07 — Pattern CRUD Standard

**Principe** : Un fichier par ressource, export d'un objet avec toutes les méthodes typées.

```typescript
// api/product.ts
import { apiClient } from '@/lib/api-client';
import type { Product, CreateProductDto } from '@/types/product';

export const productApi = {
  getAll: async (params?: SearchParams) => {
    const { data } = await apiClient.get<PaginatedResponse<Product>>('/products', { params });
    return data;
  },
  
  getById: async (id: string) => {
    const { data } = await apiClient.get<Product>(`/products/${id}`);
    return data;
  },
  
  create: async (dto: CreateProductDto) => {
    const { data } = await apiClient.post<Product>('/products', dto);
    return data;
  },
  
  update: async (id: string, dto: Partial<CreateProductDto>) => {
    const { data } = await apiClient.put<Product>(`/products/${id}`, dto);
    return data;
  },
  
  delete: async (id: string) => {
    await apiClient.delete(`/products/${id}`);
  },
};
```

## FRONT-API-08 — Patterns d'Usage : Actions Métier Personnalisées

```typescript
// Actions POST sur ressources existantes
export const productActions = {
  activate: async (id: string) => {
    const { data } = await apiClient.post<Product>(`/products/${id}/activate`);
    return data;
  },
  
  customAction: async (id: string, actionData?: any) => {
    await apiClient.post(`/products/${id}/custom-action`, actionData);
  }
};
```

## FRONT-API-09 — Patterns d'Usage : Combinaison d'APIs Multiples

```typescript
// api/product.ts - Utilisation de plusieurs clients
import { apiClient } from '@/lib/api-client';
import { externalApiClient } from '@/lib/external-api-client';

export const productApi = {
  // API principale
  getAll: async () => {
    const { data } = await apiClient.get<Product[]>('/products');
    return data;
  },

  // API externe pour recommandations
  getRecommendations: async (userId: string) => {
    const { data } = await externalApiClient.get<ProductRecommendation[]>(`/recommendations/${userId}`);
    return data;
  },

  // Combinaison de données multiples
  getProductWithRecommendations: async (productId: string, userId: string) => {
    const [product, recommendations] = await Promise.all([
      apiClient.get<Product>(`/products/${productId}`),
      externalApiClient.get<ProductRecommendation[]>(`/recommendations/${userId}`)
    ]);
    
    return {
      product: product.data,
      recommendations: recommendations.data
    };
  }
};
```

## FRONT-API-10 — Gestion d'Erreurs : Types d'Erreurs Standardisés

```typescript
// Structure de base (types/api.ts)
interface ApiErrorResponse {
  type: string;        // Type d'erreur (authentication_error, validation_error, etc.)
  code: string;        // Code d'erreur spécifique (user_not_found, invalid_credentials, etc.)
  message: string;     // Message d'erreur lisible
  details?: Record<string, unknown>;  // Détails contextuels optionnels
}

// Erreurs de validation (422)
interface ValidationErrorResponse extends ApiErrorResponse {
  type: 'validation_error';
  code: 'invalid_request_data';
  details: {
    violations: Array<{
      parameter: string;
      message: string;
    }>;
  };
}
```

## FRONT-API-11 — Gestion d'Erreurs : Codes HTTP et Types d'Erreurs

| Code HTTP | Type d'erreur | Code d'erreur | Description |
|-----------|---------------|---------------|-------------|
| 400 | `request_error` | `invalid_format`, `invalid_json` | Requête malformée, données invalides |
| 401 | `authentication_error` | `invalid_credentials` | Échec d'authentification |
| 403 | `forbidden_error` | `access_denied` | Permissions insuffisantes |
| 404 | `not_found_error` | `user_not_found` | Ressource non trouvée |
| 409 | `domain_error` | `email_already_exists` | Conflits, violations d'unicité |
| 422 | `validation_error` | `invalid_request_data` | Erreurs de validation technique |
| 422 | `domain_error` | `insufficient_balance` | Violations de règles métier |
| 500 | `internal_error` | `internal_error` | Erreur serveur interne |

## FRONT-API-12 — Gestion d'Erreurs : Handlers Centralisés

Le projet utilise des handlers centralisés pour la gestion des erreurs API avec notifications toast automatiques. La gestion est centralisée dans `lib/error-handler.ts` pour une expérience utilisateur cohérente.

```typescript
import { handleApiError, handleFormErrors } from '@/lib/error-handler';

// Gestion avec codes d'erreur spécifiques
try {
  const user = await userApi.getById('123');
} catch (error) {
  // Gestion par code HTTP
  handleApiError(error, {
    404: 'User not found',
    403: 'Access denied'
  });
  
  // Ou gestion par code d'erreur spécifique
  if (error.code === 'user_not_found') {
    // Traitement spécifique avec les détails
    console.error(`User ${error.details?.user_id} not found`);
  }
}

// Avec React Hook Form et détails contextuels
const onSubmit = async (data: UserData) => {
  try {
    await userApi.create(data);
  } catch (error) {
    if (error.code === 'email_already_exists') {
      setError('email', {
        message: `Email ${error.details?.email} is already registered`
      });
    } else {
      handleFormErrors(error, setError);
    }
  }
};

// Avec React Query et gestion granulaire
import { useMutation } from '@tanstack/react-query';

export const useCreateUser = () => {
  return useMutation({
    mutationFn: userApi.create,
    onError: (error) => {
      // Gestion par type d'erreur
      switch (error.type) {
        case 'validation_error':
          toast.error('Please check the form data');
          break;
        case 'domain_error':
          if (error.code === 'email_already_exists') {
            toast.error(`Email ${error.details?.email} is already taken`);
          } else {
            toast.error(error.message);
          }
          break;
        case 'forbidden':
          toast.error('You do not have permission to create users');
          break;
        default:
          handleApiError(error);
      }
    }
  });
};
```

## FRONT-API-13 — Recherche et Pagination : Paramètres de Recherche Unifiés

```typescript
// Types définis dans types/api.ts
interface SearchParams {
  page?: number;        // Page courante (défaut: 1)
  limit?: number;       // Nombre d'éléments par page (défaut: 20)
  filter?: Record<string, any>;  // Filtres par champ
  orderBy?: Record<string, 'asc' | 'desc'>;  // Tri par champ
  expand?: string;      // Relations à inclure
}
```

## FRONT-API-14 — Recherche et Pagination : Formats de Réponses

#### Collection paginée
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

#### Ressource unique
```json
{
  "id": "uuid",
  "field1": "value1",
  "createdAt": "2023-01-01T00:00:00Z"
}
```

### Exemples d'Usage

```typescript
// Pagination
const page2 = await resourceApi.getAll({
  page: 2,
  limit: 10
});

// Filtrage
const filtered = await resourceApi.getAll({
  filter: {
    status: 'active',
    'category.name': 'Premium'
  }
});

// Tri
const sorted = await resourceApi.getAll({
  orderBy: {
    createdAt: 'desc',
    name: 'asc'
  }
});

// Expand (relations incluses)
const withRelations = await resourceApi.getAll({
  expand: 'category,owner'
});

// Recherche complexe combinée
const results = await resourceApi.getAll({
  page: 1,
  limit: 20,
  filter: { status: 'active' },
  orderBy: { createdAt: 'desc' },
  expand: 'category,owner'
});
```

## FRONT-API-15 — Recherche et Pagination : Hook React Query Optimisé

```typescript
// hooks/use-resource-search.ts
import { useQuery } from '@tanstack/react-query';
import type { SearchParams } from '@/types/api';

export const useResourceSearch = <T>(
  resourceApi: any,
  searchParams: SearchParams = {}
) => {
  return useQuery({
    queryKey: ['resources', resourceApi.name, searchParams],
    queryFn: () => resourceApi.getAll(searchParams),
    keepPreviousData: true
  });
};
```


---

## Guides Complémentaires

- **[Authentication](authentication.md)** - Configuration auth, intercepteurs JWT, protection routes
- **[State Management](state-management.md)** - Gestion d'état avec Zustand
