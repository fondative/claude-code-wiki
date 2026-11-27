# Architecture

L'API est construite en suivant une architecture modulaire respectant les principes de séparation des responsabilités et de l'inversion de dépendances.

## BACK-ARC-01 — Principes architecturaux

- **Separation of Concerns** : Chaque composant a une responsabilité unique
- **Dependency Inversion** : Les couches hautes ne dépendent pas des couches basses
- **Single Responsibility Principle** : Une classe = une responsabilité

## BACK-ARC-02 — Flux de données

```
HTTP Request → Controller → DTO → Service → Repository → Entity
HTTP Response ← Controller ← ControllerHelper ← Service ← Entity
```

**Composants clés du flux :**
- **DtoResolver** : Désérialisation automatique HTTP → DTO + validation des contraintes
- **Service Layer** : Orchestration de la logique métier et validation des règles business
- **Mapper** : Transformation unidirectionnelle DTO → Entity
- **Repository** : Accès aux données via Doctrine ORM
- **ControllerHelper** : Sérialisation automatique Entity → JSON avec support `expand`
- **ExceptionSubscriber** : Gestion centralisée des erreurs avec codes HTTP appropriés

## BACK-ARC-03 — Stack technique

- **Backend** : PHP 8.2+ avec Symfony 7.4
- **Base de données** : PostgreSQL (via Doctrine ORM)
- **Authentification** : JWT-based authentication
- **API** : REST JSON
- **Conteneurisation** : Docker avec Docker Compose
- **Tests** : PHPUnit pour tests unitaires/intégration
- **Qualité de code** : PHPStan, PHP_CodeSniffer
- **Documentation API** : OpenAPI/Swagger

## BACK-ARC-04 — Structure du projet

```
src/
├── Controller/          # Points d'entrée HTTP
├── Service/            # Logique métier
├── Repository/         # Accès aux données
├── Entity/             # Modèles de domaine
├── Dto/               # Data Transfer Objects
├── Mapper/            # Transformations DTO → Entity
├── Exception/         # Exceptions personnalisées
├── Security/          # Authentification/autorisation
├── EventSubscriber/   # Gestion des événements
└── Kernel.php         # Bootstrap Symfony
```

## BACK-ARC-05 — Repository Pattern

- Abstraction de l'accès aux données
- Requêtes métier centralisées
- Testabilité améliorée

## BACK-ARC-06 — DTO Pattern

- Validation des entrées
- Désérialisation automatique des données HTTP
- Découplage API/Domaine

## BACK-ARC-07 — Service Layer Pattern

- Encapsulation de la logique métier
- Orchestration des opérations
- Réutilisabilité du code
