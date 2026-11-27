# Progression — 01_static_content / 02_public_page

Base SHA back : c0dadb2
Base SHA front : cbe8b2e
Baseline back tests : 25/25 — aucun
Baseline back lint : 149 violations (34 erreurs, 115 avertissements, 10 fichiers hors périmètre, inchangés depuis 01_content_lookup)
Baseline back typecheck : non mesuré (aucun outil dans la cible)
Baseline front tests : 0/0 — aucun (aucun fichier de test : vitest sort en code 1 « No test files found »)
Baseline front lint : propre
Baseline front typecheck : 1 erreurs (tests/utils/msw-utils.ts:2 — module `@tests/mocks/server` introuvable, créé par T02)
Guide back : guides/back — code-standards.short.md (BACK-STD, `*`), architecture.short.md (BACK-ARC, `*`), exception-handling.short.md (BACK-EXC, `*`), getting-started.short.md (BACK-GEN, `*`), request-lifecycle.short.md (BACK-RLC, controller/endpoint), create-controller.short.md (BACK-CTL, controller/endpoint), api-reference.short.md (BACK-API, endpoint), create-entity.short.md (BACK-ENT, entity — groupes de sérialisation de la réponse), database-setup.short.md (BACK-DB, db — fixture des contenus), testing.short.md (BACK-TST, test-integration), tdd-conventions.short.md (BACK-TDD, test-unit/test-integration)
Guide front : guides/front — code-standards.short.md (FRONT-STD, `*`), architecture.short.md (FRONT-ARC, `*`), getting-started.short.md (FRONT-GEN, `*`), routing.short.md (FRONT-RTE, page/route), features.short.md (FRONT-FEA, page/layout/component), state-management.short.md (FRONT-STA, hook), api-integration.short.md (FRONT-API, api-client), styling.short.md (FRONT-STY, style/component), testing.short.md (FRONT-TST, test-component), tdd-conventions.short.md (FRONT-TDD, test-component), mocking-strategies.short.md (FRONT-MOC, test-component)
Commande back tests : docker compose exec -T app php bin/phpunit
Commande back lint : docker compose exec -T app vendor/bin/phpcs
Commande back couverture : docker compose exec -T -e XDEBUG_MODE=coverage app php bin/phpunit --coverage-text
Commande front tests : npx vitest run
Commande front lint : npm run lint
Commande front typecheck : npm run typecheck
Commande front couverture : npx vitest run --coverage
Commit feature back : 2b0b7e9
Commit feature front : 31297d7
Résultat back tests : 31/31
Résultat back couverture : 32,4 %
Résultat front tests : 19/19
Résultat front couverture : 19,1 % (seuil du guide 70 % non atteint, fichiers de la feature à 100 % ; poursuite décidée par l'utilisateur le 2026-11-25)
Terminée le : 2026-11-25 23:37
Test e2e d'interface : déposé — tests/e2e/page-contenu.ui.spec.mjs (3/3), @playwright/test ajouté avec l'accord de l'utilisateur
Planche : validée le 2026-11-25
Application back : http://localhost:8001 (override local work/compose.target-back.port.yml)
Application front : http://localhost:5190 (5173 à 5175 pris par des wikis en dev ; lancé avec VITE_API_BASE_URL=http://localhost:8001/api)

## T01 — Créer l'endpoint public `GET /api/pages/{slug}`
- Statut : done
- Commit : 900e3de
- Review : 2 tour(s) — dernier tour : Prêt à commiter (tour 2 sans relevé)
- Défauts : R1.1 Important src/DataFixtures/StaticContentFixtures.php:228 — PHPDoc absente sur `load()` (BACK-STD-10) ; R1.2 Minor tests/Functional/PageControllerTest.php:22 — empreintes SHA-256 sans provenance documentée ni message d'échec nommant le texte divergent — tous deux corrigés avant le commit
- Remarques : aucune ; `StaticContent` reçoit un setter `setCreatedAt()` (fichier déclaré « vérifier ») pour que la fixture pose les dates de création
- Sous-tâches : aucune

## T02 — Créer la page publique `/pages/:slug` avec rendu assaini du contenu
- Statut : done
- Commit : 81f6527
- Review : 1 tour(s) — dernier tour : Prêt à commiter (un premier relecteur interrompu par l'arrêt de session, relancé)
- Défauts : R1.3 Minor src/hooks/use-static-contents.ts:35 — type de retour explicite du hook (FRONT-STD-14), corrigé avant le commit ; R1.4 Minor tests/integration/static-content-page.integration.test.tsx:49 — absence du titre vérifiée sur toute la page, corrigé avant le commit ; R1.5 Minor playwright.config.ts — `baseURL` lu de `UI_BASE_URL`, corrigé avant le commit
- Remarques : R1.1 Minor src/components/layout/app-layout.tsx:6-10 — hors diff : en-tête « App » sans menu ni colonne latérale (Login, Counters) face au legacy, couleurs `bg-gray-50`/`text-gray-900` en dur ; relève du layout commun (`main.md §07_layout`), à remonter à l'utilisateur. R1.2 Minor src/hooks/use-static-contents.ts:27 — `failureCount < 1` recopie le `retry: 1` global de `query-client.ts`, non corrigé. Fichiers hors liste : `@playwright/test`, `playwright.config.ts`, script `test:e2e`, `.gitignore`, exclusion e2e de `vitest.config.ts` (dépôt du test e2e de l'écran) ; `routes` exporté par `router.tsx` pour les tests d'intégration. Interface : 3 états comparés, aucun écart non admis (slug-inconnu : 3 écarts admis E01, `admis.json`) ; tokens relevés (P4).
- Sous-tâches : aucune
