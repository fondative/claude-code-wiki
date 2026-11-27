# Résultats des tests de 07_ad_reviews

Joués le 2026-11-24 sur http://localhost:8080 (Docker local, environnement de test), rôles visiteur, `ACT-member`, `ACT-admin`. `<unique>` = `u122010`. Une ligne `T<n>@après-T<m>` est la requête rejouée après le test qu'elle encadre.

| Test | Point | Verdict | Preuve |
|---|---|---|---|
| T01 | R2 (préalable) | prouvé | `1` (noté `<ad>`), relu après remise en état : un premier passage avait lu `NULL`, l'annonce 1 étant de nouveau notée par ACT-admin (scénario `succes`) ; T50, T51 et T53 de ce passage ont été écartés, l'avis créé par erreur sur l'annonce 0 supprimé, puis rejoués |
| T02 | RA-02_ad_review_submit-13 | prouvé | 200 ; trouvé « Please log in to use this function » absent « form_rate_to_ad » |
| T03 | Effet de bord · ad_review (RA-02_ad_review_submit-14) | prouvé | `1` |
| T04 | RA-02_ad_review_submit-14 | prouvé | 200 ; trouvé « Please log in to use this function » absent « succesfuly » |
| T03@après-T04 | Effet de bord · ad_review (RA-02_ad_review_submit-14) | prouvé | `1` |
| T05 | RA-03_ad_review_admin_list-04 | prouvé | `302 http://localhost:8080/admin/index.php` |
| T06 | Contrôle d'accès · modifier un avis | prouvé | `302` |
| T07 | RA-06_ad_review_admin_create-02 | prouvé | `302` |
| T08 | RA-03_ad_review_admin_list-05 | prouvé | `302 http://localhost:8080/admin/index.php` |
| T09 | RA-04_ad_review_admin_delete-04 | prouvé | `302` |
| T10 | RA-05_ad_review_admin_edit-10 | prouvé | `302` |
| T11 | Contrôle d'accès · ouvrir la page de dépôt (membre) | prouvé | 200 ; trouvé « Rate this ad » trouvé « Your rate » absent « Please log in » trouvé « form_rate_to_ad » |
| T12 | RA-02_ad_review_submit-15, D8 | prouvé | 200 ; trouvé « The requested Ad is not exist or inactive. » trouvé « form_rate_to_ad » |
| T13 | D1 (affichage) | prouvé | 200 ; absent « not exist or inactive » trouvé « form_rate_to_ad » trouvé « name="id" type="hidden" value="" » |
| T01 | R2 (préalable) | prouvé | `1` |
| T01 | R2 (préalable) | prouvé | `1` |
| T14 | RA-02_ad_review_submit-02 | prouvé | 200 ; trouvé « Please correct the following errors » trouvé « Please provide a valid rate. » |
| T15 | RA-02_ad_review_submit-02 | prouvé | 200 ; trouvé « Please provide a valid rate. » trouvé « Note six » |
| T16 | RA-02_ad_review_submit-03 | prouvé | 200 ; trouvé « The comment must be no more than 200 character long. » |
| T17 | Effet de bord · ad_review (RA-02_ad_review_submit-01) | prouvé | `0` |
| T18 | RA-02_ad_review_submit-01 | prouvé | 200 ; trouvé « Your succesfuly reviewed the ad. » trouvé « Back to the Ad » |
| T17@après-T18 | Effet de bord · ad_review (RA-02_ad_review_submit-01) | prouvé | `1` |
| T19 | RA-02_ad_review_submit-04 | prouvé | `4/Avis u122010` |
| T20 | RA-02_ad_review_submit-09 | prouvé | 200 ; trouvé « You have already reviewed this ad. » absent « succesfuly » |
| T17@après-T20 | Effet de bord · ad_review (RA-02_ad_review_submit-01) | prouvé | `1` |
| T21 | RA-02_ad_review_submit-10 | prouvé | 200 ; trouvé « You have already reviewed this ad. » absent « Please provide a valid rate. » |
| T17@après-T21 | Effet de bord · ad_review (RA-02_ad_review_submit-01) | prouvé | `1` |
| T22 | RA-01_ad_review_display-01, RA-01_ad_review_display-02 | prouvé | 200 ; trouvé « Reviews: » trouvé « Rate: 4 from 5 by » trouvé « Avis u122010 » trouvé « user-view.php?id=1 » |
| T23 | R7 (ordre) | prouvé | `2` (noté `<rev>`) ; premier avis du bloc de T22 |
| T24 | RA-03_ad_review_admin_list-01 | prouvé | 200 ; « Ad id », « User id », « Rate », « Operations » présents ; premier lien `ad_review-edit.php?id=2` (`<rev>` = 2, T23) ; « Avis u122010 » absent de la liste |
| T25 | RA-06_ad_review_admin_create-01 | prouvé | 200 ; trouvé « Create ad review on the frontend. » absent « <form name="form_ » |
| T26 | R13, D10 | prouvé | 200 ; « Edit AdReview », « ( id: 2 ) », « Avis u122010 », « Message », et 2 fois le libellé « User id » |
| T27 | RA-05_ad_review_admin_edit-02 | prouvé | 200 ; trouvé « AdReview not exist. » trouvé « name="adreview_get" » |
| T28 | RA-05_ad_review_admin_edit-03 | prouvé | 200 ; trouvé « Please provide a valid rate. » |
| T29 | RA-05_ad_review_admin_edit-04 | prouvé | 200 ; trouvé « The comment field is required! » |
| T30 | RA-05_ad_review_admin_edit-05 | prouvé | 200 ; trouvé « The comment must be no more than 500 character long. » |
| T31 | Effet de bord · ad_review (RA-05_ad_review_admin_edit-03 à -05) | prouvé | `4/Avis u122010` |
| T32 | RA-05_ad_review_admin_edit-01 | prouvé | 200 ; « Ad review modified succesfuly. » ; T31 vaut ensuite `2/Modifie u122010` |
| T31@après-T32 | Effet de bord · ad_review (RA-05_ad_review_admin_edit-03 à -05) | prouvé | `2/Modifie u122010` |
| T33 | RA-05_ad_review_admin_edit-08 (D11) | prouvé | 200 ; trouvé « Please provide a valid rate. » trouvé « Saisie u122010 » trouvé « value="2" checked='checked' » |
| T34 | Effet de bord · ad_review (D4) | prouvé | `2/2/Modifie u122010` |
| T35 | D4 (affichage) | prouvé | 200 ; « ( id: 0 ) » et le commentaire « Modifie u122010 » de l’avis lu par T34 |
| T36 | RA-05_ad_review_admin_edit-09 | prouvé | 200 ; trouvé « Ad review modified succesfuly. » |
| T34@après-T36 | Effet de bord · ad_review (D4) | prouvé | `2/2/Modifie u122010` |
| T37 | Effet de bord · ad_review (D4) | prouvé | `0` |
| T38 | Effet de bord · ad_review (D1) | prouvé | `0` |
| T39 | RA-02_ad_review_submit-17 (D1) | prouvé | 200 ; trouvé « Your succesfuly reviewed the ad. » trouvé « ad.php?id=0 » |
| T38@après-T39 | Effet de bord · ad_review (D1) | prouvé | `1` |
| T40 | D1 (préalable à T41) | prouvé | `3` |
| T41 | RA-04_ad_review_admin_delete-01 | prouvé | 200 ; plus de lien `ad_review-edit.php?id=3` (`<orph>` = 3, T40), aucun message de succès |
| T42 | Effet de bord · ad_review (RA-04_ad_review_admin_delete-01) | prouvé | `0` |
| T43 | Effet de bord · ad_review (RA-04_ad_review_admin_delete-03) | prouvé | `2` |
| T44 | RA-04_ad_review_admin_delete-03 | prouvé | `200` |
| T43@après-T44 | Effet de bord · ad_review (RA-04_ad_review_admin_delete-03) | prouvé | `2` |
| T45 | RA-02_ad_review_submit-01 (membre) | prouvé | 200 ; « Your succesfuly reviewed the ad. » |
| T46 | RA-02_ad_review_submit-09 (membre) | prouvé | 200 ; trouvé « You have already reviewed this ad. » |
| T47 | Effet de bord · ad_review (RA-02_ad_review_submit-09) | prouvé | `0` |
| T48 | RA-04_ad_review_admin_delete-01 (remise en état) | prouvé | `200` |
| T49 | Effet de bord · ad_review (remise en état) | prouvé | `0` |
| annonce-avis/avec-avis | R7 | prouvé | `captures/visiteur/annonce-avis-avec-avis@1280.png` |
| avis-annonce/non-connecte | R1 | prouvé | rejoué après correction : `captures/admin/avis-annonce-non-connecte@1280.png` |
| avis-annonce/defaut | R4 | prouvé | rejoué après correction : `captures/admin/avis-annonce-defaut@1280.png` |
| avis-annonce/annonce-inexistante | R2 | prouvé | rejoué après correction : `captures/admin/avis-annonce-annonce-inexistante@1280.png` |
| avis-annonce/sans-id | D1 | prouvé | rejoué après correction : `captures/admin/avis-annonce-sans-id@1280.png` |
| avis-annonce/deja-note | R3 | prouvé | rejoué après correction : `captures/admin/avis-annonce-deja-note@1280.png` |
| avis-annonce/note-invalide | R4 | prouvé | rejoué après correction : `captures/admin/avis-annonce-note-invalide@1280.png` |
| avis-annonce/commentaire-trop-long | R5 | prouvé | rejoué après correction : `captures/admin/avis-annonce-commentaire-trop-long@1280.png` |
| avis-annonce/succes | R6 | prouvé | rejoué après correction : `captures/admin/avis-annonce-succes@1280.png` |
| admin-avis-liste/defaut | R11 | prouvé | `captures/admin/admin-avis-liste-defaut@1280.png` |
| admin-avis-liste/acces-refuse | R10 | prouvé | `captures/admin/admin-avis-liste-acces-refuse@1280.png` |
| admin-avis-edition/defaut | R13 | prouvé | rejoué après correction : `captures/admin/admin-avis-edition-defaut@1280.png` |
| admin-avis-edition/inexistant | R13 | prouvé | rejoué après correction : `captures/admin/admin-avis-edition-inexistant@1280.png` |
| admin-avis-edition/sans-id | D4 | prouvé | rejoué après correction : `captures/admin/admin-avis-edition-sans-id@1280.png` |
| admin-avis-edition/faux-succes-sans-id | D4 | prouvé | rejoué après correction : `captures/admin/admin-avis-edition-faux-succes-sans-id@1280.png` |
| admin-avis-edition/commentaire-vide | R14 | prouvé | rejoué après correction : `captures/admin/admin-avis-edition-commentaire-vide@1280.png` |
| admin-avis-edition/commentaire-trop-long | R14 | prouvé | rejoué après correction : `captures/admin/admin-avis-edition-commentaire-trop-long@1280.png` |
| admin-avis-edition/reinitialise | R13 | prouvé | rejoué après correction : `captures/admin/admin-avis-edition-reinitialise@1280.png` |
| admin-avis-edition/succes | R14 | prouvé | rejoué après correction : `captures/admin/admin-avis-edition-succes@1280.png` |
| admin-avis-creation/defaut | R15 | prouvé | `captures/admin/admin-avis-creation-defaut@1280.png` |
| annonce-avis/sans-avis | R7 | non testé | suppose une annonce active sans avis : la base de test n'a qu'une annonce active, qui porte déjà des avis |
| T50 | Cas limites · compteur de caractères (texte), D13 | prouvé | 200 ; trouvé « The comment can be <input id="comment-counter" type="text" value="200" /> characters more.</span></div> » trouvé « </span> » |
| T51 | RA-02_ad_review_submit-19 | prouvé | 200 ; trouvé « The comment must be no more than 200 character long. » trouvé « abc » |
| T52@après-T51 | Effet de bord · ad_review (RA-02_ad_review_submit-20) | prouvé | aucune ligne (avant T53) |
| T52 | Effet de bord · ad_review (RA-02_ad_review_submit-20) | prouvé | aucune ligne |
| T53 | RA-02_ad_review_submit-20 | prouvé | 200 ; trouvé « Your succesfuly reviewed the ad. » |
| T52@après-T53 | Effet de bord · ad_review (RA-02_ad_review_submit-20) | prouvé | `201` |
| T54 | RA-02_ad_review_submit-20 (préalable à T55) | prouvé | `9` (noté `<nl>`) |
| T55 | RA-02_ad_review_submit-20 (remise en état) | prouvé | `200` |
| T52@après-T55 | Effet de bord · ad_review (RA-02_ad_review_submit-20) | prouvé | aucune ligne après T55 |
| T56 | Effet de bord · ad_review (RA-02_ad_review_submit-18) | prouvé | `0` |
| T57 | RA-02_ad_review_submit-18 (D1, identifiant négatif) | prouvé | 200 ; trouvé « Your succesfuly reviewed the ad. » |
| T58 | RA-02_ad_review_submit-18 (D1, envoi répété) | prouvé | 200 ; trouvé « Your succesfuly reviewed the ad. » absent « You have already reviewed this ad. » |
| T59 | Effet de bord · ad_review (RA-02_ad_review_submit-18) | prouvé | `2/0` |
| T60 | RA-02_ad_review_submit-18 (mode SQL) | prouvé | vide : aucun mode strict (cohérent avec T59 `2/0`) |
| T61 | RA-02_ad_review_submit-18 (préalable à T62) | prouvé | `7,8` (notés `<neg>`) |
| T63 | Effet de bord · ad_review (remise en état) | prouvé | `0` après T62 |
| T62 | RA-02_ad_review_submit-18 (remise en état) | prouvé | boucle jouée appel par appel (`d=7`, `d=8`) : `200` à chaque appel |
| T53bis | RA-02_ad_review_submit-20 (dernier test de la session) | prouvé | 200 caractères suivis de `%0D%0A` (Entrée dans le formulaire), après suppression de l'avis n° 10 laissé par le scénario : « The comment must be no more than 200 character long. », aucun succès, `0` ligne pour l'annonce 1 et ACT-admin |
