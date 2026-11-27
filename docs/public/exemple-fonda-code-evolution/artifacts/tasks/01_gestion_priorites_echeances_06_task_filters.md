# Tasks — Gestion des priorités et des échéances / Filtres de la liste

**Mode :** spec
**Source :** /home/ye/public_html/Fondative-projects/Modernisation/Demos/existant/artifacts/specs/01_gestion_priorites_echeances.md
**Source section hash :** sha256:74f72310de2456c2ca4aede6f8ef4d947e68f142a03cb0d403d38afb4463ad35
**Cibles :** todo_list
**Interface :** à concevoir — écran existant — références : /home/ye/public_html/Fondative-projects/Modernisation/Demos/existant/artifacts/ui/01_gestion_priorites_echeances/06_task_filters/
**Guide todo_list :** /home/ye/public_html/Fondative-projects/Modernisation/Demos/existant/guides/todo-list — code-standards.short.md (TODOLIST-STD), architecture.short.md (TODOLIST-ARC), create-controller.short.md (TODOLIST-CTL), create-form.short.md (TODOLIST-DTO), create-repository.short.md (TODOLIST-REP), templates.short.md (TODOLIST-TPL), getting-started.short.md (TODOLIST-GEN)

Règle modifiée : `R1` (la liste montre les tâches qui satisfont les filtres, toutes sans filtre). L'ordre des tâches reste celui de la base (`D5`, hors périmètre).

## Todo_list

### T01 — Filtrer la liste par priorité et par statut

**Cible :** todo_list
**Type de test :** integration, visual
**Dépend de :** `02_task_priority`, `03_task_status`

**Description :**
Ajoute au-dessus du tableau de la liste un formulaire de filtres en `GET` (Priorité, Statut, bouton « Filtrer »), dont les critères vont dans l'adresse. L'action de liste lit le formulaire et demande au repository les tâches qui satisfont les critères ; un critère à « Toutes » ou de valeur inconnue n'est pas appliqué. Sans critère, la liste reste celle d'aujourd'hui.

**Fichiers :**
- `src/Form/TaskFilterType.php` *(create)* — formulaire de critères en `GET`, sans protection CSRF, paramètres courts (`priority`, `status`), deux champs facultatifs de choix sur les énumérations, option « Toutes » par défaut, libellés en français
- `src/Repository/TaskRepository.php:12-17` — modifié : méthode nommée qui rend les tâches filtrées par priorité et statut facultatifs, au QueryBuilder, paramètres liés, sans tri ajouté
- `src/Controller/TaskController.php:17-23` — modifié : l'action `index` lit le formulaire de filtres, ignore un critère invalide, passe les critères valides au repository et le formulaire au template
- `templates/task/index.html.twig:6-8` — modifié : formulaire de filtres entre le titre et le tableau
- `tests/Functional/TaskFiltersTest.php` *(create)* — filtres, adresse, cas limites, non-régression, budget

**Schémas :**
- `GET /task` : paramètres facultatifs `priority` (`LOW` | `MEDIUM` | `HIGH`) et `status` (`TODO` | `IN_PROGRESS` | `DONE`) ; réponse 200 dans tous les cas ; une valeur hors liste est ignorée pour ce critère.

**Fixtures :**
- Quatre tâches : (Haute, À faire), (Haute, Terminée), (Basse, À faire), (Moyenne, En cours).
- Pour le budget : 1 000 tâches de priorités et statuts variés (test lent, quelques secondes).

**Acceptance criteria :**
1. `AC-T01-01` — `GET /task` affiche, au-dessus du tableau, « Priorité » (Toutes, Basse, Moyenne, Haute), « Statut » (Toutes, À faire, En cours, Terminée) et un bouton « Filtrer », « Toutes » sélectionné dans les deux (src: §06_task_filters)
2. `AC-T01-02` — `GET /task?priority=HIGH` ne montre que les deux tâches de priorité Haute (src: §06_task_filters)
3. `AC-T01-03` — `GET /task?status=TODO` ne montre que les deux tâches À faire (src: §06_task_filters)
4. `AC-T01-04` — `GET /task?priority=HIGH&status=TODO` ne montre que la tâche (Haute, À faire) (src: §06_task_filters)
5. `AC-T01-05` — choisir « Haute » puis cliquer « Filtrer » mène à une adresse portant `priority=HIGH`, et la page affiche « Haute » sélectionnée (src: §06_task_filters)
6. `AC-T01-06` — `GET /task?priority=URGENT&status=TODO` répond 200, sans message d'erreur, et ne filtre que sur le statut (src: §06_task_filters)
7. `AC-T01-07` — `GET /task?priority=LOW&status=DONE` (aucune tâche) affiche « no records found » avec « Basse » et « Terminée » sélectionnés (src: §06_task_filters)
8. `AC-T01-08` — l'ordre des tâches d'une liste filtrée est celui de la liste non filtrée (src: §06_task_filters)
9. `AC-T01-09` — `GET /task` sans paramètre montre toutes les tâches avec leur identifiant, leur titre, leur description et leur échéance (src: RA-01_task_list-01)
10. `AC-T01-10` — une liste sans tâche affiche « no records found » (src: RA-01_task_list-02)
11. `AC-T01-11` — chaque ligne d'une liste filtrée porte les liens « show » et « edit », et aucun bouton « Delete » (src: RA-01_task_list-03)
12. `AC-T01-12` — un titre `<b>Balise</b>` s'affiche échappé dans une liste filtrée (src: RA-01_task_list-05)
13. `AC-T01-13` — un visiteur sans session ni compte obtient `GET /task?priority=HIGH` en 200 (src: main.md — Droits d'accès par module)
14. `AC-T01-14` — avec 1 000 tâches, `GET /task` et `GET /task?priority=HIGH&status=TODO` répondent chacun 200 en moins d'une seconde (src: budget)
15. `AC-T01-15` — l'écran liste dans l'état avec-taches correspond à sa référence pour tout ce que la feature ne change pas, affiche son attendu et reste dans la charte, écran entier (src: ui:liste-avec-taches)

**Règles applicables :** `TODOLIST-CTL-02`, `TODOLIST-CTL-04`, `TODOLIST-CTL-08`, `TODOLIST-REP-01`, `TODOLIST-REP-02`, `TODOLIST-ARC-03`, `TODOLIST-DTO-04`, `TODOLIST-TPL-03`, `TODOLIST-TPL-05`, `TODOLIST-TPL-06`, `TODOLIST-STD-03`
