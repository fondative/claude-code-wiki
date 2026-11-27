# Authentication

L'authentification utilise des tokens JWT (JSON Web Tokens) pour sécuriser les appels API. Le frontend gère l'authentification via Zustand pour l'état et des intercepteurs API pour l'ajout automatique des tokens.

## FRONT-AUTH-01 — Auth Store

État d'authentification global. Localisation : `stores/auth-store.ts`.

```typescript
// stores/auth-store.ts
import { create } from 'zustand';
import { persist } from 'zustand/middleware';

interface User {
  id: string;
  email: string;
  firstName: string;
  lastName: string;
  roles: string[];
}

interface AuthState {
  user: User | null;
  token: string | null;
  isAuthenticated: boolean;
  login: (token: string, user: User) => void;
  logout: () => void;
  updateUser: (user: User) => void;
  // Token utilities centralisées
  getToken: () => string | null;
  clearToken: () => void;
}

export const useAuthStore = create<AuthState>()(
  persist(
    (set, get) => ({
      user: null,
      token: null,
      isAuthenticated: false,

      login: (token: string, user: User) => {
        localStorage.setItem('auth-token', token);
        set({ token, user, isAuthenticated: true });
      },

      logout: () => {
        localStorage.removeItem('auth-token');
        set({ token: null, user: null, isAuthenticated: false });
      },

      updateUser: (user: User) => {
        set({ user });
      },

      // Token utilities centralisées
      getToken: () => {
        return get().token || localStorage.getItem('auth-token');
      },

      clearToken: () => {
        localStorage.removeItem('auth-token');
        set({ token: null, isAuthenticated: false });
      }
    }),
    {
      name: 'auth-storage',
      partialize: (state) => ({ 
        token: state.token, 
        user: state.user,
        isAuthenticated: state.isAuthenticated 
      })
    }
  )
);
```

## FRONT-AUTH-02 — Auth API

Appels d'authentification. Localisation : `api/auth.ts`.

## FRONT-AUTH-03 — Auth Hooks

Logique React Query pour auth. Localisation : `hooks/use-auth.ts`.

Pour la structure des APIs, voir **[API Integration](api-integration.md)**.

### Hooks React Query spécifiques auth

```typescript
// hooks/use-auth.ts
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import { useNavigate } from 'react-router';
import { authApi } from '@/api/auth';
import { useAuthStore } from '@/stores/auth-store';
import { handleAuthError } from '@/lib/error-handler';

export function useLogin() {
  const navigate = useNavigate();
  const { login } = useAuthStore();
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: authApi.login,
    onSuccess: async ({ accessToken }) => {
      try {
        const user = await authApi.me();
        login(accessToken, user);
        queryClient.invalidateQueries({ queryKey: ['auth'] });
        navigate('/dashboard');
      } catch (error) {
        handleAuthError(error);
      }
    },
    onError: (error) => {
      handleAuthError(error);
    }
  });
};

export function useLogout() {
  const navigate = useNavigate();
  const { logout } = useAuthStore();
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: authApi.logout,
    onSettled: () => {
      // Logout local même si API échoue
      logout();
      queryClient.clear();
      navigate('/login');
    }
  });
};

export function useCurrentUser() {
  const { user, isAuthenticated } = useAuthStore();

  return useQuery({
    queryKey: ['auth', 'me'],
    queryFn: authApi.me,
    enabled: isAuthenticated,
    staleTime: 5 * 60 * 1000, // 5 minutes
    initialData: user,
    onError: handleAuthError
  });
};
```

## FRONT-AUTH-04 — Intercepteurs API

Ajout automatique du token sur chaque requête, et gestion centralisée de l'expiration. Localisation : `lib/api-client.ts`.

```typescript
// lib/api-client.ts - Configuration complète des intercepteurs

// Intercepteur de requête - Ajout automatique du token
apiClient.addRequestInterceptor((config) => {
  // Vérifier si l'authentification doit être ignorée (endpoints publics)
  if (!config.skipAuth) {
    const { getToken } = useAuthStore.getState();
    const token = getToken();
    if (token) {
      config.headers = { 
        ...config.headers, 
        Authorization: `Bearer ${token}` 
      };
    }
  }
  return config;
});

// Intercepteur d'erreur - Gestion centralisée de l'expiration
apiClient.addErrorInterceptor(async (error) => {
  if (error.status === 401) {
    const { logout } = useAuthStore.getState();
    logout();
    
    // Redirection vers login si pas déjà sur une page publique
    if (!window.location.pathname.includes('/login') && 
        !window.location.pathname.includes('/register')) {
      window.location.href = '/login';
    }
  }
  throw error;
});
```

## FRONT-AUTH-05 — Auth Loader

Protection de routes. Redirige vers `/login` si aucun token valide, et vers `/dashboard` si déjà authentifié (guest loader). Localisation : `app/routes/auth-loader.ts`.

```typescript
// app/routes/auth-loader.ts
import { redirect } from 'react-router';
import { authApi } from '@/api/auth';
import { useAuthStore } from '@/stores/auth-store';

export const authLoader = async () => {
  const { getToken, clearToken } = useAuthStore.getState();
  const token = getToken();
  
  if (!token) {
    throw redirect('/login');
  }

  try {
    return await authApi.me();
  } catch (error: any) {
    if (error.status === 401) {
      clearToken();
      throw redirect('/login');
    }
    throw error;
  }
};

export const guestLoader = async () => {
  const { getToken } = useAuthStore.getState();
  return getToken() ? redirect('/dashboard') : null;
};
```

### Configuration du Router

Pour la configuration générale du router et du lazy loading, voir **[Routing](routing.md)**.

## Interface Utilisateur

## FRONT-AUTH-06 — Flow d'authentification

1. **Login** → API renvoie `accessToken`
2. **Storage** → Token stocké dans localStorage et store
3. **Interceptor** → Token ajouté automatiquement aux requêtes
4. **Validation** → Token validé côté serveur sur chaque appel
5. **Expiration** → Redirection vers login si token expiré

## FRONT-AUTH-07 — Gestion des erreurs 401

### Codes d'erreur spécifiques auth

| Code | Cas d'usage | Action spécifique |
|------|-------------|-------------------|
| 401 | Token expiré/invalide | Logout automatique + redirection |
| 401 | Credentials incorrects | Afficher erreur sans redirection |

Voir **[API Integration](api-integration.md)** pour la liste complète des codes d'erreurs.

### Handler d'erreurs auth

```typescript
// lib/error-handler.ts
import { ApiError } from '@/lib/api-client';
import { useAuthStore } from '@/stores/auth-store';

export function handleAuthError(error: unknown) {
  if (!(error instanceof ApiError)) return;

  const { logout } = useAuthStore.getState();

  switch (error.status) {
    case 401:
      // Gestion unifiée des erreurs 401
      if (error.data?.code === 'token_expired' || error.data?.code === 'invalid_token') {
        logout();
        if (!window.location.pathname.includes('/login')) {
          window.location.href = '/login';
        }
      } else {
        // Erreur de credentials - ne pas rediriger automatiquement
        console.error('Authentication failed:', error.data?.message);
      }
      break;
      
    case 403:
      window.location.href = '/unauthorized';
      break;
      
    default:
      console.error('Auth error:', error);
  }
};

// Pour la gestion d'erreurs génériques, voir handleApiError dans [API Integration](api-integration.md)
```

---

## Guides Complémentaires

- **[API Integration](api-integration.md)** - Patterns généraux d'intégration API, gestion d'erreurs
- **[Routing](routing.md)** - Structure des pages, loaders React Query, lazy loading  
- **[State Management](state-management.md)** - Gestion d'état avec Zustand (patterns généraux)
