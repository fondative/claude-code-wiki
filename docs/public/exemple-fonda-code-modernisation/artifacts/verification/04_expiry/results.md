# Résultats des tests de 04_expiry

Joués le 2026-11-24 sur http://localhost:8080 (Docker local, environnement de test), rôles visiteur, `ACT-member`, `ACT-admin`. `<unique>` = `u111635`. Scénarios d'écran joués avec `ACT-admin` (et `acces-refuse` rejoué en visiteur).

| Test | Point | Verdict | Preuve |
|---|---|---|---|
| T01 | RA-02_expiry_list-04 | prouvé | `302 http://localhost:8080/admin/index.php` |
| T02 | Contrôle d'accès · création | prouvé | `302` |
| T03 | Contrôle d'accès · modification | prouvé | `302` |
| T04 | RA-02_expiry_list-05 | prouvé | `302 http://localhost:8080/admin/index.php` |
| T05 | RA-03_expiry_create-08 | prouvé | `302` |
| T06 | RA-04_expiry_edit-09 | prouvé | `302` |
| T07 | RA-02_expiry_list-01 | prouvé | 200 ; trouvé « Period (days) » trouvé « Operations » trouvé « 1 week » trouvé « 7 » |
| T08 | RA-01_expiry_options-01 | prouvé | 200 ; trouvé « <option value='7'>1 week</option> » |
| T09 | RA-03_expiry_create-02 | prouvé | 200 ; trouvé « The name field is required. » trouvé « Invalid or no period given. » |
| T10 | RA-03_expiry_create-03 | prouvé | 200 ; trouvé « Invalid name. » absent « created succesfuly » |
| T11 | RA-03_expiry_create-03 | prouvé | 200 ; trouvé « Invalid name. » |
| T12 | RA-03_expiry_create-05 | prouvé | 200 ; trouvé « The max. period is 999. » |
| T13 | RA-03_expiry_create-04 | prouvé | 200 ; trouvé « Invalid or no period given. » trouvé « value='abc' » |
| T14 | Effet de bord · expiry (D1) | prouvé | `0` avant T15, `0` après (relu après T15) |
| T15 | D1 | prouvé | « Expiry created succesfuly. » puis « ( id: 0 ) », lien `expiry-edit.php?id=0` |
| T16 | Effet de bord · expiry (RA-03_expiry_create-01) | prouvé | `0` avant T17 ; après T17 la ligne « 45 » existe (T33 lit `2`), soit N + 1 |
| T17 | RA-03_expiry_create-01 | prouvé | 200 ; trouvé « Expiry created succesfuly. » |
| T18 | R7 | prouvé | `45` |
| T19 | Effet de bord · expiry (D2) | prouvé | `1:1,2:2` avant T20 ; après T20 la durée n° 1 garde l'ordre `1` (relu : `1:1`, la n° 2 ayant été supprimée par T34) |
| T20 | RA-06_expiry_reorder-01 | prouvé | `200` |
| T21 | RA-04_expiry_edit-02 | prouvé | « Expiry not exist. » et le sélecteur `name="expiry_get"` (guillemets doubles dans la page ; même élément) |
| T22 | D3 | prouvé | 200 ; trouvé « ( id: 0 ) » trouvé « value='1 week' » |
| T23 | RA-04_expiry_edit-07 | prouvé | 200 ; trouvé « Expiry modified succesfuly. » |
| T24 | Effet de bord · expiry (D3) | prouvé | `0` |
| T25 | RA-04_expiry_edit-03 | prouvé | 200 ; trouvé « The name field is required ! » |
| T26 | RA-04_expiry_edit-04 | prouvé | 200 ; trouvé « Invalid name! » |
| T27 | RA-04_expiry_edit-05 | prouvé | 200 ; trouvé « Expiry modified succesfuly. » |
| T28 | D4 | prouvé | `1-week/0` |
| T29 | RA-04_expiry_edit-06 | prouvé | 200 ; trouvé « Expiry modified succesfuly. » |
| T30 | D5 | prouvé | `abcdefghijklmnopqrst/1000` |
| T31 | RA-04_expiry_edit-01 | prouvé | 200 ; trouvé « Expiry modified succesfuly. » |
| T32 | Effet de bord · expiry (RA-04_expiry_edit-01) | prouvé | `1 week/7` |
| T33 | Effet de bord · expiry (préalable à T34) | prouvé | `2` |
| T34 | RA-05_expiry_delete-01 | prouvé | 200 ; la ligne « 45 » n'apparaît plus, aucun message « succes » dans la page |
| T35 | Effet de bord · expiry (RA-05_expiry_delete-01) | prouvé | `0` |
| T36 | RA-05_expiry_delete-03 | prouvé | `200` |
| T37 | Effet de bord · expiry (RA-05_expiry_delete-03) | prouvé | `1` avant T36 (après T34) et `1` après |
| T38 | RA-05_expiry_delete-06 | prouvé | `302` |
| T39 | RA-06_expiry_reorder-03 | prouvé | `302` |
| duree-liste/defaut | R3 | prouvé | `captures/admin/duree-liste-defaut@1280.png` |
| duree-liste/acces-refuse | R1 | prouvé | rejoué après correction de la portée (`#content, #form_login`) : atteint en visiteur et en admin, `captures/visiteur/duree-liste-acces-refuse@1280.png` |
| duree-liste/tri-sans-effet | D2 | prouvé | `captures/admin/duree-liste-tri-sans-effet@1280.png` |
| duree-creation/defaut | R5 | prouvé | `captures/admin/duree-creation-defaut@1280.png` |
| duree-creation/vide-soumis | R5 | prouvé | `captures/admin/duree-creation-vide-soumis@1280.png` |
| duree-creation/nom-invalide | R5 | prouvé | `captures/admin/duree-creation-nom-invalide@1280.png` |
| duree-creation/periode-trop-longue | R6 | prouvé | `captures/admin/duree-creation-periode-trop-longue@1280.png` |
| duree-creation/succes | R7 | prouvé | `captures/admin/duree-creation-succes@1280.png` |
| duree-creation/faux-succes | D1 | prouvé | `captures/admin/duree-creation-faux-succes@1280.png` |
| duree-edition/defaut | R8 | prouvé | `captures/admin/duree-edition-defaut@1280.png` |
| duree-edition/inexistante | R8 | prouvé | `captures/admin/duree-edition-inexistante@1280.png` |
| duree-edition/sans-id | D3 | prouvé | `captures/admin/duree-edition-sans-id@1280.png` |
| duree-edition/faux-succes-sans-id | D3 | prouvé | `captures/admin/duree-edition-faux-succes-sans-id@1280.png` |
| duree-edition/nom-vide | R9 | prouvé | `captures/admin/duree-edition-nom-vide@1280.png` |
| duree-edition/nom-invalide | R9 | prouvé | `captures/admin/duree-edition-nom-invalide@1280.png` |
| duree-edition/succes | R9 | prouvé | `captures/admin/duree-edition-succes@1280.png` |
| T40 | R13 (préalable à T41) | prouvé | `1` (noté `<ad>`) |
| T41 | R13 · option fixe « 0 » de la prolongation en administration | prouvé | commande refusée telle quelle (`\| grep` interdit) : seule la partie `curl` a été jouée, la comparaison faite par la session ; `<select name='extend'>` commence par `<option value='0'>0</option>`, puis `value='7'` « 1 week » et `value='60'` (durée laissée par le scénario de création) |

Relus, non testés : voir la fin de `checks.md` (table vide, plus de 10 durées, confirmations JavaScript, D6 à D9).
