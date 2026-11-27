# Analyse du module 06_favourites — Favoris

## Table des matières

- [Périmètre et fichiers](#périmètre-et-fichiers)
- [Fonctionnalités](#fonctionnalités)
- [Flux d'exécution interne](#flux-dexécution-interne)
  - [Ajout ou retrait d'un favori](#ajout-ou-retrait-dun-favori)
  - [Affichage de la liste des favoris](#affichage-de-la-liste-des-favoris)
  - [Lien favori sur la fiche d'annonce](#lien-favori-sur-la-fiche-dannonce)
- [Règles du métier](#règles-du-métier)
  - [Règles métier implémentées](#règles-métier-implémentées)
  - [Cas limites](#cas-limites)
  - [Comportements conditionnels](#comportements-conditionnels)
  - [Règles de validation](#règles-de-validation)
- [Interfaces exposées](#interfaces-exposées)
  - [Endpoints HTTP](#endpoints-http)
  - [Contrôle d'accès](#contrôle-daccès)
  - [Pages & routes frontend](#pages--routes-frontend)
  - [Écrans et états](#écrans-et-états)
- [Scénarios et règles d'acceptation](#scénarios-et-règles-dacceptation)
  - [`01_favourite_list` — Liste des favoris](#01_favourite_list--liste-des-favoris)
  - [`02_favourite_toggle` — Ajout et retrait d'un favori](#02_favourite_toggle--ajout-et-retrait-dun-favori)
  - [`03_favourite_entry_points` — Accès aux favoris](#03_favourite_entry_points--accès-aux-favoris)
  - [Synthèse](#synthèse)
- [Effets de bord et entrées-sorties](#effets-de-bord-et-entrées-sorties)
  - [Lectures en base](#lectures-en-base)
  - [Écritures en base](#écritures-en-base)
  - [Événements émis](#événements-émis)
  - [Appels externes](#appels-externes)
  - [Effets induits sur d'autres modules](#effets-induits-sur-dautres-modules)
- [Historique des révisions](#historique-des-révisions)

## Périmètre et fichiers

| Fichier | Rôle |
|---|---|
| `user-favourites.php` | Contrôleur unique du module : ajoute ou retire un favori selon `id` et `remove`, puis calcule la page de favoris à afficher. |
| `admin/include/db-favourite.php` | Classe `Favourite` : lecture, comptage, ajout, test d'existence et suppression des lignes de la table `favourite`. |
| `templates/user-favourites.php` | Vue de la page des favoris : message pour un visiteur, message « aucun favori », liste des annonces. |
| `templates/parts/ad-list.php` | Fragment partagé qui rend chaque annonce de la liste (vignette, titre, extrait, prix). |
| `templates/parts/panels.php` | Fragment partagé qui rend les panneaux d'information de la page. |
| `ad.php` | Fiche d'annonce : calcule si l'annonce est déjà un favori du membre connecté. |
| `templates/ad.php` | Vue de la fiche d'annonce : affiche le lien « Add to favourites » ou « Remove from favourites ». |
| `templates/layout/page-right.php` | Colonne de droite : lien « Favourites » pour un utilisateur connecté. |
| `templates/layout/page-footer.php` | Pied de page : liens de pagination quand la page en définit (`$pager`). |
| `admin/include/db-ad.php` | `Ad::get_all()`, appelée par `Favourite::get_all()` pour lire les annonces favorites (module `11_ads`). |
| `admin/include/db-table.php` | `Table::exists()` et `Table::count()`, utilisées sur la table `ad` (module transverse `03_db_access`). |
| `admin/include/db-user.php` | Session (`User::is_logged_in()`, `User::get_id()`) et retrait de « Favourite » du menu d'administration. |
| `db-install.sql` | Schéma de la table `favourite`. |

## Fonctionnalités

Ordonnées du plus indépendant au plus dépendant : la liste n'a besoin que de lignes existantes, l'ajout et le retrait l'affichent ensuite, les points d'accès renvoient vers les deux.

| ID | Nom | Description |
|---|---|---|
| `01_favourite_list` | Liste des favoris | Afficher au membre connecté ses annonces favorites encore actives, 15 par page. |
| `02_favourite_toggle` | Ajout et retrait d'un favori | Ajouter une annonce active aux favoris du membre connecté, ou l'en retirer, par un lien GET. |
| `03_favourite_entry_points` | Accès aux favoris | Proposer le lien d'ajout ou de retrait sur la fiche d'annonce et le lien « Favourites » dans la colonne de droite. |

## Flux d'exécution interne

### Ajout ou retrait d'un favori

1. `user-favourites.php` charge l'amorçage commun et PEAR `Pager` (`user-favourites.php:10-11`), qui inclut la classe `Favourite` (`admin/include/common.php:33`).
2. Lecture des paramètres dans `$_REQUEST` (GET, POST ou cookie) : `id` converti en entier (0 si absent), `remove` vaut 1 dès qu'il est présent, quelle que soit sa valeur (`user-favourites.php:13-14`).
3. Si aucun utilisateur n'est en session (`$_SESSION['userid']` absent), rien n'est exécuté et la vue s'affiche avec le message de connexion (`user-favourites.php:16`, `admin/include/db-user.php:125-128`, `templates/user-favourites.php:4-8`).
4. Sinon, l'identifiant du membre est lu en session (`user-favourites.php:18`, `admin/include/db-user.php:173-177`).
5. Si `id > 0` et qu'une annonce de cet identifiant existe avec `active = 1` (`Ad::exists()` → `SELECT id FROM ad WHERE 1=1 AND active='1' AND id='<id>' LIMIT 1`, `user-favourites.php:20`, `admin/include/db-table.php:198-218`) :
   - si l'annonce n'est pas déjà un favori du membre (`Favourite::exists()`, `admin/include/db-favourite.php:91-103`), elle est ajoutée (`Favourite::add()` → `INSERT INTO favourite (id,user_id,ad_id) VALUES ('0',<user>,<ad>)`, `admin/include/db-favourite.php:76-82`), **que `remove` soit présent ou non** (`user-favourites.php:22-24`) ;
   - sinon, si `remove` est présent, la ligne est supprimée (`DELETE FROM favourite WHERE user_id=<user> AND ad_id=<ad>`, `user-favourites.php:26-28`, `admin/include/db-favourite.php:111-117`) ;
   - sinon (déjà favori, sans `remove`), rien ne change.
6. Une annonce inexistante, inactive ou un `id` absent ne produit aucun message : le flux continue vers l'affichage de la liste (`user-favourites.php:20`, `:32`).
7. Le résultat de l'écriture n'est pas contrôlé : `db::query()` renvoie `false` en cas d'erreur SQL et aucun appelant ne le teste (`admin/include/db.php:125-134`, `admin/include/db-favourite.php:81`, `:116`).
8. Pas de redirection après l'écriture : la même réponse affiche la liste (`user-favourites.php:32-46`), l'URL reste celle de l'action.

### Affichage de la liste des favoris

1. Pour un membre connecté, 15 annonces par page (`user-favourites.php:32`).
2. Comptage : `Favourite::count()` → `SELECT COUNT(id) FROM ad WHERE 1=1 AND active=1 AND id IN (SELECT f.ad_id FROM favourite f WHERE f.user_id=<user>)` (`user-favourites.php:33`, `admin/include/db-favourite.php:60-68`, `admin/include/db-table.php:145-162`).
3. Si le compte est positif, un `Pager` en mode `Sliding` (delta 2) est construit sur ce total (`user-favourites.php:35-38`) ; la page courante vient de `pageID` dans `$_REQUEST`, ramenée entre 1 et le nombre de pages (`Pager/Common.php:1667-1669`, `:830`, `:844`) ; `getOffsetByPageId()` donne le rang de la première annonce (`user-favourites.php:40`, `Pager/Common.php:639-653`).
4. Lecture : `Favourite::get_all()` passe à `Ad::get_all()` le filtre `h.active=1 AND h.id IN (SELECT f.ad_id FROM favourite f WHERE f.user_id=<user>)` et la limite `<from-1>, 15` (`user-favourites.php:42`, `admin/include/db-favourite.php:44-52`) ; l'ordre est celui des annonces, `sponsored DESC, lastmodified DESC` (`admin/include/db-ad.php:34`, `:82`), chaque ligne recevant chemin de photo, vignette et prix formaté (`admin/include/db-ad.php:111-130`).
5. La vue (`templates/user-favourites.php`) choisit le panneau : visiteur → « Please log in to use this function or click here to register. » (`:4-8`) ; membre sans favori actif → « You have no favourites. » (`:9-13`) ; sinon aucun panneau.
6. Les panneaux puis la liste sont rendus par les fragments partagés (`templates/user-favourites.php:19`, `:21`, `templates/parts/panels.php:1-19`, `templates/parts/ad-list.php:1-25`) ; le pied de page affiche les liens de pagination quand `$pager` existe (`templates/layout/page-footer.php:2-6`).

#### Appels sortants

- `11_ads` : `Ad::exists()` (test d'activité) et `Ad::get_all()` (lecture des annonces) (`user-favourites.php:20`, `admin/include/db-favourite.php:50`, `:66`).
- `10_users` / `05_session_auth` : `User::is_logged_in()`, `User::get_id()` (`user-favourites.php:16`, `:18`).
- Bibliothèque PEAR `Pager` (`user-favourites.php:11`, `:38`).

### Lien favori sur la fiche d'annonce

1. `ad.php` vérifie que l'annonce est active puis la lit (`ad.php:15-19`).
2. Il appelle `Favourite::exists(User::get_id(), <id>)` : pour un visiteur, `User::get_id()` vaut 0 et aucune ligne ne correspond (`ad.php:21`, `admin/include/db-user.php:173-177`).
3. La vue affiche « Add to favourites » vers `user-favourites.php?id=<id>` si l'annonce n'est pas favorite, sinon « Remove from favourites » vers `user-favourites.php?remove=1&id=<id>` (`templates/ad.php:84`, `:91-95`). Le lien est affiché à tout le monde, visiteur compris.
4. La colonne de droite affiche le lien « Favourites » vers `user-favourites.php` dans le bloc des utilisateurs connectés seulement (`templates/layout/page-right.php:5`, `:49`, `:57`).

## Règles du métier

### Règles métier implémentées

| # | Règle | Source |
|---|---|---|
| R1 | Les favoris sont réservés à un utilisateur en session : sans session, aucune lecture ni écriture n'a lieu et la page affiche un message invitant à se connecter, en HTTP 200, sans redirection. | `user-favourites.php:16`, `templates/user-favourites.php:4-8` |
| R2 | Une action ne porte que sur une annonce désignée par un identifiant entier positif et active (`active = 1`) ; sinon elle est ignorée sans message. | `user-favourites.php:13`, `user-favourites.php:20` |
| R3 | Une annonce qui n'est pas encore favorite est ajoutée, que le paramètre `remove` soit présent ou non. | `user-favourites.php:22-24` |
| R4 | Une annonce déjà favorite n'est retirée que si le paramètre `remove` est présent, quelle que soit sa valeur ; sans lui, rien ne change. | `user-favourites.php:14`, `user-favourites.php:26-28` |
| R5 | Un même membre n'a qu'une ligne par annonce : l'ajout n'a lieu qu'après un test d'existence, sans contrainte d'unicité en base. | `user-favourites.php:22`, `admin/include/db-favourite.php:91-103`, `db-install.sql:113-120` |
| R6 | La liste ne montre que les annonces favorites encore actives ; une annonce expirée mais active y reste. | `admin/include/db-favourite.php:48`, `admin/include/db-favourite.php:64` |
| R7 | La liste est paginée par 15, la page étant choisie par `pageID` et ramenée dans les bornes. | `user-favourites.php:32-42`, `Pager/Common.php:844`, `Pager/Common.php:1667-1669` |
| R8 | Les favoris sont triés comme les annonces (sponsorisées d'abord, puis par dernière modification décroissante), non par date d'ajout. | `admin/include/db-favourite.php:50`, `admin/include/db-ad.php:34`, `admin/include/db-ad.php:82` |
| R9 | Un membre sans favori actif voit le message « You have no favourites. ». | `templates/user-favourites.php:9-13` |
| R10 | Après un ajout ou un retrait, la page affiche directement la liste à jour, sans redirection. | `user-favourites.php:32-46` |
| R11 | La fiche d'annonce propose « Add to favourites » si l'annonce n'est pas un favori de l'utilisateur courant (visiteur compris), sinon « Remove from favourites ». | `ad.php:21`, `templates/ad.php:91-95` |
| R12 | Le lien « Favourites » de la colonne de droite n'est affiché qu'à un utilisateur connecté. | `templates/layout/page-right.php:5`, `templates/layout/page-right.php:57` |
| R13 | Les favoris n'ont aucun écran d'administration : l'entrée « Favourite » est retirée du menu généré à partir des tables ; l'administrateur les utilise comme un membre. | `admin/include/db-user.php:70-83` |
| R14 | Chaque favori est affiché avec sa vignette, son titre, les 150 premiers caractères de sa description, son prix s'il est renseigné et un lien vers la fiche. | `templates/parts/ad-list.php:3-23` |

### Cas limites

- **`remove` sur une annonce non favorite** : `user-favourites.php?remove=1&id=<id>` ajoute l'annonce au lieu de ne rien faire ; un lien « Remove » obsolète (onglet resté ouvert, retour arrière) inverse donc l'état (`user-favourites.php:22-28`, D1).
- **Lien de pagination après une action** : `Pager` recopie la chaîne de requête courante dans ses liens (`_importQuery = true`, `Pager/Common.php:160`, `:1032-1036`) ; depuis une page ouverte par `?remove=1&id=<id>`, le lien « page 2 » rejoue `remove=1&id=<id>` et rajoute l'annonce qui vient d'être retirée (D2).
- **Favori d'une annonce devenue inactive** : la ligne `favourite` reste, l'annonce disparaît de la liste et du compteur, et ne peut plus être retirée puisque l'action exige une annonce active (`user-favourites.php:20`, `admin/include/db-favourite.php:48`, D4).
- **Annonce ou compte supprimés** : la suppression d'une annonce ou d'un compte ne touche pas `favourite` ; les lignes orphelines sont invisibles car la liste part de la table `ad` (`ad-removal.php:20`, `admin/ad-list.php:23`, `user-ban.php:27`, `user-ban.php:29`, `admin/user-list.php:23`, D5).
- **Double clic sur « Add to favourites »** : le test d'existence puis l'insertion ne sont pas atomiques ; deux requêtes simultanées peuvent créer deux lignes, sans effet visible (la liste filtre par `IN`, le retrait supprime toutes les lignes) (`admin/include/db-favourite.php:80`, `:95-102`, `:115`, D6).
- **Visiteur qui clique « Add to favourites »** : il arrive sur `user-favourites.php?id=<id>`, qui affiche le message de connexion sans rien écrire ; la colonne de droite de cette page porte le formulaire de connexion, qui poste vers `user-login.php` (`templates/layout/page-right.php:5`, `:9`) ; après connexion, `user-login.php` redirige vers `HTTP_REFERER`, soit `user-favourites.php?id=<id>` avec sa chaîne de requête (`user-login.php:38`), et l'URL rejouée avec la session ajoute l'annonce aux favoris sans nouveau clic (`user-favourites.php:16-24`). L'ajout n'est perdu que si le visiteur passe par le lien d'inscription (`templates/user-favourites.php:7`) ou si le navigateur n'envoie pas le Referer complet. Rattrapage voulu ou effet de bord du rejeu d'une URL d'action en GET (rejoint D2 et D3) : *à confirmer* (D7).
- **Liens d'annonce et de favori qui héritent de la navigation** : `build_query_string()` part de tout `$_GET` et n'y remplace que `id` (`admin/include/common.php:203-214`) ; sur la page des favoris ouverte par `?remove=1&id=X` ou `?pageID=2`, les liens de la liste deviennent `ad.php?remove=1&id=Y` (`templates/parts/ad-list.php:5`), puis, sur la fiche, les liens « Add to favourites » et « Remove from favourites » reprennent ces paramètres (`templates/ad.php:84`) : un lien libellé « Add » peut porter `remove=1`. L'effet reste celui attendu grâce à D1, mais l'URL d'action dépend de la navigation précédente (D1, D2).
- **`pageID` hors bornes** : une valeur trop grande affiche la dernière page, une valeur nulle ou négative la première (`Pager/Common.php:844`, `:1667-1669`).
- **Identifiant non numérique** : `id=abc` devient 0 et l'action est ignorée ; la liste s'affiche (`user-favourites.php:13`, `:20`).

### Comportements conditionnels

| Situation | Comportement | Source |
|---|---|---|
| Visiteur, toute URL | Message de connexion, aucune requête sur `favourite` | `user-favourites.php:16`, `templates/user-favourites.php:4-8` |
| Membre, annonce active non favorite (avec ou sans `remove`) | Ajout puis liste | `user-favourites.php:22-24` |
| Membre, annonce favorite avec `remove` | Retrait puis liste | `user-favourites.php:26-28` |
| Membre, annonce favorite sans `remove` | Aucune écriture, liste | `user-favourites.php:22-29` |
| Membre, annonce inexistante, inactive ou `id` absent | Aucune écriture, liste | `user-favourites.php:20` |
| Membre, 0 favori actif | « You have no favourites. », pas de pagination | `user-favourites.php:35`, `templates/user-favourites.php:9-13` |
| Membre, plus de 15 favoris actifs | Liens de pagination en pied de page | `user-favourites.php:37-38`, `templates/layout/page-footer.php:2-6` |

### Règles de validation

| Champ | Contrainte | Message exact | Source |
|---|---|---|---|
| `id` (`$_REQUEST`) | Converti en entier ; action seulement si `> 0` et annonce active existante | aucun : l'action est ignorée en silence | `user-favourites.php:13`, `user-favourites.php:20` |
| `remove` (`$_REQUEST`) | Présence seule testée (`isset`), valeur ignorée | aucun | `user-favourites.php:14` |
| `pageID` (`$_REQUEST`) | Converti en entier, ramené entre 1 et le nombre de pages | aucun | `Pager/Common.php:1667-1669`, `Pager/Common.php:844` |
| Session | `$_SESSION['userid']` présent | « Please log in to use this function or click here to register. » | `admin/include/db-user.php:125-128`, `templates/user-favourites.php:7` |

#### Défauts constatés

| # | Défaut | Criticité | Catégorie | Impact | Source |
|---|---|---|---|---|---|
| D1 | Le retrait n'est pas idempotent : `?remove=1&id=<id>` sur une annonce qui n'est pas favorite l'ajoute, car le test « pas encore favori » passe avant le test de `remove`. Un lien de retrait rejoué inverse l'état. | Moyenne | Qualité | Limité | `user-favourites.php:22-28` |
| D2 | Les liens de pagination recopient `id` et `remove` de la requête courante : après un retrait, aller à la page 2 rajoute l'annonce retirée ; la pagination rejoue l'action à chaque clic. Le défaut se produit dès que `id` et `remove` sont dans la chaîne de requête, ou postés avec `pageID` : `Pager` réglé en GET ne recopie que `$_GET` (un POST simple n'est donc pas touché), mais un POST portant `pageID` hors de l'URL le fait passer en POST et chaque lien de page renvoie alors tout `$_POST`, `id` et `remove` compris, par un formulaire JavaScript ; un POST vers une URL qui porte déjà `?id=…&remove=1` les recopie aussi. | Moyenne | Qualité | Limité | `user-favourites.php:37-38`, `Pager/Common.php:148`, `Pager/Common.php:160`, `Pager/Common.php:1032-1036`, `Pager/Common.php:1589-1594`, `Pager/Common.php:882-886` |
| D3 | Ajout et retrait sont des requêtes GET sans jeton : une image ou un lien sur un autre site peut ajouter ou retirer un favori au nom du membre connecté. Retenu Moyenne et non Élevée : la donnée détruite est un favori, recréable en un clic. | Moyenne | Sécurité | Limité | `user-favourites.php:13-14`, `templates/ad.php:92`, `templates/ad.php:94` |
| D4 | Un favori dont l'annonce devient inactive reste en base, disparaît de la liste et ne peut plus être retiré, l'action exigeant une annonce active. | Basse | Intégrité des données | Limité | `user-favourites.php:20`, `admin/include/db-favourite.php:48`, `admin/include/db-favourite.php:64` |
| D5 | Aucune clé étrangère ni suppression en cascade : supprimer une annonce ou un compte laisse ses lignes `favourite` orphelines. | Basse | Intégrité des données | Modéré | `db-install.sql:113-120`, `ad-removal.php:20`, `admin/ad-list.php:23`, `user-ban.php:27`, `user-ban.php:29`, `admin/user-list.php:23` |
| D6 | L'unicité membre-annonce n'est garantie que par un test applicatif suivi d'une insertion, sans contrainte unique : deux requêtes simultanées créent un doublon. | Basse | Intégrité des données | Limité | `db-install.sql:113-120`, `admin/include/db-favourite.php:80`, `admin/include/db-favourite.php:95-102` |
| D7 | Le lien « Add to favourites » est affiché aux visiteurs ; il mène au message de connexion. Après connexion par le formulaire de la colonne de droite, `user-login.php` renvoie vers `HTTP_REFERER`, soit l'URL d'action `user-favourites.php?id=<id>`, qui ajoute alors le favori sans nouveau clic ; l'ajout n'est perdu que si le visiteur passe par l'inscription ou si le navigateur n'envoie pas le Referer complet. *À confirmer* : rattrapage voulu, à conserver, ou effet de bord du rejeu d'une URL d'action en GET (comme D2 et D3). | Basse | Qualité | Limité | `ad.php:21`, `templates/ad.php:91-92`, `user-favourites.php:16`, `user-favourites.php:22-24`, `templates/layout/page-right.php:5`, `templates/layout/page-right.php:9`, `user-login.php:38`, `templates/user-favourites.php:7` |
| D8 | `Favourite::$default_order` (`ORDER BY f.id DESC`) est déclaré mais jamais utilisé : le tri appliqué est celui des annonces. | Basse | Maintenabilité | Limité | `admin/include/db-favourite.php:34`, `admin/include/db-favourite.php:50` |
| D9 | `Favourite` redéfinit `get_all`, `count`, `exists` et `delete` de `Table` avec d'autres paramètres et un autre sens (`delete($user_id, $ad_id)` contre `delete($id, $filters, $limit)`) : un appel générique sur `Favourite` ferait autre chose que prévu. | Basse | Maintenabilité | Limité | `admin/include/db-favourite.php:44`, `admin/include/db-favourite.php:60`, `admin/include/db-favourite.php:91`, `admin/include/db-favourite.php:111`, `admin/include/db-table.php:112`, `admin/include/db-table.php:226` |
| D10 | Les erreurs SQL de l'ajout et du retrait sont ignorées : la page affiche la liste comme si l'action avait réussi. | Basse | Qualité | Limité | `admin/include/db-favourite.php:81`, `admin/include/db-favourite.php:116`, `admin/include/db.php:131` |
| D11 | Un identifiant d'annonce inexistant ou inactif dans le lien d'ajout est ignoré sans aucun message : rien n'est enregistré et la liste s'affiche comme si de rien n'était (jugé défaut à la relecture métier du 2026-11-24). | Basse | Qualité | Limité | `user-favourites.php:20` |

## Interfaces exposées

### Endpoints HTTP

| Méthode & chemin | Paramètres attendus | Réponse | Erreurs | Middlewares traversés |
|---|---|---|---|---|
| `GET /user-favourites.php` | `pageID` (entier, `$_REQUEST`, facultatif) | 200, page HTML : liste des favoris actifs, message « You have no favourites. » ou message de connexion | aucun : 200 dans tous les cas | session PHP (`User::is_logged_in()`, sans redirection) |
| `GET /user-favourites.php?id=<id>` | `id` (entier > 0, `$_REQUEST`), `pageID` facultatif | 200, ajoute l'annonce si active et non favorite, puis la liste | aucun : un `id` invalide est ignoré | session PHP |
| `GET /user-favourites.php?remove=1&id=<id>` | `remove` (présence seule), `id` (entier > 0) | 200, retire l'annonce si favorite, l'ajoute sinon (D1), puis la liste | aucun | session PHP |
| `POST /user-favourites.php` | mêmes paramètres dans le corps (lus par `$_REQUEST`) | même ajout ou retrait que le GET (`user-favourites.php:13-14`) ; en revanche les liens de pagination ne recopient que `$_GET` (`Pager` en GET, `Pager/Common.php:148`, `:1032-1036`), donc ni `id` ni `remove` : D2 ne se produit pas. Si `pageID` est posté sans figurer dans l'URL, `Pager` passe en POST et recopie `$_POST` (`Pager/Common.php:1589-1596`, `:1033-1034`) | aucun | session PHP |

### Contrôle d'accès

| Action ou route | `ACT-visitor` | `ACT-ad-link-holder` | `ACT-member` | `ACT-admin` | Contrôle |
|---|---|---|---|---|---|
| Voir ses favoris (`user-favourites.php`) | message de connexion (200) | message de connexion (200) | autorisé, ses seuls favoris | autorisé, ses seuls favoris | `user-favourites.php:16`, `user-favourites.php:18` |
| Ajouter un favori (`?id=`) | refusé en silence | refusé en silence | autorisé, annonce active seulement | autorisé, annonce active seulement | `user-favourites.php:16`, `user-favourites.php:20` |
| Retirer un favori (`?remove=1&id=`) | refusé en silence | refusé en silence | autorisé, ses favoris, annonce active seulement | autorisé, ses favoris, annonce active seulement | `user-favourites.php:16`, `user-favourites.php:20`, `admin/include/db-favourite.php:115` |
| Voir le lien d'ajout ou de retrait sur la fiche | lien d'ajout affiché (D7) | lien d'ajout affiché | affiché selon l'état | affiché selon l'état | aucun contrôle : `templates/ad.php:91-95` |
| Voir le lien « Favourites » de la colonne de droite | masqué | masqué | affiché | affiché | `templates/layout/page-right.php:5` |
| Administrer les favoris des autres | — | — | — | aucun écran (R13) | `admin/include/db-user.php:83` |

- Périmètre : l'identifiant du membre vient toujours de la session (`user-favourites.php:18`) ; un membre ne peut ni lire ni modifier les favoris d'un autre.
- Aucune protection CSRF sur l'ajout et le retrait (D3).

### Pages & routes frontend

| Route | Composant racine | Composants enfants | Gardes | États visuels | Source |
|---|---|---|---|---|---|
| `/user-favourites.php` | `templates/user-favourites.php` | `templates/parts/panels.php`, `templates/parts/ad-list.php`, `templates/layout/page-top.php`, `templates/layout/page-right.php`, `templates/layout/page-footer.php` (pagination) | session (message, pas de redirection) | non connecté, vide, liste, liste paginée ; ni chargement ni erreur (une erreur SQL donne une liste vide sans message) | `templates/user-favourites.php:1-29` |
| `/ad.php?id=<id>` (fragment « usertools ») | `templates/ad.php` | — | aucune | lien d'ajout, lien de retrait | `templates/ad.php:85-95` |
| colonne de droite (toutes pages) | `templates/layout/page-right.php` | — | session | lien « Favourites » affiché ou absent | `templates/layout/page-right.php:49-57` |

### Écrans et états

| Écran | État | Feature | Comment l'atteindre | Ce qui l'atteste | Règle | Source |
|---|---|---|---|---|---|---|
| `favoris` | `non-connecte` | `01_favourite_list` | Ouvrir la page des favoris sans être connecté | « Please log in to use this function or click here to register. » | R1 | `templates/user-favourites.php:4-8` |
| `favoris` | `vide` | `01_favourite_list` | Se connecter avec un membre sans favori actif et ouvrir « Favourites » | « You have no favourites. » | R9 | `templates/user-favourites.php:9-13` |
| `favoris` | `liste` | `01_favourite_list` | Se connecter, ajouter une annonce active aux favoris depuis sa fiche | le titre de l'annonce s'affiche dans la liste, sans panneau d'information | R6, R10 | `templates/parts/ad-list.php:12`, `user-favourites.php:42` |
| `favoris` | `retire` | `02_favourite_toggle` | Depuis la fiche d'une annonce favorite, cliquer « Remove from favourites » (seul favori du membre) | « You have no favourites. » | R4, R10 | `user-favourites.php:26-28`, `templates/user-favourites.php:12` |
| `favoris` | `pagine` | `01_favourite_list` | Avoir plus de 15 favoris actifs — à fournir (jeu de données) | liens de pagination sous la liste | R7 | `templates/layout/page-footer.php:2-6` |
| `annonce-favori` | `lien-ajout` | `03_favourite_entry_points` | Ouvrir la fiche d'une annonce active qui n'est pas un favori (ou sans être connecté) | lien « Add to favourites » | R11 | `templates/ad.php:91-92` |
| `annonce-favori` | `lien-retrait` | `03_favourite_entry_points` | Connecté, ajouter l'annonce aux favoris puis rouvrir sa fiche | lien « Remove from favourites » | R11 | `templates/ad.php:93-94` |

## Scénarios et règles d'acceptation

### `01_favourite_list` — Liste des favoris

**SC-01_favourite_list-01 — Consulter ses favoris**
- **Acteur** : `ACT-member`
- **Déclencheur** : clic sur « Favourites » dans la colonne de droite
- **Préconditions** : membre connecté ayant au moins un favori sur une annonce active
- **Étapes** : le membre ouvre la page ; l'application compte ses favoris actifs, choisit la page et lit les annonces
- **Résultat attendu** : les annonces favorites actives s'affichent, 15 par page, sponsorisées d'abord puis par dernière modification
- **Postconditions** : aucune donnée modifiée
- **Variantes et erreurs** : aucun favori actif → « You have no favourites. » ; plus de 15 → liens de pagination
- **Source** : `user-favourites.php:32-43`, `admin/include/db-favourite.php:44-68`, `templates/user-favourites.php:9-21`

- `RA-01_favourite_list-01` — Étant donné un membre qui a mis une annonce active en favori, quand il ouvre la page des favoris, alors le titre de cette annonce y figure avec un lien vers sa fiche — *observé*
- `RA-01_favourite_list-02` — Étant donné un membre sans favori actif, quand il ouvre la page des favoris, alors le message « You have no favourites. » s'affiche — *observé*
- `RA-01_favourite_list-03` — Étant donné un membre ayant plus de 15 favoris actifs, quand il ouvre la page, alors 15 annonces s'affichent avec des liens de pagination — *observé*
- `RA-01_favourite_list-04` — Étant donné un favori dont l'annonce a été désactivée, quand le membre ouvre la page, alors l'annonce n'apparaît plus et ne compte plus, sans être supprimée des favoris (D4) — *à confirmer*
- `RA-01_favourite_list-05` — Étant donné plusieurs favoris, quand la liste s'affiche, alors l'ordre est celui des annonces (sponsorisées d'abord, puis dernière modification décroissante), pas l'ordre d'ajout (D8) — *à confirmer*
- `RA-01_favourite_list-06` — Étant donné un favori dont l'annonce est expirée mais encore active, quand le membre ouvre la page, alors l'annonce y figure toujours — *observé*

**SC-01_favourite_list-02 — Visiteur sur la page des favoris**
- **Acteur** : `ACT-visitor`
- **Déclencheur** : ouverture directe de `user-favourites.php`
- **Préconditions** : aucune session
- **Étapes** : le visiteur ouvre la page
- **Résultat attendu** : message « Please log in to use this function or click here to register. », avec un lien vers l'inscription
- **Postconditions** : aucune donnée lue ni modifiée dans `favourite`
- **Variantes et erreurs** : aucune
- **Source** : `user-favourites.php:16`, `templates/user-favourites.php:4-8`

- `RA-01_favourite_list-07` — Étant donné un visiteur non connecté, quand il ouvre la page des favoris, alors il reçoit une page HTTP 200 portant « Please log in to use this function » et aucune liste — *observé*
- `RA-01_favourite_list-08` — Étant donné l'administrateur connecté sur le site, quand il ouvre la page des favoris, alors il voit ses propres favoris comme un membre — *observé*

### `02_favourite_toggle` — Ajout et retrait d'un favori

**SC-02_favourite_toggle-01 — Ajouter une annonce aux favoris**
- **Acteur** : `ACT-member`
- **Déclencheur** : clic sur « Add to favourites » de la fiche d'annonce (`user-favourites.php?id=<id>`)
- **Préconditions** : membre connecté ; annonce active, pas encore favorite
- **Étapes** : l'application vérifie la session et l'activité de l'annonce, constate qu'elle n'est pas favorite, insère la ligne, puis affiche la liste
- **Résultat attendu** : la page des favoris s'affiche et contient l'annonce
- **Postconditions** : une ligne `favourite (user_id, ad_id)` de plus
- **Variantes et erreurs** : annonce déjà favorite → rien ne change ; annonce inexistante ou inactive → rien ne change, sans message ; visiteur → message de connexion, rien n'est ajouté
- **Source** : `user-favourites.php:16-24`, `admin/include/db-favourite.php:76-82`

- `RA-02_favourite_toggle-01` — Étant donné un membre et une annonce active non favorite, quand il suit le lien d'ajout, alors une ligne `favourite` est créée et l'annonce apparaît dans la liste affichée — *observé*
- `RA-02_favourite_toggle-02` — Étant donné une annonce déjà favorite, quand le membre suit à nouveau le lien d'ajout, alors aucune ligne supplémentaire n'est créée — *observé*
- `RA-02_favourite_toggle-03` — Étant donné un identifiant d'annonce inexistant ou inactif, quand le membre suit le lien d'ajout, alors rien n'est enregistré et la liste s'affiche sans message d'erreur (D11) — *à confirmer*
- `RA-02_favourite_toggle-04` — Étant donné un visiteur non connecté, quand il suit le lien d'ajout, alors rien n'est enregistré et le message de connexion s'affiche (D7) — *observé*
- `RA-02_favourite_toggle-05` — Étant donné deux requêtes d'ajout simultanées, quand elles s'exécutent, alors deux lignes identiques peuvent être créées (D6) — *à confirmer*

**SC-02_favourite_toggle-02 — Retirer une annonce des favoris**
- **Acteur** : `ACT-member`
- **Déclencheur** : clic sur « Remove from favourites » (`user-favourites.php?remove=1&id=<id>`)
- **Préconditions** : membre connecté ; annonce active et favorite
- **Étapes** : l'application vérifie la session et l'activité, constate que l'annonce est favorite et que `remove` est présent, supprime la ligne, puis affiche la liste
- **Résultat attendu** : la page des favoris s'affiche sans l'annonce
- **Postconditions** : la ligne `favourite` du membre pour cette annonce est supprimée
- **Variantes et erreurs** : annonce non favorite → elle est ajoutée (D1) ; annonce devenue inactive → impossible à retirer (D4) ; lien de page suivante après un retrait → l'annonce est rajoutée (D2)
- **Source** : `user-favourites.php:14`, `user-favourites.php:26-28`, `admin/include/db-favourite.php:111-117`

- `RA-02_favourite_toggle-06` — Étant donné une annonce active favorite, quand le membre suit le lien de retrait, alors la ligne `favourite` est supprimée et l'annonce n'apparaît plus dans la liste — *observé*
- `RA-02_favourite_toggle-07` — Étant donné une annonce active qui n'est pas favorite, quand le membre ouvre le lien de retrait, alors l'annonce est ajoutée aux favoris (D1) — *à confirmer*
- `RA-02_favourite_toggle-08` — Étant donné un favori dont l'annonce est devenue inactive, quand le membre ouvre le lien de retrait, alors la ligne n'est pas supprimée (D4) — *à confirmer*
- `RA-02_favourite_toggle-09` — Étant donné une page de favoris ouverte par un lien de retrait et plus de 15 favoris, quand le membre clique un lien de pagination, alors l'annonce retirée est rajoutée (D2) — *à confirmer*
- `RA-02_favourite_toggle-10` — Étant donné un membre connecté qui visite un autre site, quand ce site charge `user-favourites.php?remove=1&id=<id>`, alors le favori est retiré (ou ajouté) sans action du membre (D3) — *à confirmer*
- `RA-02_favourite_toggle-11` — Étant donné un visiteur arrivé sur `user-favourites.php?id=<id>` par « Add to favourites », quand il se connecte avec le formulaire de la colonne de droite de cette page, alors il est renvoyé vers `user-favourites.php?id=<id>` et l'annonce est ajoutée à ses favoris sans nouveau clic (D7) — *observé*

### `03_favourite_entry_points` — Accès aux favoris

**SC-03_favourite_entry_points-01 — Lien favori sur la fiche d'annonce**
- **Acteur** : `ACT-member`
- **Déclencheur** : ouverture de la fiche d'une annonce active
- **Préconditions** : annonce active
- **Étapes** : la fiche teste si l'annonce est un favori de l'utilisateur courant et affiche le lien correspondant
- **Résultat attendu** : « Add to favourites » si elle n'est pas favorite, « Remove from favourites » sinon
- **Postconditions** : aucune
- **Variantes et erreurs** : visiteur → le lien « Add to favourites » s'affiche quand même (D7)
- **Source** : `ad.php:21`, `templates/ad.php:91-95`

- `RA-03_favourite_entry_points-01` — Étant donné un membre et une annonce active non favorite, quand il ouvre la fiche, alors le lien « Add to favourites » s'affiche — *observé*
- `RA-03_favourite_entry_points-02` — Étant donné un membre et une annonce favorite, quand il ouvre la fiche, alors le lien « Remove from favourites » s'affiche — *observé*
- `RA-03_favourite_entry_points-03` — Étant donné un visiteur non connecté, quand il ouvre la fiche d'une annonce active, alors le lien « Add to favourites » s'affiche (D7) — *à confirmer*

**SC-03_favourite_entry_points-02 — Lien « Favourites » de la colonne de droite**
- **Acteur** : `ACT-member`
- **Déclencheur** : affichage de n'importe quelle page publique
- **Préconditions** : membre connecté
- **Étapes** : la colonne de droite affiche le bloc de l'utilisateur connecté
- **Résultat attendu** : un lien « Favourites » vers `user-favourites.php`
- **Postconditions** : aucune
- **Variantes et erreurs** : visiteur → formulaire de connexion, pas de lien « Favourites »
- **Source** : `templates/layout/page-right.php:5`, `:49-57`

- `RA-03_favourite_entry_points-04` — Étant donné un membre connecté, quand il affiche une page publique, alors la colonne de droite contient le lien « Favourites » — *observé*
- `RA-03_favourite_entry_points-05` — Étant donné un visiteur non connecté, quand il affiche une page publique, alors la colonne de droite ne contient pas le lien « Favourites » — *observé*
- `RA-03_favourite_entry_points-06` — Étant donné l'administrateur connecté à l'administration, quand il consulte le menu, alors aucune entrée « Favourite » n'y figure — *observé*

### Synthèse

| Feature | Scénarios | Règles | Dont à confirmer |
|---|---|---|---|
| `01_favourite_list` | 2 | 8 | 2 |
| `02_favourite_toggle` | 2 | 11 | 6 |
| `03_favourite_entry_points` | 2 | 6 | 1 |

## Effets de bord et entrées-sorties

### Lectures en base

| Table | Opération | Déclencheur | Source |
|---|---|---|---|
| `ad` | `SELECT id FROM ad WHERE 1=1 AND active='1' AND id='<id>' LIMIT 1` | action avec `id > 0` | `user-favourites.php:20`, `admin/include/db-table.php:211-214` |
| `favourite` | `SELECT id FROM favourite WHERE user_id=<user> AND ad_id=<ad> LIMIT 1` | action sur une annonce active ; affichage de la fiche d'annonce | `admin/include/db-favourite.php:95-99`, `ad.php:21` |
| `ad`, `favourite` | `SELECT COUNT(id) FROM ad WHERE 1=1 AND active=1 AND id IN (SELECT f.ad_id FROM favourite f WHERE f.user_id=<user>)` | toute page de favoris d'un membre | `admin/include/db-favourite.php:64-66`, `admin/include/db-table.php:154-156` |
| `ad`, `favourite`, `category`, `region` | `SELECT id, <colonnes>, <sous-requêtes catégorie et région> FROM ad h WHERE 1=1 AND h.active=1 AND h.id IN (SELECT f.ad_id FROM favourite f WHERE f.user_id=<user>) ORDER BY sponsored DESC, lastmodified DESC LIMIT <from-1>, 15` | page de favoris avec au moins un favori actif | `admin/include/db-favourite.php:48-50`, `admin/include/db-ad.php:86-108` |

### Écritures en base

| Table | Opération | Conditions | Source |
|---|---|---|---|
| `favourite` | `INSERT INTO favourite (id,user_id,ad_id) VALUES ('0',<user>,<ad>)` | membre connecté, annonce active, pas encore favorite (avec ou sans `remove`) | `user-favourites.php:22-24`, `admin/include/db-favourite.php:80` |
| `favourite` | `DELETE FROM favourite WHERE user_id=<user> AND ad_id=<ad>` (toutes les lignes, doublons compris) | membre connecté, annonce active déjà favorite, `remove` présent | `user-favourites.php:26-28`, `admin/include/db-favourite.php:115` |

### Événements émis

Aucun : le module n'émet ni événement, ni message, ni e-mail (`user-favourites.php:1-48`).

### Appels externes

Aucun : le module n'appelle aucun service extérieur (`user-favourites.php:1-48`, `admin/include/db-favourite.php:1-121`).

### Effets induits sur d'autres modules

| Module | Effet | Source |
|---|---|---|
| `11_ads` | La fiche d'annonce lit `favourite` pour choisir son lien d'ajout ou de retrait. | `ad.php:21`, `templates/ad.php:91-95` |
| `11_ads` | La suppression d'une annonce (lien secret, administration, bannissement) laisse ses favoris orphelins (D5). | `ad-removal.php:20`, `admin/ad-list.php:23`, `user-ban.php:27` |
| `10_users` | La suppression ou le bannissement d'un compte laisse ses favoris orphelins (D5). | `admin/user-list.php:23`, `user-ban.php:29` |
| `07_layout` | La colonne de droite expose le lien « Favourites » aux connectés ; le menu d'administration masque la table `favourite`. | `templates/layout/page-right.php:57`, `admin/include/db-user.php:83` |

## Historique des révisions

| Révision | Date | Ajouts | Corrections |
|---|---|---|---|
| 1 | 2026-11-24 | Première analyse : 3 features (`01_favourite_list`, `02_favourite_toggle`, `03_favourite_entry_points`), 14 règles, 10 défauts, 4 endpoints, 7 états d'écran, 24 règles d'acceptation. | Correction après relecture : D7 réécrit et passé *à confirmer* (ancienne valeur : « Le lien « Add to favourites » est affiché aux visiteurs ; il mène au message de connexion et l'ajout est perdu après la connexion. », sources `ad.php:21`, `templates/ad.php:91-92`, `user-favourites.php:16`) ; cas limite « Visiteur qui clique « Add to favourites » » corrigé (ancienne valeur : « après connexion il est renvoyé vers la page précédente (`user-login.php:38`), l'annonce n'a pas été ajoutée ») ; endpoint `POST /user-favourites.php` précisé (ancienne valeur : « même comportement que le GET ») et D2 limité aux actions en GET ; ajout de `RA-02_favourite_toggle-11` (connexion depuis la page des favoris, D7). ; correction ciblée de la session après la re-relecture : D2 — ancienne valeur « seulement quand l'action est passée en GET … après un POST les liens ne portent ni id ni remove » ; corrigé : critère « id et remove dans la chaîne de requête, ou postés avec pageID » (`Pager/Common.php:1589-1594`, `:882-886`) ; ajouté le cas limite « Liens d'annonce et de favori qui héritent de la navigation » (`admin/include/common.php:203-214`). Relecture indépendante : 80 relus, 4 corrigés, 2 à confirmer ; tests : 42 prouvés, 0 contredits, 0 non testés ; inventaire : 2 oublis ajoutés, 0 écartés ; Relecture métier du 2026-11-24 : RA-02_favourite_toggle-11, RA-01_favourite_list-06 : voulus (passent *observé*) ; D7 (ajout du favori rejoué après connexion) jugé voulu : RA-02_favourite_toggle-11 passe *observé*, D7 est à requalifier à la migration ; annonce expirée encore active conservée en favori : voulu ; défauts ajoutés : RA-02_favourite_toggle-03 → D11 ; les 9 règles restées *à confirmer* sont confirmées comme défauts |
