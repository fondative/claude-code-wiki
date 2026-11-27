# Tasks — Gestion des priorités et des échéances / Tâches en retard

**Mode :** spec
**Source :** /home/ye/public_html/Fondative-projects/Modernisation/Demos/existant/artifacts/specs/01_gestion_priorites_echeances.md
**Source section hash :** sha256:dcf290a4df208bce98a5f1ea2c18055818c080ce0cddb5a8d42088d41b61f3b0
**Cibles :** todo_list
**Interface :** à concevoir — écran existant — références : /home/ye/public_html/Fondative-projects/Modernisation/Demos/existant/artifacts/ui/01_gestion_priorites_echeances/07_overdue_tasks/
**Guide todo_list :** /home/ye/public_html/Fondative-projects/Modernisation/Demos/existant/guides/todo-list — code-standards.short.md (TODOLIST-STD), architecture.short.md (TODOLIST-ARC), create-controller.short.md (TODOLIST-CTL), create-entity.short.md (TODOLIST-ENT), templates.short.md (TODOLIST-TPL), styling.short.md (TODOLIST-STY), getting-started.short.md (TODOLIST-GEN)

## Todo_list

### T01 — Signaler les tâches en retard dans la liste et sur la fiche

**Cible :** todo_list
**Type de test :** unit, integration, visual
**Dépend de :** `03_task_status`, `04_optional_due_date`

**Description :**
Porte la règle « en retard » dans l'entité — échéance présente, strictement antérieure à l'instant fourni, statut autre que Terminée — et l'affiche : dans la liste, la ligne d'une tâche en retard est mise en évidence et porte un badge « En retard » ; la fiche porte le même badge. L'instant présent vient de l'horloge du framework, injectée dans les actions, pour que la règle se teste à un instant choisi. Une seule tâche : la règle n'a pas d'autre consommateur que cet affichage.

**Fichiers :**
- `composer.json:6-25` — modifié : `symfony/clock` ajouté
- `src/Entity/Task.php:55-65` — modifié : méthode qui dit si la tâche est en retard à un instant donné
- `src/Controller/TaskController.php:17-23` — modifié : l'action `index` reçoit l'horloge et passe l'instant présent au template
- `src/Controller/TaskController.php:45-51` — modifié : l'action `show` reçoit l'horloge et passe l'instant présent au template
- `templates/task/index.html.twig:20-28` — modifié : classe de mise en évidence sur la ligne et badge « En retard » pour une tâche en retard
- `templates/task/show.html.twig:6` — modifié : badge « En retard » sous le titre de la fiche pour une tâche en retard
- `public/css/style.css` — modifié : styles de la ligne en retard et du badge, dans les couleurs de la feuille (`tokens.json`)
- `tests/Unit/Entity/TaskOverdueTest.php` *(create)* — la règle, cas par cas
- `tests/Functional/TaskOverdueTest.php` *(create)* — affichage à un instant figé, non-régression, budget

**Fixtures :**
- Horloge du test figée au `2026-12-01 12:00:00`.
- Tâches : échéance `2026-11-30 12:00` À faire (en retard) ; même échéance En cours (en retard) ; même échéance Terminée (pas en retard) ; sans échéance (pas en retard) ; échéance `2026-12-01 12:00` exactement (pas en retard) ; échéance `2026-12-02 12:00` À faire (pas en retard).
- Pour le budget : 1 000 tâches, dont la moitié en retard (test lent, quelques secondes).

**Acceptance criteria :**
1. `AC-T01-01` — une tâche À faire d'échéance `2026-11-30 12:00` est en retard au `2026-12-01 12:00:00` (src: §07_overdue_tasks)
2. `AC-T01-02` — une tâche En cours d'échéance passée est en retard (src: §07_overdue_tasks)
3. `AC-T01-03` — une tâche Terminée d'échéance passée n'est pas en retard (src: §07_overdue_tasks)
4. `AC-T01-04` — une tâche sans échéance n'est jamais en retard (src: §07_overdue_tasks)
5. `AC-T01-05` — une tâche dont l'échéance égale l'instant présent n'est pas en retard ; une échéance future non plus (src: §07_overdue_tasks)
6. `AC-T01-06` — `GET /task`, horloge figée, met en évidence la ligne et affiche « En retard » pour les deux tâches en retard seulement (src: §07_overdue_tasks)
7. `AC-T01-07` — `GET /task/{id}` d'une tâche en retard affiche le badge « En retard » ; celle d'une tâche qui ne l'est pas ne l'affiche pas (src: §07_overdue_tasks)
8. `AC-T01-08` — passer une tâche en retard à « Terminée » retire le badge et la mise en évidence de sa ligne (src: §07_overdue_tasks)
9. `AC-T01-09` — une tâche créée avec une échéance passée et non terminée apparaît aussitôt en retard dans la liste (src: §07_overdue_tasks)
10. `AC-T01-10` — dans `GET /task?status=TODO`, une tâche en retard garde son badge (src: §07_overdue_tasks)
11. `AC-T01-11` — la liste montre l'identifiant, le titre, la description et l'échéance de chaque tâche (src: RA-01_task_list-01)
12. `AC-T01-12` — chaque ligne porte les liens « show » et « edit » (src: RA-01_task_list-03)
13. `AC-T01-13` — la fiche montre l'identifiant, le titre, la description et l'échéance au format `AAAA-MM-JJ HH:MM:SS` (src: RA-03_task_show-01)
14. `AC-T01-14` — `GET /task/999999` répond 404 (src: RA-03_task_show-02)
15. `AC-T01-15` — `GET /task` avec 1 000 tâches, dont la moitié en retard, répond 200 en moins d'une seconde (src: budget)
16. `AC-T01-16` — l'écran liste dans l'état avec-taches correspond à sa référence pour tout ce que la feature ne change pas, affiche son attendu et reste dans la charte, écran entier (src: ui:liste-avec-taches)
17. `AC-T01-17` — l'écran consultation dans l'état defaut correspond à sa référence pour tout ce que la feature ne change pas, affiche son attendu et reste dans la charte, écran entier (src: ui:consultation-defaut)

**Règles applicables :** `TODOLIST-ARC-02`, `TODOLIST-ARC-03`, `TODOLIST-ENT-03`, `TODOLIST-CTL-05`, `TODOLIST-TPL-05`, `TODOLIST-TPL-06`, `TODOLIST-STY-01`, `TODOLIST-STD-03`
