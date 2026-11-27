# Résultats des tests de 09_reports

Joués le 2026-11-24 sur http://localhost:8080 (Docker local, environnement de test), rôles visiteur, `ACT-member`, `ACT-admin`. `<unique>` = `u132110`. Une ligne `T<n>@après-T<m>` est la requête rejouée après le test qu'elle encadre.

| Test | Point | Verdict | Preuve |
|---|---|---|---|
| T01 | R1 (préalable) | prouvé | `1` |
| T02 | RA-01_report_form-06 | prouvé | 200 ; trouvé « Please log in to use this function » absent « form_report_ad » |
| T03 | RA-01_report_form-07 | prouvé | 200 ; trouvé « Please log in to use this function » absent « The requested Ad is not exist or inactive! » |
| T04 | Effet de bord · report (RA-02_report_submit-14) | prouvé | `0` |
| T05 | RA-02_report_submit-14 | prouvé | 200 ; trouvé « Please log in to use this function » absent « successfuly sent » absent « content: » |
| T04@après-T05 | Effet de bord · report (RA-02_report_submit-14) | prouvé | `0` |
| T06 | RA-01_report_form-01 | prouvé | 200 ; `form_report_ad`, `readonly="readonly" value="1"` (`<ad>` = 1), « The message can be » et `href='ad.php?id=1'` |
| T07 | RA-01_report_form-02 | prouvé | 200 ; trouvé « The requested Ad is not exist or inactive! » |
| T08 | RA-01_report_form-03 (D11) | prouvé | 200 ; trouvé « form_report_ad » trouvé « readonly="readonly" value="" » |
| T09 | RA-01_report_form-04 (D3) | prouvé | 200 ; absent « The requested Ad is not exist or inactive! » trouvé « form_report_ad » trouvé « readonly="readonly" value="" » |
| T10 | Effet de bord · report (RA-02_report_submit-01, D7) | prouvé | `0` |
| T11 | RA-02_report_submit-01 | prouvé | 200 ; « Your report has been successfuly sent! » et `href='ad.php?id=1'>Back to the Ad` |
| T10@après-T11 | Effet de bord · report (RA-02_report_submit-01, D7) | prouvé | `1` |
| T12 | R5 | prouvé | `1/1` |
| T13 | RA-02_report_submit-05 (D4) | prouvé | 200 ; « content: Abuse report: » puis `/ad.php?id=1` et « Trace u132110 », le tout avant le `<!DOCTYPE` |
| T14 | RA-02_report_submit-03 | prouvé | 200 ; trouvé « Please enter your message. » trouvé « Please correct the following errors » absent « content: » |
| T16@après-T14 | Effet de bord · report (D8) | prouvé | `0` = N, avant T15 |
| T15 | RA-02_report_submit-06 (D8) | prouvé | 200 ; trouvé « Your report has been successfuly sent! » |
| T16@après-T15 | Effet de bord · report (D8) | prouvé | `1` = N + 1 après T15 |
| T16 | Effet de bord · report (D8) | prouvé | `1` |
| T17 | RA-02_report_submit-07 (D9) | prouvé | 200 ; trouvé « Your report has been successfuly sent! » |
| T18 | D9 | prouvé | `[Prix u132110 ]` |
| T19 | RA-02_report_submit-09 (D7) | prouvé | 200 ; « Your report has been successfuly sent! », puis T10 lit `2` |
| T10@après-T19 | Effet de bord · report (RA-02_report_submit-01, D7) | prouvé | `2` |
| T20 | RA-02_report_submit-04 | prouvé | 200 ; trouvé « The message must be no more than 200 character long. » |
| T21 | Effet de bord · report (RA-02_report_submit-12, D3) | prouvé | `0` |
| T22 | RA-02_report_submit-12 (D3) | prouvé | 200 ; trouvé « Your report has been successfuly sent! » trouvé « href='ad.php?id=0'>Back to the Ad » |
| T21@après-T22 | Effet de bord · report (RA-02_report_submit-12, D3) | prouvé | `1` |
| T23 | RA-02_report_submit-13 | prouvé | `1` |
| T24 | RA-03_admin_report_list-04 | prouvé | `302 http://localhost:8080/admin/index.php` |
| T25 | RA-06_admin_report_create-02 | prouvé | `302` |
| T26 | Contrôle d'accès · lire et modifier | prouvé | `302` |
| T27 | Effet de bord · report (préalable) | prouvé | `1` |
| T28 | RA-03_admin_report_list-05 | prouvé | `302 http://localhost:8080/admin/index.php` |
| T29 | RA-05_admin_report_edit-08 | prouvé | `302` |
| T30 | RA-04_admin_report_delete-04 | prouvé | `302` |
| T31 | Effet de bord · report (RA-04_admin_report_delete-04) | prouvé | `1` |
| T32 | RA-03_admin_report_list-01 | prouvé | 200 ; « Ad id », « User id », « Operations », `report-edit.php?id=` et `href='ad-edit.php?id=1'` ; « Signalement u132110 » absent |
| T33 | RA-03_admin_report_list-06 (D3, D10) | prouvé | 200 ; trouvé « href='ad-edit.php?id=0' » |
| T34 | RA-06_admin_report_create-01 (D13) | prouvé | 200 ; trouvé « Create abuse report on the frontend. » absent « <textarea » |
| T35 | RA-05_admin_report_edit-05 | prouvé | 200 ; trouvé « Report not exist. » trouvé « name="report_get" » |
| T36 | RA-05_admin_report_edit-06 | prouvé | 200 ; absent « Report not exist. » trouvé « name="report_get" » |
| T37 | RA-05_admin_report_edit-02 | prouvé | 200 ; « ( id: 1 ) » (`<rid>` = 1), `Signalement u132110</textarea>` et `href='ad-edit.php?id=1'` |
| T38 | RA-05_admin_report_edit-03 | prouvé | 200 ; trouvé « The message field is required! » |
| T39 | RA-05_admin_report_edit-04 | prouvé | 200 ; trouvé « The message must be no more than 200 character long. » |
| T40 | RA-05_admin_report_edit-07 | prouvé | 200 ; absent « Abandon u132110 » trouvé « Signalement u132110</textarea> » |
| T41 | RA-05_admin_report_edit-01 (D14) | prouvé | 200 ; trouvé « Report modified succesfuly. » |
| T42 | Effet de bord · report (R12, D14) | prouvé | `[Modifie u132110]` |
| T43 | RA-04_admin_report_delete-01 | prouvé | `200` |
| T44 | Effet de bord · report (RA-04_admin_report_delete-01) | prouvé | `0` |
| T45 | D10 | prouvé | `1` |
| T46 | Effet de bord · report (RA-04_admin_report_delete-02, D1) | prouvé | `5` |
| T47 | RA-04_admin_report_delete-02 | prouvé | `200` |
| T46@après-T47 | Effet de bord · report (RA-04_admin_report_delete-02, D1) | prouvé | `5` |
| T48 | RA-04_admin_report_delete-03 (D1) | prouvé | `200` |
| T46@après-T48 | Effet de bord · report (RA-04_admin_report_delete-02, D1) | prouvé | `4` |
| T49 | RA-03_admin_report_list-05 (page d'arrivée) | prouvé | 200 ; absent « Login » trouvé « <div id="content"> » absent « form_login » absent « report-list.php » |
| T50 | RA-05_admin_report_edit-08 (page d'arrivée) | prouvé | 200 ; trouvé « <div id="content"> » absent « form_login » absent « report-list.php » |
| T51 | RA-06_admin_report_create-02 (page d'arrivée du membre) | prouvé | 200 ; trouvé « <div id="content"> » absent « form_login » absent « report-list.php » |
| signalement-annonce/non-connecte | R3 | prouvé | `captures/member/signalement-annonce-non-connecte@1280.png` |
| signalement-annonce/defaut | R1 | prouvé | `captures/member/signalement-annonce-defaut@1280.png` |
| signalement-annonce/annonce-introuvable | D11 | prouvé | `captures/member/signalement-annonce-annonce-introuvable@1280.png` |
| signalement-annonce/sans-identifiant | D3 | prouvé | `captures/member/signalement-annonce-sans-identifiant@1280.png` |
| signalement-annonce/message-vide | R4 | prouvé | `captures/member/signalement-annonce-message-vide@1280.png` |
| signalement-annonce/message-trop-long | R4 | prouvé | `captures/member/signalement-annonce-message-trop-long@1280.png` |
| signalement-annonce/succes | R7 | prouvé | `captures/member/signalement-annonce-succes@1280.png` |
| signalement-annonce/message-blanc-accepte | D8 | prouvé | `captures/member/signalement-annonce-message-blanc-accepte@1280.png` |
| signalement-annonce/envoi-annonce-introuvable | D3 | prouvé | `captures/member/signalement-annonce-envoi-annonce-introuvable@1280.png` |
| admin-signalements/defaut | R10 | prouvé | `captures/admin/admin-signalements-defaut@1280.png` |
| admin-signalements/acces-refuse | R9 | prouvé | `captures/admin/admin-signalements-acces-refuse@1280.png` |
| admin-signalements/apres-suppression | R11 | prouvé | `captures/admin/admin-signalements-apres-suppression@1280.png` |
| admin-signalement-creation/defaut | R15 | prouvé | `captures/admin/admin-signalement-creation-defaut@1280.png` |
| admin-signalement-edition/defaut | R12 | prouvé | `captures/admin/admin-signalement-edition-defaut@1280.png` |
| admin-signalement-edition/sans-id | R13 | prouvé | `captures/admin/admin-signalement-edition-sans-id@1280.png` |
| admin-signalement-edition/inexistant | R13 | prouvé | `captures/admin/admin-signalement-edition-inexistant@1280.png` |
| admin-signalement-edition/message-vide | R12 | prouvé | `captures/admin/admin-signalement-edition-message-vide@1280.png` |
| admin-signalement-edition/message-trop-long | R12 | prouvé | `captures/admin/admin-signalement-edition-message-trop-long@1280.png` |
| admin-signalement-edition/succes | R12 | prouvé | `captures/admin/admin-signalement-edition-succes@1280.png` |
| T52 | Cas limite · Page de liste au-delà de la dernière | prouvé | 200 ; `href='ad-edit.php?id=` et `report-edit.php?pageID=999&amp;id=` présents (dernière page remplie) ; « No records. » absent |
