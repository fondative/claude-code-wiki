# Résultats des tests de 05_user_reviews

Joués le 2026-11-24 sur http://localhost:8080 (Docker local, environnement de test), rôles visiteur, `ACT-member`, `ACT-admin`. `<unique>` = `u121503`. Une ligne `T<n>@après-T<m>` est la requête rejouée après le test qu'elle encadre.

| Test | Point | Verdict | Preuve |
|---|---|---|---|
| T01 | RA-01_user_review_create-09 | prouvé | 200 ; trouvé « Please log in to use this function » absent « Rate this User » |
| T02 | Effet de bord · user_review (RA-01_user_review_create-09) | prouvé | `0` |
| T03 | R1 | prouvé | 200 ; trouvé « Please log in to use this function » absent « Your succesfuly reviewed » |
| T02@après-T03 | Effet de bord · user_review (RA-01_user_review_create-09) | prouvé | `0` |
| T04 | RA-01_user_review_create-11 | prouvé | 200 ; trouvé « Please log in to use this function » absent « The requested User is not exist or inactive. » |
| T05 | Écrans · avis-membre-defaut | prouvé | 200 ; trouvé « Rate this User » trouvé « Your rate » trouvé « name="send" » |
| T06 | RA-01_user_review_create-06 | prouvé | 200 ; trouvé « Please correct the following errors » trouvé « Please provide a valid rate. » |
| T07 | RA-01_user_review_create-06 | prouvé | 200 ; trouvé « Please provide a valid rate. » |
| T08 | RA-01_user_review_create-07 | prouvé | 200 ; trouvé « The comment can't be more than 200 character long. » absent « Your succesfuly reviewed » trouvé « textarea » |
| T09 | RA-01_user_review_create-08 | prouvé | 200 ; trouvé « Please provide a valid rate. » trouvé « The comment can't be more than 200 character long. » |
| T10 | Effet de bord · user_review (RA-01_user_review_create-01) | prouvé | `0` |
| T11 | RA-01_user_review_create-01 | prouvé | 200 ; trouvé « Your succesfuly reviewed the User. » trouvé « Back to the User's profile » trouvé « Rate this User » |
| T10@après-T11 | Effet de bord · user_review (RA-01_user_review_create-01) | prouvé | `1` |
| T12 | R5 | prouvé | `1/4/membre` |
| T13 | RA-01_user_review_create-05 | prouvé | 200 ; « Your succesfuly reviewed the User. », puis T10 lit `2` |
| T10@après-T13 | Effet de bord · user_review (RA-01_user_review_create-01) | prouvé | `2` |
| T14 | RA-01_user_review_create-03 | prouvé | 200 ; trouvé « Your succesfuly reviewed the User. » |
| T15 | Effet de bord · user_review (RA-01_user_review_create-03) | prouvé | `1` |
| T16 | Effet de bord · user_review (RA-01_user_review_create-02) | prouvé | `0` |
| T17 | RA-01_user_review_create-02 | prouvé | 200 ; trouvé « Your succesfuly reviewed the User. » |
| T16@après-T17 | Effet de bord · user_review (RA-01_user_review_create-02) | prouvé | `1` |
| T18 | RA-01_user_review_create-10 | prouvé | 200 ; trouvé « The requested User is not exist or inactive. » trouvé « Rate this User » |
| T19 | RA-01_user_review_create-12 | prouvé | 200 ; trouvé « You can't review yourself. » trouvé « Go back » absent « Rate this User » |
| T20 | Effet de bord · user_review (D1) | prouvé | `0` |
| T21 | RA-01_user_review_create-13 | prouvé | 200 ; « You can't review yourself. », pas « Your succesfuly reviewed », puis T20 lit `1` |
| T20@après-T21 | Effet de bord · user_review (D1) | prouvé | `1` |
| T22 | RA-02_user_review_display-01 | prouvé | 200 ; trouvé « Reviews: » trouvé « Rate: 4 from 5 by » trouvé « mu121503 » trouvé « tu121503 » trouvé « Review this user » absent « <b> » |
| T23 | RA-02_user_review_display-02 (préalable) | prouvé | `2,4` |
| T24 | RA-02_user_review_display-03 (préalable) | prouvé | `0` |
| T25 | RA-02_user_review_display-03 | prouvé | 200 ; trouvé « Reviews: » trouvé « No reviews yet. » |
| T26 | RA-02_user_review_display-04 | prouvé | 200 ; trouvé « The requested user is inactive or not exist. » absent « Reviews: » |
| T27 | RA-03_user_review_admin_list-06 | prouvé | `302 http://localhost:8080/admin/index.php` |
| T28 | Contrôle d'accès · page Create | prouvé | `302` |
| T29 | RA-04_user_review_admin_edit-10 | prouvé | `302` |
| T30 | RA-03_user_review_admin_list-07 | prouvé | `302` |
| T31 | RA-03_user_review_admin_list-07 | prouvé | `302` |
| T32 | RA-04_user_review_admin_edit-10 | prouvé | `302` |
| T33 | RA-03_user_review_admin_list-01 | prouvé | 200 ; trouvé « reviewed user » trouvé « User id » trouvé « Rate » trouvé « Operations » trouvé « Delete » trouvé « user_review-edit.php?id= » trouvé « user-edit.php?id=1 » |
| T34 | RA-03_user_review_admin_list-04 | prouvé | 200 ; absent « mu121503 » |
| T35 | RA-03_user_review_admin_list-05 | prouvé | 200 ; trouvé « Create user review on the frontend. » absent « <form » |
| T36 | Effet de bord · user_review (préalable à T37-T45) | prouvé | `2` |
| T37 | RA-04_user_review_admin_edit-02 | prouvé | 200 ; trouvé « Edit UserReview », « ( id: 2) » (`<rid>` = 2, T36), « mu121503 » dans le `textarea`, `name='adreview_edit'` et « Reviewed user » |
| T38 | RA-04_user_review_admin_edit-08 | prouvé | 200 ; trouvé « UserReview not exist. » trouvé « name="adreview_get" » |
| T39 | RA-04_user_review_admin_edit-03 | prouvé | 200 ; trouvé « The comment field is required! » absent « modified succesfuly » |
| T40 | RA-04_user_review_admin_edit-05 | prouvé | 200 ; trouvé « Please provide a valid rate. » |
| T41 | RA-04_user_review_admin_edit-04 | prouvé | 200 ; trouvé « The comment must be no more than 500 character long. » |
| T42 | RA-04_user_review_admin_edit-01 | prouvé | 200 ; trouvé « User review modified succesfuly. » |
| T43 | Effet de bord · user_review (RA-04_user_review_admin_edit-01) | prouvé | `1/2/eu121503` |
| T44 | RA-04_user_review_admin_edit-06 (préalable) | prouvé | `4` |
| T45 | RA-04_user_review_admin_edit-06 | prouvé | 200 ; trouvé « The comment field is required! » |
| T46 | D4 | prouvé | 200 ; trouvé « ( id: 0) » trouvé « name='adreview_edit' » |
| T47 | RA-04_user_review_admin_edit-09 | prouvé | 200 ; trouvé « User review modified succesfuly. » |
| T48 | Effet de bord · user_review (D4) | prouvé | `0` |
| T49 | Effet de bord · user_review (préalable à T50) | prouvé | `1` |
| T50 | RA-05_user_review_admin_delete-01 | prouvé | 200 ; trouvé « Operations » |
| T51 | Effet de bord · user_review (RA-05_user_review_admin_delete-01) | prouvé | `0` |
| T52 | RA-05_user_review_admin_delete-06 | prouvé | 200 ; absent « mu121503 » trouvé « eu121503 » |
| T53 | Effet de bord · user_review (RA-05_user_review_admin_delete-03) | prouvé | `4` |
| T54 | RA-05_user_review_admin_delete-03 | prouvé | `200` |
| T53@après-T54 | Effet de bord · user_review (RA-05_user_review_admin_delete-03) | prouvé | `4` |
| T55 | RA-05_user_review_admin_delete-05 | prouvé | `302` |
| T56 | Effet de bord · user_review (RA-05_user_review_admin_delete-05) | prouvé | `1` |
| fiche-membre-avis/avec-avis | R9 | prouvé | `captures/visiteur/fiche-membre-avis-avec-avis@1280.png` |
| fiche-membre-avis/sans-avis | R9 | prouvé | `captures/visiteur/fiche-membre-avis-sans-avis@1280.png` |
| avis-membre/non-connecte | R1 | prouvé | `captures/member/avis-membre-non-connecte@1280.png` |
| avis-membre/defaut | R3 | prouvé | `captures/member/avis-membre-defaut@1280.png` |
| avis-membre/vide-soumis | R3 | prouvé | `captures/member/avis-membre-vide-soumis@1280.png` |
| avis-membre/commentaire-trop-long | R4 | prouvé | `captures/member/avis-membre-commentaire-trop-long@1280.png` |
| avis-membre/succes | R8 | prouvé | `captures/member/avis-membre-succes@1280.png` |
| avis-membre/membre-inexistant | D7 | prouvé | `captures/member/avis-membre-membre-inexistant@1280.png` |
| avis-membre/soi-meme | R7 | prouvé | `captures/admin/avis-membre-soi-meme@1280.png` |
| admin-avis-liste/defaut | R11 | prouvé | `captures/admin/admin-avis-liste-defaut@1280.png` |
| admin-avis-liste/acces-refuse | R10 | prouvé | `captures/admin/admin-avis-liste-acces-refuse@1280.png` |
| admin-avis-creation/defaut | R12 | prouvé | `captures/admin/admin-avis-creation-defaut@1280.png` |
| admin-avis-edition/defaut | R13 | prouvé | `captures/admin/admin-avis-edition-defaut@1280.png` |
| admin-avis-edition/inexistant | R15 | prouvé | `captures/admin/admin-avis-edition-inexistant@1280.png` |
| admin-avis-edition/sans-id | D4 | prouvé | `captures/admin/admin-avis-edition-sans-id@1280.png` |
| admin-avis-edition/faux-succes-sans-id | D4 | prouvé | `captures/admin/admin-avis-edition-faux-succes-sans-id@1280.png` |
| admin-avis-edition/commentaire-vide | R14 | prouvé | `captures/admin/admin-avis-edition-commentaire-vide@1280.png` |
| admin-avis-edition/commentaire-trop-long | R14 | prouvé | `captures/admin/admin-avis-edition-commentaire-trop-long@1280.png` |
| admin-avis-edition/succes | R13 | prouvé | `captures/admin/admin-avis-edition-succes@1280.png` |
| admin-avis-liste/vide | R11 | non testé | suppose une table `user_review` vide ; la base de test contient les avis créés par T11 à T21 |
| T57 | Cas limites · Page de liste au-delà de la dernière | prouvé | rejoué après correction de l'attendu par la session : 200 ; `user_review-edit.php?` présent (liens `user_review-edit.php?pageID=999&amp;id=6`…), dernière page remplie, « No records. » absent |
| T58 | Cas limites · Champs absents de la requête (site) | prouvé | 200 ; « Please provide a valid rate. » présent ; ni « The comment can't be more than 200 character long. » ni « Undefined index » |
| T59 | Cas limites · Champs absents de la requête (administration) | prouvé | 200 ; « Please provide a valid rate. » et « The comment field is required! » présents ; ni « modified succesfuly » ni « Undefined index » (`<rid>` = 2) |
| T60 | R16 | prouvé | 200 ; `name="reset"` et « Do you really want to reset the form? » présents |
