# Résultats des tests de 01_static_content

Joués le 2026-11-24 sur http://localhost:8080 (Docker local, environnement de test), rôles visiteur, `ACT-member`, `ACT-admin`. `<unique>` = `u112019`. Une ligne `T<n>@après-T<m>` est la requête rejouée après le test qu'elle encadre.

| Test | Point | Verdict | Preuve |
|---|---|---|---|
| T01 | RA-02_public_page-01 | prouvé | 200 ; trouvé « Term of Use » trouvé « <br /> » |
| T02 | RA-02_public_page-03 | prouvé | `HTTP 200` ; le bloc `<div id="static">` ne contient que des blancs |
| T03 | RA-02_public_page-04 | prouvé | 200 ; trouvé « Abuse report: » trouvé « $adid » trouvé « $report » |
| T04 | RA-03_footer_links-01 | prouvé | rejoué après correction du test (vise `ad-list.php`) : 200 ; trouvé `static-content.php?slug=terms-of-use'>Terms of Use</a>` puis `static-content.php?slug=privacy-policy'>Privacy Policy</a>` |
| T05 | RA-03_footer_links-02 | prouvé | 200 ; absent « slug=ad-activation-email » absent « slug=abuse-report » absent « slug=user-registration-email » |
| T06 | RA-04_admin_list-05 | prouvé | `302 http://localhost:8080/admin/index.php` |
| T07 | RA-04_admin_list-05 | prouvé | `302 http://localhost:8080/admin/index.php` |
| T08 | RA-04_admin_list-01, RA-04_admin_list-02 | prouvé | 200 ; trouvé « Operations » trouvé « static-content-edit.php?id=1 » trouvé « ?d=7&t= » absent « ?d=1&t= » absent « ?d=6&t= » |
| T09 | RA-06_admin_create-07 | prouvé | `302 http://localhost:8080/admin/index.php` |
| T10 | RA-06_admin_create-07 | prouvé | `302 http://localhost:8080/admin/index.php` |
| T11 | RA-07_admin_edit-10 | prouvé | `302 http://localhost:8080/admin/index.php` |
| T12 | RA-07_admin_edit-10 | prouvé | `302 http://localhost:8080/admin/index.php` |
| T13 | RA-06_admin_create-07 | prouvé | `302` |
| T14 | Effet de bord · static-content (T13) | prouvé | `0` |
| T15 | RA-06_admin_create-02 | prouvé | 200 ; trouvé « The title field is required ! » trouvé « The slug field is required ! » |
| T16 | RA-06_admin_create-03 | prouvé | 200 ; trouvé « Invalid title! » absent « created succesfuly » |
| T17 | RA-06_admin_create-03 | prouvé | 200 ; trouvé « Invalid title! » |
| T18 | RA-06_admin_create-04 | prouvé | 200 ; trouvé « Invalid slug! » absent « Invalid title! » |
| T19 | RA-06_admin_create-08, RA-06_admin_create-09 | prouvé | 200 ; absent « Corps saisi » trouvé « value='hello-world' » trouvé « value='Hello World' » trouvé « <ul class='errors'></ul> » trouvé « name='content'></textarea> » |
| T20 | RA-06_admin_create-10 | prouvé | 200 ; trouvé « Invalid title! » |
| T41 | RA-06_admin_create-11 | prouvé | 200 ; absent « Invalid title! » trouvé « value='hello-world-and-a-long-title' » |
| T21 | Effet de bord · static-content (création) | prouvé | `0` |
| T22 | RA-06_admin_create-01 | prouvé | 200 ; trouvé « Static Content created succesfuly. » trouvé « static-content-edit.php?id= » absent « value='Test u112019' » |
| T21@après-T22 | Effet de bord · static-content (création) | prouvé | `1` |
| T23 | RA-06_admin_create-06, RA-06_admin_create-05 | prouvé | 200 ; trouvé « Static Content created succesfuly. » |
| T21@après-T23 | Effet de bord · static-content (création) | prouvé | `2` |
| T24 | RA-01_content_lookup-01, RA-01_content_lookup-03 | prouvé | 200 ; trouvé « Premier u112019 » ; le pied de page contient 2 fois `slug=tu112019'` |
| T25 | Effet de bord · static-content (lecture de `<id>`) | prouvé | `9` |
| T26 | RA-07_admin_edit-01 | prouvé | 200 ; trouvé « ( id: 9 ) », « value='Test u112019' », « value='tu112019' », « Premier u112019 » |
| T27 | RA-07_admin_edit-05 | prouvé | 200 ; trouvé « ( id: 0 ) » trouvé « value='Ad activation email' » |
| T28 | RA-07_admin_edit-04 | prouvé | 200 ; trouvé « Static Content not exist. » trouvé « name='id' id='id' » |
| T29 | RA-07_admin_edit-03 | prouvé | 200 ; trouvé « The title field is required ! » trouvé « The slug field is required ! » |
| T30 | RA-07_admin_edit-02 | prouvé | 200 ; trouvé « Static Content modified succesfuly. » trouvé « value='Modif u112019' » |
| T31@après-T30 | Effet de bord · static-content (modification) | prouvé | `1` |
| T31 | Effet de bord · static-content (modification) | prouvé | `1` après T30 (la mesure avant T30 n’a pas été prise : le titre « Modif u112019 » est unique à ce passage) |
| T32 | RA-07_admin_edit-06 | prouvé | 200 ; trouvé « Static Content modified succesfuly. » |
| T33 | Effet de bord · static-content (D1) | prouvé | `0` |
| T34 | RA-05_admin_delete-04 | prouvé | `302` |
| T35 | Effet de bord · static-content (suppression) | prouvé | `1` |
| T36 | RA-05_admin_delete-01, RA-05_admin_delete-03 | prouvé | `200` |
| T35@après-T36 | Effet de bord · static-content (suppression) | prouvé | `0` |
| T37 | RA-05_admin_delete-05 | prouvé | 200 ; « Modifie u112019 » absent ; le pied de page contient 1 fois `slug=tu112019'` |
| T38 | RA-05_admin_delete-02 | prouvé | `200` |
| T39@après-T38 | Effet de bord · static-content (R7) | prouvé | `1` |
| T39 | Effet de bord · static-content (R7) | prouvé | `1` |
| T40 | Effet de bord · static-content (lecture de `<id2>`) | prouvé | `10` |
| T42 | RA-05_admin_delete-01 (nettoyage du doublon) | prouvé | `200` |
| T21@après-T42 | Effet de bord · static-content (création) | prouvé | `0` |
| page-contenu/defaut | R3 | prouvé | `captures/visiteur/page-contenu-defaut@1280.png` |
| page-contenu/slug-inconnu | D7 | prouvé | `captures/visiteur/page-contenu-slug-inconnu@1280.png` |
| page-contenu/modele-email | D6 | prouvé | `captures/visiteur/page-contenu-modele-email@1280.png` |
| pied-de-page/defaut | R6 | prouvé | `captures/visiteur/pied-de-page-defaut@1280.png` |
| admin-contenus/defaut | R9 | prouvé | `captures/admin/admin-contenus-defaut@1280.png` |
| admin-contenus/apres-suppression | R8 | prouvé | `captures/admin/admin-contenus-apres-suppression@1280.png` |
| admin-contenu-creation/defaut | R10 | prouvé | `captures/admin/admin-contenu-creation-defaut@1280.png` |
| admin-contenu-creation/vide-soumis | R10 | prouvé | `captures/admin/admin-contenu-creation-vide-soumis@1280.png` |
| admin-contenu-creation/titre-invalide | R10 | prouvé | `captures/admin/admin-contenu-creation-titre-invalide@1280.png` |
| admin-contenu-creation/slug-invalide | R10 | prouvé | `captures/admin/admin-contenu-creation-slug-invalide@1280.png` |
| admin-contenu-creation/slug-genere | R11 | prouvé | `captures/admin/admin-contenu-creation-slug-genere@1280.png` |
| admin-contenu-creation/generation-titre-invalide | R11 | prouvé | `captures/admin/admin-contenu-creation-generation-titre-invalide@1280.png` |
| admin-contenu-creation/succes | R10 | prouvé | `captures/admin/admin-contenu-creation-succes@1280.png` |
| admin-contenu-edition/defaut | R12 | prouvé | `captures/admin/admin-contenu-edition-defaut@1280.png` |
| admin-contenu-edition/sans-id | D1 | prouvé | `captures/admin/admin-contenu-edition-sans-id@1280.png` |
| admin-contenu-edition/inexistant | R12 | prouvé | `captures/admin/admin-contenu-edition-inexistant@1280.png` |
| admin-contenu-edition/vide-soumis | R12 | prouvé | `captures/admin/admin-contenu-edition-vide-soumis@1280.png` |
| admin-contenu-edition/titre-invalide | R12 | prouvé | `captures/admin/admin-contenu-edition-titre-invalide@1280.png` |
| admin-contenu-edition/slug-invalide | R12 | prouvé | `captures/admin/admin-contenu-edition-slug-invalide@1280.png` |
| admin-contenu-edition/succes | R12 | prouvé | `captures/admin/admin-contenu-edition-succes@1280.png` |
| admin-contenu-edition/faux-succes | D1 | prouvé | `captures/admin/admin-contenu-edition-faux-succes@1280.png` |
| admin-contenu-edition/reinitialise | R13 | prouvé | `captures/admin/admin-contenu-edition-reinitialise@1280.png` |
| T43 | RA-04_admin_list-06, D10 | prouvé | 200 ; trouvé `href='static content-content-create.php'` |
| T44 | RA-04_admin_list-06, D10 | prouvé | 200 ; trouvé `href='static content-content-edit.php'` |
| admin-contenu-creation/entree-generate | RA-06_admin_create-12 | prouvé | `captures/admin/admin-contenu-creation-entree-generate@1280.png` |
