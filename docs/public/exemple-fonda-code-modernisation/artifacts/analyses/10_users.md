# Analyse du module 10_users — Comptes utilisateurs

## Table des matières

- [Périmètre et fichiers](#périmètre-et-fichiers)
- [Fonctionnalités](#fonctionnalités)
- [Flux d'exécution interne](#flux-dexécution-interne)
  - [Inscription d'un visiteur](#inscription-dun-visiteur)
  - [Activation d'un compte par lien](#activation-dun-compte-par-lien)
  - [Connexion et déconnexion sur le site](#connexion-et-déconnexion-sur-le-site)
  - [Connexion et déconnexion de l'administration](#connexion-et-déconnexion-de-ladministration)
  - [Rappel du mot de passe d'un membre](#rappel-du-mot-de-passe-dun-membre)
  - [Rappel du mot de passe de l'administrateur](#rappel-du-mot-de-passe-de-ladministrateur)
  - [Modification du profil par le membre](#modification-du-profil-par-le-membre)
  - [Changement de mot de passe par le membre](#changement-de-mot-de-passe-par-le-membre)
  - [Fiche publique d'un membre](#fiche-publique-dun-membre)
  - [Liste et suppression des comptes en administration](#liste-et-suppression-des-comptes-en-administration)
  - [Création d'un compte par l'administrateur](#création-dun-compte-par-ladministrateur)
  - [Modification d'un compte par l'administrateur](#modification-dun-compte-par-ladministrateur)
  - [Profil et mot de passe de l'administrateur](#profil-et-mot-de-passe-de-ladministrateur)
  - [Bannissement d'un membre](#bannissement-dun-membre)
  - [Liste des bannis et levée du bannissement](#liste-des-bannis-et-levée-du-bannissement)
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
| `admin/include/db-user.php` | Classe `User` (table `user`) : connexion `login()`, lecture de la session (`is_logged_in`, `get_id`, `get_name`, `get_email`, `get_prop`), `set_props()`, `get_password()`, erreurs de connexion en session, menu d'administration. |
| `admin/include/db-user-banned.php` | Classe `UserBanned` (table `user_ban`, mêmes colonnes que `user`). |
| `admin/include/db-table.php` | CRUD générique hérité par `User` et `UserBanned` (`create`, `get_one`, `get_all`, `count`, `update`, `exists`, `delete`). |
| `user-registration.php` | Contrôleur de l'inscription (`POST register`) et de l'activation du compte (`GET id` + `code`). |
| `templates/user-registration.php` | Vue de l'inscription et de l'activation : panneaux d'information ou d'erreurs, puis formulaire. |
| `templates/forms/user-registration-form.php` | Formulaire « Registration » : e-mail, identifiant, mot de passe, acceptation des conditions. |
| `user-login.php` | Connexion et déconnexion du site public, puis retour vers la page précédente (`Referer`). |
| `templates/layout/page-right.php` | Colonne de droite : formulaire de connexion et ses erreurs, ou bloc « Welcome » du membre connecté, lien « Registration ». |
| `user-lost-password.php` | Contrôleur du rappel de mot de passe d'un membre (envoi par e-mail). |
| `templates/user-lost-password.php`, `templates/forms/user-lost-password-form.php` | Vue et formulaire « Lost password ». |
| `user-profile.php` | Contrôleur du profil du membre connecté. |
| `templates/user-profile.php`, `templates/forms/user-profile-form.php` | Vue et formulaire « User profile » (e-mail et identifiant en lecture seule). |
| `user-new-password.php` | Contrôleur du changement de mot de passe du membre connecté. |
| `templates/user-new-password.php`, `templates/forms/user-new-password-form.php` | Vue et formulaire « New password ». |
| `user-view.php`, `templates/user-view.php` | Fiche publique d'un membre actif (le bloc des avis appartient à `05_user_reviews`). |
| `user-ban.php`, `templates/user-ban.php` | Bannissement d'un membre par l'administrateur, depuis la page d'une annonce. |
| `admin/index.php` | Connexion, tableau de bord vide et déconnexion de l'administration. |
| `admin/user-lost-password.php` | Rappel du mot de passe de l'administrateur. |
| `admin/user-list.php` | Liste paginée des comptes et suppression par lien GET. |
| `admin/user-create.php` | Création d'un compte par l'administrateur. |
| `admin/user-edit.php` | Recherche par identifiant et modification d'un compte par l'administrateur. |
| `admin/setting-profile.php` | Profil de l'administrateur (compte n° 1). |
| `admin/setting-new-password.php` | Changement du mot de passe de l'administrateur. |
| `admin/user_ban-list.php` | Liste paginée des bannis et levée du bannissement par lien GET. |
| `admin/user_ban-create.php`, `admin/user_ban-edit.php` | Écrans sans formulaire : renvoient au bannissement depuis le site. |
| `templates/ad.php` | Page d'annonce (module `11_ads`) : porte le lien « Ban user » réservé à l'administrateur. |
| `templates/parts/select-region.php`, `templates/parts/select-category.php` | Sélecteurs partagés (modules `03_regions`, `02_categories`) utilisés par le profil. |
| `admin/page-header.php`, `admin/page-left.php` | En-tête « Welcome: » et menu d'administration, affichés au seul compte n° 1. |
| `db-install.sql` | Schéma des tables `user` et `user_ban` (sans index unique), compte administrateur n° 1, modèles d'e-mails `user-registration-email` et `user-lost-pasword-email`. |
| `db-sample.sql` | Compte d'exemple n° 2 (`user`, actif). |

## Fonctionnalités

Ordonnées du plus indépendant au plus dépendant : l'inscription crée les comptes ; l'activation, la connexion et le rappel s'appuient sur un compte existant ; profil, mot de passe et fiche publique supposent un compte (et une session) ; les écrans d'administration supposent la connexion du compte n° 1 ; le bannissement s'appuie sur les comptes et alimente la liste des bannis.

| ID | Nom | Description |
|---|---|---|
| `01_user_registration` | Inscription | Permet à un visiteur de créer un compte inactif avec e-mail, identifiant et mot de passe, et lui envoie l'e-mail d'activation. |
| `02_account_activation` | Activation du compte | Passe un compte à l'état actif quand le lien reçu par e-mail (identifiant + code) est ouvert. |
| `03_user_login` | Connexion au site | Ouvre ou ferme la session d'un membre depuis la colonne de droite du site public. |
| `04_admin_login` | Connexion à l'administration | Ouvre ou ferme la session depuis l'écran d'accueil de l'administration. |
| `05_lost_password` | Rappel du mot de passe | Envoie à un membre, sur son adresse e-mail, son identifiant et son mot de passe. |
| `06_admin_lost_password` | Rappel du mot de passe administrateur | Envoie un e-mail de rappel si l'adresse saisie est celle du compte n° 1. |
| `07_user_profile` | Profil du membre | Permet au membre connecté de modifier son nom, téléphone, ville, site web, région et catégorie préférées. |
| `08_user_new_password` | Changement de mot de passe | Permet au membre connecté de remplacer son mot de passe en donnant l'actuel. |
| `09_user_public_view` | Fiche publique d'un membre | Affiche à tous les coordonnées d'un membre actif et les liens vers ses annonces et son évaluation. |
| `10_admin_user_list` | Liste et suppression des comptes | Liste les comptes (hors administrateur) et permet de supprimer un compte. |
| `11_admin_user_create` | Création d'un compte par l'administrateur | Formulaire de création complète d'un compte, avec activation et e-mail facultatifs. |
| `12_admin_user_edit` | Modification d'un compte par l'administrateur | Modifie les coordonnées et l'état actif d'un compte et renvoie l'e-mail d'inscription sur demande. |
| `13_admin_settings` | Profil et mot de passe de l'administrateur | Permet au compte n° 1 de modifier son profil (identifiant et e-mail compris) et son mot de passe. |
| `14_user_ban` | Bannissement d'un membre | Copie le compte dans la liste des bannis, supprime ses annonces puis le compte. |
| `15_admin_ban_list` | Liste des bannis | Liste les comptes bannis et permet de lever un bannissement en supprimant la ligne. |

## Flux d'exécution interne

### Inscription d'un visiteur

1. `user-registration.php` charge l'initialisation commune (`user-registration.php:10`). Un internaute connecté reçoit un en-tête de redirection vers `index.php`, **sans arrêt du script** : la suite est exécutée (`user-registration.php:12`, D11).
2. Sur `POST register`, `email`, `username` et `password` sont lus avec `trim(strip_tags())` ; `terms` vaut 1 si la case est envoyée (`user-registration.php:14-19`).
3. Validation, erreurs cumulées dans `$errors` : e-mail obligatoire puis format, identifiant obligatoire, mot de passe obligatoire puis 3 à 10 caractères, conditions acceptées (`user-registration.php:24-52`).
4. Si tout est valide : unicité de l'e-mail (`User::get_all(array('email'=>…),'',1)`), puis seulement si elle passe, unicité de l'identifiant (`user-registration.php:54-80`).
5. Si tout est valide : l'adresse IP est lue dans `REMOTE_ADDR` et `UserBanned::exists(0, array(), "(email='…' OR ipaddr='…')")` cherche un bannissement par e-mail **ou** IP (`user-registration.php:84-86`). Banni → rien n'est créé ni envoyé, mais `$success` reste vrai (D6). En pratique seul l'e-mail correspond : `ipaddr` est une colonne `varchar(20) CHARACTER SET armscii8` où les points de l'adresse sont enregistrés `0xA9`, et `ipaddr='<ip>'` ne trouve jamais la ligne (`db-install.sql:215`, `db-install.sql:251`, D32).
6. Sinon `User::create()` insère le compte : e-mail, identifiant, mot de passe en clair, nom = identifiant avec majuscule initiale (`ucfirst`), `active = 0`, `createdon`, `ipaddr`, `code = md5(uniqid(rand(), true))` (`user-registration.php:88-103`, `admin/include/db-table.php:54-83`).
7. Le modèle `user-registration-email` est lu (`StaticContent::get_content`, module `01_static_content`) et interpolé par `eval()` avec `$userid`, `$email`, `$username`, `$password`, `$code`, `$site_url` (`user-registration.php:105-111`, `db-install.sql:190`), **affiché dans la page par `debug()`** (`user-registration.php:112`, D7), puis envoyé par `mail()` avec l'objet « Registration » (`user-registration.php:113`).
8. La vue affiche « Your registration has been successful! We have sent an email with the details of how you can activate your account. » ou le panneau « Please correct the following errors » (`templates/user-registration.php:4-19`), puis le formulaire, pré-rempli après une erreur, mot de passe compris (`templates/forms/user-registration-form.php:12`, `:21`, `:30`).

#### Appels sortants

- `01_static_content` : `StaticContent::get_content('user-registration-email')` (`user-registration.php:110`).
- `06_mailing` (transverse) : `eval()` puis `mail()` (`user-registration.php:111-113`).
- `07_layout` (transverse) : en-tête, colonne de droite, pied de page (`templates/user-registration.php:1`, `:51-53`).

### Activation d'un compte par lien

1. Sans `POST register`, si `id` et `code` sont présents en GET : `id` converti en entier, `code` brut (`user-registration.php:116-121`).
2. `User::exists($p_id, array('code' => $p_code))` : si `id` ≤ 0, le filtre `id` n'est pas posé et la recherche porte sur le seul code (`user-registration.php:126`, `admin/include/db-table.php:202-204`).
3. Trouvé → `User::update($p_id, array('active' => 1))` (`user-registration.php:131-134`) ; sinon « Incorrect activation data! » (`user-registration.php:126-129`). Aucun contrôle d'état : le lien reste valable (D24).
4. La vue affiche « Your account has been succesfuly activated! Now you can log in to the system! » ou le panneau d'erreurs, puis le formulaire d'inscription (`templates/user-registration.php:20-37`, `:45`).

### Connexion et déconnexion sur le site

1. Le formulaire `#form_user_login` de la colonne de droite (« Username(or email) », « Password », « Login », lien « Lost password ») poste vers `user-login.php` (`templates/layout/page-right.php:5-27`).
2. `user-login.php` efface les erreurs précédentes, vérifie que les deux champs sont remplis et appelle `User::login()` (`user-login.php:12-33`).
3. `User::login()` cherche **par `username` et `password` en clair** une ligne de `user`, sans condition sur `active` (`admin/include/db-user.php:97-103`, D9, D10) ; trouvée, il copie en session `userid`, `name`, `username`, `email`, `telephone`, `city`, `region`, `category`, `webpage` (`admin/include/db-user.php:105-117`). Aucune régénération d'identifiant de session (D27).
4. Les erreurs sont stockées en session (`login_error`) et affichées par la colonne de droite de la page suivante (`admin/include/db-user.php:214-229`, `templates/layout/page-right.php:29-45`) ; elles ne sont effacées qu'à la tentative suivante (`user-login.php:18`, D25).
5. `?logout` détruit la session (`user-login.php:36`).
6. Dans tous les cas, redirection vers `$_SERVER['HTTP_REFERER']` (`user-login.php:38`).
7. Connecté, la colonne affiche « Welcome », l'identifiant et les liens « My Ads », « Favourites », « Profile », « New password », « Logout » ; le lien « Registration » disparaît (`templates/layout/page-right.php:49-73`).

### Connexion et déconnexion de l'administration

1. `admin/index.php` traite `POST login` : champs obligatoires, puis `User::login()` ; succès → redirection vers `index.php` et arrêt ; échec → « Incorrect username or password. » (`admin/index.php:14-41`).
2. `?logout` détruit la session et redirige vers `index.php` (`admin/index.php:43-47`).
3. Le formulaire `#form_login` est affiché si `! (User::is_logged_in() || User::get_id() == 1)`, c'est-à-dire à tout internaute non connecté ; un membre connecté voit la page sans formulaire, sans menu ni en-tête « Welcome: », réservés au n° 1 (`admin/index.php:55-98`, `admin/page-left.php:7`, `admin/page-header.php:31-35`, D29).

### Rappel du mot de passe d'un membre

1. Un internaute connecté est redirigé vers `index.php` sans arrêt du script (`user-lost-password.php:12`, D11).
2. Sur `POST send` : e-mail obligatoire puis format (`user-lost-password.php:14-29`).
3. `User::get_all(array('email'=>…),'',1)` : absent → « Your email has not been registered in our system. » (`user-lost-password.php:31-41`, D30) ; présent → le modèle `user-lost-pasword-email` est interpolé avec l'identifiant et le **mot de passe en clair** et envoyé avec l'objet « Password reminder » (`user-lost-password.php:42-53`, `db-install.sql:191`, D8).
4. La vue affiche « Your password has been sent to your email address. » ou les erreurs (`templates/user-lost-password.php:4-21`).

### Rappel du mot de passe de l'administrateur

1. Un internaute connecté (quel qu'il soit) est redirigé vers `index.php` et le script s'arrête (`admin/user-lost-password.php:15-18`).
2. Sur `POST user_lost_password` : e-mail obligatoire puis format (`admin/user-lost-password.php:20-35`).
3. L'e-mail doit être celui du compte n° 1 (`User::get_one(1)`), sinon « Incorrect email. » (`admin/user-lost-password.php:37-45`).
4. Le modèle `user-lost-pasword-email` est interpolé alors que `$username` et `$password` ne sont pas définis : l'e-mail part avec un identifiant et un mot de passe vides (`admin/user-lost-password.php:47-53`, D22).

### Modification du profil par le membre

1. Visiteur non connecté → en-tête de redirection vers `index.php` **sans arrêt** : la page et son traitement s'exécutent ; la réponse 302 porte la page, qu'un navigateur n'affiche pas puisqu'il suit la redirection (`user-profile.php:12`, D11).
2. `POST reset` vide `$_POST` : rien n'est traité, le formulaire reprend les valeurs de session (`user-profile.php:14`).
3. Sur `POST modify` : `name`, `telephone`, `city`, `webpage` en `trim(strip_tags())`, `region` et `category` convertis en entiers (`user-profile.php:16-23`).
4. Validation : nom obligatoire ; contrôles de format de région et de catégorie toujours vrais après la conversion (D17) ; une adresse web qui ne commence pas par `http://` en reçoit le préfixe, puis est validée (`user-profile.php:28-48`, D15).
5. Valide → `User::set_props()` met à jour la ligne `user` du membre connecté **et** la session (`user-profile.php:50-62`, `admin/include/db-user.php:150-155`).
6. La vue affiche « Your profile data has been succesfuly updated! » ou les erreurs, puis le formulaire : e-mail et identifiant désactivés, autres champs pré-remplis par la saisie ou par la session, sélecteurs de région et de catégorie (`templates/user-profile.php:4-27`, `templates/forms/user-profile-form.php:9-62`).

### Changement de mot de passe par le membre

1. Visiteur non connecté → redirection sans arrêt (`user-new-password.php:12`, D11).
2. Sur `POST change` : mot de passe actuel obligatoire, puis égal à `User::get_password()`, relu en base (`user-new-password.php:14-30`, `admin/include/db-user.php:135-140`). Pour un visiteur, `get_password()` lit `get_one(0)` : la ligne la plus récente de `user` (D11).
3. Nouveau mot de passe obligatoire, 3 à 10 caractères ; aucune confirmation demandée (`user-new-password.php:32-40`).
4. Valide → `User::update(User::get_id(), array('password'=>…))`, en clair (`user-new-password.php:42`) ; pour un visiteur `WHERE id=0`, sans effet.
5. La vue affiche « Your password has been succesfuly changed! » ou les erreurs ; les deux champs sont réaffichés avec la saisie (`templates/user-new-password.php:4-20`, `templates/forms/user-new-password-form.php:12`, `:21`).

### Fiche publique d'un membre

1. `id` lu en GET, entier, 0 par défaut (`user-view.php:12`).
2. `User::exists($id, array("active  " => 1))` (clé avec espaces, sans effet en SQL) ; si `id` ≤ 0 le filtre `id` n'est pas posé et la condition est vraie dès qu'un compte actif existe (`user-view.php:14`, `admin/include/db-table.php:202-204`, D12).
3. Existe → `User::get_one($id)` (pour `id` = 0 : le compte le plus récent, actif ou non) et `UserReview::get_all(array('reviewed_user'=>$id))` (module `05_user_reviews`) (`user-view.php:16-21`).
4. La vue affiche « Profile page of » et l'identifiant, un tableau des seuls champs non vides parmi Name, Phone, City, Webpage, Member since, les liens « Review this user » et « User's ads » (recherche par **e-mail** en clair dans l'URL, D13), puis le bloc des avis (`templates/user-view.php:9-62`) ; sinon « The requested user is inactive or not exist. » (`templates/user-view.php:65-73`).

### Liste et suppression des comptes en administration

1. Garde : non connecté ou identifiant ≠ 1 → redirection vers `index.php` et arrêt (`admin/user-list.php:15-18`).
2. `?d=` : converti en entier ; s'il vaut plus de 1, `User::delete($d)` supprime la ligne, et rien d'autre (`admin/user-list.php:20-25`, D21).
3. `User::count()` compte **tous** les comptes, n° 1 compris ; le Pager (10 par page, mode glissant) calcule la page ; `User::get_all(array(), 'id>1', '<offset>, 10')` lit la page sans le n° 1 (`admin/user-list.php:27-34`, D20).
4. Le tableau affiche Id, Name, Username, Email, Created, Active et les liens « Edit » (`user-edit.php?id=`) et « Delete » (confirmation JavaScript « Are you sure to delete? ») ; « No records. » si le total est nul (`admin/user-list.php:50-85`).

### Création d'un compte par l'administrateur

1. Garde administrateur (`admin/user-create.php:15-18`).
2. Sur `POST user_create` : lecture de tous les champs, `active` et `send_activation_email` par présence (`admin/user-create.php:20-33`).
3. Validation : nom, identifiant, e-mail (et format), mot de passe (et 3 à 10 caractères), région, catégorie, site web (`admin/user-create.php:38-83`).
4. Unicité : `User::exists(array('username'=>…))` et `User::exists(array('email'=>…))` passent le tableau comme **identifiant** ; `(int)` d'un tableau non vide vaut 1, la requête cherche le compte n° 1, toujours présent : les deux messages « This username has already registered in our system. » et « This email has already registered in our system. » s'affichent pour toute saisie valide (`admin/user-create.php:85-96`, `admin/include/db-table.php:198-204`, D1).
5. Branche jamais atteinte : création avec code, IP et date, puis e-mail d'inscription si demandé, suivi d'un `print $message` de débogage (`admin/user-create.php:98-136`).
6. La vue affiche les erreurs ou « User created succesfuly. ( id: N ) » et le formulaire pré-rempli (`admin/user-create.php:151-256`).

### Modification d'un compte par l'administrateur

1. `id` lu dans `$_REQUEST` ; non administrateur **ou `id` < 2** → redirection vers `index.php` et arrêt : le compte n° 1 et l'entrée de menu « Edit » sans identifiant ne mènent qu'au tableau de bord (`admin/user-edit.php:15-20`, D19).
2. `User::exists($g_id)` ; absent → `$errors = array_push($errors, …)` affecte `null` à `$errors` : aucune erreur n'est affichée et seul le champ « Id » avec le bouton « Edit » (`user_get`) apparaît (`admin/user-edit.php:22-27`, `admin/user-edit.php:142-150`, D18).
3. Présent → valeurs de la ligne en base, titre « Edit User ( id: N ) » (`admin/user-edit.php:28-44`, `admin/user-edit.php:128`).
4. `POST reset` vide `$_POST` (`admin/user-edit.php:46`). Sur `POST user_edit` : nom, téléphone, ville, région, catégorie, site web et état actif (case) ; identifiant et e-mail ne sont pas modifiables (`admin/user-edit.php:48-58`, `admin/user-edit.php:161`, `:166`).
5. Validation : nom obligatoire, site web (préfixe `http://`) (`admin/user-edit.php:63-83`).
6. Valide → `User::update()` puis relecture ; si « Send activation email » est cochée, l'e-mail `user-registration-email` est renvoyé avec l'identifiant, le code et le **mot de passe** du compte (`admin/user-edit.php:85-113`, D8).
7. La vue affiche « User modified succesfuly. » ou les erreurs, puis le formulaire ; les valeurs sont réinjectées sans échappement dans des attributs entre apostrophes (`admin/user-edit.php:132-246`, D28).

### Profil et mot de passe de l'administrateur

1. `admin/setting-profile.php` : garde administrateur et existence du n° 1 (`admin/setting-profile.php:14-17`) ; valeurs du n° 1 pré-remplies (`:19-35`) ; `reset` vide `$_POST` (`:37`).
2. Sur `POST setting_profile` : nom, identifiant, e-mail obligatoires, format d'e-mail, site web ; unicité de l'identifiant puis de l'e-mail parmi les comptes `id > 1` (`admin/setting-profile.php:39-112`) ; valide → `User::update(1, …)` sans mise à jour de la session (`:114-130`, D23).
3. La vue affiche « Setting Profile », « Admin profile modified succesfuly. » ou les erreurs ; la région n'est jamais présélectionnée, la variable testée `$p_regio` n'existant pas (`admin/setting-profile.php:145`, `:155`, `:190`, `:196`, D23).
4. `admin/setting-new-password.php` : garde administrateur ; actuel obligatoire et égal au mot de passe du n° 1, nouveau obligatoire et de 3 à 10 caractères ; valide → `User::update(1, array('password'=>…))` ; « Your password changed succesfuly. » (`admin/setting-new-password.php:14-74`).

### Bannissement d'un membre

1. Lien « Ban user » de la page d'annonce, affiché au seul n° 1 avec la confirmation « Are you sure you want to ban this user? », vers `user-ban.php?id=<user_id de l'annonce>` (`templates/ad.php:100`, `templates/ad.php:106-107`).
2. `user-ban.php` : non administrateur → redirection et arrêt (`user-ban.php:12-15`).
3. `id` entier ; `User::exists(0, array('id'=>$id))` (`user-ban.php:17-19`).
4. Existe → `UserBanned::create($user, $id)` copie la ligne, identifiant compris, dans `user_ban` ; `Ad::delete(0, array('user_id'=>$id))` supprime **une** annonce du membre (`LIMIT 1` par défaut) ; `User::delete($id)` supprime le compte (`user-ban.php:21-30`, `admin/include/db-table.php:226-237`, D2). Aucune garde n'empêche `id = 1` (D3) ; aucune invalidation de la session du membre (D5).
5. La vue affiche « The user has been banned succesfuly. » ou « User not exists. » (`templates/user-ban.php:4-14`).

#### Appels sortants

- `11_ads` : `Ad::delete()` (`user-ban.php:27`) ; le lien vient de `templates/ad.php:107`.

### Liste des bannis et levée du bannissement

1. Garde administrateur (`admin/user_ban-list.php:15-18`).
2. `?d=` > 1 → `UserBanned::delete($d)` : la ligne disparaît, le bannissement est levé (`admin/user_ban-list.php:20-25`).
3. Total sur toute la table, page lue avec `id>1` : un bannissement du n° 1 n'est jamais listé (`admin/user_ban-list.php:27-34`, D20).
4. Tableau Id, Name, Username, Email, Created, Active et lien « Delete » (confirmation « Are you sure to delete? ») (`admin/user_ban-list.php:50-84`).
5. `admin/user_ban-create.php` et `admin/user_ban-edit.php` affichent seulement « You can ban user on the frontend. » (`admin/user_ban-create.php:29`, `admin/user_ban-edit.php:29`).

## Règles du métier

### Règles métier implémentées

| # | Règle | Source |
|---|---|---|
| R1 | L'inscription exige un e-mail, un identifiant, un mot de passe et l'acceptation des conditions ; toutes les erreurs de saisie s'affichent ensemble. | `user-registration.php:24-52` |
| R2 | L'e-mail doit respecter `/^[\.\+_a-z0-9-]+@([0-9a-z][0-9a-z-]*[0-9a-z]\.)+[a-z]{2}[mtgvu]?$/i` (extension de 2 lettres, plus éventuellement m, t, g, v ou u). | `user-registration.php:29`, `user-lost-password.php:26`, `admin/user-create.php:53`, `admin/setting-profile.php:68` |
| R3 | Un mot de passe compte de 3 à 10 caractères, après `trim` et `strip_tags`. | `user-registration.php:44`, `user-new-password.php:37`, `admin/user-create.php:63`, `admin/setting-new-password.php:44` |
| R4 | L'e-mail puis l'identifiant doivent être libres ; l'unicité n'est vérifiée qu'une fois la saisie valide, et l'identifiant seulement si l'e-mail est libre. | `user-registration.php:54-80` |
| R5 | Une inscription dont l'e-mail figure dans `user_ban` ne crée rien et n'envoie rien, mais affiche le même message de succès ; la comparaison sur l'adresse IP, prévue par le code, ne correspond jamais pour une adresse IPv4 (points stockés `0xA9`, essai T141) ni pour une IPv6 de plus de 20 caractères (tronquée) ; une IPv6 courte sans point (`::1`) n'est pas concernée et n'a pas été essayée (D32). | `user-registration.php:84-86`, `templates/user-registration.php:5-9`, `db-install.sql:215`, `db-install.sql:251` |
| R6 | Le compte inscrit est créé inactif (`active = 0`), avec nom = identifiant à majuscule initiale, date, IP et code d'activation `md5` de 32 caractères. | `user-registration.php:88-103` |
| R7 | L'inscription envoie l'e-mail « Registration » tiré du modèle `user-registration-email` : lien d'activation, identifiant et mot de passe en clair. | `user-registration.php:105-113`, `db-install.sql:190` |
| R8 | Le lien `user-registration.php?id=<id>&code=<code>` active le compte qui porte ce couple ; sinon « Incorrect activation data! ». | `user-registration.php:118-134` |
| R9 | La connexion compare l'identifiant et le mot de passe en clair à la table `user`, sans condition d'activation, et copie le profil en session. | `admin/include/db-user.php:97-117` |
| R10 | Les erreurs de connexion du site sont conservées en session et affichées dans la colonne de droite jusqu'à la tentative suivante. | `user-login.php:18-33`, `admin/include/db-user.php:214-237`, `templates/layout/page-right.php:29-45` |
| R11 | Après connexion ou déconnexion sur le site, l'internaute revient sur la page d'où il vient (`Referer`) ; la déconnexion détruit la session. | `user-login.php:36-38` |
| R12 | La connexion à l'administration utilise le même contrôle ; elle mène à `index.php`, dont le menu et l'en-tête ne s'affichent qu'au compte n° 1. | `admin/index.php:14-41`, `admin/page-left.php:7`, `admin/page-header.php:31` |
| R13 | `admin/index.php?logout` détruit la session et revient au formulaire de connexion de l'administration. | `admin/index.php:43-47` |
| R14 | Le rappel de mot de passe d'un membre exige un e-mail enregistré et lui envoie identifiant et mot de passe en clair. | `user-lost-password.php:14-53`, `db-install.sql:191` |
| R15 | Le rappel de l'administration n'accepte que l'e-mail du compte n° 1 et n'est accessible qu'hors connexion. | `admin/user-lost-password.php:15-45` |
| R16 | Le membre modifie nom (obligatoire), téléphone, ville, site web, région et catégorie ; e-mail et identifiant ne sont pas modifiables ; la base et la session sont mises à jour ensemble. | `user-profile.php:16-62`, `admin/include/db-user.php:150-155`, `templates/forms/user-profile-form.php:12`, `templates/forms/user-profile-form.php:17` |
| R17 | Une adresse web saisie sans `http://` en tête en reçoit le préfixe avant validation. | `user-profile.php:43`, `admin/user-create.php:78`, `admin/user-edit.php:78`, `admin/setting-profile.php:83` |
| R18 | Le bouton « Reset » d'un formulaire de profil, après confirmation, annule la saisie sans rien enregistrer. | `user-profile.php:14`, `admin/user-edit.php:46`, `admin/setting-profile.php:37`, `templates/forms/user-profile-form.php:61` |
| R19 | Le changement de mot de passe exige le mot de passe actuel, comparé à celui en base, et un nouveau de 3 à 10 caractères, sans confirmation. | `user-new-password.php:14-42`, `admin/include/db-user.php:135-140` |
| R20 | La fiche publique ne montre qu'un compte actif : identifiant, champs non vides parmi Name, Phone, City, Webpage, Member since, et liens « Review this user » et « User's ads ». | `user-view.php:12-21`, `templates/user-view.php:9-52` |
| R21 | La liste d'administration exclut le compte n° 1, trie du plus récent au plus ancien et pagine par 10. | `admin/user-list.php:27-34`, `admin/include/db-user.php:34` |
| R22 | L'administrateur supprime un compte d'identifiant > 1 par le lien « Delete » ; seule la ligne `user` est supprimée. | `admin/user-list.php:20-25` |
| R23 | La création par l'administrateur exige nom, identifiant, e-mail et mot de passe valides et libres ; activation et e-mail d'inscription sont des options. | `admin/user-create.php:38-134` |
| R24 | L'administrateur modifie tout compte d'identifiant ≥ 2 : nom (obligatoire), téléphone, ville, région, catégorie, site web, état actif ; il peut renvoyer l'e-mail d'inscription. | `admin/user-edit.php:15-113` |
| R25 | L'administrateur modifie son propre profil, identifiant et e-mail compris, à condition qu'ils ne soient pas pris par un autre compte. | `admin/setting-profile.php:39-130` |
| R26 | L'administrateur change son mot de passe en donnant l'actuel. | `admin/setting-new-password.php:21-49` |
| R27 | Seul le compte n° 1 bannit : la ligne du compte est copiée dans `user_ban` avec le même identifiant, une annonce déposée sous ce compte est supprimée, puis le compte. | `user-ban.php:12-30` |
| R28 | Le lien « Ban user » n'apparaît qu'au compte n° 1 sur la page d'une annonce, avec confirmation. | `templates/ad.php:100`, `templates/ad.php:106-107` |
| R29 | Supprimer une ligne de la liste des bannis (identifiant > 1) lève le bannissement par e-mail (celui par IP est inopérant, D32). | `admin/user_ban-list.php:20-25`, `user-registration.php:86`, `ad-placement.php:150` |
| R30 | Tous les écrans d'administration du module, sauf la connexion et le rappel, sont réservés au compte n° 1 et redirigent les autres vers `admin/index.php`. | `admin/user-list.php:15-18`, `admin/user-create.php:15-18`, `admin/user-edit.php:17-20`, `admin/setting-profile.php:14-17`, `admin/setting-new-password.php:14-17`, `admin/user_ban-list.php:15-18`, `admin/user_ban-create.php:14-17`, `admin/user_ban-edit.php:14-17` |

### Cas limites

- **Identifiant de plus de 10 caractères** : aucune limite à la saisie, la colonne `username` est un `varchar(10)` ; MySQL 5.5 en mode non strict tronque sans erreur, l'e-mail annonce l'identifiant complet, qui ne permet pas de se connecter (D14, `user-registration.php:17`, `db-install.sql:204`).
- **Doublon d'identifiant après troncature** : l'unicité est vérifiée sur la saisie complète ; deux saisies longues de même début donnent deux comptes au même identifiant tronqué (D14, `user-registration.php:70`).
- **Mot de passe avec balises ou espaces de bord** : `strip_tags` et `trim` le modifient avant enregistrement comme avant comparaison ; « a<b>c » devient « ac » (D26, `user-registration.php:18`, `user-login.php:15`).
- **Activation avec `id=0`** : la recherche porte sur le seul code ; `?id=0&code=` réussit dès qu'un compte a un code vide (le n° 1 installé, `db-install.sql:229`) et n'active rien (`UPDATE … WHERE id=0`) (D24, `user-registration.php:120-133`).
- **Inscription par un membre connecté** : la redirection n'arrêtant pas le script, un `POST register` d'un membre connecté crée quand même un compte (D11, `user-registration.php:12`).
- **Requête de connexion sans `Referer`** : `Location:` vide (`user-login.php:38`).
- **Connexion par e-mail** : le libellé « Username(or email) » l'annonce, mais seule la colonne `username` est comparée ; l'e-mail est refusé avec « Incorrect username/email or password. » (D10, `templates/layout/page-right.php:12`, `admin/include/db-user.php:99`).
- **Compte inactif** : il se connecte comme un compte actif ; seule sa fiche publique le dit « inactive or not exist » (D9, `admin/include/db-user.php:99`, `user-view.php:14`).
- **Fiche publique sans identifiant** : `user-view.php` sans `id` affiche le compte le plus récent, même inactif (D12, `user-view.php:12-18`).
- **Adresse en `https://`** : elle devient `http://https://…` et est refusée (D15, `user-profile.php:43-48`).
- **Sous-région préférée** : le sélecteur partagé lit la propriété de session `regio` (inexistante) pour les sous-régions : une sous-région enregistrée n'est pas présélectionnée dans le profil (`templates/parts/select-region.php:14`).
- **Région ou catégorie inconnue** : `(int)` accepte toute valeur, sans contrôle d'existence ; « abc » devient 0 (`user-profile.php:21-22`, D17).
- **Bannissement d'une annonce déposée sans compte** : son `user_id` vaut 0 ; « Ban user » ouvre `user-ban.php?id=0` et affiche « User not exists. » (`ad-placement.php:166`, `user-ban.php:19`, `templates/user-ban.php:9-13`).
- **Bannissement répété d'un identifiant déjà présent dans `user_ban`** : l'`INSERT` échoue (clé primaire) sans message, mais l'annonce et le compte sont supprimés : le compte disparaît sans être banni (`user-ban.php:25-29`, `admin/include/db.php:131`).
- **Administrateur qui se bannit** : `user-ban.php?id=1` copie et supprime le compte n° 1 (D3, `user-ban.php:17-29`).
- **Membre banni encore connecté** : sa session garde `userid` ; il reste « connecté » sous un identifiant supprimé (D5, `admin/include/db-user.php:125-128`).
- **Liste des comptes avec le seul administrateur** : le total vaut 1, « No records. » n'apparaît pas et le tableau est vide ; quand le nombre de membres est un multiple de 10, le Pager annonce une page de plus, vide (D20, `admin/user-list.php:27-34`, `admin/user-list.php:64`).
- **Rappel de l'administration avec l'installation par défaut** : l'e-mail du n° 1 est vide ; toute adresse valide reçoit « Incorrect email. » (D22, `db-install.sql:229`, `admin/user-lost-password.php:41`).
- **Inscription depuis une IP bannie** : la ligne `user_ban` porte l'IP avec des points enregistrés `0xA9` (colonne `armscii8`) ; `ipaddr='<ip>'` ne la trouve pas et l'inscription aboutit normalement, lien d'activation compris ; seule une adresse e-mail bannie est refusée (D32, `user-registration.php:84-86`, `db-install.sql:215`, `db-install.sql:251`).
- **Adresse IPv6** : `ipaddr` est un `varchar(20)` ; une IPv6 complète (jusqu'à 39 caractères) est tronquée à l'enregistrement par MySQL 5.5 en mode non strict, et la comparaison avec l'adresse complète ne la reconnaît jamais, au bannissement comme au dépôt d'annonce (D32, `db-install.sql:215`, `db-install.sql:251`, `user-registration.php:84`, `ad-placement.php:150`).
- **Profil de l'administrateur modifié** : l'en-tête « Welcome: » garde l'ancien identifiant jusqu'à la prochaine connexion (D23, `admin/setting-profile.php:127`, `admin/page-header.php:33`).

### Comportements conditionnels

- **Connecté ou non** : la colonne de droite montre le formulaire de connexion et le lien « Registration », ou le bloc « Welcome » (`templates/layout/page-right.php:5-73`).
- **Compte n° 1 ou non** : l'administration n'affiche menu, en-tête et écrans qu'au n° 1 ; sur le site, le lien « Ban user » aussi (`admin/page-left.php:7`, `admin/page-header.php:31`, `templates/ad.php:106`).
- **Compte actif ou non** : seule la fiche publique en dépend (`user-view.php:14`).
- **Banni ou non (e-mail ; l'IP ne correspond jamais, D32)** : inscription et dépôt d'annonce silencieusement refusés (`user-registration.php:86`, `ad-placement.php:150`).
- **Envoi d'e-mail en administration** : selon la case « Send activation email » (`admin/user-edit.php:101`).

### Règles de validation

| Champ | Contrainte | Message exact | Source |
|---|---|---|---|
| `email` (inscription) | Obligatoire | Please enter your email. | `user-registration.php:24-27` |
| `email` (inscription) | Format R2 | Incorrect email format. | `user-registration.php:29-32` |
| `username` (inscription) | Obligatoire | Please enter your username. | `user-registration.php:34-37` |
| `password` (inscription) | Obligatoire | Please enter your password. | `user-registration.php:39-42` |
| `password` (inscription) | `/^[\s\S]{3,10}$/u` | The password must be 3-10 character. | `user-registration.php:44-47` |
| `terms` (inscription) | Case cochée | You should agree with the Terms and Conditions. | `user-registration.php:49-52` |
| `email` (inscription) | Non enregistré | This email has already registered in our system. | `user-registration.php:56-65` |
| `username` (inscription) | Non enregistré | This username has already registered in our system. | `user-registration.php:70-79` |
| `id` + `code` (activation) | Couple existant | Incorrect activation data! | `user-registration.php:126-129` |
| `username` (connexion site) | Obligatoire | Please enter your username or email. | `user-login.php:20-23` |
| `password` (connexion site) | Obligatoire | Please enter your password. | `user-login.php:25-28` |
| `username` + `password` (connexion site) | Couple existant | Incorrect username/email or password. | `user-login.php:30-33` |
| `username` (connexion admin) | Obligatoire | Please enter your username or email. | `admin/index.php:22-25` |
| `password` (connexion admin) | Obligatoire | Please enter your password. | `admin/index.php:27-30` |
| `username` + `password` (connexion admin) | Couple existant | Incorrect username or password. | `admin/index.php:33-35` |
| `email` (rappel site) | Obligatoire | Pleas enter your email | `user-lost-password.php:21-24` |
| `email` (rappel site) | Format R2 | Your email is formated incorrectly. | `user-lost-password.php:26-29` |
| `email` (rappel site) | Enregistré | Your email has not been registered in our system. | `user-lost-password.php:37-40` |
| `email` (rappel admin) | Obligatoire | Please enter your email | `admin/user-lost-password.php:27-30` |
| `email` (rappel admin) | Format R2 | Your email is formated incorrectly. | `admin/user-lost-password.php:32-35` |
| `email` (rappel admin) | E-mail du compte n° 1 | Incorrect email. | `admin/user-lost-password.php:39-44` |
| `name` (profil, création, édition, paramètres) | Obligatoire | Please enter your name. | `user-profile.php:28-31`, `admin/user-create.php:38-41`, `admin/user-edit.php:63-66`, `admin/setting-profile.php:53-56` |
| `region` (profil, création, édition, paramètres) | `/^[0-9]{0,10}$/` après `(int)` (toujours vrai) | Incorrect region. | `user-profile.php:33-36`, `admin/user-create.php:68-71`, `admin/user-edit.php:68-71`, `admin/setting-profile.php:73-76` |
| `category` (profil, création, édition, paramètres) | idem | Incorrect Category. | `user-profile.php:38-41`, `admin/user-create.php:73-76`, `admin/user-edit.php:73-76`, `admin/setting-profile.php:78-81` |
| `webpage` (profil, création, édition, paramètres) | Préfixe `http://` puis `/^((http\|https):\/\/)?[a-z0-9]+([\-\.]{1}[a-z0-9]+)*\.[a-z]{2,5}((:[0-9]{1,5})?\/.*)?$/i` | The format of webpage is incorrect. | `user-profile.php:43-48`, `admin/user-create.php:78-83`, `admin/user-edit.php:78-83`, `admin/setting-profile.php:83-88` |
| `old_password` (membre, admin) | Obligatoire | Please enter your current password. | `user-new-password.php:22-25`, `admin/setting-new-password.php:29-32` |
| `old_password` (membre, admin) | Égal au mot de passe en base | Incorrect current password. | `user-new-password.php:27-30`, `admin/setting-new-password.php:34-37` |
| `new_password` (membre, admin) | Obligatoire | Please enter your new password. | `user-new-password.php:32-35`, `admin/setting-new-password.php:39-42` |
| `new_password` (membre, admin) | `/^[\s\S]{3,10}$/u` | The new password has to be 3-10 character. | `user-new-password.php:37-40`, `admin/setting-new-password.php:44-47` |
| `username`, `email`, `password` (création admin) | Obligatoires, format, 3-10 | Please enter your username. / Please enter your email. / Incorrect email format. / Please enter your password. / The password must be 3-10 character. | `admin/user-create.php:43-66` |
| `username`, `email` (création admin) | Non enregistrés (contrôle toujours en échec, D1) | This username has already registered in our system. / This email has already registered in our system. | `admin/user-create.php:85-96` |
| `username`, `email` (paramètres admin) | Obligatoires, format d'e-mail | Please enter your username. / Please enter your email. / Incorrect email format. | `admin/setting-profile.php:58-71` |
| `username`, `email` (paramètres admin) | Non pris par un compte `id > 1` | This username has already registered in the system. / This email has already registered in the system. | `admin/setting-profile.php:90-112` |
| `id` (édition admin) | Compte existant (message perdu, D18) | aucun message affiché (texte prévu : « User not exist. ») | `admin/user-edit.php:24-27` |
| `id` (bannissement) | Compte existant | User not exists. | `user-ban.php:19`, `templates/user-ban.php:9-13` |

#### Défauts constatés

| # | Défaut | Criticité | Catégorie | Impact | Source |
|---|---|---|---|---|---|
| D1 | La création d'un compte par l'administrateur est impossible : `User::exists()` reçoit un tableau comme identifiant, `(int)` le convertit en 1 et le test trouve toujours le compte n° 1 ; toute saisie valide est refusée avec « This username has already registered in our system. » et « This email has already registered in our system. ». | Élevée | Qualité | Limité | `admin/user-create.php:87`, `admin/user-create.php:92`, `admin/include/db-table.php:198-204` |
| D2 | Le bannissement ne supprime qu'une seule annonce du membre (`Table::delete` avec `LIMIT 1`), et seulement parmi celles déposées connecté (`user_id`) ; les annonces déposées sans compte, rattachées par l'e-mail, restent en ligne. | Élevée | Intégrité des données | Limité | `user-ban.php:27`, `admin/include/db-table.php:226-237`, `ad-placement.php:166` |
| D3 | Aucune garde n'empêche l'administrateur de se bannir (`user-ban.php?id=1`, lien « Ban user » sur ses propres annonces) : le compte n° 1 est copié puis supprimé, l'identifiant 1 n'est jamais réattribué et plus personne ne peut administrer ; un lien GET suffit (D4). | Critique | Sécurité | Étendu | `user-ban.php:12-29`, `templates/ad.php:106-107` |
| D4 | Aucune protection CSRF : bannissement, suppression d'un compte et levée d'un bannissement sont des liens GET, et tous les formulaires du module (profil, mot de passe, édition, paramètres) sont des POST sans jeton. | Élevée | Sécurité | Modéré | `user-ban.php:17-30`, `admin/user-list.php:20-25`, `admin/user_ban-list.php:20-25`, `user-profile.php:16`, `admin/setting-new-password.php:21` |
| D5 | Bannir ou supprimer un compte ne ferme pas sa session : `is_logged_in()` ne teste que `$_SESSION['userid']`, le membre reste connecté sous un identifiant supprimé et continue d'agir (profil, avis, réponses). | Élevée | Sécurité | Modéré | `admin/include/db-user.php:125-128`, `user-ban.php:29`, `admin/user-list.php:23` |
| D6 | Une inscription refusée pour bannissement de l'adresse e-mail affiche le même succès qu'une inscription réussie, sans compte ni e-mail ; le bannissement par IP, prévu par le code, ne refuse en pratique personne (D32). Retenu `Moyenne` : le leurre peut être voulu (même choix au dépôt d'annonce). | Moyenne | Qualité | Limité | `user-registration.php:86`, `templates/user-registration.php:5-9` |
| D7 | L'e-mail d'inscription est affiché dans la page par `debug()` : lien d'activation et mot de passe sont visibles par quiconque inscrit une adresse, qui peut donc être celle d'un tiers ; l'activation par e-mail ne prouve rien. | Élevée | Sécurité | Limité | `user-registration.php:112`, `admin/include/common.php:227-233` |
| D8 | Les mots de passe sont stockés en clair (`varchar(10)`), comparés en SQL et envoyés par e-mail à l'inscription, au rappel et au renvoi de l'e-mail d'inscription par l'administrateur. | Critique | Sécurité | Étendu | `db-install.sql:212`, `admin/include/db-user.php:99`, `user-registration.php:97`, `user-lost-password.php:47-52`, `admin/user-edit.php:106-111` |
| D9 | La connexion ne vérifie pas `active` : un compte jamais activé, y compris créé au nom d'un tiers, se connecte et agit comme un membre. | Élevée | Sécurité | Modéré | `admin/include/db-user.php:97-103` |
| D10 | La connexion par e-mail est annoncée (« Username(or email) », « Please enter your username or email. », « Incorrect username/email or password. ») mais seule la colonne `username` est comparée. | Moyenne | Qualité | Limité | `templates/layout/page-right.php:12`, `user-login.php:22`, `user-login.php:32`, `admin/include/db-user.php:99` |
| D11 | Quatre pages redirigent sans arrêter le script : la réponse 302 à un visiteur qui poste le profil porte « Your profile data has been succesfuly updated! » (mise à jour `WHERE id=0` et session remplie), qu'un navigateur n'affiche pas puisqu'il suit la redirection ; un visiteur qui poste un changement de mot de passe est comparé au mot de passe du **dernier compte créé**, et la réponse 302 porte « Your password has been succesfuly changed! » s'il le devine ; un membre connecté peut encore s'inscrire ou demander un rappel. | Moyenne | Sécurité | Modéré | `user-profile.php:12`, `user-new-password.php:12`, `user-new-password.php:27`, `admin/include/db-user.php:135-140`, `admin/include/db-table.php:92-98`, `user-registration.php:12`, `user-lost-password.php:12` |
| D12 | `user-view.php` sans identifiant (ou avec un identifiant ≤ 0) affiche la fiche du compte le plus récent, actif ou non, dès qu'un compte actif existe. | Moyenne | Qualité | Limité | `user-view.php:12-18`, `admin/include/db-table.php:92-98`, `admin/include/db-table.php:202-204` |
| D13 | La fiche publique expose l'adresse e-mail du membre dans l'URL du lien « User's ads », visible de tout visiteur et des robots. | Moyenne | Sécurité | Limité | `templates/user-view.php:51` |
| D14 | L'identifiant n'a aucune limite de longueur à la saisie alors que la colonne en a une de 10 : il est tronqué sans message, l'e-mail annonce un identifiant qui ne permet pas de se connecter, et l'unicité vérifiée sur la saisie complète laisse passer des doublons ; aucune colonne `username` ou `email` n'est unique en base. | Élevée | Intégrité des données | Limité | `user-registration.php:17`, `user-registration.php:70`, `db-install.sql:204`, `db-install.sql:216-221` |
| D15 | Toute adresse web qui ne commence pas par `http://` en reçoit le préfixe : une adresse `https://…` devient `http://https://…` et est refusée avec « The format of webpage is incorrect. ». | Moyenne | Qualité | Limité | `user-profile.php:43-48`, `admin/user-create.php:78-83`, `admin/user-edit.php:78-83`, `admin/setting-profile.php:83-88` |
| D16 | Le format d'e-mail refuse des adresses valides : extension de 2 lettres, ou de 3 lettres finissant par m, t, g, v ou u ; `.info`, `.biz`, `.name` ou `.museum` sont rejetés (« Incorrect email format. »). | Moyenne | Qualité | Limité | `user-registration.php:29`, `user-lost-password.php:26`, `admin/user-create.php:53`, `admin/setting-profile.php:68` |
| D17 | Les contrôles « Incorrect region. » et « Incorrect Category. » sont inopérants (valeur déjà convertie en entier) et aucune existence n'est vérifiée : une région ou une catégorie inconnue est enregistrée. | Basse | Maintenabilité | Limité | `user-profile.php:21-41`, `admin/user-create.php:28-29`, `admin/user-create.php:68-76`, `admin/user-edit.php:53-54`, `admin/user-edit.php:68-76` |
| D18 | L'édition d'un identifiant inconnu affecte `null` à `$errors` (`$errors = array_push(…)` sur une variable non définie) : le message prévu n'est jamais affiché, seul le champ « Id » apparaît. | Basse | Qualité | Limité | `admin/user-edit.php:24-27`, `admin/user-edit.php:132-150` |
| D19 | L'entrée de menu « Edit » des comptes (sans identifiant) et l'édition du compte n° 1 redirigent vers le tableau de bord, sans message. | Basse | Qualité | Limité | `admin/user-edit.php:17-20`, `admin/include/db-user.php:78` |
| D20 | Les listes de comptes et de bannis comptent toute la table mais n'affichent que `id > 1` : « No records. » n'apparaît pas avec le seul administrateur, une page vide peut être annoncée, et un bannissement du n° 1 n'est ni listé ni supprimable. | Basse | Qualité | Limité | `admin/user-list.php:27-34`, `admin/user-list.php:64`, `admin/user_ban-list.php:27-34` |
| D21 | La suppression d'un compte par l'administrateur ne supprime que la ligne `user` : annonces, avis, réponses, favoris et signalements restent orphelins, et l'adresse n'est pas bannie. | Moyenne | Intégrité des données | Modéré | `admin/user-list.php:20-25` |
| D22 | Le rappel de l'administration envoie le modèle avec un identifiant et un mot de passe vides (`$username`, `$password` non définis) ; avec l'installation par défaut, l'e-mail du n° 1 est vide et le rappel est toujours refusé (« Incorrect email. »). | Moyenne | Qualité | Limité | `admin/user-lost-password.php:39-52`, `db-install.sql:229` |
| D23 | Les paramètres de l'administrateur ne présélectionnent jamais sa région (`$p_regio` non défini) et ne mettent pas la session à jour : l'en-tête garde l'ancien identifiant. | Basse | Qualité | Limité | `admin/setting-profile.php:127`, `admin/setting-profile.php:190`, `admin/setting-profile.php:196`, `admin/page-header.php:33` |
| D24 | Le lien d'activation reste valable indéfiniment et n'est pas lié à l'état du compte ; `?id=0&code=` annonce « Your account has been succesfuly activated! » dès qu'un compte a un code vide, sans rien activer. | Basse | Qualité | Limité | `user-registration.php:118-134`, `admin/include/db-table.php:202-204`, `db-install.sql:229` |
| D25 | Les erreurs de connexion restent affichées sur chaque page visitée tant qu'aucune nouvelle tentative n'est faite. | Basse | Qualité | Limité | `admin/include/db-user.php:214-237`, `templates/layout/page-right.php:31`, `user-login.php:18` |
| D26 | Les mots de passe passent par `trim` et `strip_tags` : un mot de passe contenant `<…>` ou des espaces de bord est enregistré et comparé altéré. | Basse | Sécurité | Limité | `user-registration.php:18`, `user-login.php:15`, `user-new-password.php:16-17` |
| D27 | Aucune régénération d'identifiant de session à la connexion (fixation de session possible) et retour vers un `Referer` non contrôlé. | Moyenne | Sécurité | Modéré | `admin/include/db-user.php:105-115`, `user-login.php:38` |
| D28 | Les saisies sont filtrées par `strip_tags` mais réaffichées sans échappement dans des attributs : un nom contenant une apostrophe injecte des attributs (dont des gestionnaires d'événements) dans l'écran d'édition de l'administrateur ; un guillemet fait de même dans le profil. Après une erreur, la saisie d'un visiteur est elle aussi réaffichée telle quelle dans `value='…'` à l'inscription, au rappel, à la connexion et au rappel de l'administration, et la saisie de l'administrateur à la création d'un compte et dans ses paramètres : injection d'attributs reflétée, déclenchable par un POST sans jeton venu d'un autre site (D4). | Élevée | Sécurité | Modéré | `admin/user-edit.php:156`, `admin/user-edit.php:171`, `admin/user-edit.php:176`, `admin/user-edit.php:229`, `templates/forms/user-profile-form.php:21-38`, `templates/forms/user-registration-form.php:12`, `templates/forms/user-registration-form.php:21`, `templates/forms/user-registration-form.php:30`, `templates/forms/user-lost-password-form.php:12`, `admin/index.php:72`, `admin/index.php:76`, `admin/user-lost-password.php:79`, `admin/user-create.php:166-240`, `admin/setting-profile.php:160-229` |
| D29 | `admin/index.php` masque le formulaire de connexion à tout compte connecté : un membre y voit une page vide, sans menu ni lien de déconnexion de l'administration. | Basse | Qualité | Limité | `admin/index.php:55`, `admin/page-left.php:7`, `admin/page-header.php:31` |
| D30 | Les messages d'inscription et de rappel révèlent qu'un e-mail ou un identifiant est déjà enregistré. | Basse | Sécurité | Limité | `user-registration.php:63`, `user-registration.php:77`, `user-lost-password.php:40` |
| D31 | Le formulaire d'inscription annonce un abonnement aux lettres d'information qui n'existe nulle part, et son lien « Terms & Conditions » ouvre `terms-of-use.php`, absent du dépôt. | Basse | Qualité | Limité | `templates/forms/user-registration-form.php:39`, `templates/forms/user-registration-form.php:49` |
| D32 | Le bannissement par adresse IP est inopérant : la colonne `ipaddr` de `user` et de `user_ban` est un `varchar(20) CHARACTER SET armscii8`, les points de l'adresse y sont enregistrés `0xA9` (lu `313932A9313638A93634A931` pour `192.168.64.1`), et `ipaddr='<ip>'` ne correspond jamais pour une adresse IPv4 (essai T141) : une inscription ou un dépôt d'annonce depuis l'IP d'un banni aboutit, seul l'e-mail bloque ; une IPv6 de plus de 20 caractères est en outre tronquée ; une IPv6 courte sans point (`::1`) échappe à ces deux causes et n'a pas été essayée. | Élevée | Sécurité | Étendu | `db-install.sql:215`, `db-install.sql:251`, `user-registration.php:84-86`, `user-ban.php:25`, `ad-placement.php:150` |
| D33 | Après une erreur (et même après un succès au changement de mot de passe du membre), le mot de passe saisi est renvoyé en clair dans le code HTML de la page (`value='…'` d'un champ `password`), à l'inscription, au changement de mot de passe du membre, à la connexion de l'administration, à la création d'un compte et au changement du mot de passe de l'administrateur. Retenu `Moyenne` : la valeur ne part qu'au navigateur qui l'a envoyée. | Moyenne | Sécurité | Modéré | `templates/forms/user-registration-form.php:30`, `templates/forms/user-new-password-form.php:12`, `templates/forms/user-new-password-form.php:21`, `admin/index.php:76`, `admin/user-create.php:181`, `admin/setting-new-password.php:79`, `admin/setting-new-password.php:84` |

## Interfaces exposées

### Endpoints HTTP

| Méthode & chemin | Paramètres attendus | Réponse | Erreurs | Middlewares traversés |
|---|---|---|---|---|
| `GET /user-registration.php` | aucun | 200, formulaire « Registration » (`templates/user-registration.php:41-49`) | aucun ; internaute connecté : en-tête `Location: index.php` et page servie quand même (302) | Session PHP (`admin/include/config.php:26`) ; aucune garde effective |
| `POST /user-registration.php` | corps : `email`, `username`, `password` (3-10), `terms` (présence), `register` (présence) | 200, « Your registration has been successful! … » précédé du texte de l'e-mail (D7) | 200 avec panneau d'erreurs ; e-mail banni : 200 succès sans effet (D6) ; IP bannie : inscription normale (D32) ; connecté : 302 mais traitement exécuté (D11) | Session PHP ; contrôle `user_ban` ; aucun jeton CSRF |
| `GET /user-registration.php?id=<id>&code=<code>` | `id` (entier), `code` (texte) | 200, « Your account has been succesfuly activated! … » | 200 « Incorrect activation data! » | aucun |
| `POST /user-login.php` | corps : `username`, `password`, `login` (présence) ; en-tête `Referer` | 302 vers le `Referer` ; session ouverte | 302 ; erreurs en session, visibles sur la page suivante | Session PHP ; aucune limitation de débit, aucun jeton |
| `GET /user-login.php?logout` | `logout` (présence) ; `Referer` | 302 vers le `Referer`, session détruite | aucun | Session PHP |
| `GET /user-lost-password.php` | aucun | 200, formulaire « Lost password » | connecté : 302 avec page servie | Session PHP |
| `POST /user-lost-password.php` | corps : `email`, `send` (présence) | 200, « Your password has been sent to your email address. » ; e-mail envoyé | 200 avec panneau d'erreurs | Session PHP ; aucun jeton, aucune limitation |
| `GET /user-profile.php` | aucun | 200, formulaire « User profile » pré-rempli par la session | visiteur : 302 vers `index.php`, page servie quand même (D11) | `User::is_logged_in()` sans arrêt |
| `POST /user-profile.php` | corps : `name`, `telephone`, `city`, `region` (entier), `category` (entier), `webpage`, `modify` ou `reset` | 200, « Your profile data has been succesfuly updated! » | 200 avec erreurs ; visiteur : 302 dont le corps porte le succès, qu'un navigateur n'affiche pas (D11) | `User::is_logged_in()` sans arrêt ; aucun jeton |
| `GET /user-new-password.php` | aucun | 200, formulaire « New password » | visiteur : 302 avec page servie | `User::is_logged_in()` sans arrêt |
| `POST /user-new-password.php` | corps : `old_password`, `new_password`, `change` (présence) | 200, « Your password has been succesfuly changed! » | 200 avec erreurs ; visiteur : 302 avec résultat calculé sur le dernier compte créé (D11) | `User::is_logged_in()` sans arrêt ; aucun jeton |
| `GET /user-view.php?id=<id>` | `id` (entier, `$_GET`) | 200, fiche du membre et bloc des avis | 200 « The requested user is inactive or not exist. » ; sans `id` : dernier compte (D12) | aucun |
| `GET /user-ban.php?id=<id>` | `id` (entier) | 200, « The user has been banned succesfuly. » | 200 « User not exists. » ; 302 vers `index.php` si non administrateur | Garde administrateur (`user-ban.php:12-15`) ; aucun jeton |
| `GET /admin/index.php` | aucun | 200, formulaire `#form_login`, ou tableau de bord (menu pour le n° 1) | aucun | Session PHP |
| `POST /admin/index.php` | corps : `username`, `password`, `login` (présence) | 302 vers `index.php`, session ouverte | 200 avec `ul.errors` | Session PHP ; aucun jeton, aucune limitation |
| `GET /admin/index.php?logout` | `logout` (présence) | 302 vers `index.php`, session détruite | aucun | Session PHP |
| `GET /admin/user-lost-password.php` | aucun | 200, formulaire « Lost Password » | 302 si connecté | Session PHP |
| `POST /admin/user-lost-password.php` | corps : `email`, `user_lost_password` (présence) | 200, « Your password has been sent to your email address. » | 200 avec erreurs ; 302 si connecté | Session PHP ; aucun jeton |
| `GET /admin/user-list.php` | `pageID` (entier, Pager) | 200, tableau des comptes | 302 si non administrateur | Garde administrateur |
| `GET /admin/user-list.php?d=<id>` | `d` (entier > 1), `t` (ignoré) | 200, liste relue après suppression, sans message | 302 si non administrateur ; `d` ≤ 1 ou inconnu : 200 sans effet | Garde administrateur ; aucun jeton |
| `GET /admin/user-create.php` | aucun | 200, formulaire « Create User » | 302 si non administrateur | Garde administrateur |
| `POST /admin/user-create.php` | corps : `name`, `username`, `email`, `password`, `telephone`, `city`, `region`, `category`, `webpage`, `active`, `send_activation_email`, `user_create` | 200 avec erreurs (toujours, D1) | 302 si non administrateur | Garde administrateur ; aucun jeton |
| `GET /admin/user-edit.php?id=<id>` | `id` (`$_REQUEST`, entier ≥ 2) | 200, formulaire « Edit User ( id: N ) » | 302 si `id` < 2 ou non administrateur ; inconnu : champ Id seul (D18) | Garde administrateur |
| `POST /admin/user-edit.php` | corps : `id`, `name`, `telephone`, `city`, `region`, `category`, `webpage`, `active`, `send_activation_email`, `user_edit` ou `reset` ou `user_get` | 200, « User modified succesfuly. » | 200 avec erreurs ; 302 si `id` < 2 ou non administrateur | Garde administrateur ; aucun jeton |
| `GET /admin/setting-profile.php` | aucun | 200, formulaire « Setting Profile » | 302 si non administrateur | Garde administrateur |
| `POST /admin/setting-profile.php` | corps : `name`, `username`, `email`, `telephone`, `city`, `region`, `category`, `webpage`, `setting_profile` ou `reset` | 200, « Admin profile modified succesfuly. » | 200 avec erreurs | Garde administrateur ; aucun jeton |
| `GET /admin/setting-new-password.php` | aucun | 200, formulaire « Setting New password » | 302 si non administrateur | Garde administrateur |
| `POST /admin/setting-new-password.php` | corps : `old_password`, `new_password`, `setting_password` | 200, « Your password changed succesfuly. » | 200 avec erreurs | Garde administrateur ; aucun jeton |
| `GET /admin/user_ban-list.php` | `pageID` (entier) | 200, tableau des bannis | 302 si non administrateur | Garde administrateur |
| `GET /admin/user_ban-list.php?d=<id>` | `d` (entier > 1), `t` (ignoré) | 200, liste relue, bannissement levé | 302 si non administrateur | Garde administrateur ; aucun jeton |
| `GET /admin/user_ban-create.php` | aucun | 200, « You can ban user on the frontend. » | 302 si non administrateur | Garde administrateur |
| `GET /admin/user_ban-edit.php` | aucun | 200, « You can ban user on the frontend. » | 302 si non administrateur | Garde administrateur |

### Contrôle d'accès

| Action ou route | `ACT-visitor` | `ACT-ad-link-holder` | `ACT-member` | `ACT-admin` | Contrôle |
|---|---|---|---|---|---|
| S'inscrire (`user-registration.php`) | autorisé | autorisé | redirigé, mais l'envoi est traité (D11) | redirigé, mais l'envoi est traité | `user-registration.php:12` (sans `exit`) |
| Activer un compte (`?id=&code=`) | autorisé avec le code | autorisé avec le code | autorisé avec le code | autorisé avec le code | aucun contrôle d'accès ; code : `user-registration.php:126` |
| Se connecter / se déconnecter (site) | autorisé | autorisé | autorisé | autorisé | aucun contrôle : `user-login.php:12-38` |
| Se connecter à l'administration | autorisé (tout compte) | autorisé | autorisé, sans accès aux écrans (D29) | autorisé | aucun contrôle : `admin/index.php:14-41` |
| Demander un rappel (site) | autorisé | autorisé | redirigé, l'envoi reste traité (D11) | idem | `user-lost-password.php:12` (sans `exit`) |
| Demander le rappel administrateur | autorisé | autorisé | redirigé | redirigé | `admin/user-lost-password.php:15-18` |
| Voir et modifier son profil | redirigé, traitement exécuté sur l'id 0 (D11) | idem | autorisé, son propre compte | autorisé, son propre compte | `user-profile.php:12` (sans `exit`) ; périmètre `admin/include/db-user.php:152` |
| Changer son mot de passe | redirigé, comparaison au dernier compte (D11) | idem | autorisé, son propre compte | autorisé | `user-new-password.php:12` (sans `exit`) ; périmètre `user-new-password.php:42` |
| Voir la fiche d'un membre actif | autorisé | autorisé | autorisé | autorisé | aucun contrôle : `user-view.php:12-21` |
| Bannir un membre (`user-ban.php`) | redirigé | redirigé | redirigé | autorisé, tout compte y compris lui-même (D3) | `user-ban.php:12-15` |
| Lister / supprimer des comptes | redirigé | redirigé | redirigé | autorisé, comptes `id > 1` | `admin/user-list.php:15-18`, `admin/user-list.php:22` |
| Créer un compte | redirigé | redirigé | redirigé | autorisé (sans effet, D1) | `admin/user-create.php:15-18` |
| Modifier un compte | redirigé | redirigé | redirigé | autorisé, comptes `id ≥ 2` | `admin/user-edit.php:17-20` |
| Modifier profil et mot de passe administrateur | redirigé | redirigé | redirigé | autorisé, compte n° 1 | `admin/setting-profile.php:14-17`, `admin/setting-new-password.php:14-17` |
| Lister / lever les bannissements | redirigé | redirigé | redirigé | autorisé, lignes `id > 1` | `admin/user_ban-list.php:15-18`, `admin/user_ban-list.php:22` |
| Voir les écrans Create / Edit des bannis | redirigé | redirigé | redirigé | autorisé | `admin/user_ban-create.php:14-17`, `admin/user_ban-edit.php:14-17` |

- L'administrateur est le compte d'identifiant 1, sans rôle en base (`admin/include/db-user.php:173-177`, `db-install.sql:229`).
- Un compte non activé obtient les mêmes droits qu'un membre (D9, `admin/include/db-user.php:99`).
- Un membre banni ou supprimé garde les droits d'un membre tant que sa session vit (D5).

### Pages & routes frontend

| Route | Composant racine | Composants enfants | Gardes | États visuels | Source |
|---|---|---|---|---|---|
| `/user-registration.php` | `templates/user-registration.php` | `templates/layout/page-top.php`, `templates/parts/panels.php`, `templates/forms/user-registration-form.php` (`#form_user_registration`), `templates/layout/page-right.php`, `templates/layout/page-footer.php` | redirection sans arrêt si connecté | défaut, erreurs, succès (avec le texte de l'e-mail en tête de page) ; ni chargement ni vide | `templates/user-registration.php:1-53` |
| `/user-registration.php?id=&code=` | `templates/user-registration.php` | mêmes, formulaire d'inscription sous le panneau | aucune | activé, code incorrect | `templates/user-registration.php:20-37` |
| colonne de droite de toute page publique | `templates/layout/page-right.php` | `#form_user_login` | aucune | défaut, erreurs de connexion, connecté (« Welcome ») | `templates/layout/page-right.php:1-73` |
| `/user-lost-password.php` | `templates/user-lost-password.php` | `templates/parts/panels.php`, `templates/forms/user-lost-password-form.php` (`#form_lost_password`) | redirection sans arrêt si connecté | défaut, erreurs, succès | `templates/user-lost-password.php:1-36` |
| `/user-profile.php` | `templates/user-profile.php` | `templates/parts/panels.php`, `templates/forms/user-profile-form.php` (`#form_user_profile`), `templates/parts/select-region.php`, `templates/parts/select-category.php` | redirection sans arrêt si non connecté | défaut, erreurs, succès | `templates/user-profile.php:1-35` |
| `/user-new-password.php` | `templates/user-new-password.php` | `templates/parts/panels.php`, `templates/forms/user-new-password-form.php` (`#form_new_password`) | redirection sans arrêt si non connecté | défaut, erreurs, succès | `templates/user-new-password.php:1-35` |
| `/user-view.php?id=<id>` | `templates/user-view.php` | `templates/parts/reviews.php` (module `05_user_reviews`), `templates/parts/panels.php` | aucune | fiche, inexistant ou inactif | `templates/user-view.php:1-83` |
| `/user-ban.php?id=<id>` | `templates/user-ban.php` | `templates/parts/panels.php` | administrateur, sinon redirection | succès, inexistant | `templates/user-ban.php:1-27` |
| `/admin/index.php` | `admin/index.php` | `admin/page-header.php`, `#form_login` ou `admin/page-left.php`, `admin/page-footer.php` | aucune | connexion, erreurs, tableau de bord vide (menu pour le n° 1) | `admin/index.php:49-104` |
| `/admin/user-lost-password.php` | `admin/user-lost-password.php` | `admin/page-header.php`, `#form_login`, `admin/page-footer.php` | non connecté, sinon redirection | défaut, erreurs, succès | `admin/user-lost-password.php:56-95` |
| `/admin/user-list.php` | `admin/user-list.php` | `admin/page-header.php`, `admin/page-left.php`, liens PEAR Pager, `admin/page-footer.php` | administrateur | liste, vide (inatteignable, D20) ; aucun message après suppression | `admin/user-list.php:36-95` |
| `/admin/user-create.php` | `admin/user-create.php` | `admin/page-header.php`, `admin/page-left.php`, `#form_user_create`, `admin/page-footer.php` | administrateur | défaut, erreurs ; succès inatteignable (D1) | `admin/user-create.php:139-262` |
| `/admin/user-edit.php?id=<id>` | `admin/user-edit.php` | `admin/page-header.php`, `admin/page-left.php`, `#form_user_edit`, `admin/page-footer.php` | administrateur et `id` ≥ 2 | recherche par Id, édition, erreurs, succès | `admin/user-edit.php:116-254` |
| `/admin/setting-profile.php` | `admin/setting-profile.php` | `admin/page-header.php`, `admin/page-left.php`, `#form_setting_profile`, `admin/page-footer.php` | administrateur | défaut, erreurs, succès | `admin/setting-profile.php:133-243` |
| `/admin/setting-new-password.php` | `admin/setting-new-password.php` | `admin/page-header.php`, `admin/page-left.php`, `#form_setting_password`, `admin/page-footer.php` | administrateur | défaut, erreurs, succès | `admin/setting-new-password.php:52-97` |
| `/admin/user_ban-list.php` | `admin/user_ban-list.php` | `admin/page-header.php`, `admin/page-left.php`, liens PEAR Pager, `admin/page-footer.php` | administrateur | liste, vide (« No records. ») | `admin/user_ban-list.php:36-94` |
| `/admin/user_ban-create.php`, `/admin/user_ban-edit.php` | fichiers homonymes | `admin/page-header.php`, `admin/page-left.php`, `admin/page-footer.php` | administrateur | un seul état (texte) | `admin/user_ban-create.php:19-35`, `admin/user_ban-edit.php:19-35` |

### Écrans et états

| Écran | État | Feature | Comment l'atteindre | Ce qui l'atteste | Règle | Source |
|---|---|---|---|---|---|---|
| `inscription` | `defaut` | `01_user_registration` | Ouvrir la page d'inscription sans être connecté | Formulaire « Registration », case des conditions cochée, bouton « Register » | R1 | `templates/forms/user-registration-form.php:1-66` |
| `inscription` | `vide-soumis` | `01_user_registration` | Décocher les conditions et envoyer le formulaire vide | « Please enter your email. », « Please enter your username. », « Please enter your password. », « You should agree with the Terms and Conditions. » | R1 | `user-registration.php:24-52` |
| `inscription` | `email-invalide` | `01_user_registration` | Saisir une adresse sans arobase, le reste valide | « Incorrect email format. » | R2 | `user-registration.php:29-32` |
| `inscription` | `mot-de-passe-invalide` | `01_user_registration` | Saisir un mot de passe de 2 caractères | « The password must be 3-10 character. » | R3 | `user-registration.php:44-47` |
| `inscription` | `email-deja-pris` | `01_user_registration` | Saisir l'adresse d'un compte existant | « This email has already registered in our system. » | R4 | `user-registration.php:60-65` |
| `inscription` | `identifiant-deja-pris` | `01_user_registration` | Saisir une adresse libre et l'identifiant d'un compte existant | « This username has already registered in our system. » | R4 | `user-registration.php:74-79` |
| `inscription` | `succes` | `01_user_registration` | Saisir une adresse et un identifiant libres, un mot de passe valide, et envoyer | « Your registration has been successful! » ; le texte de l'e-mail (lien `user-registration.php?id=`) en tête de page | R6, D7 | `templates/user-registration.php:5-9`, `user-registration.php:112` |
| `inscription` | `banni` | `01_user_registration` | S'inscrire avec l'adresse e-mail d'un banni (à fournir : suppose un bannissement en cours ; depuis son IP seule, l'inscription aboutit, D32) | « Your registration has been successful! » sans le texte de l'e-mail | D6 | `user-registration.php:86`, `templates/user-registration.php:5-9` |
| `activation` | `succes` | `02_account_activation` | Ouvrir le lien d'activation reçu | « Your account has been succesfuly activated! » | R8 | `templates/user-registration.php:22-26` |
| `activation` | `code-incorrect` | `02_account_activation` | Ouvrir le lien avec un code modifié | « Incorrect activation data! » | R8 | `user-registration.php:126-129` |
| `connexion` | `defaut` | `03_user_login` | Ouvrir l'accueil sans être connecté | Bloc « Login », champs « Username(or email) » et « Password », lien « Lost password » | R9 | `templates/layout/page-right.php:5-27` |
| `connexion` | `vide-soumis` | `03_user_login` | Cliquer « Login » sans rien saisir | « Please enter your username or email. » et « Please enter your password. » | R10 | `user-login.php:20-28` |
| `connexion` | `identifiants-incorrects` | `03_user_login` | Saisir un identifiant inconnu et un mot de passe | « Incorrect username/email or password. » | R10 | `user-login.php:30-33` |
| `connexion` | `connecte` | `03_user_login` | Se connecter avec un compte membre | « Welcome », l'identifiant, liens « Profile », « New password », « Logout » | R9 | `templates/layout/page-right.php:49-63` |
| `admin-connexion` | `defaut` | `04_admin_login` | Ouvrir l'administration sans être connecté | Titre « Login », lien « Lost password » | R12 | `admin/index.php:57-86` |
| `admin-connexion` | `vide-soumis` | `04_admin_login` | Cliquer « Login » sans rien saisir | « Please enter your username or email. » et « Please enter your password. » | R12 | `admin/index.php:22-30` |
| `admin-connexion` | `identifiants-incorrects` | `04_admin_login` | Saisir un identifiant inconnu | « Incorrect username or password. » | R12 | `admin/index.php:33-35` |
| `admin-connexion` | `connecte` | `04_admin_login` | Se connecter avec le compte administrateur | « Welcome: » suivi de l'identifiant et « Logout » ; menu à gauche | R12 | `admin/page-header.php:31-35`, `admin/page-left.php:7-21` |
| `admin-connexion` | `membre-connecte` | `04_admin_login` | Se connecter à l'administration avec un compte membre | Ni formulaire, ni menu, ni « Welcome: » : page vide | D29 | `admin/index.php:55`, `admin/index.php:88-98` |
| `rappel-mot-de-passe` | `defaut` | `05_lost_password` | Ouvrir « Lost password » sans être connecté | Formulaire « Lost password », champ « Your email », bouton « Send » | R14 | `templates/forms/user-lost-password-form.php:1-28` |
| `rappel-mot-de-passe` | `vide-soumis` | `05_lost_password` | Envoyer sans adresse | « Pleas enter your email » | R14 | `user-lost-password.php:21-24` |
| `rappel-mot-de-passe` | `email-invalide` | `05_lost_password` | Saisir une adresse sans arobase | « Your email is formated incorrectly. » | R2 | `user-lost-password.php:26-29` |
| `rappel-mot-de-passe` | `email-inconnu` | `05_lost_password` | Saisir une adresse non enregistrée | « Your email has not been registered in our system. » | R14 | `user-lost-password.php:37-40` |
| `rappel-mot-de-passe` | `succes` | `05_lost_password` | Saisir l'adresse d'un compte | « Your password has been sent to your email address. » | R14 | `templates/user-lost-password.php:5-10` |
| `admin-rappel-mot-de-passe` | `defaut` | `06_admin_lost_password` | Lien « Lost password » de la connexion de l'administration | Titre « Lost Password », champ « Email », bouton « Send » | R15 | `admin/user-lost-password.php:62-89` |
| `admin-rappel-mot-de-passe` | `vide-soumis` | `06_admin_lost_password` | Envoyer sans adresse | « Please enter your email » | R15 | `admin/user-lost-password.php:27-30` |
| `admin-rappel-mot-de-passe` | `email-incorrect` | `06_admin_lost_password` | Saisir une adresse valide qui n'est pas celle de l'administrateur | « Incorrect email. » | R15 | `admin/user-lost-password.php:41-44` |
| `admin-rappel-mot-de-passe` | `succes` | `06_admin_lost_password` | Saisir l'adresse de l'administrateur (à fournir si elle est vide en base) | « Your password has been sent to your email address. » | R15, D22 | `admin/user-lost-password.php:74` |
| `profil` | `defaut` | `07_user_profile` | Connecté, lien « Profile » | Formulaire « User profile », e-mail et identifiant grisés | R16 | `templates/forms/user-profile-form.php:1-68` |
| `profil` | `nom-vide` | `07_user_profile` | Vider le nom et cliquer « Modify » | « Please enter your name. » | R16 | `user-profile.php:28-31` |
| `profil` | `webpage-invalide` | `07_user_profile` | Saisir `https://example.com` et cliquer « Modify » | « The format of webpage is incorrect. » | D15 | `user-profile.php:43-48` |
| `profil` | `succes` | `07_user_profile` | Saisir un nom et cliquer « Modify » | « Your profile data has been succesfuly updated! » | R16 | `templates/user-profile.php:5-9` |
| `nouveau-mot-de-passe` | `defaut` | `08_user_new_password` | Connecté, lien « New password » | Formulaire « New password », champs « Current password » et « New password » | R19 | `templates/forms/user-new-password-form.php:1-38` |
| `nouveau-mot-de-passe` | `vide-soumis` | `08_user_new_password` | Cliquer « Change » sans rien saisir | « Please enter your current password. » et « Please enter your new password. » | R19 | `user-new-password.php:22-35` |
| `nouveau-mot-de-passe` | `actuel-incorrect` | `08_user_new_password` | Saisir un mot de passe actuel faux et un nouveau valide | « Incorrect current password. » | R19 | `user-new-password.php:27-30` |
| `nouveau-mot-de-passe` | `nouveau-invalide` | `08_user_new_password` | Saisir le bon mot de passe actuel et un nouveau de 2 caractères | « The new password has to be 3-10 character. » | R3 | `user-new-password.php:37-40` |
| `nouveau-mot-de-passe` | `succes` | `08_user_new_password` | Saisir le bon mot de passe actuel, et le même comme nouveau | « Your password has been succesfuly changed! » | R19 | `templates/user-new-password.php:5-9` |
| `fiche-membre` | `defaut` | `09_user_public_view` | Ouvrir la fiche d'un membre actif (le n° 1) | « Profile page of », « Member since », liens « Review this user » et « User's ads » | R20 | `templates/user-view.php:28-58` |
| `fiche-membre` | `inexistant` | `09_user_public_view` | Ouvrir la fiche d'un identifiant inconnu | « The requested user is inactive or not exist. » | R20 | `templates/user-view.php:65-73` |
| `fiche-membre` | `sans-identifiant` | `09_user_public_view` | Ouvrir `user-view.php` sans identifiant | « Profile page of » suivi du dernier compte créé | D12 | `user-view.php:12-18` |
| `admin-comptes-liste` | `defaut` | `10_admin_user_list` | Administrateur, entrée « User » du menu | Colonnes « Id », « Name », « Username », « Email », « Created », « Active », « Operations » ; liens Edit et Delete | R21 | `admin/user-list.php:50-85` |
| `admin-comptes-liste` | `acces-refuse` | `10_admin_user_list` | Ouvrir la liste sans être connecté | Formulaire de connexion de l'administration (lien « Lost password ») | R30 | `admin/user-list.php:15-18` |
| `admin-compte-creation` | `defaut` | `11_admin_user_create` | Administrateur, entrée « Create » du groupe « User » | Titre « Create User », bouton « Create » | R23 | `admin/user-create.php:149-256` |
| `admin-compte-creation` | `vide-soumis` | `11_admin_user_create` | Cliquer « Create » sans rien saisir | « Please enter your name. », « Please enter your username. », « Please enter your email. », « Please enter your password. » | R23 | `admin/user-create.php:38-61` |
| `admin-compte-creation` | `deja-enregistre` | `11_admin_user_create` | Remplir le formulaire avec un identifiant et une adresse libres | « This username has already registered in our system. » et « This email has already registered in our system. » | D1 | `admin/user-create.php:85-96` |
| `admin-compte-edition` | `defaut` | `12_admin_user_edit` | Lien « Edit » d'une ligne de la liste | Titre « Edit User ( id: N ) », identifiant et e-mail grisés | R24 | `admin/user-edit.php:128`, `admin/user-edit.php:153-245` |
| `admin-compte-edition` | `inexistant` | `12_admin_user_edit` | Ouvrir l'édition d'un identifiant inconnu | Champ « Id » et bouton « Edit » seuls, sans message | D18 | `admin/user-edit.php:142-150` |
| `admin-compte-edition` | `nom-vide` | `12_admin_user_edit` | Vider le nom et cliquer « Modify » | « Please enter your name. » | R24 | `admin/user-edit.php:63-66` |
| `admin-compte-edition` | `succes` | `12_admin_user_edit` | Modifier le nom et cliquer « Modify » | « User modified succesfuly. » | R24 | `admin/user-edit.php:138` |
| `admin-parametres-profil` | `defaut` | `13_admin_settings` | Administrateur, « Setting » puis « Profile » | Titre « Setting Profile », bouton « Modify » | R25 | `admin/setting-profile.php:143-237` |
| `admin-parametres-profil` | `vide-soumis` | `13_admin_settings` | Vider nom, identifiant et e-mail et cliquer « Modify » | « Please enter your name. », « Please enter your username. », « Please enter your email. » | R25 | `admin/setting-profile.php:53-66` |
| `admin-parametres-mot-de-passe` | `defaut` | `13_admin_settings` | Administrateur, « Setting » puis « New password » | Titre « Setting New password », bouton « Change » | R26 | `admin/setting-new-password.php:62-91` |
| `admin-parametres-mot-de-passe` | `vide-soumis` | `13_admin_settings` | Cliquer « Change » sans rien saisir | « Please enter your current password. » et « Please enter your new password. » | R26 | `admin/setting-new-password.php:29-42` |
| `admin-parametres-mot-de-passe` | `actuel-incorrect` | `13_admin_settings` | Saisir un mot de passe actuel faux et un nouveau valide | « Incorrect current password. » | R26 | `admin/setting-new-password.php:34-37` |
| `admin-parametres-mot-de-passe` | `succes` | `13_admin_settings` | Saisir le mot de passe actuel comme actuel et comme nouveau | « Your password changed succesfuly. » | R26 | `admin/setting-new-password.php:74` |
| `bannissement` | `succes` | `14_user_ban` | Administrateur, lien « Ban user » d'une annonce déposée par un membre, puis confirmer | « The user has been banned succesfuly. » | R27 | `templates/user-ban.php:4-8` |
| `bannissement` | `inexistant` | `14_user_ban` | Administrateur, ouvrir le bannissement d'un identifiant inconnu | « User not exists. » | R27 | `templates/user-ban.php:9-13` |
| `admin-bannis-liste` | `defaut` | `15_admin_ban_list` | Administrateur, entrée « User_ban » du menu, au moins un banni | Colonnes « Id » à « Active », « Operations », lien « Delete » | R29 | `admin/user_ban-list.php:50-84` |
| `admin-bannis-liste` | `vide` | `15_admin_ban_list` | Ouvrir la liste quand aucun bannissement n'existe | « No records. » | R29 | `admin/user_ban-list.php:64` |
| `admin-bannis-creation` | `defaut` | `15_admin_ban_list` | Entrée « Create » (ou « Edit ») du groupe « User_ban » | « You can ban user on the frontend. » | R30 | `admin/user_ban-create.php:29`, `admin/user_ban-edit.php:29` |

## Scénarios et règles d'acceptation

### `01_user_registration` — Inscription

**SC-01_user_registration-01** — S'inscrire
- **Acteur** : `ACT-visitor`
- **Déclencheur** : lien « Registration » de la colonne de droite, puis bouton « Register »
- **Préconditions** : non connecté ; adresse et identifiant libres ; adresse et IP non bannies
- **Étapes** : le visiteur saisit son e-mail, un identifiant, un mot de passe, laisse cochée l'acceptation des conditions et envoie.
- **Résultat attendu** : « Your registration has been successful! We have sent an email with the details of how you can activate your account. »
- **Postconditions** : un compte inactif existe avec ce mot de passe en clair ; l'e-mail « Registration » est envoyé avec le lien d'activation, l'identifiant et le mot de passe.
- **Variantes et erreurs** : SC-01_user_registration-02 à -04.
- **Source** : `user-registration.php:14-113`, `templates/user-registration.php:4-19`

- `RA-01_user_registration-01` — Étant donné un visiteur et une adresse libre, quand il s'inscrit avec un identifiant libre et un mot de passe de 3 à 10 caractères, alors « Your registration has been successful! » s'affiche et un compte est créé avec `active = 0` et un code d'activation de 32 caractères — *observé*
- `RA-01_user_registration-02` — Étant donné une inscription réussie, quand la page s'affiche, alors elle montre aussi le texte de l'e-mail envoyé, lien d'activation et mot de passe compris (D7) — *à confirmer*
- `RA-01_user_registration-03` — Étant donné une inscription réussie, quand le compte est créé, alors son nom est l'identifiant avec une majuscule initiale — *observé*
- `RA-01_user_registration-04` — Étant donné un identifiant de plus de 10 caractères, quand l'inscription réussit, alors l'identifiant est enregistré tronqué à 10 caractères sans message (D14) — *à confirmer*

**SC-01_user_registration-02** — Saisie incorrecte ou déjà enregistrée
- **Acteur** : `ACT-visitor`
- **Déclencheur** : bouton « Register »
- **Préconditions** : non connecté
- **Étapes** : le visiteur envoie un formulaire incomplet, mal formé, ou avec une adresse ou un identifiant déjà pris.
- **Résultat attendu** : panneau « Please correct the following errors » avec les messages ; formulaire pré-rempli, mot de passe compris.
- **Postconditions** : aucun compte créé.
- **Variantes et erreurs** : l'unicité de l'identifiant n'est vérifiée que si l'adresse est libre.
- **Source** : `user-registration.php:24-80`, `templates/user-registration.php:10-18`, `templates/forms/user-registration-form.php:12-30`

- `RA-01_user_registration-05` — Étant donné un formulaire vide sans les conditions acceptées, quand il est envoyé, alors « Please enter your email. », « Please enter your username. », « Please enter your password. » et « You should agree with the Terms and Conditions. » s'affichent ensemble — *observé*
- `RA-01_user_registration-06` — Étant donné une adresse mal formée, quand le formulaire est envoyé, alors « Incorrect email format. » s'affiche — *observé*
- `RA-01_user_registration-07` — Étant donné une adresse valide en `.info`, quand le formulaire est envoyé, alors « Incorrect email format. » s'affiche (D16) — *à confirmer*
- `RA-01_user_registration-08` — Étant donné un mot de passe de 2 ou de 11 caractères, quand le formulaire est envoyé, alors « The password must be 3-10 character. » s'affiche — *observé*
- `RA-01_user_registration-09` — Étant donné l'adresse d'un compte existant, quand le formulaire valide est envoyé, alors « This email has already registered in our system. » s'affiche — *observé*
- `RA-01_user_registration-10` — Étant donné une adresse libre et l'identifiant d'un compte existant, quand le formulaire valide est envoyé, alors « This username has already registered in our system. » s'affiche et aucun compte n'est créé — *observé*

**SC-01_user_registration-03** — Inscription d'un banni
- **Acteur** : `ACT-visitor`
- **Déclencheur** : bouton « Register »
- **Préconditions** : l'adresse saisie figure dans la liste des bannis (l'IP du visiteur seule ne suffit pas, D32)
- **Étapes** : le visiteur remplit correctement le formulaire et l'envoie.
- **Résultat attendu** : le même message de succès qu'une inscription réussie.
- **Postconditions** : aucun compte, aucun e-mail.
- **Variantes et erreurs** : adresse libre depuis l'IP d'un banni → inscription normale, lien d'activation et compte compris (D32).
- **Source** : `user-registration.php:84-86`, `templates/user-registration.php:5-9`, `db-install.sql:215`, `db-install.sql:251`

- `RA-01_user_registration-11` — Étant donné une adresse e-mail bannie, quand le visiteur s'inscrit correctement, alors « Your registration has been successful! » s'affiche sans le texte de l'e-mail et aucun compte n'est créé (D6) — *à confirmer*
- `RA-01_user_registration-13` — Étant donné une adresse libre et l'IP d'un banni, quand le visiteur s'inscrit correctement, alors l'inscription aboutit comme toute autre, texte de l'e-mail et compte compris : le bannissement par IP ne correspond jamais (D32) — *à confirmer*

**SC-01_user_registration-04** — Inscription par un membre déjà connecté
- **Acteur** : `ACT-member`
- **Déclencheur** : envoi direct du formulaire d'inscription
- **Préconditions** : connecté
- **Étapes** : le membre poste le formulaire d'inscription.
- **Résultat attendu** : redirection vers l'accueil.
- **Postconditions** : un compte est néanmoins créé.
- **Variantes et erreurs** : aucune.
- **Source** : `user-registration.php:12-113`

- `RA-01_user_registration-12` — Étant donné un membre connecté, quand il poste une inscription valide, alors il est redirigé vers l'accueil mais le compte est créé (D11) — *à confirmer*

### `02_account_activation` — Activation du compte

**SC-02_account_activation-01** — Activer son compte
- **Acteur** : `ACT-visitor`
- **Déclencheur** : clic sur le lien de l'e-mail « Registration »
- **Préconditions** : un compte porte cet identifiant et ce code
- **Étapes** : l'internaute ouvre `user-registration.php?id=<id>&code=<code>`.
- **Résultat attendu** : « Your account has been succesfuly activated! Now you can log in to the system! »
- **Postconditions** : `active = 1` ; le compte apparaît sur sa fiche publique.
- **Variantes et erreurs** : code faux → « Incorrect activation data! ».
- **Source** : `user-registration.php:118-134`, `templates/user-registration.php:20-37`

- `RA-02_account_activation-01` — Étant donné un compte inactif, quand son lien d'activation est ouvert, alors « Your account has been succesfuly activated! » s'affiche et le compte passe actif — *observé*
- `RA-02_account_activation-02` — Étant donné un code qui ne correspond pas à l'identifiant, quand le lien est ouvert, alors « Incorrect activation data! » s'affiche et rien ne change — *observé*
- `RA-02_account_activation-03` — Étant donné un compte déjà actif, quand son lien est rouvert, alors le succès s'affiche de nouveau (D24) — *à confirmer*
- `RA-02_account_activation-04` — Étant donné un compte au code vide en base, quand `user-registration.php?id=0&code=` est ouvert, alors le succès s'affiche sans qu'aucun compte ne change (D24) — *à confirmer*

### `03_user_login` — Connexion au site

**SC-03_user_login-01** — Se connecter puis se déconnecter
- **Acteur** : `ACT-member`
- **Déclencheur** : bouton « Login » de la colonne de droite ; lien « Logout »
- **Préconditions** : un compte existe avec cet identifiant et ce mot de passe
- **Étapes** : le membre saisit identifiant et mot de passe, envoie ; plus tard, il clique « Logout ».
- **Résultat attendu** : retour sur la page d'origine, colonne « Welcome » avec son identifiant ; après « Logout », retour sur la page d'origine avec le formulaire de connexion.
- **Postconditions** : session ouverte avec le profil, puis détruite.
- **Variantes et erreurs** : SC-03_user_login-02.
- **Source** : `user-login.php:12-38`, `admin/include/db-user.php:97-117`, `templates/layout/page-right.php:5-73`

- `RA-03_user_login-01` — Étant donné un compte existant, quand le membre se connecte depuis une page, alors il revient sur cette page et la colonne affiche « Welcome », son identifiant, « Profile », « New password » et « Logout » — *observé*
- `RA-03_user_login-02` — Étant donné un membre connecté, quand il clique « Logout », alors la session est détruite et il revient sur sa page avec le formulaire de connexion — *observé*
- `RA-03_user_login-03` — Étant donné un compte jamais activé, quand il se connecte, alors la connexion réussit et il accède à son profil (D9) — *à confirmer*

**SC-03_user_login-02** — Connexion refusée
- **Acteur** : `ACT-visitor`
- **Déclencheur** : bouton « Login »
- **Préconditions** : non connecté
- **Étapes** : le visiteur envoie des champs vides ou un couple inconnu.
- **Résultat attendu** : retour sur la page avec, sous le formulaire, les messages d'erreur.
- **Postconditions** : erreurs mémorisées en session jusqu'à la prochaine tentative.
- **Variantes et erreurs** : connexion par e-mail refusée.
- **Source** : `user-login.php:18-33`, `templates/layout/page-right.php:29-45`

- `RA-03_user_login-04` — Étant donné des champs vides, quand le visiteur clique « Login », alors « Please enter your username or email. » et « Please enter your password. » s'affichent sur la page suivante — *observé*
- `RA-03_user_login-05` — Étant donné un couple inconnu, quand le visiteur clique « Login », alors seul « Incorrect username/email or password. » s'affiche, les erreurs précédentes ayant été effacées — *observé*
- `RA-03_user_login-06` — Étant donné l'adresse e-mail d'un compte et son mot de passe, quand le visiteur se connecte avec l'adresse, alors « Incorrect username/email or password. » s'affiche (D10) — *à confirmer*
- `RA-03_user_login-07` — Étant donné une connexion échouée, quand le visiteur ouvre une autre page, alors le message d'erreur y est toujours affiché (D25) — *à confirmer*

### `04_admin_login` — Connexion à l'administration

**SC-04_admin_login-01** — Se connecter à l'administration
- **Acteur** : `ACT-admin`
- **Déclencheur** : bouton « Login » de `admin/index.php` ; lien « Logout » de l'en-tête
- **Préconditions** : compte n° 1
- **Étapes** : l'administrateur saisit identifiant et mot de passe et envoie ; plus tard il clique « Logout ».
- **Résultat attendu** : tableau de bord avec « Welcome: » suivi de son identifiant et le menu ; après « Logout », formulaire de connexion.
- **Postconditions** : session ouverte puis détruite.
- **Variantes et erreurs** : champs vides, couple inconnu, compte membre.
- **Source** : `admin/index.php:14-98`, `admin/page-header.php:31-35`

- `RA-04_admin_login-01` — Étant donné le compte n° 1, quand il se connecte, alors il est redirigé vers `index.php` qui affiche « Welcome: », son identifiant, « Logout » et le menu — *observé*
- `RA-04_admin_login-02` — Étant donné des champs vides, quand « Login » est cliqué, alors « Please enter your username or email. » et « Please enter your password. » s'affichent — *observé*
- `RA-04_admin_login-03` — Étant donné un couple inconnu, quand « Login » est cliqué, alors « Incorrect username or password. » s'affiche — *observé*
- `RA-04_admin_login-04` — Étant donné un membre connecté, quand il ouvre l'administration, alors il ne voit ni formulaire, ni menu, ni « Welcome: » (D29) — *à confirmer*
- `RA-04_admin_login-05` — Étant donné l'administrateur connecté, quand il ouvre `index.php?logout`, alors la session est détruite et les écrans d'administration le redirigent vers la connexion — *observé*

### `05_lost_password` — Rappel du mot de passe

**SC-05_lost_password-01** — Recevoir son mot de passe
- **Acteur** : `ACT-visitor`
- **Déclencheur** : lien « Lost password », puis « Send »
- **Préconditions** : non connecté ; un compte porte l'adresse saisie
- **Étapes** : le visiteur saisit son adresse et envoie.
- **Résultat attendu** : « Your password has been sent to your email address. »
- **Postconditions** : e-mail « Password reminder » avec identifiant et mot de passe en clair.
- **Variantes et erreurs** : adresse vide, mal formée, inconnue.
- **Source** : `user-lost-password.php:14-53`, `templates/user-lost-password.php:4-21`

- `RA-05_lost_password-01` — Étant donné l'adresse d'un compte, quand le visiteur demande le rappel, alors « Your password has been sent to your email address. » s'affiche — *observé*
- `RA-05_lost_password-02` — Étant donné un rappel envoyé, quand l'e-mail arrive, alors il contient l'identifiant et le mot de passe en clair (D8) — *à confirmer*
- `RA-05_lost_password-03` — Étant donné une adresse vide, quand « Send » est cliqué, alors « Pleas enter your email » s'affiche — *observé*
- `RA-05_lost_password-04` — Étant donné une adresse mal formée, quand « Send » est cliqué, alors « Your email is formated incorrectly. » s'affiche — *observé*
- `RA-05_lost_password-05` — Étant donné une adresse inconnue, quand « Send » est cliqué, alors « Your email has not been registered in our system. » s'affiche (D30) — *à confirmer*
- `RA-05_lost_password-06` — Étant donné un membre connecté, quand il ouvre la page de rappel, alors il est redirigé vers l'accueil — *observé*

### `06_admin_lost_password` — Rappel du mot de passe administrateur

**SC-06_admin_lost_password-01** — Demander le rappel de l'administrateur
- **Acteur** : `ACT-visitor`
- **Déclencheur** : lien « Lost password » de la connexion de l'administration, puis « Send »
- **Préconditions** : non connecté
- **Étapes** : l'internaute saisit une adresse et envoie.
- **Résultat attendu** : succès si c'est l'adresse du n° 1, « Incorrect email. » sinon.
- **Postconditions** : e-mail « Password reminder » envoyé à l'adresse du n° 1, sans identifiant ni mot de passe.
- **Variantes et erreurs** : adresse vide ou mal formée ; internaute connecté redirigé.
- **Source** : `admin/user-lost-password.php:15-89`

- `RA-06_admin_lost_password-01` — Étant donné l'adresse du compte n° 1, quand elle est envoyée, alors « Your password has been sent to your email address. » s'affiche et l'e-mail part sans identifiant ni mot de passe (D22) — *à confirmer*
- `RA-06_admin_lost_password-02` — Étant donné une autre adresse valide, quand elle est envoyée, alors « Incorrect email. » s'affiche — *observé*
- `RA-06_admin_lost_password-03` — Étant donné une adresse vide, quand « Send » est cliqué, alors « Please enter your email » s'affiche — *observé*
- `RA-06_admin_lost_password-04` — Étant donné une adresse mal formée, quand « Send » est cliqué, alors « Your email is formated incorrectly. » s'affiche — *observé*
- `RA-06_admin_lost_password-05` — Étant donné un internaute connecté, quand il ouvre le rappel de l'administration, alors il est redirigé vers `index.php` — *observé*

### `07_user_profile` — Profil du membre

**SC-07_user_profile-01** — Modifier son profil
- **Acteur** : `ACT-member`
- **Déclencheur** : lien « Profile », puis « Modify »
- **Préconditions** : connecté
- **Étapes** : le membre modifie nom, téléphone, ville, site web, région, catégorie et envoie.
- **Résultat attendu** : « Your profile data has been succesfuly updated! », formulaire avec les nouvelles valeurs.
- **Postconditions** : ligne `user` et session mises à jour ; e-mail et identifiant inchangés.
- **Variantes et erreurs** : nom vide, adresse web invalide, « Reset ».
- **Source** : `user-profile.php:14-62`, `templates/user-profile.php:4-27`

- `RA-07_user_profile-01` — Étant donné un membre connecté, quand il saisit un nom et envoie, alors « Your profile data has been succesfuly updated! » s'affiche et le nom est enregistré — *observé*
- `RA-07_user_profile-02` — Étant donné un nom vide, quand il envoie, alors « Please enter your name. » s'affiche — *observé*
- `RA-07_user_profile-03` — Étant donné une adresse web `example.com`, quand le profil est enregistré, alors elle est stockée `http://example.com` — *observé*
- `RA-07_user_profile-04` — Étant donné une adresse web `https://example.com`, quand il envoie, alors « The format of webpage is incorrect. » s'affiche (D15) — *à confirmer*
- `RA-07_user_profile-05` — Étant donné le formulaire de profil, quand il s'affiche, alors l'e-mail et l'identifiant sont présentés désactivés et ne sont jamais enregistrés — *observé*
- `RA-07_user_profile-06` — Étant donné un membre qui clique « Reset » et confirme, quand la page revient, alors aucun message ne s'affiche et rien n'est enregistré — *observé*
- `RA-07_user_profile-07` — Étant donné un visiteur non connecté, quand il poste le formulaire de profil, alors la réponse redirige vers l'accueil mais porte « Your profile data has been succesfuly updated! » (D11) — *à confirmer*

### `08_user_new_password` — Changement de mot de passe

**SC-08_user_new_password-01** — Changer son mot de passe
- **Acteur** : `ACT-member`
- **Déclencheur** : lien « New password », puis « Change »
- **Préconditions** : connecté
- **Étapes** : le membre saisit son mot de passe actuel et le nouveau, et envoie.
- **Résultat attendu** : « Your password has been succesfuly changed! »
- **Postconditions** : nouveau mot de passe en clair en base.
- **Variantes et erreurs** : champs vides, actuel faux, nouveau hors de 3 à 10 caractères.
- **Source** : `user-new-password.php:14-42`, `templates/user-new-password.php:4-20`

- `RA-08_user_new_password-01` — Étant donné le bon mot de passe actuel et un nouveau de 3 à 10 caractères, quand il envoie, alors « Your password has been succesfuly changed! » s'affiche et le nouveau mot de passe est enregistré — *observé*
- `RA-08_user_new_password-02` — Étant donné deux champs vides, quand il envoie, alors « Please enter your current password. » et « Please enter your new password. » s'affichent — *observé*
- `RA-08_user_new_password-03` — Étant donné un mot de passe actuel faux, quand il envoie, alors « Incorrect current password. » s'affiche — *observé*
- `RA-08_user_new_password-04` — Étant donné un nouveau mot de passe de 2 caractères, quand il envoie, alors « The new password has to be 3-10 character. » s'affiche — *observé*
- `RA-08_user_new_password-05` — Étant donné un visiteur non connecté qui donne comme mot de passe actuel celui du dernier compte créé, quand il poste le formulaire, alors la réponse porte « Your password has been succesfuly changed! » sans rien modifier (D11) — *à confirmer*

### `09_user_public_view` — Fiche publique d'un membre

**SC-09_user_public_view-01** — Consulter la fiche d'un membre
- **Acteur** : `ACT-visitor` (tous les acteurs)
- **Déclencheur** : lien du nom de l'annonceur sur une annonce, ou d'un auteur d'avis
- **Préconditions** : aucune
- **Étapes** : l'internaute ouvre `user-view.php?id=<id>`.
- **Résultat attendu** : « Profile page of », l'identifiant, les champs renseignés, « Review this user », « User's ads », puis les avis.
- **Postconditions** : aucune.
- **Variantes et erreurs** : compte inconnu ou inactif → « The requested user is inactive or not exist. ».
- **Source** : `user-view.php:12-21`, `templates/user-view.php:7-73`

- `RA-09_user_public_view-01` — Étant donné un compte actif, quand sa fiche est ouverte, alors « Profile page of », son identifiant, « Member since », « Review this user » et « User's ads » s'affichent — *observé*
- `RA-09_user_public_view-02` — Étant donné un identifiant inconnu ou un compte inactif, quand la fiche est ouverte, alors « The requested user is inactive or not exist. » s'affiche — *observé*
- `RA-09_user_public_view-03` — Étant donné la page ouverte sans identifiant, quand elle s'affiche, alors elle montre la fiche du dernier compte créé (D12) — *à confirmer*
- `RA-09_user_public_view-04` — Étant donné la fiche d'un membre, quand elle s'affiche, alors l'adresse e-mail du membre figure dans le lien « User's ads » (D13) — *à confirmer*

### `10_admin_user_list` — Liste et suppression des comptes

**SC-10_admin_user_list-01** — Lister et supprimer des comptes
- **Acteur** : `ACT-admin`
- **Déclencheur** : entrée « User » du menu ; lien « Delete » puis confirmation
- **Préconditions** : connecté en n° 1
- **Étapes** : l'administrateur ouvre la liste, puis supprime un compte.
- **Résultat attendu** : tableau des comptes sauf le sien ; après suppression, la liste sans la ligne, sans message.
- **Postconditions** : la ligne `user` est supprimée, ses annonces et contributions restent.
- **Variantes et erreurs** : non-administrateur redirigé ; `d=1` ignoré.
- **Source** : `admin/user-list.php:15-85`

- `RA-10_admin_user_list-01` — Étant donné l'administrateur, quand il ouvre la liste, alors les colonnes Id, Name, Username, Email, Created, Active, Operations s'affichent avec les liens Edit et Delete, sans la ligne du compte n° 1 — *observé*
- `RA-10_admin_user_list-02` — Étant donné un visiteur ou un membre, quand il ouvre la liste, alors il est redirigé vers la connexion de l'administration — *observé*
- `RA-10_admin_user_list-03` — Étant donné un compte, quand l'administrateur le supprime, alors seule la ligne du compte disparaît ; ses annonces et contributions restent et son adresse n'est pas bannie (D21) — *à confirmer*
- `RA-10_admin_user_list-04` — Étant donné `d=1`, quand le lien de suppression est ouvert, alors le compte n° 1 n'est pas supprimé — *observé*

### `11_admin_user_create` — Création d'un compte par l'administrateur

**SC-11_admin_user_create-01** — Créer un compte
- **Acteur** : `ACT-admin`
- **Déclencheur** : entrée « Create » du groupe « User », puis « Create »
- **Préconditions** : connecté en n° 1
- **Étapes** : l'administrateur remplit nom, identifiant, e-mail, mot de passe et les autres champs, puis envoie.
- **Résultat attendu** (intention) : « User created succesfuly. ( id: N ) ».
- **Postconditions** : aucune, le contrôle d'unicité refusant toute saisie.
- **Variantes et erreurs** : champs obligatoires manquants.
- **Source** : `admin/user-create.php:20-161`

- `RA-11_admin_user_create-01` — Étant donné un identifiant et une adresse libres, quand l'administrateur envoie un formulaire valide, alors « This username has already registered in our system. » et « This email has already registered in our system. » s'affichent et aucun compte n'est créé (D1) — *à confirmer*
- `RA-11_admin_user_create-02` — Étant donné un formulaire vide, quand il est envoyé, alors « Please enter your name. », « Please enter your username. », « Please enter your email. » et « Please enter your password. » s'affichent — *observé*
- `RA-11_admin_user_create-03` — Étant donné un visiteur ou un membre, quand il ouvre la création, alors il est redirigé — *observé*

### `12_admin_user_edit` — Modification d'un compte par l'administrateur

**SC-12_admin_user_edit-01** — Modifier un compte
- **Acteur** : `ACT-admin`
- **Déclencheur** : lien « Edit » de la liste, puis « Modify »
- **Préconditions** : connecté en n° 1 ; compte d'identifiant ≥ 2
- **Étapes** : l'administrateur modifie nom, coordonnées, état actif, coche éventuellement « Send activation email », et envoie.
- **Résultat attendu** : « User modified succesfuly. »
- **Postconditions** : ligne mise à jour ; e-mail d'inscription renvoyé si demandé.
- **Variantes et erreurs** : nom vide, adresse web invalide, identifiant inconnu, identifiant < 2.
- **Source** : `admin/user-edit.php:15-246`

- `RA-12_admin_user_edit-01` — Étant donné un compte, quand l'administrateur change le nom, coche « Active » et envoie, alors « User modified succesfuly. » s'affiche et le compte est actif avec ce nom — *observé*
- `RA-12_admin_user_edit-02` — Étant donné un compte actif, quand l'administrateur décoche « Active » et envoie, alors le compte devient inactif — *observé*
- `RA-12_admin_user_edit-03` — Étant donné un nom vide, quand il envoie, alors « Please enter your name. » s'affiche — *observé*
- `RA-12_admin_user_edit-04` — Étant donné une adresse web `https://…`, quand il envoie, alors « The format of webpage is incorrect. » s'affiche (D15) — *à confirmer*
- `RA-12_admin_user_edit-05` — Étant donné l'identifiant 1 ou aucun identifiant, quand l'édition est ouverte, alors l'administrateur est renvoyé au tableau de bord sans message (D19) — *à confirmer*
- `RA-12_admin_user_edit-06` — Étant donné un identifiant inconnu, quand l'édition est ouverte, alors seul le champ « Id » s'affiche, sans message d'erreur (D18) — *à confirmer*
- `RA-12_admin_user_edit-07` — Étant donné « Send activation email » cochée, quand la modification est enregistrée, alors l'e-mail d'inscription est renvoyé avec le mot de passe du compte (D8) — *à confirmer*
- `RA-12_admin_user_edit-08` — Étant donné un nom enregistré contenant une apostrophe suivie d'attributs, quand l'édition est ouverte, alors ces attributs apparaissent tels quels dans le champ du nom (D28) — *à confirmer*
- `RA-12_admin_user_edit-09` — Étant donné un visiteur ou un membre, quand il ouvre l'édition, alors il est redirigé — *observé*

### `13_admin_settings` — Profil et mot de passe de l'administrateur

**SC-13_admin_settings-01** — Modifier son profil d'administrateur
- **Acteur** : `ACT-admin`
- **Déclencheur** : « Setting » puis « Profile », bouton « Modify »
- **Préconditions** : connecté en n° 1
- **Étapes** : l'administrateur modifie ses champs, identifiant et e-mail compris, et envoie.
- **Résultat attendu** : « Admin profile modified succesfuly. »
- **Postconditions** : ligne n° 1 mise à jour, session inchangée.
- **Variantes et erreurs** : champs obligatoires vides ; identifiant ou e-mail pris par un autre compte.
- **Source** : `admin/setting-profile.php:14-155`

- `RA-13_admin_settings-01` — Étant donné des champs valides et libres, quand l'administrateur envoie, alors « Admin profile modified succesfuly. » s'affiche et le compte n° 1 est mis à jour — *observé*
- `RA-13_admin_settings-02` — Étant donné nom, identifiant et e-mail vides, quand il envoie, alors « Please enter your name. », « Please enter your username. » et « Please enter your email. » s'affichent — *observé*
- `RA-13_admin_settings-03` — Étant donné l'adresse d'un autre compte, quand il envoie, alors « This email has already registered in the system. » s'affiche — *observé*
- `RA-13_admin_settings-04` — Étant donné un profil modifié, quand la page suivante s'affiche, alors l'en-tête garde l'ancien identifiant et la région n'est pas présélectionnée (D23) — *à confirmer*

**SC-13_admin_settings-02** — Changer son mot de passe d'administrateur
- **Acteur** : `ACT-admin`
- **Déclencheur** : « Setting » puis « New password », bouton « Change »
- **Préconditions** : connecté en n° 1
- **Étapes** : l'administrateur saisit l'actuel et le nouveau.
- **Résultat attendu** : « Your password changed succesfuly. »
- **Postconditions** : mot de passe du n° 1 remplacé, en clair.
- **Variantes et erreurs** : vides, actuel faux, nouveau hors de 3 à 10.
- **Source** : `admin/setting-new-password.php:14-74`

- `RA-13_admin_settings-05` — Étant donné le bon mot de passe actuel et un nouveau valide, quand il envoie, alors « Your password changed succesfuly. » s'affiche — *observé*
- `RA-13_admin_settings-06` — Étant donné deux champs vides, quand il envoie, alors « Please enter your current password. » et « Please enter your new password. » s'affichent — *observé*
- `RA-13_admin_settings-07` — Étant donné un mot de passe actuel faux, quand il envoie, alors « Incorrect current password. » s'affiche — *observé*
- `RA-13_admin_settings-08` — Étant donné un visiteur ou un membre, quand il ouvre l'un de ces écrans, alors il est redirigé — *observé*

### `14_user_ban` — Bannissement d'un membre

**SC-14_user_ban-01** — Bannir un membre
- **Acteur** : `ACT-admin`
- **Déclencheur** : lien « Ban user » d'une annonce, puis confirmation « Are you sure you want to ban this user? »
- **Préconditions** : connecté en n° 1 ; l'annonce a été déposée par un membre connecté
- **Étapes** : l'administrateur ouvre l'annonce, clique « Ban user » et confirme.
- **Résultat attendu** : « The user has been banned succesfuly. »
- **Postconditions** : le compte est copié dans les bannis puis supprimé ; une de ses annonces est supprimée ; son adresse ne peut plus s'inscrire ni déposer (son IP, si : D32).
- **Variantes et erreurs** : compte inexistant → « User not exists. » ; non-administrateur redirigé.
- **Source** : `user-ban.php:12-30`, `templates/user-ban.php:4-14`, `templates/ad.php:106-107`

- `RA-14_user_ban-01` — Étant donné un membre, quand l'administrateur le bannit, alors « The user has been banned succesfuly. » s'affiche, le compte est copié dans les bannis avec son identifiant et supprimé — *observé*
- `RA-14_user_ban-02` — Étant donné un membre ayant déposé deux annonces en étant connecté, quand il est banni, alors une seule de ses annonces est supprimée (D2) — *à confirmer*
- `RA-14_user_ban-03` — Étant donné un identifiant inconnu, quand le bannissement est ouvert, alors « User not exists. » s'affiche — *observé*
- `RA-14_user_ban-04` — Étant donné un visiteur ou un membre, quand il ouvre `user-ban.php`, alors il est redirigé et rien n'est supprimé — *observé*
- `RA-14_user_ban-05` — Étant donné un membre banni encore connecté, quand il ouvre son profil, alors la page s'affiche comme avant (D5) — *à confirmer*
- `RA-14_user_ban-06` — Étant donné l'administrateur, quand il ouvre `user-ban.php?id=1`, alors son propre compte est banni et supprimé (D3) — *à confirmer*
- `RA-14_user_ban-07` — Étant donné une page d'annonce, quand elle est affichée au compte n° 1, alors elle porte le lien « Ban user », absent pour tout autre internaute — *observé*

### `15_admin_ban_list` — Liste des bannis

**SC-15_admin_ban_list-01** — Lever un bannissement
- **Acteur** : `ACT-admin`
- **Déclencheur** : entrée « User_ban » du menu ; lien « Delete » puis confirmation
- **Préconditions** : connecté en n° 1 ; au moins un banni
- **Étapes** : l'administrateur ouvre la liste et supprime une ligne.
- **Résultat attendu** : la liste sans la ligne, sans message.
- **Postconditions** : l'adresse peut de nouveau s'inscrire et déposer ; le compte supprimé n'est pas restauré.
- **Variantes et erreurs** : écrans « Create » et « Edit » sans formulaire.
- **Source** : `admin/user_ban-list.php:15-84`, `admin/user_ban-create.php:29`

- `RA-15_admin_ban_list-01` — Étant donné un banni, quand l'administrateur ouvre la liste, alors la ligne s'affiche avec son e-mail et un lien « Delete » — *observé*
- `RA-15_admin_ban_list-02` — Étant donné un banni, quand l'administrateur supprime sa ligne, alors elle disparaît et une inscription avec la même adresse e-mail aboutit de nouveau — *observé*
- `RA-15_admin_ban_list-03` — Étant donné l'administrateur, quand il ouvre « Create » ou « Edit » du groupe « User_ban », alors seul « You can ban user on the frontend. » s'affiche — *observé*
- `RA-15_admin_ban_list-04` — Étant donné un membre, quand il ouvre la liste des bannis, alors il est redirigé — *observé*
- `RA-15_admin_ban_list-05` — Étant donné un bannissement du compte n° 1, quand la liste s'affiche, alors il n'y figure pas et ne peut pas être levé (D20) — *à confirmer*

### Synthèse

| Feature | Scénarios | Règles | Dont à confirmer |
|---|---|---|---|
| `01_user_registration` | 4 | 13 | 6 |
| `02_account_activation` | 1 | 4 | 2 |
| `03_user_login` | 2 | 7 | 3 |
| `04_admin_login` | 1 | 5 | 1 |
| `05_lost_password` | 1 | 6 | 2 |
| `06_admin_lost_password` | 1 | 5 | 1 |
| `07_user_profile` | 1 | 7 | 2 |
| `08_user_new_password` | 1 | 5 | 1 |
| `09_user_public_view` | 1 | 4 | 2 |
| `10_admin_user_list` | 1 | 4 | 1 |
| `11_admin_user_create` | 1 | 3 | 1 |
| `12_admin_user_edit` | 1 | 9 | 5 |
| `13_admin_settings` | 2 | 8 | 1 |
| `14_user_ban` | 1 | 7 | 3 |
| `15_admin_ban_list` | 1 | 5 | 1 |
| **Total** | 20 | 92 | 32 |

## Effets de bord et entrées-sorties

### Lectures en base

| Table | Opération | Déclencheur | Source |
|---|---|---|---|
| `user` | `SELECT id, name, username, … FROM user WHERE 1=1 AND email='<email>' ORDER BY id DESC LIMIT 1` (puis même requête sur `username`) | Inscription valide ; rappel de mot de passe | `user-registration.php:56`, `user-registration.php:70`, `user-lost-password.php:33`, `admin/include/db-table.php:112-136` |
| `user_ban` | `SELECT id FROM user_ban WHERE 1=1 AND (email='<email>' OR ipaddr='<ip>') LIMIT 1` | Inscription valide | `user-registration.php:86`, `admin/include/db-table.php:198-218` |
| `user` | `SELECT id FROM user WHERE 1=1 AND code='<code>' AND id='<id>' LIMIT 1` | Ouverture du lien d'activation | `user-registration.php:126` |
| `user` | `SELECT … FROM user WHERE 1=1 AND username='<u>' AND password='<p>' ORDER BY id DESC LIMIT 1` | Connexion (site et administration) | `admin/include/db-user.php:99` |
| `user` | `SELECT … WHERE id='<session>' LIMIT 1` (`get_password`, sans filtre pour un visiteur) | Changement de mot de passe | `admin/include/db-user.php:135-140` |
| `user` | `SELECT id FROM user WHERE 1=1 AND active  ='1' AND id='<id>' LIMIT 1` puis lecture de la ligne | Fiche publique | `user-view.php:14-18` |
| `user` | `SELECT COUNT(id) FROM user WHERE 1=1` puis `… WHERE 1=1 AND id>1 ORDER BY id DESC LIMIT <offset>, 10` | Liste d'administration | `admin/user-list.php:27`, `admin/user-list.php:34` |
| `user` | `SELECT id FROM user WHERE 1=1 AND id='1' LIMIT 1` (contrôle d'unicité faussé) | Création par l'administrateur | `admin/user-create.php:87`, `admin/user-create.php:92` |
| `user` | `SELECT id FROM user WHERE … id='<id>'` puis lecture de la ligne | Édition, bannissement | `admin/user-edit.php:22-28`, `user-ban.php:19-23` |
| `user` | Ligne n° 1 ; `… AND username='<u>' AND id > 1` et `… AND email='<e>' AND id > 1` | Rappel administrateur, paramètres | `admin/user-lost-password.php:39`, `admin/setting-profile.php:21`, `admin/setting-profile.php:92`, `admin/setting-profile.php:104`, `admin/setting-new-password.php:19` |
| `user_ban` | `SELECT COUNT(id) FROM user_ban` puis page `id>1` | Liste des bannis | `admin/user_ban-list.php:27-34` |
| `static-content` | `SELECT … WHERE slug='user-registration-email'` / `'user-lost-pasword-email'` LIMIT 1 | Inscription, rappel, renvoi par l'administrateur | `user-registration.php:110`, `user-lost-password.php:49`, `admin/user-lost-password.php:49`, `admin/user-edit.php:108`, `admin/include/db-static-content.php:43-46` |
| base entière | `SHOW TABLES` (groupes « User » et « User_ban » du menu) | Chaque page | `admin/include/db-user.php:70-79` |

### Écritures en base

| Table | Opération | Conditions | Source |
|---|---|---|---|
| `user` | `INSERT INTO user (id, email, username, password, name, active, createdon, ipaddr, code) VALUES ('', …, '0', …)` | Inscription valide, adresse non bannie (l'IP ne bloque jamais, D32) ; aussi pour un membre connecté (D11) | `user-registration.php:93-103`, `admin/include/db-table.php:54-83` |
| `user` | `UPDATE user SET active='1' WHERE id=<id>` | Lien d'activation valide (`WHERE id=0` sans effet, D24) | `user-registration.php:133` |
| `user` | `UPDATE user SET name, telephone, city, region, category, webpage WHERE id=<session>` | Profil valide (`WHERE id=0` pour un visiteur) | `user-profile.php:52-61`, `admin/include/db-user.php:150-155` |
| `user` | `UPDATE user SET password='<nouveau>' WHERE id=<session>` | Changement de mot de passe valide | `user-new-password.php:42` |
| `user` | `UPDATE user SET name, telephone, city, region, category, webpage, active WHERE id=<id>` | Édition valide par l'administrateur | `admin/user-edit.php:87-97` |
| `user` | `UPDATE user SET name, username, email, telephone, city, region, category, webpage WHERE id=1` ; `UPDATE user SET password=… WHERE id=1` | Paramètres de l'administrateur | `admin/setting-profile.php:116-127`, `admin/setting-new-password.php:49` |
| `user` | `INSERT INTO user …` | Création par l'administrateur (jamais atteinte, D1) | `admin/user-create.php:104-119` |
| `user` | `DELETE FROM user WHERE 1=1 AND id='<id>' LIMIT 1` | Suppression par l'administrateur (`d` > 1) ; bannissement | `admin/user-list.php:23`, `user-ban.php:29` |
| `user_ban` | `INSERT INTO user_ban (id, name, username, email, …, ipaddr) VALUES ('<id>', …)` | Bannissement d'un compte existant | `user-ban.php:25` |
| `ad` | `DELETE FROM ad WHERE 1=1 AND user_id='<id>' LIMIT 1` | Bannissement (D2) | `user-ban.php:27` |
| `user_ban` | `DELETE FROM user_ban WHERE 1=1 AND id='<d>' LIMIT 1` | Levée par l'administrateur (`d` > 1) | `admin/user_ban-list.php:23` |

### Événements émis

| Événement | Charge utile | Déclencheur | Source |
|---|---|---|---|
| E-mail « Registration » | Modèle `user-registration-email` : identifiant, lien `user-registration.php?id=&code=`, mot de passe en clair ; aussi affiché à l'écran (D7) | Inscription valide | `user-registration.php:110-113`, `db-install.sql:190` |
| E-mail « Password reminder » | Modèle `user-lost-pasword-email` : identifiant et mot de passe en clair | Rappel d'un membre | `user-lost-password.php:49-52`, `db-install.sql:191` |
| E-mail « Password reminder » (administration) | Même modèle, identifiant et mot de passe vides (D22) | Rappel de l'administrateur | `admin/user-lost-password.php:49-52` |
| E-mail « Registration » (administration) | Modèle `user-registration-email` avec code et mot de passe du compte | Édition avec « Send activation email » ; création (jamais atteinte) | `admin/user-edit.php:101-112`, `admin/user-create.php:121-133` |

Tous partent de `$noreply` par `mail()`, de façon synchrone, sans contrôle d'échec ; ils relèvent de `06_mailing` (relus, non testés : e-mails hors de la procédure de test).

### Appels externes

| Cible | Appel | Données transmises | Conditions | Source |
|---|---|---|---|---|
| Serveur SMTP (Mailpit en Docker) | `mail()` | Adresse du membre, objet, texte de l'e-mail (mot de passe en clair) | Inscription, rappels, renvoi par l'administrateur | `user-registration.php:113`, `user-lost-password.php:52`, `admin/user-lost-password.php:52`, `admin/user-edit.php:111` |

### Effets induits sur d'autres modules

| Module | Effet | Source |
|---|---|---|
| `11_ads` | Le bannissement supprime une annonce du membre ; la liste `user_ban` bloque aussi le dépôt d'annonce par e-mail (l'IP ne correspond jamais, D32) ; le lien « Ban user » est porté par la page d'annonce ; les liens de gestion d'une annonce s'affichent selon l'e-mail de session. | `user-ban.php:27`, `ad-placement.php:150`, `templates/ad.php:100-107` |
| `11_ads` | Le dépôt sans compte crée des comptes dans `user` (identifiant de 6 caractères tiré de l'e-mail, sans contrôle d'unicité de l'identifiant), que ce module liste, édite, active et bannit. | `ad-placement.php:191-207` |
| `05_user_reviews`, `07_ad_reviews`, `08_responses`, `09_reports`, `06_favourites` | Leurs actions reposent sur la session ouverte ici (`is_logged_in`, `get_id`) ; supprimer ou bannir un compte laisse leurs lignes orphelines, et la session d'un banni reste valable (D5, D21). | `admin/include/db-user.php:125-177`, `admin/user-list.php:23`, `user-ban.php:29` |
| `05_user_reviews` | La fiche publique inclut le bloc des avis reçus. | `user-view.php:20`, `templates/user-view.php:62` |
| `02_categories`, `03_regions` | Le profil enregistre une catégorie et une région préférées, présélectionnées par les sélecteurs partagés à partir de la session. | `user-profile.php:21-22`, `templates/parts/select-region.php:7`, `templates/parts/select-category.php:7` |
| `01_static_content` | Les modèles `user-registration-email` et `user-lost-pasword-email` font le texte des e-mails. | `user-registration.php:110`, `user-lost-password.php:49` |
| `07_layout` (transverse) | Les tables `user` et `user_ban` font apparaître les groupes « User » et « User_ban » dans le menu ; « Setting » y est ajouté en dur. | `admin/include/db-user.php:75-81` |

## Historique des révisions

| Révision | Date | Ajouts | Corrections |
|---|---|---|---|
| 1 | 2026-11-24 | Première analyse : 15 features (`01_user_registration` à `15_admin_ban_list`), 15 flux, 30 règles, 31 défauts (D1-D31), 32 endpoints, 16 routes, 60 états d'écran, 20 scénarios, 91 règles d'acceptation ; tests écrits sous `verification/10_users/`. | Correction après relecture : D11 (ancien : « un visiteur qui poste le profil voit « Your profile data has been succesfuly updated! » » et « voit le succès s'il le devine ») réécrit en « la réponse 302 porte », non affichée par un navigateur, `user-profile.php:12`, `user-new-password.php:12` ; flux « Modification du profil » étape 1 et endpoint `POST /user-profile.php` (ancien : « 302 avec succès affiché ») alignés. Bannissement par IP inopérant (essai de la session, `db-install.sql:215`, `:251`) : R5 (ancien : « Une inscription dont l'e-mail **ou** l'adresse IP figure dans `user_ban` ne crée rien et n'envoie rien, mais affiche le même message de succès. »), D6 (ancien : « … ; le bannissement par IP refuse ainsi en silence tout internaute qui partage l'adresse du banni. »), RA-01_user_registration-11 (ancien : « Étant donné une IP ou une adresse bannie, … »), R29 (ancien : « … lève le bannissement par e-mail et par IP. »), RA-15_admin_ban_list-02 (ancien : « … une inscription depuis la même IP aboutit de nouveau »), SC-01_user_registration-03, SC-14_user_ban-01, SC-15_admin_ban_list-01, état `inscription-banni`, comportement « Banni ou non », écriture `INSERT INTO user`, effet induit `11_ads`, flux « Inscription » étape 5 corrigés ; ajouts : D32 (`ipaddr` armscii8, IPv6 tronquée), RA-01_user_registration-13, cas limites « Inscription depuis une IP bannie » et « Adresse IPv6 ». D28 étendu (ancienne fin : « … un guillemet fait de même dans le profil. », sources `admin/user-edit.php` et profil seuls) aux formulaires d'inscription, de rappel, de connexion et de rappel de l'administration, de création et de paramètres ; D33 ajouté (mot de passe renvoyé en clair dans le HTML). Tests : T29, T31, T34, T138 visent `category-list.php` (ancien : `index.php`, qui redirige sans corps) ; T127, T128 attendent l'inscription réussie (ancien : succès sans lien, `0`) ; T135, T136 réinscrivent l'adresse bannie levée ; ajoutés T141 à T147. ; correction ciblée de la session après la re-relecture : R5 et D32 — ancienne valeur « ne correspond jamais » sans restriction ; précisé : jamais pour une IPv4 (T141) ni une IPv6 de plus de 20 caractères, IPv6 courte sans point non essayée. Relecture indépendante : 314 relus, 6 corrigés, 0 à confirmer ; tests : 206 prouvés, 0 contredits, 2 non testés (T78, admin-bannis-liste/defaut) ; inventaire : 3 oublis ajoutés, 0 écartés ; Relecture métier du 2026-11-24 : aucune intention ouverte hors défauts ; les 32 règles restées *à confirmer* sont confirmées comme défauts |
