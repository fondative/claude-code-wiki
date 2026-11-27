# Gestion d'État

## FRONT-STA-01 — Règles de Données : React Query pour les données serveur

React Query est la solution par défaut pour toutes les données provenant du serveur : cache, mutations, invalidations, refetch automatique, optimistic updates, états de chargement et d'erreur.

## FRONT-STA-02 — Règles de Données : Zustand pour l'état global

Zustand pour l'état UI global (sidebar, theme, modals), l'authentification (token + profil), le panier et toute donnée partagée entre composants non connectés dans l'arbre React.

## FRONT-STA-03 — Règles de Données : useState pour l'état local

`useState` pour les états locaux au composant : valeurs temporaires de formulaires simples, états visuels (hover, focus), données qui n'ont pas besoin d'être partagées.

## FRONT-STA-04 — Hooks React Query

Un fichier de hook par ressource dans `hooks/`. Chaque fichier expose : query keys centralisées, `useEntityList()`, `useEntity(id)`, `useCreateEntity()`, `useUpdateEntity()`, `useDeleteEntity()`.

## FRONT-STA-05 — Exemple Hook React Query

Query keys hiérarchiques exportées depuis le fichier du hook. `staleTime` de 5 minutes par défaut. Invalidation via `productKeys.lists()` après mutation pour rafraîchir toutes les listes.

```typescript
export const productKeys = {
  all: ['products'] as const,
  lists: () => [...productKeys.all, 'list'] as const,
  detail: (id: string) => [...productKeys.all, 'detail', id] as const,
};
```

## FRONT-STA-06 — Query Keys : Organisation hiérarchique

Trois niveaux : ressource → type (list/detail) → identifiant/filtre. Permet une invalidation précise (`productKeys.detail(id)`) ou globale (`productKeys.all`). Type-safe avec `as const`.

## FRONT-STA-07 — Stores Zustand

Pattern `create<Interface>((set) => ({ ... }))`. Un fichier par store dans `stores/`, nommé `use-*-store.ts`. Actions définies dans le store, pas dans les composants.

```typescript
export const useUIStore = create<UIState>((set) => ({
  sidebarOpen: false,
  toggleSidebar: () => set((s) => ({ sidebarOpen: !s.sidebarOpen })),
}));
```

## FRONT-STA-08 — Configuration React Query

`staleTime` 1-5 min, `gcTime` 5 min, `retry` 1, `refetchOnWindowFocus` true. Configurer une seule fois dans `app/query-client.ts` et partager l'instance via le contexte.
