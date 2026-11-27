---
scope: 01_static_content
feature: 02_public_page
version: 1
score: 95
decision: approved
mode: migration
scores: { guide: 92, codebase: 95, fidelity: 93, plan: 100 }
issues: { critical: 0, high: 0, medium: 2, low: 5 }
commit_back: 2b0b7e9
commit_front: 31297d7
---

# Page publique de contenu — Rapport de conformité

**Feature** : `01_static_content` / `02_public_page` · **Version** : V1 · **Date** : 2026-11-25 · **Mode** : migration · **Cibles** : back, front

## Stratégie d'analyse

Stratégie d'analyse pour 01_static_content / 02_public_page :
- Version à générer : V1
- Rapport précédent : aucun — score N/A
- Approche : analyse complète
- Mode : migration ; cibles : back, front
- Avancement : complet (.done.md)

Périmètre analysé : back `c0dadb2..2b0b7e9` (4 fichiers), front `cbe8b2e..31297d7` (19 fichiers, dont `package-lock.json`). Références : plan `artifacts/tasks/01_static_content_02_public_page.md`, migration `artifacts/migrations/01_static_content.md` (§02_public_page, TR-01 à TR-06, D-C), analyse `artifacts/analyses/01_static_content.md`, guides `guides/back` et `guides/front` (fichiers `.short.md` listés par le plan), captures `artifacts/ui/01_static_content/02_public_page/`.

## Résumé exécutif

> 🟢 **95/100** — Excellent · **Approuvé**

| Dimension | Score | Poids |
|---|---|---|
| Conformité au guide | 🟢 92/100 | 30 |
| Cohérence avec la cible | 🟢 95/100 | 25 |
| Fidélité à la source | 🟢 93/100 | 25 |
| Alignement avec le plan | 🟢 100/100 | 20 |

| 🔴 Critical | 🟠 High | 🟡 Medium | 🔵 Low | Total |
|:-:|:-:|:-:|:-:|:-:|
| 0 | 0 | 2 | 5 | 7 |

```mermaid
pie title Score par dimension
    "Guide" : 92
    "Cohérence" : 95
    "Fidélité" : 93
    "Plan" : 100
```

L'endpoint public `GET /api/pages/{slug}` et la page `/pages/:slug` sont conformes au plan : les 21 AC fonctionnels sont couverts par des tests qui passent, E01 (404 et page `not-found` en anglais), E02 (modèles lisibles en brut) et E03 (assainissement DOMPurify par liste blanche) sont implémentés comme décidé, et la fixture `StaticContentFixtures` recharge les 8 contenus legacy dans l'ordre. Les écarts relevés sont mineurs : une erreur API autre que 404 n'atteint pas l'`ErrorFallback` prévu (I-005), et la mise en page commune ne ressemble pas encore à celle du legacy (I-006, hors des fichiers de la feature).

Limites de l'analyse :
- **Paramètre `CAPTURES` absent du prompt** : les captures n'ont pas été transmises en paramètre. L'analyse d'interface s'appuie sur les fichiers présents dans `artifacts/ui/01_static_content/02_public_page/` : références legacy (`*@1280.png`, `.aria.yml`), captures de la cible (`cible/`), comparaisons (`ecarts/`) et `admis.json`. La planche est déclarée validée le 2026-11-25 dans `.done.md`. Les captures de la cible datent de 19:31 et la feature a été terminée à 23:37 : entre les deux, les corrections de relecture R1.3 à R1.5 ne touchent pas le rendu, mais aucune capture n'a été refaite.
- **Test e2e d'interface non exécuté** : `tests/e2e/page-contenu.ui.spec.mjs` n'a pas de commande dans `COMMANDES`. Le résultat 3/3 vient de `.done.md` et n'a pas été mesuré ici. AC-T02-09 à AC-T02-14 ont été jugés sur les captures.
- **Back typecheck** : aucune commande déclarée pour la cible, donc non mesuré.
- **Couverture front** : le global (19,1 %) est sous le seuil de FRONT-TST-19 (70 %). Les fichiers non couverts sont tous antérieurs à la feature (composants shadcn `src/components/ui/`, `error-handler.ts`, `main.tsx`…), et ceux de la feature sont à 100 % des lignes. Aucune déduction : ce manque de couverture précède la feature.
- **Lint back** : 149 violations (34 erreurs, 115 avertissements) dans 10 fichiers que la feature n'a pas touchés, comme dans la baseline. Elles ne sont pas imputées à la feature.
- Baselines présentes dans `.done.md` (back 25/25, front 0/0) : la règle des suites en échec s'applique avec baseline, et aucun test n'est en échec.

## Résultats des outils

| Cible | Outil | Commande | Résultat | Statut |
|---|---|---|---|---|
| back | tests | `docker compose exec -T app php bin/phpunit` | 31/31 — 97 assertions | ✅ |
| back | lint | `docker compose exec -T app vendor/bin/phpcs` | 0 violation sur les 4 fichiers de la feature — 149 violations hors feature (34 erreurs, 115 avertissements, 10 fichiers), comme la baseline | ✅ |
| back | typecheck | — | non exécuté : aucune commande de typecheck déclarée pour la cible | ➖ |
| back | couverture | `docker compose exec -T -e XDEBUG_MODE=coverage app php bin/phpunit --coverage-text` | 29,8 % | ✅ |
| front | tests | `npx vitest run` | 19/19 — 3 fichiers de test | ✅ |
| front | lint | `npm run lint` | 0 violation | ✅ |
| front | typecheck | `npm run typecheck` | 0 erreur | ✅ |
| front | couverture | `npx vitest run --coverage` | 19,1 % | ⚠️ |
| front | e2e | — | non exécuté : aucune commande e2e confirmée | ➖ |

Notes :
- Couverture back : les classes de la feature (`PageController`, `StaticContentFixtures`) sont à 100 %. Le guide back ne fixe aucun seuil, la valeur est donc informative.
- Couverture front : le seuil global de 70 % (FRONT-TST-19) n'est pas atteint par le projet. Les fichiers de la feature sont à 100 % des lignes (`static-content-page.tsx`, `use-static-contents.ts`, `render-static-content.ts`, `static-contents.ts`, `static-content-body.tsx`, `not-found.tsx`), ce qui satisfait les seuils hooks/utilitaires (90 %) et features (80 %). Voir les limites.
- Typecheck front : l'erreur de la baseline (`tests/utils/msw-utils.ts:2`, module `@tests/mocks/server` introuvable) est corrigée par la création de `tests/mocks/server.ts`.

## 1. Conformité au guide

Score 🟢 92/100 — calcul : `100 − (2·4) = 92`.

Règles vérifiées sans écart. Back : BACK-ARC-02, BACK-ARC-04, BACK-STD-01, BACK-STD-10, BACK-STD-14, BACK-STD-15, BACK-CTL-01, BACK-CTL-02, BACK-CTL-09, BACK-CTL-10, BACK-CTL-11, BACK-CTL-15, BACK-CTL-17, BACK-RLC-05, BACK-RLC-06, BACK-API-03, BACK-API-06, BACK-API-08, BACK-ENT-05, BACK-DB-02, BACK-DB-03, BACK-DB-10, BACK-EXC-03, BACK-EXC-11, BACK-EXC-18 à BACK-EXC-21, BACK-TST-03, BACK-TST-05, BACK-TST-06, BACK-TST-12, BACK-GEN-11. Front : FRONT-ARC-06 à FRONT-ARC-08, FRONT-STD-01, FRONT-STD-02, FRONT-STD-06, FRONT-STD-07, FRONT-STD-13, FRONT-STD-14, FRONT-STD-16, FRONT-RTE-04, FRONT-RTE-07, FRONT-RTE-08, FRONT-RTE-10, FRONT-FEA-01, FRONT-FEA-05 à FRONT-FEA-07, FRONT-STA-01, FRONT-STA-04 à FRONT-STA-06, FRONT-API-01, FRONT-API-02, FRONT-API-06, FRONT-API-07, FRONT-API-11, FRONT-API-14, FRONT-STY-01, FRONT-STY-02, FRONT-TST-01, FRONT-TST-02, FRONT-TST-05, FRONT-TST-08, FRONT-TST-13, FRONT-TST-15, FRONT-TST-16, FRONT-TDD-01, FRONT-TDD-03, FRONT-MOC-04, FRONT-MOC-07, FRONT-MOC-16.

- **I-001** — Politique de retry recopiée de la configuration globale
  - **Sévérité** : 🔵 Low
  - **Localisation** : `src/hooks/use-static-contents.ts:32`
  - **Source** : `FRONT-STA-08`
  - **Attendu** : la configuration React Query (dont `retry: 1`) n'est définie qu'une fois, dans `src/app/query-client.ts`. Les requêtes ne surchargent que ce qui diffère.
  - **Constaté** : `retry: (failureCount, error) => !isNotFoundError(error) && failureCount < 1` recopie la valeur `1` de `query-client.ts:8` pour exclure le 404 (remarque R1.2 de `.done.md`, non corrigée).
  - **Impact** : si le `retry` global change, cette requête restera sur l'ancienne valeur.
  - **Recommandation** : écrire `!isNotFoundError(error) && failureCount < (queryClient.getDefaultOptions().queries?.retry as number)`, ou une constante partagée exportée par `query-client.ts`.

- **I-002** — Tests d'intégration sur le `QueryClient` de l'application, avec retry
  - **Sévérité** : 🔵 Low
  - **Localisation** : `tests/integration/static-content-page.integration.test.tsx:6`, `:16` ; `tests/integration/not-found.integration.test.tsx:5`, `:17`
  - **Source** : `FRONT-TST-11`
  - **Attendu** : les tests d'intégration fournissent un `QueryClientProvider` dont le client a `retry: false`, comme `createTestQueryClient()` (`tests/utils/test-utils.tsx`).
  - **Constaté** : les deux fichiers rendent avec le singleton `queryClient` de `src/app/query-client.ts` (`retry: 1`, cache partagé). Le premier le vide en `afterEach`, le second ne le vide pas. Ce choix s'explique : le loader de la page précharge dans ce singleton. Mais un scénario d'erreur non-404 serait retenté, et l'état du cache peut fuir d'un test à l'autre.
  - **Impact** : tests plus lents et plus fragiles dès qu'ils couvriront des erreurs serveur.
  - **Recommandation** : appeler `queryClient.setDefaultOptions({ queries: { retry: false } })` dans le setup des tests (et `queryClient.clear()` après chaque test des deux fichiers), ou injecter le client dans le loader.

- **I-003** — Types de retour implicites sur deux fonctions exportées
  - **Sévérité** : 🔵 Low
  - **Localisation** : `src/hooks/use-static-contents.ts:28`, `src/app/routes/static-content-page.tsx:14`
  - **Source** : `FRONT-STD-12`
  - **Attendu** : typage explicite des retours.
  - **Constaté** : `staticContentPageQueryOptions(slug)` et `loader({ params })` n'annoncent pas leur type de retour. Le hook `useStaticContentPage` l'annonce depuis la correction R1.3.
  - **Impact** : un changement de signature passe sans erreur de compilation.
  - **Recommandation** : annoter `loader(...): Promise<null>` et typer le retour de `staticContentPageQueryOptions`.

- **I-004** — Tests e2e hors convention de nommage et commentés en français
  - **Sévérité** : 🔵 Low
  - **Localisation** : `tests/e2e/page-contenu.ui.spec.mjs:1-2`, `tests/e2e/page-contenu.cible.mjs:1-5`
  - **Source** : `FRONT-TST-03`
  - **Attendu** : tests Playwright nommés `{workflow}.spec.ts`, avec des commentaires en anglais (FRONT-STD-08).
  - **Constaté** : fichiers `.ui.spec.mjs` et `.cible.mjs` en JavaScript non typé, avec des commentaires d'en-tête en français. Ils sont générés par l'outillage recode et déposés avec l'accord de l'utilisateur (`.done.md`).
  - **Impact** : ces fichiers échappent au typecheck et à la convention du dépôt.
  - **Recommandation** : traduire les commentaires en anglais. Si l'outillage le permet, générer un `page-contenu.spec.ts` ; sinon, consigner l'exception dans le guide front.

## 2. Cohérence avec la cible

Score 🟢 95/100 — calcul : `100 − (5·1) = 95`.

La structure (`api/`, `hooks/`, `features/`, `lib/`, `types/`, `app/routes/`), le nommage, la validation zod du corps et la délégation au `ControllerHelper` et à l'`ExceptionSubscriber` suivent les usages de la cible. Le lint et le typecheck sont propres sur les fichiers de la feature.

- **I-005** — Une erreur API autre que 404 n'atteint pas l'`ErrorFallback` de l'application
  - **Sévérité** : 🟡 Medium
  - **Localisation** : `src/hooks/use-static-contents.ts:45`, `src/app/router.tsx:7-26`
  - **Source** : plan T02, fichier `src/app/routes/static-content-page.tsx` (« les autres erreurs remontent à l'`ErrorFallback` existant »)
  - **Attendu** : sur une erreur autre que 404 (500, réseau, corps rejeté par le schéma zod), la page affiche l'`ErrorFallback` de la cible (`src/components/common/error-fallback.tsx`, branché par `react-error-boundary` dans `src/app/index.tsx:12-26`).
  - **Constaté** : `throwOnError` relance l'erreur pendant le rendu d'une route d'un routeur de données. Aucune route ne déclare d'`errorElement` ou d'`ErrorBoundary`. React Router 7.12 (`node_modules/react-router/dist/development/chunk-EPOLDU6W.mjs:5940`, `:5983`) intercepte alors l'erreur à la route racine et affiche son élément par défaut, « Unexpected Application Error! ». L'`ErrorBoundary` de l'application n'est jamais atteint, et aucun test ne couvre ce cas.
  - **Impact** : en cas de panne de l'API, le visiteur voit l'écran brut de React Router au lieu de l'écran d'erreur de la charte.
  - **Recommandation** : déclarer un `ErrorBoundary` (ou `errorElement`) qui rend `ErrorFallback` sur la route racine de `router.tsx`, ou l'exporter depuis `static-content-page.tsx`. Ajouter un test d'intégration avec un handler MSW en 500.

## 3. Fidélité à la source

Score 🟢 93/100 — calcul : `100 − (5·1 + 2·1) = 93`.

| Contrôle | Statut | Constat |
|---|---|---|
| `02_public_page#E01` `Corriger : D-C` | ✅ | API en 404 au format `{ type, code, message, details.slug }` (`PageController.php`, `ErrorMessages.php:19`). La page rend `NotFound` dans `AppLayout`, avec ses textes passés en anglais. |
| `02_public_page#E02` `Reproduire` | ✅ | `GET /api/pages/abuse-report` en 200, texte brut. Le front l'affiche tel quel, variables non substituées. |
| `02_public_page#E03` `Corriger` | ✅ | `renderStaticContent` : `nl2br`, puis DOMPurify avec une liste blanche de balises et le seul attribut `href`. Script, `on*` et `javascript:` sont retirés. |
| R3 (retours à la ligne en `<br />`) | ✅ | `\r\n`, `\n` et `\r` donnent chacun un `<br />`. |
| R5 / RA-02_public_page-02 (titre non affiché) | ✅ | Le titre n'apparaît ni dans la page ni dans `document.title`. |
| RA-02_public_page-05 / contrôle d'accès (lecture publique) | ✅ | Aucun `access_control` sur `/api/pages`. Le front appelle en `skipAuth: true`. |
| TR-01, TR-02, TR-04, TR-08 | ✅ | Route SPA, Doctrine, 404 JSON, UUID exposé. |
| R4 (`strip_tags` du slug) | ⚠️ | Voir I-007. |
| Interface `page-contenu` — zone de contenu (3 états) | ✅ | `ecarts/` : 0 écart non admis. Les 3 écarts de `slug-inconnu` sont admis par E01 (`admis.json`). Vérifié sur les images : rendu du titre h3 « Term of Use », des paragraphes et du modèle `abuse-report` identique. |
| Interface `page-contenu` — écran entier hors pied de page | ⚠️ | Voir I-006. |

L'analyse contient les blocs « Règles de validation » et « Contrôle d'accès » : pas de limite de format. La feature n'a pas de champ saisi à valider.

- **I-006** — Mise en page commune sans titre du site, menu ni colonne de droite
  - **Sévérité** : 🟡 Medium
  - **Localisation** : `src/components/layout/app-layout.tsx:6-14` (état `defaut`)
  - **Source** : `ui:page-contenu-defaut`
  - **Attendu** : écran entier conforme à la référence hors pied de page (AC-T02-12 à AC-T02-14, migration §02_public_page « À recréer : … mise en page commune (TR-06) ») : en-tête « Classified Ads Script », menu Home / Regions / Categories / Post an Ad, colonne de droite Login / Counters, contenu dans une colonne d'environ 850 px.
  - **Constaté** : sur les captures de la cible, l'en-tête n'affiche que « App ». Il n'y a ni menu ni colonne de droite, et la zone de contenu occupe toute la largeur (1248 px). Les états `slug-inconnu` et `modele-email` montrent le même écart. La comparaison automatique (`ecarts/`, portée `main`) ne l'a pas relevé. `AppLayout` n'est pas dans les fichiers du plan et n'a pas été modifié par la feature (remarque R1.1 de `.done.md`). Il relève du module transverse `07_layout` (`analyses/main.md:119`).
  - **Impact** : l'écran public ne reproduit pas encore la navigation legacy, et les AC visuels « écran entier » ne sont tenus que pour la zone de contenu.
  - **Recommandation** : faire arbitrer par l'utilisateur la prise en charge du layout commun (module `07_layout`, ou feature dédiée), puis compléter `AppLayout` avec les tokens de la cible. La feature n'est pas à reprendre pour ce point.

- **I-007** — Nettoyage `strip_tags` du slug ni reproduit ni déclaré
  - **Sévérité** : 🔵 Low
  - **Localisation** : `src/api/static-contents.ts:17`, `src/Controller/PageController.php:27-28`
  - **Source** : `analyses/01_static_content.md:133` (R4)
  - **Attendu** : le legacy retire les balises du slug reçu avant la recherche (`static-content.php:12`), et `?slug=<b>terms-of-use</b>` affiche « Terms of Use ». Un abandon de ce comportement figure au Delta (« À supprimer ou simplifier ») ou en écart.
  - **Constaté** : le slug est transmis tel quel, si bien qu'un slug balisé répond 404. Le Delta de la migration ne mentionne pas R4 (« À supprimer ou simplifier : aucun »).
  - **Impact** : quasi nul. TR-01 rend déjà caduques les anciennes URL, et D-B limite les slugs à `^[a-z0-9-]+$`. Il manque seulement une décision dans le document de migration.
  - **Recommandation** : déclarer l'abandon de R4 dans `artifacts/migrations/01_static_content.md` (Delta « À supprimer ou simplifier », justification TR-01/D-B). Aucune modification de code n'est nécessaire si l'abandon est confirmé.

## 4. Alignement avec le plan

Score 🟢 100/100 — calcul : `100 − 0 = 100`.

| AC | Test | Statut |
|---|---|---|
| AC-T01-01 | `PageControllerTest::testShowWithExistingPage` | ✅ |
| AC-T01-02 | `PageControllerTest::testShowWithExistingPageExposesOnlyPublicFields` | ✅ |
| AC-T01-03 | `PageControllerTest::testShowNotFound` | ✅ |
| AC-T01-04 | `PageControllerTest::testShowWithoutAuthorizationHeader` | ✅ |
| AC-T01-05 | `PageControllerTest::testShowWithEmailTemplateSlug` | ✅ |
| AC-T01-06 | `PageControllerTest::testLoadFixturesWithPurgedTableRestoresLegacyContents` | ✅ |
| AC-T02-01 | `static-content-page.integration` « should render the heading and paragraphs… » | ✅ |
| AC-T02-02 | « should not display the content title… » | ✅ |
| AC-T02-03 | `render-static-content.test.ts` (3 cas `it.each` + cas mixte), intégration « should render a line break element… » | ✅ |
| AC-T02-04 | test unitaire « should strip scripts… », intégration « should strip dangerous markup… » | ✅ |
| AC-T02-05 | `it.each` « should keep %s… », intégration « should render allowlisted formatting tags… » | ✅ |
| AC-T02-06 | « should display the not found page without content area… » | ✅ |
| AC-T02-07 | « should display the email template as is… » | ✅ |
| AC-T02-08 | « should send the request without authorization header… » (clé `auth-token` identique à `api-client.ts:79`) | ✅ |
| AC-T02-09 à AC-T02-11 | `tests/e2e/page-contenu.ui.spec.mjs` (3/3 selon `.done.md`, non réexécuté) et comparaisons `ecarts/` | ✅ (zone de contenu) |
| AC-T02-12 à AC-T02-14 | idem | ⚠️ écran entier : voir I-006, déjà compté en section 3 |
| AC-T02-15 | `not-found.integration.test.tsx` | ✅ |

- **Fichiers déclarés** : tous créés ou modifiés comme prévu. `StaticContentService.php` et `AppFixtures.php` sont inchangés, comme le plan le prévoit. `StaticContent.php` reçoit les groupes `default` (`systemKey` exclu) et `setCreatedAt()`, que la fixture exige pour poser les dates.
- **Fichiers hors liste** : `playwright.config.ts`, `tests/e2e/*`, script `test:e2e`, `@playwright/test`, `.gitignore`, exclusion e2e de `vitest.config.ts` et export de `routes` dans `router.tsx`. Ils servent au dépôt du test visuel prévu par le type de test `visual`, avec l'accord de l'utilisateur consigné dans `.done.md`. Aucune déduction.
- **Schémas** : réponse 200 limitée à `id`, `title`, `slug`, `content`. Réponse 404 `not_found_error` / `static_content_not_found` / « Static content not found » / `details.slug`. Route `/pages/:slug` enfant de `AppLayout`. Tout est conforme.
- **Fixtures** : `StaticContentFixtures` (8 contenus, `createdAt` à une seconde d'intervalle, référence `STATIC_CONTENT_REFERENCE` publique). Handlers MSW `terms-of-use`, `abuse-report`, `absent-xyz-0` (via le 404 par défaut), contenu piégé, jeton `auth-token`. Tout est présent.

## 5. Synthèse des issues

### 🟡 Medium

| ID | Titre | Localisation | Source |
|---|---|---|---|
| I-005 | Une erreur API autre que 404 n'atteint pas l'`ErrorFallback` | `src/hooks/use-static-contents.ts:45` | plan T02 (`static-content-page.tsx`) |
| I-006 | Mise en page commune sans titre du site, menu ni colonne de droite | `src/components/layout/app-layout.tsx:6-14` | `ui:page-contenu-defaut` |

### 🔵 Low

| ID | Titre | Localisation | Source |
|---|---|---|---|
| I-001 | Politique de retry recopiée de la configuration globale | `src/hooks/use-static-contents.ts:32` | `FRONT-STA-08` |
| I-002 | Tests d'intégration sur le `QueryClient` de l'application, avec retry | `tests/integration/static-content-page.integration.test.tsx:6` | `FRONT-TST-11` |
| I-003 | Types de retour implicites sur deux fonctions exportées | `src/hooks/use-static-contents.ts:28` | `FRONT-STD-12` |
| I-004 | Tests e2e hors convention de nommage et commentés en français | `tests/e2e/page-contenu.ui.spec.mjs:1-2` | `FRONT-TST-03` |
| I-007 | Nettoyage `strip_tags` du slug ni reproduit ni déclaré | `src/api/static-contents.ts:17` | `analyses/01_static_content.md:133` (R4) |

## 6. Recommandations

**Actions immédiates (Critical, High)** : aucune.

**Medium**
1. I-005 : ajouter un `ErrorBoundary` qui rend `ErrorFallback` sur la route racine (`src/app/router.tsx`) ou sur la route `pages/:slug`, et un test d'intégration où MSW répond 500.
2. I-006 : faire arbitrer par l'utilisateur la prise en charge du layout commun (`07_layout` : titre du site, menu, colonne Login / Counters) dans une feature dédiée. Le code de cette feature n'est pas en cause.

**Low**
3. I-001 : ne plus recopier `retry: 1`. Lire la valeur par défaut du client ou passer par une constante partagée.
4. I-002 : désactiver le retry du client dans les tests d'intégration et vider le cache après chaque test des deux fichiers.
5. I-003 : annoter les types de retour de `loader` et de `staticContentPageQueryOptions`.
6. I-004 : traduire en anglais les commentaires des fichiers e2e, ou consigner l'exception de l'outillage dans le guide front.
7. I-007 : déclarer l'abandon de R4 dans le Delta de `artifacts/migrations/01_static_content.md`.
