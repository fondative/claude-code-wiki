---
scope: 01_static_content
feature: 01_content_lookup
version: 1
score: 98
decision: approved
mode: migration
scores: { guide: 96, codebase: 100, fidelity: 95, plan: 100 }
issues: { critical: 0, high: 0, medium: 1, low: 2 }
commit_back: c0dadb2
---

# Lecture d'un contenu par slug — Rapport de conformité

**Feature** : `01_static_content` / `01_content_lookup` · **Version** : V1 · **Date** : 2026-11-25 · **Mode** : migration · **Cibles** : back

## Stratégie d'analyse

Stratégie d'analyse pour 01_static_content / 01_content_lookup :
- Version à générer : V1
- Rapport précédent : aucun — score N/A
- Approche : analyse complète
- Mode : migration ; cibles : back
- Avancement : complet (.done.md)

## Résumé exécutif

> 🟢 **98/100** — Excellent · **Approuvé**

| Dimension | Score | Poids |
|---|---|---|
| Conformité au guide | 🟢 96/100 | 30 |
| Cohérence avec la cible | 🟢 100/100 | 25 |
| Fidélité à la source | 🟢 95/100 | 25 |
| Alignement avec le plan | 🟢 100/100 | 20 |

| 🔴 Critical | 🟠 High | 🟡 Medium | 🔵 Low | Total |
|:-:|:-:|:-:|:-:|:-:|
| 0 | 0 | 1 | 2 | 3 |

```mermaid
pie title Score par dimension
    "Guide" : 96
    "Cohérence" : 100
    "Fidélité" : 95
    "Plan" : 100
```

La feature livre l'entité `StaticContent`, son repository, `StaticContentService` (lecture par slug, `NotFoundException` si absent), `EmailTemplateRenderer` (rendu par clé système, substitution en un passage, sans évaluation) et la migration qui reprend les 8 contenus legacy. Les 20 AC du plan sont couverts par des tests qui passent. Les textes repris sont identiques au legacy : pour les contenus 1 à 3 et 5 à 8, l'empreinte MD5 du texte de la migration est la même que celle de la base legacy ; le modèle n° 4 est réécrit comme E05 le décide. Il reste deux écarts mineurs au guide et un changement de comportement non déclaré : la recherche par slug ne tolère plus les différences de casse ni les espaces finaux. L'analyse ne l'a pas relevé.

Limites de l'analyse :
- **HEAD de la cible déplacé pendant l'analyse** : au début, HEAD valait `c0dadb2` (commit de la feature). L'arbre de travail contenait déjà, non commités, les fichiers de `02_public_page` (`src/Controller/PageController.php`, `src/DataFixtures/StaticContentFixtures.php`, `tests/Functional/PageControllerTest.php`, ajout de `#[Groups]` et de `setCreatedAt()` dans `src/Entity/StaticContent.php`). Ils ont été commités en `900e3de` pendant l'analyse. Le code évalué est celui de `c0dadb2` (`87dedc9..c0dadb2`), et `commit_back` vaut `c0dadb2` pour que le différentiel d'une V2 parte du code réellement analysé. Les outils, eux, ont tourné sur l'arbre de travail : contenu identique à `900e3de`.
- **Isolation des tests d'intégration** : les tests des AC-T01-01 à AC-T01-06 lisent les données insérées par la migration. Depuis `900e3de`, le test fonctionnel de `02_public_page` purge la base de test puis y recharge `StaticContentFixtures` (le contenu y est le même, mais les dates sont figées au 2026-01-01). La base de test interrogée contenait ces données de fixture, pas celles de la migration. Lors de l'exécution, ces six tests ont donc pu valider les fixtures plutôt que la migration. Pour la vérifier quand même, les textes de la constante `LEGACY_CONTENTS` de la migration ont été comparés (MD5 et longueur) à la base legacy : 7 identiques, et le n° 4 réécrit comme décidé. Ce point ne vient pas de cette feature. Il est à suivre dans `02_public_page`.
- **Lint** : les 149 violations relevées (34 erreurs, 115 avertissements, 10 fichiers) se trouvent toutes dans des fichiers que la feature n'a pas touchés. Ce sont exactement celles de la baseline. Aucune déduction. Le dossier `migrations/` est hors du périmètre de `phpcs.xml.dist`. La commande de lint, lancée en plus sur la migration de la feature, n'y relève aucune violation.
- **Typecheck** : non mesuré, la cible ne fournit aucune commande.
- **Couverture** : mesurée sur l'arbre de travail, `02_public_page` compris. Le guide ne fixe aucun seuil : la valeur est informative.
- **Baseline des tests** : 0/0 (suite vide avant la feature). Aucun test préexistant ne pouvait régresser.

## Résultats des outils

| Cible | Outil | Commande | Résultat | Statut |
|---|---|---|---|---|
| back | tests | `docker compose exec -T app php bin/phpunit` | 31/31 — 97 assertions ; dont 25/25 (63 assertions) pour `tests/Unit` et `tests/Integration`, les tests de la feature ; les 6 autres sont ceux de `02_public_page` | ✅ |
| back | lint | `docker compose exec -T app vendor/bin/phpcs` | 149 violations — 34 erreurs, 115 avertissements, 0 sur les fichiers de la feature (toutes dans les 10 fichiers de la baseline) | ✅ |
| back | couverture | `docker compose exec -T -e XDEBUG_MODE=coverage app php bin/phpunit --coverage-text` | 29,8 % | ✅ |
| back | typecheck | aucune | non exécuté : aucune commande typecheck fournie par la cible | ➖ |

## 1. Conformité au guide

Score 🟢 96/100 — calcul : `100 − (2·2) = 96`.

Guide chargé : `guides/back` (fichiers `*.short.md` de l'en-tête du plan, et versions complètes de `create-entity.md`, `logging.md` et `testing.md` pour les règles à préciser). Les règles applicables de T01 et T02 ont été vérifiées : nommage (BACK-STD-01/02/03), PHPDoc (BACK-STD-10), `readonly class` (BACK-STD-15), entité (BACK-ENT-01/06/08/09/12/14/17/20), repository (BACK-REP-02/08/12), services (BACK-SVC-01/03/05/16/17), exceptions (BACK-EXC-03/11/13/17/19/20), journalisation (BACK-LOG-01/02/04/15/21), tests (BACK-TST-01/02/05/06/07/11/16, BACK-MOC-03/06/09/16/19). Toutes sont respectées, sauf les deux issues ci-dessous.

- **I-001** — Exception vérifiée par try/catch au lieu de `expectException`
  - **Sévérité** : 🔵 Low
  - **Localisation** : `tests/Integration/StaticContent/StaticContentIntegrationTest.php:191`
  - **Source** : `BACK-TST-15`
  - **Attendu** : `$this->expectException(NotFoundException::class)` déclaré avant l'appel, comme dans `tests/Unit/Service/EmailTemplateRendererTest.php:83`, où la même remarque a été corrigée pendant la revue de T02
  - **Constaté** : `testGetContentBySlugNotFound()` enchaîne `try { …; $this->fail(…) } catch (NotFoundException …)` (lignes 191-202), sans `expectException`
  - **Impact** : style de test hétérogène dans la feature ; aucun effet sur le comportement vérifié
  - **Recommandation** : déclarer `expectException(NotFoundException::class)`, garder les assertions sur `getErrorCode()` et `getDetails()` dans le `catch`, puis relancer l'exception

- **I-002** — Lecture par slug sans journalisation DEBUG de début et de fin
  - **Sévérité** : 🔵 Low
  - **Localisation** : `src/Service/StaticContentService.php:28`
  - **Source** : `BACK-LOG-06`
  - **Attendu** : un log DEBUG au début de la recherche et un autre quand le contenu est trouvé, en plus du NOTICE si le contenu est introuvable
  - **Constaté** : seul le NOTICE `Static content not found` est émis (ligne 33) ; la recherche aboutie n'est pas tracée
  - **Impact** : traçabilité de lecture incomplète en développement (sans effet en production, où DEBUG est filtré)
  - **Recommandation** : ajouter `debug('Static content search initiated', ['slug' => …])` avant la lecture et `debug('Static content found', ['slug' => …, 'static_content_id' => …])` avant le retour

## 2. Cohérence avec la cible

Score 🟢 100/100 — calcul : `100 − 0 = 100`.

| Contrôle | Statut | Référence dans la cible |
|---|---|---|
| Repository basé sur `AbstractSearchableRepository` | ✅ | `src/Repository/AbstractSearchableRepository.php:14` |
| Exceptions du squelette appelées avec un code et des détails, messages tirés de `ErrorMessages` | ✅ | `src/Exception/InternalException.php:10`, `src/Exception/ErrorMessages.php` |
| Codes ajoutés dans les blocs existants de `ErrorMessages` (« Not found errors », « Internal errors ») | ✅ | `src/Exception/ErrorMessages.php:17-19`, `:35-39` |
| Ordre des `use` (App puis vendor, alphabétique) conforme à l'usage de la cible | ✅ | `src/Service/JwtService.php:5-12` |
| Configuration de test dans `config/services.yaml` (`when@test`) sans toucher aux définitions existantes | ✅ | `config/services.yaml:25-28` |
| Lint : 0 violation sur les fichiers de la feature | ✅ | — |

Aucune issue.

## 3. Fidélité à la source

Score 🟢 95/100 — calcul : `100 − 5·1 = 95`.

| Élément | Statut | Constat |
|---|---|---|
| E01 `Corriger : D-B` (unicité du slug, en base) | ✅ | Contrainte `static_content_slug_unique` (`src/Entity/StaticContent.php:19`, migration ligne 238) ; doublon refusé (AC-T01-07). Le 409 et le message relèvent de 06/07 |
| E02 `Corriger` (substitution simple, sans évaluation) | ✅ | `preg_replace_callback` en un passage, nom le plus long (`src/Service/EmailTemplateRenderer.php:27`, `:54-60`) ; aucune valeur n'est re-substituée ni évaluée |
| E03 `Corriger` (modèle introuvable signalé) | ✅ | Log `error` à message statique, puis `InternalException('email_template_not_found')` (`src/Service/EmailTemplateRenderer.php:48-52`) |
| E04 `Corriger : D-A` (clé système) | ✅ | Colonne `system_key` unique et nullable, renseignée pour les six modèles ; lecture par `findOneBySystemKey()` |
| E05 `Corriger` (`Dear $username!`) | ✅ | Migration ligne 103 ; reste du texte identique (vérifié par AC-T01-05) |
| Delta « contenu des six modèles repris à l'identique » | ✅ | Pour les modèles 1, 2, 3, 5 et 6 et les pages 7 et 8, l'empreinte MD5 du texte de la migration est identique à celle de la base legacy |
| TR-02 (Doctrine, reprise des données, ordre legacy) | ✅ | `created_at` espacés d'une seconde dans l'ordre 1 à 8 |
| TR-08 (UUID) | ✅ | `Uuid::v4()` au constructeur, `gen_random_uuid()` dans la migration |
| 02#E02 `Reproduire` (lecture publique des modèles) | ✅ | `getContentBySlug()` ne filtre pas les modèles (AC-T01-10) |
| 02#E01 `Corriger : D-C` (côté service) | ✅ | `NotFoundException('static_content_not_found', ['slug' => …])` |
| Validations / contrôle d'accès de l'analyse | ➖ | Ils portent sur les écrans 02 à 07 ; cette feature n'expose ni saisie ni action protégée |

- **I-003** — La recherche par slug ne tolère plus les différences de casse ni les espaces finaux
  - **Sévérité** : 🟡 Medium
  - **Localisation** : `src/Repository/StaticContentRepository.php:45`
  - **Source** : `analyses/01_static_content.md:76` (flux « Lecture d'un contenu par slug », `WHERE slug='<slug>'`), sur la colonne `slug varchar(50) CHARACTER SET ascii` (`db-install.sql:178`, collation par défaut `ascii_general_ci`)
  - **Attendu** : le delta porte la recherche par slug « telle quelle ». En legacy, la comparaison MySQL ignore la casse et les espaces finaux : constaté sur le legacy en marche, `static-content.php?slug=TERMS-OF-USE` et `?slug=terms-of-use%20` affichent tous deux « Term of Use »
  - **Constaté** : `findOneBy(['slug' => $slug])` sur PostgreSQL compare à l'octet près : `getContentBySlug('TERMS-OF-USE')` lève `static_content_not_found`. Ce changement n'apparaît ni dans les écarts, ni dans les transpositions. L'analyse affirme même le contraire (`migrations/01_static_content.md:231` : « deux slugs qui ne diffèrent que par la casse désignent des URL distinctes »)
  - **Impact** : un slug saisi avec une autre casse, ou suivi d'un espace, donnait la page en legacy et donne maintenant un 404. L'impact pratique est limité : les liens de pied de page sont générés à partir du slug exact, les modules d'e-mails passent par la clé système, et D-B impose désormais les minuscules
  - **Recommandation** : faire arbitrer le point. Soit le déclarer comme écart ou comme conséquence de TR-08 dans le document de migration, soit reproduire le comportement legacy en normalisant le slug reçu (`trim` + minuscules) avant `findOneBySlug()`

Limite : l'analyse comporte bien les blocs « Règles de validation » et « Contrôle d'accès » (nouveau format). Pas d'interface dans cette feature (`CAPTURES` : aucune).

## 4. Alignement avec le plan

Score 🟢 100/100 — calcul : `100 − 0 = 100`.

| AC | Test | Statut |
|---|---|---|
| AC-T01-01 | `StaticContentIntegrationTest::testMigrationWithLegacyDataCreatesEightContentsWithUuid` | ✅ |
| AC-T01-02 | `…::testMigrationWithEmailTemplatesSetsSystemKeyAndLegacyTitle` | ✅ |
| AC-T01-03 | `…::testMigrationWithLegacyPagesLeavesSystemKeyNull` | ✅ |
| AC-T01-04 | `…::testMigrationWithAbuseReportKeepsRealLineBreaksAndLiteralVariables` | ✅ |
| AC-T01-05 | `…::testMigrationWithLostPasswordTemplateRewritesPhpExpression` | ✅ |
| AC-T01-06 | `…::testMigrationWithLegacyDataKeepsLegacyOrderInCreationDates` | ✅ |
| AC-T01-07 | `…::testPersistContentWithExistingSlugFails` | ✅ |
| AC-T01-08 | `…::testPersistContentWithExistingSystemKeyFails` | ✅ |
| AC-T01-09 | `…::testGetContentBySlugWithExistingPage` | ✅ |
| AC-T01-10 | `…::testGetContentBySlugWithEmailTemplateSlug` | ✅ |
| AC-T01-11 | `…::testGetContentBySlugNotFound` | ✅ |
| AC-T02-01 | `EmailTemplateRendererIntegrationTest::testRenderWithAbuseReportTemplate` | ✅ |
| AC-T02-02 | `EmailTemplateRendererTest::testRenderWithVariablesSharingAPrefix` | ✅ |
| AC-T02-03 | `EmailTemplateRendererTest::testRenderWithValueHoldingVariablesAndExpressions` | ✅ |
| AC-T02-04 | `EmailTemplateRendererTest::testRenderWithPhpExpressionsInTemplate` | ✅ |
| AC-T02-05 | `EmailTemplateRendererIntegrationTest::testRenderWithLostPasswordTemplate` | ✅ |
| AC-T02-06 | `EmailTemplateRendererTest::testRenderWithVariableMissingFromValues` | ✅ |
| AC-T02-07 | `EmailTemplateRendererTest::testRenderWithUnknownSystemKey` | ✅ |
| AC-T02-08 | `EmailTemplateRendererIntegrationTest::testRenderWithRenamedTemplateSlug` | ✅ |
| AC-T02-09 | `EmailTemplateRendererIntegrationTest::testRenderWithEachSystemKeyConstant` (6 jeux) | ✅ |

- **Fichiers** : tous les fichiers déclarés par T01 et T02 sont créés ou modifiés à l'emplacement prévu (`ErrorMessages.php` aux blocs indiqués). Deux modifications sortent de la liste : `config/services.yaml` (bloc `when@test`, BACK-TST-16) et `tests/Functional/.gitkeep`. Les deux sont nécessaires pour que les tests déclarés et la commande confirmée s'exécutent, et elles sont justifiées dans le `.done.md`. Elles n'élargissent pas le périmètre fonctionnel : aucune déduction.
- **Schémas** : le contrat `render(string, array): string`, l'erreur `InternalException` de code `email_template_not_found` et `getDetails() = ['system_key' => …]` sont conformes au plan.
- **Fixtures** : la base de test est migrée, sans `doctrine:fixtures:load` côté feature, et les insertions des AC-T01-07/08 se font en transaction imbriquée. Conforme au plan (voir la limite d'isolation, qui vient de `02_public_page`).

Aucune issue.

## 5. Synthèse des issues

### 🟡 Medium

| ID | Titre | Localisation | Source |
|---|---|---|---|
| I-003 | La recherche par slug ne tolère plus les différences de casse ni les espaces finaux | `src/Repository/StaticContentRepository.php:45` | `analyses/01_static_content.md:76` |

### 🔵 Low

| ID | Titre | Localisation | Source |
|---|---|---|---|
| I-001 | Exception vérifiée par try/catch au lieu de `expectException` | `tests/Integration/StaticContent/StaticContentIntegrationTest.php:191` | `BACK-TST-15` |
| I-002 | Lecture par slug sans journalisation DEBUG de début et de fin | `src/Service/StaticContentService.php:28` | `BACK-LOG-06` |

## 6. Recommandations

**Actions immédiates (Critical, High)** : aucune.

**Medium**
- I-003 : faire arbitrer la sensibilité à la casse et aux espaces finaux du slug. Soit la déclarer dans `migrations/01_static_content.md` (écart ou conséquence de TR-08, en corrigeant la phrase de 06#E05), soit normaliser le slug (`trim` + minuscules) avant la recherche.

**Low**
- I-001 : utiliser `expectException(NotFoundException::class)` dans `testGetContentBySlugNotFound()`.
- I-002 : ajouter les logs DEBUG de début et de fin de recherche dans `getContentBySlug()`.

**Hors feature (à suivre dans `02_public_page`)** : rendre les tests d'intégration de `01_content_lookup` indépendants du rechargement des fixtures par les tests fonctionnels, par exemple en séparant les bases ou en rejouant la migration. Sinon les AC-T01-01 à 06 risquent de valider les fixtures au lieu de la migration.
