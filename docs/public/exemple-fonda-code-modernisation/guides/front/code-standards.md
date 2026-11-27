# Standards de Code

## FRONT-STD-01 — Conventions de Nommage : Fichiers et Dossiers

- **Tous les fichiers** : kebab-case (`product-card.tsx`, `user-profile.tsx`)
- **Hooks** : use-*.ts (`use-products.ts`, `use-auth.ts`) 
- **Stores** : *-store.ts (`ui-store.ts`, `auth-store.ts`)
- **Dossiers** : kebab-case (`user-management`, `product-catalog`)

## FRONT-STD-02 — Conventions de Nommage : Code TypeScript/React

- **Composants React** : PascalCase (`ProductCard`, `UserProfile`)
- **Fonctions/variables** : camelCase (`getUserById`, `isLoggedIn`)
- **Types/Interfaces** : PascalCase (`User`, `ProductDto`, `ApiResponse`)
- **Constantes** : UPPER_SNAKE_CASE (`MAX_RETRY_COUNT`, `API_BASE_URL`)
- **Méthodes booléennes** : préfixe `is`, `has`, `can` → `isActive()`, `hasPermission()`

## FRONT-STD-03 — Style Guide : Indentation et espaces

- **2 espaces** pour l'indentation (configuration Prettier)
- **Ligne vide** après les imports
- **Pas d'espaces** en fin de ligne

## FRONT-STD-04 — Style Guide : Longueur de ligne

- **100 caractères maximum** par ligne (Prettier)
- **Retours à la ligne** pour les longues signatures de fonctions

## FRONT-STD-05 — Style Guide : Formatting (Prettier)

- **Simple quotes** pour les strings (`'hello'`)
- **Pas de trailing commas** (`{ a, b }`)
- **Double quotes** pour les attributs HTML/CSS
- **Semicolons** obligatoires

## FRONT-STD-06 — Style Guide : Imports

**Ordre et groupement :**
1. **React/externes** (`react`, `react-router`)
2. **Bibliothèques tierces** (`@tanstack/react-query`, `zod`)
3. **Imports internes** (`@/components`, `@/hooks`)

```typescript
import { useState, useEffect } from 'react';
import { useQuery } from '@tanstack/react-query';
import { z } from 'zod';

import { Button } from '@/components/ui/button';
import { useAuth } from '@/hooks/use-auth';
import type { User } from '@/types/user';
```

**Règles :**
- **Une ligne par import**
- **import type** pour les types TypeScript
- **Paths absolus** avec `@/` (pas de `../`)
- **Triés alphabétiquement** dans chaque groupe

## FRONT-STD-07 — Documentation : Approche Pragmatique

**TSDoc OBLIGATOIRE uniquement pour :**
- **Hooks métier complexes** (calculs, logique business)
- **Utilitaires/helpers** (formatters, validators, transformers)
- **Types de données complexes** (plus de 3 propriétés ou logique spéciale)
- **Composants features complexes** (avec logique métier)

**TSDoc OPTIONNEL pour :**
- **Composants pages/features** (sauf logique complexe)
- **Hooks simples** (API calls basiques)
- **Types évidents** (interfaces simples)

**PAS de documentation pour :**
- **Composants UI Shadcn** (`@/components/ui/`) - auto-générés via CLI
- **Code évident** (getters/setters, pages simples)

### Exemples pratiques

**Worth documenting :**
```typescript
/**
 * Calculates daily calorie burn based on user activities and profile
 */
export function useDailyCalories(activities: Activity[], userProfile: UserProfile) {
  // Complex calculation logic...
}

/**
 * Reusable data table with sorting and filtering
 */
export function DataTable<T>({ data, columns, onSort }: DataTableProps<T>) {
  // ...
}
```

**Over-documentation :**
```typescript
// Don't document obvious code
export function LoginPage() {
  return <LoginForm />; // Self-explanatory
}

// Types are already clear
interface User {
  id: string;
  email: string; 
  name: string;
}
```

### Documentation minimale mais efficace
```typescript
// Simple one-liner for complex logic
/** Debounced search with 300ms delay */
const debouncedSearch = useMemo(() => debounce(search, 300), [search]);

// Complex types get brief description
/** Workout session with exercises and performance metrics */
interface WorkoutSession {
  exercises: Exercise[];
  duration: number;
  caloriesBurned: number;
  performanceScore: number;
}
```

## FRONT-STD-08 — Commentaires : Règles générales

- **Commentaires en anglais** uniquement
- **Expliquer le pourquoi**, pas le quoi
- **Éviter les commentaires évidents** qui répètent le code
- **Supprimer les commentaires obsolètes**

### Exemples
```typescript
// Bon - explique le pourquoi
// Debounce search to avoid excessive API calls
const debouncedSearch = useMemo(() => 
  debounce(handleSearch, 300), [handleSearch]
);

// Mauvais - répète le code
// Set loading to true
setLoading(true);

// Bon - contexte métier important
// Use optimistic updates for better UX while server processes the request
updateUserOptimistically(newData);
```

## FRONT-STD-09 — Commentaires : Commentaires TODO

```typescript
// TODO: Implement pagination for better performance
// FIXME: Handle edge case when user has no permissions
// NOTE: This workaround is needed until React Router v7 is stable
```

## FRONT-STD-10 — Linting & Formatting : ESLint

Configuration stricte activée :
- **React + TypeScript** rules
- **React Hooks** rules
- **React Refresh** pour le développement
- **Globals** : browser, es2020

## FRONT-STD-11 — Linting & Formatting : Prettier

Configuration automatique :
```json
{
  "singleQuote": true,
  "trailingComma": "none",
  "printWidth": 100,
  "tabWidth": 2
}
```

## FRONT-STD-12 — Linting & Formatting : TypeScript

- **Mode strict** activé
- **noUnusedLocals** et **noUnusedParameters** obligatoires
- **noFallthroughCasesInSwitch** activé
- **Typage explicite** pour les props et retours de fonctions
- **Pas de `any`** - utiliser `unknown` si nécessaire

## FRONT-STD-13 — Conventions Spécifiques : Composants React

```typescript
// Function declaration (pas d'arrow function)
export function ProductCard({ product, onSelect }: ProductCardProps) {
  // Destructuring des props dans la signature
  // Interface explicite pour les props
  
  return (
    <div className="product-card">
      <h3>{product.name}</h3>
      {/* Handlers avec prefix 'handle' */}
      <button onClick={handleSelect}>Select</button>
    </div>
  );
}

// Interface des props exportée
export interface ProductCardProps {
  product: Product;
  onSelect?: (product: Product) => void;
  disabled?: boolean; // Default props via optional
}
```

## FRONT-STD-14 — Conventions Spécifiques : Hooks personnalisés

```typescript
export function useProducts(filters?: ProductFilters) {
  // Types de retour explicites
  const [products, setProducts] = useState<Product[]>([]);
  
  // Nommage consistant avec prefix 'handle'
  const handleRefresh = useCallback(() => {
    // ...
  }, []);
  
  return {
    products,
    isLoading,
    error,
    refresh: handleRefresh
  } as const; // as const pour l'inférence
}
```

## FRONT-STD-15 — Conventions Spécifiques : Stores (Zustand)

```typescript
interface AuthState {
  user: User | null;
  isAuthenticated: boolean;
  login: (token: string) => void;
  logout: () => void;
}

export const useAuthStore = create<AuthState>()((set, get) => ({
  user: null,
  isAuthenticated: false,
  
  login: (token: string) => {
    // Logique métier dans le store
    set({ isAuthenticated: true });
  },
  
  logout: () => {
    set({ user: null, isAuthenticated: false });
  }
}));
```

## FRONT-STD-16 — Conventions Spécifiques : API Clients

```typescript
// Structure CRUD standardisée
export const userApi = {
  getAll: async (params?: SearchParams): Promise<PaginatedResponse<User>> => {
    const { data } = await apiClient.get<PaginatedResponse<User>>('/users', { params });
    return data;
  },
  
  getById: async (id: string): Promise<User> => {
    const { data } = await apiClient.get<User>(`/users/${id}`);
    return data;
  }
};
```

## FRONT-STD-17 — Code Review : Checklist

- [ ] **Conventions de nommage** respectées (kebab-case, PascalCase, camelCase)
- [ ] **Documentation TSDoc** pour les composants/hooks complexes uniquement
- [ ] **Types TypeScript** explicites, pas de `any`
- [ ] **Tests unitaires** écrits pour la logique métier
- [ ] **Pas de code dupliqué** (DRY principle)
- [ ] **Gestion d'erreurs** appropriée avec try/catch
- [ ] **Performance** : memo, useMemo, useCallback utilisés à bon escient
- [ ] **Accessibilité** : aria-labels, roles, semantic HTML
- [ ] **Sécurité** : validation des inputs, sanitisation
- [ ] **Imports** organisés et chemins absolus (@/)
- [ ] **Console.log** supprimés (sauf debug intentionnel)
- [ ] **Commentaires** pertinents en anglais
