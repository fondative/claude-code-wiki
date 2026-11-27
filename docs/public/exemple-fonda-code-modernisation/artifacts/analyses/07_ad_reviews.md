# Analyse du module 07_ad_reviews — Avis sur les annonces

## Table des matières

- [Périmètre et fichiers](#périmètre-et-fichiers)
- [Fonctionnalités](#fonctionnalités)
- [Flux d'exécution interne](#flux-dexécution-interne)
  - [Affichage des avis sur la page d'annonce](#affichage-des-avis-sur-la-page-dannonce)
  - [Dépôt d'un avis](#dépôt-dun-avis)
  - [Liste d'administration des avis](#liste-dadministration-des-avis)
  - [Suppression d'un avis](#suppression-dun-avis)
  - [Modification d'un avis par l'administrateur](#modification-dun-avis-par-ladministrateur)
  - [Écran de création de l'administration](#écran-de-création-de-ladministration)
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
| `ad-review.php` | Contrôleur public du dépôt d'un avis : vérifie l'annonce, la session, l'unicité de l'avis, valide la note et le commentaire, enregistre l'avis. |
| `templates/ad-review.php` | Vue du dépôt : panneaux d'information, d'erreur et de succès, inclusion du formulaire pour un utilisateur connecté. |
| `templates/forms/ad-review-form.php` | Formulaire « Rate this ad » : note de 1 à 5 en boutons radio, commentaire avec compteur de caractères. |
| `admin/include/db-ad-review.php` | Classe `AdReview` (table `ad_review`, colonnes `ad_id, user_id, rate, comment`, tri `id DESC`) : `exists()` par annonce et membre, `get_all()` avec jointure sur `user` pour le nom d'utilisateur. |
| `templates/parts/reviews.php` | Fragment « Reviews: » inclus dans la page d'annonce : une ligne par avis, ou « No reviews yet. ». |
| `ad.php`, `templates/ad.php` | Consommateurs (module `11_ads`) : la page d'annonce lit les avis de l'annonce, affiche le lien « Review » et inclut le fragment des avis. |
| `admin/ad_review-list.php` | Écran d'administration : liste paginée des avis, suppression par lien GET `?d=`. |
| `admin/ad_review-edit.php` | Écran d'administration : modification de la note et du commentaire d'un avis, recherche par identifiant, bouton de réinitialisation. |
| `admin/ad_review-create.php` | Écran d'administration sans formulaire : renvoie au site public pour créer un avis. |
| `admin/include/db-table.php` | CRUD générique hérité par `AdReview` (`create`, `get_one`, `count`, `update`, `delete`) et `Table::exists()` utilisé pour vérifier l'annonce. |
| `admin/include/common.php` | Charge `db-ad-review.php` à chaque page et calcule le groupe de menu et le fil d'Ariane des écrans d'administration. |
| `admin/include/db-user.php` | `User::get_menu()` : entrée de menu « Ad_review » (List, Edit, Create) dérivée de `SHOW TABLES` ; `User::is_logged_in()` et `User::get_id()`. |
| `js-func.js` | `textCounter()` : compteur de caractères restants du commentaire. |
| `db-install.sql`, `db-sample.sql` | Schéma de la table `ad_review` (sans contrainte d'unicité ni clé étrangère) et avis d'exemple n° 1 (annonce 1, membre 2, note 5). |

## Fonctionnalités

Ordonnées du plus indépendant au plus dépendant : l'affichage ne lit que la table ; le dépôt alimente l'affichage ; les écrans d'administration s'appuient sur les avis déposés.

| ID | Nom | Description |
|---|---|---|
| `01_ad_review_display` | Affichage des avis d'une annonce | Affiche sous une annonce active la liste de ses avis (note, auteur, commentaire), du plus récent au plus ancien. |
| `02_ad_review_submit` | Dépôt d'un avis | Permet à un utilisateur connecté de noter une annonce active de 1 à 5 avec un commentaire facultatif, une seule fois par annonce. |
| `03_ad_review_admin_list` | Liste d'administration des avis | Affiche à l'administrateur tous les avis, 10 par page, avec les liens vers l'annonce, le compte, l'édition et la suppression. |
| `04_ad_review_admin_delete` | Suppression d'un avis | Permet à l'administrateur de supprimer un avis depuis la liste. |
| `05_ad_review_admin_edit` | Modification d'un avis | Permet à l'administrateur de changer la note et le commentaire d'un avis existant. |
| `06_ad_review_admin_create` | Création depuis l'administration | Écran du menu « Create » qui ne crée rien et renvoie au site public. |

## Flux d'exécution interne

### Affichage des avis sur la page d'annonce

1. `ad.php` lit `id` (`$_GET`, entier) et vérifie que l'annonce existe et est active (`ad.php:13-15`).
2. Si oui, il lit l'annonce puis `AdReview::get_all( array( 'ad_id' => $g_id ) )` (`ad.php:19`, `ad.php:23`) : `SELECT r.id, ad_id, user_id, rate, comment, u.username FROM ad_review r LEFT JOIN user u ON u.id=r.user_id WHERE 1=1 AND r.ad_id='<id>' ORDER BY id DESC`, sans limite (`admin/include/db-ad-review.php:68-93`).
3. La vue d'annonce affiche le lien « Review » vers `ad-review.php?id=<id>` pour tout visiteur (`templates/ad.php:84`, `templates/ad.php:89`), puis inclut le fragment des avis (`templates/ad.php:119`).
4. Le fragment affiche le titre « Reviews: », puis « No reviews yet. » si la liste est vide, sinon pour chaque avis « Rate: `<note>` from 5 by `<nom d'utilisateur>` » (lien vers `user-view.php?id=<auteur>`) et le commentaire s'il n'est pas vide (`templates/parts/reviews.php:1-14`).
5. Annonce inexistante ou inactive : aucun avis n'est lu et la page affiche « The requested Ad is inactive or not exist. » (`templates/ad.php:121-128`).

#### Appels sortants

- `Ad::exists()` (`admin/include/db-table.php:198-218`) et `Ad::get_one()` (`admin/include/db-ad.php:44-61`), module `11_ads` ; jointure sur la table `user` du module `10_users` (`admin/include/db-ad-review.php:83`).

### Dépôt d'un avis

1. `ad-review.php` charge l'amorçage commun, lit `id` (`$_REQUEST`, converti en entier, 0 à défaut) (`ad-review.php:10-12`).
2. `Ad::exists( $r_id, array( "active" => 1 ) )` : `Table::exists()` n'ajoute le filtre `id` que si l'identifiant est > 0 (`ad-review.php:14`, `admin/include/db-table.php:204`). Pour un identifiant absent, nul ou négatif, la requête devient « existe-t-il une annonce active ? » (D1). Un identifiant négatif garde son signe (`(int)`, `ad-review.php:12`) et passe tel quel à l'insertion et au contrôle d'unicité (voir Cas limites).
3. Si l'annonce « existe », elle est lue par `Ad::get_one( $r_id )` (`ad-review.php:18`) ; pour l'identifiant 0, aucune annonce n'est trouvée et `$ad` reste un tableau vide (`admin/include/db-ad.php:46-60`).
4. Le traitement ne se fait que si le bouton `send` est posté **et** que l'utilisateur est connecté (`ad-review.php:20`) ; sinon rien n'est traité, sans message propre.
5. Lecture des champs : `rate` converti en entier (0 à défaut), `comment` passé par `strip_tags`, sans `trim` (`ad-review.php:25-26`).
6. Unicité : `AdReview::exists( $r_id, User::get_id() )` (`SELECT id FROM ad_review WHERE ad_id='%d' AND user_id='%d' LIMIT 1`) ; s'il existe déjà un avis, l'erreur « You have already reviewed this ad. » est seule retenue et aucune autre validation n'est faite (`ad-review.php:28-31`, `admin/include/db-ad-review.php:43-55`).
7. Sinon, validation de la note (1 à 5) et du commentaire (200 caractères au plus s'il n'est pas vide) (`ad-review.php:34-42`).
8. Si tout est valide, `AdReview::create( ad_id, user_id, rate, comment )` : `INSERT INTO ad_review (id,ad_id,user_id,rate,comment) VALUES ('', …)`, valeurs échappées par `mysqli_real_escape_string` (`ad-review.php:44-47`, `admin/include/db-table.php:54-83`). L'erreur SQL éventuelle est ignorée (`admin/include/db.php:125-133`).
9. La vue (`ad-review.php:52`) choisit le panneau (`templates/ad-review.php:5-44`) :
   - non connecté : « Please log in to use this function or click here to register. », et aucun formulaire (`templates/ad-review.php:7-11`, `templates/ad-review.php:52`) ;
   - connecté, annonce inexistante ou inactive : « The requested Ad is not exist or inactive. » (`templates/ad-review.php:14-18`) ;
   - connecté, succès : « Your succesfuly reviewed the ad. » et le lien « Back to the Ad » (`templates/ad-review.php:22-27`) ;
   - connecté, erreurs : panneau « Please correct the following errors » listant les messages (`templates/ad-review.php:29-41`).
10. Pour tout utilisateur connecté, le formulaire est inclus sous le panneau, y compris après un succès et pour une annonce inexistante (`templates/ad-review.php:52`) (D8).

#### Appels sortants

- `User::is_logged_in()` et `User::get_id()` (`admin/include/db-user.php:125-128`, `admin/include/db-user.php:173-177`), module transverse `05_session_auth`.
- `Ad::exists()`, `Ad::get_one()`, module `11_ads`.

### Liste d'administration des avis

1. Garde administrateur : non connecté ou identifiant ≠ 1 → redirection vers `index.php` et `exit` (`admin/ad_review-list.php:15-18`).
2. Traitement éventuel de la suppression (voir flux suivant) (`admin/ad_review-list.php:20-23`).
3. `AdReview::count()` puis PEAR Pager, 10 lignes par page, en excluant des liens de pagination les paramètres `o`, `r`, `d`, `t`, `e` (`admin/ad_review-list.php:25-30`).
4. `AdReview::get_all( array(), '', '<début>, 10' )` : avis du plus récent au plus ancien (`admin/ad_review-list.php:32`, `admin/include/db-ad-review.php:34`).
5. Tableau Id / Ad id / User id / Rate / Operations ; « No records. » si la table est vide ; l'identifiant d'annonce mène à `ad-edit.php`, celui du membre à `user-edit.php` ; liens « Edit » et « Delete » par ligne ; pagination en haut (au-delà de 10 avis) et en bas (`admin/ad_review-list.php:44-84`).

### Suppression d'un avis

1. Le lien « Delete » appelle `ad_review-list.php?d=<id>&t=<horodatage>#table` après un `confirm()` JavaScript (`admin/ad_review-list.php:72`).
2. `d` est converti en entier et `AdReview::delete( $d )` exécute `DELETE FROM ad_review WHERE 1=1 AND id='<d>' LIMIT 1` (`admin/ad_review-list.php:20-23`, `admin/include/db-table.php:226-246`).
3. Aucun message n'est affiché ; la liste est relue et réaffichée à la première page, le lien ne portant pas `pageID` (`admin/ad_review-list.php:72`).

### Modification d'un avis par l'administrateur

1. Le groupe de menu est forcé à « AdReview » et la sous-page à « Edit » (`admin/ad_review-edit.php:14-15`) ; `id` est lu dans `$_REQUEST` (`admin/ad_review-edit.php:17`).
2. Garde administrateur (`admin/ad_review-edit.php:19-22`).
3. `AdReview::get_one( $g_id )` : pour un identifiant ≤ 0, `get_one()` n'ajoute aucun filtre et renvoie l'avis le plus récent (`admin/ad_review-edit.php:24`, `admin/include/db-table.php:92-101`) (D4).
4. Identifiant > 0 inconnu : « AdReview not exist. » et formulaire de recherche (champ Id, bouton « Edit » nommé `adreview_get`) (`admin/ad_review-edit.php:28-31`, `admin/ad_review-edit.php:104-111`).
5. Avis trouvé : note et commentaire préremplis depuis la base, titre « Edit AdReview ( id: `<id>` ) » (`admin/ad_review-edit.php:33-41`, `admin/ad_review-edit.php:90`).
6. Bouton « Reset », après la confirmation JavaScript « Do you really want to reset the form? » : `unset( $_POST )`, la page se réaffiche avec les valeurs de la base (`admin/ad_review-edit.php:43`, `admin/ad_review-edit.php:144`).
7. Bouton « Modify » (`adreview_edit`) : note convertie en entier, commentaire passé par `strip_tags` puis `trim` ; validation de la note (1 à 5), du commentaire obligatoire et de sa longueur (500 caractères) (`admin/ad_review-edit.php:45-66`).
8. Si valide : `AdReview::update( $g_id, array( 'rate', 'comment' ) )` (`UPDATE ad_review SET rate='…',comment='…' WHERE id=<id>`) puis relecture, et « Ad review modified succesfuly. » (`admin/ad_review-edit.php:68-75`, `admin/ad_review-edit.php:100`, `admin/include/db-table.php:170-189`).
9. Affichage : annonce et membre en liens non modifiables (le bloc « User id » est affiché deux fois), note en boutons radio cochés d'après la **base**, commentaire d'après la saisie (`admin/ad_review-edit.php:115-138`) (D10, D11).

### Écran de création de l'administration

1. Garde administrateur (`admin/ad_review-create.php:14-17`).
2. Affiche seulement « Create ad review on the frontend. », sans formulaire ni lien (`admin/ad_review-create.php:29`).

## Règles du métier

### Règles métier implémentées

| # | Règle | Source |
|---|---|---|
| R1 | Seul un utilisateur connecté peut déposer un avis : un visiteur voit un message l'invitant à se connecter ou à s'inscrire, sans formulaire, et un envoi de formulaire sans session est ignoré. | `templates/ad-review.php:7-11`, `templates/ad-review.php:52`, `ad-review.php:20` |
| R2 | Un avis ne se dépose que sur une annonce existante et active (`active = 1`) ; sinon le message « The requested Ad is not exist or inactive. » s'affiche (hors identifiant absent, nul ou négatif, D1). | `ad-review.php:14`, `templates/ad-review.php:14-18` |
| R3 | Un membre ne dépose qu'un avis par annonce : un second envoi est refusé par « You have already reviewed this ad. », contrôle fait avant toute autre validation. | `ad-review.php:28-31`, `admin/include/db-ad-review.php:43-55` |
| R4 | La note est obligatoire et entière, de 1 à 5. | `ad-review.php:25`, `ad-review.php:34-37`, `templates/forms/ad-review-form.php:14-18` |
| R5 | Le commentaire est facultatif ; ses balises HTML sont retirées et il compte 200 caractères au plus. | `ad-review.php:26`, `ad-review.php:39-42` |
| R6 | L'avis est enregistré immédiatement, au nom du membre connecté, sans modération préalable : il est visible sur l'annonce dès son dépôt. | `ad-review.php:46`, `ad.php:23` |
| R7 | La page d'une annonce active liste tous ses avis, du plus récent au plus ancien, sans pagination ni moyenne : « Rate: `<note>` from 5 by `<nom d'utilisateur>` », le commentaire s'il n'est pas vide, ou « No reviews yet. ». | `ad.php:15-23`, `admin/include/db-ad-review.php:34`, `templates/parts/reviews.php:3-12` |
| R8 | Le lien « Review » de la page d'annonce est proposé à tous, connecté ou non. | `templates/ad.php:89` |
| R9 | Après un succès, le formulaire se réaffiche vide ; après une erreur, la note et le commentaire saisis sont repris. | `templates/forms/ad-review-form.php:14-18`, `templates/forms/ad-review-form.php:25` |
| R10 | Les trois écrans d'administration des avis sont réservés au compte d'identifiant 1 ; tout autre utilisateur est redirigé vers l'accueil de l'administration. | `admin/ad_review-list.php:15-18`, `admin/ad_review-edit.php:19-22`, `admin/ad_review-create.php:14-17` |
| R11 | La liste d'administration affiche 10 avis par page, du plus récent au plus ancien, avec l'identifiant, l'annonce, le membre et la note, mais ni le commentaire ni le nom d'utilisateur. | `admin/ad_review-list.php:25-32`, `admin/ad_review-list.php:51-68` |
| R12 | L'administrateur supprime un avis par le lien « Delete » de la liste, après confirmation dans le navigateur, sans message de retour. | `admin/ad_review-list.php:20-23`, `admin/ad_review-list.php:72` |
| R13 | L'administrateur ne modifie que la note et le commentaire d'un avis ; l'annonce et l'auteur ne sont pas modifiables. | `admin/ad_review-edit.php:70-72`, `admin/ad_review-edit.php:117-127` |
| R14 | En modification, la note doit être de 1 à 5 et le commentaire est obligatoire (après suppression des espaces) et limité à 500 caractères. | `admin/ad_review-edit.php:47-66` |
| R15 | L'administration ne crée pas d'avis : l'écran « Create » renvoie au site public par le seul texte « Create ad review on the frontend. ». | `admin/ad_review-create.php:29` |
| R16 | Le menu d'administration porte une entrée « Ad_review » (List, Edit, Create) parce que la table `ad_review` existe en base. | `admin/include/db-user.php:70-78` |

### Cas limites

- **Identifiant d'annonce absent ou nul** : la vérification devient « il existe une annonce active » ; le formulaire s'affiche sans erreur et un envoi enregistre un avis sur l'annonce 0 ; un second envoi du même membre est refusé par « You have already reviewed this ad. », l'unicité portant sur `ad_id='0'` (D1) (`ad-review.php:12-14`, `admin/include/db-table.php:204`, `admin/include/db-ad-review.php:49`).
- **Identifiant d'annonce négatif** (par exemple `-5`) : `(int)` garde le signe (`ad-review.php:12`) ; la vérification devient « il existe une annonce active » (`admin/include/db-table.php:204`) ; `create()` insère `ad_id='-5'` (`ad-review.php:46`, `admin/include/db-table.php:70`) dans une colonne `int unsigned` (`db-install.sql:69`). En mode SQL non strict, la valeur est ramenée à 0 avec un simple avertissement ; en mode strict, l'INSERT échoue, l'erreur est ignorée (`admin/include/db.php:125-133`) et « Your succesfuly reviewed the ad. » s'affiche quand même. Dans les deux cas le contrôle d'unicité cherche `ad_id='-5'` (`admin/include/db-ad-review.php:49`) et ne trouve jamais l'avis : le même membre peut renvoyer autant d'avis qu'il veut (D1). Le mode SQL de production est *à confirmer* ; en mode strict, l'insertion de `id=''` (`admin/include/db-table.php:64`) ferait déjà échouer tout dépôt, ce que l'application de test ne fait pas (RA-02_ad_review_submit-01 observé).
- **Annonce expirée mais active** : elle reste notable, l'expiration n'étant jamais contrôlée (constat A10 de `main.md`) (`ad-review.php:14`).
- **Annonceur et administrateur** : rien n'empêche l'annonceur de noter sa propre annonce, ni l'administrateur de noter une annonce (`ad-review.php:20-46`).
- **Avis déjà déposé** : le formulaire est proposé quand même ; le refus n'apparaît qu'à l'envoi (`templates/ad-review.php:52`, `ad-review.php:28`).
- **Note non numérique** : `(int)` convertit « 4abc » en 4, accepté ; une valeur absente ou textuelle vaut 0, refusée (`ad-review.php:25`).
- **Commentaire d'espaces** : il n'est pas réduit (`trim` absent) et s'enregistre ; le fragment l'affiche comme un bloc de commentaire vide (`ad-review.php:26`, `templates/parts/reviews.php:9`).
- **Commentaire de 200 caractères exactement** : accepté ; la longueur est mesurée en caractères Unicode après retrait des balises (`ad-review.php:39`).
- **Commentaire en UTF-8 invalide** : `preg_match` avec `/u` renvoie `false` et le message de longueur s'affiche quelle que soit la longueur (D9) (`ad-review.php:39`).
- **Compteur de caractères** : sous le commentaire, « The comment can be `<n>` characters more. », où `<n>` (200 au départ) est le nombre restant calculé par `textCounter()`, qui passe la bordure en rouge au-delà de 200, sans bloquer l'envoi (`templates/forms/ad-review-form.php:25-27`, `js-func.js:55-61`).
- **Retours à la ligne dans le commentaire** : le compteur compte un retour à la ligne pour 1 caractère (`value.length`, `js-func.js:57`) alors que le navigateur envoie `\r\n`, compté 2 par le serveur (`ad-review.php:39`) : un commentaire à plusieurs lignes montré sous la limite par le compteur peut être refusé. Le motif `/^[\s\S]{0,200}$/u`, sans modificateur `D`, accepte en outre un `\n` final au-delà de la limite (201 caractères enregistrés). En modification, il n'y a pas de compteur et `trim` retire les retours finaux ; seuls les retours intérieurs comptent 2 face à la limite de 500 (`admin/ad_review-edit.php:48`, `admin/ad_review-edit.php:63`).
- **Auteur supprimé** : la jointure `LEFT JOIN user` renvoie un nom vide ; l'avis s'affiche « by » suivi d'un lien sans texte (D3) (`admin/include/db-ad-review.php:83`, `templates/parts/reviews.php:8`).
- **Édition sans identifiant** : l'entrée de menu « Edit » ouvre l'avis le plus récent en titre « ( id: 0 ) » (D4) (`admin/ad_review-edit.php:24-26`, `admin/ad_review-edit.php:90`).
- **Suppression d'un identifiant inconnu** : sans effet ni message (`admin/ad_review-list.php:20-23`).

### Comportements conditionnels

- **Connecté ou non** : la page de dépôt affiche soit l'invitation à se connecter (sans formulaire), soit les panneaux d'état et le formulaire (`templates/ad-review.php:7-52`).
- **Ordre des contrôles au dépôt** : session, puis annonce, puis unicité, puis note et commentaire ; un avis existant masque les autres erreurs (`ad-review.php:14-42`).
- **Édition d'administration** : identifiant > 0 inconnu → recherche par identifiant ; identifiant connu ou ≤ 0 → formulaire d'édition (`admin/ad_review-edit.php:24-41`, `admin/ad_review-edit.php:104-146`).

### Règles de validation

| Champ | Contrainte | Message exact | Source |
|---|---|---|---|
| session (dépôt) | Utilisateur connecté | Please log in to use this function or click here to register. | `templates/ad-review.php:7-11` |
| `id` (dépôt) | Annonce existante et active | The requested Ad is not exist or inactive. | `ad-review.php:14`, `templates/ad-review.php:14-18` |
| `id` + membre (dépôt) | Aucun avis existant du membre sur l'annonce | You have already reviewed this ad. | `ad-review.php:28-31` |
| `rate` (dépôt) | Entier de 1 à 5 | Please provide a valid rate. | `ad-review.php:34-37` |
| `comment` (dépôt) | Facultatif ; 200 caractères au plus après `strip_tags` | The comment must be no more than 200 character long. | `ad-review.php:39-42` |
| `id` (modification) | Identifiant > 0 d'un avis existant | AdReview not exist. | `admin/ad_review-edit.php:28-31` |
| `rate` (modification) | Entier de 1 à 5 | Please provide a valid rate. | `admin/ad_review-edit.php:53-56` |
| `comment` (modification) | Obligatoire après `strip_tags` et `trim` | The comment field is required! | `admin/ad_review-edit.php:58-61` |
| `comment` (modification) | 500 caractères au plus | The comment must be no more than 500 character long. | `admin/ad_review-edit.php:63-66` |

#### Défauts constatés

| # | Défaut | Criticité | Catégorie | Impact | Source |
|---|---|---|---|---|---|
| D1 | Un identifiant d'annonce absent, nul ou négatif passe la vérification d'existence (`Table::exists()` n'ajoute le filtre `id` que s'il est > 0) : le formulaire s'affiche sans erreur. Absent ou nul : un envoi enregistre un avis rattaché à l'annonce 0, qui n'existe pas, avec le message de succès. Négatif : `ad_id` négatif est inséré dans une colonne non signée (ramené à 0 en mode SQL non strict, INSERT refusé en silence en mode strict, le succès s'affichant dans les deux cas) et le contrôle d'unicité, qui cherche la valeur négative, ne trouve jamais l'avis : un membre peut déposer un nombre illimité d'avis orphelins. | Moyenne | Intégrité des données | Limité | `ad-review.php:12-14`, `admin/include/db-table.php:204`, `ad-review.php:46`, `admin/include/db-table.php:70`, `db-install.sql:69`, `admin/include/db.php:125-133`, `admin/include/db-ad-review.php:49` |
| D2 | L'unicité d'un avis par membre et par annonce n'est garantie que par une lecture avant insertion, sans contrainte unique en base ni transaction : deux envois simultanés créent deux avis. | Basse | Intégrité des données | Limité | `ad-review.php:28-46`, `db-install.sql:67-76` |
| D3 | La suppression d'une annonce (lien secret, administration, bannissement) ou d'un compte ne supprime pas ses avis : ils restent dans la liste d'administration, et l'avis d'un compte supprimé s'affiche sur l'annonce avec un auteur vide. | Moyenne | Intégrité des données | Limité | `ad-removal.php:20`, `admin/ad-list.php:23`, `user-ban.php:27-29`, `admin/user-list.php:23`, `db-install.sql:67-76`, `templates/parts/reviews.php:8` |
| D4 | L'édition sans identifiant valide (entrée de menu « Edit », `id` absent ou ≤ 0) affiche l'avis le plus récent comme modifiable ; la soumission exécute `UPDATE … WHERE id=0`, ne modifie rien et annonce « Ad review modified succesfuly. ». | Moyenne | Qualité | Limité | `admin/ad_review-edit.php:17-26`, `admin/include/db-table.php:96`, `admin/ad_review-edit.php:68-72`, `admin/ad_review-edit.php:100`, `admin/include/db-user.php:78` |
| D5 | Les règles du site et de l'administration divergent : au dépôt, commentaire facultatif, non réduit, de 200 caractères au plus ; en modification, commentaire obligatoire, réduit, de 500 caractères au plus. L'administrateur ne peut pas corriger la note d'un avis déposé sans commentaire sans lui en écrire un, et peut enregistrer un commentaire que le site aurait refusé. | Moyenne | Intégrité des données | Limité | `ad-review.php:26`, `ad-review.php:39`, `admin/ad_review-edit.php:48`, `admin/ad_review-edit.php:58-66` |
| D6 | Aucune valeur n'est échappée à l'affichage : commentaire et nom d'utilisateur sont imprimés tels quels dans la page d'annonce et dans le champ de l'administration ; seule la suppression des balises à l'enregistrement protège le commentaire. | Basse | Sécurité | Limité | `templates/parts/reviews.php:8-9`, `templates/forms/ad-review-form.php:25`, `admin/ad_review-edit.php:138` |
| D7 | Suppression par simple lien GET, dépôt et modification par POST sans jeton : aucune protection CSRF ; la confirmation de suppression n'est qu'un `confirm()` JavaScript. | Élevée | Sécurité | Limité | `admin/ad_review-list.php:20-23`, `admin/ad_review-list.php:72`, `ad-review.php:20`, `admin/ad_review-edit.php:45` |
| D8 | Pour un utilisateur connecté, le formulaire reste affiché sous le message « The requested Ad is not exist or inactive. », avec un identifiant caché vide et un lien « Cancel » vers `ad.php?id=` ; l'envoyer tombe dans D1. | Basse | Qualité | Limité | `templates/ad-review.php:14-18`, `templates/ad-review.php:52`, `templates/forms/ad-review-form.php:9`, `templates/forms/ad-review-form.php:44` |
| D9 | Un commentaire en UTF-8 invalide fait échouer `preg_match` (résultat `false`), et le dépôt le refuse avec un message de longueur qui ne correspond pas à la cause. | Basse | Qualité | Limité | `ad-review.php:39-42` |
| D10 | L'écran de modification affiche deux fois le bloc « User id », nomme le commentaire « Message », et force le groupe « AdReview », qui ne correspond pas à l'entrée de menu « Ad_review » : le sous-menu reste replié et le fil d'Ariane diffère de celui de la liste. | Basse | Qualité | Limité | `admin/ad_review-edit.php:14`, `admin/ad_review-edit.php:121-127`, `admin/ad_review-edit.php:137`, `admin/page-left.php:13`, `admin/include/common.php:62` |
| D11 | Après une erreur de validation en modification, la note affichée est celle de la base et non celle saisie, alors que le commentaire saisi est repris : la note corrigée est perdue. | Basse | Qualité | Limité | `admin/ad_review-edit.php:47`, `admin/ad_review-edit.php:130-134`, `admin/ad_review-edit.php:138` |
| D12 | `AdReview::exists( $ad_id, $user_id )` redéfinit `Table::exists( $id, $filters = array(), $text_filter = '' )` avec une signature incompatible : toléré par PHP 5.6, ce code est une erreur fatale à la compilation en PHP 8, et le fichier est chargé par toutes les pages du site. | Moyenne | Maintenabilité | Étendu | `admin/include/db-ad-review.php:43`, `admin/include/db-table.php:198`, `admin/include/common.php:32` |
| D13 | Balisage invalide : une cellule `<td>` hors de tout tableau pour « No reviews yet. », une balise `</p>` en double dans le message de succès et une balise `</span>` sans ouverture dans le texte du compteur. | Basse | Qualité | Limité | `templates/parts/reviews.php:4`, `templates/ad-review.php:26`, `templates/forms/ad-review-form.php:26` |
| D14 | La page de dépôt propose le formulaire à un membre qui a déjà noté l'annonce, sans le lui signaler ; le refus « You have already reviewed this ad. » n'arrive qu'à l'envoi (jugé défaut à la relecture métier du 2026-11-24). | Basse | Qualité | Limité | `ad-review.php:28`, `templates/ad-review.php:52` |
| D15 | Le compteur du navigateur compte un retour à la ligne pour 1 caractère alors que le serveur reçoit `\r\n` (2 caractères) : un commentaire de plusieurs lignes montré dans la limite est refusé, et un `\n` final isolé passe au-delà de 200 (jugé défaut à la relecture métier du 2026-11-24). | Moyenne | Qualité | Limité | `js-func.js:57`, `ad-review.php:39` |

## Interfaces exposées

### Endpoints HTTP

| Méthode & chemin | Paramètres attendus | Réponse | Erreurs | Middlewares traversés |
|---|---|---|---|---|
| `GET /ad-review.php` | `id` (`$_REQUEST`, entier, annonce) | 200, page HTML : invitation à se connecter (visiteur) ou formulaire « Rate this ad » (connecté) (`templates/ad-review.php:7-52`) | aucun code d'erreur : 200 avec « The requested Ad is not exist or inactive. » si l'annonce n'existe pas ou est inactive | Session PHP (`admin/include/config.php:26`) ; aucune garde (le formulaire n'est simplement pas inclus pour un visiteur) |
| `POST /ad-review.php` | corps urlencodé : `id` (entier), `send` (présence), `rate` (entier 1-5), `comment` (texte, facultatif) | 200 : « Your succesfuly reviewed the ad. » et lien « Back to the Ad », ou panneau d'erreurs (`ad-review.php:20-49`, `templates/ad-review.php:20-41`) | 200 avec messages de validation ou de doublon ; visiteur : 200, envoi ignoré ; erreur SQL ignorée | Session PHP, test `User::is_logged_in()` au traitement ; aucun jeton CSRF |
| `GET /admin/ad_review-list.php` | `pageID` (`$_GET`, page du Pager, défaut 1) | 200, tableau des avis de la page (`admin/ad_review-list.php:44-84`) | 302 vers `index.php` si non administrateur (`admin/ad_review-list.php:15-18`) | Session PHP, garde administrateur |
| `GET /admin/ad_review-list.php?d=<id>` | `d` (`$_GET`, entier), `t` (horodatage, ignoré) | 200, liste relue après `DELETE`, sans message (`admin/ad_review-list.php:20-23`) | 302 si non administrateur ; identifiant inconnu : 200 sans effet | Garde administrateur ; aucun jeton CSRF |
| `GET /admin/ad_review-edit.php` | `id` (`$_REQUEST`, entier) | 200, formulaire prérempli, ou avis le plus récent si `id` ≤ 0 (D4) (`admin/ad_review-edit.php:24-41`) | 200 « AdReview not exist. » si `id` > 0 inconnu ; 302 si non administrateur | Garde administrateur |
| `POST /admin/ad_review-edit.php` | corps urlencodé : `id` (entier) et `adreview_edit` (présence) + `rate`, `comment` ; ou `reset` ; ou `adreview_get` + `id` (recherche) | 200 : « Ad review modified succesfuly. » ou liste `ul.errors` (`admin/ad_review-edit.php:43-101`) | 200 avec messages de validation ; 200 « AdReview not exist. » ; 302 si non administrateur | Garde administrateur ; aucun jeton CSRF |
| `GET /admin/ad_review-create.php` | aucun | 200, texte « Create ad review on the frontend. » (`admin/ad_review-create.php:29`) | 302 si non administrateur | Garde administrateur |

- La page d'annonce `GET /ad.php?id=<id>` relève du module `11_ads` ; ce module n'y fournit que la lecture des avis et le fragment `templates/parts/reviews.php` (`ad.php:23`, `templates/ad.php:119`).

### Contrôle d'accès

| Action ou route | `ACT-visitor` | `ACT-ad-link-holder` | `ACT-member` | `ACT-admin` | Contrôle |
|---|---|---|---|---|---|
| Voir les avis d'une annonce active (`ad.php`) | autorisé | autorisé | autorisé | autorisé | aucun contrôle : `ad.php:15-23` |
| Ouvrir la page de dépôt (`GET /ad-review.php`) | page sans formulaire, invitation à se connecter | idem visiteur | formulaire | formulaire | `templates/ad-review.php:7`, `templates/ad-review.php:52` |
| Déposer un avis (`POST /ad-review.php`) | ignoré | ignoré | autorisé, une fois par annonce, y compris sur sa propre annonce | autorisé, une fois par annonce | `ad-review.php:20`, `ad-review.php:28` |
| Voir la liste d'administration (`admin/ad_review-list.php`) | redirigé | redirigé | redirigé | autorisé | `admin/ad_review-list.php:15-18` |
| Supprimer un avis (`?d=`) | redirigé | redirigé | redirigé | autorisé, tout avis | `admin/ad_review-list.php:15-18` |
| Modifier un avis (`admin/ad_review-edit.php`) | redirigé | redirigé | redirigé | autorisé, tout avis | `admin/ad_review-edit.php:19-22` |
| Ouvrir l'écran de création (`admin/ad_review-create.php`) | redirigé | redirigé | redirigé | autorisé | `admin/ad_review-create.php:14-17` |

- `ACT-ad-link-holder` n'a aucun droit propre ici : le code de l'annonce n'est pas lu par ce module ; sans session, il est traité comme un visiteur.
- L'administrateur est l'utilisateur d'identifiant 1, sans notion de rôle (`admin/include/db-user.php:173-177`) ; sur le site, il dépose des avis comme un membre.
- Un membre ne modifie ni ne supprime son propre avis : aucune page publique ne le permet.
- Les gardes d'administration sont suivies d'un `exit` : aucun traitement n'a lieu pour un non-administrateur.

### Pages & routes frontend

| Route | Composant racine | Composants enfants | Gardes | États visuels | Source |
|---|---|---|---|---|---|
| `/ad-review.php?id=<id>` | `templates/ad-review.php` | `templates/layout/page-top.php`, `templates/parts/panels.php`, `templates/forms/ad-review-form.php`, `templates/layout/page-right.php`, `templates/layout/page-footer.php` | aucune ; le formulaire n'est inclus que pour un utilisateur connecté | invitation à se connecter, formulaire, annonce inexistante, erreurs, succès ; ni chargement ni état vide | `templates/ad-review.php:1-60` |
| `/ad.php?id=<id>` (fragment « Reviews: ») | `templates/parts/reviews.php` | — (inclus par `templates/ad.php`, module `11_ads`) | aucune | liste des avis, vide (« No reviews yet. ») | `templates/parts/reviews.php:1-14`, `templates/ad.php:119` |
| `/admin/ad_review-list.php` | `admin/ad_review-list.php` | `admin/page-header.php`, `admin/page-left.php`, liens PEAR Pager, `admin/page-footer.php` | administrateur (id 1), sinon redirection vers `index.php` | liste, vide (« No records. ») ; aucun message après suppression | `admin/ad_review-list.php:34-92` |
| `/admin/ad_review-edit.php` | `admin/ad_review-edit.php` | `admin/page-header.php`, `admin/page-left.php`, formulaire `#form_adreview_edit` (recherche par Id ou édition), `admin/page-footer.php` | administrateur (id 1), sinon redirection vers `index.php` | recherche, édition, erreurs (`ul.errors`), succès (`p.success`) | `admin/ad_review-edit.php:78-154` |
| `/admin/ad_review-create.php` | `admin/ad_review-create.php` | `admin/page-header.php`, `admin/page-left.php`, `admin/page-footer.php` | administrateur (id 1), sinon redirection vers `index.php` | un seul état, texte de renvoi | `admin/ad_review-create.php:19-35` |

### Écrans et états

| Écran | État | Feature | Comment l'atteindre | Ce qui l'atteste | Règle | Source |
|---|---|---|---|---|---|---|
| `annonce-avis` | `avec-avis` | `01_ad_review_display` | Ouvrir une annonce active qui a reçu au moins un avis | Sous le titre « Reviews: », une ligne « Rate: n from 5 by » suivie du nom de l'auteur | R7 | `templates/parts/reviews.php:6-12` |
| `annonce-avis` | `sans-avis` | `01_ad_review_display` | Ouvrir une annonce active sans avis | « No reviews yet. » | R7 | `templates/parts/reviews.php:3-4` |
| `avis-annonce` | `non-connecte` | `02_ad_review_submit` | Sans être connecté, cliquer « Review » sur une annonce | « Please log in to use this function or click here to register. », aucun formulaire | R1 | `templates/ad-review.php:7-11` |
| `avis-annonce` | `defaut` | `02_ad_review_submit` | Connecté, cliquer « Review » sur une annonce active | Panneau « Rate this ad » : « Your rate » (1 à 5), « Your comment », compteur « The comment can be 200 characters more. », boutons « Send » et « Cancel » | R4 | `templates/forms/ad-review-form.php:1-52` |
| `avis-annonce` | `annonce-inexistante` | `02_ad_review_submit` | Connecté, ouvrir la page de dépôt d'une annonce inconnue | « The requested Ad is not exist or inactive. », le formulaire reste affiché | R2 | `templates/ad-review.php:14-18`, `templates/ad-review.php:52` |
| `avis-annonce` | `sans-id` | `02_ad_review_submit` | Connecté, ouvrir la page de dépôt sans identifiant d'annonce | Le formulaire « Rate this ad » s'affiche sans aucun message d'erreur | D1 | `ad-review.php:12-14`, `templates/ad-review.php:52` |
| `avis-annonce` | `note-invalide` | `02_ad_review_submit` | Connecté, sur une annonce pas encore notée, envoyer sans choisir de note | « Please correct the following errors » et « Please provide a valid rate. » | R4 | `ad-review.php:34-37` |
| `avis-annonce` | `commentaire-trop-long` | `02_ad_review_submit` | Connecté, sur une annonce pas encore notée, choisir une note et saisir 201 caractères | « The comment must be no more than 200 character long. » | R5 | `ad-review.php:39-42` |
| `avis-annonce` | `succes` | `02_ad_review_submit` | Connecté, sur une annonce pas encore notée, choisir une note et envoyer | « Your succesfuly reviewed the ad. » et le lien « Back to the Ad » ; le formulaire vide reste affiché | R6 | `templates/ad-review.php:22-27` |
| `avis-annonce` | `deja-note` | `02_ad_review_submit` | Connecté, envoyer un avis sur une annonce déjà notée par soi | « You have already reviewed this ad. » | R3 | `ad-review.php:28-31` |
| `admin-avis-liste` | `defaut` | `03_ad_review_admin_list` | Se connecter à l'administration puis ouvrir « Ad_review » → « List » | Tableau aux colonnes « Id », « Ad id », « User id », « Rate », « Operations » ; liens « Edit » et « Delete » par ligne | R11 | `admin/ad_review-list.php:48-80` |
| `admin-avis-liste` | `vide` | `03_ad_review_admin_list` | Ouvrir la liste quand aucun avis n'existe (à fournir : supposerait de vider la table de la base de test) | « No records. » | R11 | `admin/ad_review-list.php:60` |
| `admin-avis-liste` | `acces-refuse` | `03_ad_review_admin_list` | Ouvrir la liste des avis sans être connecté | Le formulaire de connexion de l'administration (« Login », lien « Lost password ») remplace la liste | R10 | `admin/ad_review-list.php:15-18`, `admin/index.php:57-80` |
| `admin-avis-edition` | `defaut` | `05_ad_review_admin_edit` | Cliquer « Edit » sur un avis de la liste | Titre « Edit AdReview ( id: N ) », liens « Ad id » et « User id » (deux fois), note cochée, champ « Message », boutons « Modify » et « Reset » | R13 | `admin/ad_review-edit.php:90`, `admin/ad_review-edit.php:115-144` |
| `admin-avis-edition` | `inexistant` | `05_ad_review_admin_edit` | Ouvrir l'édition d'un identifiant inconnu | « AdReview not exist. » et un champ « Id » avec le bouton « Edit » | R13 | `admin/ad_review-edit.php:28-31`, `admin/ad_review-edit.php:104-111` |
| `admin-avis-edition` | `sans-id` | `05_ad_review_admin_edit` | Ouvrir l'édition depuis l'entrée de menu « Edit », sans identifiant | Titre « Edit AdReview ( id: 0 ) », formulaire prérempli avec l'avis le plus récent | D4 | `admin/ad_review-edit.php:24-26`, `admin/ad_review-edit.php:90` |
| `admin-avis-edition` | `faux-succes-sans-id` | `05_ad_review_admin_edit` | Depuis l'état `sans-id`, saisir un commentaire et cliquer « Modify » | « Ad review modified succesfuly. » alors que rien n'est enregistré | D4 | `admin/ad_review-edit.php:68-72`, `admin/ad_review-edit.php:100` |
| `admin-avis-edition` | `note-invalide` | `05_ad_review_admin_edit` | Envoyer une note hors de 1 à 5 (à fournir : une note est toujours cochée dans le navigateur) | « Please provide a valid rate. » | R14 | `admin/ad_review-edit.php:53-56` |
| `admin-avis-edition` | `commentaire-vide` | `05_ad_review_admin_edit` | Vider le commentaire et cliquer « Modify » | « The comment field is required! » | R14 | `admin/ad_review-edit.php:58-61` |
| `admin-avis-edition` | `commentaire-trop-long` | `05_ad_review_admin_edit` | Saisir 501 caractères et cliquer « Modify » | « The comment must be no more than 500 character long. » | R14 | `admin/ad_review-edit.php:63-66` |
| `admin-avis-edition` | `reinitialise` | `05_ad_review_admin_edit` | Modifier le commentaire, cliquer « Reset » et confirmer « Do you really want to reset the form? » | Le formulaire réaffiche les valeurs enregistrées, sans message | R13 | `admin/ad_review-edit.php:43`, `admin/ad_review-edit.php:144` |
| `admin-avis-edition` | `succes` | `05_ad_review_admin_edit` | Cliquer « Modify » sur un avis existant | « Ad review modified succesfuly. » | R14 | `admin/ad_review-edit.php:100` |
| `admin-avis-creation` | `defaut` | `06_ad_review_admin_create` | Ouvrir « Ad_review » → « Create » | « Create ad review on the frontend. » | R15 | `admin/ad_review-create.php:29` |

## Scénarios et règles d'acceptation

### `01_ad_review_display` — Affichage des avis d'une annonce

**SC-01_ad_review_display-01** — Consulter les avis d'une annonce
- **Acteur** : `ACT-visitor` (aussi `ACT-ad-link-holder`, `ACT-member`, `ACT-admin`)
- **Déclencheur** : ouverture de la page d'une annonce
- **Préconditions** : annonce existante et active
- **Étapes** : le visiteur ouvre l'annonce ; sous la fiche, le bloc « Reviews: » liste les avis.
- **Résultat attendu** : pour chaque avis, du plus récent au plus ancien, « Rate: `<note>` from 5 by `<nom d'utilisateur>` » (lien vers la fiche du membre) et le commentaire s'il n'est pas vide ; « No reviews yet. » s'il n'y en a aucun.
- **Postconditions** : aucune.
- **Variantes et erreurs** : annonce inactive ou inconnue → « The requested Ad is inactive or not exist. », aucun avis affiché ; auteur supprimé → nom vide (D3).
- **Source** : `ad.php:15-23`, `templates/parts/reviews.php:1-14`, `templates/ad.php:121-128`

- `RA-01_ad_review_display-01` — Étant donné une annonce active ayant reçu des avis, quand un visiteur l'ouvre, alors chaque avis apparaît sous « Reviews: » sous la forme « Rate: `<note>` from 5 by `<nom d'utilisateur>` », le plus récent en premier — *observé*
- `RA-01_ad_review_display-02` — Étant donné un avis avec commentaire, quand l'annonce s'affiche, alors le commentaire apparaît sous la ligne de note ; sans commentaire, seule la ligne de note apparaît — *observé*
- `RA-01_ad_review_display-03` — Étant donné une annonce active sans avis, quand un visiteur l'ouvre, alors le bloc affiche « No reviews yet. » — *observé*
- `RA-01_ad_review_display-04` — Étant donné une annonce inactive ou inconnue, quand un visiteur l'ouvre, alors aucun avis n'est affiché et la page indique « The requested Ad is inactive or not exist. » — *observé*
- `RA-01_ad_review_display-05` — Étant donné un avis dont l'auteur a été supprimé (D3), quand l'annonce s'affiche, alors l'avis apparaît encore avec « by » suivi d'un nom vide — *à confirmer*
- `RA-01_ad_review_display-06` — Étant donné une annonce avec de nombreux avis, quand elle s'affiche, alors tous les avis sont listés sans pagination et aucune note moyenne n'est calculée — *observé*

### `02_ad_review_submit` — Dépôt d'un avis

**SC-02_ad_review_submit-01** — Noter une annonce
- **Acteur** : `ACT-member` (aussi `ACT-admin`)
- **Déclencheur** : lien « Review » de la page d'annonce, puis bouton « Send »
- **Préconditions** : connecté ; annonce existante et active ; pas encore d'avis de ce membre sur cette annonce
- **Étapes** : le membre ouvre la page de dépôt, choisit une note de 1 à 5, saisit éventuellement un commentaire (200 caractères au plus), envoie.
- **Résultat attendu** : « Your succesfuly reviewed the ad. » avec le lien « Back to the Ad » ; le formulaire vide reste affiché.
- **Postconditions** : une ligne de plus dans `ad_review` (annonce, membre, note, commentaire sans balises) ; l'avis est visible sur l'annonce.
- **Variantes et erreurs** : note absente ou hors bornes → « Please provide a valid rate. » ; commentaire trop long → « The comment must be no more than 200 character long. » ; les saisies sont reprises dans le formulaire.
- **Source** : `ad-review.php:20-47`, `templates/ad-review.php:20-41`, `templates/forms/ad-review-form.php:14-25`

- `RA-02_ad_review_submit-01` — Étant donné un membre connecté qui n'a pas encore noté une annonce active, quand il choisit la note 4 et envoie, alors « Your succesfuly reviewed the ad. » s'affiche et l'avis est enregistré à son nom avec la note 4 — *observé*
- `RA-02_ad_review_submit-02` — Étant donné un membre connecté sur une annonce qu'il n'a pas notée, quand il envoie sans note ou avec une note hors de 1 à 5, alors « Please provide a valid rate. » s'affiche et rien n'est enregistré — *observé*
- `RA-02_ad_review_submit-03` — Étant donné un membre connecté sur une annonce qu'il n'a pas notée, quand il envoie un commentaire de 201 caractères, alors « The comment must be no more than 200 character long. » s'affiche et rien n'est enregistré — *observé*
- `RA-02_ad_review_submit-04` — Étant donné un commentaire contenant des balises HTML, quand l'avis est enregistré, alors les balises sont retirées et seul le texte est conservé — *observé*
- `RA-02_ad_review_submit-05` — Étant donné un avis enregistré, quand la page de dépôt se réaffiche, alors le formulaire est vide ; après une erreur, la note et le commentaire saisis sont repris — *observé*
- `RA-02_ad_review_submit-06` — Étant donné un avis déposé sans commentaire, quand il est enregistré, alors il est accepté et s'affiche sans commentaire sur l'annonce — *observé*
- `RA-02_ad_review_submit-07` — Étant donné un annonceur connecté, quand il note sa propre annonce, alors l'avis est accepté comme celui de tout autre membre — *observé*
- `RA-02_ad_review_submit-08` — Étant donné un avis déposé, quand il est enregistré, alors il est publié immédiatement sans modération préalable — *observé*
- `RA-02_ad_review_submit-19` — Étant donné un membre connecté sur une annonce qu'il n'a pas notée, quand il envoie un commentaire de plusieurs lignes que le compteur montre à 0 caractère restant ou plus, alors « The comment must be no more than 200 character long. » peut s'afficher, chaque retour à la ligne comptant 2 caractères pour le serveur (D15) — *à confirmer*
- `RA-02_ad_review_submit-20` — Étant donné un commentaire saisi dans le formulaire, quand le membre tape 199 caractères puis Entrée, alors l'avis est accepté et 201 caractères sont enregistrés (le compteur affiche 0) ; quand il tape 200 caractères puis Entrée, le navigateur envoie `\r\n` et l'avis est refusé par « The comment must be no more than 200 character long. » ; seul un `\n` final isolé, envoyé par une requête directe, passe avec 200 caractères (201 enregistrés, `ad-review.php:39`) (D15) — *à confirmer*

**SC-02_ad_review_submit-02** — Noter deux fois la même annonce
- **Acteur** : `ACT-member`
- **Déclencheur** : bouton « Send » sur une annonce déjà notée
- **Préconditions** : connecté ; un avis de ce membre existe déjà sur l'annonce
- **Étapes** : le membre rouvre la page de dépôt (le formulaire est proposé), choisit une note et envoie.
- **Résultat attendu** : « You have already reviewed this ad. », quelles que soient la note et le commentaire.
- **Postconditions** : aucun nouvel avis ; l'avis existant n'est pas modifié.
- **Variantes et erreurs** : deux envois simultanés peuvent créer deux avis (D2).
- **Source** : `ad-review.php:28-31`, `admin/include/db-ad-review.php:43-55`

- `RA-02_ad_review_submit-09` — Étant donné un membre qui a déjà noté une annonce, quand il envoie un nouvel avis, alors « You have already reviewed this ad. » s'affiche, aucun avis n'est ajouté et l'avis existant reste inchangé — *observé*
- `RA-02_ad_review_submit-10` — Étant donné un membre qui a déjà noté une annonce, quand il envoie une note invalide, alors seul « You have already reviewed this ad. » s'affiche, sans le message de note — *observé*
- `RA-02_ad_review_submit-11` — Étant donné un membre qui a déjà noté une annonce, quand il ouvre la page de dépôt, alors le formulaire est proposé sans indiquer que l'annonce est déjà notée (D14) — *à confirmer*
- `RA-02_ad_review_submit-12` — Étant donné deux envois simultanés du même membre sur la même annonce (D2), quand ils sont traités, alors deux avis peuvent être enregistrés — *à confirmer*

**SC-02_ad_review_submit-03** — Tenter de noter sans être connecté
- **Acteur** : `ACT-visitor` (aussi `ACT-ad-link-holder`)
- **Déclencheur** : lien « Review » de la page d'annonce
- **Préconditions** : aucune session
- **Étapes** : le visiteur ouvre la page de dépôt.
- **Résultat attendu** : « Please log in to use this function or click here to register. » avec un lien vers l'inscription ; aucun formulaire.
- **Postconditions** : aucune ; un envoi direct du formulaire est ignoré.
- **Variantes et erreurs** : ce message s'affiche avant toute vérification de l'annonce.
- **Source** : `templates/ad-review.php:7-11`, `templates/ad-review.php:52`, `ad-review.php:20`

- `RA-02_ad_review_submit-13` — Étant donné un visiteur non connecté, quand il ouvre la page de dépôt d'une annonce, alors il lit « Please log in to use this function or click here to register. » et aucun formulaire n'est affiché — *observé*
- `RA-02_ad_review_submit-14` — Étant donné un visiteur non connecté, quand il envoie directement un avis, alors rien n'est enregistré et le même message s'affiche — *observé*

**SC-02_ad_review_submit-04** — Noter une annonce inexistante ou sans identifiant
- **Acteur** : `ACT-member`
- **Déclencheur** : ouverture de la page de dépôt avec un identifiant inconnu, ou sans identifiant
- **Préconditions** : connecté
- **Étapes** : le membre ouvre la page de dépôt ; éventuellement, il envoie le formulaire.
- **Résultat attendu** : identifiant inconnu → « The requested Ad is not exist or inactive. », le formulaire restant affiché (D8) ; sans identifiant → formulaire sans erreur, et l'envoi enregistre un avis sur l'annonce 0 (D1) ; identifiant négatif → formulaire sans erreur, et chaque envoi affiche le succès, sans jamais être refusé comme doublon (D1).
- **Postconditions** : sans identifiant, un avis orphelin (annonce 0) est créé ; avec un identifiant négatif, un avis orphelin (annonce 0) par envoi en mode SQL non strict, aucun en mode strict.
- **Variantes et erreurs** : annonce inactive → même message que l'identifiant inconnu.
- **Source** : `ad-review.php:12-14`, `admin/include/db-table.php:204`, `templates/ad-review.php:14-18`, `templates/ad-review.php:52`, `ad-review.php:46`, `db-install.sql:69`, `admin/include/db-ad-review.php:49`

- `RA-02_ad_review_submit-15` — Étant donné un membre connecté, quand il ouvre la page de dépôt d'une annonce inconnue ou inactive, alors « The requested Ad is not exist or inactive. » s'affiche — *observé*
- `RA-02_ad_review_submit-16` — Étant donné un membre connecté sur une annonce inconnue (D8), quand la page s'affiche, alors le formulaire de note reste proposé sous le message d'erreur — *à confirmer*
- `RA-02_ad_review_submit-17` — Étant donné un membre connecté et au moins une annonce active (D1), quand il envoie un avis sans identifiant d'annonce ou avec l'identifiant 0, alors « Your succesfuly reviewed the ad. » s'affiche et un avis est enregistré sur l'annonce 0 — *à confirmer*
- `RA-02_ad_review_submit-18` — Étant donné un membre connecté et au moins une annonce active (D1), quand il envoie deux fois un avis avec l'identifiant d'annonce -5, alors « Your succesfuly reviewed the ad. » s'affiche les deux fois, sans « You have already reviewed this ad. », et deux avis sur l'annonce 0 sont enregistrés (mode SQL non strict) ou aucun (mode strict) — *à confirmer*

### `03_ad_review_admin_list` — Liste d'administration des avis

**SC-03_ad_review_admin_list-01** — Consulter les avis
- **Acteur** : `ACT-admin`
- **Déclencheur** : menu « Ad_review » → « List »
- **Préconditions** : connecté en administrateur (compte n° 1)
- **Étapes** : l'administrateur ouvre la liste ; 10 avis par page, du plus récent au plus ancien ; il navigue entre les pages.
- **Résultat attendu** : un tableau Id / Ad id / User id / Rate / Operations ; l'annonce mène à son édition, le membre à son compte ; liens « Edit » et « Delete ».
- **Postconditions** : aucune.
- **Variantes et erreurs** : table vide → « No records. » ; non-administrateur → renvoyé à l'accueil de l'administration.
- **Source** : `admin/ad_review-list.php:15-84`

- `RA-03_ad_review_admin_list-01` — Étant donné des avis enregistrés, quand l'administrateur ouvre la liste, alors chaque avis apparaît avec son identifiant, son annonce, son auteur, sa note et les actions Edit et Delete, le plus récent en premier — *observé*
- `RA-03_ad_review_admin_list-02` — Étant donné plus de 10 avis, quand l'administrateur ouvre la liste, alors 10 avis s'affichent et des liens de pagination apparaissent au-dessus et au-dessous du tableau — *observé*
- `RA-03_ad_review_admin_list-03` — Étant donné aucun avis, quand l'administrateur ouvre la liste, alors le tableau affiche « No records. » — *observé*
- `RA-03_ad_review_admin_list-04` — Étant donné un visiteur non connecté, quand il ouvre la liste des avis, alors il est redirigé vers la connexion de l'administration — *observé*
- `RA-03_ad_review_admin_list-05` — Étant donné un membre connecté autre que le compte n° 1, quand il ouvre la liste des avis, alors il est redirigé vers l'accueil de l'administration sans voir la liste — *observé*
- `RA-03_ad_review_admin_list-06` — Étant donné la liste d'administration, quand l'administrateur la consulte, alors ni le commentaire ni le nom de l'auteur n'y figurent : il doit ouvrir l'édition pour lire le commentaire — *observé*

### `04_ad_review_admin_delete` — Suppression d'un avis

**SC-04_ad_review_admin_delete-01** — Supprimer un avis
- **Acteur** : `ACT-admin`
- **Déclencheur** : lien « Delete » d'une ligne de la liste
- **Préconditions** : connecté en administrateur
- **Étapes** : l'administrateur clique « Delete », confirme « Are you sure to delete? ».
- **Résultat attendu** : la liste se réaffiche à la première page sans l'avis, sans message.
- **Postconditions** : la ligne `ad_review` est supprimée ; l'avis disparaît de l'annonce.
- **Variantes et erreurs** : refus de la confirmation → rien ne se passe ; identifiant inconnu → aucun effet, aucun message.
- **Source** : `admin/ad_review-list.php:20-23`, `admin/ad_review-list.php:72`

- `RA-04_ad_review_admin_delete-01` — Étant donné un avis existant, quand l'administrateur clique « Delete » et confirme, alors l'avis est supprimé et la liste se réaffiche sans lui ni message — *observé*
- `RA-04_ad_review_admin_delete-02` — Étant donné la demande de confirmation, quand l'administrateur la refuse, alors l'avis n'est pas supprimé — *observé*
- `RA-04_ad_review_admin_delete-03` — Étant donné un identifiant d'avis inconnu, quand la suppression est demandée, alors rien n'est supprimé et aucun message n'apparaît — *observé*
- `RA-04_ad_review_admin_delete-04` — Étant donné un membre connecté autre que le compte n° 1, quand il appelle le lien de suppression, alors il est redirigé et rien n'est supprimé — *observé*
- `RA-04_ad_review_admin_delete-05` — Étant donné un administrateur connecté (D7), quand une page tierce lui fait appeler le lien de suppression, alors l'avis est supprimé sans jeton ni confirmation — *à confirmer*

### `05_ad_review_admin_edit` — Modification d'un avis

**SC-05_ad_review_admin_edit-01** — Modifier la note et le commentaire
- **Acteur** : `ACT-admin`
- **Déclencheur** : lien « Edit » de la liste, puis bouton « Modify »
- **Préconditions** : connecté en administrateur ; avis existant
- **Étapes** : l'administrateur ouvre l'avis, change la note et le commentaire, clique « Modify ».
- **Résultat attendu** : « Ad review modified succesfuly. » et le formulaire relu depuis la base.
- **Postconditions** : `rate` et `comment` mis à jour ; annonce et auteur inchangés.
- **Variantes et erreurs** : note hors bornes → « Please provide a valid rate. » ; commentaire vide → « The comment field is required! » ; plus de 500 caractères → « The comment must be no more than 500 character long. » ; identifiant inconnu → « AdReview not exist. » ; « Reset » → retour aux valeurs enregistrées.
- **Source** : `admin/ad_review-edit.php:24-101`

- `RA-05_ad_review_admin_edit-01` — Étant donné un avis existant, quand l'administrateur change la note à 2 et le commentaire puis clique « Modify », alors « Ad review modified succesfuly. » s'affiche et l'avis porte la note 2 et le nouveau commentaire — *observé*
- `RA-05_ad_review_admin_edit-02` — Étant donné un identifiant d'avis inconnu, quand l'administrateur ouvre l'édition, alors « AdReview not exist. » s'affiche avec un champ de recherche par identifiant — *observé*
- `RA-05_ad_review_admin_edit-03` — Étant donné un avis existant, quand l'administrateur envoie une note hors de 1 à 5, alors « Please provide a valid rate. » s'affiche et rien n'est modifié — *observé*
- `RA-05_ad_review_admin_edit-04` — Étant donné un avis existant, quand l'administrateur vide le commentaire (ou n'y laisse que des espaces), alors « The comment field is required! » s'affiche et rien n'est modifié — *observé*
- `RA-05_ad_review_admin_edit-05` — Étant donné un avis existant, quand l'administrateur saisit un commentaire de 501 caractères, alors « The comment must be no more than 500 character long. » s'affiche et rien n'est modifié — *observé*
- `RA-05_ad_review_admin_edit-06` — Étant donné un formulaire modifié, quand l'administrateur clique « Reset » et confirme, alors les valeurs enregistrées sont réaffichées sans message — *observé*
- `RA-05_ad_review_admin_edit-07` — Étant donné un avis déposé sans commentaire (D5), quand l'administrateur veut seulement changer sa note, alors la modification est refusée tant qu'un commentaire n'est pas saisi — *à confirmer*
- `RA-05_ad_review_admin_edit-08` — Étant donné une erreur de validation (D11), quand le formulaire se réaffiche, alors la note cochée est celle de la base et non celle envoyée — *à confirmer*
- `RA-05_ad_review_admin_edit-09` — Étant donné l'édition ouverte sans identifiant (D4), quand l'administrateur clique « Modify », alors « Ad review modified succesfuly. » s'affiche alors qu'aucun avis n'est modifié — *à confirmer*
- `RA-05_ad_review_admin_edit-10` — Étant donné un membre connecté autre que le compte n° 1, quand il ouvre l'édition d'un avis, alors il est redirigé vers l'accueil de l'administration — *observé*

### `06_ad_review_admin_create` — Création depuis l'administration

**SC-06_ad_review_admin_create-01** — Ouvrir la création d'avis
- **Acteur** : `ACT-admin`
- **Déclencheur** : menu « Ad_review » → « Create »
- **Préconditions** : connecté en administrateur
- **Étapes** : l'administrateur ouvre l'écran.
- **Résultat attendu** : le texte « Create ad review on the frontend. », sans formulaire.
- **Postconditions** : aucune.
- **Variantes et erreurs** : non-administrateur → redirigé vers l'accueil de l'administration.
- **Source** : `admin/ad_review-create.php:14-29`

- `RA-06_ad_review_admin_create-01` — Étant donné un administrateur connecté, quand il ouvre « Create » des avis, alors il lit « Create ad review on the frontend. » et aucun formulaire n'est proposé — *observé*
- `RA-06_ad_review_admin_create-02` — Étant donné un visiteur ou un membre, quand il ouvre l'écran de création, alors il est redirigé vers l'administration — *observé*

### Synthèse

| Feature | Scénarios | Règles | Dont à confirmer |
|---|---|---|---|
| `01_ad_review_display` | 1 | 6 | 1 |
| `02_ad_review_submit` | 4 | 20 | 7 |
| `03_ad_review_admin_list` | 1 | 6 | 0 |
| `04_ad_review_admin_delete` | 1 | 5 | 1 |
| `05_ad_review_admin_edit` | 1 | 10 | 3 |
| `06_ad_review_admin_create` | 1 | 2 | 0 |
| **Total** | 9 | 49 | 12 |

## Effets de bord et entrées-sorties

### Lectures en base

| Table | Opération | Déclencheur | Source |
|---|---|---|---|
| `ad` | `SELECT id FROM ad WHERE 1=1 [AND id='<id>'] AND active='1' LIMIT 1` (`Table::exists`) | Page de dépôt, page d'annonce | `ad-review.php:14`, `ad.php:15`, `admin/include/db-table.php:198-218` |
| `ad`, `category`, `region`, `user` | `Ad::get_one( <id> )` : annonce, libellés de catégorie et de région, compte de l'annonceur par e-mail | Page de dépôt, page d'annonce | `ad-review.php:18`, `ad.php:19`, `admin/include/db-ad.php:44-61` |
| `ad_review` | `SELECT id FROM ad_review WHERE ad_id='%d' AND user_id='%d' LIMIT 1` | Envoi d'un avis par un utilisateur connecté | `admin/include/db-ad-review.php:47-54` |
| `ad_review`, `user` | `SELECT r.id, ad_id, user_id, rate, comment, u.username FROM ad_review r LEFT JOIN user u ON u.id=r.user_id WHERE 1=1 AND r.ad_id='<id>' ORDER BY id DESC` | Page d'une annonce active | `ad.php:23`, `admin/include/db-ad-review.php:81-86` |
| `ad_review` | `SELECT COUNT(id) FROM ad_review WHERE 1=1` | Liste d'administration | `admin/ad_review-list.php:25`, `admin/include/db-table.php:154-156` |
| `ad_review`, `user` | même jointure, `ORDER BY id DESC LIMIT <début>, 10` | Liste d'administration | `admin/ad_review-list.php:32` |
| `ad_review`, `user` | même jointure, `WHERE r.id='<id>' … LIMIT 1` (sans filtre si `id` ≤ 0) | Édition, avant et après modification | `admin/ad_review-edit.php:24`, `admin/ad_review-edit.php:74`, `admin/include/db-table.php:92-101` |

### Écritures en base

| Table | Opération | Conditions | Source |
|---|---|---|---|
| `ad_review` | `INSERT INTO ad_review (id,ad_id,user_id,rate,comment) VALUES ('','<annonce>','<membre>','<note>','<commentaire>')` | Utilisateur connecté, annonce « existante » (D1), pas d'avis existant, note et commentaire valides | `ad-review.php:44-47`, `admin/include/db-table.php:54-83` |
| `ad_review` | `UPDATE ad_review SET rate='<note>',comment='<commentaire>' WHERE id=<id>` (`id=0` sans identifiant, D4) | Administrateur, avis trouvé, note et commentaire valides | `admin/ad_review-edit.php:68-72`, `admin/include/db-table.php:170-189` |
| `ad_review` | `DELETE FROM ad_review WHERE 1=1 AND id='<d>' LIMIT 1` | Administrateur, paramètre `d` présent | `admin/ad_review-list.php:20-23`, `admin/include/db-table.php:226-246` |

### Événements émis

Aucun

### Appels externes

Aucun

### Effets induits sur d'autres modules

| Module | Effet | Source |
|---|---|---|
| `11_ads` | La page d'annonce lit et affiche les avis de l'annonce et porte le lien « Review » ; la suppression d'une annonce laisse ses avis en base (D3). | `ad.php:23`, `templates/ad.php:89`, `templates/ad.php:119`, `ad-removal.php:20`, `admin/ad-list.php:23` |
| `10_users` | Les avis affichent le nom d'utilisateur de l'auteur et un lien vers sa fiche publique ; la suppression ou le bannissement d'un compte laisse ses avis en base (D3). | `templates/parts/reviews.php:8`, `user-ban.php:27-29`, `admin/user-list.php:23` |

## Historique des révisions

| Révision | Date | Ajouts | Corrections |
|---|---|---|---|
| 1 | 2026-11-24 | Première analyse : 6 features (`01_ad_review_display` à `06_ad_review_admin_create`), 6 flux, 16 règles, 9 règles de validation, 13 défauts (D1-D13), 7 endpoints, 5 routes, 23 états d'écran, 9 scénarios, 46 règles d'acceptation. | Relecture indépendante, mode correction : D1 corrigé (cas négatif traité à part ; ancienne valeur : « Un identifiant d'annonce absent, nul ou négatif passe la vérification d'existence (`Table::exists()` n'ajoute le filtre `id` que s'il est > 0) : le formulaire s'affiche sans erreur et un envoi enregistre un avis rattaché à l'annonce 0, qui n'existe pas, avec le message de succès. », sources `ad-review.php:12-14`, `admin/include/db-table.php:204`, `ad-review.php:46`) ; cas limite « Identifiant d'annonce absent, nul ou négatif » scindé en « absent ou nul » et « négatif » (ancienne valeur : « la vérification devient « il existe une annonce active » ; le formulaire s'affiche sans erreur et un envoi enregistre un avis sur l'annonce 0 (D1) ») ; R2 (ancienne valeur : « hors identifiant absent ou nul, D1 ») et SC-02_ad_review_submit-04 complétés du cas négatif ; D13 complété de la balise `</span>` sans ouverture (ancienne valeur : « … et une balise `</p>` en double dans le message de succès. », sources `templates/parts/reviews.php:4`, `templates/ad-review.php:26`) ; ajouts : confirmation « Do you really want to reset the form? » (flux de modification, état `admin-avis-edition/reinitialise`), texte du compteur « The comment can be `<n>` characters more. » (cas limite, état `avis-annonce/defaut`, ancienne valeur « compteur « 200 » »), cas limite « Retours à la ligne dans le commentaire », RA-02_ad_review_submit-18 à -20 ; tests T50 à T63 et vérifications de texte dans les scénarios `avis-annonce/defaut` et `admin-avis-edition/reinitialise`. ; correction ciblée de la session après la re-relecture : RA-02_ad_review_submit-20 — ancienne valeur « un commentaire de 200 caractères suivi d'un retour à la ligne final est accepté, 201 enregistrés » ; corrigé : 199 + Entrée accepté (201), 200 + Entrée refusé (`\r\n`), `\n` isolé par requête directe seul accepté à 200 ; dernier test joué (200 caractères + `%0D%0A` → refus, aucune ligne). Relecture indépendante : 131 relus, 5 corrigés, 3 à confirmer ; tests : 97 prouvés, 0 contredits, 1 non testé ; inventaire : 3 oublis ajoutés, 0 écartés ; Relecture métier du 2026-11-24 : RA-02_ad_review_submit-07, RA-02_ad_review_submit-08, RA-01_ad_review_display-06, RA-03_ad_review_admin_list-06 : voulus (passent *observé*) ; noter sa propre annonce, publication sans modération, avis sans pagination ni moyenne et liste d'administration sans commentaire ni auteur : voulus ; défauts ajoutés : RA-02_ad_review_submit-11 → D14, RA-02_ad_review_submit-19, RA-02_ad_review_submit-20 → D15 ; les 12 règles restées *à confirmer* sont confirmées comme défauts |
