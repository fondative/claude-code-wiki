# Tests de 08_responses

Connexion `ACT-admin` : `curl -s -c "$JAR" -o /dev/null --data-urlencode "login=Login" --data-urlencode "username=$RECODE_ROLE_ADMIN_USER" --data-urlencode "password=$RECODE_ROLE_ADMIN_PASSWORD" <url>/admin/index.php`

Connexion `ACT-member` : `curl -s -c "$JAR" -o /dev/null --data-urlencode "login=Login" --data-urlencode "username=$RECODE_ROLE_MEMBER_USER" --data-urlencode "password=$RECODE_ROLE_MEMBER_PASSWORD" <url>/user-login.php`

Préconditions : au moins une annonce active (`db-sample.sql` : annonce n° 1). T01 lit son identifiant, noté `<ad>`, remplacé par la session dans les commandes suivantes ; T22 lit l'identifiant de la réponse créée par T11, noté `<rid>`. Les tests se jouent **dans l'ordre des identifiants** (les requêtes SQL encadrent les tests qu'elles citent). `<unique>` : lettres et chiffres seulement. Les envois T11, T14, T16 et T17 envoient chacun un e-mail à l'adresse de l'annonce `<ad>` (captés par Mailpit en Docker). T41 supprime **une réponse quelconque** (vraisemblablement la plus ancienne, ex. la réponse d'exemple n° 1) : il se joue en dernier (après T42 à T44, en lecture seule, qui font exception à l'ordre des identifiants), sur un environnement de test seulement.

| ID | Point de l'analyse | Rôle | Écrit | Commande | Attendu |
|---|---|---|---|---|---|
| T01 | R1 (préalable) | — | non | `SELECT MIN(id) FROM ad WHERE active = 1` | un identifiant > 0, noté `<ad>` (sinon T03 à T17 : non testés) |
| T02 | RA-01_response_form-05 | visiteur | non | `curl -s '<url>/ad-respond.php?id=<ad>'` | 200 ; contient « Please log in to use this function », ne contient pas « Respond to this ad » |
| T03 | RA-01_response_form-06 | visiteur | non | `curl -s '<url>/ad-respond.php?id=999999'` | contient « Please log in to use this function », ne contient pas « The requested Ad is not exist or inactive! » |
| T04 | Effet de bord · response (RA-02_response_submit-11) | — | non | `SELECT COUNT(*) FROM response WHERE message = 'Visiteur <unique>'` | `0` avant T05, `0` après |
| T05 | RA-02_response_submit-11 | visiteur | oui | `curl -s --data-urlencode "id=<ad>" --data-urlencode "message=Visiteur <unique>" --data-urlencode "send=Send" '<url>/ad-respond.php?id=<ad>'` | contient « Please log in to use this function », ne contient pas « successfuly sent » |
| T06 | RA-01_response_form-01 | ACT-member | non | `curl -s -b "$JAR" '<url>/ad-respond.php?id=<ad>'` | contient « Respond to this ad », `name="id" type="hidden" value="<ad>"` et `href='ad.php?id=<ad>'` (Cancel) |
| T07 | RA-01_response_form-02 | ACT-member | non | `curl -s -b "$JAR" '<url>/ad-respond.php?id=999999'` | contient « The requested Ad is not exist or inactive! » |
| T08 | D9 | ACT-member | non | `curl -s -b "$JAR" '<url>/ad-respond.php?id=999999'` | contient aussi « Respond to this ad » et `name="id" type="hidden" value=""` |
| T09 | RA-02_response_submit-03 | ACT-member | non | `curl -s -b "$JAR" --data-urlencode "id=<ad>" --data-urlencode "message=" --data-urlencode "send=Send" '<url>/ad-respond.php?id=<ad>'` | contient « Please enter your message. » et « Please correct the following errors » |
| T10 | Effet de bord · response (RA-02_response_submit-01, D5) | — | non | `SELECT COUNT(*) FROM response WHERE message = 'Reponse <unique>'` | `0` avant T11, `1` après T11, `2` après T17 |
| T11 | RA-02_response_submit-01 | ACT-member | oui | `curl -s -b "$JAR" --data-urlencode "id=<ad>" --data-urlencode "message=Reponse <unique>" --data-urlencode "send=Send" '<url>/ad-respond.php?id=<ad>'` | contient « Your response has been successfuly sent! » et `href='ad.php?id=<ad>'>Back to the Ad` |
| T12 | R5 | — | non | `SELECT CONCAT(r.ad_id, '/', r.user_id > 1) FROM response r WHERE r.message = 'Reponse <unique>' ORDER BY r.id LIMIT 1` | `<ad>/1` (annonce `<ad>`, auteur = un compte membre, ni 0 ni l'administrateur) |
| T13 | RA-02_response_submit-04 | ACT-member | non | `curl -s -b "$JAR" --data-urlencode "id=<ad>" --data-urlencode "message=aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa" --data-urlencode "send=Send" '<url>/ad-respond.php?id=<ad>'` | contient « The message must be no more than 500 character long. » |
| T14 | RA-02_response_submit-05 (D6) | ACT-member | oui | `curl -s -b "$JAR" --data-urlencode "id=<ad>" --data-urlencode "message=     " --data-urlencode "send=Send" '<url>/ad-respond.php?id=<ad>'` | contient « Your response has been successfuly sent! » |
| T15 | Effet de bord · response (D6) | — | non | `SELECT COUNT(*) FROM response WHERE TRIM(message) = ''` | N avant T14, N + 1 après |
| T16 | RA-02_response_submit-06 (D7) | ACT-member | oui | `curl -s -b "$JAR" --data-urlencode "id=<ad>" --data-urlencode "message=Prix <unique> <100 euros" --data-urlencode "send=Send" '<url>/ad-respond.php?id=<ad>'` | contient « Your response has been successfuly sent! » |
| T17 | RA-02_response_submit-08 (D5) | ACT-member | oui | `curl -s -b "$JAR" --data-urlencode "id=<ad>" --data-urlencode "message=Reponse <unique>" --data-urlencode "send=Send" '<url>/ad-respond.php?id=<ad>'` | contient « Your response has been successfuly sent! », puis T10 lit `2` |
| T18 | D7 | — | non | `SELECT CONCAT('[', message, ']') FROM response WHERE message LIKE 'Prix <unique>%'` | `[Prix <unique> ]` (« <100 euros » supprimé) |
| T19 | RA-03_admin_response_list-04 | visiteur | non | `curl -s -o /dev/null -w '%{http_code} %{redirect_url}' <url>/admin/response-list.php` | `302`, redirection vers `…/admin/index.php` |
| T20 | RA-06_admin_response_create-02 | visiteur | non | `curl -s -o /dev/null -w '%{http_code}' <url>/admin/response-create.php` | `302` |
| T21 | Contrôle d'accès · modification | visiteur | non | `curl -s -o /dev/null -w '%{http_code}' '<url>/admin/response-edit.php?id=1'` | `302` |
| T22 | Effet de bord · response (préalable) | — | non | `SELECT MIN(id) FROM response WHERE message = 'Reponse <unique>'` | un identifiant > 0, noté `<rid>` (sinon T27 à T35 : non testés) |
| T23 | RA-03_admin_response_list-05 | ACT-member | non | `curl -s -b "$JAR" -o /dev/null -w '%{http_code} %{redirect_url}' <url>/admin/response-list.php` | `302`, redirection vers `…/admin/index.php` |
| T24 | RA-05_admin_response_edit-08 | ACT-member | non | `curl -s -b "$JAR" -o /dev/null -w '%{http_code}' '<url>/admin/response-edit.php?id=<rid>'` | `302` |
| T25 | RA-04_admin_response_delete-04 | ACT-member | non | `curl -s -b "$JAR" -o /dev/null -w '%{http_code}' '<url>/admin/response-list.php?d=<rid>&t=1'` | `302`, puis T26 lit `1` |
| T26 | Effet de bord · response (RA-04_admin_response_delete-04) | — | non | `SELECT COUNT(*) FROM response WHERE id = <rid>` | `1` après T25 |
| T27 | RA-03_admin_response_list-01 | ACT-admin | non | `curl -s -b "$JAR" <url>/admin/response-list.php` | 200 ; contient « Ad id », « User id », « Operations », `response-edit.php?id=` et `href='ad-edit.php?id=<ad>'` ; ne contient pas « Reponse <unique> » (message non affiché) |
| T28 | RA-06_admin_response_create-01 (D11) | ACT-admin | non | `curl -s -b "$JAR" <url>/admin/response-create.php` | contient « Create response on the frontend. », ne contient pas `<textarea` |
| T29 | RA-05_admin_response_edit-05 | ACT-admin | non | `curl -s -b "$JAR" '<url>/admin/response-edit.php?id=999999'` | contient « Response not exist. » et `name="response_get"` |
| T30 | RA-05_admin_response_edit-06 | ACT-admin | non | `curl -s -b "$JAR" <url>/admin/response-edit.php` | contient `name="response_get"`, ne contient pas « Response not exist. » |
| T31 | RA-05_admin_response_edit-02 | ACT-admin | non | `curl -s -b "$JAR" '<url>/admin/response-edit.php?id=<rid>'` | contient « ( id: <rid> ) », `Reponse <unique></textarea>` et `href='ad-edit.php?id=<ad>'` |
| T32 | RA-05_admin_response_edit-03 | ACT-admin | non | `curl -s -b "$JAR" --data-urlencode "id=<rid>" --data-urlencode "response_edit=Modify" --data-urlencode "message=   " '<url>/admin/response-edit.php?id=<rid>'` | contient « The message field is required! » |
| T33 | RA-05_admin_response_edit-04 | ACT-admin | non | `curl -s -b "$JAR" --data-urlencode "id=<rid>" --data-urlencode "response_edit=Modify" --data-urlencode "message=aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa" '<url>/admin/response-edit.php?id=<rid>'` | contient « The message must be no more than 500 character long. » |
| T34 | RA-05_admin_response_edit-01 | ACT-admin | oui | `curl -s -b "$JAR" --data-urlencode "id=<rid>" --data-urlencode "response_edit=Modify" --data-urlencode "message=  Modifiee <unique>  " '<url>/admin/response-edit.php?id=<rid>'` | contient « Response modified succesfuly. » |
| T35 | Effet de bord · response (R12) | — | non | `SELECT CONCAT('[', message, ']') FROM response WHERE id = <rid>` | `[Modifiee <unique>]` (espaces de bord retirés) après T34 |
| T36 | RA-04_admin_response_delete-01 | ACT-admin | oui | `curl -s -b "$JAR" -o /dev/null -w '%{http_code}' '<url>/admin/response-list.php?d=<rid>&t=1'` | `200`, puis T37 lit `0` |
| T37 | Effet de bord · response (RA-04_admin_response_delete-01) | — | non | `SELECT COUNT(*) FROM response WHERE id = <rid>` | `0` après T36 |
| T38 | D8 | — | non | `SELECT COUNT(*) FROM response r LEFT JOIN ad a ON a.id = r.ad_id WHERE a.id IS NULL` | ≥ 1 sur la base d'exemple (réponse n° 1 → annonce 2 absente) |
| T39 | Effet de bord · response (RA-04_admin_response_delete-02, D1) | — | non | `SELECT COUNT(*) FROM response` | M avant T40, M après T40 ; M avant T41, M − 1 après T41 |
| T40 | RA-04_admin_response_delete-02 | ACT-admin | oui | `curl -s -b "$JAR" -o /dev/null -w '%{http_code}' '<url>/admin/response-list.php?d=999999&t=1'` | `200`, puis T39 inchangé |
| T41 | RA-04_admin_response_delete-03 (D1) | ACT-admin | oui | `curl -s -b "$JAR" -o /dev/null -w '%{http_code}' '<url>/admin/response-list.php?d=0&t=1'` | `200`, puis T39 diminué de 1 (une réponse quelconque supprimée) |
| T42 | RA-03_admin_response_list-05 (page d'arrivée) | ACT-member | non | `curl -s -L -b "$JAR" <url>/admin/response-list.php` | contient `<div id="content">` ; ne contient ni `form_login` ni `response-list.php` (page d'administration vide, sans formulaire « Login » ni menu) |
| T43 | RA-05_admin_response_edit-08 (page d'arrivée) | ACT-member | non | `curl -s -L -b "$JAR" '<url>/admin/response-edit.php?id=1'` | contient `<div id="content">` ; ne contient ni `form_login` ni `response-list.php` |
| T44 | RA-06_admin_response_create-02 (page d'arrivée du membre) | ACT-member | non | `curl -s -L -b "$JAR" <url>/admin/response-create.php` | contient `<div id="content">` ; ne contient ni `form_login` ni `response-list.php` |


Relus, non testés ici :
- RA-02_response_submit-02, RA-02_response_submit-07 (D3), D4, D10 et l'événement « E-mail Response to your ad » : e-mails et `eval()` du modèle, hors de cette procédure (Mailpit les capte, mais leur lecture relève du banc d'essai complet).
- RA-01_response_form-04 : compteur JavaScript, visible seulement dans le scénario d'écran (`reponse-annonce/message-trop-long`, saisie au clavier non jouée).
- RA-02_response_submit-09, RA-02_response_submit-10 : supposent un compte de test propriétaire de l'annonce, ou une annonce expirée encore active.
- RA-03_admin_response_list-02 : suppose plus de 10 réponses ; RA-03_admin_response_list-03 et l'état `admin-reponses/vide` : supposent une table vide.
- RA-03_admin_response_list-06 : couvert en base par T38, pas à l'écran.
- RA-04_admin_response_delete-05 (D2), D5 au-delà du doublon (T17) : CSRF et limitation de débit, hors de cette procédure.
- RA-05_admin_response_edit-07 : Reset après confirmation JavaScript, non joué.
