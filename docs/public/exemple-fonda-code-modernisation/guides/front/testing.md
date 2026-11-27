# Testing Strategy

Stratégie pyramide avec tests unitaires (70%), intégration (20%) et E2E (10%). Couverture cible > 80% avec approche Test First pour la logique métier.

## FRONT-TST-01 — Tests unitaires

Tests pour hooks, utilitaires, composants isolés. Outils : Vitest + @testing-library/react. Convention de nommage : `{name}.test.ts(x)`. Localisation : `tests/unit/`.

## FRONT-TST-02 — Tests d'intégration

Tests pour features complètes et workflows API. Outils : Vitest + React Testing Library + MSW. Convention de nommage : `{feature}.integration.test.tsx`. Localisation : `tests/integration/`.

## FRONT-TST-03 — Tests E2E

Parcours utilisateur complets. Outil : Playwright. Convention de nommage : `{workflow}.spec.ts`. Localisation : `tests/e2e/`.

## FRONT-TST-04 — Structure des dossiers de tests

```
tests/
├── unit/           # Hooks, utilitaires, composants isolés
├── integration/    # Features complètes avec workflows
├── e2e/           # Parcours utilisateur (Playwright)
└── mocks/         # MSW handlers + fixtures
```

## FRONT-TST-05 — Configuration Vitest globals

### Globals Vitest

Les fonctions de test sont disponibles globalement grâce à `"vitest/globals"` dans `tsconfig.test.json`. **Ne pas importer** :
- `describe`, `it`, `test`, `expect`
- `beforeAll`, `afterAll`, `beforeEach`, `afterEach`
- `vi` (pour les mocks)

```typescript
// tests/setup.ts
import '@testing-library/jest-dom'
import { cleanup } from '@testing-library/react'
import { server } from './mocks/server'

beforeAll(() => server.listen())
afterEach(() => { cleanup(); server.resetHandlers() })
afterAll(() => server.close())

Object.defineProperty(window, 'matchMedia', {
  value: vi.fn(() => ({ matches: false, addListener: vi.fn() }))
})
```

## FRONT-TST-06 — Pattern : Hooks React Query

```typescript
function createWrapper() {
  const queryClient = new QueryClient({ defaultOptions: { queries: { retry: false } } })
  return ({ children }: { children: React.ReactNode }) => <QueryClientProvider client={queryClient}>{children}</QueryClientProvider>
}

describe('useProducts', () => {
  it('should fetch products successfully', async () => {
    server.use(http.get('/api/products', () => HttpResponse.json([{ id: '1', name: 'Product 1' }])))
    const { result } = renderHook(() => useProducts(), { wrapper: createWrapper() })
    
    await waitFor(() => expect(result.current.isSuccess).toBe(true))
    expect(result.current.data).toHaveLength(1)
  })
})
```

## FRONT-TST-07 — Pattern : Composants UI

```typescript
describe('Button', () => {
  it('should render and handle clicks', async () => {
    const handleClick = vi.fn()
    const user = userEvent.setup()
    render(<Button onClick={handleClick}>Click me</Button>)
    
    expect(screen.getByRole('button', { name: 'Click me' })).toBeInTheDocument()
    await user.click(screen.getByRole('button'))
    expect(handleClick).toHaveBeenCalledOnce()
  })
})
```

## FRONT-TST-08 — Pattern : Utilitaires

```typescript
describe('formatPrice', () => {
  it.each([
    [1234.56, '1 234,56 €'],
    [0, '0,00 €'],
    [999, '999,00 €']
  ])('should format %d as %s', (input, expected) => {
    expect(formatPrice(input)).toBe(expected)
  })
})

describe('validateEmail', () => {
  it.each([
    ['valid@email.com', true],
    ['invalid.email', false]
  ])('should validate %s as %s', (email, expected) => {
    expect(validateEmail(email)).toBe(expected)
  })
})
```

## FRONT-TST-09 — Pattern : Stores Zustand

```typescript
describe('useUIStore', () => {
  beforeEach(() => useUIStore.setState({ sidebarOpen: false, theme: 'light' }))

  it('should manage UI state', () => {
    const { result } = renderHook(() => useUIStore())

    act(() => result.current.toggleSidebar())
    expect(result.current.sidebarOpen).toBe(true)

    act(() => result.current.setTheme('dark'))
    expect(result.current.theme).toBe('dark')
  })
})
```

## FRONT-TST-10 — Pattern : Formulaires (React Hook Form + Zod)

```typescript
describe('LoginForm', () => {
  const defaultProps = { onSubmit: vi.fn(), isLoading: false }

  beforeEach(() => vi.clearAllMocks())

  it('should validate and submit form', async () => {
    const user = userEvent.setup()
    render(<LoginForm {...defaultProps} />)

    // Submit without data
    await user.click(screen.getByRole('button', { name: /se connecter/i }))
    await waitFor(() => {
      expect(screen.getByText(/email requis/i)).toBeInTheDocument()
    })

    // Submit with valid data
    await user.type(screen.getByLabelText(/email/i), 'user@example.com')
    await user.type(screen.getByLabelText(/mot de passe/i), 'Password123!')
    await user.click(screen.getByRole('button', { name: /se connecter/i }))

    await waitFor(() => {
      expect(defaultProps.onSubmit).toHaveBeenCalledWith({ email: 'user@example.com', password: 'Password123!' })
    })
  })
})
```

## FRONT-TST-11 — Tests d'intégration : Feature complète

```typescript
// Tests de features complètes
function TestWrapper({ children }: { children: React.ReactNode }) {
  const queryClient = new QueryClient({ defaultOptions: { queries: { retry: false } } })
  return (
    <BrowserRouter>
      <QueryClientProvider client={queryClient}>{children}</QueryClientProvider>
    </BrowserRouter>
  )
}

describe('ProductManagement Integration', () => {
  it('should complete CRUD workflow', async () => {
    server.use(
      http.get('/api/products', () => HttpResponse.json([])),
      http.post('/api/products', () => HttpResponse.json({ id: '1', name: 'New Product' }))
    )

    const user = userEvent.setup()
    render(<ProductManagement />, { wrapper: TestWrapper })

    expect(screen.getByText('Aucun produit')).toBeInTheDocument()
    
    await user.click(screen.getByRole('button', { name: 'Nouveau produit' }))
    await user.type(screen.getByLabelText('Nom'), 'New Product')
    await user.click(screen.getByRole('button', { name: 'Créer' }))

    await waitFor(() => expect(screen.getByText('New Product')).toBeInTheDocument())
  })
})
```

## FRONT-TST-12 — Tests E2E avec Playwright

```typescript
// playwright.config.ts
export default defineConfig({
  testDir: './tests/e2e',
  use: { baseURL: 'http://localhost:5173', trace: 'on-first-retry' },
  webServer: { command: 'npm run dev', port: 5173 },
  projects: [{ name: 'chromium', use: devices['Desktop Chrome'] }]
})

// auth.spec.ts
test.describe('Authentication', () => {
  test('should login successfully', async ({ page }) => {
    await page.goto('/login')
    await page.fill('[data-testid="email-input"]', 'test@example.com')
    await page.fill('[data-testid="password-input"]', 'password123')
    await page.click('[data-testid="login-button"]')
    
    await expect(page).toHaveURL('/dashboard')
    await expect(page.locator('[data-testid="user-menu"]')).toBeVisible()
  })
})
```

## FRONT-TST-13 — Configuration MSW

```typescript
// tests/mocks/handlers.ts
export const handlers = [
  http.get('/api/products', ({ request }) => {
    const url = new URL(request.url)
    const search = url.searchParams.get('search')
    let filtered = products.filter(p => 
      search ? p.name.includes(search) : true
    )
    return HttpResponse.json(filtered)
  }),
  
  http.post('/api/products', async ({ request }) => {
    const body = await request.json()
    if (!body.name) return HttpResponse.json({ error: 'Name required' }, { status: 400 })
    return HttpResponse.json({ id: crypto.randomUUID(), ...body }, { status: 201 })
  }),
  
  http.post('/api/auth/login', async ({ request }) => {
    const { email, password } = await request.json()
    if (email === 'user@example.com' && password === 'password123') {
      return HttpResponse.json({ token: 'fake-jwt', user: { email } })
    }
    return HttpResponse.json({ error: 'Invalid credentials' }, { status: 401 })
  })
]

// tests/mocks/server.ts
import { setupServer } from 'msw/node'
export const server = setupServer(...handlers)
```

## FRONT-TST-14 — Commandes de test

```json
// package.json scripts
{
  "lint": "eslint .",
  "typecheck": "tsc -b --noEmit",
  "test": "vitest",
  "test:unit": "vitest tests/unit",
  "test:integration": "vitest tests/integration",
  "test:e2e": "playwright test",
  "test:watch": "vitest --watch",
  "test:coverage": "vitest --coverage"
}
```

```bash
# Exécution
npm run lint          # Vérification du code (ESLint)
npm run typecheck     # Vérification des types TypeScript
npm test              # Tous les tests
npm run test:unit     # Tests unitaires
npm run test:integration # Tests d'intégration
npm run test:e2e      # Tests E2E (si configuré avec Playwright)
npm run test:watch    # Mode watch pour développement
npm run test:coverage # Couverture de code
```

## FRONT-TST-15 — Convention de nommage

**Nommage**
- Fichiers : `{name}.test.ts(x)`, `{feature}.integration.test.tsx`, `{workflow}.spec.ts`
- Tests : `should {behavior} when {condition}`

## FRONT-TST-16 — Convention structure AAA

**Structure AAA**
```typescript
describe('Component', () => {
  it('should do something when condition', async () => {
    // Arrange
    const user = userEvent.setup()
    render(<Component prop="value" />)
    
    // Act
    await user.click(screen.getByRole('button'))
    
    // Assert
    expect(screen.getByText('Result')).toBeInTheDocument()
  })
})
```

## FRONT-TST-17 — Convention data-testid

**Test IDs pour éléments critiques**
```tsx
<button data-testid="submit-button">Submit</button>
screen.getByTestId('submit-button')
```

## FRONT-TST-18 — Convention assertions privilégiées

**Assertions privilégiées**
```typescript
// React Testing Library
expect(element).toBeInTheDocument()
expect(element).toHaveTextContent('text')

// Playwright
await expect(page.locator('h1')).toContainText('Expected')
```

## FRONT-TST-19 — Métriques de couverture

**Couverture**
- Global : 70%
- Hooks/utilitaires : 90%+
- Features : 80%+
- UI : 70%+

## FRONT-TST-20 — Métriques de performance

**Performance**
- Unitaires : < 10s
- Intégration : < 30s
- E2E : < 5min

## FRONT-TST-21 — Utilitaires de test

```typescript
// tests/utils/test-utils.tsx - Custom render avec providers
const TestProviders = ({ children, initialRoute = '/' }) => {
  const queryClient = new QueryClient({ defaultOptions: { queries: { retry: false } } })
  return (
    <QueryClientProvider client={queryClient}>
      <BrowserRouter>{children}</BrowserRouter>
    </QueryClientProvider>
  )
}

const customRender = (ui, options = {}) => {
  const { initialRoute, ...renderOptions } = options
  return render(ui, {
    wrapper: ({ children }) => <TestProviders initialRoute={initialRoute}>{children}</TestProviders>,
    ...renderOptions
  })
}

export * from '@testing-library/react'
export { customRender as render }

// tests/utils/factories.ts - Données de test
export function createProduct(overrides = {}) {
  return {
    id: crypto.randomUUID(),
    name: 'Test Product',
    price: 99,
    ...overrides
  }
}
```

**Résolution de problèmes**
```bash
# MSW
beforeAll(() => server.listen({ onUnhandledRequest: 'error' }))

# React Testing Library
await waitFor(() => expect(screen.getByText('Loaded')).toBeInTheDocument())

# Playwright debug
npx playwright test --debug
```

---

**Voir aussi :**
- [Test First Conventions](./tdd-conventions.md) - Méthodologie Test First
- [Mocking Strategies](./mocking-strategies.md) - Techniques avancées MSW
