# Documentation de Code - JSDoc / TSDoc

La documentation de code suit une approche **pragmatique** : documenter ce qui apporte de la valeur, pas ce qui est évident. Le typage TypeScript remplace déjà une grande partie de la documentation traditionnelle. JSDoc/TSDoc vient compléter là où les types seuls ne suffisent pas.

| Situation | Action |
|-----------|--------|
| Le type explique tout seul | Pas de documentation |
| Logique métier complexe | TSDoc obligatoire |
| Effet de bord non évident | Commentaire inline |
| API publique (hooks, utils) | TSDoc avec `@example` |
| Workaround ou hack | Commentaire `// NOTE:` |

## FRONT-DOC-01 — Quand Documenter : TSDoc OBLIGATOIRE

- **Hooks métier complexes** avec logique de calcul ou orchestration
- **Fonctions utilitaires** (formatters, validators, transformers)
- **Types de données complexes** (plus de 3 propriétés non évidentes)
- **Composants features complexes** avec logique métier intégrée
- **Fonctions avec effets de bord** (mutations, stockage, navigation)

## FRONT-DOC-02 — Quand Documenter : TSDoc OPTIONNEL

- Composants pages simples
- Hooks d'API basiques (wrappers React Query)
- Types/interfaces simples et évidentes

## FRONT-DOC-03 — Quand Documenter : PAS de documentation

- Composants UI de base (`@/components/ui/`)
- Code auto-descriptif (getters, setters, pages simples)
- Types dont les noms de propriétés sont explicites

## FRONT-DOC-04 — Tags JSDoc / TSDoc Essentiels

### Référence rapide

| Tag | Usage | Obligatoire |
|-----|-------|-------------|
| `@param` | Paramètres de fonction | Seulement si le type ne suffit pas |
| `@returns` | Valeur de retour | Seulement si non évident |
| `@example` | Exemple d'utilisation | Pour hooks et utils publics |
| `@throws` | Erreurs possibles | Si la fonction throw |
| `@see` | Référence croisée | Pour lier des éléments liés |
| `@deprecated` | Code obsolète | Toujours avec alternative |
| `@default` | Valeur par défaut | Pour les props optionnelles |
| `@template` | Paramètre générique | Pour les fonctions/types génériques |
| `@link` | Lien inline vers un symbole | Pour référencer dans une description |

### Tags à NE PAS utiliser

- `@type` — TypeScript le gère
- `@typedef` — utiliser `interface` ou `type` à la place
- `@callback` — utiliser un type fonction TypeScript
- `@property` / `@prop` — les interfaces TypeScript suffisent
- `@class` / `@constructor` — pas de classes dans la stack

## FRONT-DOC-05 — Tag `@param` — Documenter les paramètres

Utiliser `@param` uniquement quand le nom et le type ne suffisent pas à comprendre l'usage.

### Description simple (une ligne)

```typescript
/** Formats a price in euros with 2 decimal places */
export function formatPrice(amount: number): string {
  return `${amount.toFixed(2)} €`;
}
```

### Description multi-lignes

```typescript
/**
 * Calculates the total workout duration including rest periods.
 *
 * Rest periods are inferred from gaps between exercise timestamps.
 * Returns 0 if the session has no exercises.
 */
export function calculateSessionDuration(session: WorkoutSession): number {
  // ...
}
```

```typescript
// Bon — le paramètre nécessite du contexte
/**
 * Retries a failed API request with exponential backoff.
 *
 * @param maxRetries - Maximum number of retry attempts before giving up
 * @param baseDelay - Initial delay in ms, doubled after each attempt
 */
export function withRetry<T>(
  fn: () => Promise<T>,
  maxRetries = 3,
  baseDelay = 1000
): Promise<T> {
  // ...
}

// Mauvais — les types et noms sont déjà clairs
/**
 * @param userId - The user id       ← inutile
 * @param email - The email string   ← inutile
 */
export function updateUser(userId: string, email: string): Promise<User> {
  // ...
}
```

## FRONT-DOC-06 — Tag `@returns` — Documenter le retour

Utiliser `@returns` quand le type de retour seul ne décrit pas assez la valeur.

```typescript
/**
 * Resolves the deeplink URL into a navigation route.
 *
 * @returns The matching route config, or null if the link is not recognized
 */
export function resolveDeeplink(url: string): RouteConfig | null {
  // ...
}
```

## FRONT-DOC-07 — Tag `@example` — Exemples d'utilisation

Obligatoire pour les hooks et utilitaires publics. L'exemple doit être concis et exécutable.

```typescript
/**
 * Debounces a callback with a configurable delay.
 *
 * @param callback - Function to debounce
 * @param delay - Delay in milliseconds
 * @returns Debounced version of the callback
 *
 * @example
 * ```tsx
 * function SearchBar() {
 *   const [query, setQuery] = useState('');
 *   const debouncedSearch = useDebounce(setQuery, 300);
 *
 *   return <TextInput onChangeText={debouncedSearch} />;
 * }
 * ```
 */
export function useDebounce<T extends (...args: unknown[]) => void>(
  callback: T,
  delay: number
): T {
  // ...
}
```

## FRONT-DOC-08 — Tag `@throws` — Erreurs possibles

```typescript
/**
 * Parses and validates the API response against the expected schema.
 *
 * @throws {ZodError} When response data does not match the schema
 * @throws {ApiError} When the server returns a non-2xx status
 */
export async function fetchAndValidate<T>(
  url: string,
  schema: z.ZodSchema<T>
): Promise<T> {
  // ...
}
```

## FRONT-DOC-09 — Tag `@deprecated` — Code obsolète

Toujours indiquer l'alternative à utiliser.

```typescript
/**
 * @deprecated Use {@link useAuthStore} from `@/stores/auth-store` instead.
 * Will be removed in v3.0.
 */
export function useAuth(): AuthState {
  // ...
}
```

## FRONT-DOC-10 — Tags `@see` et `{@link}` — Références croisées

```typescript
/**
 * Low-level API client wrapper. Prefer using React Query hooks for data fetching.
 *
 * @see {@link useProducts} for the recommended way to fetch products
 * @see docs/development/api-integration.md for full API documentation
 */
export const apiClient = createApiClient(config);
```

## FRONT-DOC-11 — Tag `@template` — Génériques

```typescript
/**
 * Creates a type-safe Zustand store with built-in persistence.
 *
 * @template T - Shape of the store state
 *
 * @example
 * ```ts
 * const useSettingsStore = createPersistedStore<SettingsState>('settings', {
 *   theme: 'light',
 *   language: 'fr',
 * });
 * ```
 */
export function createPersistedStore<T>(key: string, initialState: T) {
  // ...
}
```

## FRONT-DOC-12 — Tag `@default` — Valeurs par défaut des props

```typescript
export interface PaginationProps {
  /** Current active page */
  page: number;
  /** Total number of pages */
  totalPages: number;
  /** Number of page buttons to display @default 5 */
  visiblePages?: number;
  /** Called when user selects a page */
  onPageChange: (page: number) => void;
}
```

## FRONT-DOC-13 — Patterns par Type de Code : Hooks métier

```typescript
/**
 * Manages the shopping cart state with optimistic updates.
 *
 * Handles add/remove/update operations and syncs with the server.
 * Uses optimistic updates for instant UI feedback.
 *
 * @example
 * ```tsx
 * function ProductPage({ product }: Props) {
 *   const { addItem, isAdding } = useCart();
 *
 *   return (
 *     <TouchableOpacity onPress={() => addItem(product)} disabled={isAdding}>
 *       <Text>Add to Cart</Text>
 *     </TouchableOpacity>
 *   );
 * }
 * ```
 */
export function useCart() {
  const queryClient = useQueryClient();

  const addItem = useMutation({
    mutationFn: cartApi.addItem,
    // Optimistic update for instant feedback
    onMutate: async (newItem) => {
      await queryClient.cancelQueries({ queryKey: ['cart'] });
      const previous = queryClient.getQueryData<Cart>(['cart']);
      queryClient.setQueryData<Cart>(['cart'], (old) =>
        old ? { ...old, items: [...old.items, newItem] } : old
      );
      return { previous };
    },
    onError: (_err, _item, context) => {
      queryClient.setQueryData(['cart'], context?.previous);
    },
    onSettled: () => {
      queryClient.invalidateQueries({ queryKey: ['cart'] });
    },
  });

  return {
    addItem: addItem.mutate,
    isAdding: addItem.isPending,
  };
}
```

## FRONT-DOC-14 — Patterns par Type de Code : Fonctions utilitaires

```typescript
/**
 * Formats a relative date string from a timestamp.
 *
 * Returns "just now" for less than 60 seconds, then
 * progressively "Xm", "Xh", "Xd", "Xw" for larger intervals.
 *
 * @param timestamp - ISO 8601 date string or Date object
 * @returns Human-readable relative time string
 *
 * @example
 * ```ts
 * formatRelativeDate('2024-01-15T10:30:00Z'); // "2h"
 * formatRelativeDate(new Date(Date.now() - 30000)); // "just now"
 * ```
 */
export function formatRelativeDate(timestamp: string | Date): string {
  // ...
}
```

## FRONT-DOC-15 — Patterns par Type de Code : Types et interfaces complexes

```typescript
/**
 * Configuration for the API client instance.
 *
 * @see docs/development/api-integration.md for full setup guide
 */
export interface ApiClientConfig {
  /** Base URL for all API requests */
  baseUrl: string;
  /** Request timeout in milliseconds @default 10000 */
  timeout?: number;
  /** Called before each request to inject auth headers */
  onRequest?: (config: RequestInit) => RequestInit;
  /** Called on 401 responses to trigger token refresh */
  onUnauthorized?: () => Promise<void>;
}
```

## FRONT-DOC-16 — Patterns par Type de Code : Stores Zustand

```typescript
/**
 * Global UI state for modals, toasts, and loading indicators.
 *
 * @example
 * ```ts
 * const showToast = useUiStore((s) => s.showToast);
 * showToast({ message: 'Saved!', type: 'success' });
 * ```
 */
interface UiState {
  /** Currently displayed toast notification, null if none */
  activeToast: Toast | null;
  /** Whether a global loading overlay is visible */
  isLoading: boolean;
  showToast: (toast: Toast) => void;
  hideToast: () => void;
  setLoading: (loading: boolean) => void;
}
```

## FRONT-DOC-17 — Patterns par Type de Code : Composants features complexes

```typescript
/**
 * Multi-step checkout flow with form validation and payment processing.
 *
 * Steps: Shipping → Payment → Confirmation.
 * Persists progress in AsyncStorage so users can resume.
 *
 * @example
 * ```tsx
 * <CheckoutWizard
 *   cart={cart}
 *   onComplete={(order) => navigation.navigate('OrderConfirmation', { orderId: order.id })}
 * />
 * ```
 */
export function CheckoutWizard({ cart, onComplete }: CheckoutWizardProps) {
  // ...
}
```

## FRONT-DOC-18 — Commentaires Inline : Patterns recommandés

Les commentaires inline complètent TSDoc pour expliquer le **pourquoi** à l'intérieur du code.

```typescript
// Explain non-obvious business rules
const taxRate = region === 'EU' ? 0.20 : 0; // VAT applies only to EU customers

// Explain workarounds
// NOTE: ScrollView needs flexGrow on Android to prevent content clipping
<ScrollView contentContainerStyle={{ flexGrow: 1 }}>

// Explain performance decisions
// Memoize to prevent re-renders when parent state changes
const sortedItems = useMemo(() => items.sort(byDate), [items]);

// Mark technical debt
// TODO: Replace with server-side pagination when API supports it
const paginatedResults = items.slice(offset, offset + PAGE_SIZE);

// FIXME: Race condition when rapid navigation occurs
// HACK: Temporary workaround for Expo Router bug #1234
```

## FRONT-DOC-19 — Commentaires Inline : Prefixes standards

| Prefix | Usage |
|--------|-------|
| `TODO:` | Amélioration planifiée |
| `FIXME:` | Bug connu à corriger |
| `NOTE:` | Contexte important pour comprendre le code |
| `HACK:` | Workaround temporaire (avec référence au problème) |

## FRONT-DOC-20 — Règles d'Écriture : Langue et style

- **TSDoc et commentaires** : toujours en **anglais**
- Style concis et direct, phrases à l'impératif

## FRONT-DOC-21 — Règles d'Écriture : Bonnes pratiques

- Commencer la description par un **verbe** (`Calculates...`, `Returns...`, `Handles...`)
- Première ligne = résumé complet en une phrase
- Ligne vide avant les détails supplémentaires
- `@example` avec du code prêt à copier-coller
- Mettre à jour la documentation quand le code change

## FRONT-DOC-22 — Règles d'Écriture : Anti-patterns

```typescript
// Redondant avec le type
/** @param name - string */        // ← le type est déjà string
function greet(name: string) {}

// Reformule le nom de la fonction
/** Gets the user by ID */         // ← évident depuis le nom
function getUserById(id: string) {}

// Documentation stale / incorrecte
/** Returns a list of users */     // ← retourne en fait un User | null
function findUser(id: string): User | null {}

// Trop verbeux pour une fonction simple
/**
 * This function takes a number and checks if it is
 * greater than zero. If it is, it returns true,
 * otherwise false.
 */
function isPositive(n: number): boolean {  // ← le nom dit tout
  return n > 0;
}
```

## FRONT-DOC-23 — Intégration avec l'Éditeur : Support IDE

La documentation TSDoc est automatiquement affichée dans les éditeurs :
- **Hover tooltips** — la description apparaît au survol
- **Autocomplétion** — les paramètres documentés apparaissent dans les suggestions
- **Quick info** — `@example` s'affiche dans le panneau d'information
- **Go to definition** — `{@link}` crée des liens navigables

## FRONT-DOC-24 — Intégration avec l'Éditeur : Snippets recommandés

Configurer des snippets pour accélérer l'écriture :

```json
{
  "TSDoc Function": {
    "prefix": "tsdoc",
    "body": [
      "/**",
      " * $1",
      " *",
      " * @param $2",
      " * @returns $3",
      " */",
    ]
  },
  "TSDoc Example": {
    "prefix": "tsdocex",
    "body": [
      "/**",
      " * $1",
      " *",
      " * @example",
      " * ```ts",
      " * $2",
      " * ```",
      " */",
    ]
  }
}
```

## Voir aussi

- **[Standards de Code](code-standards.md)** — conventions générales et checklist
- **[Architecture](architecture.md)** — structure du projet et organisation des fichiers
- **[API Integration](api-integration.md)** — documentation du client API
