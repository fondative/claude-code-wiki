# Résultats de 01_tasks — 2026-11-25

Application : TODO-List en local (`http://127.0.0.1:8002`, conteneur `php:8.3-cli`, base SQLite jetable). Rôle joué : visiteur (seul acteur). `checks.md` joué sur une base vide, puis base recréée vide avant les scénarios d'écran.

| Test | Point | Verdict | Preuve |
|---|---|---|---|
| T01 | RA-01_task_list-02 | prouvé | `200`, « no records found » |
| T02 | R2, R3, R4 | prouvé | 3 × `required="required"`, `maxlength="255"`, `type="datetime-local"`, `value="csrf-token"`, « Title », « Description », « Due date », « Save » |
| T03 | RA-02_task_create-07 | prouvé | `422`, « The CSRF token is invalid. Please try to resubmit the form. » |
| T04 | Écriture · task (RA-02_task_create-07) | prouvé | `0` |
| T05 | RA-02_task_create-01 | prouvé | `303 http://127.0.0.1:8002/task` |
| T06 | Écriture · task INSERT | prouvé | `1\|Tache u46116\|Description u46116\|2026-12-01 10:30:00` |
| T07 | RA-02_task_create-04 | prouvé | `303 http://127.0.0.1:8002/task` |
| T08 | R5 | prouvé | `[Espaces u46116]\|[Desc espaces u46116]` |
| T09 | RA-02_task_create-05 · D1 | prouvé | `500` (rejoué après correction : `500`) ; la cause, contrainte `NOT NULL` de la base, est désormais celle de l'analyse corrigée et prouvée par T40 |
| T10 | D1 | prouvé | `0` |
| T11 | D1 (description) | prouvé | `500` (même cause qu'en T09, colonne `description`) |
| T12 | D1 (description) | prouvé | `0` |
| T13 | RA-02_task_create-09 · D2 | prouvé | `500` — « Expected argument of type "DateTimeInterface", "null" given at property path "dueDate". » |
| T14 | D2 | prouvé | `0` |
| T15 | RA-02_task_create-08 · R8 | prouvé | `422`, « Please enter a valid date and time. » |
| T16 | R8 | prouvé | `0` |
| T17 | RA-02_task_create-03 · D3 | prouvé | `303 http://127.0.0.1:8002/task` |
| T18 | D3 | prouvé | `300` |
| T19 | RA-02_task_create-06 | prouvé | `303 http://127.0.0.1:8002/task` |
| T20 | RA-02_task_create-06 | prouvé | `2000-01-01 00:00:00` |
| T21 | RA-01_task_list-05 · R13 | prouvé | `303 http://127.0.0.1:8002/task` |
| T22 | RA-01_task_list-01, -03, -04, -05 · Contrôle d'accès · lister | prouvé | `200` ; titre, description, date, `&lt;b&gt;Balise u46116&lt;/b&gt;`, liens `/task/1` et `/task/1/edit` ; aucun « Delete » ; identifiants 1, 2, 3, 4, 5 dans l'ordre |
| T23 | RA-03_task_show-01 · Contrôle d'accès · consulter | prouvé | `200` ; titre, description, date, « Delete », « Are you sure you want to delete this item? » |
| T24 | RA-03_task_show-02 · R9 | prouvé | `404` |
| T25 | Cas limite · identifiant non numérique | prouvé | `404` |
| T26 | Cas limite · barre oblique finale | prouvé | `301 http://127.0.0.1:8002/task` |
| T27 | RA-04_task_edit-01 · R12 | prouvé | `200` ; « Edit Task », `value="Tache u46116"`, description, « Update », « Delete » |
| T28 | RA-04_task_edit-04 · R9 | prouvé | `404` |
| T29 | RA-04_task_edit-03 | prouvé | `422`, « The CSRF token is invalid. Please try to resubmit the form. » |
| T30 | RA-04_task_edit-03 | prouvé | `Tache u46116` |
| T31 | RA-04_task_edit-05 · D1 | prouvé | `500` |
| T32 | RA-04_task_edit-05 | prouvé | `Tache u46116` |
| T33 | RA-04_task_edit-02 · Contrôle d'accès · modifier | prouvé | `303 http://127.0.0.1:8002/task` |
| T34 | Écriture · task UPDATE | prouvé | `Modifiee u46116\|2026-12-02 08:00:00` |
| T35 | RA-05_task_delete-03 · D4 | prouvé | `303 http://127.0.0.1:8002/task` |
| T36 | RA-05_task_delete-03 · D4 | prouvé | `1` |
| T37 | RA-05_task_delete-04 · R9 | prouvé | `404` |
| liste/vide | RA-01_task_list-02 · R1 | prouvé | `captures/visiteur/liste-vide@1280.png` |
| liste/avec-taches | RA-01_task_list-01 · R1 | prouvé | `captures/visiteur/liste-avec-taches@1280.png` |
| creation/defaut | R2 | prouvé | `captures/visiteur/creation-defaut@1280.png` |
| creation/succes | RA-02_task_create-01 · R6 | prouvé | `captures/visiteur/creation-succes@1280.png` |
| consultation/defaut | RA-03_task_show-01 · R14 | prouvé | `captures/visiteur/consultation-defaut@1280.png` |
| modification/defaut | RA-04_task_edit-01 · R12 | prouvé | `captures/visiteur/modification-defaut@1280.png` |
| modification/succes | RA-04_task_edit-02 · R6 | prouvé | `captures/visiteur/modification-succes@1280.png` |
| suppression/confirmee | RA-05_task_delete-01 · R10 | prouvé | `captures/visiteur/suppression-confirmee@1280.png` |
| suppression/annulee | RA-05_task_delete-02 · R10 | prouvé | `captures/visiteur/suppression-annulee@1280.png` (message de confirmation « Are you sure you want to delete this item? » vérifié dans le scénario) |
| T38 | Écriture · task DELETE (RA-05_task_delete-01) | prouvé | `0` |
| T39 | RA-05_task_delete-02 | prouvé | `1` |
| creation/titre-blanc | D1 | non testé | erreur serveur : testée par T09 (code de retour), pas par l'écran |
| creation/jeton-refuse | R7 | non testé | état « à fournir » à l'écran ; prouvé par T03 hors navigateur |
| creation/date-invalide | R8 | non testé | état « à fournir » à l'écran ; prouvé par T15 hors navigateur |
| RA-02_task_create-02 | Blocage par le navigateur | non testé | la bulle de validation native n'est pas dans la page ; l'attribut `required` est prouvé par T02 |

Re-vérification après correction (points corrigés : flux « Créer une tâche » étape 3, cas limite « espaces », validation `task[title]` et `task[description]`, D1, ancrage `creation/titre-blanc`) :

| Test | Point | Verdict | Preuve |
|---|---|---|---|
| T09–T14 | D1, D2 | prouvé | rejoués : `500`, `0`, `500`, `0`, `500`, `0` |
| T31 | RA-04_task_edit-05 · D1 | prouvé | rejoué : `500` |
| T32 | RA-04_task_edit-05 | prouvé | la tâche 1 garde son titre d'origine (« Liste mwwpcys4 », base recréée pour les scénarios) après le 500 |
| T40 | D1 · création : contrainte `NOT NULL` | prouvé | `500`, « Integrity constraint violation: 19 NOT NULL constraint failed: task.title » |
| T41 | D1 · modification : typage du setter | prouvé | `500`, « Expected argument of type "string", "null" given at property path "title". » |
