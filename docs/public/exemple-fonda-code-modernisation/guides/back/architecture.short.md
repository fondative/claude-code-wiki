# Architecture

## BACK-ARC-01 — Principes architecturaux

L'API suit trois principes fondamentaux : Separation of Concerns (chaque composant a une responsabilité unique), Dependency Inversion (les couches hautes ne dépendent pas des couches basses), et Single Responsibility Principle (une classe = une responsabilité).

## BACK-ARC-02 — Flux de données

Le flux de traitement suit le chemin `HTTP Request → Controller → DTO → Service → Repository → Entity` en entrée, et l'inverse en sortie via le ControllerHelper. Six composants clés structurent ce flux : DtoResolver, Service Layer, Mapper, Repository, ControllerHelper, et ExceptionSubscriber.

## BACK-ARC-03 — Stack technique

Le backend est en PHP 8.2+ avec Symfony 7.4, PostgreSQL via Doctrine ORM, authentification JWT, et une API REST JSON. L'environnement de développement est conteneurisé avec Docker Compose, et la qualité de code est assurée par PHPStan et PHP_CodeSniffer.

## BACK-ARC-04 — Structure du projet

Le dossier `src/` est organisé en répertoires par responsabilité : `Controller/`, `Service/`, `Repository/`, `Entity/`, `Dto/`, `Mapper/`, `Exception/`, `Security/`, `EventSubscriber/`. Chaque répertoire correspond à une couche de l'architecture.

## BACK-ARC-05 — Repository Pattern

Le Repository Pattern abstrait l'accès aux données, centralise les requêtes métier et améliore la testabilité en découplant la logique de persistance du reste de l'application.

## BACK-ARC-06 — DTO Pattern

Les DTOs assurent la validation des entrées, la désérialisation automatique des données HTTP et le découplage entre la couche API et le domaine métier.

## BACK-ARC-07 — Service Layer Pattern

La Service Layer encapsule la logique métier, orchestre les opérations entre les différentes couches et favorise la réutilisabilité du code.
