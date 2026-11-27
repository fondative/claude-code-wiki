# Conventions Test First pour la logique métier

## BACK-TDD-01 — Scope : composants à tester en Test First
Services métier, controllers, repositories, validators métier (logique business), calculateurs (PriceCalculator, TaxCalculator). Ce sont les composants où écrire les tests **avant** l'implémentation.

## BACK-TDD-02 — Scope : composants sans Test First obligatoire
Routes et configuration (tests fonctionnels après implémentation), `services.yaml`, `routes.yaml`, ExceptionSubscriber (tests d'intégration).

## BACK-TDD-03 — Scope : composants à ne pas tester
Entités, DTOs, Mappers. Ces composants ne contiennent pas de logique métier à spécifier.

## BACK-TDD-04 — Architecture et flux de test
Le flux `HTTP Request → Controller → DTO → Service → Repository → Entity` dicte les priorités de test. Service Layer et Controllers sont les composants prioritaires.

## BACK-TDD-05 — Étape 1 : identifier la logique métier avant de coder
Se demander : y a-t-il des règles de validation/calcul/transformation ? La logique peut-elle être testée unitairement ? Si oui, écrire les tests d'abord.

## BACK-TDD-06 — Étape 2 : écrire les tests de comportement pour un service
Créer le mock du repository et de l'entityManager dans `setUp()`. Écrire les cas nominaux et d'erreur avant d'implémenter le service.

## BACK-TDD-07 — Étape 3 : implémenter le service pour satisfaire les tests
Écrire l'implémentation minimale qui fait passer tous les tests. L'implémentation complète en un passage est acceptable.

## BACK-TDD-08 — Exemple pratique : service de mise à jour
Tester `testUpdateUserWithValidData()` (mock `findById` → retourne un user, mock `emailExists` → false) et `testUpdateUserNotFound()` (mock `findById` → null, expect `NotFoundException`).

## BACK-TDD-09 — Exemple pratique : tests de Controller
Mocker `UserService` et `ControllerHelper`. Tester que le controller appelle le bon service avec le bon DTO et retourne la bonne réponse HTTP.

## BACK-TDD-10 — Exemple pratique : tests de Mapper
Instancier le mapper directement (sans mock). Vérifier que les champs non-null sont copiés et que les champs null n'écrasent pas l'entité existante.

## BACK-TDD-11 — Nommage des tests
`testCreateUserWithValidData()` (nominal), `testCreateUserWithExistingEmail()` (erreur métier), `testUpdateUserNotFound()` (ressource manquante), `testSearchUsersWithFilters()` (avec paramètres).

## BACK-TDD-12 — Cas à couvrir pour les services
Cas nominal, validations métier (unicité, permissions, contraintes), cas d'erreur (ressource introuvable, données invalides), interactions repository (persist/flush vérifiés).

## BACK-TDD-13 — Anti-pattern : tests couplés à l'implémentation
Ne pas tester l'ordre d'appel des méthodes du repository. Tester le comportement observable (résultat retourné, exception levée), pas la séquence d'appels internes.

## BACK-TDD-14 — Anti-pattern : tests sans validation des interactions
Ne pas se contenter de `assertInstanceOf(User::class, $result)`. Vérifier `$this->repository->expects($this->once())->method('emailExists')` pour s'assurer que la validation a bien eu lieu.

## BACK-TDD-15 — Workflow Test First recommandé
1. Identifier la logique métier. 2. Spécifier les comportements (cas nominal + erreur). 3. Implémenter la solution complète. 4. Valider que tous les comportements passent. 5. Ajouter des tests fonctionnels pour l'intégration.
