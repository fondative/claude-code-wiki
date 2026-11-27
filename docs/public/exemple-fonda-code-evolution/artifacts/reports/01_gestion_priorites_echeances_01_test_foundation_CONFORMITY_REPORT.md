---
scope: 01_gestion_priorites_echeances
feature: 01_test_foundation
version: 1
score: 95
decision: approved
mode: spec
scores: { guide: 90, codebase: 96, fidelity: 100, plan: 95 }
issues: { critical: 0, high: 1, medium: 1, low: 2 }
commit_todo_list: e75b3d0
---

# Socle de tests et non-régression — Rapport de conformité

**Feature** : `01_gestion_priorites_echeances` / `01_test_foundation` · **Version** : V1 · **Date** : 2026-11-26 · **Mode** : spec · **Cibles** : todo_list

## Stratégie d'analyse

Stratégie d'analyse pour 01_gestion_priorites_echeances / 01_test_foundation :
- Version à générer : V1
- Rapport précédent : aucun — score N/A
- Approche : analyse complète
- Mode : spec ; cibles : todo_list
- Avancement : complet (.done.md)
- Baseline : relevée (.done.md)

Périmètre analysé : `git -C work/TODO-List diff ea8b6fc..e75b3d0` (Base SHA → Commit feature du `.done.md`), 16 fichiers : `.gitignore`, `bin/phpunit`, `composer.json`, `composer.lock`, `phpunit.dist.xml`, `symfony.lock`, `tests/bootstrap.php`, `tests/Functional/{TaskWebTestCase,TaskListTest,TaskCreateTest,TaskShowTest,TaskEditTest,TaskDeleteTest}.php`, `tests/Tooling/TestEnvironmentTest.php`, `tests/Fixtures/Phpunit/{AlwaysPassesCase,AlwaysFailsCase}.php`. HEAD de la cible = `e75b3d0` (aucun commit après la feature). Source : spec `01_gestion_priorites_echeances.md §01_test_foundation`. Guide : `guides/todo-list` (index filtré : `TODOLIST-STD`, `TODOLIST-ARC`, `TODOLIST-DB`, `TODOLIST-GEN`).

## Résumé exécutif

> 🟢 **95/100** — Excellent · **Approuvé**

| Dimension | Score | Poids |
|---|---|---|
| Conformité au guide | 🟢 90/100 | 30 |
| Cohérence avec la cible | 🟢 96/100 | 25 |
| Fidélité à la source | 🟢 100/100 | 25 |
| Alignement avec le plan | 🟢 95/100 | 20 |

| 🔴 Critical | 🟠 High | 🟡 Medium | 🔵 Low | Total |
|:-:|:-:|:-:|:-:|:-:|
| 0 | 1 | 1 | 2 | 4 |

```mermaid
pie title Score par dimension
    "Guide" : 90
    "Cohérence" : 96
    "Fidélité" : 100
    "Plan" : 95
```

Le socle est solide : 23 tests verts, chaque comportement « À préserver » de la spec et chaque AC des trois tâches est couvert par un test qui passe, la base de test SQLite est dédiée et recréée avant chaque test, le code de l'application n'est pas touché. Le seul point notable est la montée de version de PHP imposée en développement par PHPUnit 12 (I-001), alors que le projet déclare PHP 8.2.

Limites de l'analyse :
- **Typecheck** et **couverture** : non exécutés, la cible ne déclare aucune commande pour ces outils.
- **Baseline tests** `0/0` : aucun test n'existait avant la feature. Les 23 tests sont tous nouveaux ; la règle des suites en échec s'applique sans cas de régression possible.
- **Guide sans règles de test** : le guide `TODOLIST` ne porte aucune règle sur les tests (le plan le signale, à combler par `/fonda-code:generate-guide`). La dimension 1 évalue les tests contre les règles générales (`TODOLIST-STD`, `TODOLIST-ARC`, `TODOLIST-DB`, `TODOLIST-GEN`).
- **`.env.test` non suivi** : le fichier créé par la recette PHPUnit est présent dans la copie de travail, ni versionné ni ignoré (relevé par le `.done.md`, fichiers `.env*` hors périmètre des skills). Il n'est pas nécessaire aux tests (`phpunit.dist.xml` force `KERNEL_CLASS` et `APP_SECRET`), sans déduction ; c'est à l'utilisateur de décider de le versionner ou de l'ignorer.
- **Sortie de la suite** : les trois tests 404 écrivent sur la sortie d'erreur une ligne `[error] Uncaught PHP Exception … NotFoundHttpException` (journal par défaut de Symfony, sans Monolog). C'est sans effet sur le résultat (code 0) et sans déduction.
- Pas d'interface (`CAPTURES` : aucune).

## Résultats des outils

| Cible | Outil | Commande | Résultat | Statut |
|---|---|---|---|---|
| todo_list | tests | `docker run --rm --user 1000:1000 -v …/work/TODO-List:/app -w /app php:8.3-cli php bin/phpunit` | 23/23 — 93 assertions, code de sortie 0 (PHPUnit 12.3.7, PHP 8.3.35) | ✅ |
| todo_list | lint | `docker run --rm --user 1000:1000 -v …/work/TODO-List:/src:ro php:8.3-cli sh -c '… php bin/console lint:twig templates && php bin/console lint:yaml config && php bin/console lint:container'` | 0 violation (7 fichiers Twig, 11 fichiers YAML, conteneur valide) | ✅ |
| todo_list | typecheck | aucune commande déclarée | non exécuté : aucune commande de typecheck déclarée par la cible | ➖ |
| todo_list | couverture | aucune commande déclarée | non exécuté : aucune commande de couverture déclarée par la cible | ➖ |

## 1. Conformité au guide

Score 🟢 90/100 — calcul : `100 − (10·1) = 90`.

| Règle | Statut | Constat |
|---|---|---|
| `TODOLIST-STD-01` | ✅ | Une classe par fichier, `App\Tests\…` en PSR-4 (`composer.json` `autoload-dev` : `App\Tests\` → `tests/`) |
| `TODOLIST-STD-03` | ✅ | Méthodes, propriétés (`KernelBrowser $client`, `EntityManagerInterface $entityManager`) et closures typées |
| `TODOLIST-STD-04` | ✅ | Un `use` par classe, ordre alphabétique respecté dans tous les fichiers PHP de la feature |
| `TODOLIST-STD-05` | ✅ | Classes et méthodes de test en anglais |
| `TODOLIST-ARC-02` | ➖ | Ne s'applique qu'à `src/` ; les tests obtiennent les services par le conteneur de test |
| `TODOLIST-DB-01` | ✅ | Base de test configurée par la seule `DATABASE_URL` (`phpunit.dist.xml:21`), `doctrine.yaml` inchangé, SQLite |
| `TODOLIST-GEN-01` | ❌ | `composer install` échoue désormais sous PHP 8.2, version déclarée par le projet (I-001) |

- **I-001** — PHPUnit 12 exige PHP 8.3 alors que le projet déclare PHP 8.2
  - **Sévérité** : 🟠 High
  - **Localisation** : `composer.json:77`
  - **Source** : `TODOLIST-GEN-01` (installation par `composer install`) ; spec `§01_test_foundation` (« sans effet sur les environnements `dev` et `prod` »)
  - **Attendu** : `composer install` fonctionne sur toute version de PHP que le projet déclare supportée (`"php": ">=8.2"`, `composer.json:7` ; « PHP 8.2 ou plus », `README.md:8`)
  - **Constaté** : `phpunit/phpunit` `^12.3` est ajouté en développement ; `composer.lock` fige `phpunit/phpunit` 12.3.7 et les paquets `sebastian/*` et `phpunit/php-*` associés, qui exigent tous `php >=8.3`. Sous PHP 8.2, l'installation de développement est refusée par Composer. La suite n'a été exécutée qu'en PHP 8.3 (conteneur `php:8.3-cli`).
  - **Impact** : un développeur sur un poste conforme aux prérequis documentés ne peut plus installer le projet en développement ; l'environnement `dev` est affecté, contrairement au périmètre de la spec
  - **Recommandation** : soit contraindre PHPUnit à une version compatible PHP 8.2 (`phpunit/phpunit` `^11.5`) et régénérer le lock, soit relever explicitement le prérequis (`"php": ">=8.3"` dans `composer.json`, `README.md:8`, guide `getting-started`) en le déclarant comme décision

## 2. Cohérence avec la cible

Score 🟢 96/100 — calcul : `100 − (2·2) = 96`.

Les tests suivent la forme de la cible : classes `final` comme `src/Controller/TaskController.php:15`, pas de `declare(strict_types=1)` (absent de `src/`), noms de classes pleinement qualifiés pour les classes natives (`\DateTime`, comme `\DateTimeInterface` dans `src/Entity/Task.php:24`), configuration issue des recettes Flex (`bin/phpunit`, `tests/bootstrap.php`, `.gitignore`, `symfony.lock`). Lint : 0 violation.

- **I-002** — Schéma de la base de test construit depuis le mapping et non par les migrations
  - **Sévérité** : 🔵 Low
  - **Localisation** : `tests/Functional/TaskWebTestCase.php:30-33`
  - **Source** : `migrations/Version20250218203342.php:23` (le schéma de la cible est porté par les migrations, `TODOLIST-DB-03`)
  - **Attendu** : la base de test a le schéma que produisent les migrations, source du schéma dans la cible
  - **Constaté** : `SchemaTool::dropSchema()` puis `createSchema()` sur les métadonnées Doctrine ; les migrations ne sont jamais jouées par la suite. Le schéma est aujourd'hui identique (table `task`), mais rien ne le garantit
  - **Impact** : les features suivantes (`02_task_priority`, `03_task_status`, `04_optional_due_date`) changent le schéma ; une migration oubliée ou fausse laisserait la suite verte
  - **Recommandation** : jouer les migrations sur la base de test (une fois par suite, puis vider les tables avant chaque test), ou ajouter un test qui compare mapping et migrations (`doctrine:schema:validate` sur la base migrée)

- **I-003** — Aides de relecture et d'envoi dupliquées entre les classes de test
  - **Sévérité** : 🔵 Low
  - **Localisation** : `tests/Functional/TaskDeleteTest.php:76`
  - **Source** : `tests/Functional/TaskWebTestCase.php:36` (aide partagée `createTask()` posée dans la classe de base)
  - **Attendu** : les aides communes aux tests vivent dans `TaskWebTestCase`, comme `createTask()`
  - **Constaté** : la relecture d'une tâche est écrite trois fois (`TaskDeleteTest::find()` ligne 76, `TaskEditTest::reload()` ligne 66, `TaskCreateTest::onlyTask()` ligne 74), et le corps de l'envoi du formulaire (`task[…]` + `_token=csrf-token`) quatre fois (`TaskCreateTest.php:66`, `TaskEditTest.php:58`, `TaskDeleteTest.php:48` et `:62`). Le `.done.md` note la duplication comme laissée volontairement
  - **Impact** : les features suivantes ajoutent des champs au formulaire (priorité, statut) : chaque copie de l'envoi sera à modifier
  - **Recommandation** : remonter une aide `findTask(int $id): ?Task` et une aide d'envoi du formulaire de tâche dans `TaskWebTestCase`

## 3. Fidélité à la source

Score 🟢 100/100 — calcul : `100 − 0 = 100`.

| Élément de la spec (`§01_test_foundation`) | Statut | Test |
|---|---|---|
| PHPUnit et pack de test installés, une commande unique | ✅ | `bin/phpunit` ; exécution réelle 23/23 |
| Base SQLite de test dédiée, remise dans un état connu avant chaque test | ✅ | `phpunit.dist.xml:21`, `TaskWebTestCase::setUp()`, `TestEnvironmentTest::testTestsUseTheDedicatedSqliteDatabase` |
| Un test qui échoue fait échouer la commande | ✅ | `TestEnvironmentTest::testRunnerExitsWithNonZeroWhenATestFails` |
| « no records found » sans tâche (RA-01_task_list-02) | ✅ | `TaskListTest::testEmptyListShowsNoRecordsFound` |
| Identifiant, titre, description, échéance dans la liste (RA-01_task_list-01) | ✅ | `TaskListTest::testListShowsEveryTaskWithItsFields` |
| Liens « show » et « edit », aucun bouton de suppression (RA-01_task_list-03) | ✅ | `TaskListTest::testEachRowLinksToShowAndEditWithoutDeleteButton` |
| Balise HTML affichée comme du texte (RA-01_task_list-05) | ✅ | `TaskListTest::testHtmlInTitleIsEscaped` |
| Création valide, 303 vers la liste (RA-02_task_create-01) | ✅ | `TaskCreateTest::testValidCreationRedirectsToTheListAndStoresTheTask` |
| Espaces retirés (RA-02_task_create-04) | ✅ | `TaskCreateTest::testSurroundingSpacesAreRemovedFromTitleAndDescription` |
| Date passée acceptée (RA-02_task_create-06) | ✅ | `TaskCreateTest::testPastDueDateIsAccepted` |
| Autre origine refusée avec le message exact (RA-02_task_create-07) | ✅ | `TaskCreateTest::testSubmissionFromAnotherOriginIsRefused` |
| Date illisible refusée avec le message exact (RA-02_task_create-08) | ✅ | `TaskCreateTest::testUnreadableDueDateIsRefused` |
| Fiche : champs et format `AAAA-MM-JJ HH:MM:SS` (RA-03_task_show-01) | ✅ | `TaskShowTest::testExistingTaskShowsItsFields` |
| 404 en consultation, modification, suppression (R9) | ✅ | `TaskShowTest`, `TaskEditTest`, `TaskDeleteTest` : `testUnknownTaskIsNotFound` |
| Formulaire prérempli et bouton « Update » (RA-04_task_edit-01) | ✅ | `TaskEditTest::testEditFormIsPrefilledWithTheTaskValues` |
| Modification valide, 303 (RA-04_task_edit-02) | ✅ | `TaskEditTest::testValidEditRedirectsToTheListAndStoresTheValues` |
| Modification d'une autre origine sans effet (RA-04_task_edit-03) | ✅ | `TaskEditTest::testEditFromAnotherOriginChangesNothing` |
| Suppression confirmée (RA-05_task_delete-01) | ✅ | `TaskDeleteTest::testConfirmedDeletionRemovesTheTask` |
| Jeton invalide, rien supprimé (R10) | ✅ | `TaskDeleteTest::testDeletionWithAnInvalidTokenKeepsTheTask` |
| Accès ouvert à tout visiteur (main.md — Droits d'accès par module) | ✅ | `TaskListTest::testAnonymousVisitorGetsTheListWithoutRedirect`, `TaskDeleteTest::testAnonymousVisitorCreatesShowsEditsAndDeletesATask` |
| Comportements à changer non figés (D1, D2, D3, R1, R2, R4) | ✅ | Aucun test n'envoie de champ vide, ne fige une échéance obligatoire ni l'absence de filtres ; tous les envois portent une échéance |
| Code de l'application inchangé | ✅ | Aucun fichier de `src/`, `templates/`, `config/` dans le diff |

Aucune issue. La montée de version de PHP en développement est traitée en dimension 1 (I-001).

## 4. Alignement avec le plan

Score 🟢 95/100 — calcul : `100 − (5·1) = 95`.

| AC | Statut | Test qui passe |
|---|---|---|
| `AC-T01-01` | ✅ | `TestEnvironmentTest::testRunnerExitsWithZeroWhenAllTestsPass`, `testRunnerExitsWithNonZeroWhenATestFails` ; exécution réelle code 0 |
| `AC-T01-02` | ✅ | `TestEnvironmentTest::testTestsUseTheDedicatedSqliteDatabase` (pilote `pdo_sqlite`, chemin `…/var/test.db`) ; après exécution, `var/` ne contient pas de `data.db` |
| `AC-T01-03` | ✅ | `TaskListTest::testEmptyListShowsNoRecordsFound` |
| `AC-T01-04` | ✅ | `TaskListTest::testListShowsEveryTaskWithItsFields` |
| `AC-T01-05` | ✅ | `TaskListTest::testEachRowLinksToShowAndEditWithoutDeleteButton` |
| `AC-T01-06` | ✅ | `TaskListTest::testHtmlInTitleIsEscaped` |
| `AC-T01-07` | ✅ | `TaskListTest::testAnonymousVisitorGetsTheListWithoutRedirect` |
| `AC-T02-01` | ✅ | `TaskCreateTest::testValidCreationRedirectsToTheListAndStoresTheTask` |
| `AC-T02-02` | ✅ | `TaskCreateTest::testSurroundingSpacesAreRemovedFromTitleAndDescription` |
| `AC-T02-03` | ✅ | `TaskCreateTest::testPastDueDateIsAccepted` |
| `AC-T02-04` | ✅ | `TaskCreateTest::testSubmissionFromAnotherOriginIsRefused` |
| `AC-T02-05` | ✅ | `TaskCreateTest::testUnreadableDueDateIsRefused` |
| `AC-T02-06` | ✅ | `TaskShowTest::testExistingTaskShowsItsFields` |
| `AC-T02-07` | ✅ | `TaskShowTest::testUnknownTaskIsNotFound` |
| `AC-T03-01` | ✅ | `TaskEditTest::testEditFormIsPrefilledWithTheTaskValues` |
| `AC-T03-02` | ✅ | `TaskEditTest::testValidEditRedirectsToTheListAndStoresTheValues` |
| `AC-T03-03` | ✅ | `TaskEditTest::testEditFromAnotherOriginChangesNothing` |
| `AC-T03-04` | ✅ | `TaskEditTest::testUnknownTaskIsNotFound` (`GET /task/999999/edit`), `TaskDeleteTest::testUnknownTaskIsNotFound` (`POST /task/999999`) |
| `AC-T03-05` | ✅ | `TaskDeleteTest::testConfirmedDeletionRemovesTheTask` |
| `AC-T03-06` | ✅ | `TaskDeleteTest::testDeletionWithAnInvalidTokenKeepsTheTask` |
| `AC-T03-07` | ✅ | `TaskDeleteTest::testAnonymousVisitorCreatesShowsEditsAndDeletesATask` |

Fixtures : base vide, deux tâches dont une au titre `<b>Balise</b>` avec l'échéance `2026-12-01 10:30:00` (valeur par défaut de `createTask()`), tâche `Avant`, client sans `Origin` ni `Referer`, jeton `delete<id>` lu sur la fiche : toutes présentes. Dépendances : `symfony/test-pack` a été déroulé par Flex en `phpunit/phpunit`, `symfony/browser-kit` et `symfony/css-selector` (`composer.json:77-79`), ce qui est le contenu du pack. `src/Controller/TaskController.php` n'est pas modifié, comme déclaré.

- **I-004** — Fichiers livrés par T01 différents de ceux déclarés
  - **Sévérité** : 🟡 Medium
  - **Localisation** : `tests/Tooling/TestEnvironmentTest.php:12`
  - **Source** : `AC-T01-01` (liste `Fichiers` de T01)
  - **Attendu** : les fichiers créés sont ceux déclarés par T01 : `phpunit.xml.dist`, `bin/phpunit`, `tests/bootstrap.php`, `tests/Functional/TaskWebTestCase.php`, `tests/Functional/TaskListTest.php`
  - **Constaté** : la configuration est `phpunit.dist.xml` et non `phpunit.xml.dist` (nom imposé par la recette PHPUnit 12, relevé dans le `.done.md`) ; trois fichiers non déclarés sont créés : `tests/Tooling/TestEnvironmentTest.php`, `tests/Fixtures/Phpunit/AlwaysPassesCase.php`, `tests/Fixtures/Phpunit/AlwaysFailsCase.php`. Ils sont nécessaires : ce sont eux qui couvrent `AC-T01-01` et `AC-T01-02`, que le plan ne rattachait à aucun fichier de test
  - **Impact** : le plan ne décrit plus la livraison ; les features suivantes qui s'appuient sur la liste des fichiers de T01 ne trouveraient pas `phpunit.xml.dist`
  - **Recommandation** : mettre à jour la liste `Fichiers` de T01 dans le plan (`phpunit.dist.xml`, et les trois fichiers d'outillage avec leur rôle) ; aucun changement de code

## 5. Synthèse des issues

### 🟠 High

| ID | Titre | Localisation | Source |
|---|---|---|---|
| I-001 | PHPUnit 12 exige PHP 8.3 alors que le projet déclare PHP 8.2 | `composer.json:77` | `TODOLIST-GEN-01` |

### 🟡 Medium

| ID | Titre | Localisation | Source |
|---|---|---|---|
| I-004 | Fichiers livrés par T01 différents de ceux déclarés | `tests/Tooling/TestEnvironmentTest.php:12` | `AC-T01-01` |

### 🔵 Low

| ID | Titre | Localisation | Source |
|---|---|---|---|
| I-002 | Schéma de la base de test construit depuis le mapping et non par les migrations | `tests/Functional/TaskWebTestCase.php:30-33` | `migrations/Version20250218203342.php:23` |
| I-003 | Aides de relecture et d'envoi dupliquées entre les classes de test | `tests/Functional/TaskDeleteTest.php:76` | `tests/Functional/TaskWebTestCase.php:36` |

## 6. Recommandations

**Actions immédiates (High)**
1. **I-001** — Rendre l'installation de développement cohérente avec le prérequis PHP : `phpunit/phpunit` `^11.5` (compatible PHP 8.2) puis `composer update phpunit/phpunit --with-all-dependencies`, ou relever le prérequis à PHP 8.3 dans `composer.json:7`, `README.md:8` et le guide `getting-started`, en le déclarant comme décision.

**Medium**
2. **I-004** — Mettre à jour la liste `Fichiers` de T01 dans le plan : `phpunit.dist.xml` à la place de `phpunit.xml.dist`, et les fichiers d'outillage `tests/Tooling/TestEnvironmentTest.php`, `tests/Fixtures/Phpunit/*.php`.

**Low**
3. **I-002** — Construire la base de test par les migrations (ou valider mapping contre migrations dans un test) avant les features qui changent le schéma.
4. **I-003** — Remonter la relecture d'une tâche et l'envoi du formulaire de tâche dans `TaskWebTestCase` avant que `02_task_priority` n'ajoute un champ.

Hors issues : relancer `/fonda-code:generate-guide` pour ajouter au guide les règles de test et la commande `tests` (section `## Commandes`, `tests : aucun` aujourd'hui), comme le prévoit le plan ; décider du sort de `.env.test` (versionner ou ignorer).
