# Tasks — Gestion des priorités et des échéances / Priorité des tâches

**Mode :** spec
**Source :** /home/ye/public_html/Fondative-projects/Modernisation/Demos/existant/artifacts/specs/01_gestion_priorites_echeances.md
**Source section hash :** sha256:411e9f3d07ce3076b3f87781c4871a812e366b8d1a16b3672ae7f2c8bc908333
**Cibles :** todo_list
**Interface :** à concevoir — écran existant — références : /home/ye/public_html/Fondative-projects/Modernisation/Demos/existant/artifacts/ui/01_gestion_priorites_echeances/02_task_priority/
**Guide todo_list :** /home/ye/public_html/Fondative-projects/Modernisation/Demos/existant/guides/todo-list — code-standards.short.md (TODOLIST-STD), architecture.short.md (TODOLIST-ARC), create-entity.short.md (TODOLIST-ENT), create-form.short.md (TODOLIST-DTO), database-setup.short.md (TODOLIST-DB), templates.short.md (TODOLIST-TPL), getting-started.short.md (TODOLIST-GEN)

## Todo_list

### T01 — Ajouter la priorité aux tâches, de la saisie à l'affichage

**Cible :** todo_list
**Type de test :** unit, integration, visual
**Dépend de :** `01_test_foundation`

**Description :**
Donne à chaque tâche une priorité Basse, Moyenne ou Haute : énumération, propriété de l'entité avec Moyenne par défaut, champ de choix dans le formulaire de création et de modification, colonne dans la liste, ligne sur la fiche, et migration qui attribue Moyenne aux tâches existantes. Une seule tâche : la priorité ne se teste qu'en traversant toutes ces couches.

**Fichiers :**
- `src/Enum/TaskPriority.php` *(create)* — énumération adossée à `string` (`LOW`, `MEDIUM`, `HIGH`) et libellé français de chaque cas
- `src/Entity/Task.php:23-24` — modifié : propriété `priority` mappée par `enumType`, valeur par défaut Moyenne, défaut de colonne `MEDIUM` ; accesseurs ajoutés après `:65`
- `src/Form/TaskType.php:14-20` — modifié : champ `priority` en `EnumType`, libellé « Priorité », libellés de cas en français
- `migrations/Version<horodatage>.php` *(create)* — ajoute la colonne `priority` à `task`, `MEDIUM` pour les lignes existantes ; `down()` la retire
- `templates/task/index.html.twig:11-15`, `:21-24` — modifié : colonne « Priorité » en toutes lettres
- `templates/task/show.html.twig:10-25` — modifié : ligne « Priorité » en toutes lettres
- `tests/Unit/Enum/TaskPriorityTest.php` *(create)* — valeurs stockées et libellés
- `tests/Functional/TaskPriorityTest.php` *(create)* — saisie, affichage, refus, non-régression, budget
- `tests/Functional/TaskPriorityMigrationTest.php` *(create)* — migration sur une base contenant déjà une tâche

**Schémas :**
- `POST /task/new` et `POST /task/{id}/edit` : nouveau champ `task[priority]`, obligatoire, valeurs `LOW` | `MEDIUM` | `HIGH` ; réponses inchangées (303 vers `/task` si valide, 422 et formulaire réaffiché sinon).
- Table `task` : colonne `priority` `VARCHAR(255) NOT NULL DEFAULT 'MEDIUM'`.

**Fixtures :**
- Une tâche enregistrée de priorité Haute, pour la fiche et la modification.
- Pour la migration : base au schéma de `Version20250218203342` contenant une tâche (titre, description, échéance), puis migration jusqu'à la dernière version.
- Pour le budget : 1 000 tâches enregistrées (test lent, quelques secondes).

**Acceptance criteria :**
1. `AC-T01-01` — `TaskPriority` a exactement trois cas, de valeurs `LOW`, `MEDIUM`, `HIGH`, libellés « Basse », « Moyenne », « Haute » (src: §02_task_priority)
2. `AC-T01-02` — `GET /task/new` affiche le champ « Priorité » avec les options « Basse », « Moyenne », « Haute » dans cet ordre, « Moyenne » sélectionnée (src: §02_task_priority)
3. `AC-T01-03` — `POST /task/new` avec `task[priority]=HIGH` répond 303 vers `/task`, la tâche est enregistrée avec `HIGH`, et la liste affiche « Haute » sur sa ligne (src: §02_task_priority)
4. `AC-T01-04` — la liste a une colonne « Priorité » et n'affiche jamais la valeur stockée (`HIGH`, `MEDIUM`, `LOW`) (src: §02_task_priority)
5. `AC-T01-05` — la fiche d'une tâche de priorité Haute affiche une ligne « Priorité » valant « Haute » (src: §02_task_priority)
6. `AC-T01-06` — `GET /task/{id}/edit` présélectionne la priorité de la tâche ; un envoi avec `task[priority]=LOW` enregistre `LOW` (src: §02_task_priority)
7. `AC-T01-07` — `POST /task/new` avec `task[priority]=URGENT` répond 422, sans erreur serveur, et n'enregistre rien (src: §02_task_priority)
8. `AC-T01-08` — après migration d'une base qui contenait une tâche, cette tâche a la priorité `MEDIUM` et garde son titre, sa description et son échéance (src: RA-03_task_show-01)
9. `AC-T01-09` — une création valide redirige vers la liste en 303 (src: RA-02_task_create-01)
10. `AC-T01-10` — les espaces en début et en fin de titre et de description sont retirés à l'enregistrement (src: RA-02_task_create-04)
11. `AC-T01-11` — un `POST /task/new` sans en-tête `Origin` ni `Referer` n'enregistre rien (src: RA-02_task_create-07)
12. `AC-T01-12` — `GET /task/{id}/edit` affiche le titre, la description et l'échéance préremplis, avec le bouton « Update » (src: RA-04_task_edit-01)
13. `AC-T01-13` — une modification valide redirige vers la liste en 303 (src: RA-04_task_edit-02)
14. `AC-T01-14` — la liste montre l'identifiant, le titre, la description et l'échéance de chaque tâche (src: RA-01_task_list-01)
15. `AC-T01-15` — la fiche montre l'identifiant, le titre, la description et l'échéance au format `AAAA-MM-JJ HH:MM:SS` (src: RA-03_task_show-01)
16. `AC-T01-16` — `GET /task` avec 1 000 tâches répond 200 en moins d'une seconde (src: budget)
17. `AC-T01-17` — l'écran liste dans l'état avec-taches correspond à sa référence pour tout ce que la feature ne change pas, affiche son attendu et reste dans la charte, écran entier (src: ui:liste-avec-taches)
18. `AC-T01-18` — l'écran creation dans l'état defaut correspond à sa référence pour tout ce que la feature ne change pas, affiche son attendu et reste dans la charte, écran entier (src: ui:creation-defaut)
19. `AC-T01-19` — l'écran consultation dans l'état defaut correspond à sa référence pour tout ce que la feature ne change pas, affiche son attendu et reste dans la charte, écran entier (src: ui:consultation-defaut)
20. `AC-T01-20` — l'écran modification dans l'état defaut correspond à sa référence pour tout ce que la feature ne change pas, affiche son attendu et reste dans la charte, écran entier (src: ui:modification-defaut)

**Règles applicables :** `TODOLIST-ENT-01`, `TODOLIST-ENT-02`, `TODOLIST-ENT-03`, `TODOLIST-ENT-05`, `TODOLIST-DTO-01`, `TODOLIST-DTO-04`, `TODOLIST-DB-02`, `TODOLIST-DB-03`, `TODOLIST-DB-04`, `TODOLIST-TPL-05`, `TODOLIST-TPL-06`, `TODOLIST-STD-02`, `TODOLIST-STD-05`, `TODOLIST-GEN-03`
