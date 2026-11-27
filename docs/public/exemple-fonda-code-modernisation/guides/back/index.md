# Guide Back

## Convention de chargement

Chaque fichier listé dans ce manifest est une version condensée (`*.short.md`) : règles avec IDs stables, descriptions concises, sans exemples de code détaillés.

**Pour chaque fichier `X.short.md`, une version complète `X.md` existe au même emplacement.** Elle contient les exemples de code, les cas particuliers, les explications détaillées et les patterns d'implémentation — les IDs des règles sont identiques dans les deux versions.

**Charger la version complète `X.md` uniquement si :**
- Un exemple de code ou un pattern d'implémentation est nécessaire pour préciser une tâche
- Une règle citée manque de contexte pour être appliquée correctement
- Une décision technique dépend d'un détail non visible dans la version condensée

Dans les autres cas, la version condensée suffit pour la planification et la citation des règles.

---

| Fichier | Préfixe ID | Scope | Description |
|---|---|---|---|
| code-standards.short.md | BACK-STD | * | Nommage fichiers, classes, méthodes, constantes — conventions PSR |
| architecture.short.md | BACK-ARC | * | Architecture modulaire, structure des dossiers, couches applicatives |
| request-lifecycle.short.md | BACK-RLC | controller, endpoint, route, middleware | Cycle de vie d'une requête HTTP, composants traversés |
| create-controller.short.md | BACK-CTL | controller, endpoint, route | Structure des controllers REST, ControllerHelper, réponses standardisées |
| create-dto.short.md | BACK-DTO | dto, schema, input, output | Création des DTOs, validation automatique, DtoResolver |
| create-entity.short.md | BACK-ENT | entity, model | Entités Doctrine, relations, contraintes, groupes de sérialisation |
| create-repository.short.md | BACK-REP | repository, entity, db | Repositories, AbstractSearchableRepository, filtrage/tri/pagination |
| create-mapper.short.md | BACK-MAP | dto, entity, service | Mappers DTO↔Entity, transformations, hashage |
| create-service.short.md | BACK-SVC | service, business-logic, use-case | Services métier, orchestration Repository/Mapper, règles business |
| exception-handling.short.md | BACK-EXC | * | Types d'exceptions, ExceptionSubscriber, réponses JSON d'erreur |
| logging.short.md | BACK-LOG | logging, service | Conventions de logging des actions métier, niveaux de gravité |
| jwt-auth.short.md | BACK-AUTH | auth, security, middleware | Mise en place JWT, composants d'authentification Symfony |
| database-setup.short.md | BACK-DB | db, migration, entity | Migrations Doctrine, fixtures, données de test |
| api-reference.short.md | BACK-API | controller, endpoint, route | Référence des endpoints API, formats de requête et réponse |
| testing.short.md | BACK-TST | test-unit, test-integration, test-e2e | Stratégie pyramide PHPUnit, patterns de tests par couche |
| tdd-conventions.short.md | BACK-TDD | test-unit, test-integration | Conventions Test First pour la logique métier |
| mocking-strategies.short.md | BACK-MOC | test-unit | Doubles de test, mocks/stubs/spies, isolation des dépendances |
| debugging.short.md | BACK-DBG | test-unit, test-integration, test-e2e | Outils de débogage, Symfony Profiler, résolution des problèmes |
| getting-started.short.md | BACK-GEN | * | Stack technique, setup de l'environnement, commandes de base |
