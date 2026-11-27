# Résultats des tests de 02_categories

Joués le 2026-11-24 sur http://localhost:8080 (Docker local, environnement de test), rôles visiteur, `ACT-member`, `ACT-admin`. `<unique>` = `u112242`. Une ligne `T<n>@après-T<m>` est la requête rejouée après le test qu'elle encadre.

| Test | Point | Verdict | Preuve |
|---|---|---|---|
| T01 | Contrôle d'accès · page publique des catégories | prouvé | `200` |
| T02 | RA-06_public_category_list-01 | prouvé | 200 ; trouvé « ad-list.php?category=dummy-category&amp;pageID=0 » trouvé « Dummy Category » |
| T03 | Effet de bord · category (précondition de T04) | prouvé | `1` |
| T04 | RA-06_public_category_list-04, R1, D11 | prouvé | rejoué après correction : 200 ; trouvé « Dummy Category » absent « class='sub-category' » absent « Sub Category » |
| T05 | RA-07_category_selector-01, R15, D11 | prouvé | rejoué après correction : 200 ; trouvé « >Dummy Category</option> » absent « &nbsp;&nbsp;-&nbsp; » |
| T06 | Contrôle d'accès · liste d'administration | prouvé | `302 http://localhost:8080/admin/index.php` |
| T07 | Contrôle d'accès · création | prouvé | `302 http://localhost:8080/admin/index.php` |
| T08 | Contrôle d'accès · modification | prouvé | `302 http://localhost:8080/admin/index.php` |
| T09 | RA-02_admin_category_list-05 | prouvé | `302 http://localhost:8080/admin/index.php` |
| T10 | RA-01_admin_category_create-10 | prouvé | `302` |
| T11@après-T10 | RA-01_admin_category_create-10 · category | prouvé | `0` |
| T11 | RA-01_admin_category_create-10 · category | prouvé | `0` |
| T12 | RA-05_admin_category_order-07, RA-04_admin_category_delete-05 | prouvé | `302` |
| T13 | RA-02_admin_category_list-01 | prouvé | 200 ; trouvé « <th>Operations</th> » trouvé « Subcategories( » |
| T14 | RA-02_admin_category_list-02 | prouvé | 200 ; trouvé « Sub Category » trouvé « class='up-one-level' » absent « Subcategories( » |
| T15 | RA-02_admin_category_list-03 | prouvé | rejoué après correction : 200 ; trouvé « No records. » |
| T16 | RA-01_admin_category_create-03 | prouvé | 200 ; trouvé « The name field is required ! » trouvé « The slug field is required ! » |
| T17 | RA-01_admin_category_create-04 | prouvé | 200 ; trouvé « Invalid name! » absent « created succesfuly » |
| T18 | RA-01_admin_category_create-05 | prouvé | 200 ; trouvé « Invalid slug! » absent « created succesfuly » |
| T19 | RA-01_admin_category_create-11 | prouvé | 200 ; trouvé « value='maison-jardin' » trouvé « value='Maison Jardin' » absent « created succesfuly » |
| T20 | RA-01_admin_category_create-12 | prouvé | 200 ; trouvé « Invalid name! » |
| T21 | RA-01_admin_category_create-06 | prouvé | 200 ; trouvé « Category created succesfuly. » |
| T22@après-T21 | R3 · category | prouvé | `1` |
| T22 | R3 · category | prouvé | `1` |
| T23 | RA-01_admin_category_create-07, D4 | prouvé | 200 ; trouvé « Category created succesfuly. » |
| T24@après-T23 | D4 · category | prouvé | `2` |
| T24 | D4 · category | prouvé | `2` |
| T25 | RA-01_admin_category_create-08, D5 | prouvé | 200 ; trouvé « Category created succesfuly. » |
| T26@après-T25 | D5 · category | prouvé | `1` |
| T26 | D5 · category | prouvé | `1` |
| T27 | RA-06_public_category_list-03 | prouvé | 200 ; « Orphelin u112242 » absent de la page publique |
| T28 | RA-01_admin_category_create-09, D6 | prouvé | 200 ; trouvé « Category created succesfuly. » |
| T29@après-T28 | D6 · category | prouvé | `50` |
| T29 | D6 · category | prouvé | `50` |
| T30 | RA-03_admin_category_edit-01, R17 | prouvé | rejoué après correction : 200 ; trouvé « ( id: 0 ) » trouvé « name='category_edit' » absent « name="category_get" » |
| T31 | RA-03_admin_category_edit-02 | prouvé | 200 ; trouvé « Category not exist. » |
| T32 | RA-03_admin_category_edit-03, R9 | prouvé | 200 ; trouvé « ( id: 1 ) » trouvé « name='category_edit' » absent « <select name='parent'> » |
| T33 | RA-03_admin_category_edit-05, R9 | prouvé | 200 ; trouvé « <select name='parent'> » trouvé « selected='selected'>Dummy Category » absent « >None</option> » |
| T34 | RA-03_admin_category_edit-07 | prouvé | 200 ; trouvé « The name field is required ! » trouvé « The slug field is required ! » |
| T43 | RA-04_admin_category_delete-04, D2 | prouvé | `200` |
| T35 | RA-03_admin_category_edit-06 | prouvé | `0` après le scénario `admin-categorie-modification` |
| T36 | RA-03_admin_category_edit-03 · category | prouvé | `1` |
| T37 | RA-03_admin_category_edit-04, R10 · category | prouvé | `1` |
| T38 | RA-04_admin_category_delete-02, D1 · category | prouvé | `1` |
| T39 | RA-04_admin_category_delete-01 · category | prouvé | `0` |
| T40 | RA-05_admin_category_order-01, R12 · category | prouvé | `1` |
| T41 | RA-05_admin_category_order-04, D3 · category | prouvé | `1` |
| T42 | RA-05_admin_category_order-05, D3 · category | prouvé | `0` |
| categories/defaut | R14 | prouvé | `captures/visiteur/categories-defaut@1280.png` |
| admin-categories/racines | R13 | prouvé | rejoué : `captures/admin/admin-categories-racines@1280.png` |
| admin-categories/sous-categories | R13 | prouvé | rejoué : `captures/admin/admin-categories-sous-categories@1280.png` |
| admin-categories/vide | R13 | prouvé | rejoué : `captures/admin/admin-categories-vide@1280.png` |
| admin-categories/acces-refuse | R16 | prouvé | rejoué : `captures/visiteur/admin-categories-acces-refuse@1280.png` |
| admin-categories/suppression | D1 | prouvé | rejoué : `captures/admin/admin-categories-suppression@1280.png` |
| admin-categories/deplacement-haut | R12 | prouvé | rejoué : `captures/admin/admin-categories-deplacement-haut@1280.png` |
| admin-categories/rechargement-deplacement | D3 | prouvé | rejoué : `captures/admin/admin-categories-rechargement-deplacement@1280.png` |
| admin-categories/lien-sous-categories | D3 | prouvé | rejoué : `captures/admin/admin-categories-lien-sous-categories@1280.png` |
| admin-categorie-creation/defaut | R8 | prouvé | `captures/admin/admin-categorie-creation-defaut@1280.png` |
| admin-categorie-creation/vide-soumis | R4 | prouvé | `captures/admin/admin-categorie-creation-vide-soumis@1280.png` |
| admin-categorie-creation/nom-invalide | R4 | prouvé | `captures/admin/admin-categorie-creation-nom-invalide@1280.png` |
| admin-categorie-creation/slug-invalide | R5 | prouvé | `captures/admin/admin-categorie-creation-slug-invalide@1280.png` |
| admin-categorie-creation/slug-genere | R7 | prouvé | `captures/admin/admin-categorie-creation-slug-genere@1280.png` |
| admin-categorie-creation/generation-nom-invalide | R7 | prouvé | `captures/admin/admin-categorie-creation-generation-nom-invalide@1280.png` |
| admin-categorie-creation/succes | R3 | prouvé | `captures/admin/admin-categorie-creation-succes@1280.png` |
| admin-categorie-creation/succes-sous-categorie | R8 | prouvé | `captures/admin/admin-categorie-creation-succes-sous-categorie@1280.png` |
| admin-categorie-modification/saisie-id | R17 | non testé | état retiré du scénario après correction : il suppose une table vide (à fournir) ; l'ancienne capture montrait en fait l'état `sans-id` |
| admin-categorie-modification/inexistante | R17 | prouvé | rejoué : `captures/admin/admin-categorie-modification-inexistante@1280.png` |
| admin-categorie-modification/racine | R9 | prouvé | rejoué : `captures/admin/admin-categorie-modification-racine@1280.png` |
| admin-categorie-modification/sous-categorie | R9 | prouvé | rejoué : `captures/admin/admin-categorie-modification-sous-categorie@1280.png` |
| admin-categorie-modification/vide-soumis | R4 | prouvé | rejoué : `captures/admin/admin-categorie-modification-vide-soumis@1280.png` |
| admin-categorie-modification/succes | R9 | prouvé | rejoué : `captures/admin/admin-categorie-modification-succes@1280.png` |
| admin-categorie-modification/changement-parent | R10 | prouvé | rejoué : `captures/admin/admin-categorie-modification-changement-parent@1280.png` |
| T44 | RA-03_admin_category_edit-11, D13 | prouvé | rejoué après correction : 200 ; trouvé « ( id: 0 ) » trouvé « Category modified succesfuly. » |
| T45 | RA-03_admin_category_edit-11, D13 · category | prouvé | rejoué après correction : `0` |
| T46 | RA-01_admin_category_create-14, D12 | prouvé | rejoué après correction : 200 ; trouvé « Invalid name! » trouvé « value='x' data-xss='u114624' » |
| T47 | RA-03_admin_category_edit-13, D12 | prouvé | rejoué après correction : 200 ; trouvé « Invalid name! » trouvé « value='x' data-xss='u114624' » |
| T48 | RA-03_admin_category_edit-13 · category | prouvé | rejoué après correction : `0` |
| T49 | RA-03_admin_category_edit-11, D13 · category | prouvé | rejoué après correction : `0` |
| admin-categorie-modification/sans-id | R17 | prouvé | rejoué : `captures/admin/admin-categorie-modification-sans-id@1280.png` |
| admin-categorie-modification/faux-succes | D13 | prouvé | rejoué : `captures/admin/admin-categorie-modification-faux-succes@1280.png` |
