# Progression — 01_static_content / 03_footer_links

Base SHA back : 2b0b7e9
Base SHA front : b2ee5b5
Baseline back tests : 31/31 — aucun
Baseline back lint : 149 violations (34 erreurs, 115 avertissements, 10 fichiers hors périmètre, inchangés)
Baseline back typecheck : non mesuré (aucun outil dans la cible)
Baseline front tests : 22/22 — aucun (e2e 3/3)
Baseline front lint : propre
Baseline front typecheck : propre
Guide back : guides/back — code-standards.short.md (BACK-STD, `*`), architecture.short.md (BACK-ARC, `*`), exception-handling.short.md (BACK-EXC, `*`), getting-started.short.md (BACK-GEN, `*`), request-lifecycle.short.md (BACK-RLC, endpoint), create-controller.short.md (BACK-CTL, controller), api-reference.short.md (BACK-API, endpoint), create-repository.short.md (BACK-REP, repository), create-service.short.md (BACK-SVC, service), create-entity.short.md (BACK-ENT, entity — champ `createdAt`), database-setup.short.md (BACK-DB, migration), testing.short.md (BACK-TST, test-integration), tdd-conventions.short.md (BACK-TDD, test-integration)
Guide front : guides/front — code-standards.short.md (FRONT-STD, `*`), code-documentation.short.md (FRONT-DOC, `*`), architecture.short.md (FRONT-ARC, `*`), getting-started.short.md (FRONT-GEN, `*`), features.short.md (FRONT-FEA, component, layout), state-management.short.md (FRONT-STA, hook), api-integration.short.md (FRONT-API, api-client), styling.short.md (FRONT-STY, style, layout), testing.short.md (FRONT-TST, test-component), tdd-conventions.short.md (FRONT-TDD, test-component), mocking-strategies.short.md (FRONT-MOC, test-component)
Commande back tests : docker compose exec -T app php bin/phpunit
Commande back lint : docker compose exec -T app vendor/bin/phpcs
Commande back couverture : docker compose exec -T -e XDEBUG_MODE=coverage app php bin/phpunit --coverage-text
Commande front tests : npx vitest run
Commande front lint : npm run lint
Commande front typecheck : npm run typecheck
Commande front couverture : npx vitest run --coverage
Commande front e2e : UI_BASE_URL=http://localhost:5190 npx playwright test
Commit feature back : 6495f02
Commit feature front : 6a400ea
Résultat back tests : 42/42
Résultat back couverture : 37,3 %
Résultat front tests : 30/30
Résultat front couverture : 23,0 % (seuil du guide 70 % non atteint, fichiers de la feature à 96,9 % ; poursuite décidée par l'utilisateur le 2026-11-26, valable pour les features suivantes du chantier)
Terminée le : 2026-11-26 00:46
Test e2e d'interface : déposé — tests/e2e/pied-de-page.ui.spec.mjs (1/1, 4/4 au total)
Planche : validée le 2026-11-26
Application back : http://localhost:8001 (override local work/compose.target-back.port.yml)
Application front : http://localhost:5190 (lancé avec VITE_API_BASE_URL=http://localhost:8001/api)

## T01 — Créer l'endpoint `GET /api/pages` (liens de pied de page)
- Statut : done
- Commit : 8b06746
- Review : 2 tour(s) — dernier tour : Prêt à commiter (tour 2 sans relevé)
- Défauts : R1.1 Important src/Entity/StaticContent.php:30,46 et src/Controller/PageController.php:40 — groupes de sérialisation de l'entité modifiés (`page_detail`) contre la tâche et BACK-ENT-05/15 — corrigé : entité inchangée, liste filtrée par le contexte `attributes` de l'action
- Remarques : R1.2 Minor tests/Functional/PageControllerTest.php:46 — `tearDown()` recharge les fixtures (les tests d'intégration de 01 attendent les 8 contenus legacy au run suivant) : dette consignée. R2.1 Minor tests/Integration/StaticContent/StaticContentMigrationIntegrationTest.php:13 — `WebTestCase` sous tests/Integration, requis par l'appel HTTP d'AC-T01-09 ; fichier hors liste de la tâche. `createdAt` existant depuis 01 : aucune migration ajoutée.
- Sous-tâches : aucune

## T02 — Afficher les liens de pied de page dans `AppLayout`
- Statut : done
- Commit : ed9c4d0
- Review : 1 tour(s) — dernier tour : Prêt à commiter
- Défauts : R1.1 Minor tests/integration/footer-links.integration.test.tsx:163 — le test du cache ne prouvait pas la fraîcheur (layout jamais démonté), corrigé avant le commit (démontage puis remontage avec le même client) ; R1.2 Minor tests/integration/footer-links.integration.test.tsx:107 — liste vide : seul le lien du site doit rester, corrigé avant le commit ; R1.3 Minor src/api/static-contents.ts:34 — noms `getLinks` / `usePageLinks` hors FRONT-API-07 / FRONT-STA-04, justifiés en TSDoc avant le commit
- Remarques : clé de cache `links()` au lieu de `pages` (`pages()` existe déjà, préfixe des fiches de 02). Test de 02 « titre absent » restreint à `main` : le pied de page affiche légitimement un lien « Terms of Use ». Interface : 1 état comparé, aucun écart ; données de la comparaison simulées (4 liens de la référence legacy, `page.route` déclaré dans `donnees`, règle 7) ; tokens relevés (P4). Commentaires des fichiers e2e générés traduits en anglais.
- Sous-tâches : aucune
