# Tests de 01_tasks

Connexion : aucune — le seul acteur est `ACT-visitor`, anonyme (`main.md`, « Acteurs »).

Préconditions : base de test jetable, **vide** au départ ; les tests se jouent dans l'ordre, une seule valeur `<unique>` pour tout le passage. La première tâche créée (T05) reçoit l'identifiant `1`, que visent T23 à T37. `<titre300>` désigne la lettre `L` répétée 300 fois, écrite en toutes lettres dans la commande jouée.

Les formulaires de création et de modification portent le jeton sans état `csrf-token`, valide seulement si l'en-tête `Origin` désigne le site (R7) : les envois « depuis le site » passent `-H "Origin: <url>"`.

| ID | Point de l'analyse | Rôle | Écrit | Commande | Attendu |
|---|---|---|---|---|---|
| T01 | RA-01_task_list-02 | visiteur | non | `curl -s -w '\n%{http_code}' <url>/task` | contient « no records found », code `200` |
| T02 | R2, R3, R4 | visiteur | non | `curl -s <url>/task/new` | trois champs `required="required"`, le titre avec `maxlength="255"`, la date en `type="datetime-local"`, le jeton `value="csrf-token"`, libellés « Title », « Description », « Due date », bouton « Save » |
| T03 | RA-02_task_create-07 | visiteur | oui | `curl -s -w '\n%{http_code}' --data-urlencode "task[title]=Origine <unique>" --data-urlencode "task[description]=Origine <unique>" --data-urlencode "task[dueDate]=2026-12-01T10:30" --data-urlencode "task[_token]=csrf-token" <url>/task/new` | contient « The CSRF token is invalid. Please try to resubmit the form. », code `422` |
| T04 | Écriture · task (RA-02_task_create-07) | — | non | `SELECT COUNT(*) FROM task WHERE title = 'Origine <unique>'` | `0` |
| T05 | RA-02_task_create-01 | visiteur | oui | `curl -s -o /dev/null -w '%{http_code} %{redirect_url}' -H "Origin: <url>" --data-urlencode "task[title]=Tache <unique>" --data-urlencode "task[description]=Description <unique>" --data-urlencode "task[dueDate]=2026-12-01T10:30" --data-urlencode "task[_token]=csrf-token" <url>/task/new` | `303 <url>/task` |
| T06 | Écriture · task INSERT | — | non | `SELECT id, title, description, due_date FROM task WHERE title = 'Tache <unique>'` | une ligne : `1`, `Tache <unique>`, `Description <unique>`, `2026-12-01 10:30:00` |
| T07 | RA-02_task_create-04 | visiteur | oui | `curl -s -o /dev/null -w '%{http_code} %{redirect_url}' -H "Origin: <url>" --data-urlencode "task[title]=   Espaces <unique>   " --data-urlencode "task[description]=  Desc espaces <unique>  " --data-urlencode "task[dueDate]=2026-12-01T10:30" --data-urlencode "task[_token]=csrf-token" <url>/task/new` | `303 <url>/task` |
| T08 | R5 | — | non | `SELECT '[' \|\| title \|\| ']', '[' \|\| description \|\| ']' FROM task WHERE title LIKE '%Espaces <unique>%'` | `[Espaces <unique>]`, `[Desc espaces <unique>]` (sans espaces autour) |
| T09 | RA-02_task_create-05 · D1 | visiteur | oui | `curl -s -o /dev/null -w '%{http_code}' -H "Origin: <url>" --data-urlencode "task[title]=   " --data-urlencode "task[description]=Blanc <unique>" --data-urlencode "task[dueDate]=2026-12-01T10:30" --data-urlencode "task[_token]=csrf-token" <url>/task/new` | `500` |
| T10 | D1 | — | non | `SELECT COUNT(*) FROM task WHERE description = 'Blanc <unique>'` | `0` |
| T11 | D1 (description) | visiteur | oui | `curl -s -o /dev/null -w '%{http_code}' -H "Origin: <url>" --data-urlencode "task[title]=Desc blanche <unique>" --data-urlencode "task[description]=   " --data-urlencode "task[dueDate]=2026-12-01T10:30" --data-urlencode "task[_token]=csrf-token" <url>/task/new` | `500` |
| T12 | D1 (description) | — | non | `SELECT COUNT(*) FROM task WHERE title = 'Desc blanche <unique>'` | `0` |
| T13 | RA-02_task_create-09 · D2 | visiteur | oui | `curl -s -o /dev/null -w '%{http_code}' -H "Origin: <url>" --data-urlencode "task[title]=Sans date <unique>" --data-urlencode "task[description]=Sans date <unique>" --data-urlencode "task[dueDate]=" --data-urlencode "task[_token]=csrf-token" <url>/task/new` | `500` |
| T14 | D2 | — | non | `SELECT COUNT(*) FROM task WHERE title = 'Sans date <unique>'` | `0` |
| T15 | RA-02_task_create-08 · R8 | visiteur | oui | `curl -s -w '\n%{http_code}' -H "Origin: <url>" --data-urlencode "task[title]=Date illisible <unique>" --data-urlencode "task[description]=Date illisible <unique>" --data-urlencode "task[dueDate]=pas une date" --data-urlencode "task[_token]=csrf-token" <url>/task/new` | contient « Please enter a valid date and time. », code `422` |
| T16 | R8 | — | non | `SELECT COUNT(*) FROM task WHERE title = 'Date illisible <unique>'` | `0` |
| T17 | RA-02_task_create-03 · D3 | visiteur | oui | `curl -s -o /dev/null -w '%{http_code} %{redirect_url}' -H "Origin: <url>" --data-urlencode "task[title]=<titre300>" --data-urlencode "task[description]=Long <unique>" --data-urlencode "task[dueDate]=2026-12-01T10:30" --data-urlencode "task[_token]=csrf-token" <url>/task/new` | `303 <url>/task` |
| T18 | D3 | — | non | `SELECT length(title) FROM task WHERE description = 'Long <unique>'` | `300` |
| T19 | RA-02_task_create-06 | visiteur | oui | `curl -s -o /dev/null -w '%{http_code} %{redirect_url}' -H "Origin: <url>" --data-urlencode "task[title]=Passee <unique>" --data-urlencode "task[description]=Passee <unique>" --data-urlencode "task[dueDate]=2000-01-01T00:00" --data-urlencode "task[_token]=csrf-token" <url>/task/new` | `303 <url>/task` |
| T20 | RA-02_task_create-06 | — | non | `SELECT due_date FROM task WHERE title = 'Passee <unique>'` | `2000-01-01 00:00:00` |
| T21 | RA-01_task_list-05 · R13 | visiteur | oui | `curl -s -o /dev/null -w '%{http_code} %{redirect_url}' -H "Origin: <url>" --data-urlencode "task[title]=<b>Balise <unique></b>" --data-urlencode "task[description]=Balise <unique>" --data-urlencode "task[dueDate]=2026-12-01T10:30" --data-urlencode "task[_token]=csrf-token" <url>/task/new` | `303 <url>/task` |
| T22 | RA-01_task_list-01, -03, -04, -05 · Contrôle d'accès · lister | visiteur | non | `curl -s -w '\n%{http_code}' <url>/task` | code `200` ; contient « Tache <unique> », « Description <unique> », « 2026-12-01 10:30:00 », `&lt;b&gt;Balise <unique>&lt;/b&gt;`, les liens `/task/1` et `/task/1/edit` ; aucun « Delete » ; les lignes dans l'ordre des identifiants |
| T23 | RA-03_task_show-01 · Contrôle d'accès · consulter | visiteur | non | `curl -s -w '\n%{http_code}' <url>/task/1` | code `200` ; contient « Tache <unique> », « Description <unique> », « 2026-12-01 10:30:00 », « Delete », « Are you sure you want to delete this item? » |
| T24 | RA-03_task_show-02 · R9 | visiteur | non | `curl -s -o /dev/null -w '%{http_code}' <url>/task/999999` | `404` |
| T25 | Cas limite · identifiant non numérique | visiteur | non | `curl -s -o /dev/null -w '%{http_code}' <url>/task/abc` | `404` |
| T26 | Cas limite · barre oblique finale | visiteur | non | `curl -s -o /dev/null -w '%{http_code} %{redirect_url}' <url>/task/` | `301 <url>/task` |
| T27 | RA-04_task_edit-01 · R12 | visiteur | non | `curl -s -w '\n%{http_code}' <url>/task/1/edit` | code `200` ; contient « Edit Task », `value="Tache <unique>"`, « Description <unique> », « Update », « Delete » |
| T28 | RA-04_task_edit-04 · R9 | visiteur | non | `curl -s -o /dev/null -w '%{http_code}' <url>/task/999999/edit` | `404` |
| T29 | RA-04_task_edit-03 | visiteur | oui | `curl -s -w '\n%{http_code}' --data-urlencode "task[title]=Pirate <unique>" --data-urlencode "task[description]=Pirate <unique>" --data-urlencode "task[dueDate]=2026-12-01T10:30" --data-urlencode "task[_token]=csrf-token" <url>/task/1/edit` | contient « The CSRF token is invalid. Please try to resubmit the form. », code `422` |
| T30 | RA-04_task_edit-03 | — | non | `SELECT title FROM task WHERE id = 1` | `Tache <unique>` |
| T31 | RA-04_task_edit-05 · D1 | visiteur | oui | `curl -s -o /dev/null -w '%{http_code}' -H "Origin: <url>" --data-urlencode "task[title]=   " --data-urlencode "task[description]=Description <unique>" --data-urlencode "task[dueDate]=2026-12-01T10:30" --data-urlencode "task[_token]=csrf-token" <url>/task/1/edit` | `500` |
| T32 | RA-04_task_edit-05 | — | non | `SELECT title FROM task WHERE id = 1` | `Tache <unique>` |
| T33 | RA-04_task_edit-02 · Contrôle d'accès · modifier | visiteur | oui | `curl -s -o /dev/null -w '%{http_code} %{redirect_url}' -H "Origin: <url>" --data-urlencode "task[title]=Modifiee <unique>" --data-urlencode "task[description]=Description <unique>" --data-urlencode "task[dueDate]=2026-12-02T08:00" --data-urlencode "task[_token]=csrf-token" <url>/task/1/edit` | `303 <url>/task` |
| T34 | Écriture · task UPDATE | — | non | `SELECT title, due_date FROM task WHERE id = 1` | `Modifiee <unique>`, `2026-12-02 08:00:00` |
| T35 | RA-05_task_delete-03 · D4 | visiteur | oui | `curl -s -o /dev/null -w '%{http_code} %{redirect_url}' --data-urlencode "_token=invalide" <url>/task/1` | `303 <url>/task` |
| T36 | RA-05_task_delete-03 · D4 | — | non | `SELECT COUNT(*) FROM task WHERE id = 1` | `1` |
| T37 | RA-05_task_delete-04 · R9 | visiteur | oui | `curl -s -o /dev/null -w '%{http_code}' --data-urlencode "_token=invalide" <url>/task/999999` | `404` |

La suppression réussie (jeton de session valide), la confirmation et son annulation se jouent dans le scénario d'écran `scenarios/suppression.mjs`, suivi de T38 et T39.

| ID | Point de l'analyse | Rôle | Écrit | Commande | Attendu |
|---|---|---|---|---|---|
| T38 | Écriture · task DELETE (RA-05_task_delete-01) | — | non | `SELECT COUNT(*) FROM task WHERE title LIKE 'Suppr %'` | `0` après `suppression/confirmee` |
| T39 | RA-05_task_delete-02 | — | non | `SELECT COUNT(*) FROM task WHERE title LIKE 'Annule %'` | `1` après `suppression/annulee` |

Cause des erreurs 500 de D1 (application en mode `dev`, qui affiche le message de l'exception dans le titre de la page d'erreur). T41 vise une tâche existante : la première créée par les scénarios, ou par T05.

| ID | Point de l'analyse | Rôle | Écrit | Commande | Attendu |
|---|---|---|---|---|---|
| T40 | D1 · Flux « Créer une tâche », étape 3 (création : contrainte `NOT NULL`) | visiteur | oui | `curl -s -w '\n%{http_code}' -H "Origin: <url>" --data-urlencode "task[title]=   " --data-urlencode "task[description]=Cause <unique>" --data-urlencode "task[dueDate]=2026-12-01T10:30" --data-urlencode "task[_token]=csrf-token" <url>/task/new` | code `500`, contient « NOT NULL constraint failed: task.title » |
| T41 | D1 · Flux « Créer une tâche », étape 3 (modification : typage du setter) | visiteur | oui | `curl -s -w '\n%{http_code}' -H "Origin: <url>" --data-urlencode "task[title]=   " --data-urlencode "task[description]=Cause <unique>" --data-urlencode "task[dueDate]=2026-12-01T10:30" --data-urlencode "task[_token]=csrf-token" <url>/task/1/edit` | code `500`, contient `Expected argument of type &quot;string&quot;, &quot;null&quot; given at property path &quot;title&quot;` |
