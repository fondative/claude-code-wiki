# Tasks — Gestion des priorités et des échéances / Validations serveur

**Mode :** spec
**Source :** /home/ye/public_html/Fondative-projects/Modernisation/Demos/existant/artifacts/specs/01_gestion_priorites_echeances.md
**Source section hash :** sha256:da49b9db4f7f4626d94798479706648a877ce2d42fe453d2ed6edb9af4b69dbc
**Cibles :** todo_list
**Interface :** à concevoir — écran existant — références : /home/ye/public_html/Fondative-projects/Modernisation/Demos/existant/artifacts/ui/01_gestion_priorites_echeances/05_task_validation/
**Guide todo_list :** /home/ye/public_html/Fondative-projects/Modernisation/Demos/existant/guides/todo-list — code-standards.short.md (TODOLIST-STD), architecture.short.md (TODOLIST-ARC), create-entity.short.md (TODOLIST-ENT), create-form.short.md (TODOLIST-DTO), templates.short.md (TODOLIST-TPL), getting-started.short.md (TODOLIST-GEN)

Corrige `D1` et `D3` de `01_tasks` (jugés non voulus par le PO le 2026-11-25) ; règles modifiées : `R3`, `RA-02_task_create-03`, `RA-02_task_create-05`, `RA-04_task_edit-05`.

## Todo_list

### T01 — Refuser les saisies invalides par un message sur le champ

**Cible :** todo_list
**Type de test :** integration, visual
**Dépend de :** `02_task_priority`, `03_task_status`, `04_optional_due_date`

**Description :**
Déclare les contraintes de validation de la tâche et leurs messages en français : titre et description obligatoires et non vides, titre de 255 caractères au plus, priorité et statut dans leurs valeurs. Une saisie refusée réaffiche le formulaire avec les valeurs et un message par champ fautif (422), au lieu d'une erreur 500. Aujourd'hui, un titre ou une description vides valent `null` : à la création, l'`INSERT` échoue sur `NOT NULL` ; en modification, le setter typé `string` lève une erreur de type avant toute validation. Les champs texte doivent donc rendre une chaîne vide plutôt que `null`, pour que la contrainte s'applique dans les deux cas sans rendre les setters nullables.

**Fichiers :**
- `src/Entity/Task.php:17-21` — modifié : contraintes `NotBlank` et `Length(max: 255)` sur `title`, `NotBlank` sur `description`, messages en français
- `src/Form/TaskType.php:15-16` — modifié : champs `title` et `description` rendant une chaîne vide quand ils sont vides
- `src/Form/TaskType.php` (champs `priority` et `status`, posés par `02_task_priority` et `03_task_status`) — modifié : message d'invalidité en français
- `src/Controller/TaskController.php:25-69` — réutilisé : le cycle du formulaire réaffiche déjà les erreurs en 422, non modifié
- `templates/task/_form.html.twig:1-4` — réutilisé : `form_widget` affiche déjà les erreurs sous chaque champ, non modifié
- `tests/Functional/TaskValidationTest.php` *(create)* — chaque règle, à la création et à la modification, et non-régression

**Schémas :**
- `POST /task/new` et `POST /task/{id}/edit` : saisie invalide → 422, formulaire réaffiché avec les valeurs saisies et un message par champ :

| Champ | Cas refusé | Message |
|---|---|---|
| `task[title]` | vide ou fait d'espaces | « Le titre est obligatoire. » |
| `task[title]` | plus de 255 caractères | « Le titre ne doit pas dépasser 255 caractères. » |
| `task[description]` | vide ou faite d'espaces | « La description est obligatoire. » |
| `task[priority]` | hors `LOW` \| `MEDIUM` \| `HIGH` | « Choisissez une priorité valide. » |
| `task[status]` | hors `TODO` \| `IN_PROGRESS` \| `DONE` | « Choisissez un statut valide. » |

**Fixtures :**
- Une tâche enregistrée (titre `Avant`, description `Desc`), pour la modification.

**Acceptance criteria :**
1. `AC-T01-01` — `POST /task/new` avec `task[title]="   "` répond 422, affiche « Le titre est obligatoire. » sous le titre et n'enregistre rien (src: §05_task_validation)
2. `AC-T01-02` — `POST /task/new` avec `task[title]` vide répond 422 avec « Le titre est obligatoire. », sans erreur serveur (src: §05_task_validation)
3. `AC-T01-03` — `POST /task/new` avec `task[description]="   "` répond 422, affiche « La description est obligatoire. » et n'enregistre rien (src: §05_task_validation)
4. `AC-T01-04` — un titre de 255 caractères est accepté (303) ; un titre de 256 caractères répond 422 avec « Le titre ne doit pas dépasser 255 caractères. » et n'enregistre rien (src: §05_task_validation)
5. `AC-T01-05` — `POST /task/{id}/edit` avec `task[title]="   "` répond 422 avec « Le titre est obligatoire. », sans erreur serveur, et la tâche garde le titre `Avant` (src: §05_task_validation)
6. `AC-T01-06` — `POST /task/{id}/edit` avec `task[description]="   "` répond 422 avec « La description est obligatoire. » et la tâche garde sa description (src: §05_task_validation)
7. `AC-T01-07` — `POST /task/new` avec `task[priority]=URGENT` répond 422 avec « Choisissez une priorité valide. » (src: §05_task_validation)
8. `AC-T01-08` — `POST /task/new` avec `task[status]=ARCHIVED` répond 422 avec « Choisissez un statut valide. » (src: §05_task_validation)
9. `AC-T01-09` — un envoi avec un titre vide et une description vide affiche les deux messages en une seule réponse (src: §05_task_validation)
10. `AC-T01-10` — après un refus, le formulaire réaffiche les valeurs saisies dans les champs valides (src: §05_task_validation)
11. `AC-T01-11` — un envoi sans en-tête `Origin` ni `Referer` et avec un titre vide affiche le message CSRF existant en plus de « Le titre est obligatoire. » (src: §05_task_validation)
12. `AC-T01-12` — une création valide enregistre la tâche et redirige vers la liste en 303 (src: RA-02_task_create-01)
13. `AC-T01-13` — `GET /task/new` porte toujours `required` sur le titre et la description, et `maxlength="255"` sur le titre (src: RA-02_task_create-02)
14. `AC-T01-14` — les espaces en début et en fin de titre et de description sont retirés à l'enregistrement (src: RA-02_task_create-04)
15. `AC-T01-15` — un `POST /task/new` sans en-tête `Origin` ni `Referer` n'enregistre rien (src: RA-02_task_create-07)
16. `AC-T01-16` — une échéance `pas une date` n'enregistre rien (src: RA-02_task_create-08)
17. `AC-T01-17` — une modification valide redirige vers la liste en 303 (src: RA-04_task_edit-02)
18. `AC-T01-18` — un `POST /task/{id}/edit` sans en-tête `Origin` ni `Referer` ne modifie rien (src: RA-04_task_edit-03)
19. `AC-T01-19` — l'écran creation dans l'état defaut correspond à sa référence pour tout ce que la feature ne change pas, affiche son attendu et reste dans la charte, écran entier (src: ui:creation-defaut)
20. `AC-T01-20` — l'écran modification dans l'état defaut correspond à sa référence pour tout ce que la feature ne change pas, affiche son attendu et reste dans la charte, écran entier (src: ui:modification-defaut)

**Règles applicables :** `TODOLIST-DTO-01`, `TODOLIST-DTO-03`, `TODOLIST-DTO-04`, `TODOLIST-ENT-03`, `TODOLIST-CTL-06`, `TODOLIST-TPL-06`, `TODOLIST-TPL-07`
