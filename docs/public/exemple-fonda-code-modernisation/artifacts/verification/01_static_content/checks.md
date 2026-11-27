# Tests de 01_static_content

Connexion (administration et membre, même formulaire : `User::login()` ouvre la session quel que soit le compte, `admin/index.php:14-36`) :
`curl -s -o /dev/null -c "$JAR" --data-urlencode "username=$RECODE_ROLE_<ROLE>_USER" --data-urlencode "password=$RECODE_ROLE_<ROLE>_PASSWORD" --data-urlencode "login=Login" <url>/admin/index.php`
(`<ROLE>` = `ADMIN` pour `ACT-admin`, `MEMBER` pour `ACT-member`.)

Préalables :
- Données d'exemple chargées (`db-sample.sql` : contenus 7 « Terms of Use » et 8 « Privacy Policy »), comme le fait `docker-compose.yml`.
- `<unique>` : 12 caractères alphanumériques au plus (les titres de test doivent rester sous 20 caractères, `admin/static-content-create.php:31`).
- `<id>` : la valeur lue par T25 (plus petit identifiant de slug `t<unique>`), reportée par la session dans T26, T29, T30, T31, T34 à T37. `<id2>` : la valeur lue par T40.
- Ordre de jeu : celui du tableau (T21 avant T22, T22 avant T23, etc.).
- Hors de cette procédure : l'effet sur les e-mails (D3, D4, RA-01_content_lookup-04, RA-07_admin_edit-08, RA-07_admin_edit-09) — relu, non testé.

| ID | Point de l'analyse | Rôle | Écrit | Commande | Attendu |
|---|---|---|---|---|---|
| T01 | RA-02_public_page-01 | visiteur | non | `curl -s -G --data-urlencode "slug=terms-of-use" <url>/static-content.php` | contient « Term of Use » et `<br />` |
| T02 | RA-02_public_page-03 | visiteur | non | `curl -s -w '\nHTTP %{http_code}' -G --data-urlencode "slug=absent-xyz-0" <url>/static-content.php` | `HTTP 200` ; le bloc `<div id="static">` ne contient que des blancs |
| T03 | RA-02_public_page-04 | visiteur | non | `curl -s -G --data-urlencode "slug=abuse-report" <url>/static-content.php` | contient « Abuse report: », `$adid` et `$report` |
| T04 | RA-03_footer_links-01 | visiteur | non | `curl -s <url>/ad-list.php` | contient `static-content.php?slug=terms-of-use'>Terms of Use</a>` puis `static-content.php?slug=privacy-policy'>Privacy Policy</a>` |
| T05 | RA-03_footer_links-02 | visiteur | non | `curl -s <url>/region-list.php` | ne contient aucun de `slug=ad-activation-email`, `slug=abuse-report`, `slug=user-registration-email` |
| T06 | RA-04_admin_list-05 | visiteur | non | `curl -s -o /dev/null -w '%{http_code} %{redirect_url}' <url>/admin/static-content-list.php` | `302 …/admin/index.php` |
| T07 | RA-04_admin_list-05 | ACT-member | non | `curl -s -b "$JAR" -o /dev/null -w '%{http_code} %{redirect_url}' <url>/admin/static-content-list.php` | `302 …/admin/index.php` |
| T08 | RA-04_admin_list-01, RA-04_admin_list-02 | ACT-admin | non | `curl -s -b "$JAR" <url>/admin/static-content-list.php` | contient « Operations », `static-content-edit.php?id=1`, `?d=7&t=` ; ne contient pas `?d=1&t=` ni `?d=6&t=` |
| T09 | RA-06_admin_create-07 | visiteur | non | `curl -s -o /dev/null -w '%{http_code} %{redirect_url}' <url>/admin/static-content-create.php` | `302 …/admin/index.php` |
| T10 | RA-06_admin_create-07 | ACT-member | non | `curl -s -b "$JAR" -o /dev/null -w '%{http_code} %{redirect_url}' <url>/admin/static-content-create.php` | `302 …/admin/index.php` |
| T11 | RA-07_admin_edit-10 | visiteur | non | `curl -s -o /dev/null -w '%{http_code} %{redirect_url}' -G --data-urlencode "id=7" <url>/admin/static-content-edit.php` | `302 …/admin/index.php` |
| T12 | RA-07_admin_edit-10 | ACT-member | non | `curl -s -b "$JAR" -o /dev/null -w '%{http_code} %{redirect_url}' -G --data-urlencode "id=7" <url>/admin/static-content-edit.php` | `302 …/admin/index.php` |
| T13 | RA-06_admin_create-07 | visiteur | oui | `curl -s -o /dev/null -w '%{http_code}' --data-urlencode "title=V <unique>" --data-urlencode "slug=v<unique>" --data-urlencode "content=x" --data-urlencode "static_create=Create" <url>/admin/static-content-create.php` | `302` |
| T14 | Effet de bord · static-content (T13) | — | non | `` SELECT COUNT(*) FROM `static-content` WHERE slug = 'v<unique>' `` | `0` après T13 |
| T15 | RA-06_admin_create-02 | ACT-admin | non | `curl -s -b "$JAR" --data-urlencode "title=" --data-urlencode "slug=" --data-urlencode "content=" --data-urlencode "static_create=Create" <url>/admin/static-content-create.php` | contient « The title field is required ! » et « The slug field is required ! » |
| T16 | RA-06_admin_create-03 | ACT-admin | non | `curl -s -b "$JAR" --data-urlencode "title=Bad-title" --data-urlencode "slug=bad-title" --data-urlencode "content=x" --data-urlencode "static_create=Create" <url>/admin/static-content-create.php` | contient « Invalid title! » ; ne contient pas « created succesfuly » |
| T17 | RA-06_admin_create-03 | ACT-admin | non | `curl -s -b "$JAR" --data-urlencode "title=abcdefghijklmnopqrstu" --data-urlencode "slug=long-title" --data-urlencode "content=x" --data-urlencode "static_create=Create" <url>/admin/static-content-create.php` | contient « Invalid title! » (titre de 21 caractères) |
| T18 | RA-06_admin_create-04 | ACT-admin | non | `curl -s -b "$JAR" --data-urlencode "title=Ok title" --data-urlencode "slug=bad slug" --data-urlencode "content=x" --data-urlencode "static_create=Create" <url>/admin/static-content-create.php` | contient « Invalid slug! » ; ne contient pas « Invalid title! » |
| T19 | RA-06_admin_create-08, RA-06_admin_create-09 | ACT-admin | non | `curl -s -b "$JAR" --data-urlencode "title=Hello World" --data-urlencode "slug=" --data-urlencode "content=Corps saisi" --data-urlencode "static_slug_generate=Generate" <url>/admin/static-content-create.php` | contient `value='hello-world'`, `value='Hello World'`, `<ul class='errors'></ul>` et `name='content'></textarea>` ; ne contient pas « Corps saisi » |
| T20 | RA-06_admin_create-10 | ACT-admin | non | `curl -s -b "$JAR" --data-urlencode "title=" --data-urlencode "static_slug_generate=Generate" <url>/admin/static-content-create.php` | contient « Invalid title! » |
| T41 | RA-06_admin_create-11 | ACT-admin | non | `curl -s -b "$JAR" --data-urlencode "title=Hello-World and a long title" --data-urlencode "static_slug_generate=Generate" <url>/admin/static-content-create.php` | contient `value='hello-world-and-a-long-title'` ; ne contient pas « Invalid title! » |
| T21 | Effet de bord · static-content (création) | — | non | `` SELECT COUNT(*) FROM `static-content` WHERE slug = 't<unique>' `` | `0` avant T22, `1` après T22, `2` après T23 |
| T22 | RA-06_admin_create-01 | ACT-admin | oui | `curl -s -b "$JAR" --data-urlencode "title=Test <unique>" --data-urlencode "slug=t<unique>" --data-urlencode "content=Premier <unique>" --data-urlencode "static_create=Create" <url>/admin/static-content-create.php` | contient « Static Content created succesfuly. » et `static-content-edit.php?id=` ; ne contient pas `value='Test <unique>'` |
| T23 | RA-06_admin_create-06, RA-06_admin_create-05 | ACT-admin | oui | `curl -s -b "$JAR" --data-urlencode "title=Double <unique>" --data-urlencode "slug=t<unique>" --data-urlencode "content=" --data-urlencode "static_create=Create" <url>/admin/static-content-create.php` | contient « Static Content created succesfuly. » |
| T24 | RA-01_content_lookup-01, RA-01_content_lookup-03 | visiteur | non | `curl -s -G --data-urlencode "slug=t<unique>" <url>/static-content.php` | contient « Premier <unique> » ; le pied de page contient deux fois `slug=t<unique>'` (RA-03_footer_links-03, RA-03_footer_links-04) |
| T25 | Effet de bord · static-content (lecture de `<id>`) | — | non | `` SELECT MIN(id) FROM `static-content` WHERE slug = 't<unique>' `` | un entier supérieur à 8, noté `<id>` |
| T26 | RA-07_admin_edit-01 | ACT-admin | non | `curl -s -b "$JAR" -G --data-urlencode "id=<id>" <url>/admin/static-content-edit.php` | contient `( id: <id> )`, `value='Test <unique>'`, `value='t<unique>'` et « Premier <unique> » |
| T27 | RA-07_admin_edit-05 | ACT-admin | non | `curl -s -b "$JAR" <url>/admin/static-content-edit.php` | contient `( id: 0 )` et `value='Ad activation email'` |
| T28 | RA-07_admin_edit-04 | ACT-admin | non | `curl -s -b "$JAR" -G --data-urlencode "id=999999" <url>/admin/static-content-edit.php` | contient « Static Content not exist. » et `name='id' id='id'` |
| T29 | RA-07_admin_edit-03 | ACT-admin | non | `curl -s -b "$JAR" --data-urlencode "id=<id>" --data-urlencode "title=" --data-urlencode "slug=" --data-urlencode "content=x" --data-urlencode "static_edit=Modify" <url>/admin/static-content-edit.php` | contient « The title field is required ! » et « The slug field is required ! » |
| T30 | RA-07_admin_edit-02 | ACT-admin | oui | `curl -s -b "$JAR" --data-urlencode "id=<id>" --data-urlencode "title=Modif <unique>" --data-urlencode "slug=t<unique>" --data-urlencode "content=Modifie <unique>" --data-urlencode "static_edit=Modify" <url>/admin/static-content-edit.php` | contient « Static Content modified succesfuly. » et `value='Modif <unique>'` |
| T31 | Effet de bord · static-content (modification) | — | non | `` SELECT COUNT(*) FROM `static-content` WHERE id = <id> AND title = 'Modif <unique>' AND content = 'Modifie <unique>' `` | `0` avant T30, `1` après |
| T32 | RA-07_admin_edit-06 | ACT-admin | oui | `curl -s -b "$JAR" --data-urlencode "id=" --data-urlencode "title=Faux <unique>" --data-urlencode "slug=f<unique>" --data-urlencode "content=x" --data-urlencode "static_edit=Modify" <url>/admin/static-content-edit.php` | contient « Static Content modified succesfuly. » |
| T33 | Effet de bord · static-content (D1) | — | non | `` SELECT COUNT(*) FROM `static-content` WHERE title = 'Faux <unique>' OR slug = 'f<unique>' `` | `0` après T32 |
| T34 | RA-05_admin_delete-04 | visiteur | oui | `curl -s -o /dev/null -w '%{http_code}' -G --data-urlencode "d=<id>" <url>/admin/static-content-list.php` | `302` |
| T35 | Effet de bord · static-content (suppression) | — | non | `` SELECT COUNT(*) FROM `static-content` WHERE id = <id> `` | `1` après T34, `0` après T36 |
| T36 | RA-05_admin_delete-01, RA-05_admin_delete-03 | ACT-admin | oui | `curl -s -b "$JAR" -o /dev/null -w '%{http_code}' -G --data-urlencode "d=<id>" <url>/admin/static-content-list.php` | `200` (simple GET, sans jeton) |
| T37 | RA-05_admin_delete-05 | visiteur | non | `curl -s -G --data-urlencode "slug=t<unique>" <url>/static-content.php` | ne contient plus « Modifie <unique> » ; le pied de page contient encore une fois `slug=t<unique>'` (le doublon de T23) |
| T38 | RA-05_admin_delete-02 | ACT-admin | oui | `curl -s -b "$JAR" -o /dev/null -w '%{http_code}' -G --data-urlencode "d=1" <url>/admin/static-content-list.php` | `200` |
| T39 | Effet de bord · static-content (R7) | — | non | `` SELECT COUNT(*) FROM `static-content` WHERE id = 1 AND slug = 'ad-activation-email' `` | `1` avant et après T38 |
| T40 | Effet de bord · static-content (lecture de `<id2>`) | — | non | `` SELECT MAX(id) FROM `static-content` WHERE slug = 't<unique>' `` | un entier, noté `<id2>` (le doublon de T23) |
| T42 | RA-05_admin_delete-01 (nettoyage du doublon) | ACT-admin | oui | `curl -s -b "$JAR" -o /dev/null -w '%{http_code}' -G --data-urlencode "d=<id2>" <url>/admin/static-content-list.php` | `200` ; T21 rejouée donne alors `0` |
| T43 | RA-04_admin_list-06, D10 | ACT-admin | non | `curl -s -b "$JAR" <url>/admin/static-content-create.php` | contient `href='static content-content-create.php'` |
| T44 | RA-04_admin_list-06, D10 | ACT-admin | non | `curl -s -b "$JAR" -G --data-urlencode "id=7" <url>/admin/static-content-edit.php` | contient `href='static content-content-edit.php'` |

- T38 vise un modèle d'e-mail : si l'analyse avait tort (R7), il supprimerait le modèle n° 1. La protection est lue dans `admin/static-content-list.php:22` (`if ($d > 6)`) ; la session peut écarter ce test si elle ne veut pas courir ce risque (`non testé`).
- Le contenu de T22 (slug `t<unique>`) est supprimé par T36 et son doublon par T42 : la base revient à son état initial.
