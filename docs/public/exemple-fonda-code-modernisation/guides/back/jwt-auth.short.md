# JWT Authentication - Guide d'implémentation

## BACK-AUTH-01 — Configuration des variables d'environnement
Définir `JWT_SECRET_KEY` (obligatoire, clé unique par environnement) et `JWT_TOKEN_TTL` (durée de vie en secondes, défaut 300) dans `.env`. La clé doit être suffisamment complexe et ne jamais être partagée entre environnements.

## BACK-AUTH-02 — Entité User : implémenter UserInterface et PasswordAuthenticatedUserInterface
L'entité User implémente les deux interfaces Symfony. `getUserIdentifier()` retourne l'email. `getRoles()` préfixe chaque rôle avec `ROLE_` et inclut toujours `ROLE_USER` par défaut. `eraseCredentials()` reste vide.

## BACK-AUTH-03 — UserRepository : implémenter PasswordUpgraderInterface
`UserRepository` étend `AbstractSearchableRepository` et implémente `PasswordUpgraderInterface`. Fournir `upgradePassword()`, `findByEmail()` et `emailExists()`.

## BACK-AUTH-04 — JwtService : génération et validation des tokens
`JwtService` expose `generateToken(email)`, `validateToken(token)` et `parseToken(token)`. Le claim `jti` contient l'email utilisateur.

## BACK-AUTH-05 — JwtAuthenticator : authentification automatique
`JwtAuthenticator` vérifie l'en-tête `Authorization`, extrait et valide le token, récupère l'utilisateur via son email depuis le claim `jti`, et retourne un `SelfValidatingPassport`.

## BACK-AUTH-06 — AuthController : endpoint login
```php
#[Route('/login', methods: ['POST'])]
public function login(LoginDto $loginDto): JsonResponse {
    $accessToken = $this->userService->login($loginDto);
    return $this->controllerHelper->okResponse(['accessToken' => $accessToken]);
}
```

## BACK-AUTH-07 — AuthController : endpoint current user (/me)
L'endpoint `/me` utilise `$this->getUser()` pour récupérer l'utilisateur authentifié via JWT et le retourne via `okResponse()`.

## BACK-AUTH-08 — security.yaml : firewalls public/privé et stateless
Configurer deux firewalls : `api_public` (pattern login/register, `security: false`) et `api` (stateless: true, custom_authenticator: JwtAuthenticator). Le firewall `api` protège tous les endpoints `/api`.

## BACK-AUTH-09 — Vérification avec cURL
Utiliser `curl -X POST /api/login` pour obtenir le token, puis `Authorization: Bearer <token>` sur les endpoints protégés.

## BACK-AUTH-10 — Points d'attention critiques
`JWT_SECRET_KEY` obligatoire et unique par environnement. Firewall stateless (pas de session). `jti` contient l'email. Implémenter `PasswordUpgraderInterface` sur le repository. Utiliser `$this->getUser()` dans les controllers protégés.
