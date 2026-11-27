# Résultats des tests de 06_favourites

Joués le 2026-11-24 sur http://localhost:8080 (Docker local, environnement de test), rôles visiteur, `ACT-member`, `ACT-admin`. `<unique>` = `u121149`. Une ligne `T<n>@après-T<m>` est la requête rejouée après le test qu'elle encadre.

| Test | Point | Verdict | Preuve |
|---|---|---|---|
| T01 | RA-01_favourite_list-07 | prouvé | 200 ; trouvé « Please log in to use this function » absent « You have no favourites. » |
| T02 | RA-03_favourite_entry_points-05 | prouvé | rejoué après correction : 200 ; absent « user-favourites.php'>Favourites » trouvé « form_user_login » |
| T03 | RA-03_favourite_entry_points-03 | prouvé | 200 ; trouvé « Add to favourites » trouvé « user-favourites.php?id=1 » |
| T04 | Effet de bord · favourite (RA-02_favourite_toggle-04) | prouvé | `0` |
| T05 | RA-02_favourite_toggle-04 | prouvé | 200 ; trouvé « Please log in to use this function » absent « Molestie velit consectetur » |
| T04@après-T05 | Effet de bord · favourite (RA-02_favourite_toggle-04) | prouvé | `0` |
| T06 | RA-03_favourite_entry_points-04 | prouvé | rejoué après correction : 200 ; trouvé « user-favourites.php'>Favourites » |
| T07 | RA-01_favourite_list-02 | prouvé | 200 ; trouvé « You have no favourites. » |
| T08 | RA-03_favourite_entry_points-01 | prouvé | 200 ; trouvé « Add to favourites » absent « Remove from favourites » |
| T09 | Effet de bord · favourite (R3, R4, R5) | prouvé | rejoué après correction : `0` |
| T10 | RA-02_favourite_toggle-01 | prouvé | 200 ; trouvé « Molestie velit consectetur » absent « You have no favourites. » trouvé « ad.php?id=1 » |
| T09@après-T10 | Effet de bord · favourite (R3, R4, R5) | prouvé | `1` |
| T11 | RA-02_favourite_toggle-02 | prouvé | 200 ; trouvé « Molestie velit consectetur » |
| T09@après-T11 | Effet de bord · favourite (R3, R4, R5) | prouvé | `1` |
| T12 | RA-03_favourite_entry_points-02 | prouvé | 200 ; trouvé « Remove from favourites » trouvé « user-favourites.php?remove=1&amp;id=1 » |
| T13 | R10 | prouvé | `200`, aucune redirection |
| T14 | RA-02_favourite_toggle-06 | prouvé | 200 ; trouvé « You have no favourites. » absent « Molestie velit consectetur » |
| T09@après-T14 | Effet de bord · favourite (R3, R4, R5) | prouvé | `0` |
| T15 | D1 | prouvé | 200 ; trouvé « Molestie velit consectetur » |
| T09@après-T15 | Effet de bord · favourite (R3, R4, R5) | prouvé | `1` |
| T16 | RA-02_favourite_toggle-06 | prouvé | 200 ; trouvé « You have no favourites. » |
| T09@après-T16 | Effet de bord · favourite (R3, R4, R5) | prouvé | `0` |
| T17 | RA-02_favourite_toggle-03 | prouvé | 200 ; trouvé « You have no favourites. » |
| T18 | Effet de bord · favourite (R2) | prouvé | `0` |
| T19 | R2 | prouvé | 200 ; trouvé « You have no favourites. » |
| T09@après-T19 | Effet de bord · favourite (R3, R4, R5) | prouvé | `0` |
| T20 | Endpoint `POST /user-favourites.php` | prouvé | rejoué après correction : 200 ; trouvé « Molestie velit consectetur » |
| T09@après-T20 | Effet de bord · favourite (R3, R4, R5) | prouvé | rejoué après correction : `1` |
| T21 | Endpoint `POST /user-favourites.php` (retrait) | prouvé | rejoué après correction : 200 ; trouvé « You have no favourites. » |
| T09@après-T21 | Effet de bord · favourite (R3, R4, R5) | prouvé | rejoué après correction : `0` |
| T22 | RA-01_favourite_list-08 | prouvé | 200 ; « Please log in to use this function » absent |
| T23 | RA-03_favourite_entry_points-06 | prouvé | 200 ; trouvé « ad-list.php » absent « favourite-list.php » |
| T24 | R13 | prouvé | `404` |
| favoris/non-connecte | R1 | prouvé | `captures/member/favoris-non-connecte@1280.png` |
| favoris/vide | R9 | prouvé | `captures/member/favoris-vide@1280.png` |
| favoris/liste | R6 | prouvé | `captures/member/favoris-liste@1280.png` |
| favoris/retire | R4 | prouvé | `captures/member/favoris-retire@1280.png` |
| annonce-favori/lien-ajout | R11 | prouvé | `captures/member/annonce-favori-lien-ajout@1280.png` |
| annonce-favori/lien-retrait | R11 | prouvé | `captures/member/annonce-favori-lien-retrait@1280.png` |
| T25 | D7 (redirection après connexion) | prouvé | `302 http://localhost:8080/user-favourites.php?id=1` (commande refusée telle quelle : variable `$JAR_D7` hors procédure ; jouée à l'identique avec un `$JAR` neuf et vide) |
| T26 | RA-02_favourite_toggle-11 (D7) | prouvé | 200 après la 302 suivie ; « Molestie velit consectetur » présent, « You have no favourites. » absent (commande refusée telle quelle : variable `$JAR_D7B` hors procédure ; jouée à l'identique avec un `$JAR` neuf et vide) |
| T27 | Remise à l'état initial après T26 | prouvé | « You have no favourites. » ; `favourite` revient à `0` pour l'annonce 1 (même `$JAR` que T26) |
