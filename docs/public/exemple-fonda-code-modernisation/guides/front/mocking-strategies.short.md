# Mocking Strategies - React Frontend

## FRONT-MOC-01 — Quand utiliser les mocks
Tests unitaires : dépendances externes (APIs, browser APIs). Tests d'intégration : MSW pour les API calls. Tests de composants : mocking minimal, comportement réel.

## FRONT-MOC-02 — Types de doubles de test
Mock (`vi.fn()` + vérification d'appels), Stub (valeur prédéfinie sans vérification), Spy (`vi.spyOn()` + restauration), Fake (implémentation simplifiée comme `Map` pour localStorage).

## FRONT-MOC-03 — MSW : configuration de base
`setupServer(...handlers)` dans `server.ts`. Setup global : `beforeAll(() => server.listen())`, `afterEach(() => server.resetHandlers())`, `afterAll(() => server.close())`.

## FRONT-MOC-04 — MSW : surcharge des handlers par test
`server.use(http.get('/api/users', () => HttpResponse.json([])))` pour chaque scénario. MSW gère liste vide, erreur 500, erreur réseau (`HttpResponse.error()`).

## FRONT-MOC-05 — Couche composants React : ne jamais mocker
Tester les vrais composants. Exception : composants très lourds (`HeavyChart`) mockés avec un `data-testid` pour vérification.

## FRONT-MOC-06 — Couche hooks : hooks externes vs personnalisés
Hooks externes (useNavigate) : `vi.spyOn(router, 'useNavigate').mockReturnValue(mockNavigate)`. Hooks personnalisés : tester directement avec `renderHook()`.

## FRONT-MOC-07 — Couche React Query : utiliser MSW, pas de mock de useQuery
Utiliser MSW pour les appels API. Ne jamais mocker `useQuery`, `useMutation` directement.

## FRONT-MOC-08 — Couche Zustand : réinitialiser via setState dans beforeEach
`beforeEach(() => useUserStore.setState({ user: null, isAuthenticated: false }))`. Pour les tests de composants : pré-remplir le store avec `setState({ user: { id: '1' }, isAuthenticated: true })`.

## FRONT-MOC-09 — Couche React Hook Form : tester le comportement, pas le hook
Ne pas mocker react-hook-form. Interagir via `userEvent` (type, click) et vérifier les résultats observables (messages d'erreur, appel à `onSubmit`).

## FRONT-MOC-10 — Vitest : fonctions mock (création et vérifications)
`vi.fn()`, `.mockReturnValue(42)`, `.mockResolvedValue({})`, `.mockReturnValueOnce('first')`. Vérifications : `toHaveBeenCalled()`, `toHaveBeenCalledWith()`, `toHaveBeenCalledTimes(2)`.

## FRONT-MOC-11 — Vitest : mocker des modules (complet et partiel)
Complet : `vi.mock('@/utils/analytics', () => ({ trackEvent: vi.fn() }))`. Partiel : `vi.mock('@/utils/helpers', async (importOriginal) => { const actual = await importOriginal(); return { ...actual, fn: vi.fn() } })`.

## FRONT-MOC-12 — Vitest : mocker les timers
`beforeEach(() => vi.useFakeTimers())`, `afterEach(() => vi.useRealTimers())`. `vi.advanceTimersByTime(1000)` pour avancer le temps.

## FRONT-MOC-13 — Vitest : mocker les dates
`vi.setSystemTime(new Date('2024-01-15'))` dans `beforeEach`. Restaurer avec `vi.useRealTimers()` dans `afterEach`.

## FRONT-MOC-14 — Vitest : mocker les Browser APIs avec globalThis
Utiliser `globalThis` (pas `global`) pour éviter les erreurs TypeScript. Toujours restaurer l'original après le test.

## FRONT-MOC-15 — Bonne pratique : MSW pour les API calls
`server.use(http.get('/api/data', () => new HttpResponse(null, { status: 500 })))` + `await waitFor(() => expect(screen.getByText(/error/i)).toBeInTheDocument())`.

## FRONT-MOC-16 — Bonne pratique : mocker aux frontières seulement
`server.use(http.get('/api/users', () => HttpResponse.json(mockUsers)))`. Pas de mock dans les couches internes.

## FRONT-MOC-17 — Bonne pratique : nettoyer les mocks
`afterEach(() => mockFn.mockClear())` pour réinitialiser les appels. `afterAll(() => mockFn.mockRestore())` pour restaurer l'original.

## FRONT-MOC-18 — Anti-pattern : over-mocking
Ne pas `vi.mock('react-router')`, `vi.mock('@/hooks/useUser')`, `vi.mock('@/components/UserCard')` ensemble. Utiliser MSW et tester les vrais composants.

## FRONT-MOC-19 — Anti-pattern : mocker les implémentations internes
Ne pas `vi.spyOn(component, 'handleClick')`. Tester le comportement observable : `await user.click(button)` → `expect(screen.getByText(/success/i)).toBeInTheDocument()`.

## FRONT-MOC-20 — Anti-pattern : assertions trop strictes
Préférer `expect.stringContaining('string')` et `expect.objectContaining({ key: 'value' })` aux correspondances exactes fragiles.

## FRONT-MOC-21 — Exemple complet : formulaire avec soumission API
Tester la soumission réussie (MSW retourne token) et les erreurs (MSW retourne 401). Vérifier que `mockOnSuccess` est appelé avec les bonnes données.

## FRONT-MOC-22 — Exemple complet : hook avec debouncing
`vi.useFakeTimers()` → changements rapides → vérifier `isLoading === false` → `vi.advanceTimersByTime(500)` → vérifier que les résultats arrivent.

## FRONT-MOC-23 — Checklist de mocking
Est-ce vraiment nécessaire ? MSW possible ? Mock à la bonne frontière ? Test comportement vs implémentation ? Nettoyage prévu ? Test résistant aux changements ?

## FRONT-MOC-24 — Priorités de mocking
1. MSW pour APIs. 2. Browser APIs (localStorage, fetch). 3. Services externes (analytics). 4. Timers si nécessaire. 5. Modules en dernier recours.

## FRONT-MOC-25 — Règles d'or du mocking
1. MSW pour toutes les API calls. 2. Mock aux frontières. 3. Tester vrais composants/hooks. 4. Nettoyer entre tests. 5. Pas d'over-mocking. 6. Pas de mocking d'implémentation.
