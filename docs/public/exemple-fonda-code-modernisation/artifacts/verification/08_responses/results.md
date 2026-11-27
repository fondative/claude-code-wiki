# Résultats des tests de 08_responses

Joués le 2026-11-24 sur http://localhost:8080 (Docker local, environnement de test), rôles visiteur, `ACT-member`, `ACT-admin`. `<unique>` = `u122254`. Une ligne `T<n>@après-T<m>` est la requête rejouée après le test qu'elle encadre.

| Test | Point | Verdict | Preuve |
|---|---|---|---|
| T01 | R1 (préalable) | prouvé | `1` |
| T02 | RA-01_response_form-05 | prouvé | 200 ; trouvé « Please log in to use this function » absent « Respond to this ad » |
| T03 | RA-01_response_form-06 | prouvé | 200 ; trouvé « Please log in to use this function » absent « The requested Ad is not exist or inactive! » |
| T04 | Effet de bord · response (RA-02_response_submit-11) | prouvé | `0` |
| T05 | RA-02_response_submit-11 | prouvé | 200 ; trouvé « Please log in to use this function » absent « successfuly sent » |
| T04@après-T05 | Effet de bord · response (RA-02_response_submit-11) | prouvé | `0` |
| T06 | RA-01_response_form-01 | prouvé | 200 ; « Respond to this ad », `name="id" type="hidden" value="1"` et `href='ad.php?id=1'` (`<ad>` = 1, T01) |
| T07 | RA-01_response_form-02 | prouvé | 200 ; trouvé « The requested Ad is not exist or inactive! » |
| T08 | D9 | prouvé | 200 ; trouvé « Respond to this ad » trouvé « name="id" type="hidden" value="" » |
| T09 | RA-02_response_submit-03 | prouvé | 200 ; trouvé « Please enter your message. » trouvé « Please correct the following errors » |
| T10 | Effet de bord · response (RA-02_response_submit-01, D5) | prouvé | `0` |
| T11 | RA-02_response_submit-01 | prouvé | 200 ; « Your response has been successfuly sent! » et `href='ad.php?id=1'>Back to the Ad` |
| T10@après-T11 | Effet de bord · response (RA-02_response_submit-01, D5) | prouvé | `1` |
| T12 | R5 | prouvé | `1/1` |
| T13 | RA-02_response_submit-04 | prouvé | 200 ; trouvé « The message must be no more than 500 character long. » |
| T15@après-T13 | Effet de bord · response (D6) | prouvé | `0` = N, mesuré avant T14 |
| T14 | RA-02_response_submit-05 (D6) | prouvé | 200 ; trouvé « Your response has been successfuly sent! » |
| T15 | Effet de bord · response (D6) | prouvé | `1` = N + 1 après T14 |
| T16 | RA-02_response_submit-06 (D7) | prouvé | 200 ; « Your response has been successfuly sent! » (le `<` de la donnée, entre guillemets, a d’abord été refusé à tort par le contrôle de la session ; commande conforme, jouée telle quelle) |
| T17 | RA-02_response_submit-08 (D5) | prouvé | 200 ; « Your response has been successfuly sent! », puis T10 lit `2` |
| T10@après-T17 | Effet de bord · response (RA-02_response_submit-01, D5) | prouvé | `2` |
| T18 | D7 | prouvé | `[Prix u122254 ]` (« <100 euros » supprimé), relu après T16 |
| T19 | RA-03_admin_response_list-04 | prouvé | `302 http://localhost:8080/admin/index.php` |
| T20 | RA-06_admin_response_create-02 | prouvé | `302` |
| T21 | Contrôle d'accès · modification | prouvé | `302` |
| T22 | Effet de bord · response (préalable) | prouvé | `2` |
| T23 | RA-03_admin_response_list-05 | prouvé | `302 http://localhost:8080/admin/index.php` |
| T24 | RA-05_admin_response_edit-08 | prouvé | `302` |
| T25 | RA-04_admin_response_delete-04 | prouvé | `302` |
| T26 | Effet de bord · response (RA-04_admin_response_delete-04) | prouvé | `1` |
| T27 | RA-03_admin_response_list-01 | prouvé | 200 ; « Ad id », « User id », « Operations », `response-edit.php?id=` et `href='ad-edit.php?id=1'` ; « Reponse u122254 » absent |
| T28 | RA-06_admin_response_create-01 (D11) | prouvé | 200 ; trouvé « Create response on the frontend. » absent « <textarea » |
| T29 | RA-05_admin_response_edit-05 | prouvé | 200 ; trouvé « Response not exist. » trouvé « name="response_get" » |
| T30 | RA-05_admin_response_edit-06 | prouvé | 200 ; absent « Response not exist. » trouvé « name="response_get" » |
| T31 | RA-05_admin_response_edit-02 | prouvé | 200 ; « ( id: 2 ) » (`<rid>` = 2), `Reponse u122254</textarea>` et `href='ad-edit.php?id=1'` |
| T32 | RA-05_admin_response_edit-03 | prouvé | 200 ; trouvé « The message field is required! » |
| T33 | RA-05_admin_response_edit-04 | prouvé | 200 ; trouvé « The message must be no more than 500 character long. » |
| T34 | RA-05_admin_response_edit-01 | prouvé | 200 ; trouvé « Response modified succesfuly. » |
| T35 | Effet de bord · response (R12) | prouvé | `[Modifiee u122254]` |
| T36 | RA-04_admin_response_delete-01 | prouvé | `200` |
| T37 | Effet de bord · response (RA-04_admin_response_delete-01) | prouvé | `0` |
| T38 | D8 | prouvé | `1` |
| T39 | Effet de bord · response (RA-04_admin_response_delete-02, D1) | prouvé | `3` |
| T40 | RA-04_admin_response_delete-02 | prouvé | `200` |
| T39@après-T40 | Effet de bord · response (RA-04_admin_response_delete-02, D1) | prouvé | `3` |
| T41 | RA-04_admin_response_delete-03 (D1) | prouvé | `200` |
| T39@après-T41 | Effet de bord · response (RA-04_admin_response_delete-02, D1) | prouvé | `2` |
| reponse-annonce/non-connecte | R3 | prouvé | `captures/member/reponse-annonce-non-connecte@1280.png` |
| reponse-annonce/defaut | R1 | prouvé | `captures/member/reponse-annonce-defaut@1280.png` |
| reponse-annonce/annonce-introuvable | D9 | prouvé | `captures/member/reponse-annonce-annonce-introuvable@1280.png` |
| reponse-annonce/message-vide | R4 | prouvé | `captures/member/reponse-annonce-message-vide@1280.png` |
| reponse-annonce/message-trop-long | R4 | prouvé | `captures/member/reponse-annonce-message-trop-long@1280.png` |
| reponse-annonce/succes | R7 | prouvé | `captures/member/reponse-annonce-succes@1280.png` |
| reponse-annonce/message-blanc-accepte | D6 | prouvé | `captures/member/reponse-annonce-message-blanc-accepte@1280.png` |
| admin-reponses/defaut | R10 | prouvé | `captures/admin/admin-reponses-defaut@1280.png` |
| admin-reponses/acces-refuse | R9 | prouvé | `captures/admin/admin-reponses-acces-refuse@1280.png` |
| admin-reponses/apres-suppression | R11 | prouvé | `captures/admin/admin-reponses-apres-suppression@1280.png` |
| admin-reponse-edition/defaut | R12 | prouvé | `captures/admin/admin-reponse-edition-defaut@1280.png` |
| admin-reponse-edition/sans-id | R13 | prouvé | `captures/admin/admin-reponse-edition-sans-id@1280.png` |
| admin-reponse-edition/inexistante | R13 | prouvé | `captures/admin/admin-reponse-edition-inexistante@1280.png` |
| admin-reponse-edition/message-vide | R12 | prouvé | `captures/admin/admin-reponse-edition-message-vide@1280.png` |
| admin-reponse-edition/message-trop-long | R12 | prouvé | `captures/admin/admin-reponse-edition-message-trop-long@1280.png` |
| admin-reponse-edition/succes | R12 | prouvé | `captures/admin/admin-reponse-edition-succes@1280.png` |
| admin-reponse-creation/defaut | R15 | prouvé | `captures/admin/admin-reponse-creation-defaut@1280.png` |
| T42 | RA-03_admin_response_list-05 (page d'arrivée) | prouvé | 200 après redirection ; `<div id="content">` présent ; ni `form_login`, ni « Login », ni `response-list.php` (page d'administration vide) |
| T43 | RA-05_admin_response_edit-08 (page d'arrivée) | prouvé | 200 après redirection ; `<div id="content">` présent ; ni `form_login`, ni « Login », ni `response-list.php` (page d'administration vide) |
| T44 | RA-06_admin_response_create-02 (page d'arrivée du membre) | prouvé | 200 après redirection ; `<div id="content">` présent ; ni `form_login`, ni « Login », ni `response-list.php` (page d'administration vide) |
