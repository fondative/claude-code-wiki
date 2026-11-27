# Progression — 01_static_content / 01_content_lookup

Base SHA back : 87dedc9
Baseline back tests : 0/0 — aucun (suite vide : `tests/Unit` absent, PHPUnit s'arrête sur « Test directory not found »)
Baseline back lint : 149 violations (34 erreurs, 115 avertissements, 10 fichiers : config/preload.php, config/reference.php, public/index.php, src/Exception/ConflictException.php, src/Exception/DomainException.php, src/Exception/InternalException.php, src/Helper/ControllerHelper.php, src/Repository/AbstractSearchableRepository.php, src/Security/JwtAuthenticator.php, tests/bootstrap.php)
Baseline back typecheck : non mesuré (aucun outil dans la cible)
Guide back : guides/back — code-standards.short.md (BACK-STD), architecture.short.md (BACK-ARC), exception-handling.short.md (BACK-EXC), getting-started.short.md (BACK-GEN) — universels ; create-entity.short.md (BACK-ENT) — entity ; create-repository.short.md (BACK-REP) — repository, db ; database-setup.short.md (BACK-DB) — migration, db ; create-service.short.md (BACK-SVC) — service ; create-mapper.short.md (BACK-MAP) — service, entity (chargé par scope, aucune règle citée : pas de mapper dans cette feature) ; logging.short.md (BACK-LOG) — logging, service ; testing.short.md (BACK-TST), tdd-conventions.short.md (BACK-TDD), mocking-strategies.short.md (BACK-MOC), debugging.short.md (BACK-DBG) — test-unit, test-integration
Guide front : guides/front — code-standards.short.md (FRONT-STD), code-documentation.short.md (FRONT-DOC), architecture.short.md (FRONT-ARC), getting-started.short.md (FRONT-GEN) — universels ; aucune tâche front dans ce plan
Commande back tests : docker compose exec -T app php bin/phpunit
Commande back lint : docker compose exec -T app vendor/bin/phpcs
Commande back couverture : docker compose exec -T -e XDEBUG_MODE=coverage app php bin/phpunit --coverage-text
Commit feature back : c0dadb2
Résultat back tests : 25/25
Résultat back couverture : 14,1 %
Terminée le : 2026-11-25 19:21
Application back : http://localhost:8001 (override local work/compose.target-back.port.yml : le port 8000 de l'hôte est pris par un autre projet)

## T01 — Créer le socle `StaticContent` avec reprise des données legacy et lecture par slug
- Statut : done
- Commit : c51bb48
- Review : 1 tour(s) — dernier tour : Prêt à commiter
- Défauts : aucun Critical ni Important
- Remarques : R1.1 Minor tests/Unit/.gitkeep, tests/Functional/.gitkeep — fichiers hors liste de la tâche ; conservés, jugé infondé : sans ces dossiers, `php bin/phpunit` s'arrête (« Test directory not found ») et la commande de test confirmée ne tourne pas. R1.2 Minor config/services.yaml — hors liste de la tâche, écart justifié : bloc `when@test` qui rend `StaticContentService` public (BACK-TST-16), sans lequel le test ne peut pas le lire dans le conteneur. Migration générée par `doctrine:migrations:diff` expurgée des `DROP TABLE categories/regions/users`, tables résiduelles d'un essai précédent dans la base de dev, étrangères au dépôt.
- Sous-tâches : aucune

## T02 — Créer `EmailTemplateRenderer` : rendu des modèles d'e-mails par clé système, sans évaluation de code
- Statut : done
- Commit : 882c58d
- Review : 1 tour(s) — dernier tour : Prêt à commiter
- Défauts : R1.2 Minor tests/Unit/Service/EmailTemplateRendererTest.php:85 — exception vérifiée par try/catch sans `expectException` (BACK-TST-15), corrigé avant le commit (`expectException` + relance après les assertions)
- Remarques : R1.1 Minor config/services.yaml, tests/Unit/.gitkeep — hors liste de la tâche, écarts justifiés et mentionnés dans le commit : `EmailTemplateRenderer` public dans le conteneur de test (BACK-TST-16), `.gitkeep` retiré car `tests/Unit` porte désormais des tests
- Sous-tâches : aucune
