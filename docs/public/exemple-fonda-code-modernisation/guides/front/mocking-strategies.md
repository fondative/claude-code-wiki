# Mocking Strategies - React Frontend

Les doubles de test permettent d'isoler le code testé de ses dépendances. Dans React, privilegiez MSW pour les API calls et mockez uniquement aux bonnes frontières.

## FRONT-MOC-01 — Quand utiliser les mocks

- **Tests unitaires** : Mocker les dépendances externes (APIs, browser APIs)
- **Tests d'intégration** : Utiliser MSW pour les API calls
- **Tests de composants** : Minimiser le mocking, tester le comportement réel

## FRONT-MOC-02 — Types de doubles de test (Mock, Stub, Spy, Fake)

**Mock** - Vérifie les appels avec expectations
```typescript
const mockOnSubmit = vi.fn()
render(<LoginForm onSubmit={mockOnSubmit} />)
expected(mockOnSubmit).toHaveBeenCalledWith({ email: 'user@example.com' })
```

**Stub** - Retourne des valeurs prédéfinies
```typescript
const stubUser = { id: '1', name: 'John Doe' }
render(<UserProfile user={stubUser} />)
```

**Spy** - Surveillance des fonctions existantes  
```typescript
const consoleSpy = vi.spyOn(console, 'error').mockImplementation(() => {})
render(<ComponentWithError />)
expected(consoleSpy).toHaveBeenCalled()
consoleSpy.mockRestore()
```

**Fake** - Implémentation simplifiée
```typescript
const fakeStorage = {
  store: new Map(),
  getItem: key => fakeStorage.store.get(key) || null,
  setItem: (key, value) => fakeStorage.store.set(key, value)
}
```

## FRONT-MOC-03 — MSW : configuration de base

MSW est la solution privilégiée pour mocker les API calls.

```typescript
// handlers.ts
export const handlers = [
  http.get('/api/users', () => HttpResponse.json([{ id: '1', name: 'John' }])),
  http.post('/api/users', ({ request }) => HttpResponse.json({ id: '1', ...request.json() })),
  http.get('/api/protected', ({ request }) => 
    request.headers.get('Authorization')?.startsWith('Bearer ') 
      ? HttpResponse.json({ data: 'ok' }) : new HttpResponse(null, { status: 401 })
  )
]

// server.ts + setup.ts
import { setupServer } from 'msw/node'
export const server = setupServer(...handlers)
beforeAll(() => server.listen())
afterEach(() => server.resetHandlers())
afterAll(() => server.close())
```

## FRONT-MOC-04 — MSW : surcharge des handlers par test

```typescript
describe('UserList', () => {
  it('handles empty list', async () => {
    server.use(http.get('/api/users', () => HttpResponse.json([])))
    render(<UserList />)
    await waitFor(() => expect(screen.getByText(/no users found/i)).toBeInTheDocument())
  })

  it('handles server error', async () => {
    server.use(http.get('/api/users', () => new HttpResponse(null, { status: 500 })))
    render(<UserList />)
    await waitFor(() => expect(screen.getByText(/error loading/i)).toBeInTheDocument())
  })

  it('handles network error', async () => {
    server.use(http.get('/api/users', () => HttpResponse.error()))
    render(<UserList />)
    await waitFor(() => expect(screen.getByText(/network error/i)).toBeInTheDocument())
  })
})
```

## FRONT-MOC-05 — Couche composants React : ne pas mocker

**Principe** : Ne pas mocker les composants React

```typescript
// MAUVAIS
vi.mock('./UserCard', () => ({ UserCard: () => <div>Mocked</div> }))

// BON
it('displays user information', () => {
  render(<UserCard user={testUser} />)
  expect(screen.getByText(testUser.name)).toBeInTheDocument()
})

// Exception: composants très lourds
vi.mock('@/components/HeavyChart', () => ({
  HeavyChart: ({ data }) => <div data-testid="chart">{data.length} points</div>
}))
```

## FRONT-MOC-06 — Couche hooks React : hooks externes vs personnalisés

**Hooks externes**
```typescript
const mockNavigate = vi.fn()
vi.spyOn(router, 'useNavigate').mockReturnValue(mockNavigate)

it('navigates after login', async () => {
  render(<LoginForm />)
  // Perform login...
  expect(mockNavigate).toHaveBeenCalledWith('/home')
})
```

**Hooks personnalisés** - Tester directement
```typescript
it('fetches user data', async () => {
  const { result } = renderHook(() => useUser('1'), { wrapper: createQueryWrapper() })
  await waitFor(() => expect(result.current.user).toEqual(expectedUser))
})
```

## FRONT-MOC-07 — Couche React Query : utiliser MSW

**Utiliser MSW** au lieu de mocker React Query

```typescript
describe('useUser hook', () => {
  it('fetches user successfully', async () => {
    const { result } = renderHook(() => useUser('1'), { wrapper: createQueryWrapper() })
    await waitFor(() => {
      expect(result.current.isSuccess).toBe(true)
      expect(result.current.data).toEqual(expectedUser)
    })
  })
})
```

## FRONT-MOC-08 — Couche Zustand : réinitialiser entre tests

**Réinitialiser entre les tests**
```typescript
beforeEach(() => useUserStore.setState({ user: null, isAuthenticated: false }))

describe('useUserStore', () => {
  it('authenticates user', () => {
    const { result } = renderHook(() => useUserStore())
    act(() => result.current.login({ id: '1', name: 'John' }))
    
    expect(result.current.isAuthenticated).toBe(true)
    expect(result.current.user?.name).toBe('John')
  })
})
```

**Partial mocking pour tests de composants**
```typescript
beforeEach(() => {
  useUserStore.setState({ user: { id: '1', name: 'John' }, isAuthenticated: true })
})

it('displays user info', () => {
  render(<UserProfile />)
  expect(screen.getByText('John')).toBeInTheDocument()
})
```

## FRONT-MOC-09 — Couche React Hook Form : tester le comportement

**Tester le comportement** sans mocker React Hook Form

```typescript
describe('LoginForm', () => {
  it('validates and submits form', async () => {
    const user = userEvent.setup()
    const mockSubmit = vi.fn()
    render(<LoginForm onSubmit={mockSubmit} />)
    
    await user.type(screen.getByLabelText(/email/i), 'user@example.com')
    await user.type(screen.getByLabelText(/password/i), 'Password123!')
    await user.click(screen.getByRole('button', { name: /submit/i }))
    
    await waitFor(() => {
      expect(mockSubmit).toHaveBeenCalledWith({ email: 'user@example.com', password: 'Password123!' })
    })
  })

  it('shows validation errors', async () => {
    const user = userEvent.setup()
    render(<LoginForm onSubmit={vi.fn()} />)
    
    await user.click(screen.getByRole('button', { name: /submit/i }))
    
    expect(await screen.findByText(/email is required/i)).toBeInTheDocument()
  })
})
```

## FRONT-MOC-10 — Vitest : fonctions mock (création et vérifications)

**Création**
```typescript
const mockFn = vi.fn()                                    // Simple
const mockFn = vi.fn((x: number) => x * 2)                // Avec implémentation
const mockFn = vi.fn().mockReturnValue(42)                // Valeur de retour
const mockFn = vi.fn().mockResolvedValue({ data: 'ok' })  // Promise
```

**Vérifications**
```typescript
expect(mockFn).toHaveBeenCalled()
expect(mockFn).toHaveBeenCalledTimes(2)
expect(mockFn).toHaveBeenCalledWith('arg1', 'arg2')
expect(mockFn).toHaveBeenLastCalledWith('arg3')
expected(mockFn.mock.calls[0][0]).toBe('arg1')
```

**Comportement dynamique**
```typescript
const mockFn = vi.fn()
  .mockReturnValueOnce('first')
  .mockReturnValueOnce('second')
  .mockReturnValue('default')
```

## FRONT-MOC-11 — Vitest : mocker des modules (complet et partiel)

**Mock complet**
```typescript
vi.mock('@/utils/analytics', () => ({
  trackEvent: vi.fn(),
  trackPageView: vi.fn()
}))

it('tracks button click', () => {
  render(<Button onClick={() => analytics.trackEvent('click')} />)
  fireEvent.click(screen.getByRole('button'))
  expect(analytics.trackEvent).toHaveBeenCalledWith('click')
})
```

**Mock partiel**
```typescript
vi.mock('@/utils/helpers', async (importOriginal) => {
  const actual = await importOriginal()
  return { ...actual, expensiveFunction: vi.fn().mockReturnValue('mocked') }
})
```

## FRONT-MOC-12 — Vitest : mocker les timers

```typescript
describe('Component with timer', () => {
  beforeEach(() => vi.useFakeTimers())
  afterEach(() => vi.useRealTimers())

  it('shows message after delay', () => {
    render(<DelayedMessage />)
    expect(screen.queryByText(/hello/i)).not.toBeInTheDocument()
    
    vi.advanceTimersByTime(1000)
    expect(screen.getByText(/hello/i)).toBeInTheDocument()
  })

  it('auto-refreshes every 5 seconds', () => {
    const mockRefresh = vi.fn()
    render(<AutoRefresh onRefresh={mockRefresh} />)
    
    vi.advanceTimersByTime(5000)
    expect(mockRefresh).toHaveBeenCalledTimes(1)
    
    vi.advanceTimersByTime(5000)
    expect(mockRefresh).toHaveBeenCalledTimes(2)
  })
})
```

## FRONT-MOC-13 — Vitest : mocker les dates

```typescript
describe('DateComponent', () => {
  beforeEach(() => vi.setSystemTime(new Date('2024-01-15')))
  afterEach(() => vi.useRealTimers())

  it('displays current date', () => {
    render(<DateDisplay />)
    expect(screen.getByText(/january 15, 2024/i)).toBeInTheDocument()
  })
})
```

## FRONT-MOC-14 — Vitest : mocker les Browser APIs

Utiliser `globalThis` au lieu de `global` pour mocker les APIs globales et éviter les erreurs TypeScript.

```typescript
describe('Browser APIs', () => {
  it('mocks window.location', () => {
    Object.defineProperty(window, 'location', {
      value: { ...window.location, href: 'https://example.com' },
      writable: true
    })
  })

  it('mocks navigator.geolocation', () => {
    Object.defineProperty(navigator, 'geolocation', {
      value: {
        getCurrentPosition: vi.fn(success => success({ coords: { latitude: 48.8566 } }))
      }
    })
  })

  it('mocks localStorage', () => {
    // Utiliser globalThis au lieu de global
    const originalLocalStorage = globalThis.localStorage
    Object.defineProperty(globalThis, 'localStorage', {
      value: { getItem: vi.fn(), setItem: vi.fn(), clear: vi.fn() },
      writable: true
    })
    
    // Restaurer l'original après le test
    Object.defineProperty(globalThis, 'localStorage', {
      value: originalLocalStorage,
      writable: true
    })
  })
})
```

## FRONT-MOC-15 — Bonne pratique : MSW pour les API calls
```typescript
it('handles API error', async () => {
  server.use(http.get('/api/data', () => new HttpResponse(null, { status: 500 })))
  render(<Component />)
  await waitFor(() => expect(screen.getByText(/error/i)).toBeInTheDocument())
})
```

## FRONT-MOC-16 — Bonne pratique : mocker aux frontières seulement
```typescript
// BON - Mock à la frontière
server.use(http.get('/api/users', () => HttpResponse.json(mockUsers)))
```

## FRONT-MOC-17 — Bonne pratique : nettoyer les mocks
```typescript
describe('Component', () => {
  const mockFn = vi.fn()
  afterEach(() => mockFn.mockClear())
  afterAll(() => mockFn.mockRestore())
})
```

## FRONT-MOC-18 — Anti-pattern : over-mocking
```typescript
// MAUVAIS - Trop de mocks
vi.mock('react-router')
vi.mock('@/hooks/useUser')
vi.mock('@/components/UserCard')

// BON - MSW pour APIs, tester directement
```

## FRONT-MOC-19 — Anti-pattern : mocker les implémentations internes
```typescript
// MAUVAIS
vi.spyOn(component, 'handleClick')
expect(component.handleClick).toHaveBeenCalled()

// BON
Await user.click(screen.getByRole('button'))
expected(screen.getByText(/success/i)).toBeInTheDocument()
```

## FRONT-MOC-20 — Anti-pattern : assertions trop strictes
```typescript
// MAUVAIS
expect(mockFn).toHaveBeenCalledWith('exact string', { exact: 'object' })

// BON
expected(mockFn).toHaveBeenCalledWith(
  expect.stringContaining('string'),
  expect.objectContaining({ key: 'value' })
)
```

## FRONT-MOC-21 — Exemple complet : formulaire avec soumission API

**Formulaire avec soumission API**
```typescript
describe('LoginForm', () => {
  it('submits form successfully', async () => {
    const user = userEvent.setup()
    const mockOnSuccess = vi.fn()
    render(<LoginForm onSuccess={mockOnSuccess} />)
    
    await user.type(screen.getByLabelText(/email/i), 'user@example.com')
    await user.type(screen.getByLabelText(/password/i), 'Password123!')
    await user.click(screen.getByRole('button', { name: /sign in/i }))
    
    await waitFor(() => {
      expect(mockOnSuccess).toHaveBeenCalledWith({
        token: 'fake-jwt-token',
        user: expect.objectContaining({ email: 'user@example.com' })
      })
    })
  })

  it('displays error on invalid credentials', async () => {
    server.use(http.post('/api/auth/login', () => HttpResponse.json({ error: 'Invalid credentials' }, { status: 401 })))
    
    const user = userEvent.setup()
    render(<LoginForm onSuccess={vi.fn()} />)
    
    await user.type(screen.getByLabelText(/email/i), 'wrong@example.com')
    await user.click(screen.getByRole('button', { name: /sign in/i }))
    
    expect(await screen.findByRole('alert')).toHaveTextContent(/invalid credentials/i)
  })
})
```

## FRONT-MOC-22 — Exemple complet : hook avec debouncing
```typescript
describe('useSearch', () => {
  it('debounces search query', async () => {
    vi.useFakeTimers()
    const { result } = renderHook(() => useSearch(), { wrapper: createWrapper() })
    
    // Changements rapides
    act(() => result.current.setQuery('a'))
    act(() => result.current.setQuery('ab'))
    act(() => result.current.setQuery('abc'))
    
    expect(result.current.isLoading).toBe(false) // Pas encore de requête
    
    act(() => vi.advanceTimersByTime(500))
    
    await waitFor(() => expect(result.current.results).toBeDefined())
    vi.useRealTimers()
  })
})
```

## FRONT-MOC-23 — Checklist de mocking

- [ ] Est-ce vraiment nécessaire ?
- [ ] MSW possible au lieu d'un mock ?
- [ ] Mock à la bonne frontière ?
- [ ] Test comportement vs implémentation ?
- [ ] Nettoyage des mocks nécessaire ?
- [ ] Test résistant aux changements ?

## FRONT-MOC-24 — Priorités de mocking

1. MSW pour APIs
2. Browser APIs (localStorage, fetch)
3. Services externes (analytics)
4. Timers si nécessaire
5. Modules en dernier recours

## FRONT-MOC-25 — Règles d'or du mocking

1. MSW pour toutes les API calls
2. Mock aux frontières (APIs, navigateur)
3. Tester vrais composants/hooks
4. Nettoyer entre tests
5. Pas d'over-mocking
6. Pas de mocking d'implémentation

---

**Voir aussi :**
- [Testing Strategy](./testing.md) - Vue d'ensemble et configuration
- [Test First Conventions](./tdd-conventions.md) - Méthodologie Test First
