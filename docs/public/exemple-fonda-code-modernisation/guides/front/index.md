# Guide Front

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
| code-standards.short.md | FRONT-STD | * | Nommage fichiers, composants, hooks, stores, constantes — conventions TypeScript/React |
| code-documentation.short.md | FRONT-DOC | * | Conventions JSDoc/TSDoc, documentation pragmatique des fonctions et types |
| architecture.short.md | FRONT-ARC | * | Stack technique, structure des dossiers, couches applicatives |
| features.short.md | FRONT-FEA | component, form, layout, page | Composants métier dans features/, orchestration hooks/UI, logique business |
| routing.short.md | FRONT-RTE | page, route | Organisation des routes, structure par module, loaders |
| state-management.short.md | FRONT-STA | store, state, hook | Zustand stores, React Query, séparation des responsabilités d'état |
| api-integration.short.md | FRONT-API | service, api-client | Configuration clients API, intercepteurs, gestion des erreurs HTTP |
| authentication.short.md | FRONT-AUTH | auth, hook, store | Tokens JWT côté front, état d'authentification Zustand, intercepteurs |
| styling.short.md | FRONT-STY | style, theme, component | Tailwind, règles CSS, structure des pages, layout par défaut |
| testing.short.md | FRONT-TST | test-unit, test-component, test-e2e | Stratégie pyramide, patterns de tests React par couche |
| tdd-conventions.short.md | FRONT-TDD | test-unit, test-component | Conventions Test First pour la logique métier React |
| mocking-strategies.short.md | FRONT-MOC | test-unit, test-component | MSW pour les API calls, isolation aux bonnes frontières |
| getting-started.short.md | FRONT-GEN | * | Stack technique, setup de l'environnement, commandes de base |
