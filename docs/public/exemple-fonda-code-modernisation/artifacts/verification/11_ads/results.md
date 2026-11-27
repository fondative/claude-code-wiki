# Résultats des tests de 11_ads

Joués le 2026-11-24 sur http://localhost:8080 (Docker local, environnement de test), rôles visiteur, `ACT-member`, `ACT-admin`. `<unique>` = `u133336` ; valeurs relevées : `<idv>` = 2, `<idm>` = 4, `<ida>` = 7, `<neg>` = -14 (codes non recopiés). Le compte `ACT-member` de test n'est pas le propriétaire de l'annonce n° 1 (précondition du fichier non remplie, sans effet sur les verdicts ci-dessous).

| Test | Point | Verdict | Preuve |
|---|---|---|---|
| T01 | Contrôle d'accès · `admin/ad-list.php` (RA-10_admin_ad_list-02) | prouvé | `302 http://localhost:8080/admin/index.php` |
| T02 | Contrôle d'accès · `admin/ad-list.php` (RA-10_admin_ad_list-02) | prouvé | `302` |
| T03 | RA-10_admin_ad_list-01 | prouvé | 200 ; trouvé « Last Modified On » trouvé « Sponzor » trouvé « Desponzor » |
| T04 | Contrôle d'accès · `admin/ad-create.php` (RA-12_admin_ad_create-05) | prouvé | `302` |
| T05 | Contrôle d'accès · `admin/ad-create.php` (RA-12_admin_ad_create-05) | prouvé | `302` |
| T06 | Contrôle d'accès · `admin/ad-edit.php` (RA-13_admin_ad_edit-06) | prouvé | `302` |
| T07 | Contrôle d'accès · `admin/ad-edit.php` (RA-13_admin_ad_edit-06) | prouvé | `302` |
| T08 | RA-03_ad_listing-05 | prouvé | `302 http://localhost:8080/ad-list.php?list=fresh` |
| T09 | D28 | prouvé | `302` vers `http://localhost:8080/ad-list.php` (en-tête `Location: ad-list.php?`, le `?` final normalisé par curl ; aucun `list=all`) |
| T10 | R11 (préalable) | prouvé | `1` |
| T11 | RA-03_ad_listing-01 | prouvé | 200 ; trouvé « <h4>1 ads found</h4> » trouvé « class="ad-panel" » |
| T12 | D4 (préalable) | prouvé | `1` |
| T13 | RA-03_ad_listing-02 | prouvé | 200 ; trouvé « Molestie velit consectetur » trouvé « 1 ads found » |
| T14 | RA-03_ad_listing-06 | prouvé | 200 ; trouvé « Molestie velit consectetur » |
| T15 | RA-03_ad_listing-07 | prouvé | 200 ; trouvé « No result. » absent « Molestie velit consectetur » |
| T16 | RA-03_ad_listing-08 | prouvé | 200 ; trouvé « Molestie velit consectetur » trouvé « name='in_description' type='checkbox' checked='true' » |
| T17 | R14 | prouvé | 200 ; trouvé « Molestie velit consectetur » |
| T18 | RA-03_ad_listing-10 | prouvé | 200 ; trouvé « No result. » |
| T19 | RA-03_ad_listing-13 | prouvé | 200 ; absent « No result. » trouvé « ads found » |
| T20 | D5 | prouvé | `NULL` |
| T21 | RA-01_ad_placement-07 | prouvé | 200 ; trouvé « Please correct the following errors » trouvé « Please enter your name. » trouvé « Please enter your email. » trouvé « Please enter the title. » trouvé « Please enter the description. » |
| T22 | RA-01_ad_placement-08 | prouvé | 200 ; trouvé « The format of your email is incorrect. » |
| T23 | RA-01_ad_placement-10 | prouvé | 200 ; trouvé « You should agree with the Terms and Conditions. » absent « placed successfuly » |
| T24 | RA-01_ad_placement-11 | prouvé | 200 ; trouvé « The format of webpage is incorrect. » absent « placed successfuly » |
| T25 | RA-01_ad_placement-12 | prouvé | « The file is not jpg. » présent ; « placed successfuly » absent |
| T26 | RA-01_ad_placement-13 | prouvé | `500 0` |
| T27 | RA-01_ad_placement-13 (effet en base) | prouvé | `0` |
| T28 | Effet de bord · `ad` (RA-01_ad_placement-01) | prouvé | `0` avant T29 ; après T29 la ligne existe (T34 lit l'annonce n° 2 de cette adresse) ; `0` relu après la suppression de T46 |
| T29 | RA-01_ad_placement-01 | prouvé | 200 ; trouvé « Your ad has been placed successfuly!(Id: » trouvé « We have sent an email with the details of how you can activate your Ad » |
| T30 | RA-01_ad_placement-04 | prouvé | 200 ; trouvé « ad-activation.php?id= » trouvé « &code= » trouvé « password:  » |
| T31 | RA-01_ad_placement-02 | prouvé | `0 / vu1333 / 1 / 1` |
| T32 | RA-01_ad_placement-05 | prouvé | `0 / 1` |
| T33 | RA-01_ad_placement-06 | prouvé | `7 / 0` |
| T34 | R10 (préalable) | prouvé | `2 / 6845ac0c2940ba7e86aec151e7698e80` |
| T35 | RA-04_ad_view-02 | prouvé | 200 ; trouvé « The requested Ad is inactive or not exist. » |
| T36 | RA-02_ad_activation-02 | prouvé | 200 ; trouvé « Incorrect activation data. » |
| T37 | RA-08_ad_extension-03 | prouvé | 200 ; trouvé « The requested Ad is not exist or inactive. » absent « Ad extension » |
| T38 | RA-07_ad_modification-07 | prouvé | 200 ; trouvé « Ad modification » trouvé « value='Annonce visiteur u133336' » |
| T39 | RA-02_ad_activation-01 | prouvé | 200 ; trouvé « Your ad has been succesfuly activated. » trouvé « href='ad.php?id=2' » |
| T40 | RA-02_ad_activation-03 | prouvé | `1 / 0` |
| T41 | RA-04_ad_view-01 | prouvé | 200 ; trouvé « Annonce visiteur u133336 » trouvé « Posted by » trouvé « Send by Email » trouvé « Report abuse » absent « ad-modification.php » |
| T42 | RA-04_ad_view-03 | prouvé | 200 ; trouvé « Visiteur u133336 » trouvé « href='user-view.php?id= » |
| T43 | RA-04_ad_view-05 | prouvé | 200 ; trouvé « Reviews: » trouvé « No reviews yet. » |
| T44 | RA-09_ad_removal-02 | prouvé | 200 ; trouvé « The requested Ad is not exist or inactive! » |
| T45 | Effet de bord · `ad` (RA-09_ad_removal-01, RA-09_ad_removal-02) | prouvé | `1` avant T46 ; `0` relu après T46 |
| T46 | RA-09_ad_removal-01 | prouvé | 200 ; trouvé « Your ad has been succesfuly deleted! » |
| T47 | RA-01_ad_placement-18 | prouvé | 2 occurrences de `readonly='readonly'` |
| T48 | RA-01_ad_placement-20 | prouvé | 200 ; trouvé « Your ad has been placed successfuly! » trouvé « See Ad » absent « (Id: » absent « ad-activation.php » |
| T49 | RA-01_ad_placement-19 | prouvé | `1 / 0 / 0 / 1` |
| T50 | R24 (préalable) | prouvé | `4 / f6275fe5adfe8ce73a13588bf6c44ab3 / 2026-12-01` |
| T51 | RA-04_ad_view-07 | prouvé | 200 ; trouvé « Extend » trouvé « Remove » absent « Ban user » trouvé « ad-modification.php?id=4&amp;code=f6275fe5adfe8ce73a13588bf6c44ab3 » |
| T52 | RA-04_ad_view-04 | prouvé | 200 ; absent « Dummy City » trouvé « ad-list.php?region=region=sub-city » |
| T53 | RA-04_ad_view-06 | prouvé | 200 ; trouvé « $ 100 » |
| T54 | RA-04_ad_view-08 | prouvé | 200 ; trouvé « Ban user » trouvé « ad-modification.php?id=4 » |
| T55 | RA-03_ad_listing-09 | prouvé | 200 ; trouvé « Annonce membre u133336 » |
| T56 | RA-03_ad_listing-11 | prouvé | 200 ; trouvé « No result. » trouvé « 4 » |
| T57 | RA-03_ad_listing-12 | prouvé | 200 ; trouvé « Annonce membre u133336 » |
| T58 | RA-03_ad_listing-14 | prouvé | 200 ; trouvé « Annonce membre u133336 » trouvé « 1 ads found » |
| T59 | RA-05_ad_print-01 | prouvé | 200 ; trouvé « Annonce membre u133336 » trouvé « Exipiry » trouvé « <td >Email</td> » |
| T60 | RA-05_ad_print-02 | prouvé | 200 ; trouvé « Dummy Category » trouvé « Dummy City » absent « Sub Category » absent « Sub City » |
| T61 | RA-05_ad_print-03 | prouvé | 200 ; trouvé « The requested Ad is inactive or not exist! » |
| T62 | R23 | prouvé | 200 ; trouvé « Ad sending by email » trouvé « name="id" type="hidden" value="4" » |
| T63 | RA-05_ad_print-04 | prouvé | 200 ; trouvé « Posted by » absent « inactive or not exist » |
| T64 | RA-06_ad_sending-02 | prouvé | 200 ; trouvé « Please enter your email. » trouvé « Please enter the recipient email. » |
| T65 | RA-06_ad_sending-03 | prouvé | 200 ; trouvé « Your email is not valid. » trouvé « The recipient email is not valid. » |
| T66 | RA-06_ad_sending-04 | prouvé | 200 ; trouvé « The requested Ad is not exist or inactive! » trouvé « Ad sending by email » |
| T67 | RA-06_ad_sending-01 | prouvé | 200 ; trouvé « has been succesfuly sent! » trouvé « href='ad.php?id=4' » |
| T68 | RA-07_ad_modification-01 | prouvé | 200 ; trouvé « Ad modification » trouvé « value='Annonce membre u133336' » trouvé « name='email' type='text' disabled='disabled' » |
| T69 | RA-07_ad_modification-05 (préalable) | prouvé | `bcff941a6c91cf3be101d0e00467fa50 / 1 / 1` |
| T70 | RA-07_ad_modification-05 | prouvé | 200 ; trouvé « value='Molestie velit consectetur' » absent « selected='selected' » |
| T71 | RA-07_ad_modification-03 | prouvé | 200 ; trouvé « Please enter your name. » trouvé « Please enter a title. » trouvé « Please enter a description. » |
| T72 | RA-07_ad_modification-08 | prouvé | 200 ; trouvé « The format of webpage address is incorrect. » |
| T73 | RA-07_ad_modification-09 | prouvé | 200 ; absent « Your ad has been succesfuly modified! » trouvé « value='Annonce membre u133336' » absent « value='Ignore' » |
| T74 | RA-07_ad_modification-02 | prouvé | 200 ; trouvé « Your ad has been succesfuly modified! » |
| T75 | RA-07_ad_modification-02 (effet en base) | prouvé | `Annonce modifiee u133336 / 200` |
| T76 | RA-07_ad_modification-04 | non testé | `0` : le code `<codem>` commence par une lettre, le test n'est pas probant (cas prévu par `checks.md`) |
| T77 | RA-07_ad_modification-06 | prouvé | 200 ; trouvé « Ad modification » absent « The requested Ad is not exist or inactive! » |
| T78 | R27 (préalable) | prouvé | `2026-12-01` |
| T79 | RA-08_ad_extension-02 | prouvé | 200 ; trouvé « Please enter extension. » |
| T80 | RA-08_ad_extension-01 | prouvé | 200 ; trouvé « Your ad's expiry has been succesfuly extended. » |
| T81 | RA-08_ad_extension-01 (effet en base) | prouvé | `7` |
| T82 | RA-01_ad_placement-15, RA-01_ad_placement-16 (préalable) | prouvé | 200 ; trouvé « Your ad has been placed successfuly! » |
| T83 | RA-01_ad_placement-15 | prouvé | `1000` |
| T84 | RA-01_ad_placement-16 | prouvé | `20` |
| T85 | RA-01_ad_placement-17 | prouvé | 200 ; trouvé « Your ad has been placed successfuly! » |
| T86 | RA-01_ad_placement-17 (effet en base) | prouvé | `2026/11/24/thumb/thumb_1795523621-vraie-image.jpg` |
| T87 | RA-01_ad_placement-17 | prouvé | `200` |
| T88 | RA-10_admin_ad_list-01 (préalable) | prouvé | `0` |
| T89 | RA-10_admin_ad_list-01 | prouvé | 200 ; trouvé « Debug u133336 » |
| T90 | RA-11_admin_ad_sponsoring-01 | prouvé | `200` |
| T91 | RA-11_admin_ad_sponsoring-01 (effet en base) | prouvé | `1 / 1` |
| T92 | RA-03_ad_listing-03 | prouvé | le premier `class='picture'` de la page porte `name="4"` (annonce sponsorisée en tête) |
| T93 | RA-11_admin_ad_sponsoring-02 | prouvé | `200` |
| T94 | RA-11_admin_ad_sponsoring-02 (effet en base) | prouvé | `0 / 1` |
| T95 | RA-12_admin_ad_create-03 | prouvé | 200 ; trouvé « enctype='application/x-www-form-urlencoded' » trouvé « name='picture' type='file' » |
| T96 | RA-12_admin_ad_create-01 | prouvé | 200 ; trouvé « created succesfuly. » trouvé « ad-edit.php?id= » |
| T97 | RA-12_admin_ad_create-02 | prouvé | `1 / 0000-00-00 / 0` |
| T98 | R34 (préalable) | prouvé | `7 / 2026-12-01` |
| T99 | RA-13_admin_ad_edit-03 | prouvé | 200 ; trouvé « Ad not exist. » trouvé « name="ad_get" » |
| T100 | RA-13_admin_ad_edit-05 | prouvé | 200 ; trouvé « Please enter your name. » trouvé « Please enter a title. » trouvé « Please enter a description. » |
| T101 | RA-13_admin_ad_edit-01 | prouvé | 200 ; trouvé « The Ad succesfuly modified. » |
| T102 | RA-13_admin_ad_edit-01 (effet en base) | prouvé | `Admin modifie u133336` |
| T103 | RA-13_admin_ad_edit-02 | prouvé | `7` |
| T104 | D5 (préalable) | prouvé | `0` |
| T105 | RA-13_admin_ad_edit-04 (préalable) | prouvé | `-14` |
| T106 | RA-13_admin_ad_edit-04 | prouvé | 200 ; trouvé « The Ad succesfuly modified. » |
| T107 | RA-13_admin_ad_edit-04 (effet en base) | prouvé | `0 / 1` |
| T108 | RA-03_ad_listing-04 | prouvé | « No result. » et `Expiries <span class="count">1` |
| T109 | RA-10_admin_ad_list-03 | prouvé | `200` |
| T110 | RA-10_admin_ad_list-03 (effet en base) | prouvé | `0` |
| T104@après-T105 | RA-13_admin_ad_edit-04 | prouvé | `0` |
| admin-annonce-creation/defaut | R33 | prouvé | `captures/admin/admin-annonce-creation-defaut@1280.png` |
| admin-annonce-creation/vide-soumis | R33 | prouvé | `captures/admin/admin-annonce-creation-vide-soumis@1280.png` |
| admin-annonce-creation/succes | R33 | prouvé | `captures/admin/admin-annonce-creation-succes@1280.png` |
| admin-annonce-creation/description-vide-acceptee | D21 | prouvé | `captures/admin/admin-annonce-creation-description-vide-acceptee@1280.png` |
| admin-annonce-edition/sans-id | R34 | prouvé | `captures/admin/admin-annonce-edition-sans-id@1280.png` |
| admin-annonce-edition/inexistante | R34 | prouvé | `captures/admin/admin-annonce-edition-inexistante@1280.png` |
| admin-annonce-edition/defaut | R34 | prouvé | `captures/admin/admin-annonce-edition-defaut@1280.png` |
| admin-annonce-edition/vide-soumis | R34 | prouvé | `captures/admin/admin-annonce-edition-vide-soumis@1280.png` |
| admin-annonce-edition/succes | R34 | prouvé | `captures/admin/admin-annonce-edition-succes@1280.png` |
| admin-annonces/defaut | R30 | prouvé | `captures/admin/admin-annonces-defaut@1280.png` |
| admin-annonces/acces-refuse | R29 | prouvé | `captures/admin/admin-annonces-acces-refuse@1280.png` |
| admin-annonces/apres-sponsoring | R32 | prouvé | `captures/admin/admin-annonces-apres-sponsoring@1280.png` |
| admin-annonces/apres-suppression | R31 | prouvé | `captures/admin/admin-annonces-apres-suppression@1280.png` |
| activation-annonce/donnees-incorrectes | R10 | prouvé | `captures/visiteur/activation-annonce-donnees-incorrectes@1280.png` |
| activation-annonce/succes | R10 | prouvé | `captures/visiteur/activation-annonce-succes@1280.png` |
| annonce/visiteur | R19 | prouvé | `captures/visiteur/annonce-visiteur@1280.png` |
| annonce/introuvable | R19 | prouvé | `captures/visiteur/annonce-introuvable@1280.png` |
| depot-annonce/defaut | R1 | prouvé | `captures/visiteur/depot-annonce-defaut@1280.png` |
| depot-annonce/vide-soumis | R1 | prouvé | `captures/visiteur/depot-annonce-vide-soumis@1280.png` |
| depot-annonce/email-invalide | R1 | prouvé | `captures/visiteur/depot-annonce-email-invalide@1280.png` |
| depot-annonce/description-trop-longue | R1 | prouvé | `captures/visiteur/depot-annonce-description-trop-longue@1280.png` |
| depot-annonce/conditions-refusees | R1 | prouvé | `captures/visiteur/depot-annonce-conditions-refusees@1280.png` |
| depot-annonce/site-https-refuse | D11 | prouvé | `captures/visiteur/depot-annonce-site-https-refuse@1280.png` |
| depot-annonce/image-non-jpg | R3 | prouvé | `captures/visiteur/depot-annonce-image-non-jpg@1280.png` |
| depot-annonce/succes-visiteur | R9 | prouvé | `captures/visiteur/depot-annonce-succes-visiteur@1280.png` |
| depot-annonce/defaut-membre | R6 | prouvé | `captures/member/depot-annonce-defaut-membre@1280.png` |
| depot-annonce/succes-membre | R9 | prouvé | `captures/member/depot-annonce-succes-membre@1280.png` |
| envoi-annonce/defaut | R23 | prouvé | `captures/visiteur/envoi-annonce-defaut@1280.png` |
| envoi-annonce/vide-soumis | R23 | prouvé | `captures/visiteur/envoi-annonce-vide-soumis@1280.png` |
| envoi-annonce/emails-invalides | R23 | prouvé | `captures/visiteur/envoi-annonce-emails-invalides@1280.png` |
| envoi-annonce/succes | R23 | prouvé | `captures/visiteur/envoi-annonce-succes@1280.png` |
| envoi-annonce/introuvable | R23 | prouvé | `captures/visiteur/envoi-annonce-introuvable@1280.png` |
| impression-annonce/defaut | R22 | prouvé | `captures/visiteur/impression-annonce-defaut@1280.png` |
| impression-annonce/introuvable | R22 | prouvé | `captures/visiteur/impression-annonce-introuvable@1280.png` |
| liste-annonces/defaut | R11 | prouvé | `captures/visiteur/liste-annonces-defaut@1280.png` |
| liste-annonces/recherche | R13 | prouvé | `captures/visiteur/liste-annonces-recherche@1280.png` |
| liste-annonces/aucun-resultat | R17 | prouvé | `captures/visiteur/liste-annonces-aucun-resultat@1280.png` |
| liste-annonces/filtre-prix | D6 | prouvé | `captures/visiteur/liste-annonces-filtre-prix@1280.png` |
| liste-annonces/expirant-aujourdhui | D5 | prouvé | `captures/visiteur/liste-annonces-expirant-aujourdhui@1280.png` |
| modification-annonce/introuvable | D9 | prouvé | `captures/visiteur/modification-annonce-introuvable@1280.png` |
| prolongation-annonce/introuvable | R27 | prouvé | `captures/visiteur/prolongation-annonce-introuvable@1280.png` |
| suppression-annonce/introuvable | R28 | prouvé | `captures/visiteur/suppression-annonce-introuvable@1280.png` |
| annonce/proprietaire | R20 | prouvé | `captures/admin/annonce-proprietaire@1280.png` |
| annonce/administrateur | R20 | prouvé | `captures/admin/annonce-administrateur@1280.png` |
| modification-annonce/defaut | R24 | non testé | précondition non remplie : l'état suppose le compte `ACT-member` propriétaire de l'annonce n° 1 (ce n'est pas le compte de test) ; non rejoué en `ACT-admin` car il modifierait ou supprimerait l'annonce n° 1 ; liens de gestion prouvés par T51/T54 et modification, prolongation, suppression par lien secret prouvées par T74, T80, T46 |
| modification-annonce/vide-soumis | R24 | non testé | précondition non remplie : l'état suppose le compte `ACT-member` propriétaire de l'annonce n° 1 (ce n'est pas le compte de test) ; non rejoué en `ACT-admin` car il modifierait ou supprimerait l'annonce n° 1 ; liens de gestion prouvés par T51/T54 et modification, prolongation, suppression par lien secret prouvées par T74, T80, T46 |
| modification-annonce/site-https-refuse | D11 | non testé | précondition non remplie : l'état suppose le compte `ACT-member` propriétaire de l'annonce n° 1 (ce n'est pas le compte de test) ; non rejoué en `ACT-admin` car il modifierait ou supprimerait l'annonce n° 1 ; liens de gestion prouvés par T51/T54 et modification, prolongation, suppression par lien secret prouvées par T74, T80, T46 |
| modification-annonce/succes | R24 | non testé | précondition non remplie : l'état suppose le compte `ACT-member` propriétaire de l'annonce n° 1 (ce n'est pas le compte de test) ; non rejoué en `ACT-admin` car il modifierait ou supprimerait l'annonce n° 1 ; liens de gestion prouvés par T51/T54 et modification, prolongation, suppression par lien secret prouvées par T74, T80, T46 |
| prolongation-annonce/defaut | R27 | non testé | précondition non remplie : l'état suppose le compte `ACT-member` propriétaire de l'annonce n° 1 (ce n'est pas le compte de test) ; non rejoué en `ACT-admin` car il modifierait ou supprimerait l'annonce n° 1 ; liens de gestion prouvés par T51/T54 et modification, prolongation, suppression par lien secret prouvées par T74, T80, T46 |
| prolongation-annonce/succes | R27 | non testé | précondition non remplie : l'état suppose le compte `ACT-member` propriétaire de l'annonce n° 1 (ce n'est pas le compte de test) ; non rejoué en `ACT-admin` car il modifierait ou supprimerait l'annonce n° 1 ; liens de gestion prouvés par T51/T54 et modification, prolongation, suppression par lien secret prouvées par T74, T80, T46 |
| suppression-annonce/succes | R28 | non testé | précondition non remplie : l'état suppose le compte `ACT-member` propriétaire de l'annonce n° 1 (ce n'est pas le compte de test) ; non rejoué en `ACT-admin` car il modifierait ou supprimerait l'annonce n° 1 ; liens de gestion prouvés par T51/T54 et modification, prolongation, suppression par lien secret prouvées par T74, T80, T46 |
| T111 | R27, RA-08_ad_extension-05 (préalable) | prouvé | `2026-12-08` (noté `<exp3>`) ; `<idm>` = 4 et `<codem>` relus en base, T50 ne retrouvant plus l'annonce renommée par T74 |
| T112 | RA-08_ad_extension-05 | prouvé | 200 ; « Your ad's expiry has been succesfuly extended. » pour 3 jours, durée absente de la table `expiry` |
| T113 | RA-08_ad_extension-05 (effet en base) | prouvé | `3` |
| T114 | Pages & routes · `/ad-list.php` (liens du Pager) | prouvé | 200 ; `<div id="pager">` présent |
| T115 | Endpoints · `GET /ad-list.php` (paramètres inutilisés) | prouvé | `id="form_search"` présent ; « 12 ads found » avec et sans `name`, `showform`, `showtotal`, `showback` |
| T116 | Cas limite « Mention newsletter du dépôt » | prouvé | « You'll receive our email newsletters and account updates. » présent ; aucun `name='newsletter'` |
| T117 | Comportement « Pré-remplissage du dépôt pour un membre » (préalable) | prouvé | téléphone, ville et site web du profil du membre de test : tous vides |
| T118 | Comportement « Pré-remplissage du dépôt pour un membre », D33 | prouvé | `telephone`, `city` et `webpage` pré-remplis à la valeur vide du profil ; D33 non probant ici (site web du profil vide) |
| T119 | Cas limite « Prix décimal ou non numérique » (préalable) | prouvé | « Your ad has been succesfuly modified! » |
| T120 | Cas limite « Prix décimal ou non numérique », D31 | prouvé | « $ a.bcd » présent ; « $ abcd » absent |
| T121 | D34 (préalable : compte jetable à bannir) | prouvé | « Your registration has been successful! » (relance, `<unique>` = `u141150`) |
| T122 | D34 (préalable) | prouvé | `30` (noté `<iid>`) |
| T123 | D34 (bannissement du compte jetable) | prouvé | « The user has been banned succesfuly. » |
| T124 | D34 (préalable) | prouvé | `1` |
| T125 | RA-01_ad_placement-22, D34 | prouvé | « Your ad has been placed successfuly!(Id: » suivi d'un vrai identifiant ; « 666666 » absent : l'adresse IP bannie ne bloque pas le dépôt |
| T126 | RA-01_ad_placement-22 (effet en base) | prouvé | `1` |
| T127 | D34 (remise en état) | prouvé | `200` |
| T128 | D34 (remise en état) | prouvé | `0` (`user_ban` vide après le passage) |
| T129 | RA-01_ad_placement-23, D35 | prouvé | « Your ad has been placed successfuly!(Id: » (rejoué après correction du test : `dd<unique>@a.example.com` était refusé par « The format of your email is incorrect. », le domaine `a.` n'ayant qu'un caractère, `ad-placement.php:49` ; `<unique>` = `u141210`) |
| T130 | RA-01_ad_placement-23, D35 | prouvé | « Your ad has been placed successfuly!(Id: » (même correction) |
| T131 | RA-01_ad_placement-23, D35 (effet en base) | prouvé | `2` : deux comptes d'identifiant `ddu141` créés |
| T132 | D36 (préalable : compte jetable) | prouvé | « Your registration has been successful! » (`<unique>` = `u141732`) |
| T133 | D36 (préalable) | prouvé | `34` (noté `<mid>`) |
| T134 | D36 (session ouverte avant le bannissement) | prouvé | connexion du compte jetable dans le fichier de session du visiteur (réponse 302 sans corps, attendue) |
| T135 | D36 (bannissement) | prouvé | « The user has been banned succesfuly. » |
| T136 | RA-01_ad_placement-24, D36 | prouvé | avec la session du compte banni et l'e-mail du formulaire remplacé : « Your ad has been placed successfuly! » et « See Ad » ; « 666666 » absent |
| T137 | RA-01_ad_placement-24 (effet en base) | prouvé | `1/1` : annonce active portant l'e-mail banni de la session |
| T138 | D36 (remise en état) | prouvé | `200` |
| T139 | D36 (remise en état) | prouvé | `0` (`user_ban` vide après le passage) |
