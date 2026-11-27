# Architecture

## FRONT-ARC-01 — Frontend Core
- **Framework** : React 19 + TypeScript
- **Build Tool** : Vite
- **Routing** : React Router 7 avec lazy loading
- **Styling** : Tailwind CSS + Shadcn UI

## FRONT-ARC-02 — State Management
- **Server State** : TanStack Query (React Query)
- **Global UI State** : Zustand (sidebar, theme, auth token)
- **Forms** : React Hook Form + Zod validation
- **Local State** : useState, useReducer

## FRONT-ARC-03 — Data Layer
- **API Client** : Custom fetch wrapper (lib/api-client.ts)
- **Type Safety** : TypeScript strict mode
- **Validation** : Zod schemas
- **Error Handling** : React Error Boundary + centralized logging

## FRONT-ARC-04 — Testing
- **Test Runner** : Vitest
- **Testing Library** : React Testing Library
- **API Mocking** : MSW (Mock Service Worker)
- **E2E Testing** : Playwright

## FRONT-ARC-05 — Development
- **Code Quality** : ESLint + Prettier
- **Git Hooks** : Husky + lint-staged
- **Package Manager** : npm

## FRONT-ARC-06 — Structure du Projet

```
src/
├── app/
│   ├── router.tsx              # Router configuration
│   ├── query-client.ts         # React Query config
│   └── routes/                 # Pages organisées par module
│       ├── home.tsx
│       ├── products/
│       └── auth/
├── api/                        # HTTP calls par ressource
├── hooks/                      # React Query hooks par entité
├── features/                   # Composants métier par domaine
├── components/                 # Composants UI réutilisables
│   ├── ui/                     # Composants base (button, input, modal, etc.)
│   ├── layout/                 # Layouts et structure de page
│   │   ├── app-layout.tsx      # Layout principal
│   │   ├── auth-layout.tsx     # Layout authentification
│   │   ├── header.tsx
│   │   ├── sidebar.tsx         # Si complexe, créer sidebar/ avec sous-composants
│   │   └── footer.tsx
│   └── common/                 # Composants transverses (loading, error-boundary)
├── stores/                     # Zustand stores (UI state only)
│   ├── ui-store.ts            # Sidebar, theme, modals
│   └── auth-store.ts          # Auth token, user session
├── types/                      # TypeScript types par domaine
│   ├── auth.ts
│   ├── user.ts
│   ├── product.ts
│   └── api.ts
├── lib/                        # Utilities et configuration
│   ├── api-client.ts          # Client fetch configuration
│   ├── validation.ts          # Schémas Zod
│   └── utils.ts               # Fonctions utilitaires
└── tests/                      # Tests organisés par type
    ├── unit/                  # Tests unitaires (Vitest)
    ├── integration/           # Tests d'intégration (React Testing Library)
    ├── e2e/                   # Tests end-to-end (Playwright)
    └── mocks/                 # Mocks et fixtures partagés
```

## FRONT-ARC-07 — Responsabilités par Layer

| Layer | Rôle | Contenu |
|-------|------|---------|
| **api/** | Communication serveur | Fonctions fetch typées par ressource |
| **hooks/** | Logique React Query | Queries, mutations, query keys par entité |
| **features/** | Composants métier | Logique business, formulaires, interactions |
| **components/** | Composants UI | Éléments visuels réutilisables sans logique métier |
| **stores/** | État UI global | Sidebar, theme, auth token uniquement |
| **routes/** | Pages de l'application | Composants pages regroupés par module |

## FRONT-ARC-08 — Chargement Initial (avec Loader)

1. **Navigation** → React Router détecte la route
2. **Loader exécuté** → Prefetch dans le cache React Query
3. **Page rendue** → useQuery lit le cache (déjà rempli)
4. **Layout** → Structure commune avec header/footer/sidebar
5. **Contenu minimal** → Page component avec minimum de HTML

**Principes des Pages** :
- Contenu HTML minimal dans le composant page (ex: home.tsx)
- Loader et component dans le même fichier
- Logique métier dans features/
- Layout géré au niveau du router
- Prefetch via loader → pas de spinner initial

## FRONT-ARC-09 — Mutations

1. **Action utilisateur** → Soumission formulaire ou clic bouton
2. **Optimistic update** → Mise à jour immédiate du cache
3. **API call** → Requête au serveur
4. **Succès** → Invalidation des queries concernées
5. **Erreur** → Rollback automatique au state précédent

## FRONT-ARC-10 — Philosophie de Séparation des Responsabilités

| Besoin | Solution | Layer |
|--------|----------|-------|
| Afficher des données | useQuery | hooks/ |
| Modifier des données | useMutation | hooks/ |
| Formulaire complexe | react-hook-form + zod | features/ |
| État UI global | Zustand | stores/ |
| État local | useState/useReducer | Composant |
| Appels HTTP | API Client fetch | api/ |
| Précharger données | Loader dans composant page | routes/ |

Consultez les guides détaillés pour chaque layer :

- **[Routing](routing.md)** : Organisation des routes et navigation
- **[State Management](state-management.md)** : Hooks React Query et stores Zustand  
- **[API Integration](api-integration.md)** : Client fetch et structure API
- **[Features](features.md)** : Composants métier et logique business
