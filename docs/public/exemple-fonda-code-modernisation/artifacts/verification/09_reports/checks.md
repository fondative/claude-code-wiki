# Tests de 09_reports

Connexion `ACT-admin` : `curl -s -c "$JAR" -o /dev/null --data-urlencode "login=Login" --data-urlencode "username=$RECODE_ROLE_ADMIN_USER" --data-urlencode "password=$RECODE_ROLE_ADMIN_PASSWORD" <url>/admin/index.php`

Connexion `ACT-member` : `curl -s -c "$JAR" -o /dev/null --data-urlencode "login=Login" --data-urlencode "username=$RECODE_ROLE_MEMBER_USER" --data-urlencode "password=$RECODE_ROLE_MEMBER_PASSWORD" <url>/user-login.php`

Préconditions : au moins une annonce active (`db-sample.sql` : annonce n° 1). T01 lit son identifiant, noté `<ad>`, remplacé par la session dans les commandes suivantes ; T27 lit l'identifiant du signalement créé par T11, noté `<rid>`. Les tests se jouent **dans l'ordre des identifiants** (les requêtes SQL encadrent les tests qu'elles citent), sauf T49 à T52 (lecture seule), joués avant T48. `<unique>` : lettres et chiffres seulement. Les envois T11, T13, T15, T17, T19 et T22 envoient chacun un e-mail à l'adresse d'administration (captés par Mailpit en Docker). T48 supprime **un signalement quelconque** : il se joue en dernier, sur un environnement de test seulement.

| ID | Point de l'analyse | Rôle | Écrit | Commande | Attendu |
|---|---|---|---|---|---|
| T01 | R1 (préalable) | — | non | `SELECT MIN(id) FROM ad WHERE active = 1` | un identifiant > 0, noté `<ad>` (sinon T03 à T25 : non testés) |
| T02 | RA-01_report_form-06 | visiteur | non | `curl -s '<url>/ad-report.php?id=<ad>'` | 200 ; contient « Please log in to use this function », ne contient pas `form_report_ad` |
| T03 | RA-01_report_form-07 | visiteur | non | `curl -s '<url>/ad-report.php?id=999999'` | contient « Please log in to use this function », ne contient pas « The requested Ad is not exist or inactive! » |
| T04 | Effet de bord · report (RA-02_report_submit-14) | — | non | `SELECT COUNT(*) FROM report WHERE message = 'Visiteur <unique>'` | `0` avant T05, `0` après |
| T05 | RA-02_report_submit-14 | visiteur | oui | `curl -s --data-urlencode "id=<ad>" --data-urlencode "message=Visiteur <unique>" --data-urlencode "send=Send" '<url>/ad-report.php?id=<ad>'` | contient « Please log in to use this function », ne contient ni « successfuly sent » ni « content: » |
| T06 | RA-01_report_form-01 | ACT-member | non | `curl -s -b "$JAR" '<url>/ad-report.php?id=<ad>'` | contient `form_report_ad`, `readonly="readonly" value="<ad>"`, « The message can be » et `href='ad.php?id=<ad>'` (Cancel) |
| T07 | RA-01_report_form-02 | ACT-member | non | `curl -s -b "$JAR" '<url>/ad-report.php?id=999999'` | contient « The requested Ad is not exist or inactive! » |
| T08 | RA-01_report_form-03 (D11) | ACT-member | non | `curl -s -b "$JAR" '<url>/ad-report.php?id=999999'` | contient aussi `form_report_ad` et `readonly="readonly" value=""` |
| T09 | RA-01_report_form-04 (D3) | ACT-member | non | `curl -s -b "$JAR" '<url>/ad-report.php'` | contient `form_report_ad` et `readonly="readonly" value=""`, ne contient pas « The requested Ad is not exist or inactive! » |
| T10 | Effet de bord · report (RA-02_report_submit-01, D7) | — | non | `SELECT COUNT(*) FROM report WHERE message = 'Signalement <unique>'` | `0` avant T11, `1` après T11, `2` après T19 |
| T11 | RA-02_report_submit-01 | ACT-member | oui | `curl -s -b "$JAR" --data-urlencode "id=<ad>" --data-urlencode "message=Signalement <unique>" --data-urlencode "send=Send" '<url>/ad-report.php?id=<ad>'` | contient « Your report has been successfuly sent! » et `href='ad.php?id=<ad>'>Back to the Ad` |
| T12 | R5 | — | non | `SELECT CONCAT(r.ad_id, '/', r.user_id > 1) FROM report r WHERE r.message = 'Signalement <unique>' ORDER BY r.id LIMIT 1` | `<ad>/1` (annonce `<ad>`, auteur = un compte membre, ni 0 ni l'administrateur) |
| T13 | RA-02_report_submit-05 (D4) | ACT-member | oui | `curl -s -b "$JAR" --data-urlencode "id=<ad>" --data-urlencode "message=Trace <unique>" --data-urlencode "send=Send" '<url>/ad-report.php?id=<ad>'` | contient « content: Abuse report: » suivi, plus loin, de `/ad.php?id=<ad>` et « Trace <unique> » ; ce texte précède `<!DOCTYPE` |
| T14 | RA-02_report_submit-03 | ACT-member | non | `curl -s -b "$JAR" --data-urlencode "id=<ad>" --data-urlencode "message=" --data-urlencode "send=Send" '<url>/ad-report.php?id=<ad>'` | contient « Please enter your message. » et « Please correct the following errors » ; ne contient pas « content: » |
| T15 | RA-02_report_submit-06 (D8) | ACT-member | oui | `curl -s -b "$JAR" --data-urlencode "id=<ad>" --data-urlencode "message=     " --data-urlencode "send=Send" '<url>/ad-report.php?id=<ad>'` | contient « Your report has been successfuly sent! » |
| T16 | Effet de bord · report (D8) | — | non | `SELECT COUNT(*) FROM report WHERE TRIM(message) = ''` | N avant T15, N + 1 après |
| T17 | RA-02_report_submit-07 (D9) | ACT-member | oui | `curl -s -b "$JAR" --data-urlencode "id=<ad>" --data-urlencode "message=Prix <unique> <100 euros" --data-urlencode "send=Send" '<url>/ad-report.php?id=<ad>'` | contient « Your report has been successfuly sent! » |
| T18 | D9 | — | non | `SELECT CONCAT('[', message, ']') FROM report WHERE message LIKE 'Prix <unique>%'` | `[Prix <unique> ]` (« <100 euros » supprimé), après T17 |
| T19 | RA-02_report_submit-09 (D7) | ACT-member | oui | `curl -s -b "$JAR" --data-urlencode "id=<ad>" --data-urlencode "message=Signalement <unique>" --data-urlencode "send=Send" '<url>/ad-report.php?id=<ad>'` | contient « Your report has been successfuly sent! », puis T10 lit `2` |
| T20 | RA-02_report_submit-04 | ACT-member | non | `curl -s -b "$JAR" --data-urlencode "id=<ad>" --data-urlencode "message=aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa" --data-urlencode "send=Send" '<url>/ad-report.php?id=<ad>'` | contient « The message must be no more than 200 character long. » |
| T21 | Effet de bord · report (RA-02_report_submit-12, D3) | — | non | `SELECT COUNT(*) FROM report WHERE ad_id = 0 AND message = 'Sans annonce <unique>'` | `0` avant T22, `1` après |
| T22 | RA-02_report_submit-12 (D3) | ACT-member | oui | `curl -s -b "$JAR" --data-urlencode "id=" --data-urlencode "message=Sans annonce <unique>" --data-urlencode "send=Send" '<url>/ad-report.php?id=999999'` | contient « Your report has been successfuly sent! » et `href='ad.php?id=0'>Back to the Ad` |
| T23 | RA-02_report_submit-13 | — | non | `SELECT active FROM ad WHERE id = <ad>` | `1` après T11 (l'annonce signalée reste publiée) |
| T24 | RA-03_admin_report_list-04 | visiteur | non | `curl -s -o /dev/null -w '%{http_code} %{redirect_url}' <url>/admin/report-list.php` | `302`, redirection vers `…/admin/index.php` |
| T25 | RA-06_admin_report_create-02 | visiteur | non | `curl -s -o /dev/null -w '%{http_code}' <url>/admin/report-create.php` | `302` |
| T26 | Contrôle d'accès · lire et modifier | visiteur | non | `curl -s -o /dev/null -w '%{http_code}' '<url>/admin/report-edit.php?id=1'` | `302` |
| T27 | Effet de bord · report (préalable) | — | non | `SELECT MIN(id) FROM report WHERE message = 'Signalement <unique>'` | un identifiant > 0, noté `<rid>` (sinon T29 à T45 : non testés) |
| T28 | RA-03_admin_report_list-05 | ACT-member | non | `curl -s -b "$JAR" -o /dev/null -w '%{http_code} %{redirect_url}' <url>/admin/report-list.php` | `302`, redirection vers `…/admin/index.php` |
| T29 | RA-05_admin_report_edit-08 | ACT-member | non | `curl -s -b "$JAR" -o /dev/null -w '%{http_code}' '<url>/admin/report-edit.php?id=<rid>'` | `302` |
| T30 | RA-04_admin_report_delete-04 | ACT-member | non | `curl -s -b "$JAR" -o /dev/null -w '%{http_code}' '<url>/admin/report-list.php?d=<rid>&t=1'` | `302`, puis T31 lit `1` |
| T31 | Effet de bord · report (RA-04_admin_report_delete-04) | — | non | `SELECT COUNT(*) FROM report WHERE id = <rid>` | `1` après T30 |
| T32 | RA-03_admin_report_list-01 | ACT-admin | non | `curl -s -b "$JAR" <url>/admin/report-list.php` | 200 ; contient « Ad id », « User id », « Operations », `report-edit.php?id=` et `href='ad-edit.php?id=<ad>'` ; ne contient pas « Signalement <unique> » (message non affiché) |
| T33 | RA-03_admin_report_list-06 (D3, D10) | ACT-admin | non | `curl -s -b "$JAR" <url>/admin/report-list.php` | contient `href='ad-edit.php?id=0'` (signalement de T22 listé, vers une annonce absente) |
| T34 | RA-06_admin_report_create-01 (D13) | ACT-admin | non | `curl -s -b "$JAR" <url>/admin/report-create.php` | contient « Create abuse report on the frontend. », ne contient pas `<textarea` |
| T35 | RA-05_admin_report_edit-05 | ACT-admin | non | `curl -s -b "$JAR" '<url>/admin/report-edit.php?id=999999'` | contient « Report not exist. » et `name="report_get"` |
| T36 | RA-05_admin_report_edit-06 | ACT-admin | non | `curl -s -b "$JAR" <url>/admin/report-edit.php` | contient `name="report_get"`, ne contient pas « Report not exist. » |
| T37 | RA-05_admin_report_edit-02 | ACT-admin | non | `curl -s -b "$JAR" '<url>/admin/report-edit.php?id=<rid>'` | contient « ( id: <rid> ) », `Signalement <unique></textarea>` et `href='ad-edit.php?id=<ad>'` |
| T38 | RA-05_admin_report_edit-03 | ACT-admin | non | `curl -s -b "$JAR" --data-urlencode "id=<rid>" --data-urlencode "report_edit=Modify" --data-urlencode "message=   " '<url>/admin/report-edit.php?id=<rid>'` | contient « The message field is required! » |
| T39 | RA-05_admin_report_edit-04 | ACT-admin | non | `curl -s -b "$JAR" --data-urlencode "id=<rid>" --data-urlencode "report_edit=Modify" --data-urlencode "message=aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa" '<url>/admin/report-edit.php?id=<rid>'` | contient « The message must be no more than 200 character long. » |
| T40 | RA-05_admin_report_edit-07 | ACT-admin | non | `curl -s -b "$JAR" --data-urlencode "id=<rid>" --data-urlencode "reset=Reset" --data-urlencode "message=Abandon <unique>" '<url>/admin/report-edit.php?id=<rid>'` | contient `Signalement <unique></textarea>`, ne contient pas « Abandon <unique> » |
| T41 | RA-05_admin_report_edit-01 (D14) | ACT-admin | oui | `curl -s -b "$JAR" --data-urlencode "id=<rid>" --data-urlencode "report_edit=Modify" --data-urlencode "message=  Modifie <unique>  " '<url>/admin/report-edit.php?id=<rid>'` | contient « Report modified succesfuly. » |
| T42 | Effet de bord · report (R12, D14) | — | non | `SELECT CONCAT('[', message, ']') FROM report WHERE id = <rid>` | `[Modifie <unique>]` (espaces de bord retirés, ancien message perdu) après T41 |
| T43 | RA-04_admin_report_delete-01 | ACT-admin | oui | `curl -s -b "$JAR" -o /dev/null -w '%{http_code}' '<url>/admin/report-list.php?d=<rid>&t=1'` | `200`, puis T44 lit `0` |
| T44 | Effet de bord · report (RA-04_admin_report_delete-01) | — | non | `SELECT COUNT(*) FROM report WHERE id = <rid>` | `0` après T43 |
| T45 | D10 | — | non | `SELECT COUNT(*) FROM report r LEFT JOIN ad a ON a.id = r.ad_id WHERE a.id IS NULL` | ≥ 1 après T22 (signalement d'annonce 0) |
| T46 | Effet de bord · report (RA-04_admin_report_delete-02, D1) | — | non | `SELECT COUNT(*) FROM report` | M avant T47, M après T47 ; M avant T48, M − 1 après T48 |
| T47 | RA-04_admin_report_delete-02 | ACT-admin | oui | `curl -s -b "$JAR" -o /dev/null -w '%{http_code}' '<url>/admin/report-list.php?d=999999&t=1'` | `200`, puis T46 inchangé |
| T48 | RA-04_admin_report_delete-03 (D1) | ACT-admin | oui | `curl -s -b "$JAR" -o /dev/null -w '%{http_code}' '<url>/admin/report-list.php?d=0&t=1'` | `200`, puis T46 diminué de 1 (un signalement quelconque supprimé) |
| T49 | RA-03_admin_report_list-05 (page d'arrivée) | ACT-member | non | `curl -s -L -b "$JAR" <url>/admin/report-list.php` | contient `<div id="content">` ; ne contient ni `form_login` ni `report-list.php` (page d'administration vide, sans formulaire « Login » ni menu) |
| T50 | RA-05_admin_report_edit-08 (page d'arrivée) | ACT-member | non | `curl -s -L -b "$JAR" '<url>/admin/report-edit.php?id=1'` | contient `<div id="content">` ; ne contient ni `form_login` ni `report-list.php` |
| T51 | RA-06_admin_report_create-02 (page d'arrivée du membre) | ACT-member | non | `curl -s -L -b "$JAR" <url>/admin/report-create.php` | contient `<div id="content">` ; ne contient ni `form_login` ni `report-list.php` |
| T52 | Cas limite · Page de liste au-delà de la dernière | ACT-admin | non | `curl -s -b "$JAR" '<url>/admin/report-list.php?pageID=999'` | 200 ; contient `href='ad-edit.php?id=` et `report-edit.php?pageID=999&amp;id=` (la dernière page est affichée, ses liens reprennent le `pageID` demandé) ; ne contient pas « No records. » |

Relus, non testés ici :
- RA-02_report_submit-02, RA-02_report_submit-08 (D5), D6, D12 et l'événement « E-mail Abuse report » : e-mails et `eval()` du modèle, hors de cette procédure (Mailpit les capte, mais leur lecture relève du banc d'essai complet).
- RA-01_report_form-05 : compteur JavaScript, visible seulement dans le scénario d'écran (saisie au clavier non jouée).
- RA-02_report_submit-10, RA-02_report_submit-11 : supposent un compte de test propriétaire de l'annonce, ou une annonce expirée encore active.
- RA-03_admin_report_list-02 : suppose plus de 10 signalements ; RA-03_admin_report_list-03 et l'état `admin-signalements/vide` : supposent une table vide (base d'exemple neuve, avant tout autre test).
- RA-04_admin_report_delete-05 (D2), D7 au-delà du doublon (T19) : CSRF et limitation de débit, hors de cette procédure.
