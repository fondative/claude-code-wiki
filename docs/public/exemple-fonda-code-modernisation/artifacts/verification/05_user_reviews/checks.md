# Tests de 05_user_reviews

Connexion `ACT-admin` : `curl -s -c "$JAR" -o /dev/null --data-urlencode "login=Login" --data-urlencode "username=$RECODE_ROLE_ADMIN_USER" --data-urlencode "password=$RECODE_ROLE_ADMIN_PASSWORD" <url>/admin/index.php`

Connexion `ACT-member` : `curl -s -c "$JAR" -o /dev/null --data-urlencode "login=Login" --data-urlencode "username=$RECODE_ROLE_MEMBER_USER" --data-urlencode "password=$RECODE_ROLE_MEMBER_PASSWORD" <url>/admin/index.php`
(`User::login()` ouvre la session quel que soit le compte, `admin/index.php:14-36` ; la redirection qui suit ne concerne pas les tests.)

Préalables :
- Données d'exemple chargées (`db-sample.sql` : administrateur n° 1 actif, membre n° 2 actif ; aucune ligne `user_review`), comme le fait `docker-compose.yml`.
- Le compte `ACT-member` n'est **pas** le compte n° 1 (T12 le vérifie : `membre`) : il évalue l'administrateur n° 1.
- `<unique>` : alphanumérique (lettres et chiffres seulement), le même pour tout le passage.
- `<rid>` : valeur lue par T36 ; `<eid>` : valeur lue par T44 ; `<did>` : valeur lue par T49 — reportées par la session dans les tests qui les citent.
- Ordre de jeu : celui des identifiants (les requêtes SQL encadrent les tests qu'elles citent ; T22 et T23 après T11-T17 ; T52 après T42 et T50 ; T57 après T11 ; T59 et T60 après T36 et avant T50).

| ID | Point de l'analyse | Rôle | Écrit | Commande | Attendu |
|---|---|---|---|---|---|
| T01 | RA-01_user_review_create-09 | visiteur | non | `curl -s '<url>/user-review.php?id=1'` | 200 ; contient « Please log in to use this function », ne contient pas « Rate this User » |
| T02 | Effet de bord · user_review (RA-01_user_review_create-09) | — | non | `SELECT COUNT(*) FROM user_review WHERE comment = 'v<unique>'` | `0` avant T03, `0` après |
| T03 | R1 | visiteur | oui | `curl -s --data-urlencode "id=1" --data-urlencode "rate=3" --data-urlencode "comment=v<unique>" --data-urlencode "send=Send" '<url>/user-review.php?id=1'` | contient « Please log in to use this function », pas « Your succesfuly reviewed » |
| T04 | RA-01_user_review_create-11 | visiteur | non | `curl -s '<url>/user-review.php?id=999999'` | contient « Please log in to use this function », ne contient pas « The requested User is not exist or inactive. » |
| T05 | Écrans · avis-membre-defaut | ACT-member | non | `curl -s -b "$JAR" '<url>/user-review.php?id=1'` | contient « Rate this User », « Your rate » et `name="send"` |
| T06 | RA-01_user_review_create-06 | ACT-member | non | `curl -s -b "$JAR" --data-urlencode "id=1" --data-urlencode "comment=" --data-urlencode "send=Send" '<url>/user-review.php?id=1'` | contient « Please correct the following errors » et « Please provide a valid rate. » |
| T07 | RA-01_user_review_create-06 | ACT-member | non | `curl -s -b "$JAR" --data-urlencode "id=1" --data-urlencode "rate=6" --data-urlencode "comment=" --data-urlencode "send=Send" '<url>/user-review.php?id=1'` | contient « Please provide a valid rate. » |
| T08 | RA-01_user_review_create-07 | ACT-member | non | `curl -s -b "$JAR" --data-urlencode "id=1" --data-urlencode "rate=3" --data-urlencode "comment=aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa" --data-urlencode "send=Send" '<url>/user-review.php?id=1'` | contient « The comment can't be more than 200 character long. » et le commentaire saisi dans le `textarea`, pas « Your succesfuly reviewed » |
| T09 | RA-01_user_review_create-08 | ACT-member | non | `curl -s -b "$JAR" --data-urlencode "id=1" --data-urlencode "comment=aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa" --data-urlencode "send=Send" '<url>/user-review.php?id=1'` | contient « Please provide a valid rate. » et « The comment can't be more than 200 character long. » |
| T10 | Effet de bord · user_review (RA-01_user_review_create-01) | — | non | `SELECT COUNT(*) FROM user_review WHERE comment = 'm<unique>'` | `0` avant T11, `1` après T11, `2` après T13 |
| T11 | RA-01_user_review_create-01 | ACT-member | oui | `curl -s -b "$JAR" --data-urlencode "id=1" --data-urlencode "rate=4" --data-urlencode "comment=m<unique>" --data-urlencode "send=Send" '<url>/user-review.php?id=1'` | contient « Your succesfuly reviewed the User. » et « Back to the User's profile », et encore « Rate this User » (RA-01_user_review_create-04) |
| T12 | R5 | — | non | `SELECT CONCAT(reviewed_user, '/', rate, '/', IF(user_id > 1, 'membre', 'autre')) FROM user_review WHERE comment = 'm<unique>' ORDER BY id LIMIT 1` | `1/4/membre` après T11 |
| T13 | RA-01_user_review_create-05 | ACT-member | oui | `curl -s -b "$JAR" --data-urlencode "id=1" --data-urlencode "rate=2" --data-urlencode "comment=m<unique>" --data-urlencode "send=Send" '<url>/user-review.php?id=1'` | contient « Your succesfuly reviewed the User. », puis T10 lit `2` (D2) |
| T14 | RA-01_user_review_create-03 | ACT-member | oui | `curl -s -b "$JAR" --data-urlencode "id=1" --data-urlencode "rate=5" -d "comment=%3Cb%3Et<unique>%3C%2Fb%3E" --data-urlencode "send=Send" '<url>/user-review.php?id=1'` | contient « Your succesfuly reviewed the User. » |
| T15 | Effet de bord · user_review (RA-01_user_review_create-03) | — | non | `SELECT COUNT(*) FROM user_review WHERE comment = 't<unique>'` | `1` après T14 |
| T16 | Effet de bord · user_review (RA-01_user_review_create-02) | — | non | `SELECT COUNT(*) FROM user_review WHERE reviewed_user = 1 AND comment = ''` | N avant T17, N + 1 après |
| T17 | RA-01_user_review_create-02 | ACT-member | oui | `curl -s -b "$JAR" --data-urlencode "id=1" --data-urlencode "rate=5" --data-urlencode "comment=" --data-urlencode "send=Send" '<url>/user-review.php?id=1'` | contient « Your succesfuly reviewed the User. » |
| T18 | RA-01_user_review_create-10 | ACT-member | non | `curl -s -b "$JAR" '<url>/user-review.php?id=999999'` | contient « The requested User is not exist or inactive. » et « Rate this User » (D7) |
| T19 | RA-01_user_review_create-12 | ACT-admin | non | `curl -s -b "$JAR" '<url>/user-review.php?id=1'` | contient « You can't review yourself. » et « Go back », ne contient pas « Rate this User » |
| T20 | Effet de bord · user_review (D1) | — | non | `SELECT COUNT(*) FROM user_review WHERE reviewed_user = 1 AND user_id = 1 AND comment = 's<unique>'` | `0` avant T21, `1` après |
| T21 | RA-01_user_review_create-13 | ACT-admin | oui | `curl -s -b "$JAR" --data-urlencode "id=1" --data-urlencode "rate=2" --data-urlencode "comment=s<unique>" --data-urlencode "send=Send" '<url>/user-review.php?id=1'` | contient « You can't review yourself. », pas « Your succesfuly reviewed », puis T20 lit `1` |
| T22 | RA-02_user_review_display-01 | visiteur | non | `curl -s '<url>/user-view.php?id=1'` | contient « Reviews: », « Rate: 4 from 5 by », « m<unique> », « t<unique> » sans `<b>`, et « Review this user » (RA-02_user_review_display-06) |
| T23 | RA-02_user_review_display-02 (préalable) | — | non | `SELECT GROUP_CONCAT(rate ORDER BY id DESC) FROM user_review WHERE comment = 'm<unique>'` | `2,4` : la page de T22 montre « Rate: 2 » avant « Rate: 4 » pour les deux avis `m<unique>` |
| T24 | RA-02_user_review_display-03 (préalable) | — | non | `SELECT COUNT(*) FROM user_review WHERE reviewed_user = 2` | `0` (sinon T25 : non testé) |
| T25 | RA-02_user_review_display-03 | visiteur | non | `curl -s '<url>/user-view.php?id=2'` | contient « Reviews: » et « No reviews yet. » |
| T26 | RA-02_user_review_display-04 | visiteur | non | `curl -s '<url>/user-view.php?id=999999'` | contient « The requested user is inactive or not exist. », ne contient pas « Reviews: » |
| T27 | RA-03_user_review_admin_list-06 | visiteur | non | `curl -s -o /dev/null -w '%{http_code} %{redirect_url}' <url>/admin/user_review-list.php` | `302`, redirection vers `…/admin/index.php` |
| T28 | Contrôle d'accès · page Create | visiteur | non | `curl -s -o /dev/null -w '%{http_code}' <url>/admin/user_review-create.php` | `302` |
| T29 | RA-04_user_review_admin_edit-10 | visiteur | non | `curl -s -o /dev/null -w '%{http_code}' '<url>/admin/user_review-edit.php?id=1'` | `302` |
| T30 | RA-03_user_review_admin_list-07 | ACT-member | non | `curl -s -b "$JAR" -o /dev/null -w '%{http_code}' <url>/admin/user_review-list.php` | `302` |
| T31 | RA-03_user_review_admin_list-07 | ACT-member | non | `curl -s -b "$JAR" -o /dev/null -w '%{http_code}' <url>/admin/user_review-create.php` | `302` |
| T32 | RA-04_user_review_admin_edit-10 | ACT-member | non | `curl -s -b "$JAR" -o /dev/null -w '%{http_code}' '<url>/admin/user_review-edit.php?id=1'` | `302` |
| T33 | RA-03_user_review_admin_list-01 | ACT-admin | non | `curl -s -b "$JAR" <url>/admin/user_review-list.php` | 200 ; contient « reviewed user », « User id », « Rate », « Operations », `user_review-edit.php?id=`, « Delete » et `user-edit.php?id=1` |
| T34 | RA-03_user_review_admin_list-04 | ACT-admin | non | `curl -s -b "$JAR" <url>/admin/user_review-list.php` | ne contient pas « m<unique> » (commentaire absent de la liste) |
| T35 | RA-03_user_review_admin_list-05 | ACT-admin | non | `curl -s -b "$JAR" <url>/admin/user_review-create.php` | 200 ; contient « Create user review on the frontend. », pas de `<form` |
| T36 | Effet de bord · user_review (préalable à T37-T45) | — | non | `SELECT MAX(id) FROM user_review WHERE comment = 'm<unique>'` | un identifiant > 0, noté `<rid>` |
| T37 | RA-04_user_review_admin_edit-02 | ACT-admin | non | `curl -s -b "$JAR" '<url>/admin/user_review-edit.php?id=<rid>'` | contient « Edit UserReview », « ( id: <rid>) », « m<unique> » dans le `textarea`, `name='adreview_edit'` et « Reviewed user » |
| T38 | RA-04_user_review_admin_edit-08 | ACT-admin | non | `curl -s -b "$JAR" '<url>/admin/user_review-edit.php?id=999999'` | contient « UserReview not exist. » et `name="adreview_get"` |
| T39 | RA-04_user_review_admin_edit-03 | ACT-admin | non | `curl -s -b "$JAR" --data-urlencode "id=<rid>" --data-urlencode "adreview_edit=Modify" --data-urlencode "rate=4" --data-urlencode "comment= " <url>/admin/user_review-edit.php` | contient « The comment field is required! », pas « modified succesfuly » |
| T40 | RA-04_user_review_admin_edit-05 | ACT-admin | non | `curl -s -b "$JAR" --data-urlencode "id=<rid>" --data-urlencode "adreview_edit=Modify" --data-urlencode "rate=0" --data-urlencode "comment=x" <url>/admin/user_review-edit.php` | contient « Please provide a valid rate. » |
| T41 | RA-04_user_review_admin_edit-04 | ACT-admin | non | `curl -s -b "$JAR" --data-urlencode "id=<rid>" --data-urlencode "adreview_edit=Modify" --data-urlencode "rate=4" --data-urlencode "comment=bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb" <url>/admin/user_review-edit.php` | contient « The comment must be no more than 500 character long. » |
| T42 | RA-04_user_review_admin_edit-01 | ACT-admin | oui | `curl -s -b "$JAR" --data-urlencode "id=<rid>" --data-urlencode "adreview_edit=Modify" --data-urlencode "rate=2" --data-urlencode "comment=e<unique>" <url>/admin/user_review-edit.php` | contient « User review modified succesfuly. » |
| T43 | Effet de bord · user_review (RA-04_user_review_admin_edit-01) | — | non | `SELECT CONCAT(reviewed_user, '/', rate, '/', comment) FROM user_review WHERE id = <rid>` | `1/2/e<unique>` après T42 (membre évalué inchangé) |
| T44 | RA-04_user_review_admin_edit-06 (préalable) | — | non | `SELECT MAX(id) FROM user_review WHERE reviewed_user = 1 AND comment = ''` | un identifiant > 0 (créé par T17), noté `<eid>` |
| T45 | RA-04_user_review_admin_edit-06 | ACT-admin | non | `curl -s -b "$JAR" --data-urlencode "id=<eid>" --data-urlencode "adreview_edit=Modify" --data-urlencode "rate=3" --data-urlencode "comment=" <url>/admin/user_review-edit.php` | contient « The comment field is required! » (D3) |
| T46 | D4 | ACT-admin | non | `curl -s -b "$JAR" <url>/admin/user_review-edit.php` | contient « ( id: 0) » et `name='adreview_edit'` |
| T47 | RA-04_user_review_admin_edit-09 | ACT-admin | oui | `curl -s -b "$JAR" --data-urlencode "id=" --data-urlencode "adreview_edit=Modify" --data-urlencode "rate=1" --data-urlencode "comment=z<unique>" <url>/admin/user_review-edit.php` | contient « User review modified succesfuly. » |
| T48 | Effet de bord · user_review (D4) | — | non | `SELECT COUNT(*) FROM user_review WHERE comment = 'z<unique>'` | `0` après T47 |
| T49 | Effet de bord · user_review (préalable à T50) | — | non | `SELECT MIN(id) FROM user_review WHERE comment = 'm<unique>'` | un identifiant > 0 différent de `<rid>`, noté `<did>` (sinon T50-T52 : non testés) |
| T50 | RA-05_user_review_admin_delete-01 | ACT-admin | oui | `curl -s -b "$JAR" '<url>/admin/user_review-list.php?d=<did>&t=1'` | 200 ; aucun message de succès ; contient « Operations » |
| T51 | Effet de bord · user_review (RA-05_user_review_admin_delete-01) | — | non | `SELECT COUNT(*) FROM user_review WHERE id = <did>` | `0` après T50 |
| T52 | RA-05_user_review_admin_delete-06 | visiteur | non | `curl -s '<url>/user-view.php?id=1'` | ne contient plus « m<unique> » ; contient « e<unique> » (modification de T42 visible) |
| T53 | Effet de bord · user_review (RA-05_user_review_admin_delete-03) | — | non | `SELECT COUNT(*) FROM user_review` | même valeur avant et après T54 |
| T54 | RA-05_user_review_admin_delete-03 | ACT-admin | oui | `curl -s -b "$JAR" -o /dev/null -w '%{http_code}' '<url>/admin/user_review-list.php?d=999999&t=1'` | `200`, puis T53 inchangé |
| T55 | RA-05_user_review_admin_delete-05 | ACT-member | non | `curl -s -b "$JAR" -o /dev/null -w '%{http_code}' '<url>/admin/user_review-list.php?d=<rid>&t=1'` | `302` |
| T56 | Effet de bord · user_review (RA-05_user_review_admin_delete-05) | — | non | `SELECT COUNT(*) FROM user_review WHERE id = <rid>` | `1` après T55 |
| T57 | Cas limites · Page de liste au-delà de la dernière | ACT-admin | non | `curl -s -b "$JAR" '<url>/admin/user_review-list.php?pageID=999'` | 200 ; contient `user_review-edit.php?` (dernière page remplie ; le lien porte aussi le `pageID` courant, `admin/include/common.php:207-214`), ne contient pas « No records. » |
| T58 | Cas limites · Champs absents de la requête (site) | ACT-member | non | `curl -s -b "$JAR" --data-urlencode "id=1" --data-urlencode "send=Send" '<url>/user-review.php?id=1'` | 200 ; contient « Please provide a valid rate. », ne contient ni « The comment can't be more than 200 character long. » ni « Undefined index » |
| T59 | Cas limites · Champs absents de la requête (administration) | ACT-admin | non | `curl -s -b "$JAR" --data-urlencode "id=<rid>" --data-urlencode "adreview_edit=Modify" <url>/admin/user_review-edit.php` | 200 ; contient « Please provide a valid rate. » et « The comment field is required! », ne contient ni « modified succesfuly » ni « Undefined index » |
| T60 | R16 | ACT-admin | non | `curl -s -b "$JAR" '<url>/admin/user_review-edit.php?id=<rid>'` | contient `name="reset"` et « Do you really want to reset the form? » |

Relus, non testés ici :
- RA-03_user_review_admin_list-02 (plus de 10 avis) et l'état `admin-avis-liste-vide` (aucun avis en base) : supposent un volume ou une base vide que les tests ne créent pas.
- RA-02_user_review_display-05 et D6 : supposent le bannissement ou la suppression d'un compte (module `10_users`, destructif).
- RA-04_user_review_admin_edit-07, RA-05_user_review_admin_delete-02 : confirmation JavaScript (`confirm()`), couverte par les scénarios d'écran seulement pour l'affichage.
- RA-05_user_review_admin_delete-04 et D5 : absence de jeton CSRF, relue dans le code ; RA-02_user_review_display-07 (absence de moyenne) : relue dans le code.
- D8, D9 : balisage et pré-remplissage, relus dans le code.
- Cas limites « Membre connecté mais inactif sur sa propre page d'avis » : suppose un compte de test inactif et ses identifiants, qu'aucun rôle de test ne fournit ; relu dans le code (`user-review.php:14`, `templates/user-review.php:14-25`).
- Nettoyage : les avis `m<unique>`, `t<unique>`, `e<unique>`, `s<unique>` et l'avis sans commentaire de T17 restent en base de test.
