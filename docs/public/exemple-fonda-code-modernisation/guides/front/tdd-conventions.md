# Conventions Test First pour la Logique Métier React

Écrire les tests **avant** l'implémentation pour la logique métier uniquement. Cette approche Test First garantit que les composants business et la logique applicative sont correctement implémentés et testés en se concentrant sur les spécifications comportementales.

**Test First pour la logique métier** : Écrire les tests comportementaux avant le code, uniquement pour les features, hooks métier et la logique des composants. L'accent est mis sur la validation des spécifications métier. Les composants UI purs, routes et configuration peuvent être implémentés directement.

## FRONT-TDD-01 — Scope : ce qui doit être testé en priorité

### À Tester en Priorité (Test First)

- **Features métier** (ProductForm, UserProfile, OrderSummary)
- **Hooks personnalisés** (useProducts, useAuth, useCart)
- **Stores Zustand** (UI globale uniquement : theme, auth token, panier temporaire)
- **Composants avec logique** (ProductCard::calculateDiscount, OrderItem::formatPrice)
- **Validators métier** (validateEmail, validatePassword avec Zod)
- **Calculateurs** (PriceCalculator, TaxCalculator)
- **Utils avec logique** (formatters, validators, calculateurs)

## FRONT-TDD-02 — Scope : ce qui ne requiert pas de Test First

### Pas de Test First Obligatoire

- **Routes et pages** (tests d'intégration après implémentation)
- **Composants UI purs** (Button, Input sans logique business)
- **Configuration** (router.tsx, query-client.ts)
- **Types TypeScript** (sans logique)
- **Layouts statiques** (Header, Footer sans logique)

## FRONT-TDD-03 — Stratégie de mocking en Test First

**Cohérente avec la stratégie générale** (voir [Testing](testing.md)) :
- **MSW obligatoire** pour les API calls dans tous les tests
- **Pas de mock de composants React** (tester les vrais composants)
- **Mock aux frontières** seulement (APIs, browser APIs)
- **Tester les hooks directement** sans les mocker

## FRONT-TDD-04 — Architecture et flux à tester

D'après `docs/development/architecture.md`, le flux est :
```
User Interaction → Route → Feature → Hook → API → Store
User Interface ← Route ← Feature ← Hook ← API ← Store
```

**Composants à tester en priorité :**
- **Features Layer** : Orchestration de la logique métier et interactions utilisateur
- **Hooks Layer** : Gestion des données et logique React Query
- **Stores Layer** : État UI global uniquement (pas de logique métier)

## FRONT-TDD-05 — Étape 1 : Identifier la logique métier

Avant de coder, demandez-vous :
- Ce composant/hook contient-il de la logique métier ?
- Y a-t-il des règles de validation/calcul/transformation ?
- Cette logique peut-elle être testée unitairement ?

## FRONT-TDD-06 — Étape 2 : Écrire les tests de comportement

Écrivez les tests de comportement pour valider les spécifications métier.

```typescript
describe('ProductForm', () => {
  const props = { onSubmit: vi.fn(), isLoading: false }

  it('should validate required fields before submission', async () => {
    render(<ProductForm {...props} />)
    await user.click(screen.getByRole('button', { name: /créer/i }))
    
    expect(screen.getByText(/nom requis/i)).toBeInTheDocument()
    expect(props.onSubmit).not.toHaveBeenCalled()
  })

  it('should submit valid product data', async () => {
    render(<ProductForm {...props} />)
    
    await user.type(screen.getByLabelText(/nom/i), 'iPhone 15')
    await user.type(screen.getByLabelText(/prix/i), '999')
    await user.click(screen.getByRole('button', { name: /créer/i }))

    await waitFor(() => {
      expect(props.onSubmit).toHaveBeenCalledWith({ name: 'iPhone 15', price: 999 })
    })
  })
})
```

## FRONT-TDD-07 — Étape 3 : Implémenter pour faire passer les tests

```typescript
const productSchema = z.object({
  name: z.string().min(1, 'Nom requis'),
  price: z.number().min(0.01, 'Prix requis')
})

export function ProductForm({ onSubmit, isLoading }: ProductFormProps) {
  const form = useForm({ resolver: zodResolver(productSchema) })

  return (
    <form onSubmit={form.handleSubmit(onSubmit)}>
      <FormField name="name" label="Nom" register={form.register} error={form.formState.errors.name} />
      <FormField name="price" label="Prix" type="number" register={form.register} error={form.formState.errors.price} />
      
      <Button type="submit" disabled={isLoading}>
        {isLoading ? 'Création en cours...' : 'Créer'}
      </Button>
    </form>
  )
}
```

## FRONT-TDD-08 — Exemple : Hook de gestion des produits

```typescript
describe('useProducts', () => {
  it('should fetch products successfully', async () => {
    server.use(http.get('/api/products', () => HttpResponse.json([{ id: '1', name: 'iPhone' }])))
    
    const { result } = renderHook(() => useProducts(), { wrapper: createWrapper() })
    
    await waitFor(() => expect(result.current.isSuccess).toBe(true))
    expect(result.current.data).toHaveLength(1)
  })
  
  it('should handle fetch error', async () => {
    server.use(http.get('/api/products', () => HttpResponse.error()))
    const { result } = renderHook(() => useProducts(), { wrapper: createWrapper() })
    await waitFor(() => expect(result.current.isError).toBe(true))
  })
})

describe('useCreateProduct', () => {
  it('should create and invalidate cache', async () => {
    const { result } = renderHook(() => useCreateProduct(), { wrapper: createWrapper() })
    await result.current.mutateAsync({ name: 'New Product', price: 299 })
    expect(result.current.isSuccess).toBe(true)
  })
})
```

## FRONT-TDD-09 — Exemple : Tests de Store Zustand (UI uniquement)

```typescript
describe('useUIStore', () => {
  beforeEach(() => useUIStore.setState({ sidebarOpen: false, theme: 'light', authToken: null }))

  it('should toggle sidebar state', () => {
    const { result } = renderHook(() => useUIStore())
    
    act(() => result.current.toggleSidebar())
    expect(result.current.sidebarOpen).toBe(true)
    
    act(() => result.current.toggleSidebar())
    expect(result.current.sidebarOpen).toBe(false)
  })

  it('should manage auth token', () => {
    const { result } = renderHook(() => useUIStore())
    
    act(() => result.current.setAuthToken('jwt-123'))
    expect(result.current.isAuthenticated).toBe(true)
    
    act(() => result.current.clearAuth())
    expect(result.current.isAuthenticated).toBe(false)
  })
})
```

## FRONT-TDD-10 — Exemple : Tests de feature avec interactions complexes

```typescript
describe('ProductManagement Integration', () => {
  it('should complete full CRUD workflow', async () => {
    server.use(
      http.get('/api/products', () => HttpResponse.json([])),
      http.post('/api/products', ({ request }) => HttpResponse.json({ id: '1', ...request.json() }))
    )

    const user = userEvent.setup()
    render(<ProductManagement />, { wrapper: TestWrapper })

    expect(screen.getByText('Aucun produit')).toBeInTheDocument()
    
    await user.click(screen.getByRole('button', { name: /nouveau/i }))
    await user.type(screen.getByLabelText(/nom/i), 'iPhone')
    await user.click(screen.getByRole('button', { name: /créer/i }))

    await waitFor(() => expect(screen.getByText('iPhone')).toBeInTheDocument())
  })
  
  it('should handle update workflow', async () => {
    server.use(
      http.get('/api/products', () => HttpResponse.json([{ id: '1', name: 'iPhone 14' }])),
      http.put('/api/products/1', ({ request }) => HttpResponse.json({ id: '1', ...request.json() }))
    )

    const user = userEvent.setup()
    render(<ProductManagement />, { wrapper: TestWrapper })
    
    await waitFor(() => expect(screen.getByText('iPhone 14')).toBeInTheDocument())
    await user.click(screen.getByRole('button', { name: /modifier/i }))
    
    const nameInput = screen.getByDisplayValue('iPhone 14')
    await user.clear(nameInput)
    await user.type(nameInput, 'iPhone 14 Pro')
    await user.click(screen.getByRole('button', { name: /sauvegarder/i }))

    await waitFor(() => expect(screen.getByText('iPhone 14 Pro')).toBeInTheDocument())
  })
})
```

## FRONT-TDD-11 — Cycle Spécification-Implémentation-Validation

```
SPÉCIFICATION → Écrire les tests comportementaux basés sur les exigences métier
IMPLÉMENTATION → Développer la solution pour satisfaire les spécifications
VALIDATION → Vérifier que tous les comportements attendus fonctionnent
```

L'approche Test First se concentre sur :
- **Spécifier le comportement** attendu avant d'implémenter
- **Valider les exigences métier** via des tests comportementaux
- **Flexibilité d'implémentation** pour une solution complète

## FRONT-TDD-12 — Workflow complet en 5 étapes

1. **Identifier** la logique métier et ses spécifications (feature/hook)
2. **Spécifier** les comportements attendus via les tests (cas nominal + cas d'erreur)
3. **Implémenter** la solution complète pour satisfaire les spécifications
4. **Valider** que tous les comportements fonctionnent correctement
5. **Tests d'intégration** pour valider l'ensemble du workflow

**Caractéristiques de l'approche :**
- Implémentation complète acceptable dès le premier passage
- Focus sur les spécifications métier
- Flexibilité dans l'ordre d'écriture des tests (regroupement logique possible)

```typescript
// Test First - spécifier le comportement métier
it('displays initial count of 0', () => {
  render(<Counter />)
  expect(screen.getByText('Count: 0')).toBeInTheDocument()
})

it('increments count when clicked', async () => {
  const user = userEvent.setup()
  render(<Counter />)
  await user.click(screen.getByRole('button', { name: /increment/i }))
  expect(screen.getByText('Count: 1')).toBeInTheDocument()
})

// Implémentation pour satisfaire les spécifications
export function Counter() {
  const [count, setCount] = useState(0)
  return (
    <div>
      <div>Count: {count}</div>
      <Button onClick={() => setCount(count + 1)}>Increment</Button>
    </div>
  )
}
```

## FRONT-TDD-13 — Nommage des tests

- `should display initial state` - Cas nominal d'affichage
- `should validate required fields` - Cas de validation
- `should handle server error gracefully` - Cas d'erreur
- `should submit form with valid data` - Cas de soumission

## FRONT-TDD-14 — Cas de tests à couvrir par type

**Features** - Spécifications métier
- Rendu initial et états par défaut
- Interactions utilisateur (clics, saisies)
- Validations et règles métier
- États loading/error/success

**Hooks** - Logique de gestion des données
- État initial et valeurs par défaut
- Fetch, cache, mutations
- Gestion d'erreurs et timeouts
- Invalidation de cache

**Stores UI** - État global interface
- État initial et structure
- Actions UI (toggle, set)
- État dérivé (computed values)
- Persistance et reset

## FRONT-TDD-15 — Anti-pattern : tester l'implémentation au lieu du comportement

**Tests d'implémentation vs comportement**
```typescript
// Mauvais - détails d'implémentation
it('calls useState', () => {
  const spy = vi.spyOn(React, 'useState')
  expect(spy).toHaveBeenCalledWith(0)
})

// Bon - comportement utilisateur
it('displays initial count', () => {
  render(<Counter />)
  expect(screen.getByText('Count: 0')).toBeInTheDocument()
})
```

## FRONT-TDD-16 — Anti-pattern : ne pas vérifier les spécifications métier

**Validation des spécifications métier**
```typescript
// Mauvais - pas de vérification métier
it('submits form', () => {
  render(<Form onSubmit={vi.fn()} />)
  // Test incomplet
})

// Bon - vérifie les spécifications
it('calls onSubmit with validated data', async () => {
  const onSubmit = vi.fn()
  render(<Form onSubmit={onSubmit} />)
  
  await user.type(screen.getByLabelText(/name/i), 'iPhone')
  await user.click(screen.getByRole('button'))
  
  expect(onSubmit).toHaveBeenCalledWith({ name: 'iPhone' })
})
```

## FRONT-TDD-17 — Baby Steps : décomposition incrémentale

1. Test : Afficher "Aucun produit" → Implémentation
2. Test : Afficher un produit → Implémentation  
3. Test : Bouton "Ajouter au panier" → Implémentation
4. Test : État de chargement → Implémentation
5. Test : Gestion des erreurs → Implémentation
6. Test : Filtrage par catégorie → Implémentation
7. Test : Recherche par nom → Implémentation
8. Test : Pagination → Implémentation

## FRONT-TDD-18 — Règles des baby steps
- **Durée** : 5-15 minutes par feature
- **Si plus long** : décomposer en plus petites étapes
- **Commits fréquents** : Après chaque implémentation

```bash
git commit -m "test: add product filtering validation"
git commit -m "feat: implement category filtering"
git commit -m "refactor: extract filtering hook"
```

## FRONT-TDD-19 — Métriques : temps de cycle
- **Objectif** : Spécification complète d'une feature avant implémentation
- **Flexibilité** : Pas de contrainte de temps strict, focus sur la qualité des spécifications

## FRONT-TDD-20 — Métriques : couverture de tests
- Test First devrait naturellement donner 85%+ de couverture
- Si moins : vérifier qu'on spécifie bien tous les comportements métier

## FRONT-TDD-21 — Métriques : ratio test/code
- Généralement 1:1 à 2:1 (lignes de test / lignes de code)
- React a souvent un ratio plus élevé (setup MSW, providers, etc.)

Cette approche Test First garantit que votre logique métier dans les features, hooks et stores UI est solide et testée, en respectant l'architecture modulaire et les patterns React modernes du projet. Elle maintient la qualité et la fiabilité du code avec une approche pragmatique.