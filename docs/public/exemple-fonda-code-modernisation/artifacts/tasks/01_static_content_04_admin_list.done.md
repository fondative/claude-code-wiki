# Progression — 01_static_content / 04_admin_list

Base SHA back : 6495f02
Base SHA front : 6a400ea
Commit feature back : 11f27bb
Commit feature front : cc4206d
Terminée le : 2026-11-27 18:14
Planche : validée le 2026-11-27
Décision liens « [1] » / « [N] » du pager legacy : non reproduits, plan conservé (AC-T05-10, 5 numéros de page au plus) — décision de l'utilisateur le 2026-11-27
Baseline back tests : 42/42 — aucun
Baseline back lint : 149 violations (34 erreurs, 115 avertissements, 10 fichiers hors périmètre, inchangés)
Baseline back typecheck : non mesuré (aucun outil dans la cible)
Baseline front tests : 30/30 — aucun (e2e 4/4)
Baseline front lint : propre
Baseline front typecheck : propre
Guide back : guides/back (index présent, versions `*.short.md`) — code-standards (BACK-STD, `*`), architecture (BACK-ARC, `*`), request-lifecycle (BACK-RLC, endpoint), create-controller (BACK-CTL, controller), create-dto (BACK-DTO, dto), create-entity (BACK-ENT, entity), create-repository (BACK-REP, repository), create-mapper (BACK-MAP, entity/service), create-service (BACK-SVC, service), exception-handling (BACK-EXC, `*`), logging (BACK-LOG, service), jwt-auth (BACK-AUTH, auth/security — version complète `jwt-auth.md` lue pour `security.yaml`), database-setup (BACK-DB, db/migration), api-reference (BACK-API, endpoint), testing (BACK-TST, test-*), tdd-conventions (BACK-TDD, test-*), mocking-strategies (BACK-MOC, test-unit), debugging (BACK-DBG, test-*), getting-started (BACK-GEN, `*`)
Guide front : guides/front (index présent, versions `*.short.md`) — code-standards (FRONT-STD, `*`), code-documentation (FRONT-DOC, `*`), architecture (FRONT-ARC, `*`), features (FRONT-FEA, component/layout/page), routing (FRONT-RTE, page/route), state-management (FRONT-STA, store/hook), api-integration (FRONT-API, api-client), authentication (FRONT-AUTH, auth/store/hook), styling (FRONT-STY, style/component), testing (FRONT-TST, test-*), tdd-conventions (FRONT-TDD, test-*), mocking-strategies (FRONT-MOC, test-*), getting-started (FRONT-GEN, `*`)
Commande back tests : docker compose exec -T app php bin/phpunit
Commande back lint : docker compose exec -T app vendor/bin/phpcs
Commande back couverture : docker compose exec -T -e XDEBUG_MODE=coverage app php bin/phpunit --coverage-text
Commande front tests : npx vitest run
Commande front lint : npm run lint
Commande front typecheck : npm run typecheck
Commande front couverture : npx vitest run --coverage
Commande front e2e : UI_BASE_URL=http://localhost:5190 npx playwright test
Résultat back tests : 60/60
Résultat front tests : 68/68 (e2e 6/6)
Résultat back couverture : 71,8 %
Résultat front couverture : 46,8 % (seuil du guide 70 % non atteint ; poursuite décidée par l'utilisateur le 2026-11-26, valable pour les features suivantes du chantier)
Application back : http://localhost:8001 (override local work/compose.target-back.port.yml) ; base de dev dédiée `app_db_legacy` (DATABASE_URL dans `.env.local`, non commité) : `app_db` est partagée avec un autre projet Docker `target-back`
Application front : http://localhost:5190 (lancé avec VITE_API_BASE_URL=http://localhost:8001/api)

## T01 — Créer le socle d'authentification JWT : `POST /api/login` et `GET /api/me`
- Statut : done
- Commit : 2e882c0
- Review : 2 tour(s) — dernier tour : Prêt à commiter (tour 2 sans relevé)
- Défauts : R1.1 Important src/Service/UserService.php:35 — tentatives de connexion journalisées sans `ip_address` (BACK-LOG-09), corrigé avant le commit ; R1.3 Minor tests/Functional/AuthControllerTest.php:112 — commentaires `// Arrange` manquants (BACK-TST-06), corrigé avant le commit
- Remarques : R1.2 Minor tests/Functional/AuthControllerTest.php:25 — membre `ROLE_USER` des fixtures non créé (aucun AC de T01 ne s'en sert), reporté à T02. `.env` et `.env.test` modifiés par ajout en fin de fichier (le hook guard-paths interdit leur lecture ; accord de l'utilisateur) ; `.env.local` de dev créé hors dépôt. Migration générée expurgée des tables résiduelles `categories`, `regions`, `users` de la base de dev ; l'index `user_email_unique` de la table résiduelle `users` empêchera la migration en dev (base de test non concernée). AC-T01-03 et AC-T01-10 passaient au Red (validation du DtoResolver existant, garde de non-régression).
- Sous-tâches : aucune

## T02 — Créer l'endpoint `GET /api/admin/static-contents` réservé à `ROLE_ADMIN`
- Statut : done
- Commit : 3ad8eb6
- Review : 2 tour(s) — dernier tour : Prêt à commiter
- Défauts : R1.1 Important tests/Functional/AdminStaticContentControllerTest.php:83 — le tri secondaire par titre (AC-T02-03) n'était jamais sollicité, corrigé avant le commit (contenus de même date insérés hors ordre alphabétique ; vérifié par mutation) ; R1.2 Minor tests/Functional/AdminStaticContentControllerTest.php:166 — référence du nombre de requêtes mesurée sur 8 contenus au lieu de 11, corrigé avant le commit ; R1.3 Minor src/Controller/AdminStaticContentController.php:34 — `emailTemplate` du filtre d'attributs non expliqué, commenté avant le commit
- Remarques : R2.1 Minor src/Service/StaticContentService.php:65 — une clé `orderBy` non mappée fait perdre l'ordre par défaut, `page=0` donne un offset négatif (`SearchDto` existant) : dette pour les endpoints admin de 05 à 07. `isEmailTemplate()` ajouté au groupe `default` ; la lecture publique `GET /api/pages/{slug}` liste désormais ses attributs exposés. Membre `ROLE_USER` créé dans `setUp()` (reporté de T01). `tearDown()` recharge les fixtures (couplage de tests connu). Migration générée réduite à l'index `created_at`.
- Sous-tâches : aucune

## T03 — Créer la connexion : store d'authentification, API d'auth et page `/login`
- Statut : done
- Commit : 67a6b40
- Review : 2 tour(s) — dernier tour : Prêt à commiter (tour 2 sans relevé)
- Défauts : R1.1 Important src/features/auth/login-form.tsx:28 — message legacy affiché sur tout 401 et aucune information sur les autres erreurs (FRONT-API-12, FRONT-AUTH-07), corrigé avant le commit (code `invalid_credentials` seul, autres erreurs vers `handleApiError`, test 500 vérifié par mutation) ; R1.2 Minor tests/integration/auth/login-page.test.tsx:103 — rechargement de `/login` par l'intercepteur non détecté, corrigé avant le commit ; R1.3 Minor src/app/routes/login.tsx:3 — export `Component` manquant (FRONT-RTE-04), corrigé avant le commit ; R1.4 Minor src/features/auth/login-form.tsx:36 — titre en `<h2>`, passé en `<h1 text-2xl>` (FRONT-STY-03) avant le commit
- Remarques : R1.5 Minor — pas de test de composant isolé pour `LoginForm` (couvert par le test d'intégration de la page ; le plan ne liste que deux fichiers de test), noté au commit. Handlers MSW ajoutés à `tests/mocks/server.ts` (le `tests/mocks/handlers.ts` du plan n'existe pas). Test de 02 « jeton stocké non envoyé » passé du `localStorage` au store.
- Sous-tâches : aucune

## T04 — Protéger la section `/admin` par `ROLE_ADMIN` et créer l'`AdminLayout`
- Statut : done
- Commit : 55e3566
- Review : 3 tour(s) — dernier tour : Prêt à commiter (tour 3 sans relevé)
- Défauts : R1.1 Important src/app/routes/auth-loader.ts:24 — toute erreur de `GET /api/me` déconnectait l'administrateur, corrigé avant le commit (seul un 401 redirige, les autres erreurs vont à l'`ErrorBoundary`, test 500 ajouté) ; R1.2 Important src/components/layout/admin-layout.tsx:25 — FRONT-STY-06 non appliquée (en-tête sans `h-16`, menu en liens stylés à la main), corrigé avant le commit ; R1.3 Minor src/components/layout/admin-layout.tsx:32 — espacement `py-4` au lieu de `py-6` (FRONT-STY-04), corrigé avant le commit ; R1.4 Minor src/components/layout/admin-layout.tsx:77 — tous les groupes du menu dépliés, corrigé avant le commit (seul le groupe courant) ; R1.5 Minor src/components/layout/admin-menu.ts:1 — TSDoc mal placé, `@example` manquant, paramètre `menu` inutilisé, corrigé avant le commit ; R1.6 Minor src/components/layout/admin-layout.tsx:47 — lien de groupe calculé deux fois, corrigé avant le commit (`groupHref`) ; R1.7 Minor src/hooks/use-auth.ts:90 — rejet de navigation non géré, corrigé avant le commit (`.finally`) ; R2.1 Important src/components/layout/admin-layout.tsx:84 — entrée courante en variant `secondary` (FRONT-STY-06/08), corrigé avant le commit (`ghost` + `aria-current="page"`) ; R2.2 Minor src/components/layout/admin-menu.ts:36 — `@example` faux tant que le menu est vide, corrigé avant le commit
- Remarques : R1.8 Minor — pas de test de composant isolé pour `AdminLayout`/`AdminUserMenu` : le test d'intégration couvre leur rendu ; le fil d'Ariane groupe → entrée et l'entrée courante (`aria-current`) seront testés avec T05 (AC-T05-09), le menu étant vide jusque-là. Noté au commit.
- Sous-tâches : aucune

## T05 — Créer la page `/admin/static-contents` : liste paginée des contenus
- Statut : done
- Commit : f9736bd
- Review : 2 tour(s) — dernier tour : Prêt à commiter (tour 2 sans relevé)
- Défauts : R1.1 Minor tests/integration/admin/static-content-list.test.tsx:255 — la boucle d'AC-T05-10 ne vérifiait rien sans pagination, corrigé avant le commit (deux paginations attendues) ; R1.2 Minor src/app/routes/admin/static-contents/index.tsx:37 — une page au-delà de la dernière affichait « No records. » et une pagination incohérente, corrigé avant le commit (redirection vers la dernière page comme Pager/Common.php:844, test ajouté, Red constaté)
- Remarques : R1.3 Minor — écarts de plan soumis à l'utilisateur : la fenêtre de pages garde 5 pages près des bords (page 1 sur 9 → 1..5), fidèle au pager legacy PEAR Sliding `expanded`, alors que le plan dit « ± 2, bornée » (exemples de AC-T05-08 respectés) ; les liens legacy « [1] » / « [N] » (première et dernière page, Sliding.php:173-181) ne sont pas reproduits, AC-T05-10 limitant à 5 liens de numéro. Visuel : 0 écart non admis sur `defaut` et `pagine` (admis : `texte:*` TR-08, `link:delete` construit par 05_admin_delete) ; données interceptées déclarées dans le scénario cible, connexion réelle sur l'API de dev. CLI shadcn annulé (il ajoutait les dépendances `cn` et `radix-ui` et voulait écraser button.tsx) : `pagination.tsx` écrit à la main. e2e `.ts` rangés dans tsconfig.node.json, `testMatch` étendu. Handler MSW dans `tests/mocks/server.ts` (pas de `handlers.ts`).
- Sous-tâches : aucune
