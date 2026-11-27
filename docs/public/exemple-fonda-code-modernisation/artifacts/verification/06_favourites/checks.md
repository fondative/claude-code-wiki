# Tests de 06_favourites

Connexion `ACT-member` : `curl -s -c "$JAR" -o /dev/null --data-urlencode "login=Login" --data-urlencode "username=$RECODE_ROLE_MEMBER_USER" --data-urlencode "password=$RECODE_ROLE_MEMBER_PASSWORD" <url>/user-login.php`

Connexion `ACT-admin` : `curl -s -c "$JAR" -o /dev/null --data-urlencode "login=Login" --data-urlencode "username=$RECODE_ROLE_ADMIN_USER" --data-urlencode "password=$RECODE_ROLE_ADMIN_PASSWORD" <url>/user-login.php` (la session du site vaut pour l'administration : même `$_SESSION['userid']`)

Préconditions : l'annonce d'exemple n° 1 « Molestie velit consectetur » existe et est active (`db-sample.sql:31-32`) ; l'annonce n° 999999 n'existe pas ; le compte `ACT-member` n'a **aucun favori actif** au départ (la base d'exemple n'a aucune ligne `favourite`). Les tests se jouent **dans l'ordre des identifiants** : T10 à T21 puis T25 à T27 s'enchaînent, T09 les encadre (N = valeur lue avant T10). T16, T21 et T27 remettent le membre sans favori. T25 et T26 partent chacun d'un fichier de cookies neuf (visiteur sans session) ; la connexion y est faite par la commande elle-même, avec le `Referer` de la page des favoris. Si T07 ne lit pas « You have no favourites. », les attendus « You have no favourites. » de T14, T16, T17, T19, T21 et T27 deviennent « absent « Molestie velit consectetur » ».

| ID | Point de l'analyse | Rôle | Écrit | Commande | Attendu |
|---|---|---|---|---|---|
| T01 | RA-01_favourite_list-07 | visiteur | non | `curl -s -w '%{http_code}' <url>/user-favourites.php` | 200 ; contient « Please log in to use this function » ; absent « You have no favourites. » |
| T02 | RA-03_favourite_entry_points-05 | visiteur | non | `curl -s <url>/ad-list.php` | absent `user-favourites.php'>Favourites` ; contient `form_user_login` |
| T03 | RA-03_favourite_entry_points-03 | visiteur | non | `curl -s '<url>/ad.php?id=1'` | contient « Add to favourites » et `user-favourites.php?id=1` |
| T04 | Effet de bord · favourite (RA-02_favourite_toggle-04) | — | non | `SELECT COUNT(*) FROM favourite WHERE user_id = 0` | `0` avant T05, `0` après |
| T05 | RA-02_favourite_toggle-04 | visiteur | non | `curl -s '<url>/user-favourites.php?id=1'` | contient « Please log in to use this function » ; absent « Molestie velit consectetur » |
| T06 | RA-03_favourite_entry_points-04 | ACT-member | non | `curl -s -b "$JAR" <url>/ad-list.php` | contient `user-favourites.php'>Favourites` |
| T07 | RA-01_favourite_list-02 | ACT-member | non | `curl -s -b "$JAR" <url>/user-favourites.php` | contient « You have no favourites. » |
| T08 | RA-03_favourite_entry_points-01 | ACT-member | non | `curl -s -b "$JAR" '<url>/ad.php?id=1'` | contient « Add to favourites » ; absent « Remove from favourites » |
| T09 | Effet de bord · favourite (R3, R4, R5) | — | non | `SELECT COUNT(*) FROM favourite WHERE ad_id = 1` | N avant T10 ; N + 1 après T10 ; N + 1 après T11 ; N après T14 ; N + 1 après T15 ; N après T16 ; N + 1 après T20 ; N après T21 ; N après T25 ; N + 1 après T26 ; N après T27 |
| T10 | RA-02_favourite_toggle-01 | ACT-member | oui | `curl -s -b "$JAR" '<url>/user-favourites.php?id=1'` | contient « Molestie velit consectetur » et `ad.php?id=1` ; absent « You have no favourites. » (RA-01_favourite_list-01) |
| T11 | RA-02_favourite_toggle-02 | ACT-member | oui | `curl -s -b "$JAR" '<url>/user-favourites.php?id=1'` | contient « Molestie velit consectetur » ; T09 reste N + 1 |
| T12 | RA-03_favourite_entry_points-02 | ACT-member | non | `curl -s -b "$JAR" '<url>/ad.php?id=1'` | contient « Remove from favourites » et `user-favourites.php?remove=1&amp;id=1` |
| T13 | R10 | ACT-member | non | `curl -s -b "$JAR" -o /dev/null -w '%{http_code} %{redirect_url}' '<url>/user-favourites.php?id=1'` | `200`, aucune redirection (l'annonce est déjà favorite : aucune écriture) |
| T14 | RA-02_favourite_toggle-06 | ACT-member | oui | `curl -s -b "$JAR" '<url>/user-favourites.php?remove=1&id=1'` | contient « You have no favourites. » ; absent « Molestie velit consectetur » |
| T15 | D1 | ACT-member | oui | `curl -s -b "$JAR" '<url>/user-favourites.php?remove=1&id=1'` | contient « Molestie velit consectetur » (l'annonce non favorite est **ajoutée**, RA-02_favourite_toggle-07) |
| T16 | RA-02_favourite_toggle-06 | ACT-member | oui | `curl -s -b "$JAR" '<url>/user-favourites.php?remove=1&id=1'` | contient « You have no favourites. » (remise à l'état initial) |
| T17 | RA-02_favourite_toggle-03 | ACT-member | non | `curl -s -b "$JAR" -w '%{http_code}' '<url>/user-favourites.php?id=999999'` | 200 ; contient « You have no favourites. » ; aucun message d'erreur |
| T18 | Effet de bord · favourite (R2) | — | non | `SELECT COUNT(*) FROM favourite WHERE ad_id = 999999` | `0` après T17 |
| T19 | R2 | ACT-member | non | `curl -s -b "$JAR" '<url>/user-favourites.php?id=abc'` | contient « You have no favourites. » ; T09 reste N |
| T20 | Endpoint `POST /user-favourites.php` | ACT-member | oui | `curl -s -b "$JAR" --data-urlencode "id=1" <url>/user-favourites.php` | contient « Molestie velit consectetur » ; T09 passe à N + 1 |
| T21 | Endpoint `POST /user-favourites.php` (retrait) | ACT-member | oui | `curl -s -b "$JAR" --data-urlencode "id=1" --data-urlencode "remove=1" <url>/user-favourites.php` | contient « You have no favourites. » ; T09 revient à N |
| T22 | RA-01_favourite_list-08 | ACT-admin | non | `curl -s -b "$JAR" <url>/user-favourites.php` | absent « Please log in to use this function » |
| T23 | RA-03_favourite_entry_points-06 | ACT-admin | non | `curl -s -b "$JAR" <url>/admin/ad-list.php` | contient `ad-list.php` (menu affiché) ; absent `favourite-list.php` |
| T24 | R13 | ACT-admin | non | `curl -s -b "$JAR" -o /dev/null -w '%{http_code}' <url>/admin/favourite-list.php` | `404` |
| T25 | D7 (redirection après connexion) | visiteur puis ACT-member | non | `curl -s -c "$JAR_D7" -o /dev/null -w '%{http_code} %{redirect_url}' -e '<url>/user-favourites.php?id=1' --data-urlencode "login=Login" --data-urlencode "username=$RECODE_ROLE_MEMBER_USER" --data-urlencode "password=$RECODE_ROLE_MEMBER_PASSWORD" <url>/user-login.php` (nouveau fichier de cookies `$JAR_D7`, vide) | `302 <url>/user-favourites.php?id=1` ; T09 reste N |
| T26 | RA-02_favourite_toggle-11 (D7) | visiteur puis ACT-member | oui | `curl -s -L -c "$JAR_D7B" -b "$JAR_D7B" -e '<url>/user-favourites.php?id=1' --data-urlencode "login=Login" --data-urlencode "username=$RECODE_ROLE_MEMBER_USER" --data-urlencode "password=$RECODE_ROLE_MEMBER_PASSWORD" <url>/user-login.php` (nouveau fichier de cookies `$JAR_D7B`, vide ; curl suit la 302 en GET) | contient « Molestie velit consectetur » ; absent « Please log in to use this function » ; T09 passe à N + 1 |
| T27 | Remise à l'état initial après T26 | ACT-member | oui | `curl -s -b "$JAR_D7B" '<url>/user-favourites.php?remove=1&id=1'` | contient « You have no favourites. » ; T09 revient à N |

Non testés ici (relus seulement) : la pagination au-delà de 15 favoris et D2 (jeu de 16 annonces actives à fournir), l'annonce devenue inactive (D4, exige de désactiver une annonce), les lignes orphelines après suppression (D5), les doublons concurrents (D6), l'ordre d'affichage (R8, exige plusieurs favoris sponsorisés ou modifiés à des dates distinctes), la requête intersite (D3), et l'absence de `id`/`remove` dans les liens de pagination après un `POST /user-favourites.php` (même jeu de 16 annonces actives à fournir ; relu : `Pager/Common.php:148`, `:1032-1036`).
