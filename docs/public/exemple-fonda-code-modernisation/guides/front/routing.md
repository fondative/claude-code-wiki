# Routing

## FRONT-RTE-01 — Organisation des Routes : Structure par Module

Les routes sont organisées par domaine métier dans `src/routes/` avec kebab-case :

```
routes/
├── auth-loader.tsx             # Loaders de protection (authLoader, guestLoader)
├── home.tsx                    # Page d'accueil
├── not-found.tsx              # Page 404
├── products/                  # Module produits
│   ├── products-list.tsx      # Liste des produits (/products)
│   └── product-detail.tsx     # Détail produit (/products/:id)
├── auth/                      # Module authentification
│   ├── login.tsx              # Page de connexion (/login)
│   └── register.tsx           # Page d'inscription (/register)
└── user-management/           # Module complexe avec sous-modules
    ├── users-list.tsx         # Liste utilisateurs (/users)
    ├── user-profile.tsx       # Profil utilisateur (/users/:id/profile)
    ├── roles/                 # Sous-module roles
    │   ├── roles-list.tsx     # Liste des rôles (/users/roles)
    │   └── role-detail.tsx    # Détail rôle (/users/roles/:id)
    └── permissions/           # Sous-module permissions
        ├── permissions-list.tsx
        └── permission-detail.tsx
```

## FRONT-RTE-02 — Critères pour les Sous-modules

Créer un sous-module uniquement quand :

1. **Volume** : Plus de 5-6 composants dans le module
2. **Logique distincte** : Domaine métier clairement séparé
3. **Équipe différente** : Responsabilité d'équipe séparée
4. **Complexité** : Navigation et fonctionnalités étendues

### Exemple : Module Simple vs Complexe

**Module simple** (products/) :
```
products/
├── products-list.tsx      # /products
└── product-detail.tsx    # /products/:id
```

**Module complexe** (user-management/) :
```
user-management/
├── users-list.tsx         # /users
├── user-profile.tsx       # /users/:id/profile
├── roles/                 # Sous-module
│   ├── roles-list.tsx     # /users/roles
│   └── role-detail.tsx    # /users/roles/:id
└── permissions/           # Sous-module
    ├── permissions-list.tsx   # /users/permissions
    └── permission-detail.tsx  # /users/permissions/:id
```

## FRONT-RTE-03 — Configuration du Router : Router React Router avec Lazy Loading

```typescript
// app/router.tsx
import { createBrowserRouter } from 'react-router'

// Pages fréquentes - Import direct pour navigation instantanée
import HomePage from './routes/home'
import LoginPage, { loader as loginLoader } from './routes/auth/login'
import NotFoundPage from './routes/not-found'
import { authLoader, guestLoader } from './routes/auth-loader'

export const router = createBrowserRouter([
  {
    path: '/',
    loader: authLoader,
    children: [
      // Pages fréquentes : import direct
      {
        index: true,
        Component: HomePage
      },
      
      // Pages occasionnelles : lazy loading
      {
        path: 'products/*',
        lazy: () => import('./routes/products')
      },
      {
        path: 'users/*',
        lazy: () => import('./routes/user-management')
      }
    ]
  },
  
  // Pages publiques
  {
    path: '/login',
    Component: LoginPage,
    loader: guestLoader
  },
  
  // 404 fréquente (erreurs de navigation)
  {
    path: '*',
    Component: NotFoundPage
  }
])
```

## FRONT-RTE-04 — Configuration du Router : Structure d'un Composant Page

Chaque composant page contient :
1. **Loader** pour prefetch React Query (optionnel)
2. **Component** avec suffixe `Page` et HTML minimal
3. **Exports structurés** : Exporter le composant et loader directement, puis ajouter l'export nommé

```typescript
// routes/products/product-detail.tsx
import { useParams } from 'react-router'
import { useProduct } from '@/hooks/use-products'
import { ProductDetailCard } from '@/features/products/product-detail-card'
import { queryClient } from '@/app/query-client'

// Loader pour prefetch (optionnel)
export async function productDetailLoader({ params }: { params: { id: string } }) {
  const { id } = params
  
  // Prefetch dans le cache React Query
  await queryClient.ensureQueryData({
    queryKey: ['products', 'detail', id],
    queryFn: () => productApi.getById(id)
  })
  
  return { id }
}

// Composant page avec suffixe Page
export default function ProductDetailPage() {
  const { id } = useParams<{ id: string }>()
  const { data: product } = useProduct(id!)

  return (
    <div>
      <h1>Détail du produit</h1>
      {product && <ProductDetailCard product={product} />}
    </div>
  )
}

export { ProductDetailPage as Component, productDetailLoader as loader }
```

## FRONT-RTE-05 — Navigation entre Modules : Links React Router

```typescript
import { Link } from 'react-router'

export function Navigation() {
  return (
    <nav>
      <Link to="/products">Produits</Link>
      <Link to="/users">Utilisateurs</Link>
      <Link to="/users/roles">Rôles</Link>
    </nav>
  )
}
```

## FRONT-RTE-06 — Navigation entre Modules : Navigation programmatique

```typescript
import { useNavigate } from 'react-router'

export function ProductCard({ product }: { product: Product }) {
  const navigate = useNavigate()
  
  const handleView = () => {
    navigate(`/products/${product.id}`)
  }
  
  return (
    <div onClick={handleView}>
      {product.name}
    </div>
  )
}
```

## FRONT-RTE-07 — Gestion des URLs Complexes : Paramètres et Query Strings

```typescript
// URL: /users/123/profile?tab=settings&edit=true
export function UserProfile() {
  const { id } = useParams<{ id: string }>()
  const [searchParams] = useSearchParams()
  
  const tab = searchParams.get('tab') ?? 'info'
  const isEditing = searchParams.get('edit') === 'true'
  
  return (
    <div>
      <UserProfileTabs activeTab={tab} userId={id!} />
      {isEditing && <UserEditForm userId={id!} />}
    </div>
  )
}
```

## FRONT-RTE-08 — Gestion des URLs Complexes : URLs Imbriquées avec Layout

```typescript
// Pour des layouts différents par section
export const router = createBrowserRouter([
  {
    path: '/',
    element: <AppLayout />, // Layout principal
    children: [
      { index: true, Component: HomePage },
      { path: 'products/*', lazy: () => import('./routes/products') }
    ]
  },
  {
    path: '/admin',
    element: <AdminLayout />, // Layout admin
    children: [
      { path: 'users/*', lazy: () => import('./routes/user-management') }
    ]
  }
])
```

## FRONT-RTE-09 — Bonnes Pratiques : Structure et Organisation

1. **Pas d'imbrication excessive** : Éviter de suivre l'URL exactement dans la structure des dossiers
2. **Sous-modules justifiés** : Créer uniquement quand la logique métier le justifie
3. **Kebab-case systématique** : Pour tous les noms de fichiers et dossiers
4. **URLs parlantes** : `/users/roles` plutôt que `/user-management/roles/list`
5. **Exports cohérents** : Exporter composant et loader directement, puis ajouter l'export nommé pour lazy loading

## FRONT-RTE-10 — Bonnes Pratiques : Performance et Chargement

6. **Pages fréquemment visitées** : Import direct (ex: `/login`, `/home`)
7. **Pages occasionnelles** : Lazy loading avec `lazy: () => import()`
8. **Prefetch intelligent** : Loader React Query pour éviter les spinners

## FRONT-RTE-11 — Bonnes Pratiques : Loaders et Protection

9. **Loaders partagés pour protection** : Définir sur route parente pour protéger toute une section
10. **Héritage automatique** : Les enfants héritent des loaders parents
11. **Pas de re-définition** : Les routes enfants héritent automatiquement du loader parent
13. **Store access** : `useStore.getState()` dans loaders
14. **Protection conditionnelle** : `guestLoader` pour routes publiques, `authLoader` pour protégées
