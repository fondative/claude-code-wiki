# Tasks — Gestion des priorités et des échéances / Échéance facultative

**Mode :** spec
**Source :** /home/ye/public_html/Fondative-projects/Modernisation/Demos/existant/artifacts/specs/01_gestion_priorites_echeances.md
**Source section hash :** sha256:7a02288393df80ef59bad83b8e33f31694afa892c2cf9d2c44a96325b2456a49
**Cibles :** todo_list
**Interface :** à concevoir — écran existant — références : /home/ye/public_html/Fondative-projects/Modernisation/Demos/existant/artifacts/ui/01_gestion_priorites_echeances/04_optional_due_date/
**Guide todo_list :** /home/ye/public_html/Fondative-projects/Modernisation/Demos/existant/guides/todo-list — code-standards.short.md (TODOLIST-STD), architecture.short.md (TODOLIST-ARC), create-entity.short.md (TODOLIST-ENT), create-form.short.md (TODOLIST-DTO), database-setup.short.md (TODOLIST-DB), templates.short.md (TODOLIST-TPL), getting-started.short.md (TODOLIST-GEN)

## Todo_list

### T01 — Rendre la date d'échéance facultative

**Cible :** todo_list
**Type de test :** integration, visual
**Dépend de :** `01_test_foundation`

**Description :**
Permet de créer et de modifier une tâche sans échéance : la propriété et sa colonne acceptent l'absence de valeur, le champ du formulaire n'est plus requis, vider l'échéance l'enregistre absente. L'affichage d'une date vide est déjà assuré par la garde des templates (`templates/task/index.html.twig:24`, `templates/task/show.html.twig:24`). Une échéance absente envoyée directement ne provoque plus d'erreur serveur (`D2` disparaît ; `RA-02_task_create-09` modifiée).

**Fichiers :**
- `src/Entity/Task.php:23-24` — modifié : colonne `dueDate` nullable
- `src/Entity/Task.php:55-65` — modifié : getter et setter acceptent l'absence d'échéance
- `src/Form/TaskType.php:17-19` — modifié : champ `dueDate` non requis, widget et format inchangés
- `migrations/Version<horodatage>.php` *(create)* — rend `task.due_date` nullable en conservant les valeurs (SQLite recrée la table) ; `down()` la rend obligatoire
- `templates/task/index.html.twig:24`, `templates/task/show.html.twig:24` — réutilisés : la garde affiche une date vide, non modifiés
- `tests/Functional/TaskOptionalDueDateTest.php` *(create)* — création et modification sans échéance, non-régression
- `tests/Functional/TaskOptionalDueDateMigrationTest.php` *(create)* — migration sur une base contenant déjà des tâches

**Schémas :**
- `POST /task/new` et `POST /task/{id}/edit` : `task[dueDate]` devient facultatif (vide accepté) ; format inchangé (`AAAA-MM-JJTHH:MM`).
- Table `task` : `due_date DATETIME NULL`.

**Fixtures :**
- Une tâche enregistrée avec l'échéance `2026-12-01 10:30:00`, pour la modification.
- Pour la migration : base à la version qui précède cette migration, contenant une tâche avec échéance, puis migration jusqu'à la dernière version.

**Acceptance criteria :**
1. `AC-T01-01` — `GET /task/new` affiche le champ « Due date » sans attribut `required` (src: §04_optional_due_date)
2. `AC-T01-02` — `POST /task/new` avec `task[dueDate]` vide répond 303 vers `/task`, et la tâche est enregistrée sans échéance (src: §04_optional_due_date)
3. `AC-T01-03` — dans la liste et sur la fiche, une tâche sans échéance affiche une date vide, sans erreur (src: §04_optional_due_date)
4. `AC-T01-04` — en modification, vider l'échéance d'une tâche puis enregistrer la laisse sans échéance (src: §04_optional_due_date)
5. `AC-T01-05` — en modification, saisir `2026-12-02T08:00` sur une tâche sans échéance l'enregistre et la liste affiche `2026-12-02 08:00:00` (src: §04_optional_due_date)
6. `AC-T01-06` — un `POST /task/new` sans champ `task[dueDate]` répond 303, sans erreur serveur (src: §04_optional_due_date)
7. `AC-T01-07` — après migration d'une base qui contenait une tâche d'échéance `2026-12-01 10:30:00`, la tâche garde cette échéance (src: RA-03_task_show-01)
8. `AC-T01-08` — une échéance `2000-01-01T00:00` est acceptée (src: RA-02_task_create-06)
9. `AC-T01-09` — une échéance `pas une date` répond 422, affiche « Please enter a valid date and time. » et n'enregistre rien (src: RA-02_task_create-08)
10. `AC-T01-10` — une échéance renseignée s'affiche au format `AAAA-MM-JJ HH:MM:SS` dans la liste et sur la fiche (src: R14)
11. `AC-T01-11` — `GET /task/{id}/edit` affiche l'échéance existante préremplie (src: RA-04_task_edit-01)
12. `AC-T01-12` — l'écran creation dans l'état defaut correspond à sa référence pour tout ce que la feature ne change pas, affiche son attendu et reste dans la charte, écran entier (src: ui:creation-defaut)
13. `AC-T01-13` — l'écran modification dans l'état defaut correspond à sa référence pour tout ce que la feature ne change pas, affiche son attendu et reste dans la charte, écran entier (src: ui:modification-defaut)

**Règles applicables :** `TODOLIST-ENT-03`, `TODOLIST-ENT-04`, `TODOLIST-DTO-01`, `TODOLIST-DB-03`, `TODOLIST-DB-04`, `TODOLIST-TPL-08`
