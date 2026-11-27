# Routing

## FRONT-RTE-01 — Organisation des Routes : Structure par Module

Routes organisées par domaine métier dans `src/routes/`. Kebab-case pour les fichiers et dossiers. Chaque module regroupe ses pages dans un sous-dossier (`products/`, `auth/`, `user-management/`).

## FRONT-RTE-02 — Critères pour les Sous-modules

Créer un sous-module quand : plus de 5-6 composants dans le module, domaine métier clairement séparé, responsabilité d'équipe distincte, ou navigation et fonctionnalités étendues.

## FRONT-RTE-03 — Configuration du Router : Router React Router avec Lazy Loading

Pages fréquentes en import direct, pages occasionnelles avec `lazy: () => import()`. Le loader `authLoader` protège les routes privées, `guestLoader` les routes publiques.

```typescript
{ path: 'products/*', lazy: () => import('./routes/products') }
```

## FRONT-RTE-04 — Configuration du Router : Structure d'un Composant Page

Chaque page exporte : une fonction `loader` pour le prefetch React Query (optionnel), un composant par défaut suffixé `Page`, et un export nommé `{ Component, loader }` pour le lazy loading.

## FRONT-RTE-05 — Navigation entre Modules : Links React Router

Utiliser `<Link to="...">` de `react-router` pour la navigation déclarative. URLs absolues et parlantes (`/users/roles` plutôt que `/user-management/roles/list`).

## FRONT-RTE-06 — Navigation entre Modules : Navigation programmatique

Utiliser `useNavigate()` pour la navigation déclenchée par du code (après soumission, après action). Ne jamais manipuler `window.location` directement.

## FRONT-RTE-07 — Gestion des URLs Complexes : Paramètres et Query Strings

`useParams` pour les segments dynamiques (`:id`), `useSearchParams` pour les query strings (`?tab=settings`). Typer explicitement les params avec un générique.

## FRONT-RTE-08 — Gestion des URLs Complexes : URLs Imbriquées avec Layout

Utiliser les routes imbriquées React Router pour appliquer un layout différent par section (`AppLayout` vs `AdminLayout`). Chaque layout wrappé dans la config du router.

## FRONT-RTE-09 — Bonnes Pratiques : Structure et Organisation

Pas d'imbrication excessive de dossiers. Sous-modules uniquement si justifiés métier. Kebab-case systématique. Exports cohérents (composant + loader + export nommé).

## FRONT-RTE-10 — Bonnes Pratiques : Performance et Chargement

Pages fréquentes (`/login`, `/home`) en import direct. Pages secondaires en lazy loading. Prefetch via loader React Query pour éviter les spinners au changement de route.

## FRONT-RTE-11 — Bonnes Pratiques : Loaders et Protection

Définir `authLoader` sur la route parente pour protéger toute une section — les routes enfants héritent automatiquement. Utiliser `useStore.getState()` (pas de hook) dans les loaders.
