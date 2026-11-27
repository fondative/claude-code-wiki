# Architecture

## FRONT-ARC-01 — Frontend Core
React 19 + TypeScript avec Vite comme outil de build. Le routing est assuré par React Router 7 avec lazy loading. Le styling utilise Tailwind CSS combiné à Shadcn UI.

## FRONT-ARC-02 — State Management
TanStack Query gère le server state ; Zustand couvre l'UI state global (sidebar, theme, auth token). Les formulaires utilisent React Hook Form + Zod. L'état local reste dans useState/useReducer.

## FRONT-ARC-03 — Data Layer
Un wrapper fetch personnalisé (`lib/api-client.ts`) centralise les appels HTTP. TypeScript strict mode et Zod schemas garantissent la cohérence des types. Les erreurs sont capturées par React Error Boundary avec logging centralisé.

## FRONT-ARC-04 — Testing
Vitest + React Testing Library pour les tests unitaires et d'intégration. MSW mocke les appels API. Playwright couvre les tests end-to-end.

## FRONT-ARC-05 — Development
ESLint et Prettier assurent la qualité du code. Husky + lint-staged exécutent les vérifications aux hooks git. npm est le gestionnaire de paquets.

## FRONT-ARC-06 — Structure du Projet
Le code source est organisé en couches séparées : `app/` (router, query client, routes), `api/` (appels HTTP), `hooks/` (React Query), `features/` (composants métier), `components/` (UI réutilisable), `stores/` (Zustand), `types/`, `lib/` (utilitaires) et `tests/`.

## FRONT-ARC-07 — Responsabilités par Layer
Chaque layer a un rôle strict : `api/` pour les requêtes HTTP, `hooks/` pour la logique React Query, `features/` pour la logique métier, `components/` pour les éléments visuels sans logique métier, `stores/` pour l'état UI global, et `routes/` pour les pages.

## FRONT-ARC-08 — Chargement Initial (avec Loader)
React Router exécute le loader de la route avant le rendu, ce qui prefetch les données dans le cache React Query. La page s'affiche directement avec useQuery qui lit le cache déjà rempli, sans spinner initial. Loader et composant de page cohabitent dans le même fichier.

## FRONT-ARC-09 — Mutations
Une action utilisateur déclenche un optimistic update immédiat du cache, puis l'appel API réel. En cas de succès, les queries concernées sont invalidées ; en cas d'erreur, le cache est automatiquement rollbacké au state précédent.

## FRONT-ARC-10 — Philosophie de Séparation des Responsabilités
Chaque besoin est adressé par une solution et un layer dédiés : useQuery/useMutation dans `hooks/`, react-hook-form + zod dans `features/`, Zustand dans `stores/`, le client fetch dans `api/`, et les loaders dans `routes/`. Les guides détaillés sont disponibles pour routing, state management, API integration et features.
