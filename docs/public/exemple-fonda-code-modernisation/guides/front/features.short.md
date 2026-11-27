# Features - Composants Métier

## FRONT-FEA-01 — Organisation

Structure par domaine métier dans `features/`. Chaque domaine regroupe ses composants dans un sous-dossier (`auth/`, `products/`, `users/`, `dashboard/`). Kebab-case pour tous les noms de fichiers.

## FRONT-FEA-02 — Logique Métier Centralisée

Les composants features connectent les hooks de données aux composants UI. Ils orchestrent les interactions utilisateur (confirmation, toggle, navigation) sans appeler directement l'API.

```typescript
const deleteProduct = useDeleteProduct()
const handleDelete = () => {
  if (confirm('Supprimer ce produit ?')) deleteProduct.mutate(product.id)
}
```

## FRONT-FEA-03 — Formulaires avec Validation

Utiliser `react-hook-form` + `zodResolver` + mutations React Query. Le schéma Zod est défini dans `@/types`. Les erreurs de soumission sont gérées par React Query — ne pas dupliquer la gestion d'erreurs.

```typescript
const form = useForm<ProductFormData>({ resolver: zodResolver(ProductSchema) })
const onSubmit = async (data) => { await createProduct.mutateAsync(data); onSuccess?.() }
```

## FRONT-FEA-04 — Filtres et Recherche

État local pour les valeurs temporaires des filtres, `useSearchParams` pour persister dans l'URL. Ne jamais stocker les filtres dans Zustand.

## FRONT-FEA-05 — Responsabilités

Features fait : logique métier, interactions utilisateur, orchestration hooks ↔ UI, gestion de formulaires. Features ne fait pas : logique de présentation pure (déléguer à `components/`), appels API directs (passer par `hooks/`).

## FRONT-FEA-06 — Import et Dépendances

Importer les données depuis `@/hooks`, les composants depuis `@/components/ui`, les autres features depuis `@/features`. Jamais d'import direct de `@/api` ou de `queryClient`.

## FRONT-FEA-07 — Props et Interface

Interface explicite pour chaque composant. Callbacks préfixés `on` pour la communication parent. Props optionnelles avec valeurs par défaut dans la signature.

## FRONT-FEA-08 — État Local vs Global

État local (`useState`) pour les interactions temporaires. `useSearchParams` pour les filtres persistants dans l'URL. Zustand uniquement pour l'état UI global — pas pour les données métier.

## FRONT-FEA-09 — Organisation par Complexité

Features simples : 1-3 composants, CRUD basique, pas de sous-dossiers. Features complexes (5+ composants, workflows multi-étapes) : créer des sous-dossiers par responsabilité (`cart/`, `checkout/`).
