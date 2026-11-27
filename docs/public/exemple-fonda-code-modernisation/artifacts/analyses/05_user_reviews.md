# Analyse du module 05_user_reviews — Avis sur les membres

## Table des matières

- [Périmètre et fichiers](#périmètre-et-fichiers)
- [Fonctionnalités](#fonctionnalités)
- [Flux d'exécution interne](#flux-dexécution-interne)
  - [Dépôt d'un avis sur un membre](#dépôt-dun-avis-sur-un-membre)
  - [Affichage des avis reçus sur la fiche d'un membre](#affichage-des-avis-reçus-sur-la-fiche-dun-membre)
  - [Affichage de la liste d'administration](#affichage-de-la-liste-dadministration)
  - [Page de création de l'administration](#page-de-création-de-ladministration)
  - [Modification d'un avis par l'administrateur](#modification-dun-avis-par-ladministrateur)
  - [Suppression d'un avis](#suppression-dun-avis)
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
| `user-review.php` | Contrôleur du site public : vérifie le membre évalué, valide la note et le commentaire et enregistre l'avis d'un membre connecté. |
| `templates/user-review.php` | Vue de la page d'avis : choisit le panneau affiché (connexion requise, auto-évaluation, membre inexistant, succès, erreurs) et inclut le formulaire. |
| `templates/forms/user-review-form.php` | Formulaire « Rate this User » : note de 1 à 5 en boutons radio, commentaire avec compteur de 200 caractères, boutons Send et Cancel. |
| `admin/include/db-user-review.php` | Classe `UserReview` (table `user_review`, colonnes `reviewed_user, user_id, rate, comment`, tri `id DESC`) et son `get_all()` joint à `user` pour le nom de l'auteur. |
| `db-install.sql` | Schéma de la table `user_review` (sans date, sans clé étrangère, sans contrainte d'unicité) ; aucune donnée d'exemple dans `db-sample.sql`. |
| `user-view.php` | Fiche publique d'un membre (module `10_users`) : lit les avis reçus par le membre. |
| `templates/user-view.php` | Vue de la fiche publique : lien « Review this user » et inclusion du bloc des avis. |
| `templates/parts/reviews.php` | Bloc « Reviews: » partagé avec la page d'annonce (`07_ad_reviews`) : une ligne par avis, ou « No reviews yet. ». |
| `admin/user_review-list.php` | Écran d'administration : liste paginée des avis et suppression par lien GET (`?d=`). |
| `admin/user_review-edit.php` | Écran d'administration : recherche par identifiant et modification de la note et du commentaire. |
| `admin/user_review-create.php` | Écran d'administration sans formulaire : renvoie à la création depuis le site public. |
| `admin/include/db-table.php` | CRUD générique hérité par `UserReview` (`create`, `get_one`, `count`, `update`, `exists`, `delete`). |
| `admin/include/common.php` | Charge `db-user-review.php` à chaque page et calcule le groupe « User_review » du fil d'Ariane. |
| `admin/include/db-user.php` | `User::exists()` du membre évalué, `User::is_logged_in()` / `get_id()` de l'auteur, et entrée de menu « User_review » dérivée de `SHOW TABLES`. |
| `templates/parts/panels.php` | Rendu des panneaux d'information et d'erreur (`fieldset` + `legend`). |

## Fonctionnalités

Ordonnées du plus indépendant au plus dépendant : l'évaluation ne dépend que du compte connecté et du membre évalué (`10_users`) ; l'affichage lit les avis enregistrés ; les écrans d'administration s'appuient sur la liste.

| ID | Nom | Description |
|---|---|---|
| `01_user_review_create` | Évaluation d'un membre | Permet à un membre connecté de donner une note de 1 à 5 et un commentaire facultatif à un autre membre actif. |
| `02_user_review_display` | Avis reçus sur la fiche d'un membre | Affiche sur la fiche publique d'un membre actif tous les avis qu'il a reçus, du plus récent au plus ancien. |
| `03_user_review_admin_list` | Liste d'administration des avis | Affiche à l'administrateur les avis, 10 par page, avec les actions Edit et Delete, et une page « Create » qui renvoie au site public. |
| `04_user_review_admin_edit` | Modification d'un avis | Permet à l'administrateur de changer la note et le commentaire d'un avis existant. |
| `05_user_review_admin_delete` | Suppression d'un avis | Permet à l'administrateur de supprimer un avis depuis la liste. |

## Flux d'exécution interne

### Dépôt d'un avis sur un membre

1. `user-review.php` charge l'initialisation commune (`admin/include/common.php`, session, connexion, compteurs) (`user-review.php:10`).
2. L'identifiant du membre évalué est lu dans `$_REQUEST['id']` et converti en entier, 0 par défaut (`user-review.php:12`).
3. `User::exists($r_id, array('active' => 1))` vérifie qu'un compte actif porte cet identifiant (`user-review.php:14`, `admin/include/db-table.php:198-218`). S'il existe, la ligne du membre est lue (`user-review.php:18`).
4. Le traitement n'a lieu que si le membre existe, que le formulaire est soumis (`send`) **et** que l'internaute est connecté (`user-review.php:16`, `user-review.php:20`). Aucune autre condition : ni contrôle d'auto-évaluation, ni contrôle d'avis déjà donné.
5. Validation : la note est convertie en entier et doit valoir 1 à 5 ; le commentaire est débarrassé de ses balises (`strip_tags`) et ne doit pas dépasser 200 caractères (`user-review.php:25-36`). Les erreurs s'accumulent dans `$errors`.
6. Si tout est valide, `UserReview::create()` insère l'avis : membre évalué, auteur = `User::get_id()` (session), note, commentaire (`user-review.php:38-41`, `admin/include/db-table.php:54-83`).
7. La vue `templates/user-review.php` choisit le panneau, dans cet ordre (`templates/user-review.php:7-52`) :
   - visiteur non connecté → « Please log in to use this function or click here to register. » ;
   - membre connecté sur sa propre fiche → « You can't review yourself. » et « Go back » ;
   - membre évalué inexistant ou inactif → « The requested User is not exist or inactive. » ;
   - envoi valide → « Your succesfuly reviewed the User. » et « Back to the User's profile » ;
   - envoi invalide → panneau « Please correct the following errors » listant les messages.
8. Le formulaire est inclus dès que l'internaute est connecté et n'est pas sur sa propre fiche, quel que soit le panneau (`templates/user-review.php:60`) : il reste affiché après un succès, et aussi pour un membre inexistant (D7). Il est pré-rempli après une erreur et vidé après un succès (`templates/forms/user-review-form.php:14-18`, `templates/forms/user-review-form.php:25`).

#### Appels sortants

- `10_users` : `User::exists()`, `User::get_one()`, `User::is_logged_in()`, `User::get_id()` (`user-review.php:14`, `user-review.php:18`, `user-review.php:20`, `user-review.php:40`, `admin/include/db-user.php:125-128`, `admin/include/db-user.php:173-177`).
- `07_layout` (transverse) : en-tête, colonne de droite et pied de page (`templates/user-review.php:1`, `templates/user-review.php:66-68`).

### Affichage des avis reçus sur la fiche d'un membre

1. `user-view.php` (module `10_users`) vérifie que le membre existe et est actif (`user-view.php:12-16`).
2. Si oui, `UserReview::get_all(array('reviewed_user' => $id))` lit tous ses avis reçus, sans limite, triés `ORDER BY id DESC`, avec le nom de l'auteur par `LEFT JOIN user` (`user-view.php:20`, `admin/include/db-user-review.php:47-72`).
3. La vue affiche le lien « Review this user » vers `user-review.php?id=<id>` à tout internaute (`templates/user-view.php:50`), puis inclut le bloc `templates/parts/reviews.php` (`templates/user-view.php:62`).
4. Le bloc titre « Reviews: » ; sans avis, il affiche « No reviews yet. » ; sinon, pour chaque avis, « Rate: N from 5 by `<auteur>` » (lien vers la fiche de l'auteur) et le commentaire s'il n'est pas vide (`templates/parts/reviews.php:1-14`).
5. Membre inexistant ou inactif : pas de bloc d'avis, panneau « The requested user is inactive or not exist. » (`templates/user-view.php:65-73`).

### Affichage de la liste d'administration

1. Garde : utilisateur non connecté ou d'identifiant ≠ 1 → redirection vers `index.php` (connexion de l'administration) et fin du script (`admin/user_review-list.php:15-18`).
2. Suppression éventuelle (`?d=`), voir plus bas (`admin/user_review-list.php:20-23`).
3. `UserReview::count()` compte tous les avis ; le Pager PEAR est configuré en mode glissant, 10 par page, deux pages de part et d'autre, en excluant `o`, `r`, `d`, `t`, `e` des liens (`admin/user_review-list.php:25-30`).
4. `UserReview::get_all(array(), '', '<offset>, 10')` lit la page courante, plus récents en tête (`admin/user_review-list.php:32`, `admin/include/db-user-review.php:34`).
5. Le tableau affiche Id, reviewed user, User id, Rate, Operations ; les deux identifiants de membres sont des liens vers `user-edit.php` ; Operations porte Edit (`user_review-edit.php` + chaîne de requête courante) et Delete (lien GET avec `confirm()`) ; total nul → « No records. » (`admin/user_review-list.php:48-80`). Le commentaire n'est pas affiché.
6. Les liens de pagination s'affichent au-dessus du tableau s'il y a plus de 10 avis, et toujours au-dessous (`admin/user_review-list.php:44`, `admin/user_review-list.php:84`).

### Page de création de l'administration

1. Garde administrateur (`admin/user_review-create.php:14-17`).
2. La page n'affiche que le texte « Create user review on the frontend. », sans formulaire ni lien (`admin/user_review-create.php:29`). Elle existe parce que le menu dérivé de `SHOW TABLES` propose « Create » pour chaque table (`admin/include/db-user.php:78`).

### Modification d'un avis par l'administrateur

1. Le titre de groupe est forcé à « UserReview » et le sous-titre à « Edit » (`admin/user_review-edit.php:14-15`) ; l'identifiant est lu dans `$_REQUEST['id']` (`admin/user_review-edit.php:17`).
2. Garde administrateur (`admin/user_review-edit.php:19-22`).
3. `UserReview::get_one($id)` lit l'avis ; avec un identifiant ≤ 0, aucun filtre `id` n'est posé et la requête renvoie l'avis le plus récent (`admin/user_review-edit.php:24-26`, `admin/include/db-table.php:92-101`) (D4).
4. Identifiant > 0 inconnu → erreur « UserReview not exist. » et formulaire de recherche (champ Id, bouton Edit `adreview_get`) (`admin/user_review-edit.php:28-31`, `admin/user_review-edit.php:104-111`).
5. Avis trouvé → valeurs enregistrées chargées dans `$p_*` (`admin/user_review-edit.php:33-41`).
6. Bouton Reset → `$_POST` vidé, les valeurs enregistrées restent affichées (`admin/user_review-edit.php:43`).
7. Bouton Modify (`adreview_edit`) → note convertie en entier (1 à 5), commentaire `trim(strip_tags())`, obligatoire et ≤ 500 caractères (`admin/user_review-edit.php:45-66`).
8. Valide → `UserReview::update($id, array('rate', 'comment'))` puis relecture de l'avis (`admin/user_review-edit.php:68-75`, `admin/include/db-table.php:170-189`).
9. Rendu : titre « Edit UserReview » suivi de « ( id: N) » ; erreurs en `ul.errors`, succès « User review modified succesfuly. » ; membre évalué et auteur en liens de lecture seule (l'auteur deux fois), note en boutons radio cochés d'après la valeur **enregistrée**, commentaire d'après la saisie (`admin/user_review-edit.php:88-146`).

### Suppression d'un avis

1. Garde administrateur (`admin/user_review-list.php:15-18`).
2. Si `?d=` est présent, il est converti en entier et `UserReview::delete($d)` exécute `DELETE … WHERE id='<d>' LIMIT 1` ; un identifiant ≤ 0 ne pose pas de filtre `id` mais `LIMIT 1` reste (`admin/user_review-list.php:20-23`, `admin/include/db-table.php:226-246`).
3. La liste est ensuite comptée et affichée normalement, sans message (`admin/user_review-list.php:25-32`).

## Règles du métier

### Règles métier implémentées

| # | Règle | Source |
|---|---|---|
| R1 | Seul un internaute connecté peut enregistrer un avis ; la garde ne porte que sur le traitement de l'envoi, la page d'avis s'affiche à tous. | `user-review.php:20`, `templates/user-review.php:7-11` |
| R2 | Le membre évalué doit exister et être actif (`active = 1`) ; sinon aucun avis n'est enregistré et un membre connecté voit « The requested User is not exist or inactive. ». | `user-review.php:14-16`, `templates/user-review.php:21-25` |
| R3 | La note est obligatoire et vaut un entier de 1 à 5 (la saisie est convertie en entier). | `user-review.php:25`, `user-review.php:28-31` |
| R4 | Le commentaire est facultatif ; ses balises HTML sont retirées puis il ne doit pas dépasser 200 caractères (comptés en caractères Unicode). | `user-review.php:26`, `user-review.php:33-36` |
| R5 | Un avis enregistre le membre évalué, l'auteur (le membre connecté, pris dans la session), la note et le commentaire, sans date ni statut de modération : il est visible dès l'enregistrement. | `user-review.php:40`, `db-install.sql:266-275` |
| R6 | Aucune limite au nombre d'avis : un même membre peut évaluer plusieurs fois le même membre (D2). | `user-review.php:20-41`, `db-install.sql:266-275` |
| R7 | Sur sa propre fiche d'avis, un membre connecté voit « You can't review yourself. » sans formulaire ; ce refus n'est qu'affiché, le traitement ne le vérifie pas (D1). | `templates/user-review.php:14-18`, `templates/user-review.php:60`, `user-review.php:20` |
| R8 | Après un envoi valide, le formulaire reste affiché, vidé, sous le message de succès ; après une erreur, il est pré-rempli avec la note et le commentaire saisis. | `templates/user-review.php:60`, `templates/forms/user-review-form.php:14-18`, `templates/forms/user-review-form.php:25` |
| R9 | La fiche publique d'un membre actif liste tous les avis qu'il a reçus, du plus récent au plus ancien, sans pagination ni note moyenne : « Rate: N from 5 by `<auteur>` » et le commentaire s'il n'est pas vide ; sans avis, « No reviews yet. ». | `user-view.php:20`, `admin/include/db-user-review.php:34`, `templates/parts/reviews.php:1-14` |
| R10 | Les trois écrans d'administration des avis sont réservés à l'utilisateur d'identifiant 1 ; tout autre internaute est redirigé vers `admin/index.php` avant tout traitement. | `admin/user_review-list.php:15-18`, `admin/user_review-edit.php:19-22`, `admin/user_review-create.php:14-17` |
| R11 | La liste d'administration affiche 10 avis par page, plus récents en tête, avec l'identifiant, le membre évalué, l'auteur et la note ; le commentaire n'y figure pas. | `admin/user_review-list.php:25-32`, `admin/user_review-list.php:51-68`, `admin/include/db-user-review.php:34` |
| R12 | L'administration ne crée pas d'avis : sa page « Create » renvoie au site public par le seul texte « Create user review on the frontend. ». | `admin/user_review-create.php:29` |
| R13 | L'administrateur ne modifie que la note et le commentaire d'un avis ; le membre évalué et l'auteur sont affichés en lecture seule. | `admin/user_review-edit.php:70`, `admin/user_review-edit.php:117-127` |
| R14 | À la modification, la note vaut un entier de 1 à 5 et le commentaire est obligatoire après `trim`, balises retirées, 500 caractères au plus (D3). | `admin/user_review-edit.php:47-66` |
| R15 | Seul un avis existant se modifie ; un identifiant positif inconnu affiche « UserReview not exist. » et un champ de saisie de l'identifiant. | `admin/user_review-edit.php:28-31`, `admin/user_review-edit.php:104-111` |
| R16 | Le bouton Reset de la modification, après confirmation JavaScript « Do you really want to reset the form? », abandonne la saisie et réaffiche les valeurs enregistrées. | `admin/user_review-edit.php:43`, `admin/user_review-edit.php:144` |
| R17 | La suppression retire un seul avis, désigné par son identifiant, sans contrôle d'existence et sans message ; l'avis disparaît aussitôt de la fiche publique. | `admin/user_review-list.php:20-23`, `admin/include/db-table.php:226-246` |

### Cas limites

- **Visiteur sur un membre inexistant** : le panneau de connexion l'emporte sur l'erreur ; il voit « Please log in to use this function or click here to register. » et non « The requested User is not exist or inactive. » (`templates/user-review.php:7-11`).
- **Membre connecté sur un membre inexistant** : l'erreur s'affiche, mais le formulaire aussi, avec un identifiant caché vide et un lien Cancel vers `user-view.php?id=` ; l'envoi ne produit rien (D7, `templates/user-review.php:60`, `templates/forms/user-review-form.php:9`, `templates/forms/user-review-form.php:44`).
- **Note non numérique ou décimale** : `(int)` donne 0 pour « abc » (refusée), 3 pour « 3abc » ou « 3.9 » (acceptée) (`user-review.php:25`).
- **Commentaire composé seulement de balises** : `strip_tags` le vide et il est enregistré vide ; à l'inverse, un commentaire de plus de 200 caractères bruts mais de 200 au plus sans balises est accepté (`user-review.php:26`, `user-review.php:33`).
- **Compteur JavaScript** : il compte en unités du navigateur et colore le champ en rouge au-delà de 200 sans bloquer l'envoi ; seule la validation serveur refuse (`templates/forms/user-review-form.php:25-27`, `js-func.js:55-61`).
- **Commentaire non UTF-8** : `preg_match` échoue et le commentaire est refusé avec le message de longueur (`user-review.php:33`).
- **Auteur supprimé** : l'avis reste, le `LEFT JOIN` ne trouve plus de nom et la fiche affiche « Rate: N from 5 by » suivi d'un lien vide (D6, `admin/include/db-user-review.php:62`, `templates/parts/reviews.php:8`).
- **Édition sans identifiant et aucun avis en base** : `get_one(0)` ne renvoie rien, le formulaire de recherche s'affiche sans message (`admin/user_review-edit.php:26-31`).
- **Édition sans identifiant avec des avis** : le plus récent est présenté comme modifiable sous « ( id: 0) », et la soumission ne modifie rien (D4).
- **Avis sans commentaire à modifier** : un avis déposé sans commentaire sur le site ne peut pas être enregistré par l'administration sans lui ajouter un commentaire (« The comment field is required! ») (D3).
- **Page de liste au-delà de la dernière** : un `pageID` supérieur au nombre de pages est ramené à la dernière page (`admin/Pager/Common.php:1666-1669`, puis `admin/Pager/Common.php:844` dans `_generatePageData()`, appelé par `build()` depuis `admin/Pager/Sliding.php:83`) ; `getOffsetByPageId()` renvoie les bornes de cette dernière page (`admin/Pager/Common.php:639-651`) et le tableau affiche ses avis. Le tableau n'est vide que si le total vaut 0, et « No records. » s'affiche alors (`admin/user_review-list.php:60`).
- **Champs absents de la requête** : `$_POST['comment']` (site et administration) et `$_POST['rate']` (administration) sont lus sans `isset` ; une requête qui ne les porte pas (en administration, aucun bouton radio coché) lève un avertissement « Undefined index », non affiché (`display_errors` à 0) mais journalisé, puis la valeur vide est validée normalement : 0 → « Please provide a valid rate. », '' → commentaire vide accepté sur le site, « The comment field is required! » en administration (`user-review.php:26`, `admin/user_review-edit.php:47-48`, `admin/include/config.php:3-5`).
- **Membre connecté mais inactif sur sa propre page d'avis** : la connexion ne vérifie pas `active` (`admin/include/db-user.php:97-121`) ; sur sa propre page, `exists` échoue (`user-review.php:14`), `$user` n'est pas défini et le contrôle d'auto-évaluation ne se déclenche pas (`templates/user-review.php:14`) : il voit « The requested User is not exist or inactive. » et le formulaire (`templates/user-review.php:21-25`, `templates/user-review.php:60`) au lieu de « You can't review yourself. » ; l'envoi n'enregistre rien (`user-review.php:16-20`). Complète D7.
- **Suppression avec `d` ≤ 0** : sans filtre `id`, `DELETE FROM user_review WHERE 1=1 LIMIT 1` supprime une ligne quelconque ; `d=0` n'est jamais produit par l'interface (identifiants ≥ 1), seulement par un lien forgé (`admin/include/db-table.php:230-244`).

### Comportements conditionnels

- La validation du site accumule les erreurs : note invalide et commentaire trop long donnent deux messages dans le même panneau « Please correct the following errors » (`user-review.php:28-36`, `templates/user-review.php:38-47`).
- La modification en administration accumule aussi ses erreurs, mais un commentaire vide n'est pas soumis au contrôle de longueur (`admin/user_review-edit.php:53-66`).
- Après une erreur de modification, le commentaire affiché est la saisie, mais les boutons radio reprennent la note enregistrée (D8, `admin/user_review-edit.php:130-138`).
- Le lien Edit de la liste recopie la chaîne de requête courante (`build_query_string`) : après une suppression, il emporte aussi `d` et `t`, que l'écran d'édition ignore (`admin/user_review-list.php:71`, `admin/include/common.php:203-218`).
- Sur l'écran d'édition, le groupe forcé « UserReview » ne correspond pas à l'entrée de menu « User_review » : le sous-menu du groupe reste replié, alors qu'il est déplié sur la liste (`admin/user_review-edit.php:14`, `admin/page-left.php:13`, `admin/include/common.php:62`).

### Règles de validation

| Champ | Contrainte | Message exact | Source |
|---|---|---|---|
| `id` (site) | Identifiant d'un membre existant et actif | The requested User is not exist or inactive. | `user-review.php:14`, `templates/user-review.php:21-25` |
| `rate` (site) | Entier de 1 à 5, obligatoire | Please provide a valid rate. | `user-review.php:28-31` |
| `comment` (site) | Facultatif ; balises retirées ; `/^[\s\S]{0,200}$/u` | The comment can't be more than 200 character long. | `user-review.php:26`, `user-review.php:33-36` |
| `id` (administration) | Identifiant > 0 d'un avis existant | UserReview not exist. | `admin/user_review-edit.php:28-31` |
| `rate` (administration) | Entier de 1 à 5 | Please provide a valid rate. | `admin/user_review-edit.php:53-56` |
| `comment` (administration) | Obligatoire après `trim` et retrait des balises | The comment field is required! | `admin/user_review-edit.php:58-61` |
| `comment` (administration) | `/^[\s\S]{0,500}$/u` | The comment must be no more than 500 character long. | `admin/user_review-edit.php:63-66` |

#### Défauts constatés

| # | Défaut | Criticité | Catégorie | Impact | Source |
|---|---|---|---|---|---|
| D1 | L'interdiction de s'évaluer soi-même n'existe que dans la vue : un membre qui envoie le formulaire sur sa propre fiche (requête directe) voit « You can't review yourself. », mais l'avis est enregistré avec `reviewed_user = user_id`. | Élevée | Intégrité des données | Limité | `user-review.php:20-41`, `templates/user-review.php:14-18` |
| D2 | Aucun contrôle d'unicité : un même membre peut déposer un nombre illimité d'avis sur un même membre, ce qui fausse la réputation affichée ; le module voisin des avis sur les annonces limite, lui, à un avis par membre. Retenu `Moyenne` car l'intention métier n'est pas établie. | Moyenne | Intégrité des données | Limité | `user-review.php:20-41`, `db-install.sql:266-275`, `ad-review.php:28` |
| D3 | Les règles du commentaire divergent entre site et administration : facultatif et 200 caractères au plus sur le site, obligatoire et 500 au plus en administration ; un avis déposé sans commentaire ne peut pas être corrigé (note seule) par l'administrateur, et l'administrateur peut enregistrer un commentaire plus long que le site ne l'accepte. | Moyenne | Intégrité des données | Limité | `user-review.php:33-36`, `admin/user_review-edit.php:58-66` |
| D4 | L'édition sans identifiant valide (entrée de menu « Edit », `id` absent, 0 ou négatif) présente l'avis le plus récent comme modifiable sous « ( id: 0) » ; la soumission exécute `UPDATE … WHERE id=0`, ne modifie rien et annonce « User review modified succesfuly. ». | Élevée | Qualité | Limité | `admin/user_review-edit.php:17`, `admin/user_review-edit.php:24-26`, `admin/user_review-edit.php:68-75`, `admin/include/db-table.php:96`, `admin/include/db-user.php:78` |
| D5 | Aucune protection CSRF : l'avis du site et la modification en administration sont des POST sans jeton, la suppression un simple lien GET dont la seule confirmation est un `confirm()` JavaScript. | Élevée | Sécurité | Limité | `user-review.php:20`, `admin/user_review-edit.php:45`, `admin/user_review-list.php:20-23`, `admin/user_review-list.php:72` |
| D6 | Les avis ne sont rattachés aux comptes par aucune clé étrangère et ne sont pas supprimés avec eux : le bannissement et la suppression d'un compte laissent les avis donnés et reçus ; un avis dont l'auteur a disparu s'affiche « by » suivi d'un lien sans nom. | Moyenne | Intégrité des données | Limité | `db-install.sql:266-275`, `user-ban.php:25-29`, `admin/user-list.php:23`, `admin/include/db-user-review.php:62`, `templates/parts/reviews.php:8` |
| D7 | Pour un membre évalué inexistant ou inactif, un membre connecté voit l'erreur **et** le formulaire d'avis, avec un identifiant caché vide et un lien Cancel vers `user-view.php?id=` ; l'envoi est ensuite ignoré sans message. | Basse | Qualité | Limité | `templates/user-review.php:21-25`, `templates/user-review.php:60`, `templates/forms/user-review-form.php:9`, `templates/forms/user-review-form.php:44` |
| D8 | Après une erreur de modification, les boutons radio reprennent la note enregistrée et non la note soumise, alors que le commentaire reprend la saisie : l'écran mélange deux états. | Basse | Qualité | Limité | `admin/user_review-edit.php:130-138` |
| D9 | Balisage incohérent : libellé « User id » et lien de l'auteur affichés deux fois en édition, formulaire et boutons nommés `adreview_*` (copiés des avis sur annonces), libellé `for='message'` sans champ correspondant et `</span>` orphelin dans le formulaire du site, « No reviews yet. » dans une cellule `<td>` hors tableau. | Basse | Maintenabilité | Limité | `admin/user_review-edit.php:121-127`, `admin/user_review-edit.php:88`, `templates/forms/user-review-form.php:24-26`, `templates/parts/reviews.php:4` |

## Interfaces exposées

### Endpoints HTTP

| Méthode & chemin | Paramètres attendus | Réponse | Erreurs | Middlewares traversés |
|---|---|---|---|---|
| `GET /user-review.php?id=<id>` | `id` (`$_REQUEST`, entier, membre évalué) | 200, page HTML : panneau selon l'état (connexion requise, auto-évaluation, membre inexistant) et formulaire « Rate this User » pour un membre connecté (`templates/user-review.php:7-60`) | aucun : 200 quoi qu'il arrive, l'erreur est dans la page | Session PHP (`admin/include/config.php:26`) ; aucune garde sur l'affichage |
| `POST /user-review.php?id=<id>` | corps urlencodé : `id` (entier, champ caché), `rate` (entier 1-5), `comment` (texte ≤ 200), `send` (présence) | 200 : « Your succesfuly reviewed the User. » ou panneau d'erreurs (`templates/user-review.php:27-48`) | 200 avec messages de validation ; visiteur : 200 sans traitement ; membre inexistant : 200 sans traitement | Session PHP ; contrôle `User::is_logged_in()` sur le traitement seulement ; aucun jeton CSRF |
| `GET /user-view.php?id=<id>` | `id` (`$_GET`, entier) — page du module `10_users`, bloc des avis seulement | 200, fiche du membre et bloc « Reviews: » (`templates/user-view.php:62`, `templates/parts/reviews.php:1-14`) | 200 « The requested user is inactive or not exist. » | Session PHP ; aucun contrôle |
| `GET /admin/user_review-list.php` | `pageID` (`$_GET`, entier, page du Pager, défaut 1) | 200, tableau des avis de la page (`admin/user_review-list.php:44-84`) | 302 vers `index.php` si non administrateur (`admin/user_review-list.php:15-18`) | Session PHP, garde administrateur |
| `GET /admin/user_review-list.php?d=<id>` | `d` (`$_GET`, entier), `t` (horodatage, ignoré) | 200, liste relue après `DELETE` ; aucun message (`admin/user_review-list.php:20-23`) | 302 si non administrateur ; identifiant inconnu : 200 sans effet | Garde administrateur ; aucun jeton CSRF |
| `GET /admin/user_review-create.php` | aucun | 200, texte « Create user review on the frontend. » (`admin/user_review-create.php:29`) | 302 si non administrateur | Garde administrateur |
| `GET /admin/user_review-edit.php?id=<id>` | `id` (`$_REQUEST`, entier) | 200, formulaire pré-rempli, ou avis le plus récent si `id` ≤ 0 (D4) (`admin/user_review-edit.php:24-41`) | 200 « UserReview not exist. » si `id` > 0 inconnu ; 302 si non administrateur | Garde administrateur |
| `POST /admin/user_review-edit.php` | corps urlencodé : `id` (entier) + `adreview_edit` (présence), `rate`, `comment` ; ou `reset` ; ou `adreview_get` + `id` (recherche) | 200 : « User review modified succesfuly. » ou liste `ul.errors` (`admin/user_review-edit.php:43-101`) | 200 avec messages de validation ; 200 « UserReview not exist. » ; 302 si non administrateur | Garde administrateur ; aucun jeton CSRF |

### Contrôle d'accès

| Action ou route | `ACT-visitor` | `ACT-ad-link-holder` | `ACT-member` | `ACT-admin` | Contrôle |
|---|---|---|---|---|---|
| Voir la page d'avis (`user-review.php`) | autorisé, sans formulaire | autorisé, sans formulaire | autorisé, formulaire sauf sur sa propre fiche | autorisé, formulaire sauf sur sa propre fiche (n° 1) | aucun contrôle d'accès ; affichage conditionné par `templates/user-review.php:7`, `templates/user-review.php:60` |
| Enregistrer un avis (`POST user-review.php`) | refusé, sans message propre | refusé | autorisé, sur tout membre actif, y compris lui-même (D1) | autorisé, idem | `user-review.php:20` |
| Voir les avis reçus d'un membre (`user-view.php`) | autorisé | autorisé | autorisé | autorisé | aucun contrôle : `user-view.php:12-21` |
| Voir la liste d'administration (`admin/user_review-list.php`) | redirigé | redirigé | redirigé | autorisé | `admin/user_review-list.php:15-18` |
| Supprimer un avis (`?d=`) | redirigé | redirigé | redirigé | autorisé, tout avis | `admin/user_review-list.php:15-18` |
| Voir la page « Create » (`admin/user_review-create.php`) | redirigé | redirigé | redirigé | autorisé | `admin/user_review-create.php:14-17` |
| Modifier un avis (`admin/user_review-edit.php`) | redirigé | redirigé | redirigé | autorisé, tout avis | `admin/user_review-edit.php:19-22` |

- L'administrateur est l'utilisateur d'identifiant 1, sans notion de rôle (`admin/include/db-user.php:173-177`, `admin/user_review-list.php:15`).
- L'auteur d'un avis ne peut ni le modifier ni le supprimer : seules les pages d'administration le permettent (`admin/user_review-edit.php:19-22`, `admin/user_review-list.php:20-23`).
- Un compte non activé peut se connecter (`admin/include/db-user.php:99`) et donc déposer des avis : seul le membre **évalué** doit être actif (`user-review.php:14`).

### Pages & routes frontend

| Route | Composant racine | Composants enfants | Gardes | États visuels | Source |
|---|---|---|---|---|---|
| `/user-review.php?id=<id>` | `templates/user-review.php` | `templates/layout/page-top.php`, `templates/parts/panels.php`, `templates/forms/user-review-form.php` (`#form_rate_user`), `templates/layout/page-right.php`, `templates/layout/page-footer.php` | aucune sur l'affichage ; formulaire masqué au visiteur et sur sa propre fiche | connexion requise, défaut (formulaire), erreurs, succès, auto-évaluation, membre inexistant ; ni chargement ni vide | `templates/user-review.php:1-68` |
| `/user-view.php?id=<id>` (bloc des avis) | `templates/user-view.php` (module `10_users`) | `templates/parts/reviews.php` (`#review`) | aucune | avec avis, vide (« No reviews yet. »), membre inexistant (bloc absent) | `templates/user-view.php:50`, `templates/user-view.php:62`, `templates/parts/reviews.php:1-14` |
| `/admin/user_review-list.php` | `admin/user_review-list.php` | `admin/page-header.php` (en-tête, fil d'Ariane), `admin/page-left.php` (menu), liens PEAR Pager, `admin/page-footer.php` | administrateur (id 1), sinon redirection vers `index.php` | liste, vide (« No records. ») ; ni message après suppression, ni erreur, ni chargement | `admin/user_review-list.php:34-92` |
| `/admin/user_review-create.php` | `admin/user_review-create.php` | `admin/page-header.php`, `admin/page-left.php`, `admin/page-footer.php` | administrateur (id 1), sinon redirection vers `index.php` | un seul état (texte informatif) | `admin/user_review-create.php:19-35` |
| `/admin/user_review-edit.php` | `admin/user_review-edit.php` | `admin/page-header.php`, `admin/page-left.php`, formulaire `#form_adreview_edit` (recherche par Id ou édition), `admin/page-footer.php` | administrateur (id 1), sinon redirection vers `index.php` | recherche par identifiant, édition, erreurs (`ul.errors`), succès (`p.success`) ; pas d'état vide propre | `admin/user_review-edit.php:78-154` |

### Écrans et états

| Écran | État | Feature | Comment l'atteindre | Ce qui l'atteste | Règle | Source |
|---|---|---|---|---|---|---|
| `avis-membre` | `non-connecte` | `01_user_review_create` | Ouvrir la page d'avis d'un membre sans être connecté | « Please log in to use this function or click here to register. », pas de formulaire | R1 | `templates/user-review.php:7-11` |
| `avis-membre` | `defaut` | `01_user_review_create` | Se connecter en membre puis ouvrir la page d'avis d'un autre membre actif | Panneau « Rate this User », note 1 à 5, « Your comment », boutons « Send » et « Cancel » | R3 | `templates/forms/user-review-form.php:1-52` |
| `avis-membre` | `vide-soumis` | `01_user_review_create` | Envoyer le formulaire sans choisir de note | Panneau « Please correct the following errors » avec « Please provide a valid rate. » | R3 | `user-review.php:28-31`, `templates/user-review.php:38-47` |
| `avis-membre` | `commentaire-trop-long` | `01_user_review_create` | Choisir une note et saisir un commentaire de 201 caractères | « The comment can't be more than 200 character long. » | R4 | `user-review.php:33-36` |
| `avis-membre` | `succes` | `01_user_review_create` | Choisir une note, saisir un court commentaire et envoyer | « Your succesfuly reviewed the User. », lien « Back to the User's profile », formulaire vide réaffiché | R8 | `templates/user-review.php:29-34`, `templates/user-review.php:60` |
| `avis-membre` | `membre-inexistant` | `01_user_review_create` | Connecté en membre, ouvrir la page d'avis d'un identifiant inconnu | « The requested User is not exist or inactive. » et le formulaire affiché dessous | D7 | `templates/user-review.php:21-25`, `templates/user-review.php:60` |
| `avis-membre` | `soi-meme` | `01_user_review_create` | Connecté, ouvrir sa propre page d'avis | « You can't review yourself. » et lien « Go back », pas de formulaire | R7 | `templates/user-review.php:14-18` |
| `fiche-membre-avis` | `avec-avis` | `02_user_review_display` | Ouvrir la fiche d'un membre qui a reçu des avis | « Reviews: » puis « Rate: N from 5 by » suivi du nom de l'auteur | R9 | `templates/parts/reviews.php:6-12` |
| `fiche-membre-avis` | `sans-avis` | `02_user_review_display` | Ouvrir la fiche d'un membre qui n'a reçu aucun avis | « Reviews: » puis « No reviews yet. » | R9 | `templates/parts/reviews.php:3-4` |
| `admin-avis-liste` | `defaut` | `03_user_review_admin_list` | Se connecter à l'administration et ouvrir la liste des avis | Tableau aux colonnes « Id », « reviewed user », « User id », « Rate », « Operations » ; liens Edit et Delete | R11 | `admin/user_review-list.php:48-80` |
| `admin-avis-liste` | `vide` | `03_user_review_admin_list` | Ouvrir la liste quand aucun avis n'existe (à fournir si la base de test contient des avis) | « No records. » | R11 | `admin/user_review-list.php:60` |
| `admin-avis-liste` | `acces-refuse` | `03_user_review_admin_list` | Ouvrir la liste des avis sans être connecté | Le formulaire de connexion de l'administration (lien « Lost password ») remplace la liste | R10 | `admin/user_review-list.php:15-18` |
| `admin-avis-creation` | `defaut` | `03_user_review_admin_list` | Ouvrir l'entrée de menu « Create » du groupe « User_review » | « Create user review on the frontend. » | R12 | `admin/user_review-create.php:29` |
| `admin-avis-edition` | `defaut` | `04_user_review_admin_edit` | Cliquer « Edit » sur un avis de la liste | Titre « Edit UserReview » et « ( id: N) », boutons radio de note, champ « Message », boutons « Modify » et « Reset » | R13 | `admin/user_review-edit.php:90`, `admin/user_review-edit.php:115-144` |
| `admin-avis-edition` | `inexistant` | `04_user_review_admin_edit` | Ouvrir l'édition d'un identifiant inconnu | « UserReview not exist. » et un champ « Id » avec le bouton « Edit » | R15 | `admin/user_review-edit.php:28-31`, `admin/user_review-edit.php:104-111` |
| `admin-avis-edition` | `sans-id` | `04_user_review_admin_edit` | Ouvrir l'édition depuis l'entrée de menu « Edit », sans identifiant | Titre « Edit UserReview( id: 0) », formulaire pré-rempli avec l'avis le plus récent | D4 | `admin/user_review-edit.php:24-41`, `admin/user_review-edit.php:90` |
| `admin-avis-edition` | `faux-succes-sans-id` | `04_user_review_admin_edit` | Depuis l'état `sans-id`, saisir un commentaire et cliquer « Modify » | « User review modified succesfuly. » alors que rien n'est enregistré | D4 | `admin/user_review-edit.php:68-75`, `admin/user_review-edit.php:100` |
| `admin-avis-edition` | `commentaire-vide` | `04_user_review_admin_edit` | Vider le commentaire d'un avis et cliquer « Modify » | « The comment field is required! » | R14 | `admin/user_review-edit.php:58-61` |
| `admin-avis-edition` | `commentaire-trop-long` | `04_user_review_admin_edit` | Saisir un commentaire de 501 caractères et cliquer « Modify » | « The comment must be no more than 500 character long. » | R14 | `admin/user_review-edit.php:63-66` |
| `admin-avis-edition` | `succes` | `04_user_review_admin_edit` | Choisir une note, saisir un commentaire et cliquer « Modify » | « User review modified succesfuly. » | R13 | `admin/user_review-edit.php:100` |

## Scénarios et règles d'acceptation

### `01_user_review_create` — Évaluation d'un membre

**SC-01_user_review_create-01** — Évaluer un autre membre
- **Acteur** : `ACT-member` (aussi `ACT-admin`)
- **Déclencheur** : lien « Review this user » de la fiche d'un membre, puis bouton « Send »
- **Préconditions** : connecté ; le membre évalué existe, est actif et n'est pas soi-même
- **Étapes** : le membre ouvre la page d'avis ; il choisit une note de 1 à 5, saisit éventuellement un commentaire, puis envoie.
- **Résultat attendu** : « Your succesfuly reviewed the User. » et un lien « Back to the User's profile » ; le formulaire, vidé, reste affiché.
- **Postconditions** : une ligne de plus dans les avis (membre évalué, auteur, note, commentaire sans balises) ; l'avis apparaît aussitôt sur la fiche du membre évalué.
- **Variantes et erreurs** : voir SC-01_user_review_create-02 et -03.
- **Source** : `user-review.php:12-41`, `templates/user-review.php:27-35`, `templates/forms/user-review-form.php:1-52`

- `RA-01_user_review_create-01` — Étant donné un membre connecté et un autre membre actif, quand il choisit la note 4, saisit un commentaire et envoie, alors « Your succesfuly reviewed the User. » s'affiche et un avis est enregistré avec ce membre évalué, cet auteur, la note 4 et ce commentaire — *observé*
- `RA-01_user_review_create-02` — Étant donné un membre connecté, quand il envoie une note sans commentaire, alors l'avis est enregistré avec un commentaire vide — *observé*
- `RA-01_user_review_create-03` — Étant donné un membre connecté, quand son commentaire contient des balises HTML (« `<b>`bien`</b>` »), alors l'avis est enregistré avec le texte sans les balises (« bien ») — *observé*
- `RA-01_user_review_create-04` — Étant donné un avis qui vient d'être enregistré, quand la page s'affiche, alors le formulaire est toujours présent, sans note cochée ni commentaire — *observé*
- `RA-01_user_review_create-05` — Étant donné un membre qui a déjà évalué un autre membre, quand il l'évalue de nouveau, alors un second avis est enregistré et les deux apparaissent sur la fiche (D2) — *observé*

**SC-01_user_review_create-02** — Saisie incorrecte
- **Acteur** : `ACT-member`
- **Déclencheur** : bouton « Send »
- **Préconditions** : connecté, sur la page d'avis d'un autre membre actif
- **Étapes** : le membre envoie sans note, ou avec un commentaire trop long.
- **Résultat attendu** : panneau « Please correct the following errors » avec le ou les messages ; le formulaire est pré-rempli avec la saisie.
- **Postconditions** : aucun avis enregistré.
- **Variantes et erreurs** : les deux erreurs ensemble s'affichent dans le même panneau.
- **Source** : `user-review.php:25-36`, `templates/user-review.php:36-48`, `templates/forms/user-review-form.php:14-25`

- `RA-01_user_review_create-06` — Étant donné un membre connecté, quand il envoie sans note ou avec une note hors de 1 à 5, alors « Please provide a valid rate. » s'affiche et aucun avis n'est enregistré — *observé*
- `RA-01_user_review_create-07` — Étant donné un membre connecté, quand il envoie une note valide et un commentaire de 201 caractères, alors « The comment can't be more than 200 character long. » s'affiche, aucun avis n'est enregistré et le commentaire saisi est réaffiché — *observé*
- `RA-01_user_review_create-08` — Étant donné un membre connecté, quand il envoie sans note avec un commentaire de 201 caractères, alors les deux messages s'affichent ensemble sous « Please correct the following errors » — *observé*

**SC-01_user_review_create-03** — Évaluation refusée
- **Acteur** : `ACT-visitor`, `ACT-member`
- **Déclencheur** : ouverture ou envoi de la page d'avis
- **Préconditions** : visiteur non connecté, ou membre évalué inexistant ou inactif, ou membre sur sa propre fiche
- **Étapes** : l'internaute ouvre la page d'avis, ou envoie le formulaire par une requête directe.
- **Résultat attendu** : un panneau explique le refus ; aucun formulaire pour le visiteur et sur sa propre fiche.
- **Postconditions** : aucun avis enregistré, sauf l'auto-évaluation envoyée directement (D1).
- **Variantes et erreurs** : le formulaire reste affiché pour un membre inexistant (D7).
- **Source** : `user-review.php:14-20`, `templates/user-review.php:7-25`, `templates/user-review.php:60`

- `RA-01_user_review_create-09` — Étant donné un visiteur non connecté, quand il ouvre la page d'avis d'un membre ou l'envoie directement, alors il voit « Please log in to use this function or click here to register. », sans formulaire, et aucun avis n'est enregistré — *observé*
- `RA-01_user_review_create-10` — Étant donné un membre connecté et un identifiant de membre inconnu ou inactif, quand il ouvre la page d'avis, alors « The requested User is not exist or inactive. » s'affiche, suivi du formulaire, dont l'envoi n'enregistre rien (D7) — *à confirmer*
- `RA-01_user_review_create-11` — Étant donné un visiteur non connecté et un identifiant de membre inconnu, quand il ouvre la page d'avis, alors il voit le message de connexion et non l'erreur de membre inexistant — *observé*
- `RA-01_user_review_create-12` — Étant donné un membre connecté, quand il ouvre sa propre page d'avis, alors « You can't review yourself. » et un lien « Go back » s'affichent, sans formulaire — *observé*
- `RA-01_user_review_create-13` — Étant donné un membre connecté, quand il envoie directement une note pour son propre identifiant, alors la page affiche « You can't review yourself. » mais l'avis est enregistré, auteur et membre évalué identiques (D1) — *à confirmer*

### `02_user_review_display` — Avis reçus sur la fiche d'un membre

**SC-02_user_review_display-01** — Consulter les avis reçus par un membre
- **Acteur** : `ACT-visitor` (aussi `ACT-ad-link-holder`, `ACT-member`, `ACT-admin`)
- **Déclencheur** : ouverture de la fiche publique d'un membre (lien du nom d'un auteur, d'une annonce…)
- **Préconditions** : aucune
- **Étapes** : l'internaute ouvre la fiche ; sous les informations du membre, le bloc « Reviews: » liste les avis.
- **Résultat attendu** : chaque avis s'affiche « Rate: N from 5 by `<auteur>` », l'auteur étant un lien vers sa propre fiche, suivi du commentaire s'il n'est pas vide.
- **Postconditions** : aucune.
- **Variantes et erreurs** : aucun avis → « No reviews yet. » ; membre inactif ou inconnu → « The requested user is inactive or not exist. », sans bloc d'avis.
- **Source** : `user-view.php:12-21`, `templates/user-view.php:50`, `templates/user-view.php:62-73`, `templates/parts/reviews.php:1-14`

- `RA-02_user_review_display-01` — Étant donné un membre actif qui a reçu un avis de note 4 avec un commentaire, quand un visiteur ouvre sa fiche, alors le bloc « Reviews: » affiche « Rate: 4 from 5 by » suivi du nom de l'auteur, en lien vers sa fiche, puis le commentaire — *observé*
- `RA-02_user_review_display-02` — Étant donné plusieurs avis reçus, quand la fiche s'affiche, alors ils sont tous listés, du plus récent au plus ancien, sans pagination — *observé*
- `RA-02_user_review_display-03` — Étant donné un membre actif sans avis, quand sa fiche s'affiche, alors le bloc affiche « No reviews yet. » — *observé*
- `RA-02_user_review_display-04` — Étant donné un membre inactif ou un identifiant inconnu, quand la fiche est ouverte, alors « The requested user is inactive or not exist. » s'affiche et aucun avis n'est listé — *observé*
- `RA-02_user_review_display-05` — Étant donné un avis dont l'auteur a été supprimé ou banni, quand la fiche du membre évalué s'affiche, alors l'avis reste listé avec « by » suivi d'un lien sans nom (D6) — *à confirmer*
- `RA-02_user_review_display-06` — Étant donné la fiche d'un membre, quand elle s'affiche, alors le lien « Review this user » est présent pour tout internaute, visiteur et membre lui-même compris — *observé*
- `RA-02_user_review_display-07` — Étant donné des avis reçus, quand la fiche s'affiche, alors aucune note moyenne ni aucun nombre d'avis n'est calculé — *observé*

### `03_user_review_admin_list` — Liste d'administration des avis

**SC-03_user_review_admin_list-01** — Consulter les avis
- **Acteur** : `ACT-admin`
- **Déclencheur** : menu « User_review » → « List » de l'administration
- **Préconditions** : connecté en administrateur (compte n° 1)
- **Étapes** : l'administrateur ouvre la liste ; elle affiche 10 avis par page, les plus récents en tête ; il navigue entre les pages.
- **Résultat attendu** : un tableau Id / reviewed user / User id / Rate / Operations, avec Edit et Delete par ligne ; les identifiants de membres mènent à l'édition des comptes.
- **Postconditions** : aucune.
- **Variantes et erreurs** : aucun avis → « No records. » ; l'entrée « Create » affiche seulement « Create user review on the frontend. ».
- **Source** : `admin/user_review-list.php:25-84`, `admin/user_review-create.php:29`

- `RA-03_user_review_admin_list-01` — Étant donné des avis enregistrés, quand l'administrateur ouvre la liste, alors chaque avis apparaît avec son identifiant, le membre évalué et l'auteur (liens vers `user-edit.php`), sa note et les actions Edit et Delete — *observé*
- `RA-03_user_review_admin_list-02` — Étant donné plus de 10 avis, quand l'administrateur ouvre la liste, alors seuls les 10 plus récents s'affichent et des liens de pagination apparaissent au-dessus et au-dessous du tableau — *observé*
- `RA-03_user_review_admin_list-03` — Étant donné aucun avis, quand l'administrateur ouvre la liste, alors le tableau affiche « No records. » — *observé*
- `RA-03_user_review_admin_list-04` — Étant donné un avis avec commentaire, quand l'administrateur ouvre la liste, alors le commentaire n'y est pas affiché : il faut ouvrir l'édition pour le lire — *observé*
- `RA-03_user_review_admin_list-05` — Étant donné l'administrateur connecté, quand il ouvre l'entrée « Create » du groupe, alors la page affiche seulement « Create user review on the frontend. », sans formulaire — *observé*

**SC-03_user_review_admin_list-02** — Accès refusé à la liste
- **Acteur** : `ACT-visitor`, `ACT-member`
- **Déclencheur** : ouverture directe de `admin/user_review-list.php` ou `admin/user_review-create.php`
- **Préconditions** : non connecté, ou connecté avec un compte autre que le n° 1
- **Étapes** : l'internaute ouvre l'écran.
- **Résultat attendu** : redirection vers la connexion de l'administration, sans voir la liste.
- **Postconditions** : aucune.
- **Variantes et erreurs** : aucune.
- **Source** : `admin/user_review-list.php:15-18`, `admin/user_review-create.php:14-17`

- `RA-03_user_review_admin_list-06` — Étant donné un visiteur non connecté, quand il ouvre la liste des avis, alors il est redirigé vers `admin/index.php` sans voir la liste — *observé*
- `RA-03_user_review_admin_list-07` — Étant donné un membre connecté autre que le compte n° 1, quand il ouvre la liste ou la page « Create » des avis, alors il est redirigé vers `admin/index.php` — *observé*

### `04_user_review_admin_edit` — Modification d'un avis

**SC-04_user_review_admin_edit-01** — Modifier la note et le commentaire
- **Acteur** : `ACT-admin`
- **Déclencheur** : lien « Edit » de la liste, puis bouton « Modify »
- **Préconditions** : connecté en administrateur ; l'avis existe
- **Étapes** : l'administrateur ouvre l'édition ; il change la note et le commentaire, puis valide.
- **Résultat attendu** : « User review modified succesfuly. » et les valeurs enregistrées réaffichées.
- **Postconditions** : la note et le commentaire de l'avis sont remplacés ; membre évalué et auteur inchangés ; la fiche publique montre la nouvelle valeur.
- **Variantes et erreurs** : commentaire vide, trop long, note invalide ; Reset.
- **Source** : `admin/user_review-edit.php:24-75`, `admin/user_review-edit.php:88-146`

- `RA-04_user_review_admin_edit-01` — Étant donné un avis existant, quand l'administrateur choisit la note 2, saisit un nouveau commentaire et clique « Modify », alors « User review modified succesfuly. » s'affiche et l'avis porte la note 2 et ce commentaire — *observé*
- `RA-04_user_review_admin_edit-02` — Étant donné un avis ouvert en édition, quand l'écran s'affiche, alors le membre évalué et l'auteur sont des liens non modifiables et seuls la note et le commentaire sont des champs — *observé*
- `RA-04_user_review_admin_edit-03` — Étant donné un avis ouvert en édition, quand l'administrateur vide le commentaire et clique « Modify », alors « The comment field is required! » s'affiche et rien n'est enregistré — *observé*
- `RA-04_user_review_admin_edit-04` — Étant donné un avis ouvert en édition, quand l'administrateur saisit un commentaire de 501 caractères, alors « The comment must be no more than 500 character long. » s'affiche et rien n'est enregistré — *observé*
- `RA-04_user_review_admin_edit-05` — Étant donné un avis ouvert en édition, quand une note hors de 1 à 5 est soumise, alors « Please provide a valid rate. » s'affiche et rien n'est enregistré — *observé*
- `RA-04_user_review_admin_edit-06` — Étant donné un avis déposé sans commentaire sur le site, quand l'administrateur ne change que sa note, alors la modification est refusée par « The comment field is required! » (D3) — *à confirmer*
- `RA-04_user_review_admin_edit-07` — Étant donné une saisie en cours, quand l'administrateur clique « Reset » et confirme, alors les valeurs enregistrées sont réaffichées et rien n'est enregistré — *observé*

**SC-04_user_review_admin_edit-02** — Identifiant inconnu, absent ou accès refusé
- **Acteur** : `ACT-admin` (refus : `ACT-visitor`, `ACT-member`)
- **Déclencheur** : ouverture de l'édition par un lien forgé ou par l'entrée de menu « Edit »
- **Préconditions** : connecté en administrateur, ou non
- **Étapes** : l'internaute ouvre `admin/user_review-edit.php` avec un identifiant inconnu, sans identifiant, ou sans être administrateur.
- **Résultat attendu** : erreur et champ de recherche pour un identifiant inconnu ; avis le plus récent pour l'absence d'identifiant ; redirection pour un non-administrateur.
- **Postconditions** : aucune.
- **Variantes et erreurs** : la saisie d'un identifiant existant dans le champ « Id » ouvre son édition.
- **Source** : `admin/user_review-edit.php:17-31`, `admin/user_review-edit.php:104-111`

- `RA-04_user_review_admin_edit-08` — Étant donné l'administrateur, quand il ouvre l'édition d'un identifiant inconnu, alors « UserReview not exist. » s'affiche avec un champ « Id » et un bouton « Edit » ; saisir l'identifiant d'un avis existant ouvre son édition — *observé*
- `RA-04_user_review_admin_edit-09` — Étant donné des avis enregistrés, quand l'administrateur ouvre l'édition sans identifiant puis clique « Modify », alors l'avis le plus récent est présenté sous « ( id: 0) » et « User review modified succesfuly. » s'affiche sans que rien ne soit enregistré (D4) — *à confirmer*
- `RA-04_user_review_admin_edit-10` — Étant donné un visiteur ou un membre autre que le compte n° 1, quand il ouvre l'édition d'un avis, alors il est redirigé vers `admin/index.php` — *observé*

### `05_user_review_admin_delete` — Suppression d'un avis

**SC-05_user_review_admin_delete-01** — Supprimer un avis
- **Acteur** : `ACT-admin`
- **Déclencheur** : lien « Delete » d'une ligne de la liste
- **Préconditions** : connecté en administrateur
- **Étapes** : l'administrateur clique « Delete », confirme « Are you sure to delete? ».
- **Résultat attendu** : la liste se réaffiche sans l'avis, sans message.
- **Postconditions** : l'avis est supprimé et n'apparaît plus sur la fiche du membre évalué.
- **Variantes et erreurs** : confirmation annulée → rien ; identifiant inconnu → rien, sans message ; non-administrateur → redirigé.
- **Source** : `admin/user_review-list.php:15-23`, `admin/user_review-list.php:72`, `admin/include/db-table.php:226-246`

- `RA-05_user_review_admin_delete-01` — Étant donné un avis existant, quand l'administrateur clique « Delete » et confirme, alors la liste se réaffiche sans cet avis et sans message de succès — *observé*
- `RA-05_user_review_admin_delete-02` — Étant donné la confirmation « Are you sure to delete? », quand l'administrateur l'annule, alors rien n'est supprimé — *observé*
- `RA-05_user_review_admin_delete-03` — Étant donné un identifiant inexistant, quand l'URL de suppression est appelée, alors rien n'est supprimé et la liste s'affiche sans message — *observé*
- `RA-05_user_review_admin_delete-04` — Étant donné un administrateur connecté, quand il suit un lien de suppression forgé depuis une autre page, alors l'avis est supprimé sans autre confirmation (D5) — *à confirmer*
- `RA-05_user_review_admin_delete-05` — Étant donné un visiteur ou un membre autre que le compte n° 1, quand il appelle l'URL de suppression, alors il est redirigé et rien n'est supprimé — *observé*
- `RA-05_user_review_admin_delete-06` — Étant donné un avis supprimé, quand la fiche du membre évalué s'affiche, alors cet avis n'y figure plus — *observé*

### Synthèse

| Feature | Scénarios | Règles | Dont à confirmer |
|---|---|---|---|
| `01_user_review_create` | 3 | 13 | 2 |
| `02_user_review_display` | 1 | 7 | 1 |
| `03_user_review_admin_list` | 2 | 7 | 0 |
| `04_user_review_admin_edit` | 2 | 10 | 2 |
| `05_user_review_admin_delete` | 1 | 6 | 1 |
| **Total** | 9 | 43 | 6 |

## Effets de bord et entrées-sorties

### Lectures en base

| Table | Opération | Déclencheur | Source |
|---|---|---|---|
| `user` | `SELECT id FROM user WHERE 1=1 AND active='1' AND id='<id>' LIMIT 1` puis lecture de la ligne | Ouverture et envoi de la page d'avis ; ouverture de la fiche publique | `user-review.php:14`, `user-review.php:18`, `user-view.php:14`, `admin/include/db-table.php:198-218` |
| `user_review` + `user` | `SELECT r.id, reviewed_user, user_id, rate, comment, u.username FROM user_review r LEFT JOIN user u ON u.id=r.user_id WHERE 1=1 AND r.reviewed_user='<id>' ORDER BY id DESC` | Affichage de la fiche publique d'un membre | `user-view.php:20`, `admin/include/db-user-review.php:60-65` |
| `user_review` | `SELECT COUNT(id) FROM user_review WHERE 1=1` | Affichage de la liste d'administration | `admin/user_review-list.php:25`, `admin/include/db-table.php:154-156` |
| `user_review` + `user` | même `SELECT … LEFT JOIN` sans filtre, `ORDER BY id DESC LIMIT <offset>, 10` | Affichage d'une page de la liste | `admin/user_review-list.php:32` |
| `user_review` + `user` | même `SELECT … WHERE r.id='<id>' … LIMIT 1` (sans filtre `id` si ≤ 0) | Ouverture et relecture de l'édition | `admin/user_review-edit.php:24`, `admin/user_review-edit.php:74`, `admin/include/db-table.php:92-101` |
| `user_review` | `SELECT last_insert_id()` | Après l'insertion d'un avis | `admin/include/db-table.php:77-80` |
| base entière | `SHOW TABLES` (entrée de menu « User_review ») | Chaque page d'administration | `admin/include/db-user.php:70-78` |

### Écritures en base

| Table | Opération | Conditions | Source |
|---|---|---|---|
| `user_review` | `INSERT INTO user_review (id, reviewed_user, user_id, rate, comment) VALUES ('', '<évalué>', '<auteur>', '<note>', '<commentaire>')` | Envoi valide par un internaute connecté sur un membre actif, y compris lui-même (D1), sans limite de nombre (D2) | `user-review.php:38-41`, `admin/include/db-table.php:54-75` |
| `user_review` | `UPDATE user_review SET rate='<note>', comment='<commentaire>' WHERE id=<id>` | Modification valide par l'administrateur ; `WHERE id=0` sans effet si l'édition est ouverte sans identifiant (D4) | `admin/user_review-edit.php:68-72`, `admin/include/db-table.php:170-189` |
| `user_review` | `DELETE FROM user_review WHERE 1=1 AND id='<d>' LIMIT 1` | `?d=` présent, administrateur ; sans filtre `id` si `d` ≤ 0 | `admin/user_review-list.php:20-23`, `admin/include/db-table.php:242-245` |

### Événements émis

Aucun : le module n'envoie aucun e-mail (le membre évalué n'est pas prévenu) et n'écrit aucun journal ni fichier (`user-review.php`, `admin/user_review-list.php`, `admin/user_review-edit.php` n'appellent ni `mail()` ni aucune écriture de fichier).

### Appels externes

Aucun : seules des requêtes MySQL sur la connexion commune (`admin/include/db.php:125-134`).

### Effets induits sur d'autres modules

| Module | Effet | Source |
|---|---|---|
| `10_users` | La fiche publique d'un membre affiche le lien « Review this user » et la liste des avis reçus ; les liens de la liste et de l'édition d'administration mènent à l'édition des comptes (`user-edit.php`). | `templates/user-view.php:50`, `templates/user-view.php:62`, `admin/user_review-list.php:66-67`, `admin/user_review-edit.php:118-126` |
| `10_users` | Le bannissement et la suppression d'un compte ne touchent pas aux avis : ceux donnés et reçus restent en base, orphelins (D6). | `user-ban.php:25-29`, `admin/user-list.php:23`, `db-install.sql:266-275` |
| `07_ad_reviews` | Le bloc d'affichage `templates/parts/reviews.php` est commun aux avis sur les membres et aux avis sur les annonces : toute modification de l'un change l'autre. | `templates/parts/reviews.php:1-14`, `templates/ad.php:119` |
| `07_layout` (transverse) | La table `user_review` fait apparaître le groupe « User_review » (List, Edit, Create) dans le menu d'administration. | `admin/include/db-user.php:75-78`, `admin/include/common.php:55-63` |

## Historique des révisions

| Révision | Date | Ajouts | Corrections |
|---|---|---|---|
| 1 | 2026-11-24 | Première analyse : 5 features (`01_user_review_create` à `05_user_review_admin_delete`), 6 flux, 17 règles, 9 défauts (D1-D9), 8 endpoints, 5 routes, 20 états d'écran, 9 scénarios, 43 règles d'acceptation. | Correction après relecture : Cas limites « Page de liste au-delà de la dernière » corrigé (ancienne valeur : « tableau vide sans « No records. », ce message ne dépendant que du total ») ; R16 complétée du texte de la confirmation « Do you really want to reset the form? » ; Cas limites ajoutés « Champs absents de la requête » et « Membre connecté mais inactif sur sa propre page d'avis » ; questions ajoutées à RA-01_user_review_create-05 (D2) et RA-04_user_review_admin_edit-06 (D3), déjà *à confirmer*. ; correction ciblée de la session : attendu du test T57 corrigé (ancien `user_review-edit.php?id=`, le lien portant aussi le `pageID` courant). Relecture indépendante : 113 relus, 4 corrigés, 2 à confirmer ; tests : 85 prouvés, 0 contredits, 1 non testé ; inventaire : 3 oublis ajoutés, 0 écartés ; Relecture métier du 2026-11-24 : RA-01_user_review_create-05 : voulus (passent *observé*) ; D2 (plusieurs avis sur un même membre) jugé voulu par le métier : RA-01_user_review_create-05 passe *observé*, D2 est à requalifier à la migration ; D3 : règle cible retenue « commentaire obligatoire, 500 caractères au plus, sur le site comme en administration » ; les 5 règles restées *à confirmer* sont confirmées comme défauts |
