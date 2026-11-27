# Authentication

## FRONT-AUTH-01 — Auth Store : état global avec zustand/persist
`stores/auth-store.ts` — Zustand store persisté avec `token`, `user`, `isAuthenticated`. Méthodes : `login(token, user)` (stocke dans localStorage + store), `logout()` (nettoie les deux), `getToken()` (store ou localStorage), `clearToken()`.

## FRONT-AUTH-02 — Auth API
`api/auth.ts` — Centralise les appels d'authentification (login, register, logout, me). Suit le pattern CRUD standard de `FRONT-API-*`.

## FRONT-AUTH-03 — Auth Hooks React Query
`hooks/use-auth.ts` — `useLogin()` : mutation qui appelle `authApi.me()` après succès, stocke le token via `login()`, invalide le cache et navigue vers `/dashboard`. `useLogout()` : logout local dans `onSettled` même si l'API échoue. `useCurrentUser()` : query désactivée si non authentifié.

## FRONT-AUTH-04 — Intercepteurs API : token automatique et gestion 401
`lib/api-client.ts` — Intercepteur de requête : ajoute `Authorization: Bearer <token>` sur toutes les requêtes sauf `skipAuth: true`. Intercepteur d'erreur : sur 401, appelle `logout()` et redirige vers `/login` (sauf si déjà sur page publique).

## FRONT-AUTH-05 — Auth Loader : protection de routes
`app/routes/auth-loader.ts` — `authLoader` : vérifie le token, appelle `authApi.me()`, redirige vers `/login` si absent ou 401. `guestLoader` : redirige vers `/dashboard` si déjà authentifié.

## FRONT-AUTH-06 — Flow d'authentification complet
Login → accessToken → stocké localStorage + store → ajouté automatiquement sur les requêtes → validé côté serveur → expiration → logout automatique + redirection.

## FRONT-AUTH-07 — Gestion des erreurs 401 : deux cas distincts
401 `token_expired`/`invalid_token` → logout automatique + redirection `/login`. 401 credentials incorrects → afficher l'erreur sans rediriger. 403 → redirection `/unauthorized`.
