---
scope: 01_static_content
feature: 02_public_page
version: 2
score: 97
decision: approved
mode: migration
scores: { guide: 96, codebase: 100, fidelity: 93, plan: 100 }
issues: { critical: 0, high: 0, medium: 1, low: 3 }
commit_back: 2b0b7e9
commit_front: b2ee5b5
---

# Page publique de contenu — Rapport de conformité

**Feature** : `01_static_content` / `02_public_page` · **Version** : V2 · **Date** : 2026-11-26 · **Mode** : migration · **Cibles** : back, front

## Stratégie d'analyse

Stratégie d'analyse pour 01_static_content / 02_public_page :
- Version à générer : V2
- Rapport précédent : artifacts/reports/01_static_content_02_public_page_CONFORMITY_REPORT.md — score 95/100
- Approche : incrémentale depuis V1 (commit_back 2b0b7e9, commit_front 31297d7)
- Mode : migration ; cibles : back, front
- Avancement : complet (.done.md)
- Baseline : relevée (back 25/25, front 0/0)

Périmètre analysé :
- **Back** : `2b0b7e9..2b0b7e9`, aucun fichier modifié depuis V1.
- **Front** : `31297d7..b2ee5b5`, 8 commits de correction et 9 fichiers : `src/app/router.tsx`, `src/app/routes/static-content-page.tsx`, `src/components/common/route-error-fallback.tsx` (créé), `src/hooks/use-static-contents.ts`, `tests/e2e/page-contenu.cible.mjs`, `tests/e2e/page-contenu.ui.spec.mjs`, `tests/integration/not-found.integration.test.tsx`, `tests/integration/static-content-page.integration.test.tsx`, `tests/utils/query-client-utils.ts` (créé).
- Les 7 issues de V1 ont été revérifiées à leur emplacement.
- Captures rejouées pour cette version dans `artifacts/ui/01_static_content/02_public_page/conformite-V2/`.

## Historique des versions

| Version | Date | Score | Variation | Issues (C/H/M/L) |
|---|---|---|---|---|
| V1 | 2026-11-25 | 🟢 95/100 | — | 0/0/2/5 |
| V2 | 2026-11-26 | 🟢 97/100 | +2 | 0/0/1/3 |

```mermaid
xychart-beta
    title "Progression du score"
    x-axis ["V1", "V2"]
    y-axis "Score" 0 --> 100
    bar [95, 97]
```

## Résumé exécutif

> 🟢 **97/100** — Excellent · **Approuvé**

| Dimension | Score | Poids |
|---|---|---|
| Conformité au guide | 🟢 96/100 | 30 |
| Cohérence avec la cible | 🟢 100/100 | 25 |
| Fidélité à la source | 🟢 93/100 | 25 |
| Alignement avec le plan | 🟢 100/100 | 20 |

| 🔴 Critical | 🟠 High | 🟡 Medium | 🔵 Low | Total |
|:-:|:-:|:-:|:-:|:-:|
| 0 | 0 | 1 | 3 | 4 |

```mermaid
pie title Score par dimension
    "Guide" : 96
    "Cohérence" : 100
    "Fidélité" : 93
    "Plan" : 100
```

Quatre issues de V1 sont corrigées :
- **I-005** : une erreur API autre que 404 affiche désormais l'`ErrorFallback`, grâce à un `ErrorBoundary` posé sur la route racine. Un test d'intégration MSW en 500 le couvre.
- **I-001** : la politique de retry suit la configuration du client au lieu de la recopier.
- **I-002** : les tests d'intégration tournent sur un client sans retry, et son cache est vidé après chaque test.
- **I-003** : `loader` et `staticContentPageQueryOptions` déclarent leur type de retour.

Pour I-004, les commentaires des fichiers e2e sont passés en anglais. Le nommage `.ui.spec.mjs` / `.cible.mjs` imposé par l'outillage demeure.

Restent I-006 (mise en page commune, hors des fichiers de la feature) et I-007 (décision documentaire sur R4), aucune des deux n'étant imputable au code. Une nouvelle issue mineure apparaît : I-008, un nom de test de plus de 100 caractères. Le test e2e d'interface a cette fois été exécuté (3/3).

Limites de l'analyse :
- **Back typecheck** : aucune commande déclarée pour la cible, donc non mesuré.
- **Analyse incrémentale** : seul le code modifié depuis V1 a été analysé.
  - Le back n'a pas changé : ses constats V1 sont repris sans réexamen.
  - Des lignes de plus de 100 caractères existent dans des fichiers ou des lignes de la feature que V2 n'a pas modifiés : `static-content-page.integration.test.tsx:55`, `:78`, `:94`, `tests/unit/render-static-content.test.ts:26`, chaînes `className` de `src/app/routes/not-found.tsx:12` et `src/features/static-content/static-content-body.tsx:18`. V1 ne les avait pas relevées. Elles ne sont pas comptées ici (même code, même score). La recommandation d'I-008 les inclut.
- **Couverture front** : le global (20,6 % des lignes) reste sous le seuil de FRONT-TST-19 (70 %). Les fichiers non couverts sont antérieurs à la feature (composants `src/components/ui/`, `error-handler.ts`, `main.tsx`…), et l'utilisateur a décidé de poursuivre le 2026-11-25 (`.done.md`). Les fichiers de la feature respectent leurs seuils, voir les notes. Aucune déduction.
- **Lint back** : 149 violations (34 erreurs, 115 avertissements) dans 10 fichiers que la feature n'a pas touchés, comme dans la baseline. Elles ne sont pas imputées à la feature.
- **Baselines** présentes dans `.done.md` (back 25/25, front 0/0) : la règle des suites en échec s'applique avec baseline, et aucun test n'est en échec.
- **Captures** : 0 écart non admis sur les trois états. La planche a été validée le 2026-11-25.

## Résultats des outils

| Cible | Outil | Commande | Résultat | Statut |
|---|---|---|---|---|
| back | tests | `docker compose exec -T app php bin/phpunit` | 31/31 — 97 assertions | ✅ |
| back | lint | `docker compose exec -T app vendor/bin/phpcs` | 0 violation sur les 4 fichiers de la feature — 149 violations hors feature (34 erreurs, 115 avertissements, 10 fichiers), comme la baseline | ✅ |
| back | typecheck | — | non exécuté : aucune commande de typecheck déclarée pour la cible | ➖ |
| back | couverture | `docker compose exec -T -e XDEBUG_MODE=coverage app php bin/phpunit --coverage-text` | 32,4 % | ✅ |
| front | tests | `npx vitest run` | 22/22 — 3 fichiers de test | ✅ |
| front | lint | `npm run lint` | 0 violation | ✅ |
| front | typecheck | `npm run typecheck` | 0 erreur | ✅ |
| front | couverture | `npx vitest run --coverage` | 20,6 % | ⚠️ |
| front | e2e | `UI_BASE_URL=http://localhost:5190 npx playwright test` | 3/3 — page-contenu defaut, slug-inconnu, modele-email | ✅ |

Notes :
- **Couverture back** : `PageController` et `StaticContentFixtures` sont à 100 % des lignes. Le guide back ne fixe aucun seuil, la valeur est informative. Elle concorde avec le 32,4 % de `.done.md`. Le 29,8 % de V1 portait sur le même code back, inchangé depuis.
- **Couverture front**, fichiers de la feature :
  - `use-static-contents.ts` : 93,3 % des lignes. La ligne 37 n'est pas couverte : c'est la branche d'un `retry` global défini en fonction. Le seuil hooks de 90 % est atteint.
  - `static-content-page.tsx`, `router.tsx` et `route-error-fallback.tsx` : 100 % des lignes.
  - Les fichiers absents du tableau (`render-static-content.ts`, `static-contents.ts`, `static-content-body.tsx`, `error-fallback.tsx`…) sont entièrement couverts et masqués par le rapport.
- **E2E** : premier passage mesuré par cet outil. En V1, le 3/3 venait de `.done.md`.

## 1. Conformité au guide

Score 🟢 96/100 — calcul : `100 − (2·2) = 96`.

Règles vérifiées sans écart sur le code modifié :
- FRONT-STD-01, FRONT-STD-02, FRONT-STD-05, FRONT-STD-06 (ordre des imports de `route-error-fallback.tsx`, `router.tsx`, `use-static-contents.ts`), FRONT-STD-07 (TSDoc de `shouldRetryByDefault`, `RouteErrorFallback`, `setupAppQueryClientWithoutRetry`), FRONT-STD-08 (commentaires en anglais qui expliquent le pourquoi), FRONT-STD-12 (retours explicites de `loader`, `staticContentPageQueryOptions`, `shouldRetryByDefault`), FRONT-STD-13 ;
- FRONT-STA-08, FRONT-TST-04, FRONT-TST-05 (`beforeAll`/`afterEach`/`afterAll` en globals), FRONT-TST-11, FRONT-TST-15, FRONT-TST-16 (AAA dans les trois nouveaux tests), FRONT-MOC-04.

Revérification des issues V1 :

| Issue | Statut | Constat |
|---|---|---|
| I-001 (`FRONT-STA-08`) | ✅ corrigée | `use-static-contents.ts:33-45` lit `retry` sur `queryClient.getDefaultOptions()` à l'appel (fonction, nombre ou booléen). Le test « should retry a server error as many times as the query client default when it changes » le vérifie. Remarque sans déduction : si la configuration globale omettait `retry`, la fonction renverrait `false`, alors que TanStack Query applique 3 essais par défaut. FRONT-STA-08 impose `retry: 1` dans `query-client.ts`, donc ce cas ne se présente pas. |
| I-002 (`FRONT-TST-11`) | ✅ corrigée | `tests/utils/query-client-utils.ts` passe le client de l'application à `retry: false` pour le `describe`, le vide après chaque test et restaure ses options ensuite. Les deux fichiers d'intégration l'appellent. Le test « should request a failing page once… » vérifie l'absence de retry. |
| I-003 (`FRONT-STD-12`) | ✅ corrigée | `loader(...): Promise<null>` (`static-content-page.tsx:14`), et retour typé de `staticContentPageQueryOptions` (`use-static-contents.ts:51-60`). |
| I-004 (`FRONT-TST-03`) | ⚠️ partielle | Les commentaires sont traduits, mais le nommage reste celui de l'outillage. Voir ci-dessous. |

- **I-004** — Tests e2e hors convention de nommage
  - **Sévérité** : 🔵 Low
  - **Localisation** : `tests/e2e/page-contenu.ui.spec.mjs:1`, `tests/e2e/page-contenu.cible.mjs:1`
  - **Source** : `FRONT-TST-03`
  - **Attendu** : tests Playwright nommés `{workflow}.spec.ts`, typés.
  - **Constaté** :
    - Les commentaires d'en-tête sont en anglais depuis `dce25b1`, `0f7c930` et `b2ee5b5`, ce qui règle la partie FRONT-STD-08.
    - Les fichiers restent en `.ui.spec.mjs` et `.cible.mjs`, en JavaScript non typé.
    - Le code généré de `page-contenu.ui.spec.mjs` garde des lignes de plus de 100 caractères (1, 2, 7, 13, 14).
    - Ce nommage et ce code sont produits par l'outillage recode (`ui-references`), et la correction les a laissés tels quels à dessein.
  - **Impact** : ces fichiers échappent au typecheck et à la convention du dépôt.
  - **Recommandation** : consigner dans le guide front l'exception des fichiers e2e générés par l'outillage, ou faire générer un `page-contenu.spec.ts` par l'outillage. Rien n'est à corriger à la main dans la feature.

- **I-008** — Nom de test de plus de 100 caractères
  - **Sévérité** : 🔵 Low
  - **Localisation** : `tests/integration/static-content-page.integration.test.tsx:177`
  - **Source** : `FRONT-STD-04`
  - **Attendu** : 100 caractères au plus par ligne.
  - **Constaté** : la ligne `it('should retry a server error as many times as the query client default when it changes', async () => {`, ajoutée par `4b7adf8`, fait 107 caractères. Prettier ne coupe pas les chaînes, donc `prettier --check` et `eslint` restent propres. D'autres lignes de la feature, antérieures à V2, dépassent aussi (voir les limites).
  - **Impact** : lisibilité, écart à la règle de style du dépôt.
  - **Recommandation** : raccourcir le nom (par exemple `should follow the client retry default when it changes`), et traiter de même les lignes 55, 78 et 94 du fichier et `tests/unit/render-static-content.test.ts:26`.

## 2. Cohérence avec la cible

Score 🟢 100/100 — calcul : `100 − 0 = 100`.

Le code modifié suit les usages de la cible :
- `RouteErrorFallback` est un export nommé, rangé dans `src/components/common/` à côté de `error-fallback.tsx`, qu'il réutilise.
- La route racine le déclare par la propriété `ErrorBoundary`, dans le style `Component:` déjà employé par `router.tsx`.
- Le nouvel utilitaire de test est rangé dans `tests/utils/`, à côté de `msw-utils.ts` et `test-utils.tsx`.

Le lint et le typecheck sont propres. Aucun test de la baseline ni de V1 n'échoue.

Revérification des issues V1 :

| Issue | Statut | Constat |
|---|---|---|
| I-005 | ✅ corrigée | `router.tsx:12` déclare `ErrorBoundary: RouteErrorFallback` sur la route racine. `route-error-fallback.tsx` rend l'`ErrorFallback` existant avec l'erreur de `useRouteError()`. « should display the error fallback when the api answers a server error » vérifie, avec un handler MSW en 500, l'affichage de « Something went wrong » et l'absence de zone de contenu. Le 404 reste rendu par la page (`NotFound`). |

## 3. Fidélité à la source

Score 🟢 93/100 — calcul : `100 − (5·1 + 2·1) = 93`.

| Contrôle | Statut | Constat |
|---|---|---|
| `02_public_page#E01` `Corriger : D-C` | ✅ | Le back est inchangé : 404 `{ type, code, message, details.slug }`. Le front rend `NotFound` sur le 404, et les autres erreurs vont désormais à `ErrorFallback` (I-005). |
| `02_public_page#E02` `Reproduire` | ✅ | Le modèle `abuse-report` est affiché brut. Capture `modele-email` : 0 écart. |
| `02_public_page#E03` `Corriger` | ✅ | `render-static-content.ts` n'a pas changé depuis V1. |
| R3, R5 / RA-02_public_page-02, RA-02_public_page-05, TR-01, TR-02, TR-04, TR-08 | ✅ | Code inchangé depuis V1, tests passants. |
| R4 (`strip_tags` du slug) | ⚠️ | Voir I-007. |
| Interface `page-contenu` — zone de contenu (3 états) | ✅ | `conformite-V2/ecarts/` : `defaut` 0 écart, `modele-email` 0 écart, `slug-inconnu` 3 écarts admis par E01 (titre « Page not found », lien « Back to home », texte), 0 restant. Sur les images : titre h3 « Term of Use » puis trois paragraphes, et modèle « Abuse report: / $site_url/ad.php?id=$adid / $report », comme dans les références. |
| Interface `page-contenu` — écran entier hors pied de page | ⚠️ | Voir I-006. |

L'analyse contient les blocs « Règles de validation » et « Contrôle d'accès » : pas de limite de format. La feature n'a pas de champ saisi à valider.

- **I-006** — Mise en page commune sans titre du site, menu ni colonne de droite
  - **Sévérité** : 🟡 Medium
  - **Localisation** : `src/components/layout/app-layout.tsx:6-14` (état `defaut`)
  - **Source** : `ui:page-contenu-defaut`
  - **Attendu** : écran entier conforme à la référence hors pied de page (AC-T02-12 à AC-T02-14, migration §02_public_page, mise en page commune TR-06). La référence montre l'en-tête « Classified Ads Script », le menu Home / Regions / Categories / Post an Ad, la colonne de droite Login / Counters, et un contenu dans une colonne d'environ 850 px centrée dans 1050 px.
  - **Constaté** :
    - Captures `conformite-V2/` : l'en-tête n'affiche que « App ». Il n'y a ni menu ni colonne de droite, et le contenu occupe toute la largeur à partir de x = 16 px.
    - Les états `slug-inconnu` et `modele-email` montrent le même écart.
    - La comparaison automatique (portée `main`) ne le relève pas.
    - `AppLayout` n'a été modifié ni par la feature ni par ses corrections. Il relève du module transverse `07_layout`.
  - **Impact** : l'écran public ne reproduit pas encore la navigation legacy, et les AC visuels « écran entier » ne sont tenus que pour la zone de contenu.
  - **Recommandation** : faire arbitrer par l'utilisateur la prise en charge du layout commun (module `07_layout`, ou feature dédiée), puis compléter `AppLayout` avec les tokens de la cible. Le code de cette feature n'est pas en cause.

- **I-007** — Nettoyage `strip_tags` du slug ni reproduit ni déclaré
  - **Sévérité** : 🔵 Low
  - **Localisation** : `src/api/static-contents.ts:17`, `src/Controller/PageController.php:27-28`
  - **Source** : `analyses/01_static_content.md:133` (R4)
  - **Attendu** : le legacy retire les balises du slug reçu avant la recherche (`static-content.php:12`). L'abandon de ce comportement doit figurer au Delta (« À supprimer ou simplifier ») ou dans un écart.
  - **Constaté** : le slug est transmis tel quel. Le Delta de §02_public_page dit toujours « À supprimer ou simplifier : aucun » (`artifacts/migrations/01_static_content.md:97`, fichier inchangé depuis V1).
  - **Impact** : quasi nul. TR-01 rend déjà caduques les anciennes URL, et D-B limite les slugs à `^[a-z0-9-]+$`. Il manque seulement une décision dans le document de migration.
  - **Recommandation** : déclarer l'abandon de R4 dans le Delta de `artifacts/migrations/01_static_content.md`, en le justifiant par TR-01 et D-B. Aucune modification de code n'est nécessaire.

## 4. Alignement avec le plan

Score 🟢 100/100 — calcul : `100 − 0 = 100`.

| AC | Test | Statut |
|---|---|---|
| AC-T01-01 à AC-T01-06 | `PageControllerTest` (back inchangé, 31/31) | ✅ |
| AC-T02-01, AC-T02-02, AC-T02-03, AC-T02-04, AC-T02-05, AC-T02-06, AC-T02-07, AC-T02-08 | `static-content-page.integration.test.tsx`, `render-static-content.test.ts` (22/22) | ✅ |
| AC-T02-09 à AC-T02-11 | `tests/e2e/page-contenu.ui.spec.mjs` exécuté (3/3) et comparaisons `conformite-V2/ecarts/` | ✅ |
| AC-T02-12 à AC-T02-14 | idem | ⚠️ pour l'écran entier : voir I-006, déjà compté en section 3 |
| AC-T02-15 | `not-found.integration.test.tsx` | ✅ |

- **Plan T02** : « les autres erreurs remontent à l'`ErrorFallback` existant » est désormais tenu et testé (I-005).
- **Fichiers hors liste** : `src/components/common/route-error-fallback.tsx` et `tests/utils/query-client-utils.ts` ont été créés pour corriger I-005 et I-002. Ils mettent en œuvre ce que le plan déclarait, ou ce que le guide demande. Aucune déduction.
- **Schémas et fixtures** : inchangés depuis V1, conformes.

## 5. Synthèse des issues

### 🟡 Medium

| ID | Titre | Localisation | Source |
|---|---|---|---|
| I-006 | Mise en page commune sans titre du site, menu ni colonne de droite | `src/components/layout/app-layout.tsx:6-14` | `ui:page-contenu-defaut` |

### 🔵 Low

| ID | Titre | Localisation | Source |
|---|---|---|---|
| I-004 | Tests e2e hors convention de nommage | `tests/e2e/page-contenu.ui.spec.mjs:1` | `FRONT-TST-03` |
| I-007 | Nettoyage `strip_tags` du slug ni reproduit ni déclaré | `src/api/static-contents.ts:17` | `analyses/01_static_content.md:133` (R4) |
| I-008 | Nom de test de plus de 100 caractères | `tests/integration/static-content-page.integration.test.tsx:177` | `FRONT-STD-04` |

## 6. Recommandations

**Actions immédiates (Critical, High)** : aucune.

**Medium**
1. I-006 : faire arbitrer par l'utilisateur la prise en charge du layout commun (`07_layout` : titre du site, menu, colonne Login / Counters) dans une feature dédiée. Le code de cette feature n'est pas en cause.

**Low**
2. I-008 : ramener le nom du test de la ligne 177 sous 100 caractères. Raccourcir au passage les autres lignes trop longues des tests de la feature.
3. I-004 : consigner dans le guide front l'exception des fichiers e2e générés par l'outillage recode, ou faire évoluer l'outillage pour qu'il produise un `.spec.ts`.
4. I-007 : déclarer l'abandon de R4 dans le Delta de `artifacts/migrations/01_static_content.md`.

## 7. Changements depuis V1

| ID | Sévérité | Commit | Statut |
|---|---|---|---|
| I-005 | 🟡 Medium | `4e60f79`, `e497dd9` (front) | Corrigée — `ErrorBoundary` de la route racine qui rend l'`ErrorFallback` ; test d'intégration avec l'API en 500 |
| I-001 | 🔵 Low | `4b7adf8` (front) | Corrigée — le retry de la page suit la politique du client de l'application, sans recopier `retry: 1` |
| I-002 | 🔵 Low | `0c9397b` (front) | Corrigée — tests d'intégration sur le client sans retry, cache vidé après chaque test (`setupAppQueryClientWithoutRetry`) |
| I-003 | 🔵 Low | `98c684c` (front) | Corrigée — types de retour explicites de `staticContentPageQueryOptions` et du `loader` |

- **Issues corrigées (4)** :
  - I-001 (FRONT-STA-08, `4b7adf8`) ;
  - I-002 (FRONT-TST-11, `0c9397b`) ;
  - I-003 (FRONT-STD-12, `98c684c`) ;
  - I-005 (`ErrorBoundary` de la route racine et test 500, `4e60f79` et `e497dd9`).
- **Issue partiellement corrigée (1)** : I-004. Les commentaires sont en anglais (`dce25b1`, `0f7c930`, `b2ee5b5`), mais le nommage imposé par l'outillage demeure. L'issue est conservée en Low.
- **Issues inchangées (2)** : I-006 (Medium) et I-007 (Low), laissées en l'état car elles ne sont pas imputables au code de la feature.
- **Nouvelle issue (1)** : I-008 (Low), un nom de test de 107 caractères ajouté par la correction d'I-001.
- **Scores** :

| Dimension | V1 | V2 |
|---|---|---|
| Conformité au guide | 92 | 96 |
| Cohérence avec la cible | 95 | 100 |
| Fidélité à la source | 93 | 93 |
| Alignement avec le plan | 100 | 100 |
| **Global** | **95** | **97 (+2)** |

- **Outils** : front tests 19/19 → 22/22, e2e non exécuté → 3/3, couverture front 19,1 % → 20,6 %.
