# Testing Strategy

## FRONT-TST-01 — Tests unitaires dans tests/unit/
Hooks, utilitaires, composants isolés. Vitest + @testing-library/react. Convention : `{name}.test.ts(x)`.

## FRONT-TST-02 — Tests d'intégration dans tests/integration/
Features complètes, workflows API. Vitest + React Testing Library + MSW. Convention : `{feature}.integration.test.tsx`.

## FRONT-TST-03 — Tests E2E dans tests/e2e/
Parcours utilisateur complets. Playwright. Convention : `{workflow}.spec.ts`.

## FRONT-TST-04 — Structure des dossiers de tests
`tests/unit/`, `tests/integration/`, `tests/e2e/`, `tests/mocks/` (MSW handlers + fixtures).

## FRONT-TST-05 — Configuration Vitest globals : ne pas importer describe/it/vi
`describe`, `it`, `test`, `expect`, `beforeAll`, `afterEach`, `vi` sont disponibles globalement via `"vitest/globals"` dans `tsconfig.test.json`. Ne pas les importer manuellement. Setup : `server.listen()` dans `beforeAll`, `server.resetHandlers()` dans `afterEach`.

## FRONT-TST-06 — Pattern Hooks React Query : createWrapper avec QueryClient(retry: false)
```typescript
function createWrapper() {
  const queryClient = new QueryClient({ defaultOptions: { queries: { retry: false } } })
  return ({ children }) => <QueryClientProvider client={queryClient}>{children}</QueryClientProvider>
}
```

## FRONT-TST-07 — Pattern composants UI : render + userEvent + assertions RTL
`userEvent.setup()` pour les interactions. `screen.getByRole()` pour les éléments. `expect(element).toBeInTheDocument()`.

## FRONT-TST-08 — Pattern utilitaires : it.each pour tests paramétrés
`it.each([[input, expected]])('should format %s as %s', (input, expected) => { ... })`.

## FRONT-TST-09 — Pattern Stores Zustand : setState dans beforeEach
`beforeEach(() => useUIStore.setState({ sidebarOpen: false }))`. Tester les actions avec `act(() => result.current.toggleSidebar())`.

## FRONT-TST-10 — Pattern formulaires React Hook Form + Zod
Tester la validation en soumettant sans données (vérifier les messages d'erreur) puis avec données valides (vérifier l'appel à `onSubmit`).

## FRONT-TST-11 — Tests d'intégration : TestWrapper avec BrowserRouter + QueryClientProvider
Fournir un wrapper complet avec `BrowserRouter` et `QueryClientProvider(retry: false)`. Configurer MSW pour chaque scénario dans le test.

## FRONT-TST-12 — Tests E2E Playwright : data-testid pour les éléments critiques
`await page.fill('[data-testid="email-input"]', 'test@example.com')`. Configurer `playwright.config.ts` avec `baseURL`, `webServer` et `trace: 'on-first-retry'`.

## FRONT-TST-13 — Configuration MSW : handlers par endpoint
Définir les handlers dans `tests/mocks/handlers.ts`. Valider le body des POST. Retourner les statuts d'erreur appropriés (400, 401).

## FRONT-TST-14 — Commandes de test
`npm test` (tous), `npm run test:unit`, `npm run test:integration`, `npm run test:e2e`, `npm run test:watch`, `npm run test:coverage`.

## FRONT-TST-15 — Convention de nommage
Fichiers : `{name}.test.ts(x)`, `{feature}.integration.test.tsx`, `{workflow}.spec.ts`. Tests : `should {behavior} when {condition}`.

## FRONT-TST-16 — Pattern AAA obligatoire dans chaque test
Arrange (setup, render), Act (userEvent, mutations), Assert (`expect`). Un seul comportement par test.

## FRONT-TST-17 — data-testid pour les éléments critiques en E2E
`<button data-testid="submit-button">Submit</button>` + `screen.getByTestId('submit-button')`. Réserver aux éléments sans rôle sémantique ou ciblés en E2E.

## FRONT-TST-18 — Assertions privilégiées
RTL : `toBeInTheDocument()`, `toHaveTextContent('text')`. Playwright : `await expect(page.locator('h1')).toContainText('Expected')`.

## FRONT-TST-19 — Métriques de couverture
Global 70%, hooks/utilitaires 90%+, features 80%+, UI 70%+.

## FRONT-TST-20 — Métriques de performance
Unitaires < 10s, intégration < 30s, E2E < 5min.

## FRONT-TST-21 — Utilitaires de test
`customRender` avec providers (`QueryClientProvider` + `BrowserRouter`). Factories `createProduct(overrides)` pour les données de test. `server.listen({ onUnhandledRequest: 'error' })` pour détecter les requêtes non mockées.
