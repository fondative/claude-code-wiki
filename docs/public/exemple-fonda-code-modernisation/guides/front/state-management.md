# Gestion d'État

| Responsabilité | Solution |
|---------------|----------|
| **Données serveur** | React Query (queries, mutations, cache) |
| **Chargement initial route** | Loader React Router → prefetch React Query |
| **Formulaires** | react-hook-form + zod + mutations React Query |
| **État UI global** | Zustand (sidebar, theme, auth token) |
| **État local** | useState, useReducer |

## FRONT-STA-01 — Règles de Données : React Query pour les données serveur

Utiliser React Query pour :
- Cache et synchronisation des données serveur
- Mutations et invalidations de cache
- Refetch au focus/reconnect
- Optimistic updates
- États de chargement/erreur
- Données business (produits, posts, analytics, etc.)

## FRONT-STA-02 — Règles de Données : Zustand pour l'état global

Utiliser Zustand pour :
- État UI global (sidebar, theme, modals)
- Authentification (token + données utilisateur)
- Panier d'achat temporaire
- **Données serveur nécessaires globalement** (session utilisateur, préférences, panier)
- État partagé entre composants non-connectés

## FRONT-STA-03 — Règles de Données : useState pour l'état local

Utiliser useState pour :
- État local au composant
- Formulaires simples (sans validation)
- États temporaires (hover, focus)

## FRONT-STA-04 — Hooks React Query

```
hooks/
├── use-products.ts        # Queries + mutations + query keys produits
├── use-product.ts         # Query détail produit uniquement
├── use-auth.ts            # Mutations auth
└── use-user.ts            # Queries + mutations utilisateur
```

**Contenu d'un hook** :
- Query keys centralisées et hiérarchiques
- Hook `useEntityList()` pour les listes avec filtres
- Hook `useEntity(id)` pour le détail
- Hook `useCreateEntity()` pour la création
- Hook `useUpdateEntity()` pour la mise à jour (avec optimistic update)
- Hook `useDeleteEntity()` pour la suppression

## FRONT-STA-05 — Exemple Hook React Query

```typescript
// hooks/use-products.ts
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { productApi } from '@/api/products';

// Query Keys centralisées
export const productKeys = {
  all: ['products'] as const,
  lists: () => [...productKeys.all, 'list'] as const,
  list: (filters?: string) => [...productKeys.lists(), { filters }] as const,
  details: () => [...productKeys.all, 'detail'] as const,
  detail: (id: string) => [...productKeys.details(), id] as const,
};

// List with filters
export function useProducts(search?: string) {
  return useQuery({
    queryKey: productKeys.list(search),
    queryFn: () => productApi.getAll({ search }),
    staleTime: 5 * 60 * 1000,
  });
}

// Single detail
export function useProduct(id: string) {
  return useQuery({
    queryKey: productKeys.detail(id),
    queryFn: () => productApi.getById(id),
    staleTime: 5 * 60 * 1000,
  });
}

// Create
export function useCreateProduct() {
  const queryClient = useQueryClient();
  
  return useMutation({
    mutationFn: productApi.create,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: productKeys.lists() });
    },
  });
}
```

## FRONT-STA-06 — Query Keys : Organisation hiérarchique

**Structure hiérarchique** :
- Niveau 1 : Ressource (`['products']`)
- Niveau 2 : Type (`['products', 'list']` ou `['products', 'detail']`)
- Niveau 3 : Identifiant/filtre (`['products', 'detail', '123']`)

**Avantages** :
- Invalidation précise ou large
- Lisibilité du cache dans DevTools
- Type-safety avec TypeScript

## FRONT-STA-07 — Stores Zustand

```typescript
// stores/use-ui-store.ts
import { create } from 'zustand';

interface UIState {
  sidebarOpen: boolean;
  toggleSidebar: () => void;
}

export const useUIStore = create<UIState>((set) => ({
  sidebarOpen: false,
  toggleSidebar: () => set((s) => ({ sidebarOpen: !s.sidebarOpen })),
}));
```

## FRONT-STA-08 — Configuration React Query

**Paramètres recommandés** :
- `staleTime` : 1-5 minutes (données considérées fraîches)
- `gcTime` : 5 minutes (durée cache après inactivité)
- `retry` : 1 tentative (pas trop agressif)
- `refetchOnWindowFocus` : true (rafraîchit au retour)
- `refetchOnReconnect` : true (rafraîchit après reconnexion)

```typescript
// app/query-client.ts
import { QueryClient } from '@tanstack/react-query';

export const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      staleTime: 60 * 1000,
      gcTime: 5 * 60 * 1000,
      retry: 1,
      refetchOnWindowFocus: true,
    },
  },
});
```
