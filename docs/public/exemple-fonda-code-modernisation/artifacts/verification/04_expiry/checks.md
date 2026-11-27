# Tests de 04_expiry

Connexion `ACT-admin` : `curl -s -c "$JAR" -o /dev/null --data-urlencode "login=Login" --data-urlencode "username=$RECODE_ROLE_ADMIN_USER" --data-urlencode "password=$RECODE_ROLE_ADMIN_PASSWORD" <url>/admin/index.php`

Connexion `ACT-member` : `curl -s -c "$JAR" -o /dev/null --data-urlencode "login=Login" --data-urlencode "username=$RECODE_ROLE_MEMBER_USER" --data-urlencode "password=$RECODE_ROLE_MEMBER_PASSWORD" <url>/user-login.php`

Préconditions : la base de test contient la durée d'exemple n° 1 « 1 week » / 7 jours (`db-sample.sql:78-79`), première dans l'ordre d'affichage. Les tests se jouent **dans l'ordre des identifiants** : T14 à T37 s'enchaînent (les requêtes SQL encadrent les tests qu'elles citent). T31 remet la durée n° 1 dans son état initial ; T34 supprime la durée « 45 » créée par T17, seulement si T33 lit `2`. `<unique>` doit être alphanumérique (lettres et chiffres seulement) : le nom de T15 passe sinon par la règle « Invalid name. ».

| ID | Point de l'analyse | Rôle | Écrit | Commande | Attendu |
|---|---|---|---|---|---|
| T01 | RA-02_expiry_list-04 | visiteur | non | `curl -s -o /dev/null -w '%{http_code} %{redirect_url}' <url>/admin/expiry-list.php` | `302`, redirection vers `…/admin/index.php` |
| T02 | Contrôle d'accès · création | visiteur | non | `curl -s -o /dev/null -w '%{http_code}' <url>/admin/expiry-create.php` | `302` |
| T03 | Contrôle d'accès · modification | visiteur | non | `curl -s -o /dev/null -w '%{http_code}' '<url>/admin/expiry-edit.php?id=1'` | `302` |
| T04 | RA-02_expiry_list-05 | ACT-member | non | `curl -s -b "$JAR" -o /dev/null -w '%{http_code} %{redirect_url}' <url>/admin/expiry-list.php` | `302`, redirection vers `…/admin/index.php` |
| T05 | RA-03_expiry_create-08 | ACT-member | non | `curl -s -b "$JAR" -o /dev/null -w '%{http_code}' <url>/admin/expiry-create.php` | `302` |
| T06 | RA-04_expiry_edit-09 | ACT-member | non | `curl -s -b "$JAR" -o /dev/null -w '%{http_code}' '<url>/admin/expiry-edit.php?id=1'` | `302` |
| T07 | RA-02_expiry_list-01 | ACT-admin | non | `curl -s -b "$JAR" <url>/admin/expiry-list.php` | 200 ; contient « Period (days) », « Operations » et la ligne « 1 week » / « 7 » |
| T08 | RA-01_expiry_options-01 | visiteur | non | `curl -s <url>/ad-placement.php` | contient `<option value='7'>1 week</option>` |
| T09 | RA-03_expiry_create-02 | ACT-admin | non | `curl -s -b "$JAR" --data-urlencode "expiry_create=Create" --data-urlencode "name=" --data-urlencode "period=" <url>/admin/expiry-create.php` | contient « The name field is required. » et « Invalid or no period given. » |
| T10 | RA-03_expiry_create-03 | ACT-admin | non | `curl -s -b "$JAR" --data-urlencode "expiry_create=Create" --data-urlencode "name=1-week" --data-urlencode "period=7" <url>/admin/expiry-create.php` | contient « Invalid name. », pas « created succesfuly » |
| T11 | RA-03_expiry_create-03 | ACT-admin | non | `curl -s -b "$JAR" --data-urlencode "expiry_create=Create" --data-urlencode "name=abcdefghijklmnopqrstu" --data-urlencode "period=7" <url>/admin/expiry-create.php` | contient « Invalid name. » (21 caractères) |
| T12 | RA-03_expiry_create-05 | ACT-admin | non | `curl -s -b "$JAR" --data-urlencode "expiry_create=Create" --data-urlencode "name=45" --data-urlencode "period=1000" <url>/admin/expiry-create.php` | contient « The max. period is 999. » |
| T13 | RA-03_expiry_create-04 | ACT-admin | non | `curl -s -b "$JAR" --data-urlencode "expiry_create=Create" --data-urlencode "name=45" --data-urlencode "period=abc" <url>/admin/expiry-create.php` | contient « Invalid or no period given. » et le champ Period pré-rempli `value='abc'` (RA-03_expiry_create-07) |
| T14 | Effet de bord · expiry (D1) | — | non | `SELECT COUNT(*) FROM expiry WHERE name = 'Duree <unique>'` | `0` avant T15, `0` après |
| T15 | D1 | ACT-admin | oui | `curl -s -b "$JAR" --data-urlencode "expiry_create=Create" --data-urlencode "name=Duree <unique>" --data-urlencode "period=14" <url>/admin/expiry-create.php` | contient « Expiry created succesfuly. » et `expiry-edit.php?id=0'` (texte visible « ( id: 0 ) ») |
| T16 | Effet de bord · expiry (RA-03_expiry_create-01) | — | non | `SELECT COUNT(*) FROM expiry WHERE name = '45' AND period = '45'` | N avant T17, N + 1 après |
| T17 | RA-03_expiry_create-01 | ACT-admin | oui | `curl -s -b "$JAR" --data-urlencode "expiry_create=Create" --data-urlencode "name=45" --data-urlencode "period=45" <url>/admin/expiry-create.php` | contient « Expiry created succesfuly. » avec un identifiant différent de 0 |
| T18 | R7 | — | non | `SELECT e.name FROM expiry e ORDER BY e.order DESC, e.id DESC LIMIT 1` | `45` après T17 |
| T19 | Effet de bord · expiry (D2) | — | non | `SELECT GROUP_CONCAT(CONCAT(e.id, ':', e.order) ORDER BY e.id) FROM expiry e` | même valeur avant et après T20 |
| T20 | RA-06_expiry_reorder-01 | ACT-admin | oui | `curl -s -b "$JAR" -o /dev/null -w '%{http_code}' '<url>/admin/expiry-list.php?o=1&r=1&t=1'` | `200`, puis T19 inchangé (Down sans effet) |
| T21 | RA-04_expiry_edit-02 | ACT-admin | non | `curl -s -b "$JAR" '<url>/admin/expiry-edit.php?id=999999'` | contient « Expiry not exist. » et `name='expiry_get'` |
| T22 | D3 | ACT-admin | non | `curl -s -b "$JAR" <url>/admin/expiry-edit.php` | contient « ( id: 0 ) » et `value='1 week'` |
| T23 | RA-04_expiry_edit-07 | ACT-admin | oui | `curl -s -b "$JAR" --data-urlencode "id=" --data-urlencode "expiry_edit=Modify" --data-urlencode "name=Zz" --data-urlencode "period=3" <url>/admin/expiry-edit.php` | contient « Expiry modified succesfuly. » |
| T24 | Effet de bord · expiry (D3) | — | non | `SELECT COUNT(*) FROM expiry WHERE name = 'Zz'` | `0` après T23 |
| T25 | RA-04_expiry_edit-03 | ACT-admin | non | `curl -s -b "$JAR" --data-urlencode "id=1" --data-urlencode "expiry_edit=Modify" --data-urlencode "name=" --data-urlencode "period=7" <url>/admin/expiry-edit.php` | contient « The name field is required ! » |
| T26 | RA-04_expiry_edit-04 | ACT-admin | non | `curl -s -b "$JAR" --data-urlencode "id=1" --data-urlencode "expiry_edit=Modify" --data-urlencode "name=1'week" --data-urlencode "period=7" <url>/admin/expiry-edit.php` | contient « Invalid name! » |
| T27 | RA-04_expiry_edit-05 | ACT-admin | oui | `curl -s -b "$JAR" --data-urlencode "id=1" --data-urlencode "expiry_edit=Modify" --data-urlencode "name=1-week" --data-urlencode "period=0" <url>/admin/expiry-edit.php` | contient « Expiry modified succesfuly. » |
| T28 | D4 | — | non | `SELECT CONCAT(name, '/', period) FROM expiry WHERE id = 1` | `1-week/0` après T27 |
| T29 | RA-04_expiry_edit-06 | ACT-admin | oui | `curl -s -b "$JAR" --data-urlencode "id=1" --data-urlencode "expiry_edit=Modify" --data-urlencode "name=abcdefghijklmnopqrstuvwxy" --data-urlencode "period=1000" <url>/admin/expiry-edit.php` | contient « Expiry modified succesfuly. » |
| T30 | D5 | — | non | `SELECT CONCAT(name, '/', period) FROM expiry WHERE id = 1` | `abcdefghijklmnopqrst/1000` après T29 |
| T31 | RA-04_expiry_edit-01 | ACT-admin | oui | `curl -s -b "$JAR" --data-urlencode "id=1" --data-urlencode "expiry_edit=Modify" --data-urlencode "name=1 week" --data-urlencode "period=7" <url>/admin/expiry-edit.php` | contient « Expiry modified succesfuly. » |
| T32 | Effet de bord · expiry (RA-04_expiry_edit-01) | — | non | `SELECT CONCAT(name, '/', period) FROM expiry WHERE id = 1` | `1 week/7` après T31 |
| T33 | Effet de bord · expiry (préalable à T34) | — | non | `SELECT MAX(id) FROM expiry WHERE name = '45'` | `2` (sinon T34 et T35 : non testés, pour ne pas supprimer une autre durée) |
| T34 | RA-05_expiry_delete-01 | ACT-admin | oui | `curl -s -b "$JAR" '<url>/admin/expiry-list.php?d=2&t=1'` | 200 ; la ligne « 45 » n'apparaît plus, aucun message de succès |
| T35 | Effet de bord · expiry (RA-05_expiry_delete-01) | — | non | `SELECT COUNT(*) FROM expiry WHERE id = 2` | `0` après T34 |
| T36 | RA-05_expiry_delete-03 | ACT-admin | oui | `curl -s -b "$JAR" -o /dev/null -w '%{http_code}' '<url>/admin/expiry-list.php?d=999999&t=1'` | `200`, puis T37 inchangé |
| T37 | Effet de bord · expiry (RA-05_expiry_delete-03) | — | non | `SELECT COUNT(*) FROM expiry` | même valeur avant et après T36 |
| T38 | RA-05_expiry_delete-06 | ACT-member | non | `curl -s -b "$JAR" -o /dev/null -w '%{http_code}' '<url>/admin/expiry-list.php?d=999999&t=1'` | `302` |
| T39 | RA-06_expiry_reorder-03 | visiteur | non | `curl -s -o /dev/null -w '%{http_code}' '<url>/admin/expiry-list.php?o=1&r=1&t=1'` | `302` |
| T40 | R13 (préalable à T41) | — | non | `SELECT MIN(id) FROM ad` | un identifiant > 0, noté `<ad>` (sinon T41 : non testé) |
| T41 | R13 · option fixe « 0 » de la prolongation en administration | ACT-admin | non | `curl -s -b "$JAR" '<url>/admin/ad-edit.php?id=<ad>' \| grep -A2 "<select name='extend'>"` | la première option est `<option value='0'>0</option>`, suivie des durées (dont `value='7'` « 1 week ») |

Relus, non testés ici :
- RA-01_expiry_options-02, RA-05_expiry_delete-04 et l'état `duree-liste-vide` : supposent une table `expiry` vide, donc la suppression de la durée d'exemple.
- RA-01_expiry_options-03 et RA-01_expiry_options-05 : relèvent du dépôt et de la prolongation d'annonce (module `11_ads`, lien secret reçu par e-mail).
- RA-02_expiry_list-02 : suppose plus de 10 durées.
- RA-05_expiry_delete-02, RA-04_expiry_edit-08 : confirmation JavaScript, couverte par les scénarios d'écran seulement pour le bouton Reset (non joué).
- D6, D7, D8, D9 : relus dans le code (réflexion HTML, absence de jeton, concurrence, version de PCRE), hors de cette procédure.
