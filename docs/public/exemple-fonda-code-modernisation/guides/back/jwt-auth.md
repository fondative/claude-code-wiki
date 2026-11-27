# JWT Authentication - Guide d'implémentation

Ce document explique comment mettre en place l'authentification JWT dans une application Symfony.

L'authentification JWT nécessite plusieurs composants qui travaillent ensemble :

- **User Entity** (`src/Entity/User.php`) : Entité utilisateur Doctrine avec interfaces Symfony
- **UserRepository** (`src/Repository/UserRepository.php`) : Repository pour les opérations utilisateur
- **JwtService** (`src/Service/JwtService.php`) : Service pour gérer les tokens JWT
- **JwtAuthenticator** (`src/Security/JwtAuthenticator.php`) : Authenticator Symfony
- **AuthController** (`src/Controller/AuthController.php`) : Contrôleur pour login et endpoints auth

## BACK-AUTH-01 — Configuration des variables d'environnement

Les variables suivantes doivent être définies dans votre fichier `.env` :

```env
# Clé secrète pour signer les tokens JWT (obligatoire)
JWT_SECRET_KEY=your-secret-key-here

# Durée de vie des tokens en secondes (optionnel, défaut: 300)
JWT_TOKEN_TTL=3600
```

> **Important** : La `JWT_SECRET_KEY` doit être suffisamment complexe et unique pour chaque environnement.

## BACK-AUTH-02 — Entité User

L'entité `User` (`src/Entity/User.php`) doit implémenter les interfaces Symfony :

```php
<?php
use Symfony\Component\Security\Core\User\UserInterface;
use Symfony\Component\Security\Core\User\PasswordAuthenticatedUserInterface;
use Symfony\Component\Serializer\Annotation\Groups;

#[ORM\Entity(repositoryClass: UserRepository::class)]
class User implements UserInterface, PasswordAuthenticatedUserInterface
{
    #[ORM\Id]
    #[ORM\Column(type: UuidType::NAME, unique: true)]
    #[Groups('default')]
    private ?Uuid $id = null;

    #[ORM\Column]
    #[Groups('default')]
    private ?string $email = null;

    #[ORM\Column]
    private array $roles = [];

    #[ORM\Column]
    private ?string $password = null;

    // Methods required by UserInterface
    public function getUserIdentifier(): string
    {
        return (string) $this->email;
    }

    public function getRoles(): array
    {
        $roles = array_map(
            fn (string $role) => 'ROLE_' . mb_strtoupper($role),
            $this->roles
        );
        $roles[] = 'ROLE_USER';
        return array_unique($roles);
    }

    public function eraseCredentials(): void {}
    
    // Getters/Setters...
}
```

**Points clés :**
- Utiliser `email` comme `getUserIdentifier()`
- Implémenter `getRoles()` avec préfixe `ROLE_`
- Ajouter `ROLE_USER` par défaut

## BACK-AUTH-03 — UserRepository

Le repository `UserRepository` (`src/Repository/UserRepository.php`) étend `AbstractSearchableRepository` et implémente `PasswordUpgraderInterface` :

```php
<?php
class UserRepository extends AbstractSearchableRepository implements PasswordUpgraderInterface
{
    public function __construct(ManagerRegistry $registry)
    {
        parent::__construct($registry, User::class);
    }

    // Method required by PasswordUpgraderInterface
    public function upgradePassword(PasswordAuthenticatedUserInterface $user, string $newHashedPassword): void
    {
        if (!$user instanceof User) {
            throw new UnsupportedUserException(sprintf('Instances of "%s" are not supported.', $user::class));
        }

        $user->setPassword($newHashedPassword);
        $this->getEntityManager()->persist($user);
        $this->getEntityManager()->flush();
    }

    // Useful methods for authentication
    public function findByEmail(string $email): ?User
    {
        return $this->findOneBy(['email' => $email]);
    }

    public function emailExists(string $email): bool
    {
        $qb = $this->createQueryBuilder('u')
            ->select('COUNT(u.id)')
            ->where('u.email = :email')
            ->setParameter('email', $email);

        return (int) $qb->getQuery()->getSingleScalarResult() > 0;
    }
}
```

**Méthodes importantes :**
- `upgradePassword()` : Mise à jour automatique du hash de mot de passe
- `findByEmail()` : Recherche par email
- `emailExists()` : Vérification d'existence d'email

## BACK-AUTH-04 — JwtService

Le service JWT (`src/Service/JwtService.php`) gère la génération et validation des tokens :

### Méthodes principales

```php
// Token generation
$token = $jwtService->generateToken($user->getEmail());

// Token validation
$jwtService->validateToken($token);

// Token parsing
$parsedToken = $jwtService->parseToken($token);
$email = $parsedToken->claims()->get('jti');
```

## BACK-AUTH-05 — JwtAuthenticator

L'authenticator (`src/Security/JwtAuthenticator.php`) gère l'authentification automatique :

### Fonctionnement
1. Vérifie la présence de l'en-tête `Authorization`
2. Extrait et valide le token JWT
3. Récupère l'utilisateur via son email (stocké dans le claim `jti`)
4. Retourne un `SelfValidatingPassport`

## BACK-AUTH-06 — AuthController : Login endpoint

Le contrôleur (`src/Controller/AuthController.php`) implémente les endpoints d'authentification.

```php
#[Route('/login', methods: ['POST'])]
public function login(LoginDto $loginDto): JsonResponse
{
    $accessToken = $this->userService->login($loginDto);
    return $this->controllerHelper->okResponse(['accessToken' => $accessToken]);
}
```

## BACK-AUTH-07 — AuthController : Endpoint protégé Current user

```php
#[Route('/me', methods: ['GET'])]
public function me(): JsonResponse
{
    // $this->getUser() automatically returns the user authenticated via JWT
    return $this->controllerHelper->okResponse($this->getUser());
}
```

## BACK-AUTH-08 — Configuration Symfony Security (security.yaml)

```yaml
security:
    password_hashers:
        Symfony\Component\Security\Core\User\PasswordAuthenticatedUserInterface: 'auto'

    providers:
        app_user_provider:
            entity:
                class: App\Entity\User
                property: email

    firewalls:
        dev:
            pattern: ^/(_(profiler|wdt)|css|images|js)/
            security: false
            
        api_public:
            pattern: ^/api/(login|register)
            security: false
            
        api:
            pattern: ^/api
            stateless: true
            provider: app_user_provider
            custom_authenticators:
                - App\Security\JwtAuthenticator

    access_control:
        # Public endpoints
        - { path: ^/(_(profiler|wdt)|css|images|js)/, roles: PUBLIC_ACCESS }
        - { path: ^/api/(login|register), roles: PUBLIC_ACCESS }
        
        # Protected endpoints
        - { path: ^/api, roles: IS_AUTHENTICATED_FULLY }
```

## BACK-AUTH-09 — Test avec cURL

```bash
# 1. Login pour obtenir le token
curl -X POST /api/login \
  -H "Content-Type: application/json" \
  -d '{"email":"user@example.com","password":"password"}'

# Réponse : {"accessToken":"eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."}

# 2. Accès à un endpoint protégé
curl -X GET /api/me \
  -H "Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
```

## BACK-AUTH-10 — Points d'attention

1. **Variables d'environnement** : `JWT_SECRET_KEY` obligatoire
2. **Sécurité** : Clé complexe et unique par environnement
3. **Firewalls** : Bien séparer public/privé dans la config
4. **Claims JWT** : `jti` contient l'email utilisateur
5. **Stateless** : Pas de session, authentification par token uniquement
6. **UserRepository** : Implémenter `PasswordUpgraderInterface` pour la sécurité
7. **Endpoints protégés** : Utiliser `$this->getUser()` pour récupérer l'utilisateur
