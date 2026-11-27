# Features - Composants Métier

Le layer `features/` contient les composants métier avec logique business spécifique à chaque domaine. Ces composants orchestrent les interactions utilisateur et connectent les hooks de données aux composants UI.

## FRONT-FEA-01 — Organisation

```
features/
├── auth/
│   ├── login-form.tsx           # Formulaire de connexion
│   ├── register-form.tsx        # Formulaire d'inscription
│   └── logout-button.tsx        # Bouton de déconnexion
├── products/
│   ├── product-card.tsx         # Carte produit avec actions
│   ├── product-filters.tsx      # Filtres de recherche
│   ├── product-search.tsx       # Barre de recherche
│   └── product-form.tsx         # Formulaire création/édition
├── users/
│   ├── user-table.tsx           # Tableau des utilisateurs
│   ├── user-form.tsx            # Formulaire utilisateur
│   ├── user-avatar.tsx          # Avatar utilisateur
│   └── user-role-selector.tsx   # Sélecteur de rôles
└── dashboard/
    ├── stats-card.tsx           # Carte de statistiques
    ├── recent-activity.tsx      # Activité récente
    └── quick-actions.tsx        # Actions rapides
```

## FRONT-FEA-02 — Logique Métier Centralisée

```typescript
// features/products/product-card.tsx
import { useDeleteProduct, useUpdateProduct } from '@/hooks/use-products'
import { Button } from '@/components/ui/button'
import { Badge } from '@/components/ui/badge'
import type { Product } from '@/types/product'

interface ProductCardProps {
  product: Product
  onEdit?: (product: Product) => void
  showActions?: boolean
}

export const ProductCard = ({ product, onEdit, showActions = true }: ProductCardProps) => {
  const deleteProduct = useDeleteProduct()
  const updateProduct = useUpdateProduct()

  const handleDelete = () => {
    if (confirm('Supprimer ce produit ?')) {
      deleteProduct.mutate(product.id)
    }
  }

  const handleToggleStatus = () => {
    updateProduct.mutate({
      id: product.id,
      data: { status: product.status === 'active' ? 'inactive' : 'active' }
    })
  }

  return (
    <div className="rounded-lg border bg-card p-6 shadow-sm">
      <div className="flex items-center justify-between mb-4">
        <h3 className="text-lg font-semibold">{product.name}</h3>
        <Badge variant={product.status === 'active' ? 'success' : 'secondary'}>
          {product.status}
        </Badge>
      </div>
      
      <div className="space-y-2 mb-4">
        <p className="text-2xl font-bold text-primary">{product.price}€</p>
        <p className="text-muted-foreground">{product.description}</p>
      </div>
      
      {showActions && (
        <div className="flex gap-2">
          <Button onClick={() => onEdit?.(product)} variant="outline">
            Modifier
          </Button>
          <Button onClick={handleToggleStatus} variant="secondary">
            {product.status === 'active' ? 'Désactiver' : 'Activer'}
          </Button>
          <Button 
            onClick={handleDelete} 
            variant="destructive"
            loading={deleteProduct.isPending}
          >
            Supprimer
          </Button>
        </div>
      )}
    </div>
  )
}
```

## FRONT-FEA-03 — Formulaires avec Validation

```typescript
// features/products/product-form.tsx
import { useForm } from 'react-hook-form'
import { zodResolver } from '@hookform/resolvers/zod'
import { useCreateProduct, useUpdateProduct } from '@/hooks/use-products'
import { ProductSchema, type ProductFormData } from '@/types/product'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { Textarea } from '@/components/ui/textarea'

interface ProductFormProps {
  product?: Product
  onSuccess?: () => void
  onCancel?: () => void
}

export const ProductForm = ({ product, onSuccess, onCancel }: ProductFormProps) => {
  const isEditing = !!product
  const createProduct = useCreateProduct()
  const updateProduct = useUpdateProduct()
  
  const form = useForm<ProductFormData>({
    resolver: zodResolver(ProductSchema),
    defaultValues: product ?? {
      name: '',
      description: '',
      price: 0,
      status: 'active'
    }
  })

  const onSubmit = async (data: ProductFormData) => {
    try {
      if (isEditing) {
        await updateProduct.mutateAsync({ id: product.id, data })
      } else {
        await createProduct.mutateAsync(data)
      }
      onSuccess?.()
    } catch (error) {
      // Error handling is managed by React Query
      console.error('Form submission failed:', error)
    }
  }

  const isLoading = createProduct.isPending || updateProduct.isPending

  return (
    <form onSubmit={form.handleSubmit(onSubmit)} className="space-y-6">
      <div className="space-y-2">
        <Input
          {...form.register('name')}
          placeholder="Nom du produit"
          error={form.formState.errors.name?.message}
        />
      </div>

      <div className="space-y-2">
        <Textarea
          {...form.register('description')}
          placeholder="Description"
          error={form.formState.errors.description?.message}
        />
      </div>

      <div className="space-y-2">
        <Input
          {...form.register('price', { valueAsNumber: true })}
          type="number"
          placeholder="Prix"
          error={form.formState.errors.price?.message}
        />
      </div>

      <div className="flex gap-3 justify-end">
        <Button type="button" onClick={onCancel} variant="outline">
          Annuler
        </Button>
        <Button type="submit" loading={isLoading}>
          {isEditing ? 'Mettre à jour' : 'Créer'}
        </Button>
      </div>
    </form>
  )
}
```

## FRONT-FEA-04 — Filtres et Recherche

```typescript
// features/products/product-filters.tsx
import { useState } from 'react'
import { useSearchParams } from 'react-router'
import { Input } from '@/components/ui/input'
import { Select } from '@/components/ui/select'
import { Button } from '@/components/ui/button'

export const ProductFilters = () => {
  const [searchParams, setSearchParams] = useSearchParams()
  
  const [filters, setFilters] = useState({
    search: searchParams.get('search') ?? '',
    status: searchParams.get('status') ?? 'all',
    category: searchParams.get('category') ?? 'all'
  })

  const handleApplyFilters = () => {
    const newParams = new URLSearchParams()
    
    if (filters.search) newParams.set('search', filters.search)
    if (filters.status !== 'all') newParams.set('status', filters.status)
    if (filters.category !== 'all') newParams.set('category', filters.category)
    
    setSearchParams(newParams)
  }

  const handleReset = () => {
    setFilters({ search: '', status: 'all', category: 'all' })
    setSearchParams({})
  }

  return (
    <div className="space-y-4">
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <Input
          value={filters.search}
          onChange={(e) => setFilters(f => ({ ...f, search: e.target.value }))}
          placeholder="Rechercher un produit..."
          className="flex-1"
        />
        
        <Select
          value={filters.status}
          onChange={(value) => setFilters(f => ({ ...f, status: value }))}
        >
          <option value="all">Tous les statuts</option>
          <option value="active">Actifs</option>
          <option value="inactive">Inactifs</option>
        </Select>

        <Select
          value={filters.category}
          onChange={(value) => setFilters(f => ({ ...f, category: value }))}
        >
          <option value="all">Toutes les catégories</option>
          <option value="electronics">Électronique</option>
          <option value="clothing">Vêtements</option>
        </Select>
      </div>

      <div className="flex gap-2 justify-end">
        <Button onClick={handleReset} variant="outline">
          Réinitialiser
        </Button>
        <Button onClick={handleApplyFilters}>
          Appliquer
        </Button>
      </div>
    </div>
  )
}
```

## FRONT-FEA-05 — Responsabilités

- **Features fait** : Logique métier, interactions utilisateur, orchestration
- **Features fait** : Connexion hooks ↔ composants UI
- **Features fait** : Gestion des formulaires avec validation
- **Features ne fait PAS** : Logique de présentation pure (déléguer à `components/`)
- **Features ne fait PAS** : Appels API directs (utiliser `hooks/`)

## FRONT-FEA-06 — Import et Dépendances

```typescript
// Bonnes imports
import { useProducts } from '@/hooks/use-products'        // Données
import { Button } from '@/components/ui/button'          // UI
import { ProductCard } from '@/features/products/product-card'  // Features

// Éviter
import { productApi } from '@/api/products'              // Pas d'API directe
import { queryClient } from '@/app/query-client'         // Pas de cache direct
```

## FRONT-FEA-07 — Props et Interface

```typescript
// Props claires et typées
interface ProductListProps {
  showFilters?: boolean
  onProductSelect?: (product: Product) => void
  allowDelete?: boolean
}

// Callbacks pour la communication parent
export const ProductList = ({ onProductSelect, allowDelete = true }: ProductListProps) => {
  const handleProductClick = (product: Product) => {
    onProductSelect?.(product)
  }
}
```

## FRONT-FEA-08 — État Local vs Global

```typescript
export const ProductFilters = () => {
  // État local pour les filtres temporaires
  const [tempFilters, setTempFilters] = useState(initialFilters)
  
  // URL search params pour l'état persistant
  const [searchParams, setSearchParams] = useSearchParams()
  
  // Éviter Zustand pour les données métier
  // const { filters, setFilters } = useProductStore()
}
```

## FRONT-FEA-09 — Organisation par Complexité

### Features Simples
- 1-3 composants par domaine
- Interactions basiques (CRUD)
- Peu de logique métier

### Features Complexes
- 5+ composants par domaine
- Workflows multi-étapes
- Logique métier avancée
- Considérer la création de sous-dossiers

```
features/
└── e-commerce/
    ├── cart/
    │   ├── cart-summary.tsx
    │   ├── cart-items.tsx
    │   └── cart-checkout.tsx
    └── checkout/
        ├── shipping-form.tsx
        ├── payment-form.tsx
        └── order-summary.tsx
```
