---
scope: 01_static_content
feature: 03_footer_links
version: 1
score: 97
decision: approved
mode: migration
scores: { guide: 90, codebase: 100, fidelity: 100, plan: 98 }
issues: { critical: 0, high: 0, medium: 0, low: 7 }
commit_back: 6495f02
commit_front: 6a400ea
---

# Liens de pied de page — Rapport de conformité

**Feature** : `01_static_content` / `03_footer_links` · **Version** : V1 · **Date** : 2026-11-26 · **Mode** : migration · **Cibles** : back, front

## Stratégie d'analyse

Stratégie d'analyse pour 01_static_content / 03_footer_links :
- Version à générer : V1
- Rapport précédent : aucun — score N/A
- Approche : analyse complète
- Mode : migration ; cibles : back, front
- Avancement : complet (.done.md)

Périmètre analysé :
- **Back** : `git diff 2b0b7e9..6495f02` (5 fichiers).
- **Front** : `git diff b2ee5b5..6a400ea` (10 fichiers).
- **Plan** : `artifacts/tasks/01_static_content_03_footer_links.md`, avec T01 et T02 `done`.
- **Source** : `artifacts/migrations/01_static_content.md` §03_footer_links et transpositions TR-01 à TR-08, et `artifacts/analyses/01_static_content.md` (R6, R7, R15, D5, contrôle d'accès, pages et routes, SC-03_footer_links-01, RA-03_footer_links-01 à -04).
- **Guides** : `guides/back` et `guides/front`, fichiers `*.short.md` listés dans l'en-tête du plan.
- **Interface** : `artifacts/ui/01_static_content/03_footer_links/` (référence, capture de la cible, `ecarts/`, `planche.html`).

## Résumé exécutif

> 🟢 **97/100** — Excellent · **Approuvé**

| Dimension | Score | Poids |
|---|---|---|
| Conformité au guide | 🟢 90/100 | 30 |
| Cohérence avec la cible | 🟢 100/100 | 25 |
| Fidélité à la source | 🟢 100/100 | 25 |
| Alignement avec le plan | 🟢 98/100 | 20 |

| 🔴 Critical | 🟠 High | 🟡 Medium | 🔵 Low | Total |
|:-:|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 7 | 7 |

```mermaid
pie title Score par dimension
    "Guide" : 90
    "Cohérence" : 100
    "Fidélité" : 100
    "Plan" : 98
```

Ce que la feature livre :
- **Back** : `GET /api/pages` liste, sans authentification et sans limite, les contenus sans clé système. L'ordre est `createdAt` puis `title` croissants (R6, `01_content_lookup#E04`, TR-08).
- **Front** : `AppLayout` affiche ces liens vers `/pages/:slug`, séparés par « | », puis la ligne « ©2004-<année> Classified Ads Script ». Les données viennent d'une requête TanStack Query mise en cache.
- **Tests** : les 20 AC du plan sont couverts par des tests qui passent.
- **Interface** : la capture de la cible ne montre aucun écart avec la référence legacy.

Les sept issues sont toutes Low :
- Écarts de nommage ou de documentation au guide front (I-001, I-002, I-004).
- Fichiers e2e générés par l'outillage (I-003).
- Organisation des tests back (I-005, I-006).
- `meta.page` reflète un paramètre `page` que l'action ignore (I-007).

Limites de l'analyse :
- **CAPTURES** : le paramètre n'a pas été transmis dans le prompt de l'analyse. Les captures ont été lues dans `artifacts/ui/01_static_content/03_footer_links/` : référence, `cible/`, `ecarts/`, et une planche validée le 2026-11-26 d'après `.done.md`. Aucune capture n'a été relancée.
- **Back typecheck** : aucune commande déclarée pour la cible, donc non mesuré.
- **Lint back** : 149 violations (34 erreurs, 115 avertissements) dans 10 fichiers que la feature n'a pas touchés, identiques à la baseline. Elles ne sont pas imputées à la feature.
- **Couverture front** : le global (23,0 % des lignes) est sous le seuil de FRONT-TST-19 (70 %).
  - Les fichiers non couverts précèdent la feature (`src/components/ui/`, `error-handler.ts`, `main.tsx`…).
  - Les fichiers de la feature sont couverts au-delà de leurs seuils (voir les notes).
  - L'utilisateur a décidé de poursuivre le 2026-11-26, pour cette feature et les suivantes du chantier (`.done.md`).
  - Aucune déduction.
- **Couverture back** : la valeur varie d'une exécution à l'autre à code égal, 34,8 % sur trois exécutions et 37,3 % sur une. L'écart vient d'`ExceptionSubscriber` (39 ou 49 lignes couvertes sur 72). Le signe d'un état de base partagé entre exécutions est rapproché d'I-006. La valeur est informative, sans seuil dans le guide back.
- **Baselines** présentes dans `.done.md` (back 31/31, front 22/22, e2e 3/3) : la règle des suites en échec s'applique avec baseline, et aucun test n'est en échec.
- **Analyse** : elle contient les blocs « Règles de validation » et « Contrôle d'accès ». La feature n'a aucun champ saisi.

## Résultats des outils

| Cible | Outil | Commande | Résultat | Statut |
|---|---|---|---|---|
| back | tests | `docker compose exec -T app php bin/phpunit` | 42/42 — 120 assertions | ✅ |
| back | lint | `docker compose exec -T app vendor/bin/phpcs` | 0 violation sur les 5 fichiers de la feature — 149 violations hors feature (34 erreurs, 115 avertissements, 10 fichiers), comme la baseline | ✅ |
| back | typecheck | — | non exécuté : aucune commande de typecheck déclarée pour la cible | ➖ |
| back | couverture | `docker compose exec -T -e XDEBUG_MODE=coverage app php bin/phpunit --coverage-text` | 34,8 % | ✅ |
| front | tests | `npx vitest run` | 30/30 — 4 fichiers de test | ✅ |
| front | lint | `npm run lint` | 0 violation | ✅ |
| front | typecheck | `npm run typecheck` | 0 erreur | ✅ |
| front | couverture | `npx vitest run --coverage` | 23,0 % | ⚠️ |
| front | e2e | `UI_BASE_URL=http://localhost:5190 npx playwright test` | 4/4 — pied-de-page defaut ; page-contenu defaut, slug-inconnu, modele-email | ✅ |

Notes :
- **Couverture back**, classes de la feature :
  - `PageController` et `StaticContentService` : 100 % des lignes.
  - `StaticContentRepository` : 53,3 %. Les lignes non couvertes sont `getFilterMapping()`/`getOrderMapping()`, que la feature n'appelle pas, et `findPages()` est exécutée.
  - Une exécution sur quatre a donné 37,3 % (voir les limites).
- **Couverture front**, fichiers de la feature :
  - `use-static-contents.ts` : 94,4 % des lignes. Seule la ligne 41 (branche `retry` en fonction, de 02) n'est pas couverte. Le seuil hooks de 90 % est atteint.
  - `footer-links.tsx`, `app-layout.tsx`, `static-contents.ts` et `static-content.ts` n'apparaissent pas dans le rapport texte, qui masque les fichiers entièrement couverts.
- **Mesure manuelle** : en dehors des outils, la longueur des lignes a été mesurée avec `awk` sur les fichiers de la feature (I-002, I-003). La réponse de `GET /api/pages?page=3` a été lue sur l'application back en marche (I-007).

## 1. Conformité au guide

Score 🟢 90/100 — calcul : `100 − min(2·6, 10) = 90` (6 issues Low, plafond Low atteint).

Règles vérifiées sans écart :
- **Back**
  - Conventions générales : BACK-STD-01, BACK-STD-02, BACK-STD-09 (imports triés), BACK-STD-10 (PHPDoc des méthodes publiques), BACK-STD-14, BACK-STD-15 (`readonly class`), BACK-ARC-02, BACK-ARC-04, BACK-ARC-05, BACK-RLC-05.
  - Contrôleur et API : BACK-CTL-01, BACK-CTL-02 (`okCollectionResponse`), BACK-CTL-08, BACK-CTL-09, BACK-CTL-10, BACK-CTL-11 (action `search`), BACK-CTL-13 (GET liste → 200), BACK-CTL-17, BACK-API-04 (`{ data, meta: { page, count, total } }`).
  - Repository, service, entité et base : BACK-REP-08, BACK-REP-12 (`findPages()`), BACK-SVC-17 (`listPages()`), BACK-ENT-14 et BACK-DB-01/02 (`createdAt` existait déjà, donc ni entité ni migration modifiées, conformément au plan), BACK-EXC-14.
  - Tests : BACK-TST-03, BACK-TST-04, BACK-TST-05 (`testSearchWith…`), BACK-TST-06 (AAA commenté), BACK-TST-12 (purge et fixtures dans `setUp()`), BACK-TDD-01.
- **Front**
  - Conventions générales : FRONT-STD-01, FRONT-STD-02, FRONT-STD-06 (ordre des imports), FRONT-STD-12, FRONT-STD-13 (déclaration de fonction, sans prop), FRONT-STD-14 (retour typé de `usePageLinks`), FRONT-DOC-01 (TSDoc de `FooterLinks`, `usePageLinks`, `getLinks`, `staticContentLinkSchema`).
  - Architecture et données : FRONT-ARC-06, FRONT-ARC-07, FRONT-FEA-01, FRONT-FEA-05, FRONT-FEA-06 (la feature lit `@/hooks`, jamais `@/api`), FRONT-FEA-07, FRONT-STA-01, FRONT-STA-06 (`staticContentKeys.links()`), FRONT-API-06, FRONT-API-14.
  - Styles : FRONT-STY-01, FRONT-STY-02, FRONT-STY-04 (le pied de page passe de `bg-gray-800 text-white` à `bg-background`, `text-foreground`, `text-muted-foreground`, `border-foreground`), FRONT-STY-09.
  - Tests : FRONT-TST-02, FRONT-TST-07, FRONT-TST-11 (client applicatif sans retry), FRONT-TST-15, FRONT-TST-16, FRONT-TDD-02, FRONT-MOC-07, FRONT-MOC-15 (MSW en 500).

- **I-001** — Méthode d'API et hook de liste hors du nommage CRUD du guide
  - **Sévérité** : 🔵 Low
  - **Localisation** : `src/api/static-contents.ts:35`, `src/hooks/use-static-contents.ts:91`
  - **Source** : `FRONT-API-07` (et `FRONT-STA-04`)
  - **Attendu** : la lecture d'une collection s'appelle `getAll` dans l'objet API et `use<Entity>List()` dans le fichier de hooks de la ressource.
  - **Constaté** : la méthode s'appelle `getLinks` et le hook `usePageLinks`. Le choix est justifié en TSDoc (`static-contents.ts:30`, `use-static-contents.ts:89`) : la collection exclut les modèles d'e-mails et ne porte que titre et slug. La revue l'a accepté (R1.3 dans `.done.md`).
  - **Impact** : écart à la convention de nommage du dépôt. Une future liste d'administration (`04_admin_list`) devra choisir entre `getAll` et un second nom de liste sur le même objet.
  - **Recommandation** : garder les noms en l'état, la justification documentée étant recevable. Sinon, consigner dans le guide front l'exception des collections partielles d'une ressource. Réserver `getAll`/`useStaticContentList` à la liste d'administration de 04.

- **I-002** — Noms de tests de plus de 100 caractères
  - **Sévérité** : 🔵 Low
  - **Localisation** : `tests/integration/footer-links.integration.test.tsx:78`, `:148`, `:163`
  - **Source** : `FRONT-STD-04`
  - **Attendu** : 100 caractères au plus par ligne.
  - **Constaté** : les lignes `it('should separate consecutive links…`, `it('should display the copyright line…` et `it('should request the links once…` font 104, 102 et 111 caractères. Prettier ne coupe pas les chaînes, donc `npm run lint` reste propre.
  - **Impact** : lisibilité, écart à la règle de style du dépôt.
  - **Recommandation** : raccourcir les noms. Par exemple `should separate links with one bar when two links are listed`, `should show the copyright line when the layout is rendered` et `should request the links once when the layout is mounted again`.

- **I-003** — Tests e2e générés hors convention de nommage
  - **Sévérité** : 🔵 Low
  - **Localisation** : `tests/e2e/pied-de-page.ui.spec.mjs:1`, `tests/e2e/pied-de-page.cible.mjs:1`
  - **Source** : `FRONT-TST-03`
  - **Attendu** : tests Playwright nommés `{workflow}.spec.ts`, typés, à 100 caractères par ligne au plus.
  - **Constaté** :
    - Les fichiers sont en `.ui.spec.mjs` et `.cible.mjs`, en JavaScript non typé.
    - Certaines lignes dépassent 100 caractères : `pied-de-page.ui.spec.mjs:8` (135), `:14`, `:15`, et `pied-de-page.cible.mjs:18`.
    - Ce code est produit par l'outillage recode (`ui-references`), comme `page-contenu.ui.spec.mjs` de 02 (I-004 de ce rapport-là). Ses commentaires sont en anglais.
  - **Impact** : ces fichiers échappent au typecheck et à la convention du dépôt.
  - **Recommandation** : consigner dans le guide front l'exception des fichiers e2e générés par l'outillage, ou faire produire des `*.spec.ts` par l'outillage. Rien n'est à corriger à la main dans la feature.

- **I-004** — Hook public sans `@example`
  - **Sévérité** : 🔵 Low
  - **Localisation** : `src/hooks/use-static-contents.ts:85-91`
  - **Source** : `FRONT-DOC-07`
  - **Attendu** : un `@example` concis et prêt à copier dans la TSDoc de tout hook public.
  - **Constaté** : la TSDoc de `usePageLinks` décrit le partage par le cache et le comportement en erreur, mais n'a pas d'`@example`.
  - **Impact** : documentation IDE incomplète pour les consommateurs du hook.
  - **Recommandation** : ajouter un exemple minimal, par exemple `const { data } = usePageLinks(); const links = data?.data ?? [];`.

- **I-005** — Test d'intégration bâti sur `WebTestCase`
  - **Sévérité** : 🔵 Low
  - **Localisation** : `tests/Integration/StaticContent/StaticContentMigrationIntegrationTest.php:13`
  - **Source** : `BACK-TST-02`
  - **Attendu** : sous `tests/Integration/`, des tests `KernelTestCase` sur services et repositories. Les requêtes HTTP relèvent de `tests/Functional/` (`WebTestCase`, BACK-TST-03).
  - **Constaté** : la classe étend `WebTestCase` et vérifie AC-T01-09 par un appel `GET /api/pages`. La revue l'a relevé (R2.1), sans correction.
  - **Impact** : la frontière entre tests d'intégration et fonctionnels se brouille, et le test hérite des contraintes HTTP d'un test fonctionnel.
  - **Recommandation** : vérifier l'ordre après migration par `StaticContentService::listPages()` dans un `KernelTestCase`. Sinon, déplacer le test vers `tests/Functional/` sous un nom `…ControllerTest`.

- **I-006** — Tests liés par l'état de la base laissé d'une exécution à l'autre
  - **Sévérité** : 🔵 Low
  - **Localisation** : `tests/Functional/PageControllerTest.php:46-52`, `tests/Integration/StaticContent/StaticContentMigrationIntegrationTest.php:21-22`
  - **Source** : `BACK-TST-22`
  - **Attendu** : des tests indépendants, sans modification d'état global dont dépendrait un autre test.
  - **Constaté** :
    - `PageControllerTest::tearDown()`, ajouté par la feature, recharge les fixtures. Son commentaire dit que c'est pour que « les tests d'intégration de la prochaine exécution » trouvent les contenus legacy.
    - Le test de migration supprime tout le schéma de la base de test (`doctrine:schema:drop --full-database --force`) puis rejoue les migrations.
    - La revue a consigné cette dette (R1.2), née de `01_content_lookup`.
    - La couverture back varie à code égal (34,8 % ou 37,3 %), ce qui va dans le sens d'un état de départ variable.
  - **Impact** : un test interrompu ou lancé seul (`--filter`) peut laisser une base sur laquelle `StaticContentIntegrationTest` échoue au passage suivant.
  - **Recommandation** : faire préparer leurs données par les tests d'intégration de 01 (migrations ou fixtures dans `setUp()`, puis rollback), et retirer le `tearDown()` de `PageControllerTest`.

## 2. Cohérence avec la cible

Score 🟢 100/100 — calcul : `100 − 0 = 100`.

Le code suit les usages établis de la cible.

**Back**
- `findPages()` construit sa requête sur `self::ENTITY_ALIAS` et retourne un `Paginator`, comme `AbstractSearchableRepository::findWithCriteria()` (`src/Repository/AbstractSearchableRepository.php:41-62`). Le `Paginator` est le type que `okCollectionResponse` attend (`src/Helper/ControllerHelper.php:61`).
- Le service délègue au repository dans une `readonly class`, à côté de `getContentBySlug()`.
- Le contrôleur reste dans `PageController`, à côté de `show`.
- Le contexte `attributes` limite la réponse à titre et slug sans toucher aux groupes de l'entité, ce qui corrige le défaut R1.1 de la revue.

**Front**
- Le schéma zod est dans `src/types/static-content.ts`.
- La méthode est sur l'objet `staticContentsApi`, avec `skipAuth: true` comme `getBySlug`.
- La clé `links()` dérive de `staticContentKeys.all`.
- Le composant est rangé dans `src/features/static-content/`, à côté de `static-content-body.tsx`.
- Le handler MSW est ajouté au tableau existant de `tests/mocks/server.ts`.
- Le test d'intégration reprend `setupMockServer()` et `setupAppQueryClientWithoutRetry()`, déjà employés par `static-content-page.integration.test.tsx`.

**Outils et tests**
- Lint back propre sur les fichiers de la feature. Lint et typecheck front propres.
- Aucun test de la baseline n'échoue : back 31 → 42, front 22 → 30, e2e 3 → 4.
- Le test de 02 « titre absent » est restreint à `main` (`static-content-page.integration.test.tsx:51-52`). C'est une adaptation nécessaire, puisque le pied de page affiche désormais légitimement un lien « Terms of Use ». La règle vérifiée (R5 : le titre n'est pas affiché sur la page) reste intacte.

Aucune issue.

## 3. Fidélité à la source

Score 🟢 100/100 — calcul : `100 − 0 = 100`.

| Contrôle | Statut | Constat |
|---|---|---|
| R6 — tous les contenus hors modèles, ordre d'insertion, libellé par le titre, séparés par « \| » | ✅ | Aucune limite (`findPages()`, AC-T01-07 et AC-T01-11 avec 200 contenus). Tri `createdAt` puis `title` (TR-08). `FooterLinks` intercale exactement un « \| » entre deux liens (AC-T02-04). |
| `01_content_lookup#E04` `Corriger : D-A` — exclusion par la clé système | ✅ | `systemKey IS NULL` remplace `id>6` (`StaticContentRepository.php:71`). Un contenu « Abuse report » sans clé est listé (AC-T01-04). |
| `01_content_lookup#E01` `Corriger : D-B` — slug unique, plus de lien en double | ✅ | La contrainte unique vient de 01. Slugs distincts vérifiés (AC-T01-08). `RA-03_footer_links-04` (*à confirmer*) est remplacé, comme le plan le déclare. |
| RA-03_footer_links-01 | ✅ | « Terms of Use » puis « Privacy Policy » côté back (AC-T01-02) et côté front (AC-T02-01). |
| RA-03_footer_links-02 | ✅ | Aucun des six modèles listés (AC-T01-03). |
| RA-03_footer_links-03 — contenu nouveau visible aussitôt | ✅ | Le back le liste dès la requête suivante (AC-T01-05). Côté front, la requête est en cache pendant la fraîcheur du client (1 min, `query-client.ts:6`), comme le prévoit le `Mapping cible` de la migration (« alimenté par une requête mise en cache ») et le delta d'AC-T02-08. |
| SC-03_footer_links-01 — accès aux pages depuis le pied de page | ✅ | Un clic mène à `/pages/terms-of-use` et affiche la page (AC-T02-03). |
| Contrôle d'accès — « Voir les liens de pied de page » : aucun contrôle | ✅ | `/api/pages` est hors `access_control` (`config/packages/security.yaml`). Réponse 200 sans `Authorization` (AC-T01-01). Le front appelle avec `skipAuth: true`. |
| État « vide » (paragraphe vide en legacy) | ✅ | Aucun lien ni séparateur, la ligne de copyright reste (AC-T01-10, AC-T02-05). |
| TR-01 — URL `static-content.php?slug=` → `/pages/:slug`, lien du site → `/` | ✅ | AC-T02-02, AC-T02-07. |
| TR-02, TR-08 — Doctrine, UUID, tri par date de création | ✅ | Ordre vérifié après les migrations sur base vide (AC-T01-09). |
| TR-05 — charte cible | ✅ | Classes de tokens. Les valeurs relevées sur la capture (`oklch(0.556 0 0)` pour les liens, `oklch(0.145 0 0)` pour les séparateurs) figurent dans `tokens.json`. |
| TR-06 — layout React et appel d'API dédié | ✅ | `AppLayout` porte `FooterLinks`. En erreur 500, la page reste affichée, sans lien ni message (AC-T02-06). |
| Interface `pied-de-page` — état `defaut` | ✅ | Voir ci-dessous. |

**Interface `pied-de-page-defaut@1280`**
- **Comparaison automatique** : `ecarts/pied-de-page-defaut@1280.ecarts.json` compte 5 paires et 0 écart non admis. La planche indique « 1 état · 0 sans capture de la cible · 0 écart(s) non admis ».
- **Données** : celles de la cible sont simulées (`page.route` renvoie les quatre liens de la référence), ce que la capture déclare dans `donnees`.
- **Images** : sur les deux captures, la zone de pied de page se lit de la même façon.
  - Une ligne centrée « Terms of Use | Privacy Policy | Scn mwujocnl | Scn mwuk47dy », liens en gris et séparateurs en noir.
  - En dessous, « ©2004-2026 » suivi du lien gris « Classified Ads Script ».
  - Un filet sombre au-dessus du bloc.
- **Arbre d'accessibilité** : celui de la cible (`cible/…aria.yml`) reproduit celui de la référence, deux paragraphes avec le même ordre de liens et de séparateurs. Les URL sont transposées par TR-01.
- **Différences admises par TR-05** : police système 16 px au lieu d'Arial 15 px, et filet noir de 2 px.
- **Hors périmètre** : le reste de l'écran (en-tête « App », contenu d'accueil) relève de la mise en page commune (`07_layout`), déjà relevée pour 02 (I-006 du rapport de `02_public_page`). La capture de cette feature est bornée au `footer` (`scope: 'footer'`).

Changements non déclarés :
- L'échappement des titres par React, alors que le legacy les écrit sans échappement (`page-footer.php:16`), découle de TR-01.
- Le reste du comportement est soit du legacy, soit une transposition, soit un écart `Corriger` de 01.

Aucune issue.

## 4. Alignement avec le plan

Score 🟢 98/100 — calcul : `100 − 2·1 = 98`.

| AC | Test | Statut |
|---|---|---|
| AC-T01-01 | `PageControllerTest::testSearchWithoutAuthorizationHeader` | ✅ |
| AC-T01-02 | `PageControllerTest::testSearchWithFixturesListsPagesInLegacyOrder` | ✅ |
| AC-T01-03 | `PageControllerTest::testSearchWithFixturesExcludesEmailTemplates` | ✅ |
| AC-T01-04 | `PageControllerTest::testSearchWithTemplateLikePageWithoutSystemKey` | ✅ |
| AC-T01-05 | `PageControllerTest::testSearchWithNewPageListsItLast` | ✅ |
| AC-T01-06 | `PageControllerTest::testSearchWithSameCreationDateOrdersByTitle` | ✅ |
| AC-T01-07 | `PageControllerTest::testSearchWithTwelvePagesListsThemAll` | ✅ |
| AC-T01-08 | `PageControllerTest::testSearchWithFixturesReturnsDistinctSlugs` | ✅ |
| AC-T01-09 | `StaticContentMigrationIntegrationTest::testSearchAfterMigrationsOnEmptyDatabaseListsTermsBeforePrivacy` | ✅ |
| AC-T01-10 | `PageControllerTest::testSearchWithoutPagesReturnsEmptyList` | ✅ |
| AC-T01-11 | `PageControllerTest::testSearchWithTwoHundredPagesAnswersWithinBudget` (groupe `slow`, joué par la suite par défaut) | ✅ |
| AC-T02-01 | « should list the page links in api order when the layout is rendered » | ✅ |
| AC-T02-02 | « should point each link to its public page when the layout is rendered » | ✅ |
| AC-T02-03 | « should display the page when a footer link is clicked » | ✅ |
| AC-T02-04 | « should separate consecutive links with exactly one bar when the list has two links » | ✅ |
| AC-T02-05 | « should keep the copyright line without links when the list is empty » | ✅ |
| AC-T02-06 | « should keep the page without footer links nor error message when the api fails » | ✅ |
| AC-T02-07 | « should display the copyright line with the site link when the layout is rendered » | ✅ |
| AC-T02-08 | « should request the links once when the layout is mounted again within the cache freshness » | ✅ |
| AC-T02-09 | `tests/e2e/pied-de-page.ui.spec.mjs` (pied-de-page — defaut), comparaison `ecarts/` à 0 écart | ✅ |

- **Fichiers déclarés**
  - T01 : repository, service, `PageController` et `PageControllerTest` sont modifiés. `StaticContent.php` est inchangé et aucune migration n'est créée, puisque `createdAt` existait (cas prévu par le plan). `security.yaml` et `StaticContentFixtures` sont réutilisés tels quels.
  - T02 : les sept fichiers sont créés ou modifiés comme prévu. Les handlers vont dans `tests/mocks/server.ts`.
- **Fichiers hors liste**
  - `StaticContentMigrationIntegrationTest.php` porte le « test d'intégration qui joue les migrations Doctrine » qu'exige AC-T01-09 (section Fixtures du plan).
  - `tests/e2e/pied-de-page.*` sert le test visuel d'AC-T02-09.
  - `static-content-page.integration.test.tsx:51-52` est l'adaptation nécessaire décrite en section 2.
  - Aucun n'élargit le périmètre fonctionnel : aucune déduction.
- **Schémas** : la requête est conforme (sans corps, sans authentification) et la réponse 200 a la forme attendue. Une limite : `meta.page` n'est pas toujours 1 (I-007). Le front valide la réponse par zod, conformément au schéma consommé.
- **Fixtures** : `StaticContentFixtures` est chargée dans `setUp()` et donne à « Terms of Use » une date antérieure à « Privacy Policy » (8 dates distinctes, test de 02). Les contenus propres aux cas sont créés dans les tests. Les variantes MSW (liste vide, 500) sont présentes.

- **I-007** — `meta.page` reflète un paramètre `page` que l'action ignore
  - **Sévérité** : 🔵 Low
  - **Localisation** : `src/Controller/PageController.php:28-31` (via `src/Helper/ControllerHelper.php:69`)
  - **Source** : `BACK-API-04` (schéma Response 200 de T01 : `"meta": { "page": 1, "count": int, "total": int }`)
  - **Attendu** : `meta.page` vaut 1, puisque la liste n'est pas paginée et que tous les contenus sont rendus.
  - **Constaté** : `GET /api/pages?page=3` répond `{"data":[…2 liens…],"meta":{"page":3,"count":2,"total":2}}`. `okCollectionResponse` lit `page` dans la requête alors que l'action ne pagine pas. Une valeur non numérique donnerait `page: 0`.
  - **Impact** : la métadonnée contredit les données pour un client qui passe `page`. Le pied de page ne l'utilise pas.
  - **Recommandation** : documenter que `page` est ignoré, ou faire produire `page: 1` pour une collection non paginée (paramètre de `okCollectionResponse`). Ajouter un cas au test d'AC-T01-02 avec `?page=2`.

## 5. Synthèse des issues

### 🔵 Low

| ID | Titre | Localisation | Source |
|---|---|---|---|
| I-001 | Méthode d'API et hook de liste hors du nommage CRUD du guide | `src/api/static-contents.ts:35` | `FRONT-API-07` |
| I-002 | Noms de tests de plus de 100 caractères | `tests/integration/footer-links.integration.test.tsx:78` | `FRONT-STD-04` |
| I-003 | Tests e2e générés hors convention de nommage | `tests/e2e/pied-de-page.ui.spec.mjs:1` | `FRONT-TST-03` |
| I-004 | Hook public sans `@example` | `src/hooks/use-static-contents.ts:85-91` | `FRONT-DOC-07` |
| I-005 | Test d'intégration bâti sur `WebTestCase` | `tests/Integration/StaticContent/StaticContentMigrationIntegrationTest.php:13` | `BACK-TST-02` |
| I-006 | Tests liés par l'état de la base laissé d'une exécution à l'autre | `tests/Functional/PageControllerTest.php:46-52` | `BACK-TST-22` |
| I-007 | `meta.page` reflète un paramètre `page` que l'action ignore | `src/Controller/PageController.php:28-31` | `BACK-API-04` |

## 6. Recommandations

Actions immédiates (Critical, High) : aucune.

Medium : aucune.

Low :
1. **I-006** : rendre les tests d'intégration de 01 autonomes (données préparées dans `setUp()`, rollback), puis retirer le `tearDown()` de `PageControllerTest`. C'est aussi la piste à suivre pour la variation de couverture back.
2. **I-005** : tester l'ordre post-migration par le service dans un `KernelTestCase`, ou déplacer le test vers `tests/Functional/`.
3. **I-007** : figer `meta.page` à 1 pour une collection non paginée, ou documenter que `page` est ignoré, et le couvrir par un test.
4. **I-002** : raccourcir les trois noms de tests.
5. **I-004** : ajouter un `@example` à `usePageLinks`.
6. **I-001** : arbitrer dans le guide front le nommage des collections partielles, ou réserver `getAll`/`useStaticContentList` à 04.
7. **I-003** : traiter l'exception des fichiers e2e générés au niveau du guide ou de l'outillage. Rien n'est à faire dans le code de la feature.
