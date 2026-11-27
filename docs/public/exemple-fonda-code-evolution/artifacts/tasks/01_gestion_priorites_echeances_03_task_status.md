# Tasks — Gestion des priorités et des échéances / Statut des tâches

**Mode :** spec
**Source :** /home/ye/public_html/Fondative-projects/Modernisation/Demos/existant/artifacts/specs/01_gestion_priorites_echeances.md
**Source section hash :** sha256:6498d15123f58412ff4a14f23c5a1f0b650dbe575d0f8eaa70d6841b8f37bc82
**Cibles :** todo_list
**Interface :** à concevoir — écran existant — références : /home/ye/public_html/Fondative-projects/Modernisation/Demos/existant/artifacts/ui/01_gestion_priorites_echeances/03_task_status/
**Guide todo_list :** /home/ye/public_html/Fondative-projects/Modernisation/Demos/existant/guides/todo-list — code-standards.short.md (TODOLIST-STD), architecture.short.md (TODOLIST-ARC), create-entity.short.md (TODOLIST-ENT), create-form.short.md (TODOLIST-DTO), database-setup.short.md (TODOLIST-DB), templates.short.md (TODOLIST-TPL), getting-started.short.md (TODOLIST-GEN)

## Todo_list

### T01 — Ajouter le statut aux tâches, de la saisie à l'affichage

**Cible :** todo_list
**Type de test :** unit, integration, visual
**Dépend de :** `01_test_foundation`

**Description :**
Donne à chaque tâche un statut À faire, En cours ou Terminée : énumération, propriété de l'entité avec À faire par défaut, champ de choix dans le formulaire de création et de modification, colonne dans la liste, ligne sur la fiche, et migration qui attribue À faire aux tâches existantes. Tout statut peut être choisi à tout moment. Même forme que la priorité, sans en dépendre.

**Fichiers :**
- `src/Enum/TaskStatus.php` *(create)* — énumération adossée à `string` (`TODO`, `IN_PROGRESS`, `DONE`) et libellé français de chaque cas
- `src/Entity/Task.php:23-24` — modifié : propriété `status` mappée par `enumType`, valeur par défaut À faire, défaut de colonne `TODO` ; accesseurs ajoutés après `:65`
- `src/Form/TaskType.php:14-20` — modifié : champ `status` en `EnumType`, libellé « Statut », libellés de cas en français
- `migrations/Version<horodatage>.php` *(create)* — ajoute la colonne `status` à `task`, `TODO` pour les lignes existantes ; `down()` la retire
- `templates/task/index.html.twig:11-15`, `:21-24` — modifié : colonne « Statut » en toutes lettres
- `templates/task/show.html.twig:10-25` — modifié : ligne « Statut » en toutes lettres
- `tests/Unit/Enum/TaskStatusTest.php` *(create)* — valeurs stockées et libellés
- `tests/Functional/TaskStatusTest.php` *(create)* — saisie, affichage, refus, non-régression, budget
- `tests/Functional/TaskStatusMigrationTest.php` *(create)* — migration sur une base contenant déjà une tâche

**Schémas :**
- `POST /task/new` et `POST /task/{id}/edit` : nouveau champ `task[status]`, obligatoire, valeurs `TODO` | `IN_PROGRESS` | `DONE` ; réponses inchangées (303 vers `/task` si valide, 422 et formulaire réaffiché sinon).
- Table `task` : colonne `status` `VARCHAR(255) NOT NULL DEFAULT 'TODO'`.

**Fixtures :**
- Une tâche enregistrée de statut Terminée, pour la fiche et la modification.
- Pour la migration : base à la version qui précède cette migration, contenant une tâche (titre, description, échéance, priorité), puis migration jusqu'à la dernière version.
- Pour le budget : 1 000 tâches enregistrées (test lent, quelques secondes).

**Acceptance criteria :**
1. `AC-T01-01` — `TaskStatus` a exactement trois cas, de valeurs `TODO`, `IN_PROGRESS`, `DONE`, libellés « À faire », « En cours », « Terminée » (src: §03_task_status)
2. `AC-T01-02` — `GET /task/new` affiche le champ « Statut » avec les options « À faire », « En cours », « Terminée » dans cet ordre, « À faire » sélectionné (src: §03_task_status)
3. `AC-T01-03` — `POST /task/new` sans changer le statut enregistre `TODO`, et la liste affiche « À faire » sur sa ligne (src: §03_task_status)
4. `AC-T01-04` — la liste a une colonne « Statut » et n'affiche jamais la valeur stockée (`TODO`, `IN_PROGRESS`, `DONE`) (src: §03_task_status)
5. `AC-T01-05` — la fiche d'une tâche terminée affiche une ligne « Statut » valant « Terminée » (src: §03_task_status)
6. `AC-T01-06` — `GET /task/{id}/edit` présélectionne le statut de la tâche ; une tâche `DONE` repassée à `TODO` est enregistrée `TODO` (src: §03_task_status)
7. `AC-T01-07` — `POST /task/new` avec `task[status]=ARCHIVED` répond 422, sans erreur serveur, et n'enregistre rien (src: §03_task_status)
8. `AC-T01-08` — après migration d'une base qui contenait une tâche, cette tâche a le statut `TODO` et garde son titre, sa description, son échéance et sa priorité (src: RA-03_task_show-01)
9. `AC-T01-09` — une création valide redirige vers la liste en 303 (src: RA-02_task_create-01)
10. `AC-T01-10` — un `POST /task/new` sans en-tête `Origin` ni `Referer` n'enregistre rien (src: RA-02_task_create-07)
11. `AC-T01-11` — `GET /task/{id}/edit` affiche les valeurs de la tâche préremplies, avec le bouton « Update » (src: RA-04_task_edit-01)
12. `AC-T01-12` — une modification valide redirige vers la liste en 303 (src: RA-04_task_edit-02)
13. `AC-T01-13` — la liste montre l'identifiant, le titre, la description et l'échéance de chaque tâche (src: RA-01_task_list-01)
14. `AC-T01-14` — la fiche montre l'identifiant, le titre, la description et l'échéance (src: RA-03_task_show-01)
15. `AC-T01-15` — `GET /task` avec 1 000 tâches répond 200 en moins d'une seconde (src: budget)
16. `AC-T01-16` — l'écran liste dans l'état avec-taches correspond à sa référence pour tout ce que la feature ne change pas, affiche son attendu et reste dans la charte, écran entier (src: ui:liste-avec-taches)
17. `AC-T01-17` — l'écran creation dans l'état defaut correspond à sa référence pour tout ce que la feature ne change pas, affiche son attendu et reste dans la charte, écran entier (src: ui:creation-defaut)
18. `AC-T01-18` — l'écran consultation dans l'état defaut correspond à sa référence pour tout ce que la feature ne change pas, affiche son attendu et reste dans la charte, écran entier (src: ui:consultation-defaut)
19. `AC-T01-19` — l'écran modification dans l'état defaut correspond à sa référence pour tout ce que la feature ne change pas, affiche son attendu et reste dans la charte, écran entier (src: ui:modification-defaut)

**Règles applicables :** `TODOLIST-ENT-01`, `TODOLIST-ENT-02`, `TODOLIST-ENT-03`, `TODOLIST-ENT-05`, `TODOLIST-DTO-01`, `TODOLIST-DTO-04`, `TODOLIST-DB-02`, `TODOLIST-DB-03`, `TODOLIST-DB-04`, `TODOLIST-TPL-05`, `TODOLIST-TPL-06`, `TODOLIST-STD-02`, `TODOLIST-STD-05`, `TODOLIST-GEN-03`
