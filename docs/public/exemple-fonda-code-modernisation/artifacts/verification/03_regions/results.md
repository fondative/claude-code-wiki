# Résultats des tests de 03_regions

Joués le 2026-11-24 sur http://localhost:8080 (Docker local, environnement de test), rôles visiteur, `ACT-member`, `ACT-admin`. `<unique>` = `u113445`. Une ligne `T<n>@après-T<m>` est la requête rejouée après le test qu'elle encadre.

| Test | Point | Verdict | Preuve |
|---|---|---|---|
| T01 | R16 | prouvé | rejoué après correction (`<unique>` = `u114458`) : 200 ; trouvé « Dummy City » absent « Sub City » trouvé « ad-list.php?region=dummy-city&amp;pageID=0 » absent « class='sub-category' » trouvé « 200 » |
| T02 | RA-06_public_region_list-03 | prouvé | `200` |
| T03 | Contrôle d'accès · lister (visiteur) | prouvé | `302 http://localhost:8080/admin/index.php` |
| T04 | Contrôle d'accès · lister (membre) | prouvé | `302 http://localhost:8080/admin/index.php` |
| T05 | Contrôle d'accès · lister (administrateur) | prouvé | `200` |
| T06 | Contrôle d'accès · créer (visiteur) | prouvé | `302 http://localhost:8080/admin/index.php` |
| T07 | Contrôle d'accès · créer (membre) | prouvé | `302 http://localhost:8080/admin/index.php` |
| T08 | Contrôle d'accès · créer (administrateur) | prouvé | 200 ; trouvé « Create Region » trouvé « <option value='0'>None</option> » trouvé « 200 » |
| T09 | Contrôle d'accès · modifier (visiteur) | prouvé | `302 http://localhost:8080/admin/index.php` |
| T10 | Contrôle d'accès · modifier (membre) | prouvé | `302 http://localhost:8080/admin/index.php` |
| T11 | RA-01_region_create-06 | prouvé | `302` |
| T12 | Effet de bord · region (aucune écriture sans droit) | prouvé | `0` |
| T13 | RA-01_region_create-03 | prouvé | 200 ; trouvé « The name field is required ! » trouvé « The slug field is required ! » absent « created succesfuly » |
| T14 | RA-01_region_create-04 | prouvé | 200 ; trouvé « Invalid name! » absent « created succesfuly » |
| T15 | RA-01_region_create-05 | prouvé | 200 ; trouvé « Invalid slug! » absent « created succesfuly » |
| T16 | RA-01_region_create-10 | prouvé | 200 ; absent « created succesfuly » trouvé « value='haute-savoie' » |
| T17 | RA-01_region_create-11 | prouvé | 200 ; trouvé « Invalid name! » |
| T18 | Effet de bord · region (ordre avant création) | prouvé | `1` |
| T19 | RA-01_region_create-01 | prouvé | rejoué après correction (`<unique>` = `u114458`) : 200 ; trouvé « Region created succesfuly. » trouvé « region-edit.php?id= » |
| T20 | R3 | prouvé | `0` et `2` (m = `1` lu en T18, soit m + 1) |
| T21 | RA-01_region_create-02 | prouvé | rejoué après correction (`<unique>` = `u114458`) : 200 ; trouvé « Region created succesfuly. » |
| T22 | R11 · R3 (fratrie) | prouvé | `1\t1` |
| T23 | RA-06_public_region_list-01 | prouvé | rejoué après correction (`<unique>` = `u114458`) : 200 ; trouvé « Test u114458 » absent « Fils u114458 » trouvé « region=test-u114458&amp;pageID=0 » |
| T24 | RA-01_region_create-07 | prouvé | 200 ; trouvé « Region created succesfuly. » |
| T25 | D7 | prouvé | `2` |
| T26 | RA-01_region_create-08 | prouvé | 200 ; trouvé « Region created succesfuly. » |
| T27 | D8 | prouvé | `999999` |
| T28 | RA-06_public_region_list-04 | prouvé | 200 ; « Orpheline u113445 » absent de la page publique |
| T29 | RA-01_region_create-09 | prouvé | 200 ; trouvé « Region created succesfuly. » |
| T30 | D9 | prouvé | `50\t50` |
| T31 | RA-02_admin_region_list-01 | prouvé | 200 ; trouvé « Dummy City » trouvé « Operations » trouvé « Subcategories( » trouvé « 200 » |
| T32 | RA-02_admin_region_list-02 | prouvé | 200 ; trouvé « Sub City » trouvé « class='up-one-level' » absent « Subcategories( » |
| T33 | RA-02_admin_region_list-03 | prouvé | 200 ; trouvé « No records. » |
| T34 | RA-03_region_edit-02 | prouvé | 200 ; trouvé « ( id: 1 ) » trouvé « value='Dummy City' » absent « <select name='parent'> » |
| T35 | RA-03_region_edit-03 | prouvé | 200 ; trouvé « <select name='parent'> » trouvé « <option value='1' selected='selected'>Dummy City</option> » absent « None » |
| T36 | RA-03_region_edit-06 | prouvé | 200 ; trouvé « Region not exist. » trouvé « <input name='id' type='text' » |
| T38 | RA-03_region_edit-07 | prouvé | 200 ; « ( id: 0 ) » et `<input name='name' type='text' value='Dummy City' />` |
| T39 | D6 | prouvé | 200 ; trouvé « Region modified succesfuly. » |
| T40 | D6 (aucune écriture) | prouvé | `0` |
| T41 | RA-03_region_edit-04 | prouvé | 200 ; trouvé « The name field is required ! » trouvé « The slug field is required ! » absent « modified succesfuly » |
| T42 | RA-03_region_edit-05 | prouvé | 200 ; `value='Sub City'` présent, ni `value='Zzz'` ni « modified succesfuly » |
| T43 | RA-03_region_edit-01 | prouvé | 200 ; trouvé « Region modified succesfuly. » |
| T44 | RA-03_region_edit-08 | prouvé | `302` |
| T45 | Effet de bord · region (aucune écriture sans droit) | prouvé | `Sub City` |
| T46 | Effet de bord · region (ordre avant Down) | prouvé | `1` |
| T47 | RA-04_region_reorder-02 | prouvé | `200` |
| T48 | R13 (Down) | prouvé | `2`, supérieur à x = `1` (T46) |
| T49 | D4 | prouvé | 200 ; trouvé « parent=0&amp;o=1&amp;r=0&amp;d= » |
| T50 | RA-04_region_reorder-01 | prouvé | `1` = x après T49 |
| T51 | RA-04_region_reorder-03 | prouvé | `200` |
| T52 | R13 (sans voisine) | prouvé | `1` = x après T51 |
| T53 | Effet de bord · region (ordres nuls avant D5) | prouvé | `0` |
| T54 | RA-04_region_reorder-05 | prouvé | `200` |
| T55 | D5 | prouvé | `1` = n + 1 (n = `0` en T53) |
| T56 | RA-04_region_reorder-06 | prouvé | `302` |
| T57 | RA-05_region_delete-05 | prouvé | `302` |
| T58 | RA-07_region_selector-04 (volet D13) | prouvé | rejoué après correction (`<unique>` = `u114458`) : 200 ; trouvé « <option value='1'  » absent « <option value='2'  » absent « &nbsp;&nbsp;-&nbsp;Sub City</option> » |
| T59 | RA-07_region_selector-01 | prouvé | rejoué après correction (`<unique>` = `u114458`) : 200 ; trouvé « <option value='1' >Dummy City</option> » absent « &nbsp;&nbsp;-&nbsp;Sub City</option> » |
| T37 | RA-05_region_delete-02 | prouvé | `1` après le scénario `admin-region-edition` (état `supprimee`) |
| regions/defaut | R16 | prouvé | rejoué après correction de l'attendu (racines seules, D13) : `captures/visiteur/regions-defaut@1280.png` |
| admin-regions-liste/defaut | R15 | prouvé | `captures/admin/admin-regions-liste-defaut@1280.png` |
| admin-regions-liste/sous-regions | R15 | prouvé | `captures/admin/admin-regions-liste-sous-regions@1280.png` |
| admin-regions-liste/vide | RA-02_admin_region_list-03 | prouvé | `captures/admin/admin-regions-liste-vide@1280.png` |
| admin-region-creation/defaut | R9 | prouvé | `captures/admin/admin-region-creation-defaut@1280.png` |
| admin-region-creation/vide-soumis | R5 | prouvé | `captures/admin/admin-region-creation-vide-soumis@1280.png` |
| admin-region-creation/nom-invalide | R5 | prouvé | `captures/admin/admin-region-creation-nom-invalide@1280.png` |
| admin-region-creation/slug-invalide | R6 | prouvé | `captures/admin/admin-region-creation-slug-invalide@1280.png` |
| admin-region-creation/slug-genere | R7 | prouvé | `captures/admin/admin-region-creation-slug-genere@1280.png` |
| admin-region-creation/generation-nom-invalide | R7 | prouvé | `captures/admin/admin-region-creation-generation-nom-invalide@1280.png` |
| admin-region-creation/succes | R3 | prouvé | `captures/admin/admin-region-creation-succes@1280.png` |
| admin-region-edition/racine | R10 | prouvé | `captures/admin/admin-region-edition-racine@1280.png` |
| admin-region-edition/sous-region | R10 | prouvé | `captures/admin/admin-region-edition-sous-region@1280.png` |
| admin-region-edition/vide-soumis | R5 | prouvé | `captures/admin/admin-region-edition-vide-soumis@1280.png` |
| admin-region-edition/nom-invalide | R5 | prouvé | `captures/admin/admin-region-edition-nom-invalide@1280.png` |
| admin-region-edition/slug-invalide | R6 | prouvé | `captures/admin/admin-region-edition-slug-invalide@1280.png` |
| admin-region-edition/succes | RA-03_region_edit-01 | prouvé | `captures/admin/admin-region-edition-succes@1280.png` |
| admin-region-edition/inexistante | RA-03_region_edit-06 | prouvé | `captures/admin/admin-region-edition-inexistante@1280.png` |
| admin-region-edition/sans-id | D6 | prouvé | `captures/admin/admin-region-edition-sans-id@1280.png` |
| admin-region-edition/supprimee | R14 | prouvé | `captures/admin/admin-region-edition-supprimee@1280.png` |
| T60 | D13 (précondition) | prouvé | rejoué après correction (`<unique>` = `u114458`) : `3` |
| T61 | D13 (recherche) | prouvé | rejoué après correction (`<unique>` = `u114458`) : 200 ; trouvé « <option value='dummy-city'  » absent « &nbsp;&nbsp;-&nbsp;Sub City</option> » |
| T62 | D14 (création) | prouvé | rejoué après correction (`<unique>` = `u114458`) : 200 ; trouvé « Invalid name! » absent « created succesfuly » trouvé « value='Xu114458' autofocus onfocus='alert(1)' » |
| T63 | D14 (modification) | prouvé | rejoué après correction (`<unique>` = `u114458`) : 200 ; trouvé « Invalid name! » absent « modified succesfuly » trouvé « value='Xu114458' autofocus onfocus='alert(1)' » |
| T64 | Flux Création étape 4 · état `slug-genere` (liste vide) | prouvé | rejoué après correction (`<unique>` = `u114458`) : 200 ; trouvé « <ul class='errors'></ul> » trouvé « value='haute-savoie' » |
| T65 | Cas limite « Génération refusée » | prouvé | rejoué après correction (`<unique>` = `u114458`) : 200 ; trouvé « Invalid name! » absent « value='garde-u114458' » |
