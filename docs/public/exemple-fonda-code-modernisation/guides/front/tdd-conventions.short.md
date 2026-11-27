# Conventions Test First pour la Logique Métier React

## FRONT-TDD-01 — Scope : composants à tester en Test First
Features métier (ProductForm, UserProfile), hooks personnalisés (useProducts, useAuth), stores Zustand UI (theme, auth token, panier), composants avec logique (calculateDiscount), validators Zod, calculateurs, utils avec logique.

## FRONT-TDD-02 — Scope : composants sans Test First obligatoire
Routes et pages (tests d'intégration après), composants UI purs (Button, Input sans logique), configuration (router.tsx, query-client.ts), types TypeScript, layouts statiques.

## FRONT-TDD-03 — Stratégie de mocking en Test First
MSW obligatoire pour les API calls. Pas de mock de composants React. Mock uniquement aux frontières (APIs, browser APIs). Tester les hooks personnalisés directement sans les mocker.

## FRONT-TDD-04 — Architecture et flux à tester
Flux : `User Interaction → Route → Feature → Hook → API → Store`. Priorités : Features Layer (logique métier + interactions), Hooks Layer (React Query), Stores Layer (UI global uniquement).

## FRONT-TDD-05 — Étape 1 : identifier la logique métier avant de coder
Ce composant/hook contient-il des règles de validation/calcul/transformation testables unitairement ? Si oui, écrire les tests d'abord.

## FRONT-TDD-06 — Étape 2 : écrire les tests de comportement
Tester la validation (`expect(screen.getByText(/nom requis/i)).toBeInTheDocument()`), puis la soumission valide (`expect(props.onSubmit).toHaveBeenCalledWith({...})`).

## FRONT-TDD-07 — Étape 3 : implémenter pour faire passer les tests
Écrire l'implémentation complète (schema Zod + react-hook-form) pour satisfaire les tests. L'implémentation complète en un passage est acceptable.

## FRONT-TDD-08 — Exemple : hook useProducts avec MSW
```typescript
server.use(http.get('/api/products', () => HttpResponse.json([...])))
const { result } = renderHook(() => useProducts(), { wrapper: createWrapper() })
await waitFor(() => expect(result.current.isSuccess).toBe(true))
```

## FRONT-TDD-09 — Exemple : tests de Store Zustand
`beforeEach(() => useUIStore.setState({ sidebarOpen: false }))`. Tester `toggleSidebar()` et les états dérivés.

## FRONT-TDD-10 — Exemple : tests de feature avec interactions complexes
Configurer MSW pour GET (liste vide) et POST (création). Vérifier état initial, interaction utilisateur, et mise à jour de l'UI après mutation.

## FRONT-TDD-11 — Cycle Spécification-Implémentation-Validation
SPÉCIFICATION → tests comportementaux. IMPLÉMENTATION → solution pour satisfaire les tests. VALIDATION → tous les comportements passent.

## FRONT-TDD-12 — Workflow complet en 5 étapes
1. Identifier la logique métier. 2. Spécifier (cas nominal + erreur). 3. Implémenter. 4. Valider. 5. Tests d'intégration.

## FRONT-TDD-13 — Convention de nommage des tests
`should display initial state`, `should validate required fields`, `should handle server error gracefully`, `should submit form with valid data`.

## FRONT-TDD-14 — Cas de tests à couvrir par type
Features : rendu initial, interactions, validations, états loading/error/success. Hooks : état initial, fetch/cache/mutations, gestion d'erreurs. Stores : état initial, actions UI, computed values.

## FRONT-TDD-15 — Anti-pattern : tester l'implémentation
Ne pas `vi.spyOn(React, 'useState')`. Tester le comportement observable : `expect(screen.getByText('Count: 0')).toBeInTheDocument()`.

## FRONT-TDD-16 — Anti-pattern : test sans vérification des spécifications
Ne pas écrire un test qui rend le formulaire sans vérifier le résultat. Toujours vérifier `expect(onSubmit).toHaveBeenCalledWith({ name: 'iPhone' })`.

## FRONT-TDD-17 — Baby Steps : décomposition incrémentale par feature
"Aucun produit" → afficher un produit → bouton panier → état chargement → gestion erreur → filtrage → recherche → pagination. Chaque étape = un test + une implémentation.

## FRONT-TDD-18 — Règles des Baby Steps
5-15 min par étape. Si plus long, décomposer davantage. Commit après chaque implémentation (`feat:`, `test:`, `refactor:`).

## FRONT-TDD-19 — Métriques : temps de cycle
Spécification complète avant implémentation. Pas de contrainte de temps stricte, focus sur la qualité des spécifications.

## FRONT-TDD-20 — Métriques : couverture
Test First donne naturellement 85%+. Si moins : vérifier que tous les comportements métier sont spécifiés.

## FRONT-TDD-21 — Métriques : ratio test/code
1:1 à 2:1 (lignes de test / lignes de code). React a souvent un ratio plus élevé à cause du setup MSW et des providers.
