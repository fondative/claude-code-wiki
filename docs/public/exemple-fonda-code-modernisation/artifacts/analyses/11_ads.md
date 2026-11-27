# Analyse du module 11_ads — Annonces

## Table des matières

- [Périmètre et fichiers](#périmètre-et-fichiers)
- [Fonctionnalités](#fonctionnalités)
- [Flux d'exécution interne](#flux-dexécution-interne)
  - [Dépôt d'une annonce](#dépôt-dune-annonce)
  - [Activation par lien](#activation-par-lien)
  - [Liste et recherche](#liste-et-recherche)
  - [Consultation d'une annonce](#consultation-dune-annonce)
  - [Impression](#impression)
  - [Envoi à un ami](#envoi-à-un-ami)
  - [Modification par lien secret](#modification-par-lien-secret)
  - [Prolongation par lien secret](#prolongation-par-lien-secret)
  - [Suppression par lien secret](#suppression-par-lien-secret)
  - [Liste, suppression et sponsoring en administration](#liste-suppression-et-sponsoring-en-administration)
  - [Création en administration](#création-en-administration)
  - [Édition en administration](#édition-en-administration)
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
| `admin/include/db-ad.php` | Classe `Ad` (table `ad`, tri `ORDER BY sponsored DESC, lastmodified DESC`) : `get_one` (rattache le compte par e-mail), `get_all` (filtres non échappés, libellés catégorie et région, chemins d'image, prix formaté), `activate`, `update` (clé `extend` = prolongation). |
| `ad-placement.php` | Contrôleur du dépôt : validation, photo, contrôle des bannis, création de l'annonce, activation immédiate (membre) ou création du compte et e-mails (visiteur), traces de débogage. |
| `templates/ad-placement.php` | Vue du dépôt : panneaux de succès (membre / visiteur) ou d'erreurs, puis le formulaire. |
| `templates/forms/ad-placement-form.php` | Formulaire « Post an Ad » (`#form_ad_placement`, multipart), nom et e-mail en lecture seule pour un membre, case des conditions cochée par défaut. |
| `ad-activation.php` | Contrôleur d'activation : `id` + `code` → `Ad::activate()`. |
| `templates/ad-activation.php` | Vue d'activation : « Your ad has been succesfuly activated. » ou « Incorrect activation data. ». |
| `index.php` | Redirige vers `ad-list.php` en recopiant la chaîne de requête. |
| `ad-list.php` | Contrôleur de la liste : listes prédéfinies (`all`, `fresh`, `expirys`), recherche par préfixe, filtres catégorie, région, prix, identifiant ; pagination de 15. |
| `templates/ad-list.php` | Vue de la liste : formulaire de recherche, panneau « No result. », annonces. |
| `templates/forms/ad-search-form.php` | Formulaire de recherche (GET) : phrase, champs cochés, région, catégorie, prix mini et maxi, total « N ads found », « Reset Search ». |
| `templates/parts/ad-list.php` | Fragment d'une annonce en liste : vignette, titre, 150 premiers caractères, prix, « More >> » ; réutilisé par les favoris (`06_favourites`). |
| `ad.php` | Contrôleur de la page d'annonce : annonce active, état favori, avis. |
| `templates/ad.php` | Vue de l'annonce : fil d'Ariane, photo, description, tableau des données, outils (Print, Send by Email, Respond, Review, favoris, Report abuse) et liens de gestion pour le propriétaire ou l'administrateur. |
| `templates/parts/reviews.php` | Fragment « Reviews: » de la page d'annonce (données de `07_ad_reviews`). |
| `ad-print.php` | Contrôleur de la version imprimable (identifiant brut). |
| `templates/ad-print.php` | Page imprimable autonome (sans gabarit du site). |
| `ad-sending.php` | Contrôleur d'envoi à un ami : validation des deux e-mails, e-mail `ad-sending-email`. |
| `templates/ad-sending.php` | Vue de l'envoi : panneaux d'erreur, de succès, d'annonce introuvable, puis formulaire. |
| `templates/forms/ad-sending-form.php` | Formulaire « Ad sending by email » (`#form_ad_sending`). |
| `ad-modification.php` | Contrôleur de modification par lien secret (`id` + `code`) : pré-remplissage, validation, photo, mise à jour. |
| `templates/ad-modification.php` | Vue de la modification : panneaux, puis formulaire toujours inclus. |
| `templates/forms/ad-modification-form.php` | Formulaire « Ad modification » : photo actuelle et suppression, e-mail et expiration non modifiables, lien « Extend > > », Modify et Reset. |
| `ad-extension.php` | Contrôleur de prolongation par lien secret. |
| `templates/ad-extension.php` | Vue de la prolongation : panneaux et formulaire pour une annonce active. |
| `templates/forms/ad-extension-form.php` | Formulaire « Ad extension » : identifiant et expiration affichés, liste des durées. |
| `ad-removal.php` | Contrôleur de suppression par lien secret (GET). |
| `templates/ad-removal.php` | Vue de la suppression : succès ou erreur. |
| `admin/ad-list.php` | Administration : liste de toutes les annonces (10 par page), suppression `?d=`, sponsoring `?o=&r=`. |
| `admin/ad-create.php` | Administration : création d'une annonce, activée immédiatement. |
| `admin/ad-edit.php` | Administration : recherche par identifiant, modification et prolongation d'une annonce. |
| `admin/include/picture-upload.php` | Inclus avec `$p_picture`, `$picture_path`, `$thumb_path` : contrôles du fichier, nom, déplacement, vignette (module transverse `04_picture_upload`). |
| `admin/include/thumb.php` | `create_thumb()` : vignette JPEG 150×150 ; appelle `throww()`, non définie, si l'image est illisible. |
| `templates/parts/panels.php` | Rendu des panneaux d'information et d'erreur des pages publiques. |
| `templates/parts/select-category.php`, `templates/parts/select-region.php` | Listes déroulantes catégorie et région des formulaires de dépôt et de modification. |
| `admin/include/common.php` | Compteurs `Fresh`, `All`, `Expiries` de la colonne de droite (`:45-48`), `$today`, `str_to_currency()`, `create_web_link()`, `create_mail_link()`, `build_query_string()`, `debug()`. |
| `admin/include/db-table.php` | CRUD générique hérité par `Ad` (`create`, `count`, `exists`, `delete`) et utilisé sur `User` et `UserBanned`. |
| `db-install.sql` | Schéma de la table `ad` (`:31-59`) et modèles `ad-activation-email`, `ad-sending-email`, `user-registration-email` (`:188-190`). |
| `db-sample.sql` | Données d'exemple : annonce n° 1 « Molestie velit consectetur » (catégorie 1, région 1, expirée le 2011-12-12, active), catégories et régions à deux niveaux, durée « 1 week » (7 jours). |
| `js-func.js` | `textCounter()` (compteurs de caractères), `shform()` / `lform()` (masquer le formulaire de recherche, mémorisé en cookie). |
| `templates/layout/page-right.php`, `templates/layout/page-top.php` | Points d'entrée vers le module : « Post an Ad », « My Ads », compteurs `Fresh` / `All` / `Expiries` (module transverse `07_layout`). |

## Fonctionnalités

Ordonnées du plus indépendant au plus dépendant : le dépôt crée les annonces ; l'activation suppose une annonce déposée ; liste, consultation, impression et envoi lisent les annonces actives ; la gestion par lien secret part du code créé au dépôt ; les écrans d'administration travaillent sur toutes les annonces, l'édition et le sponsoring partant de la liste.

| ID | Nom | Description |
|---|---|---|
| `01_ad_placement` | Dépôt d'une annonce | Valide le formulaire de dépôt, enregistre la photo, crée l'annonce (activée d'office pour un membre, inactive avec compte et e-mails pour un visiteur) ou feint le succès pour un déposant banni. |
| `02_ad_activation` | Activation par lien | Active une annonce déposée par un visiteur à partir du lien `id` + `code` reçu par e-mail. |
| `03_ad_listing` | Liste et recherche des annonces | Affiche les annonces actives, 15 par page, en listes prédéfinies ou par recherche multicritère, sponsorisées en tête. |
| `04_ad_view` | Consultation d'une annonce | Affiche une annonce active avec ses données, ses avis et les outils proposés au lecteur, au propriétaire et à l'administrateur. |
| `05_ad_print` | Impression d'une annonce | Affiche une version imprimable d'une annonce active, sans le gabarit du site. |
| `06_ad_sending` | Envoi d'une annonce à un ami | Envoie par e-mail à une adresse saisie le lien d'une annonce active, sans connexion. |
| `07_ad_modification` | Modification par lien secret | Permet au détenteur du lien de modifier le contenu et la photo de l'annonce. |
| `08_ad_extension` | Prolongation par lien secret | Permet au détenteur du lien de repousser la date d'expiration d'une annonce active d'un nombre de jours entier positif, proposé par la liste des durées mais non contrôlé contre elle. |
| `09_ad_removal` | Suppression par lien secret | Permet au détenteur du lien de supprimer définitivement une annonce active. |
| `10_admin_ad_list` | Liste et suppression en administration | Affiche à l'administrateur toutes les annonces, 10 par page, et lui permet d'en supprimer une. |
| `11_admin_ad_sponsoring` | Sponsoring | Permet à l'administrateur de sponsoriser ou désponsoriser une annonce, ce qui la place en tête des listes. |
| `12_admin_ad_create` | Création en administration | Permet à l'administrateur de créer une annonce, activée immédiatement. |
| `13_admin_ad_edit` | Édition en administration | Permet à l'administrateur de modifier et de prolonger une annonce choisie par son identifiant. |

## Flux d'exécution interne

### Dépôt d'une annonce

1. `ad-placement.php` charge `common.php` (configuration, session, connexion, arbres, compteurs) et `thumb.php` (`ad-placement.php:10-11`).
2. Sans `$_POST['post']`, seul le formulaire s'affiche (`ad-placement.php:13`, `:236-238`) ; `Expiry::get_all()` alimente la liste des durées (`templates/ad-placement.php:39`, `templates/forms/ad-placement-form.php:41-49`).
3. Avec `post` : lecture des champs (`trim(strip_tags())` sauf la description, non rognée ; `(int)` pour catégorie, région, durée ; case `terms`) (`ad-placement.php:15-27`).
4. Contrôles successifs, qui empilent les messages dans `$errors` (`ad-placement.php:32-125`) ; le site web reçoit le préfixe `http://` s'il ne commence pas par `http://` (`:120`).
5. Si un fichier est joint : chemins `$upload_path/AAAA/MM/JJ/picture` et `/thumb` du jour, puis inclusion de `picture-upload.php` (taille, erreur, `is_uploaded_file`, type MIME déclaré, nom nettoyé et horodaté, `mkdir 0777`, `move_uploaded_file`, `create_thumb()`), même si un contrôle précédent a échoué (`ad-placement.php:127-139`, `admin/include/picture-upload.php:15-82`).
6. Contrôle des conditions générales (`ad-placement.php:141-144`).
7. Si tout est valide : `UserBanned::exists()` sur l'e-mail **ou** l'adresse IP (`ad-placement.php:150`) — banni → `$last = 666666`, rien n'est créé (`:152`). En pratique seul l'e-mail banni déclenche cette branche : la comparaison sur l'adresse IP ne correspond jamais pour une IPv4 ni pour une IPv6 de plus de 20 caractères, la colonne `ipaddr` étant un `varchar(20)` en `armscii8` (`db-install.sql:215`, `:251` ; D34). Pour un membre connecté, le contrôle porte sur l'e-mail **posté**, remplacé par celui de la session seulement après (`ad-placement.php:160-162`) : un membre banni encore connecté qui modifie le champ e-mail passe le contrôle (D36).
8. Sinon : `postedon` = maintenant, `expiry` = aujourd'hui + durée soumise, `code = md5(uniqid(rand(), true))` ; un membre connecté voit son nom et son e-mail remplacés par ceux de la session ; `Ad::create()` avec `user_id = User::get_id()` (0 pour un visiteur) (`ad-placement.php:156-183`).
9. Branchement :
   - **membre connecté** : `Ad::activate($last)` sans code, aucun e-mail (`ad-placement.php:185-187`) ;
   - **visiteur** : si l'e-mail n'a pas de compte, `User::create()` d'un compte inactif (identifiant = 6 premiers caractères avant `@`, mot de passe = 6 premiers caractères du code de l'annonce, même `code`), modèle `user-registration-email` évalué par `eval()` (`ad-placement.php:191-212`) ; sinon l'identifiant du compte existant est relu (`:214-217`). Modèle `ad-activation-email` évalué (`:220-221`), `mail()` « Ad activation (Id: N) » (`:223`), `debug()` du corps (`:225`), puis, pour un nouveau compte, `mail()` « Registration » et `debug()` (`:227-230`).
10. La vue affiche le panneau de succès (membre : « See Ad » ; visiteur : identifiant et mention de l'e-mail) ou les erreurs, puis le formulaire (`templates/ad-placement.php:7-47`). Les sorties de `debug()` sont imprimées avant le gabarit, en tête de page (`admin/include/common.php:227-233`).

#### Appels sortants

- `10_users` : `User::is_logged_in()`, `get_name()`, `get_email()`, `get_id()`, `User::exists()`, `User::create()`, `User::get_one()` (`ad-placement.php:160-217`) ; `UserBanned::exists()` (`:150`).
- `04_expiry` : `Expiry::get_all()` (`templates/ad-placement.php:39`) ; `01_static_content` : `StaticContent::get_content()` (`ad-placement.php:211`, `:220`) ; `02_categories` / `03_regions` : arbres `$categories` / `$regions` des listes (`templates/parts/select-category.php:1-20`, `templates/parts/select-region.php:1-20`).
- Transverses : `04_picture_upload`, `06_mailing` (`mail()`), `02_helpers` (`debug()`).

### Activation par lien

1. `ad-activation.php` lit `id` (entier) et `code` (`trim(strip_tags())`) en GET (`ad-activation.php:12-13`).
2. `id < 1` ou code vide → échec (`ad-activation.php:18-20`) ; sinon `Ad::activate($id, $code)` : `UPDATE ad SET active='1', activedon=NOW(), lastmodified=NOW() WHERE id=… AND code='…'` (code échappé), le nombre de lignes modifiées décide du succès (`ad-activation.php:22`, `admin/include/db-ad.php:141-154`).
3. La vue affiche « Your ad has been succesfuly activated. » avec « See the Ad », ou « Incorrect activation data. » (`templates/ad-activation.php:4-14`). Le compte créé au dépôt n'est pas touché.

### Liste et recherche

1. `index.php` redirige vers `ad-list.php?<chaîne de requête>` ; `count()` sur une chaîne vaut toujours 1, si bien que la valeur de repli `list=all` n'est jamais prise (`index.php:10-12`).
2. `ad-list.php` lit `id`, `list` (`all`, `fresh`, `expirys`), la phrase `description`, les cases `in_*`, `category` et `region` (slugs, `strip_tags` seulement), `min_price`, `max_price` (`ad-list.php:13-35`). Sans case cochée, une phrase non vide cherche dans la description (`:38-39`).
3. Filtre de base `active=1` (`ad-list.php:42`), puis :
   - **liste prédéfinie** : `all` (rien de plus), `fresh` (`lastmodified >= '<aujourd'hui>'`), `expirys` (`DATEDIFF(expiry, <aujourd'hui>)=0`, date non citée) (`ad-list.php:44-56`) ;
   - **recherche** : `LIKE '<phrase>%'` (échappée) en `OR` sur les champs cochés (`:60-78`), catégorie et région par slug, parent et enfants (`:81-83`), prix sur une colonne `ar` inexistante (`:85-87`), identifiant exact (`:89`).
4. `Ad::count()` donne le total, le Pager PEAR (15 par page, mode Sliding) l'intervalle, `Ad::get_all()` la page (`ad-list.php:92-100`).
5. La vue affiche le formulaire (masquable, état mémorisé en cookie par `lform()`), « No result. » si le total est < 1, puis les annonces (`templates/ad-list.php:3-26`, `js-func.js:28-53`).

#### Appels sortants

- `02_categories` / `03_regions` : sous-requêtes sur `category` et `region` (`ad-list.php:81-83`, `admin/include/db-ad.php:87-104`) et arbres des listes (`templates/forms/ad-search-form.php:32-67`).
- Points d'entrée hors module : « My Ads » (`templates/layout/page-right.php:55`) et « User's ads » (`templates/user-view.php:51`) appellent `ad-list.php?in_email=1&description=<e-mail>` ; les pages catégories et régions appellent `ad-list.php?category=<slug>` / `region=<slug>` (`templates/category-list.php:19`, `templates/region-list.php:19`).

### Consultation d'une annonce

1. `ad.php` lit `id` (entier) et teste `Ad::exists($id, array("active  " => 1))` (`ad.php:13-15`).
2. Si elle existe : `Ad::get_one()` (avec `user_id` recalculé à partir du compte portant l'e-mail de l'annonce), `Favourite::exists(User::get_id(), id)`, `AdReview::get_all(array('ad_id' => id))` (`ad.php:17-24`, `admin/include/db-ad.php:44-61`).
3. La vue construit le fil d'Ariane (région puis catégorie), la photo, la description (`nl2br`), le tableau des champs non vides (Id, Price, Telephone, Webpage, Posted on, Expires on), « Posted by » (lien vers `user-view.php` si un compte porte l'e-mail), les outils, les liens de gestion si la session porte l'e-mail de l'annonce ou l'identifiant 1, puis les avis (`templates/ad.php:9-119`, `templates/parts/reviews.php:1-14`).
4. Sinon : panneau « The requested Ad is inactive or not exist. » (`templates/ad.php:121-128`).

#### Appels sortants

- `06_favourites` : `Favourite::exists()` (`ad.php:21`), liens `user-favourites.php` (`templates/ad.php:91-95`).
- `07_ad_reviews` : `AdReview::get_all()` (`ad.php:23`), lien « Review » (`templates/ad.php:89`).
- `08_responses` / `09_reports` : liens « Respond » et « Report abuse » (`templates/ad.php:88`, `:98`).
- `10_users` : `User::get_one()` par e-mail (`admin/include/db-ad.php:55`), liens `user-view.php` et `user-ban.php` (`templates/ad.php:75`, `:107`).

### Impression

1. `ad-print.php` passe `$_GET['id']` **brut** à `Ad::get_one($id, array('active' => 1))`, dont `get_all()` concatène les valeurs sans échappement (`ad-print.php:12-14`, `admin/include/db-ad.php:78`).
2. La page autonome (`css/print.css`) affiche la vignette, puis les champs non vides : Posted by, Email, Title, Description, Price (brut), Telephone, Webpage, City, Posted on, « Exipiry », Category, Region ; ou « The requested Ad is inactive or not exist! » (`templates/ad-print.php:22-84`).

### Envoi à un ami

1. `ad-sending.php` lit `id` dans `$_REQUEST` et teste l'annonce active (`ad-sending.php:12-14`).
2. Sur `send` : e-mails de l'expéditeur et du destinataire obligatoires et au format, noms libres, aucune donnée nettoyée (`ad-sending.php:16-45`).
3. Valide : `$recipient`, `$sender` composés, modèle `ad-sending-email` évalué par `eval()`, `mail()` « Forwarded ad » au destinataire depuis `$noreply` (`ad-sending.php:47-58`).
4. La vue empile annonce introuvable, erreurs ou succès, puis affiche toujours le formulaire (`templates/ad-sending.php:5-45`).

### Modification par lien secret

1. `ad-modification.php` lit `id` (entier) et `code` (`strip_tags`), puis `Ad::get_one($id, array('code' => $code))` — filtre non échappé, **sans** condition `active` (`ad-modification.php:13-18`).
2. Annonce trouvée : pré-remplissage depuis la base, catégorie et région prises dans `sub_*_id` dès qu'elles sont définies, donc 0 pour une annonce rattachée à une catégorie ou une région de premier niveau (`ad-modification.php:20-33`, `admin/include/db-ad.php:91`, `:100`).
3. `reset` vide `$_POST` : le formulaire revient aux valeurs enregistrées (`ad-modification.php:35`).
4. Sur `modify` : lecture, contrôles (nom, titre, description ≤ 500, catégorie, région, site web), photo dans le dossier du jour de dépôt (`ad-modification.php:37-114`).
5. Valide : `$fields` reçoit les champs **et le code sans clé** (index 0) ; la photo n'est écrite que si un fichier arrive ou si la suppression est cochée ; `Ad::update($id, $fields)` traite l'index 0 comme la clé `extend` (`0 == 'extend'` est vrai en PHP 5) et ajoute à l'expiration les chiffres de tête du code ; relecture de l'annonce (`ad-modification.php:116-125`, `admin/include/db-ad.php:163-183`).
6. La vue construit les panneaux puis inclut **toujours** le formulaire ; pour une annonce introuvable, le tableau des panneaux est mal formé et le message n'apparaît pas (`templates/ad-modification.php:7-49`).

### Prolongation par lien secret

1. `ad-extension.php` cherche l'annonce par `id`, `code` (non échappé) et `active = 1` (`ad-extension.php:12-17`).
2. Sur `extension` (la liste déroulante, toujours postée) : valeur entière > 0 exigée, puis `Ad::update($id, array('extend' => N), $code)` → `expiry=ADDDATE(expiry, N)`, `lastmodified=NOW()` (`ad-extension.php:19-36`, `admin/include/db-ad.php:167-181`).
3. La vue affiche succès, erreurs ou « The requested Ad is not exist or inactive. », et le formulaire pour une annonce trouvée seulement (`templates/ad-extension.php:4-36`).

### Suppression par lien secret

1. `ad-removal.php` teste `Ad::exists($id, array("code" => $code, "active" => 1))` (valeurs échappées) (`ad-removal.php:15-18`).
2. Trouvée : `Ad::delete($id, array("code" => $code))` → `DELETE FROM ad WHERE … LIMIT 1` ; ni la photo, ni les favoris, avis, réponses et signalements liés ne sont supprimés (`ad-removal.php:20`, `admin/include/db-table.php:226-246`).
3. La vue affiche « Your ad has been succesfuly deleted! » ou « The requested Ad is not exist or inactive! » (`templates/ad-removal.php:5-15`).

### Liste, suppression et sponsoring en administration

1. Garde : `! User::is_logged_in() || User::get_id() != 1` → redirection `index.php` et `exit` (`admin/ad-list.php:15-18`).
2. `?d=<id>` (> 0) → `Ad::delete($d)` (`admin/ad-list.php:20-25`).
3. `?o=<id>&r=<0|1>` → `sponsored = r` (toute valeur non nulle vaut 1), `sponsoredon` = aujourd'hui **dans les deux cas** (affectation `$r = 0` dans la condition), `Ad::update()` qui pose aussi `lastmodified=NOW()` (`admin/ad-list.php:27-34`, `admin/include/db-ad.php:178`).
4. Total, Pager (10 par page, variables `o`, `r`, `d`, `t`, `e` exclues des liens), `Ad::get_all()` sans filtre `active` (`admin/ad-list.php:36-43`).
5. Tableau : Id, Picture, Name, Title (20 caractères + « ... »), Active, Posted On, Last Modified On, Sponsored, Operations (Edit, Delete avec confirmation, Sponzor, Desponzor) ; « No records. » si vide (`admin/ad-list.php:59-100`).

### Création en administration

1. Même garde (`admin/ad-create.php:15-18`).
2. Sur `ad_create` : mêmes contrôles que le dépôt public, sans les conditions générales (`admin/ad-create.php:20-103`).
3. Photo : le formulaire est en `application/x-www-form-urlencoded`, aucun fichier n'arrive et la branche qui inclut `upload_picture.php` (fichier absent) n'est jamais prise (`admin/ad-create.php:105-117`, `:147`).
4. Valide : `Ad::create()` avec nom, e-mail, téléphone, titre, description, photo vide, catégorie, prix, ville, région, expiration, site web et code — sans `user_id`, `postedon`, `ipaddr` ni `lastmodified` —, puis `Ad::activate()` (`admin/ad-create.php:119-131`).
5. Le formulaire est réaffiché, vidé après un succès ; message « Ad  created succesfuly. » avec un lien vers l'édition (`admin/ad-create.php:154-160`).

### Édition en administration

1. Même garde ; `id` lu dans `$_REQUEST` (`admin/ad-edit.php:15-20`).
2. `id` > 0 inconnu → « Ad not exist. » ; `id` absent → champ « Id » et bouton « Edit » (`admin/ad-edit.php:26-29`, `:171-178`).
3. Trouvée : pré-remplissage comme la modification publique (même règle `sub_*_id`) ; `reset` revient aux valeurs enregistrées (`admin/ad-edit.php:31-48`).
4. Sur `ad_edit` : mêmes contrôles que la modification publique ; `extend` lu en entier sans contrôle ; photo dans `../upload/<date de dépôt>/` (`admin/ad-edit.php:50-128`).
5. Valide : `Ad::update()` avec `extend` (expiration + N jours, N quelconque, négatif compris), photo si nouveau fichier ou suppression cochée ; « The Ad succesfuly modified. » (`admin/ad-edit.php:130-139`, `:167`).

## Règles du métier

### Règles métier implémentées

| # | Règle | Source |
|---|---|---|
| R1 | Le dépôt exige nom, e-mail au format, titre, description de 500 caractères au plus, catégorie, région, durée et acceptation des conditions ; téléphone, prix, ville, site web et photo sont facultatifs. | `ad-placement.php:32-144` |
| R2 | Le site web saisi reçoit le préfixe `http://` s'il ne commence pas déjà par `http://`, puis doit correspondre au motif d'adresse ; une adresse `https://` devient donc `http://https://…` et est refusée (D11). | `ad-placement.php:120-125`, `ad-modification.php:95-100`, `admin/ad-create.php:98-103`, `admin/ad-edit.php:109-114` |
| R3 | La photo est facultative : JPEG déclaré (`image/jpeg`), 512 000 octets au plus, non vide ; elle est enregistrée sous `upload/AAAA/MM/JJ/picture/<horodatage>-<nom nettoyé en minuscules>` avec une vignette `thumb/thumb_<nom>` de 150 × 150 au plus. | `admin/include/picture-upload.php:15-82`, `admin/include/thumb.php:28-90`, `ad-placement.php:127-139` |
| R4 | Un déposant dont l'e-mail figure dans la liste des bannis ne crée rien (le code compare aussi l'adresse IP, mais cette comparaison ne correspond pas pour une IPv4 ni une IPv6 longue : D34 ; pour un membre connecté, c'est l'e-mail posté qui est comparé : D36) et reçoit l'identifiant fictif 666666 ; le panneau ne dépend que de la session : un visiteur banni lit « Your ad has been placed successfuly!(Id: 666666) », un membre connecté banni lit « Your ad has been placed successfuly! » avec un lien « See Ad » vers `ad.php?id=666666`. | `ad-placement.php:150-152`, `templates/ad-placement.php:11-22` |
| R5 | Une annonce créée reçoit un code secret `md5(uniqid(rand(), true))`, la date de dépôt, une expiration égale à aujourd'hui plus le nombre de jours soumis, et l'adresse IP du déposant. | `ad-placement.php:148`, `ad-placement.php:156-183` |
| R6 | Le dépôt d'un utilisateur connecté prend le nom et l'e-mail de la session, quoi que contienne le formulaire, porte son identifiant et est activé immédiatement, sans e-mail. | `ad-placement.php:160-166`, `ad-placement.php:185-187`, `templates/forms/ad-placement-form.php:13-18` |
| R7 | Le dépôt d'un visiteur crée une annonce inactive, avec `user_id` = 0 ; si l'e-mail n'a pas de compte, un compte inactif est créé (identifiant = 6 premiers caractères avant `@`, mot de passe = 6 premiers caractères du code de l'annonce) et un e-mail « Registration » lui envoie ces identifiants. | `ad-placement.php:166`, `ad-placement.php:189-230`, `db-install.sql:190` |
| R8 | Le dépôt d'un visiteur envoie à l'e-mail saisi un message « Ad activation (Id: N) » portant les liens d'activation, de modification, de prolongation et de suppression, chacun avec l'identifiant et le code. | `ad-placement.php:220-223`, `db-install.sql:188` |
| R9 | Après un dépôt réussi, un membre lit « Your ad has been placed successfuly! » et « See Ad » ; un visiteur lit « Your ad has been placed successfuly!(Id: N) » et « We have sent an email with the details of how you can activate your Ad. ». | `templates/ad-placement.php:9-23` |
| R10 | L'activation exige un identifiant positif et un code non vide qui correspondent à une annonce ; elle pose `active = 1`, la date d'activation et la date de modification, et ne touche pas au compte créé au dépôt. | `ad-activation.php:12-22`, `admin/include/db-ad.php:141-154` |
| R11 | Les listes publiques ne montrent que les annonces actives, sans contrôle de l'expiration, 15 par page, les sponsorisées d'abord puis de la plus récemment modifiée à la plus ancienne. | `ad-list.php:42`, `ad-list.php:92-100`, `admin/include/db-ad.php:34` |
| R12 | Trois listes prédéfinies : `all` (toutes les actives), `fresh` (modifiées depuis le début du jour) et `expirys` (expirant aujourd'hui, toujours vide, D5) ; une valeur de `list` inconnue est ignorée. | `ad-list.php:14`, `ad-list.php:44-56` |
| R13 | La recherche cherche les annonces dont un des champs cochés (description, identifiant, titre, nom, site web, ville, e-mail) **commence par** la phrase ; sans case cochée, une phrase non vide cherche dans la description. | `ad-list.php:37-39`, `ad-list.php:60-78` |
| R14 | Le filtre par catégorie ou par région désigne un slug ; un élément de premier niveau inclut ses enfants ; `any` ou `0` ne filtre pas. | `ad-list.php:28-29`, `ad-list.php:81-83` |
| R15 | Les filtres de prix ne fonctionnent pas : un prix minimum positif produit une requête invalide et « No result. », un prix maximum n'est pris en compte qu'avec un prix minimum (D6). | `ad-list.php:30-31`, `ad-list.php:85-87` |
| R16 | Le paramètre `id` de la liste restreint la recherche à une annonce ; c'est le lien que porte l'e-mail d'envoi à un ami (*à confirmer* : une liste d'une seule annonce plutôt que la page `ad.php?id=` de l'annonce, est-ce voulu ?). | `ad-list.php:89`, `db-install.sql:189` |
| R17 | Une liste vide affiche « No result. » ; le formulaire affiche toujours « N ads found » et le lien « Reset Search » vers `ad-list.php?list=all`. | `templates/ad-list.php:4-9`, `templates/forms/ad-search-form.php:85-86` |
| R18 | La page d'accueil redirige vers la liste en recopiant la chaîne de requête reçue. | `index.php:10-12` |
| R19 | La page d'une annonce ne s'affiche que si l'annonce est active ; elle montre les champs non vides (Id, Price formaté, Telephone, Webpage, Posted on, Expires on) et « Posted by », lien vers la fiche du membre si un compte porte l'e-mail de l'annonce ; sinon « The requested Ad is inactive or not exist. ». | `ad.php:15-24`, `templates/ad.php:9-22`, `templates/ad.php:71-79`, `templates/ad.php:121-128`, `admin/include/db-ad.php:55-57` |
| R20 | Les liens Modify, Extend et Remove (avec le code) ne s'affichent qu'à un utilisateur connecté dont l'e-mail de session est celui de l'annonce, ou à l'administrateur, qui voit aussi « Ban user ». | `templates/ad.php:100-109` |
| R21 | La page d'une annonce propose à tous Print, Send by Email, Respond, Review, Report abuse et « Add to favourites » ou « Remove from favourites » selon l'état favori du lecteur, puis la liste des avis (« No reviews yet. » si aucun). | `templates/ad.php:84-98`, `ad.php:21-23`, `templates/parts/reviews.php:1-14` |
| R22 | La version imprimable d'une annonce active montre l'annonceur et son e-mail, le titre, la description, le prix brut, le téléphone, le site, la ville, les dates, la catégorie et la région principales ; sinon « The requested Ad is inactive or not exist! ». | `ad-print.php:12-16`, `templates/ad-print.php:22-84` |
| R23 | L'envoi à un ami, ouvert sans connexion, exige une annonce active, l'e-mail de l'expéditeur et celui du destinataire au bon format ; il envoie au destinataire un e-mail « Forwarded ad » depuis l'adresse `noreply`, avec le lien `ad-list.php?id=N` (*à confirmer* : lien voulu vers la liste, ou vers la page `ad.php?id=N` de l'annonce ?). | `ad-sending.php:12-58`, `db-install.sql:189` |
| R24 | La modification exige le couple identifiant + code d'une annonce, active ou non ; nom, titre, description (500 caractères au plus), catégorie et région sont obligatoires ; l'e-mail et l'expiration ne se modifient pas. | `ad-modification.php:16-100`, `templates/forms/ad-modification-form.php:32`, `templates/forms/ad-modification-form.php:51` |
| R25 | Le bouton Reset de la modification, après confirmation, abandonne la saisie et réaffiche les valeurs enregistrées. | `ad-modification.php:35`, `templates/forms/ad-modification-form.php:98` |
| R26 | À la modification, la photo est remplacée si un fichier arrive, vidée si « Delete picture » est cochée, conservée sinon ; les fichiers précédents restent sur le disque. | `ad-modification.php:102-120` |
| R27 | La prolongation exige le couple identifiant + code d'une annonce active et un nombre de jours entier positif, que rien ne compare à la table `expiry` : toute valeur postée est acceptée (D12) ; elle ajoute ce nombre de jours à la date d'expiration actuelle (pas à aujourd'hui), sans limite de nombre. | `ad-extension.php:15-36`, `ad-extension.php:24-34`, `admin/include/db-ad.php:171` |
| R28 | La suppression par lien exige le couple identifiant + code d'une annonce active et supprime la ligne par une simple requête GET, après une confirmation JavaScript sur la page d'annonce. | `ad-removal.php:18-20`, `templates/ad.php:105` |
| R29 | Les trois écrans d'administration des annonces sont réservés à l'utilisateur d'identifiant 1 ; tout autre visiteur est redirigé vers `admin/index.php` avant tout traitement. | `admin/ad-list.php:15-18`, `admin/ad-create.php:15-18`, `admin/ad-edit.php:15-18` |
| R30 | La liste d'administration montre toutes les annonces, actives ou non, 10 par page, dans l'ordre public (sponsorisées, puis dernière modification). | `admin/ad-list.php:36-43`, `admin/ad-list.php:59-95` |
| R31 | L'administrateur supprime une annonce par `?d=<id>` (identifiant > 0), sans message. | `admin/ad-list.php:20-25` |
| R32 | Le sponsoring pose `sponsored` à 1 (« Sponzor ») ou 0 (« Desponzor ») et met à jour la date de modification ; la date de sponsoring reçoit le jour courant dans les deux cas (D18). | `admin/ad-list.php:27-34`, `admin/include/db-ad.php:178` |
| R33 | La création en administration applique les contrôles du dépôt sans les conditions générales, crée une annonce activée immédiatement, sans compte, sans e-mail ni contrôle des bannis, et sans photo possible. | `admin/ad-create.php:20-131` |
| R34 | L'édition en administration applique les contrôles de la modification publique et ajoute à l'expiration la durée choisie (0 par défaut) ; l'e-mail et l'état actif ne se modifient pas. | `admin/ad-edit.php:50-139`, `admin/ad-edit.php:199-227` |

### Cas limites

- **Annonce expirée** : elle reste listée, consultable, imprimable et envoyable tant que `active = 1` ; l'annonce d'exemple n° 1 a expiré le 2011-12-12 (D4, `ad-list.php:42`, `ad.php:15`, `db-sample.sql:32`).
- **Description faite d'espaces** : elle n'est pas rognée et passe le contrôle « obligatoire » du dépôt et de la modification (`ad-placement.php:19`, `ad-placement.php:66`, `ad-modification.php:42`).
- **Texte après un `<`** : `strip_tags` supprime tout ce qui suit un `<` collé à un caractère (« prix <100 € » devient « prix ») dans tous les champs (`ad-placement.php:15-26`).
- **Longueurs** : seul la description est bornée côté serveur ; le titre (compteur JavaScript de 60) et les autres champs sont tronqués sans message par la base aux tailles des colonnes, en mode SQL non strict par défaut de MySQL 5.5 (D13, `templates/forms/ad-placement-form.php:34`, `db-install.sql:34-46`).
- **Retours à la ligne** : le compteur de 500 compte un caractère par retour à la ligne, le serveur en reçoit deux (`\r\n`) : une description de 500 caractères au compteur peut être refusée (`js-func.js:55-61`, `ad-placement.php:71`).
- **Durée** : la valeur postée est prise telle quelle, n'importe quel entier positif est accepté, sans contrôle contre la table des durées (D12, `ad-placement.php:25`, `ad-placement.php:110-118`, `ad-placement.php:157`).
- **Aucune durée configurée** : la liste ne propose que « Create Expiries first! » (valeur 0) et le dépôt est refusé par « Please enter the expiry » (`templates/forms/ad-placement-form.php:43`, `ad-placement.php:110-113`).
- **Aucune catégorie ou région configurée** : les listes ne proposent que « Create a category first! » et « Create a Régió first! » (valeur 0) au dépôt, à la modification et à l'édition admin, « Create Regions first! » (valeur 0) à la création admin, « Create a category first! » et « Create a Regions first! » (valeur `any`) dans la recherche ; le dépôt est alors refusé par « Please select category. » et « Please select region. » (`templates/parts/select-category.php:3`, `templates/parts/select-region.php:3`, `templates/forms/ad-search-form.php:34`, `templates/forms/ad-search-form.php:54`, `admin/ad-create.php:207`, `admin/ad-create.php:229`, `admin/ad-edit.php:239`, `admin/ad-edit.php:262`, `ad-placement.php:76-79`, `ad-placement.php:100-103`).
- **Mention newsletter du dépôt** : le formulaire affiche « You'll receive our email newsletters and account updates. » (lien `#`), sans champ, sans écriture ni envoi correspondants — *à confirmer* : promesse à reprendre (abonnement réel) ou à retirer ? (`templates/forms/ad-placement-form.php:105-108`)
- **Fichier non image déclaré JPEG** (ou vide) : les contrôles passent ou échouent, le fichier est déplacé, puis `create_thumb()` appelle `throww()`, non définie : erreur fatale, page blanche, fichier laissé dans le dossier public (D16, `admin/include/picture-upload.php:63-80`, `admin/include/thumb.php:42-53`).
- **Photo valide mais formulaire refusé** : la photo est enregistrée quand même, et le fichier est perdu (`ad-placement.php:127-146`).
- **E-mail déjà inscrit déposé par un visiteur** : aucun compte n'est créé, l'e-mail d'activation part avec l'identifiant du compte existant ; l'annonce garde `user_id` = 0 (D14, `ad-placement.php:214-217`).
- **Dépôt avec l'e-mail d'un tiers** : le compte est créé au nom du tiers et la page affiche son identifiant et son mot de passe (D3, `ad-placement.php:225`, `ad-placement.php:229`).
- **Activation répétée** : un second clic sur le lien réactive (date d'activation et de modification remises à maintenant) ; si les deux clics tombent dans la même seconde, aucune ligne ne change et « Incorrect activation data. » s'affiche (`admin/include/db-ad.php:147-153`).
- **Fuseaux** : `$today` vient de PHP (`America/Chicago`), `NOW()` de MySQL ; les listes « fresh » et l'expiration calculée peuvent décaler d'un jour autour de minuit (`admin/include/config.php:7`, `admin/include/common.php:45`, `admin/include/db-ad.php:148`).
- **Phrase contenant `%` ou `_`** : ces caractères restent des jokers SQL (`ad-list.php:62`).
- **Recherche par identifiant** : `id LIKE '1%'` trouve 1, 10, 11, 100… (`ad-list.php:76`).
- **« My Ads »** : la recherche par préfixe d'e-mail trouve aussi les annonces d'une adresse qui commence par celle du membre (`templates/layout/page-right.php:55`, `ad-list.php:72`).
- **Prix décimal ou non numérique** : `str_to_currency()` insère un point tous les trois caractères depuis la droite, quels que soient ces caractères : « 12.50 » s'affiche « $ 12..50 », « 1000 » « $ 1.000 », « abcd » « $ a.bcd » (D31, `admin/include/common.php:163-188`, `admin/include/common.php:173-176`).
- **Annonce rattachée à une catégorie de premier niveau** : à la modification, aucune catégorie n'est présélectionnée et le navigateur envoie la première de la liste (D8, `ad-modification.php:26`).
- **Prolongation d'une annonce déjà expirée** : la durée s'ajoute à l'ancienne date, l'annonce peut rester expirée (`admin/include/db-ad.php:171`).
- **Annonce jamais activée** : elle se modifie par lien, mais ne se prolonge ni ne se supprime par lien (`ad-modification.php:16`, `ad-extension.php:15`, `ad-removal.php:18`) ; l'administrateur ne peut pas l'activer depuis l'édition (`admin/ad-edit.php:132`).
- **Annonce sans compte associé** : le lien « Ban user » de l'administrateur mène à `user-ban.php?id=0` (`templates/ad.php:107`, `admin/include/db-ad.php:57`).
- **Annonce supprimée** : ses favoris, avis, réponses et signalements restent en base, rattachés à un identifiant absent (D17, `ad-removal.php:20`, `admin/ad-list.php:23`).

### Comportements conditionnels

- **Connecté ou non au dépôt** : nom et e-mail en lecture seule et pré-remplis, activation immédiate sans e-mail pour un membre ; annonce inactive, compte éventuel et deux e-mails pour un visiteur (`templates/forms/ad-placement-form.php:13-18`, `ad-placement.php:160-231`).
- **Réaffichage après erreur** : nom, e-mail, téléphone, ville et site web sont conservés ; titre, description et prix ne le sont qu'en cas d'erreur ; les listes reprennent la catégorie et la région postées (`templates/forms/ad-placement-form.php:13-95`, `templates/parts/select-category.php:6`).
- **Préférences du membre** : sans valeur postée, les listes présélectionnent la catégorie et la région du profil ; pour une sous-région, la propriété lue est `regio`, absente de la session, donc jamais présélectionnée (`templates/parts/select-region.php:7`, `templates/parts/select-region.php:14`, `admin/include/db-user.php:113`).
- **Pré-remplissage du dépôt pour un membre** : sans valeur postée, téléphone et ville reprennent ceux du profil (`telephone`, `city` de la session) ; le site web lit la propriété `weblap`, alors que la session stocke `webpage` : il n'est jamais pré-rempli (D33, `templates/forms/ad-placement-form.php:23`, `templates/forms/ad-placement-form.php:76`, `templates/forms/ad-placement-form.php:95`, `admin/include/db-user.php:111-115`, `admin/include/db-user.php:163-166`).
- **Liste prédéfinie ou recherche** : un `list` valide ignore tous les autres critères (`ad-list.php:44-90`).
- **Fil d'Ariane** : avec une sous-région, seule celle-ci apparaît, par un lien mal formé ; sinon la région principale (D25, `templates/ad.php:33-34`).
- **Administrateur sur le site public** : il voit les liens de gestion de toutes les annonces et « Ban user » (`templates/ad.php:100-108`).
- **Envoi à un ami** : sans nom de destinataire, la salutation n'utilise que l'adresse ; sans nom d'expéditeur, la signature reste « (adresse) » faute de variable correcte (D24, `ad-sending.php:49-53`).

### Règles de validation

| Champ | Contrainte | Message exact | Source |
|---|---|---|---|
| `name` (dépôt, création admin) | Obligatoire après `trim(strip_tags())` | Please enter your name. | `ad-placement.php:32-35`, `admin/ad-create.php:38-41` |
| `email` (dépôt, création admin) | Obligatoire | Please enter your email. | `ad-placement.php:44-47`, `admin/ad-create.php:43-46` |
| `email` (dépôt, création admin) | `/^[\.\+_a-z0-9-]+@([0-9a-z][0-9a-z-]*[0-9a-z]\.)+[a-z]{2}[mtgvu]?$/i` | The format of your email is incorrect. | `ad-placement.php:49-52`, `admin/ad-create.php:48-51` |
| `title` (dépôt, création admin) | Obligatoire | Please enter the title. | `ad-placement.php:54-57`, `admin/ad-create.php:53-56` |
| `description` (dépôt, création admin) | Obligatoire après `strip_tags`, sans `trim` | Please enter the description. | `ad-placement.php:66-69`, `admin/ad-create.php:58-61` |
| `description` (dépôt, création admin) | `/^[\s\S]{0,500}$/u` | The description must be max 500 character long. | `ad-placement.php:71-74`, `admin/ad-create.php:63-66` |
| `category` (dépôt, création admin) | Entier ≥ 1 | Please select category. | `ad-placement.php:76-79`, `admin/ad-create.php:68-71` |
| `category` (dépôt, création admin) | `/^[0-9]{0,10}$/` sur une valeur déjà convertie en entier : jamais déclenché | Incorrect category. | `ad-placement.php:81-84`, `admin/ad-create.php:73-76` |
| `region` (dépôt, création admin) | Entier ≥ 1 | Please select region. | `ad-placement.php:100-103`, `admin/ad-create.php:78-81` |
| `region` (dépôt, création admin) | Idem, jamais déclenché | Incorrect region. | `ad-placement.php:105-108`, `admin/ad-create.php:83-86` |
| `expiry` (dépôt, création admin) | Entier ≥ 1 | Please enter the expiry | `ad-placement.php:110-113`, `admin/ad-create.php:88-91` |
| `expiry` (dépôt, création admin) | Idem, jamais déclenché | Incorrect expiry. | `ad-placement.php:115-118`, `admin/ad-create.php:93-96` |
| `webpage` (dépôt, création admin) | Préfixe `http://` puis motif `^((http\|https):\/\/)?[a-z0-9]+([\-\.]{1}[a-z0-9]+)*\.[a-z]{2,5}((:[0-9]{1,5})?\/.*)?$` | The format of webpage is incorrect. | `ad-placement.php:120-125`, `admin/ad-create.php:98-103` |
| `terms` (dépôt) | Case cochée | You should agree with the Terms and Conditions. | `ad-placement.php:141-144` |
| `picture` | Taille non nulle | Bad file. | `admin/include/picture-upload.php:15-18` |
| `picture` | 512 000 octets au plus | The file exceed the limit. | `admin/include/picture-upload.php:20-23` |
| `picture` | `error == UPLOAD_ERR_OK`, `is_uploaded_file`, `move_uploaded_file` réussi | File upload error. | `admin/include/picture-upload.php:25-33`, `admin/include/picture-upload.php:63-66` |
| `picture` | Type MIME déclaré `image/jpeg` | The file is not jpg. | `admin/include/picture-upload.php:48-51` |
| `id` + `code` (activation) | `id` ≥ 1, code non vide, annonce correspondante | Incorrect activation data. | `ad-activation.php:18-22`, `templates/ad-activation.php:12` |
| `id` (consultation) | Annonce existante et active | The requested Ad is inactive or not exist. | `ad.php:15`, `templates/ad.php:125` |
| `id` (impression) | Annonce existante et active | The requested Ad is inactive or not exist! | `ad-print.php:14-16`, `templates/ad-print.php:82` |
| `id` (envoi) | Annonce existante et active | The requested Ad is not exist or inactive! | `ad-sending.php:14`, `templates/ad-sending.php:7-12` |
| `sender_email` (envoi) | Obligatoire | Please enter your email. | `ad-sending.php:27-30` |
| `sender_email` (envoi) | Motif d'e-mail du dépôt | Your email is not valid. | `ad-sending.php:32-35` |
| `recipient_email` (envoi) | Obligatoire | Please enter the recipient email. | `ad-sending.php:37-40` |
| `recipient_email` (envoi) | Motif d'e-mail du dépôt | The recipient email is not valid. | `ad-sending.php:42-45` |
| `id` + `code` (modification) | Annonce correspondante, active ou non | The requested Ad is not exist or inactive! (jamais affiché, D9) | `ad-modification.php:16-18`, `templates/ad-modification.php:7-12` |
| `name` (modification, édition admin) | Obligatoire | Please enter your name. | `ad-modification.php:55-58`, `admin/ad-edit.php:69-72` |
| `title` (modification, édition admin) | Obligatoire | Please enter a title. | `ad-modification.php:60-63`, `admin/ad-edit.php:74-77` |
| `description` (modification, édition admin) | Obligatoire, sans `trim` | Please enter a description. | `ad-modification.php:65-68`, `admin/ad-edit.php:79-82` |
| `description` (modification, édition admin) | `/^[\s\S]{0,500}$/u` | The description should be no more than 500 character. | `ad-modification.php:70-73`, `admin/ad-edit.php:84-87` |
| `category` (modification, édition admin) | Entier ≥ 1 | No category selected. | `ad-modification.php:75-78`, `admin/ad-edit.php:89-92` |
| `category` (modification, édition admin) | Jamais déclenché | The category is incorrect. | `ad-modification.php:80-83`, `admin/ad-edit.php:94-97` |
| `region` (modification, édition admin) | Entier ≥ 1 | No region selected. | `ad-modification.php:85-88`, `admin/ad-edit.php:99-102` |
| `region` (modification, édition admin) | Jamais déclenché | The region is incorrect. | `ad-modification.php:90-93`, `admin/ad-edit.php:104-107` |
| `webpage` (modification, édition admin) | Préfixe `http://` puis motif d'adresse | The format of webpage address is incorrect. | `ad-modification.php:95-100`, `admin/ad-edit.php:109-114` |
| `id` + `code` (prolongation, suppression) | Annonce correspondante et active | The requested Ad is not exist or inactive. (prolongation) / The requested Ad is not exist or inactive! (suppression) | `ad-extension.php:15-17`, `templates/ad-extension.php:25`, `ad-removal.php:18`, `templates/ad-removal.php:13` |
| `extension` (prolongation) | Entier ≥ 1 | Please enter extension. | `ad-extension.php:24-29` |
| `extension` (prolongation) | Jamais déclenché | The format of extension is incorrect. | `ad-extension.php:31-34` |
| `id` (édition admin) | Identifiant > 0 d'une annonce existante | Ad not exist. | `admin/ad-edit.php:26-29` |
| `extend` (édition admin) | Aucune : tout entier accepté, négatif compris | — | `admin/ad-edit.php:55` |

#### Défauts constatés

| # | Défaut | Criticité | Catégorie | Impact | Source |
|---|---|---|---|---|---|
| D1 | `Ad::get_all()` concatène les valeurs des filtres sans échappement, et trois pages publiques sans authentification y passent une entrée : `ad-print.php` l'identifiant brut, `ad-modification.php` et `ad-extension.php` le code (`strip_tags` seulement) ; `?id=0' OR '1'='1` affiche une annonce quelconque, et toute la base est lisible par injection. | Critique | Sécurité | Modéré | `admin/include/db-ad.php:78`, `ad-print.php:12-14`, `ad-modification.php:14-16`, `ad-extension.php:13-15` |
| D2 | Les slugs de catégorie et de région de la recherche sont insérés tels quels dans des sous-requêtes : injection SQL ouverte à tout visiteur (`category=x' OR '1'='1` liste la première catégorie). | Critique | Sécurité | Limité | `ad-list.php:28-29`, `ad-list.php:81`, `ad-list.php:83` |
| D3 | Le dépôt d'un visiteur affiche dans la page, par `debug()`, le corps des e-mails envoyés : liens de gestion avec le code secret, et identifiant et mot de passe du compte créé ; déposer avec l'e-mail d'un tiers donne la main sur un compte créé à son nom et sur l'annonce, sans accès à sa boîte. | Élevée | Sécurité | Limité | `ad-placement.php:225`, `ad-placement.php:229`, `admin/include/common.php:227-233` |
| D4 | L'expiration n'est jamais appliquée : listes, page, impression, envoi et compteurs ne testent que `active = 1`, aucune tâche ne désactive les annonces échues et `expirednotice` n'est jamais écrite. | Élevée | Intégrité des données | Modéré | `ad-list.php:42`, `ad.php:15`, `ad-print.php:14`, `ad-sending.php:14`, `admin/include/common.php:46-48` |
| D5 | La liste `expirys` compare `DATEDIFF(expiry, 2026-11-24)` : la date n'est pas entre apostrophes, MySQL calcule la soustraction, `DATEDIFF` renvoie NULL et la liste est toujours vide, alors que le compteur « Expiries » de la colonne de droite (date citée) compte juste. | Moyenne | Qualité | Limité | `ad-list.php:54`, `admin/include/common.php:48`, `templates/layout/page-right.php:81` |
| D6 | Les filtres de prix visent une colonne `ar` qui n'existe pas (la colonne est `price`) : tout prix minimum positif fait échouer la requête en silence et afficher « No result. » ; le prix maximum teste `min_price` au lieu de `max_price` et n'est jamais appliqué seul. | Moyenne | Qualité | Limité | `ad-list.php:30-31`, `ad-list.php:85-87`, `db-install.sql:41` |
| D7 | La modification par lien ajoute le code sans clé au tableau des champs ; en PHP 5, l'index 0 égale `'extend'`, si bien que chaque modification repousse l'expiration du nombre formé par les chiffres de tête du code (0 si le code commence par une lettre), sans le dire. | Élevée | Intégrité des données | Limité | `ad-modification.php:118`, `admin/include/db-ad.php:170-172` |
| D8 | Modification publique et édition admin présélectionnent `sub_category_id` / `sub_region_id` dès qu'ils existent, or ils valent 0 pour une annonce rattachée à un élément de premier niveau : rien n'est sélectionné, le navigateur envoie la première option et l'enregistrement change la catégorie ou la région sans que l'utilisateur l'ait voulu. | Élevée | Intégrité des données | Limité | `ad-modification.php:26`, `ad-modification.php:29`, `admin/ad-edit.php:37`, `admin/ad-edit.php:40`, `admin/include/db-ad.php:91`, `admin/include/db-ad.php:100` |
| D9 | Pour un identifiant ou un code inconnu, la page de modification construit un panneau mal formé (tableau simple au lieu d'un tableau de panneaux) : le message « The requested Ad is not exist or inactive! » n'apparaît pas, seuls des fragments « E » et « < » s'affichent, et le formulaire vide est présenté quand même. | Moyenne | Qualité | Limité | `templates/ad-modification.php:7-12`, `templates/ad-modification.php:49`, `templates/parts/panels.php:3-11` |
| D10 | La modification par lien ne vérifie pas que l'annonce est active, alors que la prolongation et la suppression l'exigent et que le message d'erreur parle d'annonce « inactive » : une annonce jamais activée se modifie mais ne se supprime pas. | Basse | Qualité | Limité | `ad-modification.php:16`, `ad-extension.php:15`, `ad-removal.php:18` |
| D11 | Le préfixe `http://` est ajouté à toute adresse qui ne commence pas par `http://`, y compris `https://…`, que le motif refuse ensuite : un site web en HTTPS ne peut pas être saisi. | Moyenne | Qualité | Limité | `ad-placement.php:120-122`, `ad-modification.php:95-97`, `admin/ad-create.php:98-100`, `admin/ad-edit.php:109-111` |
| D12 | La durée de parution est la valeur postée, contrôlée seulement comme entier positif : un déposant obtient n'importe quelle durée (1000 jours, par exemple), hors de la liste configurée ; la prolongation par lien accepte de même tout entier positif. | Moyenne | Intégrité des données | Limité | `ad-placement.php:25`, `ad-placement.php:110-118`, `ad-placement.php:157`, `admin/ad-create.php:121`, `ad-extension.php:24-36` |
| D13 | Aucune longueur n'est contrôlée côté serveur hormis la description : titre (60), nom, e-mail, ville, site (50), téléphone et prix (20) sont tronqués en silence par la base ; un e-mail tronqué rompt le lien entre l'annonce et le compte. | Moyenne | Intégrité des données | Limité | `ad-placement.php:15-26`, `db-install.sql:34-46` |
| D14 | Le dépôt d'un visiteur enregistre `user_id` = 0, même quand un compte existe ou vient d'être créé : le rattachement à un membre ne tient qu'à l'égalité des e-mails, recalculée à chaque lecture. | Moyenne | Intégrité des données | Modéré | `ad-placement.php:166`, `ad-placement.php:199`, `admin/include/db-ad.php:55-57` |
| D15 | Le mot de passe du compte créé au dépôt est formé des 6 premiers caractères du code de gestion envoyé dans le même message, et l'activation de l'annonce n'active pas ce compte, contrairement à ce qu'annonce l'e-mail d'inscription. | Moyenne | Sécurité | Limité | `ad-placement.php:197`, `ad-activation.php:22`, `db-install.sql:190` |
| D16 | Téléversement : seul le type MIME déclaré par le client est vérifié, l'extension d'origine est conservée, le fichier est déplacé dans un dossier `0777` de la racine web même après un contrôle échoué ; un fichier illisible comme image fait appeler `throww()`, non définie, d'où une erreur fatale et une page blanche. | Critique | Sécurité | Limité | `admin/include/picture-upload.php:48-80`, `admin/include/thumb.php:42-53` |
| D17 | Supprimer une annonce (lien secret ou administration) ne supprime ni ses fichiers photo ni ses favoris, avis, réponses et signalements, qui restent rattachés à un identifiant absent. | Moyenne | Intégrité des données | Modéré | `ad-removal.php:20`, `admin/ad-list.php:20-25`, `db-install.sql:31-59` |
| D18 | Le désponsoring pose `sponsoredon` à la date du jour au lieu de la vider : la condition `$r = 0 ? '' : date(…)` est une affectation, toujours fausse. | Basse | Qualité | Limité | `admin/ad-list.php:32` |
| D19 | Le formulaire de création en administration n'est pas en `multipart/form-data` : aucune photo ne peut être jointe, et la branche de téléversement inclut un `upload_picture.php` qui n'existe pas. | Moyenne | Qualité | Limité | `admin/ad-create.php:105-112`, `admin/ad-create.php:147` |
| D20 | La création en administration n'enregistre ni date de dépôt, ni `user_id`, ni adresse IP, ni date de modification avant l'activation : l'annonce affiche « Posted on 0000-00-00 » et une photo ajoutée ensuite par l'édition irait dans `upload/0000/00/00/`. | Moyenne | Intégrité des données | Limité | `admin/ad-create.php:124-128`, `admin/ad-edit.php:118-121` |
| D21 | La zone de description de la création en administration contient des tabulations (indentation du gabarit) : laissée « vide », elle passe le contrôle obligatoire et l'annonce est créée avec une description blanche ; en cas d'erreur, la région n'est pas reprise (`$p_regio` inexistante) et le site web est remplacé par la propriété `weblap` de l'administrateur. | Moyenne | Qualité | Limité | `admin/ad-create.php:254-256`, `admin/ad-create.php:210`, `admin/ad-create.php:268` |
| D22 | Aucune valeur n'est échappée à l'affichage : titre, description, nom et site d'une annonce (stockés), phrase de recherche et champs de l'envoi à un ami (renvoyés tels quels, sans même `strip_tags`) sont injectés dans le HTML et dans des attributs. | Élevée | Sécurité | Modéré | `templates/ad.php:39`, `templates/ad.php:54`, `templates/parts/ad-list.php:8-13`, `templates/forms/ad-search-form.php:12`, `templates/forms/ad-sending-form.php:14-31`, `ad-sending.php:21-25` |
| D23 | L'envoi à un ami est ouvert aux anonymes sans limite ni vérification, vers n'importe quelle adresse, avec un nom d'expéditeur libre dans le corps : le site sert de relais d'e-mails non sollicités. | Moyenne | Sécurité | Limité | `ad-sending.php:16-58` |
| D24 | Sans nom d'expéditeur, l'envoi à un ami devait signer avec l'adresse seule, mais affecte une variable `$felado` jamais utilisée : la signature devient « (adresse) » ; le message de succès porte une coquille (« Your ad's  has been succesfuly sent! »). | Basse | Qualité | Limité | `ad-sending.php:52-53`, `templates/ad-sending.php:21` |
| D25 | Le fil d'Ariane d'une annonce en sous-région produit le lien `ad-list.php?region=region=<slug>`, et la région principale n'y figure pas. | Basse | Qualité | Limité | `templates/ad.php:33-34` |
| D26 | La version imprimable teste `$row['sub_category_name']` et `$row['sub_region_name']` avant que `$row` existe : elle affiche toujours la catégorie et la région principales, jamais la sous-catégorie ni la sous-région. | Basse | Qualité | Limité | `templates/ad-print.php:35-36`, `templates/ad-print.php:39` |
| D27 | La version imprimable publie l'e-mail de l'annonceur, que la page d'annonce n'affiche pas : il est récoltable par simple parcours des identifiants. | Moyenne | Sécurité | Limité | `templates/ad-print.php:26`, `templates/ad.php:9-16` |
| D28 | `index.php` teste `count($_SERVER['QUERY_STRING'])`, qui vaut 1 pour toute chaîne : le repli `list=all` n'est jamais appliqué (sans effet visible, une liste sans critère montrant aussi toutes les annonces actives). | Basse | Qualité | Limité | `index.php:10` |
| D29 | Les corps des e-mails d'activation, d'inscription et d'envoi à un ami sont produits par `eval()` sur un modèle stocké en base : quiconque peut modifier ces contenus exécute du code PHP. Retenu `Élevée` plutôt que `Critique` : la modification des modèles est réservée à l'administrateur. | Élevée | Sécurité | Limité | `ad-placement.php:212`, `ad-placement.php:221`, `ad-sending.php:56` |
| D30 | Aucune protection CSRF : suppression par lien, suppression et sponsoring en administration sont de simples GET, dépôt, modification, prolongation, création et édition des POST sans jeton. | Élevée | Sécurité | Modéré | `ad-removal.php:20`, `admin/ad-list.php:20-34`, `ad-placement.php:13`, `ad-modification.php:37`, `ad-extension.php:19`, `admin/ad-edit.php:50` |
| D31 | Le prix est un texte libre, formaté par `str_to_currency()` qui ne gère pas les décimales (« 12.50 » → « $ 12..50 ») ; la liste affiche le prix formaté, l'impression le prix brut. | Basse | Qualité | Limité | `admin/include/common.php:163-188`, `admin/include/db-ad.php:125`, `templates/ad-print.php:29` |
| D32 | L'édition en administration accepte toute valeur de `extend`, négative comprise : l'expiration peut être reculée dans le passé. | Basse | Intégrité des données | Limité | `admin/ad-edit.php:55`, `admin/include/db-ad.php:171` |
| D33 | Le formulaire de dépôt pré-remplit le site web d'un membre avec la propriété de session `weblap`, qui n'existe pas (la session stocke `webpage`) : le site du profil n'est jamais proposé, alors que téléphone et ville le sont. | Basse | Qualité | Limité | `templates/forms/ad-placement-form.php:95`, `admin/include/db-user.php:115` |
| D34 | Le contrôle des bannis au dépôt compare l'e-mail ou l'adresse IP, mais la comparaison sur l'IP ne correspond jamais pour une adresse IPv4 (la colonne `ipaddr` de `user` et de `user_ban` est en `armscii8`, les points y sont stockés `0xA9`) ni pour une IPv6 de plus de 20 caractères (tronquée par `varchar(20)`) ; une IPv6 courte sans point (`::1`) échappe à ces deux causes et n'a pas été essayée (même constat que D32 de `10_users`) ; un banni qui dépose depuis la même adresse IPv4 avec un autre e-mail publie normalement. | Élevée | Sécurité | Étendu | `ad-placement.php:150`, `db-install.sql:215`, `db-install.sql:251` |
| D35 | Le compte créé au dépôt d'un visiteur prend pour identifiant les 6 premiers caractères de l'e-mail sans vérifier qu'il est libre ; l'index `bejnev` sur `username` n'est pas unique, si bien que deux déposants comme `durand.a@…` et `durand.b@…` obtiennent le même identifiant `durand`. | Moyenne | Intégrité des données | Limité | `ad-placement.php:191-209`, `db-install.sql:204`, `db-install.sql:219` |
| D36 | Pour un membre connecté, le contrôle des bannis compare l'e-mail **posté**, que le navigateur seul rend non modifiable, et l'e-mail de la session ne le remplace qu'ensuite ; le bannissement supprime le compte sans fermer sa session : un membre banni encore connecté qui change le champ e-mail publie une annonce active portant son e-mail banni. | Élevée | Sécurité | Limité | `ad-placement.php:150`, `ad-placement.php:160-162`, `ad-placement.php:187`, `templates/forms/ad-placement-form.php:18`, `user-ban.php:25-29` |

## Interfaces exposées

### Endpoints HTTP

| Méthode & chemin | Paramètres attendus | Réponse | Erreurs | Middlewares traversés |
|---|---|---|---|---|
| `GET /index.php` | chaîne de requête quelconque | 302 vers `ad-list.php?<chaîne>` (`index.php:10-12`) | aucun | aucun |
| `GET /ad-placement.php` | aucun | 200, formulaire « Post an Ad » (`templates/ad-placement.php:43-51`) | aucun | Session PHP (`admin/include/config.php:26`) |
| `POST /ad-placement.php` | multipart : `post`, `MAX_FILE_SIZE` (champ caché, `512000`, `templates/forms/ad-placement-form.php:53`), `name`, `email`, `telephone`, `title`, `description`, `picture` (fichier), `category`, `region`, `expiry` (entiers), `price`, `city`, `webpage`, `terms` | 200, panneau de succès et formulaire (`templates/ad-placement.php:9-23`) ; traces `debug()` en tête de page pour un visiteur | 200 avec la liste d'erreurs ; banni : 200 et faux succès 666666 ; fichier illisible comme image : erreur fatale, page blanche (D16) | Session PHP ; `User::is_logged_in()` décide de l'activation ; aucun jeton CSRF ; aucune limitation |
| `GET /ad-activation.php?id=<id>&code=<code>` | `id` (entier), `code` (texte) en `$_GET` | 200, « Your ad has been succesfuly activated. » (`templates/ad-activation.php:4-8`) | 200 « Incorrect activation data. » | aucun contrôle d'identité, code seulement |
| `GET /ad-list.php` | `list` (`all`\|`fresh`\|`expirys`), `description`, `in_description`, `in_id`, `in_title`, `in_name`, `in_webpage`, `in_city`, `in_email`, `category`, `region` (slugs), `min_price`, `max_price`, `id`, `pageID` en `$_GET` ; `name`, `showform`, `showtotal`, `showback` lus puis jamais utilisés (`ad-list.php:15`, `ad-list.php:33-35`) | 200, formulaire de recherche, total et page de 15 annonces (`templates/ad-list.php:12-22`) | 200 « No result. » si vide ; requête invalide (prix, slug piégé) : 200 « No result. » | aucun |
| `GET /ad.php?id=<id>` | `id` (entier) | 200, page de l'annonce (`templates/ad.php:29-119`) | 200 « The requested Ad is inactive or not exist. » | Session (liens de gestion, état favori) |
| `GET /ad-print.php?id=<id>` | `id` brut, non converti (D1) | 200, page imprimable autonome (`templates/ad-print.php:1-87`) | 200 « The requested Ad is inactive or not exist! » | aucun |
| `GET /ad-sending.php?id=<id>` | `id` (`$_REQUEST`, entier) | 200, formulaire « Ad sending by email » | 200 « The requested Ad is not exist or inactive! » (formulaire présent) | aucun |
| `POST /ad-sending.php` | urlencodé : `id`, `sender_email`, `sender_name`, `recipient_email`, `recipient_name`, `send` | 200, « Your ad's  has been succesfuly sent! » (`templates/ad-sending.php:17-22`) | 200 avec messages de validation ; échec de `mail()` non signalé | aucun ; aucune limitation, aucun jeton |
| `GET /ad-modification.php?id=<id>&code=<code>` | `id` (entier), `code` (non échappé, D1) | 200, formulaire pré-rempli | 200, formulaire vide sans message lisible (D9) | code seulement |
| `POST /ad-modification.php?id=<id>&code=<code>` | multipart : `modify` ou `reset`, `name`, `telephone`, `title`, `description`, `category`, `region`, `price`, `city`, `webpage`, `picture`, `del_picture` | 200, « Your ad has been succesfuly modified! » | 200 avec messages de validation | code seulement ; aucun jeton |
| `GET /ad-extension.php?id=<id>&code=<code>` | `id`, `code` (non échappé, D1) | 200, formulaire « Ad extension » | 200 « The requested Ad is not exist or inactive. » sans formulaire | code seulement |
| `POST /ad-extension.php?id=<id>&code=<code>` | `extension` (entier), `extend` (bouton) | 200, « Your ad's expiry has been succesfuly extended. » | 200 « Please enter extension. » | code seulement ; aucun jeton |
| `GET /ad-removal.php?id=<id>&code=<code>` | `id`, `code` | 200, « Your ad has been succesfuly deleted! » | 200 « The requested Ad is not exist or inactive! » | code seulement ; aucun jeton |
| `GET /admin/ad-list.php` | `pageID`, `d` (suppression), `o` + `r` (sponsoring), `t` (horodatage ignoré) | 200, tableau des annonces | 302 vers `index.php` si non administrateur | Garde administrateur (`admin/ad-list.php:15-18`) ; aucun jeton |
| `GET /admin/ad-create.php` | aucun | 200, formulaire de création | 302 si non administrateur | Garde administrateur |
| `POST /admin/ad-create.php` | urlencodé : `ad_create`, `name`, `email`, `telephone`, `title`, `description`, `category`, `region`, `expiry`, `price`, `city`, `webpage` | 200, « Ad  created succesfuly. » et lien d'édition | 200 avec `ul.errors` ; 302 si non administrateur | Garde administrateur ; aucun jeton |
| `GET /admin/ad-edit.php?id=<id>` | `id` (`$_REQUEST`, entier) | 200, formulaire pré-rempli, ou champ « Id » seul | 200 « Ad not exist. » ; 302 si non administrateur | Garde administrateur |
| `POST /admin/ad-edit.php` | multipart : `id`, `ad_edit` ou `reset` ou `ad_get`, champs de l'annonce, `extend`, `picture`, `del_picture` | 200, « The Ad succesfuly modified. » | 200 avec `ul.errors` ; 302 si non administrateur | Garde administrateur ; aucun jeton |

### Contrôle d'accès

| Action ou route | `ACT-visitor` | `ACT-ad-link-holder` | `ACT-member` | `ACT-admin` | Contrôle |
|---|---|---|---|---|---|
| Déposer une annonce (`ad-placement.php`) | autorisé, annonce inactive + compte | autorisé | autorisé, annonce active, nom et e-mail de la session | autorisé, comme un membre | aucun contrôle ; branchement sur la session : `ad-placement.php:160`, `ad-placement.php:185` ; bannis par e-mail ou IP : `ad-placement.php:150` (l'IP ne joue pas pour une IPv4 ni une IPv6 longue, D34 ; pour un membre connecté, c'est l'e-mail posté qui est comparé, D36) |
| Activer une annonce (`ad-activation.php`) | refusé sans le code | autorisé avec le code | refusé sans le code | refusé sans le code | code secret seulement : `ad-activation.php:22` |
| Lister et chercher (`ad-list.php`, `index.php`) | autorisé | autorisé | autorisé | autorisé | aucun contrôle : `ad-list.php:10-104` |
| Consulter une annonce (`ad.php`) | autorisé (annonce active) | autorisé | autorisé | autorisé | aucun contrôle : `ad.php:15` |
| Voir les liens Modify / Extend / Remove | non | non (sauf connecté avec l'e-mail de l'annonce) | si l'e-mail de session est celui de l'annonce | toujours | `templates/ad.php:100` |
| Voir « Ban user » | non | non | non | oui | `templates/ad.php:106` |
| Imprimer (`ad-print.php`) | autorisé | autorisé | autorisé | autorisé | aucun contrôle : `ad-print.php:12-14` |
| Envoyer à un ami (`ad-sending.php`) | autorisé | autorisé | autorisé | autorisé | aucun contrôle : `ad-sending.php:16` |
| Modifier (`ad-modification.php`) | refusé sans le code | autorisé, annonce active ou non | autorisé avec le code | autorisé avec le code (lien affiché) | code secret seulement : `ad-modification.php:16` |
| Prolonger (`ad-extension.php`) | refusé sans le code | autorisé, annonce active | autorisé avec le code | autorisé avec le code | code secret seulement : `ad-extension.php:15` |
| Supprimer par lien (`ad-removal.php`) | refusé sans le code | autorisé, annonce active | autorisé avec le code | autorisé avec le code | code secret seulement : `ad-removal.php:18` |
| Liste, suppression, sponsoring admin (`admin/ad-list.php`) | redirigé | redirigé | redirigé | autorisé, toutes annonces | `admin/ad-list.php:15-18` |
| Création admin (`admin/ad-create.php`) | redirigé | redirigé | redirigé | autorisé | `admin/ad-create.php:15-18` |
| Édition admin (`admin/ad-edit.php`) | redirigé | redirigé | redirigé | autorisé, toutes annonces | `admin/ad-edit.php:15-18` |

- La propriété d'une annonce n'est jamais vérifiée côté serveur : elle ne décide que de l'affichage des liens (`templates/ad.php:100`) ; détenir le code suffit (`ad-modification.php:16`). Le code est visible de tout utilisateur qui voit les liens, et de quiconque dépose au nom d'un tiers (D3).
- L'administrateur est l'utilisateur d'identifiant 1, sans notion de rôle (`admin/include/db-user.php:173-177`) ; la garde précède tout traitement et est suivie d'un `exit`.
- Un banni n'est arrêté qu'au dépôt, et seulement par son e-mail ; il consulte, envoie et, s'il a un lien, gère ses annonces (`ad-placement.php:150`). Un membre banni dont la session est encore ouverte n'est pas arrêté du tout : il garde ses droits de membre et peut publier en changeant l'e-mail posté (`admin/include/db-user.php:125-128`, `ad-placement.php:160-162`, D36).

### Pages & routes frontend

| Route | Composant racine | Composants enfants | Gardes | États visuels | Source |
|---|---|---|---|---|---|
| `/index.php` | `index.php` | aucun | aucune | aucun : redirection | `index.php:10-12` |
| `/ad-placement.php` | `templates/ad-placement.php` | `templates/layout/page-top.php`, `templates/parts/panels.php`, `templates/forms/ad-placement-form.php`, `templates/parts/select-region.php`, `templates/parts/select-category.php`, `templates/layout/page-right.php`, `templates/layout/page-footer.php` | aucune | défaut, défaut membre (nom et e-mail en lecture seule), erreurs, succès membre, succès visiteur (avec traces de débogage) ; ni chargement, ni vide | `templates/ad-placement.php:1-55` |
| `/ad-activation.php` | `templates/ad-activation.php` | `templates/layout/page-top.php`, `templates/parts/panels.php`, `templates/layout/page-right.php`, `templates/layout/page-footer.php` | aucune | succès, données incorrectes | `templates/ad-activation.php:1-27` |
| `/ad-list.php` | `templates/ad-list.php` | `templates/layout/page-top.php`, `templates/forms/ad-search-form.php`, `templates/parts/panels.php`, `templates/parts/ad-list.php`, `templates/layout/page-right.php`, `templates/layout/page-footer.php` (liens du Pager, affichés dès que `$pager` existe : pagination de 15 navigable) | aucune | liste, vide (« No result. »), formulaire masqué (cookie) ; aucun état d'erreur distinct | `templates/ad-list.php:1-28`, `templates/layout/page-footer.php:2-4` |
| `/ad.php` | `templates/ad.php` | `templates/layout/page-top.php`, `templates/parts/reviews.php`, `templates/parts/panels.php`, `templates/layout/page-right.php`, `templates/layout/page-footer.php` | aucune ; liens de gestion selon la session | annonce, introuvable, avec ou sans liens de gestion, avis vides (« No reviews yet. ») | `templates/ad.php:1-138` |
| `/ad-print.php` | `templates/ad-print.php` | aucun (page autonome) | aucune | annonce, introuvable | `templates/ad-print.php:1-87` |
| `/ad-sending.php` | `templates/ad-sending.php` | `templates/layout/page-top.php`, `templates/parts/panels.php`, `templates/forms/ad-sending-form.php`, `templates/layout/page-right.php`, `templates/layout/page-footer.php` | aucune | défaut, introuvable (avec formulaire), erreurs, succès | `templates/ad-sending.php:1-53` |
| `/ad-modification.php` | `templates/ad-modification.php` | `templates/layout/page-top.php`, `templates/parts/panels.php`, `templates/forms/ad-modification-form.php`, `templates/parts/select-region.php`, `templates/parts/select-category.php`, `templates/layout/page-right.php`, `templates/layout/page-footer.php` | code secret | défaut, erreurs, succès, introuvable (formulaire vide, message illisible, D9) | `templates/ad-modification.php:1-57` |
| `/ad-extension.php` | `templates/ad-extension.php` | `templates/layout/page-top.php`, `templates/parts/panels.php`, `templates/forms/ad-extension-form.php`, `templates/layout/page-right.php`, `templates/layout/page-footer.php` | code secret, annonce active | défaut, erreur, succès, introuvable (sans formulaire) | `templates/ad-extension.php:1-44` |
| `/ad-removal.php` | `templates/ad-removal.php` | `templates/layout/page-top.php`, `templates/parts/panels.php`, `templates/layout/page-right.php`, `templates/layout/page-footer.php` | code secret, annonce active | succès, introuvable | `templates/ad-removal.php:1-29` |
| `/admin/ad-list.php` | `admin/ad-list.php` | `admin/page-header.php`, `admin/page-left.php`, liens PEAR Pager, `admin/page-footer.php` | administrateur (id 1), sinon redirection vers `index.php` | liste, vide (« No records. ») ; aucun message après suppression ou sponsoring | `admin/ad-list.php:45-110` |
| `/admin/ad-create.php` | `admin/ad-create.php` | `admin/page-header.php`, `admin/page-left.php`, formulaire `#form_ad_create`, `admin/page-footer.php` | administrateur (id 1) | défaut, erreurs (`ul.errors`), succès (`p.success`) | `admin/ad-create.php:137-281` |
| `/admin/ad-edit.php` | `admin/ad-edit.php` | `admin/page-header.php`, `admin/page-left.php`, formulaire `#form_ad_edit`, `admin/page-footer.php` | administrateur (id 1) | recherche par Id, inexistante, édition, erreurs, succès | `admin/ad-edit.php:145-312` |

### Écrans et états

| Écran | État | Feature | Comment l'atteindre | Ce qui l'atteste | Règle | Source |
|---|---|---|---|---|---|---|
| `depot-annonce` | `defaut` | `01_ad_placement` | Sans être connecté, cliquer « Post an Ad » | Formulaire « Post an Ad », case « I agree with the Terms & Conditions » cochée, mention « You'll receive our email newsletters and account updates. », bouton « Post » | R1 | `templates/forms/ad-placement-form.php:5-117` |
| `depot-annonce` | `defaut-membre` | `01_ad_placement` | Connecté comme membre, cliquer « Post an Ad » | Nom et e-mail du membre pré-remplis en lecture seule | R6 | `templates/forms/ad-placement-form.php:13-18` |
| `depot-annonce` | `vide-soumis` | `01_ad_placement` | Cliquer « Post » sans rien saisir | « Please enter your name. », « Please enter your email. », « Please enter the title. », « Please enter the description. » sous « Please correct the following errors » | R1 | `ad-placement.php:32-69`, `templates/ad-placement.php:24-35` |
| `depot-annonce` | `email-invalide` | `01_ad_placement` | Saisir un e-mail sans domaine valide | « The format of your email is incorrect. » | R1 | `ad-placement.php:49-52` |
| `depot-annonce` | `description-trop-longue` | `01_ad_placement` | Saisir une description de 501 caractères | « The description must be max 500 character long. » | R1 | `ad-placement.php:71-74` |
| `depot-annonce` | `conditions-refusees` | `01_ad_placement` | Décocher les conditions et envoyer un formulaire complet | « You should agree with the Terms and Conditions. » | R1 | `ad-placement.php:141-144` |
| `depot-annonce` | `site-https-refuse` | `01_ad_placement` | Saisir un site web en `https://` | « The format of webpage is incorrect. » | D11 | `ad-placement.php:120-125` |
| `depot-annonce` | `image-non-jpg` | `01_ad_placement` | Joindre un fichier déclaré autrement qu'en JPEG | « The file is not jpg. » | R3 | `admin/include/picture-upload.php:48-51` |
| `depot-annonce` | `banni-leurre` | `01_ad_placement` | Sans être connecté, déposer avec un e-mail banni (une adresse IP bannie ne déclenche pas le leurre, D34) (à fournir : suppose un bannissement préalable) | « Your ad has been placed successfuly!(Id: 666666) » | R4 | `ad-placement.php:150-152` |
| `depot-annonce` | `succes-visiteur` | `01_ad_placement` | Sans être connecté, envoyer un formulaire complet | « Your ad has been placed successfuly!(Id: N) » et « We have sent an email with the details of how you can activate your Ad. » ; en tête de page, le texte des e-mails (D3) | R9 | `templates/ad-placement.php:17-22`, `ad-placement.php:225` |
| `depot-annonce` | `succes-membre` | `01_ad_placement` | Connecté, envoyer un formulaire complet | « Your ad has been placed successfuly! » et le lien « See Ad » | R9 | `templates/ad-placement.php:11-16` |
| `activation-annonce` | `succes` | `02_ad_activation` | Suivre le lien d'activation reçu après un dépôt de visiteur | « Your ad has been succesfuly activated. » et « See the Ad » | R10 | `templates/ad-activation.php:4-8` |
| `activation-annonce` | `donnees-incorrectes` | `02_ad_activation` | Ouvrir le lien d'activation avec un code erroné | « Incorrect activation data. » | R10 | `templates/ad-activation.php:10-13` |
| `liste-annonces` | `defaut` | `03_ad_listing` | Ouvrir le site, ou cliquer « All » dans les compteurs | « N ads found », les annonces avec vignette, titre, extrait et « More >> » | R11 | `templates/forms/ad-search-form.php:85`, `templates/parts/ad-list.php:3-23` |
| `liste-annonces` | `recherche` | `03_ad_listing` | Chercher « Molestie » dans les titres | L'annonce « Molestie velit consectetur » et la case « Title » cochée | R13 | `ad-list.php:66`, `templates/forms/ad-search-form.php:20` |
| `liste-annonces` | `aucun-resultat` | `03_ad_listing` | Chercher une phrase qu'aucun titre ne commence | « No result. » et « 0 ads found » | R17 | `templates/ad-list.php:4-9` |
| `liste-annonces` | `filtre-prix` | `03_ad_listing` | Saisir un prix minimum de 1 et chercher | « No result. » même quand des annonces ont un prix | D6 | `ad-list.php:85` |
| `liste-annonces` | `expirant-aujourdhui` | `03_ad_listing` | Cliquer « Expiries » dans les compteurs | « No result. », quel que soit le compteur | D5 | `ad-list.php:54` |
| `annonce` | `visiteur` | `04_ad_view` | Sans être connecté, cliquer une annonce de la liste | Titre, tableau « Id », « Posted on », « Expires on », « Posted by », outils « Print », « Send by Email », « Respond », « Review », « Report abuse », sans « Modify » | R19 | `templates/ad.php:39-99` |
| `annonce` | `proprietaire` | `04_ad_view` | Connecté avec l'e-mail de l'annonce, ouvrir l'annonce | Liens « Modify », « Extend », « Remove » | R20 | `templates/ad.php:100-105` |
| `annonce` | `administrateur` | `04_ad_view` | Connecté comme administrateur, ouvrir une annonce | Liens de gestion et « Ban user » | R20 | `templates/ad.php:106-108` |
| `annonce` | `introuvable` | `04_ad_view` | Ouvrir une annonce inconnue ou inactive | « The requested Ad is inactive or not exist. » | R19 | `templates/ad.php:121-128` |
| `impression-annonce` | `defaut` | `05_ad_print` | Cliquer « Print » sur une annonce | Lien « Print », vignette, lignes « Posted by », « Email », « Title », « Exipiry », « Category », « Region » | R22 | `templates/ad-print.php:22-78` |
| `impression-annonce` | `introuvable` | `05_ad_print` | Ouvrir l'impression d'une annonce inconnue | « The requested Ad is inactive or not exist! » | R22 | `templates/ad-print.php:80-82` |
| `envoi-annonce` | `defaut` | `06_ad_sending` | Cliquer « Send by Email » sur une annonce | Formulaire « Ad sending by email » : « Your email », « Your name », « Recipient email », « Recipient name », « Send » | R23 | `templates/forms/ad-sending-form.php:5-42` |
| `envoi-annonce` | `vide-soumis` | `06_ad_sending` | Cliquer « Send » sans rien saisir | « Please enter your email. » et « Please enter the recipient email. » | R23 | `ad-sending.php:27-40` |
| `envoi-annonce` | `emails-invalides` | `06_ad_sending` | Saisir deux adresses mal formées | « Your email is not valid. » et « The recipient email is not valid. » | R23 | `ad-sending.php:32-45` |
| `envoi-annonce` | `succes` | `06_ad_sending` | Saisir deux adresses valides et envoyer | « Your ad's  has been succesfuly sent! », liens « Back » et « See Ad » | R23 | `templates/ad-sending.php:17-22` |
| `envoi-annonce` | `introuvable` | `06_ad_sending` | Ouvrir l'envoi d'une annonce inconnue | « The requested Ad is not exist or inactive! », suivi du formulaire | R23 | `templates/ad-sending.php:7-12`, `templates/ad-sending.php:45` |
| `modification-annonce` | `defaut` | `07_ad_modification` | Depuis sa propre annonce, cliquer « Modify » | Formulaire « Ad modification » pré-rempli, e-mail et expiration grisés, lien « Extend > > », boutons « Modify » et « Reset » | R24 | `templates/forms/ad-modification-form.php:5-99` |
| `modification-annonce` | `vide-soumis` | `07_ad_modification` | Vider nom, titre et description, puis « Modify » | « Please enter your name. », « Please enter a title. », « Please enter a description. » | R24 | `ad-modification.php:55-68` |
| `modification-annonce` | `site-https-refuse` | `07_ad_modification` | Saisir un site web en `https://`, puis « Modify » | « The format of webpage address is incorrect. » | D11 | `ad-modification.php:95-100` |
| `modification-annonce` | `succes` | `07_ad_modification` | Modifier le titre de sa propre annonce, puis « Modify » | « Your ad has been succesfuly modified! » et « See the Ad » | R24 | `templates/ad-modification.php:18-23` |
| `modification-annonce` | `introuvable` | `07_ad_modification` | Ouvrir le lien de modification avec un code erroné | Formulaire « Ad modification » vide, sans le message « The requested Ad is not exist or inactive! » | D9 | `templates/ad-modification.php:7-12` |
| `prolongation-annonce` | `defaut` | `08_ad_extension` | Depuis sa propre annonce, cliquer « Extend » | Formulaire « Ad extension » avec l'identifiant, l'expiration actuelle et la liste des durées | R27 | `templates/forms/ad-extension-form.php:5-47` |
| `prolongation-annonce` | `succes` | `08_ad_extension` | Choisir une durée et cliquer « Extend » | « Your ad's expiry has been succesfuly extended. » | R27 | `templates/ad-extension.php:6-10` |
| `prolongation-annonce` | `introuvable` | `08_ad_extension` | Ouvrir le lien de prolongation avec un code erroné | « The requested Ad is not exist or inactive. », sans formulaire | R27 | `templates/ad-extension.php:22-26` |
| `suppression-annonce` | `succes` | `09_ad_removal` | Depuis sa propre annonce, cliquer « Remove » et confirmer | « Your ad has been succesfuly deleted! » et « Thank you for using our service. » | R28 | `templates/ad-removal.php:5-9` |
| `suppression-annonce` | `introuvable` | `09_ad_removal` | Ouvrir le lien de suppression avec un code erroné | « The requested Ad is not exist or inactive! » | R28 | `templates/ad-removal.php:10-14` |
| `admin-annonces` | `defaut` | `10_admin_ad_list` | Se connecter à l'administration puis ouvrir la liste des annonces | Tableau « Id », « Picture », « Name », « Title », « Active », « Posted On », « Last Modified On », « Sponsored », « Operations » ; liens Edit, Delete, Sponzor, Desponzor | R30 | `admin/ad-list.php:59-95` |
| `admin-annonces` | `vide` | `10_admin_ad_list` | Ouvrir la liste sans aucune annonce (à fournir : supposerait de vider la table) | « No records. » | R30 | `admin/ad-list.php:75` |
| `admin-annonces` | `acces-refuse` | `10_admin_ad_list` | Ouvrir la liste sans être connecté | Le formulaire de connexion de l'administration (« Login », « Lost password ») | R29 | `admin/ad-list.php:15-18` |
| `admin-annonces` | `apres-suppression` | `10_admin_ad_list` | Cliquer « Delete » sur une annonce et confirmer | La liste se réaffiche sans la ligne, sans message | R31 | `admin/ad-list.php:20-25` |
| `admin-annonces` | `apres-sponsoring` | `11_admin_ad_sponsoring` | Cliquer « Sponzor » sur une annonce | La liste se réaffiche, la ligne porte « 1 » en « Sponsored » et passe en tête | R32 | `admin/ad-list.php:27-34`, `admin/ad-list.php:87` |
| `admin-annonce-creation` | `defaut` | `12_admin_ad_create` | Choisir « Create » dans le groupe « Ad » du menu | Titre « Create Ad », champs Name, Email, Telephone, Title, Expiry, Picture, Region, Category, City, Description, Price, Webpage, bouton « Create » | R33 | `admin/ad-create.php:147-275` |
| `admin-annonce-creation` | `vide-soumis` | `12_admin_ad_create` | Cliquer « Create » sans rien saisir | « Please enter your name. », « Please enter your email. », « Please enter the title. », sans message sur la description (D21) | R33 | `admin/ad-create.php:38-61` |
| `admin-annonce-creation` | `succes` | `12_admin_ad_create` | Remplir les champs obligatoires et cliquer « Create » | « Ad  created succesfuly.( id: N ) » | R33 | `admin/ad-create.php:159` |
| `admin-annonce-creation` | `description-vide-acceptee` | `12_admin_ad_create` | Remplir nom, e-mail et titre sans toucher à la description, puis « Create » | « created succesfuly. » | D21 | `admin/ad-create.php:254-256` |
| `admin-annonce-edition` | `sans-id` | `13_admin_ad_edit` | Choisir « Edit » dans le groupe « Ad » du menu | Titre « Edit Ad », un champ « Id » et un bouton « Edit » | R34 | `admin/ad-edit.php:171-178` |
| `admin-annonce-edition` | `inexistante` | `13_admin_ad_edit` | Ouvrir l'édition d'un identifiant inconnu | « Ad not exist. » et le champ « Id » | R34 | `admin/ad-edit.php:26-29` |
| `admin-annonce-edition` | `defaut` | `13_admin_ad_edit` | Cliquer « Edit » sur une annonce de la liste | « Edit Ad ( id: N ) », photo actuelle, liste « Extend » (0 et les durées), boutons « Modify » et « Reset » | R34 | `admin/ad-edit.php:157`, `admin/ad-edit.php:182-302` |
| `admin-annonce-edition` | `vide-soumis` | `13_admin_ad_edit` | Vider nom, titre et description, puis « Modify » | « Please enter your name. », « Please enter a title. », « Please enter a description. » | R34 | `admin/ad-edit.php:69-82` |
| `admin-annonce-edition` | `succes` | `13_admin_ad_edit` | Modifier le titre d'une annonce, puis « Modify » | « The Ad succesfuly modified. » | R34 | `admin/ad-edit.php:167` |

## Scénarios et règles d'acceptation

### `01_ad_placement` — Dépôt d'une annonce

**SC-01_ad_placement-01** — Déposer une annonce sans compte
- **Acteur** : `ACT-visitor`
- **Déclencheur** : clic sur « Post an Ad », puis « Post »
- **Préconditions** : aucune session ; au moins une catégorie, une région et une durée ; e-mail et adresse IP absents de la liste des bannis
- **Étapes** : le visiteur saisit nom, e-mail, titre, description, choisit catégorie, région et durée, laisse les conditions cochées, joint éventuellement une photo JPEG et clique « Post ».
- **Résultat attendu** : « Your ad has been placed successfuly!(Id: N) » et « We have sent an email with the details of how you can activate your Ad. » ; en tête de page, le texte des e-mails envoyés (D3).
- **Postconditions** : une annonce inactive, `user_id` = 0, code secret, expiration = aujourd'hui + durée ; si l'e-mail est inconnu, un compte inactif (identifiant et mot de passe dérivés) ; e-mails « Ad activation (Id: N) » et, pour un nouveau compte, « Registration ».
- **Variantes et erreurs** : champs manquants ou invalides → liste d'erreurs, formulaire réaffiché ; déposant banni → faux succès 666666 ; fichier non image → page blanche (D16).
- **Source** : `ad-placement.php:13-233`, `templates/ad-placement.php:7-37`

- `RA-01_ad_placement-01` — Étant donné un visiteur qui remplit correctement le formulaire, quand il clique « Post », alors « Your ad has been placed successfuly!(Id: N) » et « We have sent an email with the details of how you can activate your Ad. » s'affichent et l'annonce est enregistrée inactive — *observé*
- `RA-01_ad_placement-02` — Étant donné un visiteur dont l'e-mail n'a pas de compte, quand il dépose, alors un compte inactif est créé avec pour identifiant les 6 premiers caractères avant `@` et pour mot de passe les 6 premiers caractères du code de l'annonce (D15) — *à confirmer*
- `RA-01_ad_placement-03` — Étant donné un dépôt de visiteur, quand l'annonce est créée, alors un e-mail « Ad activation (Id: N) » part vers l'adresse saisie avec les liens d'activation, de modification, de prolongation et de suppression — *observé*
- `RA-01_ad_placement-04` — Étant donné un dépôt de visiteur réussi, quand la page s'affiche, alors le texte des e-mails, code secret et mot de passe compris, apparaît en tête de page (D3) — *à confirmer*
- `RA-01_ad_placement-05` — Étant donné un dépôt de visiteur, quand l'annonce est enregistrée, alors elle ne porte aucun identifiant de membre, même si un compte porte son e-mail (D14) — *à confirmer*
- `RA-01_ad_placement-06` — Étant donné un dépôt réussi avec la durée « 1 week », quand l'annonce est enregistrée, alors son expiration tombe 7 jours après la date du jour — *observé*
- `RA-01_ad_placement-07` — Étant donné un formulaire envoyé vide, quand le visiteur clique « Post », alors « Please enter your name. », « Please enter your email. », « Please enter the title. » et « Please enter the description. » s'affichent sous « Please correct the following errors » et rien n'est créé — *observé*
- `RA-01_ad_placement-08` — Étant donné un e-mail mal formé, quand le formulaire est envoyé, alors « The format of your email is incorrect. » s'affiche — *observé*
- `RA-01_ad_placement-09` — Étant donné une description de 501 caractères, quand le formulaire est envoyé, alors « The description must be max 500 character long. » s'affiche — *observé*
- `RA-01_ad_placement-10` — Étant donné la case des conditions décochée, quand le formulaire est envoyé, alors « You should agree with the Terms and Conditions. » s'affiche — *observé*
- `RA-01_ad_placement-11` — Étant donné un site web saisi en `https://`, quand le formulaire est envoyé, alors « The format of webpage is incorrect. » s'affiche (D11) — *à confirmer*
- `RA-01_ad_placement-12` — Étant donné un fichier joint déclaré autrement qu'en JPEG, quand le formulaire est envoyé, alors « The file is not jpg. » s'affiche — *observé*
- `RA-01_ad_placement-13` — Étant donné un fichier qui n'est pas une image mais porte l'extension `.jpg`, quand le formulaire est envoyé, alors la page est blanche et aucune annonce n'est créée (D16) — *à confirmer*
- `RA-01_ad_placement-14` — Étant donné un e-mail banni, quand le formulaire valide est envoyé, alors « Your ad has been placed successfuly!(Id: 666666) » s'affiche et rien n'est créé — *observé*
- `RA-01_ad_placement-15` — Étant donné une durée postée de 1000 jours, absente de la liste, quand le dépôt est accepté, alors l'annonce expire 1000 jours plus tard (D12) — *à confirmer*
- `RA-01_ad_placement-16` — Étant donné un téléphone de 25 chiffres, quand le dépôt est accepté, alors seuls les 20 premiers sont enregistrés, sans message (D13) — *à confirmer*
- `RA-01_ad_placement-17` — Étant donné une photo JPEG valide, quand le dépôt est accepté, alors la photo et sa vignette sont servies depuis le dossier du jour de dépôt — *observé*

**SC-01_ad_placement-02** — Déposer une annonce en étant connecté
- **Acteur** : `ACT-member` (aussi `ACT-admin`)
- **Déclencheur** : clic sur « Post an Ad », puis « Post »
- **Préconditions** : session ouverte
- **Étapes** : le formulaire présente nom et e-mail du membre en lecture seule ; il remplit le reste et clique « Post ».
- **Résultat attendu** : « Your ad has been placed successfuly! » et « See Ad ».
- **Postconditions** : une annonce active, au nom et à l'e-mail de la session, portant l'identifiant du membre ; aucun e-mail.
- **Variantes et erreurs** : mêmes erreurs de validation qu'un visiteur.
- **Source** : `ad-placement.php:160-187`, `templates/ad-placement.php:11-16`, `templates/forms/ad-placement-form.php:13-18`

- `RA-01_ad_placement-18` — Étant donné un membre connecté, quand il ouvre le dépôt, alors son nom et son e-mail sont pré-remplis en lecture seule — *observé*
- `RA-01_ad_placement-19` — Étant donné un membre connecté qui envoie un nom et un e-mail différents de son profil, quand le dépôt est accepté, alors l'annonce porte le nom, l'e-mail et l'identifiant de la session — *observé*
- `RA-01_ad_placement-20` — Étant donné un membre connecté, quand son dépôt est accepté, alors l'annonce est active aussitôt, « See Ad » mène à sa page et aucun e-mail n'est envoyé — *observé*
- `RA-01_ad_placement-21` — Étant donné un membre connecté dont l'e-mail est banni, quand son dépôt valide est envoyé, alors « Your ad has been placed successfuly! » s'affiche avec un lien « See Ad » vers `ad.php?id=666666`, et rien n'est créé (R4) — *observé*
- `RA-01_ad_placement-22` — Étant donné un visiteur dont l'adresse IP est celle d'un compte banni mais dont l'e-mail n'est pas banni, quand il dépose une annonce valide, alors l'annonce est créée normalement (« Your ad has been placed successfuly!(Id: » suivi d'un vrai identifiant) : le bannissement par IP ne bloque pas le dépôt (D34) — *à confirmer*
- `RA-01_ad_placement-23` — Étant donné deux visiteurs sans compte dont les e-mails commencent par les mêmes 6 caractères, quand ils déposent chacun une annonce, alors deux comptes de même identifiant sont créés (D35) — *à confirmer*
- `RA-01_ad_placement-24` — Étant donné un membre banni dont la session est encore ouverte, quand il dépose une annonce valide en remplaçant l'e-mail du formulaire par une adresse non bannie, alors l'annonce est créée active avec l'e-mail banni de sa session (D36) — *à confirmer*

### `02_ad_activation` — Activation par lien

**SC-02_ad_activation-01** — Activer une annonce déposée sans compte
- **Acteur** : `ACT-ad-link-holder`
- **Déclencheur** : clic sur le lien d'activation de l'e-mail
- **Préconditions** : annonce déposée par un visiteur, identifiant et code connus
- **Étapes** : le lien ouvre `ad-activation.php?id=N&code=…`.
- **Résultat attendu** : « Your ad has been succesfuly activated. » et « See the Ad ».
- **Postconditions** : `active = 1`, dates d'activation et de modification à maintenant ; le compte créé au dépôt reste inactif (D15).
- **Variantes et erreurs** : identifiant ou code erroné, code absent → « Incorrect activation data. ».
- **Source** : `ad-activation.php:12-24`, `templates/ad-activation.php:4-14`

- `RA-02_ad_activation-01` — Étant donné le lien d'activation exact, quand il est ouvert, alors « Your ad has been succesfuly activated. » s'affiche et l'annonce devient visible dans les listes — *observé*
- `RA-02_ad_activation-02` — Étant donné un code erroné, quand le lien est ouvert, alors « Incorrect activation data. » s'affiche et l'annonce reste inactive — *observé*
- `RA-02_ad_activation-03` — Étant donné une annonce activée par son lien, quand le compte créé au dépôt est consulté, alors il est toujours inactif (D15) — *à confirmer*
- `RA-02_ad_activation-04` — Étant donné une annonce déjà active, quand le lien est rouvert, alors l'activation est refaite et l'annonce redevient « fraîche » — *observé*

### `03_ad_listing` — Liste et recherche des annonces

**SC-03_ad_listing-01** — Parcourir les annonces
- **Acteur** : `ACT-visitor` (tous les acteurs)
- **Déclencheur** : ouverture du site, clic sur « Home » ou sur un compteur
- **Préconditions** : aucune
- **Étapes** : `index.php` redirige vers la liste ; le visiteur feuillette les pages de 15.
- **Résultat attendu** : « N ads found » et les annonces actives, sponsorisées d'abord, puis de la plus récemment modifiée à la plus ancienne.
- **Postconditions** : aucune écriture.
- **Variantes et erreurs** : « Fresh » → modifiées aujourd'hui ; « Expiries » → toujours vide (D5) ; aucune annonce → « No result. ».
- **Source** : `index.php:10-12`, `ad-list.php:42-104`, `templates/ad-list.php:3-26`

- `RA-03_ad_listing-01` — Étant donné des annonces actives, quand un visiteur ouvre la liste, alors il voit « N ads found », N étant le nombre d'annonces actives, et 15 annonces par page au plus — *observé*
- `RA-03_ad_listing-02` — Étant donné une annonce active dont la date d'expiration est passée, quand la liste s'affiche, alors l'annonce y figure (D4) — *à confirmer*
- `RA-03_ad_listing-03` — Étant donné une annonce sponsorisée, quand la liste s'affiche, alors elle apparaît avant les autres — *observé*
- `RA-03_ad_listing-04` — Étant donné une annonce qui expire aujourd'hui, quand le visiteur clique « Expiries », alors la liste affiche « No result. » alors que le compteur l'a comptée (D5) — *à confirmer*
- `RA-03_ad_listing-05` — Étant donné l'ouverture de la racine du site, quand `index.php` répond, alors il redirige vers `ad-list.php` avec la même chaîne de requête — *observé*

**SC-03_ad_listing-02** — Chercher une annonce
- **Acteur** : `ACT-visitor` (tous les acteurs)
- **Déclencheur** : clic sur « Search »
- **Préconditions** : aucune
- **Étapes** : le visiteur saisit une phrase, coche des champs, choisit région, catégorie, prix, et lance la recherche.
- **Résultat attendu** : les annonces actives dont un champ coché commence par la phrase, dans la catégorie et la région choisies (enfants compris).
- **Postconditions** : aucune écriture.
- **Variantes et erreurs** : aucune case cochée → recherche dans la description ; prix minimum → « No result. » (D6) ; prix maximum seul → ignoré (D6).
- **Source** : `ad-list.php:13-100`, `templates/forms/ad-search-form.php:1-95`

- `RA-03_ad_listing-06` — Étant donné la phrase « Molestie » cherchée dans les titres, quand la recherche est lancée, alors l'annonce « Molestie velit consectetur » est trouvée — *observé*
- `RA-03_ad_listing-07` — Étant donné la phrase « velit », présente au milieu du titre, quand elle est cherchée dans les titres, alors l'annonce n'est pas trouvée et « No result. » s'affiche — *observé*
- `RA-03_ad_listing-08` — Étant donné une phrase sans champ coché, quand la recherche est lancée, alors la recherche porte sur la description et la case « Description » apparaît cochée — *observé*
- `RA-03_ad_listing-09` — Étant donné une catégorie de premier niveau, quand elle sert de filtre, alors les annonces de ses sous-catégories sont aussi listées — *observé*
- `RA-03_ad_listing-10` — Étant donné un slug de catégorie inconnu, quand il sert de filtre, alors « No result. » s'affiche — *observé*
- `RA-03_ad_listing-11` — Étant donné un prix minimum de 1, quand la recherche est lancée, alors « No result. » s'affiche même pour des annonces à prix supérieur (D6) — *à confirmer*
- `RA-03_ad_listing-12` — Étant donné un prix maximum de 1 sans prix minimum, quand la recherche est lancée, alors le prix est ignoré et les annonces plus chères sont listées (D6) — *à confirmer*
- `RA-03_ad_listing-13` — Étant donné un slug piégé (`x' OR '1'='1`), quand il sert de filtre, alors la requête est détournée et des annonces sont listées (D2) — *à confirmer*
- `RA-03_ad_listing-14` — Étant donné le lien `ad-list.php?id=N` d'un e-mail d'envoi, quand il est ouvert, alors seule l'annonce N est listée — *observé*

### `04_ad_view` — Consultation d'une annonce

**SC-04_ad_view-01** — Lire une annonce
- **Acteur** : `ACT-visitor` (tous les acteurs)
- **Déclencheur** : clic sur une annonce de la liste
- **Préconditions** : annonce active
- **Étapes** : la page affiche fil d'Ariane, photo, description, données, outils et avis.
- **Résultat attendu** : les champs non vides, « Posted by » (lien vers la fiche si un compte porte l'e-mail), « Print », « Send by Email », « Respond », « Review », « Add to favourites », « Report abuse », « Reviews: ».
- **Postconditions** : aucune écriture.
- **Variantes et erreurs** : annonce inactive ou inconnue → « The requested Ad is inactive or not exist. ».
- **Source** : `ad.php:13-26`, `templates/ad.php:29-130`

- `RA-04_ad_view-01` — Étant donné une annonce active, quand un visiteur l'ouvre, alors il voit son titre, ses données non vides, « Posted by » et les outils, sans lien Modify, Extend ni Remove — *observé*
- `RA-04_ad_view-02` — Étant donné une annonce inactive ou inconnue, quand elle est ouverte, alors « The requested Ad is inactive or not exist. » s'affiche — *observé*
- `RA-04_ad_view-03` — Étant donné une annonce dont l'e-mail est celui d'un compte, quand elle s'affiche, alors « Posted by » mène à la fiche de ce membre — *observé*
- `RA-04_ad_view-04` — Étant donné une annonce rattachée à une sous-région, quand elle s'affiche, alors le fil d'Ariane ne montre que la sous-région, par un lien `ad-list.php?region=region=<slug>` (D25) — *à confirmer*
- `RA-04_ad_view-05` — Étant donné une annonce sans avis, quand elle s'affiche, alors « No reviews yet. » apparaît sous « Reviews: » — *observé*
- `RA-04_ad_view-06` — Étant donné une annonce au prix « 100 », quand elle s'affiche, alors le prix se lit « $ 100 » — *observé*

**SC-04_ad_view-02** — Voir ses liens de gestion
- **Acteur** : `ACT-member` (aussi `ACT-admin`)
- **Déclencheur** : ouverture de l'annonce
- **Préconditions** : session dont l'e-mail est celui de l'annonce, ou administrateur
- **Étapes** : la page ajoute les liens de gestion.
- **Résultat attendu** : « Modify », « Extend », « Remove » (avec confirmation) portant l'identifiant et le code ; pour l'administrateur, « Ban user ».
- **Postconditions** : aucune écriture.
- **Variantes et erreurs** : un autre membre ne voit pas ces liens.
- **Source** : `templates/ad.php:100-109`

- `RA-04_ad_view-07` — Étant donné un membre connecté avec l'e-mail de l'annonce, quand il l'ouvre, alors les liens « Modify », « Extend » et « Remove » portent l'identifiant et le code de l'annonce, sans « Ban user » — *observé*
- `RA-04_ad_view-08` — Étant donné l'administrateur connecté, quand il ouvre n'importe quelle annonce, alors il voit les liens de gestion et « Ban user » — *observé*

### `05_ad_print` — Impression d'une annonce

**SC-05_ad_print-01** — Imprimer une annonce
- **Acteur** : `ACT-visitor` (tous les acteurs)
- **Déclencheur** : clic sur « Print »
- **Préconditions** : annonce active
- **Étapes** : la page autonome s'ouvre ; le lien « Print » lance l'impression du navigateur.
- **Résultat attendu** : vignette et lignes non vides : Posted by, Email, Title, Description, Price, Telephone, Webpage, City, Posted on, « Exipiry », Category, Region.
- **Postconditions** : aucune écriture.
- **Variantes et erreurs** : annonce inactive ou inconnue → « The requested Ad is inactive or not exist! ».
- **Source** : `ad-print.php:12-18`, `templates/ad-print.php:22-84`

- `RA-05_ad_print-01` — Étant donné une annonce active, quand sa version imprimable est ouverte, alors titre, description, dates et l'e-mail de l'annonceur s'affichent (D27) — *à confirmer*
- `RA-05_ad_print-02` — Étant donné une annonce rattachée à une sous-catégorie et une sous-région, quand elle est imprimée, alors seules la catégorie et la région principales s'affichent (D26) — *à confirmer*
- `RA-05_ad_print-03` — Étant donné une annonce inconnue, quand l'impression est ouverte, alors « The requested Ad is inactive or not exist! » s'affiche — *observé*
- `RA-05_ad_print-04` — Étant donné un identifiant piégé (`0' OR '1'='1`), quand l'impression est ouverte, alors une annonce est affichée (D1) — *à confirmer*

### `06_ad_sending` — Envoi d'une annonce à un ami

**SC-06_ad_sending-01** — Recommander une annonce
- **Acteur** : `ACT-visitor` (tous les acteurs)
- **Déclencheur** : clic sur « Send by Email », puis « Send »
- **Préconditions** : annonce active
- **Étapes** : le visiteur saisit son e-mail, son nom, l'e-mail et le nom du destinataire, puis envoie.
- **Résultat attendu** : « Your ad's  has been succesfuly sent! », liens « Back » et « See Ad », formulaire rempli dessous.
- **Postconditions** : un e-mail « Forwarded ad » au destinataire, depuis l'adresse `noreply`, avec le lien `ad-list.php?id=N` ; aucune écriture en base.
- **Variantes et erreurs** : e-mails vides ou mal formés → messages ; annonce inconnue → erreur et formulaire quand même.
- **Source** : `ad-sending.php:12-62`, `templates/ad-sending.php:5-45`

- `RA-06_ad_sending-01` — Étant donné deux adresses valides, quand le visiteur clique « Send », alors « Your ad's  has been succesfuly sent! » s'affiche et un e-mail « Forwarded ad » part vers le destinataire — *observé*
- `RA-06_ad_sending-02` — Étant donné un formulaire vide, quand il est envoyé, alors « Please enter your email. » et « Please enter the recipient email. » s'affichent — *observé*
- `RA-06_ad_sending-03` — Étant donné deux adresses mal formées, quand le formulaire est envoyé, alors « Your email is not valid. » et « The recipient email is not valid. » s'affichent — *observé*
- `RA-06_ad_sending-04` — Étant donné une annonce inconnue, quand la page d'envoi est ouverte, alors « The requested Ad is not exist or inactive! » s'affiche au-dessus du formulaire — *observé*
- `RA-06_ad_sending-05` — Étant donné un visiteur non connecté, quand il envoie des annonces vers des adresses quelconques, alors aucun envoi n'est limité (D23) — *à confirmer*
- `RA-06_ad_sending-06` — Étant donné un expéditeur sans nom, quand l'e-mail part, alors la signature se lit « (adresse) » (D24) — *à confirmer*

### `07_ad_modification` — Modification par lien secret

**SC-07_ad_modification-01** — Modifier son annonce
- **Acteur** : `ACT-ad-link-holder` (aussi `ACT-member` et `ACT-admin` par les liens de la page)
- **Déclencheur** : lien « modify » de l'e-mail, ou « Modify » sur la page d'annonce
- **Préconditions** : identifiant et code de l'annonce
- **Étapes** : le formulaire s'ouvre pré-rempli ; le détenteur change des champs, éventuellement la photo, et clique « Modify ».
- **Résultat attendu** : « Your ad has been succesfuly modified! » et « See the Ad ».
- **Postconditions** : champs mis à jour, date de modification à maintenant ; expiration repoussée selon le code (D7) ; catégorie ou région remplacées par la première option si l'annonce était au premier niveau (D8).
- **Variantes et erreurs** : champs obligatoires vides → messages ; « Reset » → valeurs enregistrées ; lien erroné → formulaire vide sans message (D9).
- **Source** : `ad-modification.php:13-128`, `templates/ad-modification.php:5-49`

- `RA-07_ad_modification-01` — Étant donné le lien exact d'une annonce, quand il est ouvert, alors le formulaire « Ad modification » s'affiche pré-rempli, e-mail et expiration non modifiables — *observé*
- `RA-07_ad_modification-02` — Étant donné des champs valides, quand le détenteur clique « Modify », alors « Your ad has been succesfuly modified! » s'affiche et l'annonce porte les nouvelles valeurs — *observé*
- `RA-07_ad_modification-03` — Étant donné nom, titre et description vidés, quand le détenteur clique « Modify », alors « Please enter your name. », « Please enter a title. » et « Please enter a description. » s'affichent — *observé*
- `RA-07_ad_modification-04` — Étant donné une modification enregistrée, quand l'expiration est relue, alors elle a été repoussée du nombre formé par les chiffres de tête du code (D7) — *à confirmer*
- `RA-07_ad_modification-05` — Étant donné une annonce rattachée à une catégorie et une région de premier niveau, quand le formulaire s'ouvre, alors aucune catégorie ni région n'est présélectionnée (D8) — *à confirmer*
- `RA-07_ad_modification-06` — Étant donné un lien au code erroné, quand il est ouvert, alors le formulaire vide s'affiche sans le message « The requested Ad is not exist or inactive! » (D9) — *à confirmer*
- `RA-07_ad_modification-07` — Étant donné une annonce jamais activée, quand son lien de modification est ouvert, alors elle se modifie (D10) — *à confirmer*
- `RA-07_ad_modification-08` — Étant donné un site web en `https://`, quand le détenteur clique « Modify », alors « The format of webpage address is incorrect. » s'affiche (D11) — *à confirmer*
- `RA-07_ad_modification-09` — Étant donné une saisie en cours, quand le détenteur clique « Reset » et confirme, alors les valeurs enregistrées sont réaffichées — *observé*

### `08_ad_extension` — Prolongation par lien secret

**SC-08_ad_extension-01** — Prolonger son annonce
- **Acteur** : `ACT-ad-link-holder` (aussi `ACT-member` et `ACT-admin` par les liens de la page)
- **Déclencheur** : lien « expand » de l'e-mail, « Extend » sur la page d'annonce ou « Extend > > » de la modification
- **Préconditions** : annonce active, identifiant et code
- **Étapes** : le détenteur choisit une durée et clique « Extend ».
- **Résultat attendu** : « Your ad's expiry has been succesfuly extended. ».
- **Postconditions** : expiration = ancienne expiration + durée ; date de modification à maintenant.
- **Variantes et erreurs** : durée nulle → « Please enter extension. » ; annonce inactive ou lien erroné → « The requested Ad is not exist or inactive. » sans formulaire.
- **Source** : `ad-extension.php:12-39`, `templates/ad-extension.php:4-36`

- `RA-08_ad_extension-01` — Étant donné une annonce active et la durée « 1 week », quand le détenteur clique « Extend », alors « Your ad's expiry has been succesfuly extended. » s'affiche et l'expiration recule de 7 jours à partir de l'ancienne date — *observé*
- `RA-08_ad_extension-02` — Étant donné une durée nulle postée, quand la prolongation est demandée, alors « Please enter extension. » s'affiche — *observé*
- `RA-08_ad_extension-03` — Étant donné un code erroné ou une annonce inactive, quand le lien est ouvert, alors « The requested Ad is not exist or inactive. » s'affiche sans formulaire — *observé*
- `RA-08_ad_extension-04` — Étant donné une annonce déjà expirée, quand elle est prolongée, alors la durée s'ajoute à l'ancienne date et l'annonce peut rester expirée — *observé*
- `RA-08_ad_extension-05` — Étant donné une prolongation postée de 3 jours, durée absente de la liste, quand le détenteur clique « Extend », alors « Your ad's expiry has been succesfuly extended. » s'affiche et l'expiration recule de 3 jours (D12) — *à confirmer*

### `09_ad_removal` — Suppression par lien secret

**SC-09_ad_removal-01** — Supprimer son annonce
- **Acteur** : `ACT-ad-link-holder` (aussi `ACT-member` et `ACT-admin` par les liens de la page)
- **Déclencheur** : lien « delete » de l'e-mail, ou « Remove » sur la page d'annonce (confirmation JavaScript)
- **Préconditions** : annonce active, identifiant et code
- **Étapes** : la requête GET supprime l'annonce.
- **Résultat attendu** : « Your ad has been succesfuly deleted! » et « Thank you for using our service. ».
- **Postconditions** : ligne `ad` supprimée ; photo, favoris, avis, réponses, signalements conservés (D17).
- **Variantes et erreurs** : lien erroné ou annonce inactive → « The requested Ad is not exist or inactive! ».
- **Source** : `ad-removal.php:15-22`, `templates/ad-removal.php:5-15`

- `RA-09_ad_removal-01` — Étant donné le lien exact d'une annonce active, quand il est ouvert, alors « Your ad has been succesfuly deleted! » s'affiche et l'annonce disparaît de la base — *observé*
- `RA-09_ad_removal-02` — Étant donné un code erroné, quand le lien est ouvert, alors « The requested Ad is not exist or inactive! » s'affiche et l'annonce reste en base — *observé*
- `RA-09_ad_removal-03` — Étant donné une annonce supprimée, quand ses favoris, avis, réponses et signalements sont relus, alors ils sont toujours en base (D17) — *à confirmer*
- `RA-09_ad_removal-04` — Étant donné une page tierce qui pointe le lien de suppression, quand le navigateur du détenteur l'ouvre, alors l'annonce est supprimée sans autre confirmation (D30) — *à confirmer*

### `10_admin_ad_list` — Liste et suppression en administration

**SC-10_admin_ad_list-01** — Consulter et supprimer des annonces
- **Acteur** : `ACT-admin`
- **Déclencheur** : menu « Ad » → « List »
- **Préconditions** : session de l'utilisateur 1
- **Étapes** : l'administrateur parcourt les pages de 10 ; il clique « Delete » et confirme.
- **Résultat attendu** : toutes les annonces, actives ou non ; après suppression, la liste sans la ligne, sans message.
- **Postconditions** : ligne `ad` supprimée (dépendances conservées, D17).
- **Variantes et erreurs** : non administrateur → redirection vers la connexion ; table vide → « No records. ».
- **Source** : `admin/ad-list.php:15-110`

- `RA-10_admin_ad_list-01` — Étant donné l'administrateur connecté, quand il ouvre la liste, alors il voit les annonces actives et inactives avec Edit, Delete, Sponzor et Desponzor — *observé*
- `RA-10_admin_ad_list-02` — Étant donné un visiteur ou un membre, quand il ouvre la liste d'administration, alors il est redirigé vers `admin/index.php` — *observé*
- `RA-10_admin_ad_list-03` — Étant donné l'administrateur, quand il clique « Delete » sur une annonce et confirme, alors l'annonce est supprimée et la liste se réaffiche sans message — *observé*

### `11_admin_ad_sponsoring` — Sponsoring

**SC-11_admin_ad_sponsoring-01** — Sponsoriser une annonce
- **Acteur** : `ACT-admin`
- **Déclencheur** : clic sur « Sponzor » ou « Desponzor » dans la liste
- **Préconditions** : session de l'utilisateur 1
- **Étapes** : le lien GET met à jour l'annonce, la liste se réaffiche.
- **Résultat attendu** : « Sponsored » à 1 ou 0 ; une annonce sponsorisée passe en tête des listes publiques.
- **Postconditions** : `sponsored`, `sponsoredon` = aujourd'hui (même au désponsoring, D18), `lastmodified` = maintenant.
- **Variantes et erreurs** : non administrateur → redirection.
- **Source** : `admin/ad-list.php:27-34`, `admin/include/db-ad.php:34`

- `RA-11_admin_ad_sponsoring-01` — Étant donné l'administrateur, quand il clique « Sponzor » sur une annonce, alors elle porte « 1 » en « Sponsored » et apparaît en tête de la liste publique — *observé*
- `RA-11_admin_ad_sponsoring-02` — Étant donné une annonce sponsorisée, quand l'administrateur clique « Desponzor », alors « Sponsored » repasse à 0 mais la date de sponsoring reçoit le jour courant (D18) — *à confirmer*
- `RA-11_admin_ad_sponsoring-03` — Étant donné un sponsoring ou un désponsoring, quand il est enregistré, alors l'annonce compte comme modifiée aujourd'hui et figure dans « Fresh » — *observé*

### `12_admin_ad_create` — Création en administration

**SC-12_admin_ad_create-01** — Créer une annonce
- **Acteur** : `ACT-admin`
- **Déclencheur** : menu « Ad » → « Create », puis « Create »
- **Préconditions** : session de l'utilisateur 1
- **Étapes** : l'administrateur remplit les champs et clique « Create ».
- **Résultat attendu** : « Ad  created succesfuly.( id: N ) », lien vers l'édition.
- **Postconditions** : une annonce active, sans date de dépôt (0000-00-00), sans `user_id`, sans photo (D19, D20).
- **Variantes et erreurs** : champs obligatoires vides → messages ; description laissée telle quelle → acceptée (D21).
- **Source** : `admin/ad-create.php:20-161`

- `RA-12_admin_ad_create-01` — Étant donné les champs obligatoires remplis, quand l'administrateur clique « Create », alors « created succesfuly. » s'affiche et l'annonce est active aussitôt — *observé*
- `RA-12_admin_ad_create-02` — Étant donné une annonce créée en administration, quand elle est relue, alors sa date de dépôt est 0000-00-00 et elle n'est rattachée à aucun membre (D20) — *à confirmer*
- `RA-12_admin_ad_create-03` — Étant donné le formulaire de création, quand l'administrateur choisit une photo, alors elle n'est pas transmise (D19) — *à confirmer*
- `RA-12_admin_ad_create-04` — Étant donné un formulaire envoyé sans saisie, quand l'administrateur clique « Create », alors « Please enter your name. », « Please enter your email. » et « Please enter the title. » s'affichent, sans message sur la description (D21) — *à confirmer*
- `RA-12_admin_ad_create-05` — Étant donné un visiteur ou un membre, quand il ouvre la création, alors il est redirigé vers `admin/index.php` — *observé*

### `13_admin_ad_edit` — Édition en administration

**SC-13_admin_ad_edit-01** — Modifier et prolonger une annonce
- **Acteur** : `ACT-admin`
- **Déclencheur** : « Edit » dans la liste, ou menu « Ad » → « Edit » avec un identifiant
- **Préconditions** : session de l'utilisateur 1
- **Étapes** : l'administrateur modifie des champs, choisit éventuellement une prolongation et clique « Modify ».
- **Résultat attendu** : « The Ad succesfuly modified. ».
- **Postconditions** : champs mis à jour, expiration + durée choisie, date de modification à maintenant.
- **Variantes et erreurs** : sans identifiant → champ « Id » ; identifiant inconnu → « Ad not exist. » ; champs vides → messages.
- **Source** : `admin/ad-edit.php:20-167`

- `RA-13_admin_ad_edit-01` — Étant donné une annonce existante, quand l'administrateur modifie son titre et clique « Modify », alors « The Ad succesfuly modified. » s'affiche et le titre est enregistré — *observé*
- `RA-13_admin_ad_edit-02` — Étant donné la prolongation « 1 week » choisie, quand l'édition est enregistrée, alors l'expiration recule de 7 jours — *observé*
- `RA-13_admin_ad_edit-03` — Étant donné un identifiant inconnu, quand l'édition est ouverte, alors « Ad not exist. » s'affiche avec le champ « Id » — *observé*
- `RA-13_admin_ad_edit-04` — Étant donné une valeur de prolongation négative postée, quand l'édition est enregistrée, alors l'expiration recule dans le passé (D32) — *à confirmer*
- `RA-13_admin_ad_edit-05` — Étant donné nom, titre et description vidés, quand l'administrateur clique « Modify », alors « Please enter your name. », « Please enter a title. » et « Please enter a description. » s'affichent — *observé*
- `RA-13_admin_ad_edit-06` — Étant donné un visiteur ou un membre, quand il ouvre l'édition, alors il est redirigé vers `admin/index.php` — *observé*

### Synthèse

| Feature | Scénarios | Règles | Dont à confirmer |
|---|---|---|---|
| `01_ad_placement` | 2 | 24 | 10 |
| `02_ad_activation` | 1 | 4 | 1 |
| `03_ad_listing` | 2 | 14 | 5 |
| `04_ad_view` | 2 | 8 | 1 |
| `05_ad_print` | 1 | 4 | 3 |
| `06_ad_sending` | 1 | 6 | 2 |
| `07_ad_modification` | 1 | 9 | 5 |
| `08_ad_extension` | 1 | 5 | 1 |
| `09_ad_removal` | 1 | 4 | 2 |
| `10_admin_ad_list` | 1 | 3 | 0 |
| `11_admin_ad_sponsoring` | 1 | 3 | 1 |
| `12_admin_ad_create` | 1 | 5 | 3 |
| `13_admin_ad_edit` | 1 | 6 | 1 |

## Effets de bord et entrées-sorties

### Lectures en base

| Table | Opération | Déclencheur | Source |
|---|---|---|---|
| `ad` | `SELECT COUNT(id) … WHERE active='1' …` (trois compteurs) | toute page (`common.php`) | `admin/include/common.php:46-48` |
| `ad`, `category`, `region` | `SELECT id, <colonnes>, <18 sous-requêtes catégorie et région> FROM ad h WHERE 1=1 <filtres> ORDER BY sponsored DESC, lastmodified DESC LIMIT …` | liste, page, impression, modification, prolongation, administration | `admin/include/db-ad.php:86-108` |
| `ad` | `SELECT COUNT(id) FROM ad WHERE 1=1 AND <filtre>` | liste publique et d'administration | `ad-list.php:93`, `admin/ad-list.php:36` |
| `ad` | `SELECT id FROM ad WHERE active='1' AND id='…' LIMIT 1` (avec `code` pour la suppression) | page, envoi, suppression | `ad.php:15`, `ad-sending.php:14`, `ad-removal.php:18` |
| `user` | `SELECT … FROM user WHERE email='…' LIMIT 1` | chaque `Ad::get_one()`, dépôt d'un visiteur | `admin/include/db-ad.php:55`, `ad-placement.php:191`, `ad-placement.php:215` |
| `user_ban` | `SELECT id FROM user_ban WHERE 1=1 AND (email='…' OR ipaddr='…') LIMIT 1` | dépôt valide | `ad-placement.php:150` |
| `expiry` | `SELECT id, name, period FROM expiry ORDER BY \`order\`` | dépôt, modification, prolongation, création et édition admin | `templates/ad-placement.php:39`, `templates/ad-modification.php:41`, `templates/ad-extension.php:29`, `admin/ad-create.php:135`, `admin/ad-edit.php:143` |
| `static-content` | `get_content('ad-activation-email' \| 'user-registration-email' \| 'ad-sending-email')` | dépôt d'un visiteur, envoi à un ami | `ad-placement.php:211`, `ad-placement.php:220`, `ad-sending.php:55` |
| `favourite` | `SELECT id FROM favourite WHERE user_id=… AND ad_id=… LIMIT 1` | page d'annonce | `ad.php:21`, `admin/include/db-favourite.php:90-102` |
| `ad_review`, `user` | `AdReview::get_all(array('ad_id' => id))` | page d'annonce | `ad.php:23`, `admin/include/db-ad-review.php:68` |

### Écritures en base

| Table | Opération | Conditions | Source |
|---|---|---|---|
| `ad` | `INSERT INTO ad (id, user_id, name, email, telephone, title, description, picture, category, price, city, region, expiry, webpage, code, ipaddr, postedon, lastmodified) VALUES (…)` | dépôt valide d'un non-banni | `ad-placement.php:165-183`, `admin/include/db-table.php:54-83` |
| `ad` | `UPDATE ad SET active='1', activedon=NOW(), lastmodified=NOW() WHERE id=… [AND code='…']` | dépôt d'un membre ; lien d'activation ; création admin | `ad-placement.php:187`, `ad-activation.php:22`, `admin/ad-create.php:130`, `admin/include/db-ad.php:141-154` |
| `user` | `INSERT INTO user (id, email, username, password, name, active, createdon, ipaddr, code) VALUES (…, active='0', …)` | dépôt d'un visiteur à e-mail inconnu | `ad-placement.php:199-209` |
| `ad` | `UPDATE ad SET name=…, telephone=…, title=…, description=…, category=…, price=…, city=…, region=…, webpage=…, expiry=ADDDATE(expiry, <chiffres du code>), [picture=…,] lastmodified=NOW() WHERE id=…` | modification valide par lien | `ad-modification.php:118-122`, `admin/include/db-ad.php:163-183` |
| `ad` | `UPDATE ad SET expiry=ADDDATE(expiry, N), lastmodified=NOW() WHERE id=… AND code='…'` | prolongation valide | `ad-extension.php:36` |
| `ad` | `DELETE FROM ad WHERE 1=1 AND code='…' AND id='…' LIMIT 1` | suppression par lien d'une annonce active | `ad-removal.php:20` |
| `ad` | `DELETE FROM ad WHERE 1=1 AND id='…' LIMIT 1` | `?d=` > 0 en administration | `admin/ad-list.php:23` |
| `ad` | `UPDATE ad SET sponsored='0\|1', sponsoredon='<aujourd'hui>', lastmodified=NOW() WHERE id=…` | `?o=` en administration | `admin/ad-list.php:27-34` |
| `ad` | `INSERT INTO ad (id, name, email, telephone, title, description, picture, category, price, city, region, expiry, webpage, code) VALUES (…)` | création admin valide | `admin/ad-create.php:124-128` |
| `ad` | `UPDATE ad SET name=…, …, expiry=ADDDATE(expiry, extend), …, [picture=…,] lastmodified=NOW() WHERE id=…` | édition admin valide | `admin/ad-edit.php:132-136` |
| système de fichiers | `mkdir(…, 0777, true)`, `move_uploaded_file()` vers `upload/AAAA/MM/JJ/picture/`, vignette dans `thumb/` | fichier joint au dépôt, à la modification ou à l'édition, même si la validation échoue | `admin/include/picture-upload.php:61-80` |

### Événements émis

Aucun : l'application n'a ni file de messages ni bus d'événements ; les seuls effets sortants sont les e-mails ci-dessous (`ad-placement.php:223`, `ad-sending.php:58`).

### Appels externes

| Cible | Appel | Données transmises | Conditions | Source |
|---|---|---|---|---|
| Serveur SMTP (`mail()`, Mailpit en Docker) | `mail($p_email, "Ad activation (Id: $last)", …, "From: $noreply")` | nom d'utilisateur, URL du site, liens d'activation, modification, prolongation et suppression avec identifiant et code | dépôt d'un visiteur non banni | `ad-placement.php:220-223`, `db-install.sql:188` |
| Serveur SMTP | `mail($p_email, "Registration", …, "From: $noreply")` | identifiant, mot de passe, lien d'activation du compte | dépôt d'un visiteur à e-mail inconnu | `ad-placement.php:227-228`, `db-install.sql:190` |
| Serveur SMTP | `mail($p_recipient_email, "Forwarded ad", …, "From: $noreply")` | nom et e-mail du destinataire et de l'expéditeur, lien `ad-list.php?id=N` | envoi à un ami valide | `ad-sending.php:55-58`, `db-install.sql:189` |

### Effets induits sur d'autres modules

| Module | Effet | Source |
|---|---|---|
| `10_users` | Le dépôt d'un visiteur crée un compte inactif à son e-mail ; le compte d'une annonce est retrouvé par e-mail à chaque lecture ; « Ban user » mène au bannissement, qui supprime les annonces du membre. | `ad-placement.php:199-209`, `admin/include/db-ad.php:55`, `templates/ad.php:107` |
| `06_favourites` | Les favoris lisent les annonces par `Ad::get_all()` et leur fragment de liste ; une annonce supprimée laisse ses lignes `favourite`. | `admin/include/db-favourite.php:48-50`, `templates/user-favourites.php:21`, `ad-removal.php:20` |
| `07_ad_reviews`, `08_responses`, `09_reports` | Ces modules vérifient l'annonce active par `Ad` ; la suppression d'une annonce laisse leurs lignes orphelines. | `ad-removal.php:20`, `admin/ad-list.php:23` |
| `02_categories`, `03_regions` | Les pages de catégories et de régions renvoient à la liste filtrée par slug ; supprimer une catégorie ou une région laisse des annonces sans libellé ni filtre. | `templates/category-list.php:19`, `templates/region-list.php:19`, `admin/include/db-ad.php:87-104` |
| `07_layout` (transverse) | Les compteurs « Fresh », « All », « Expiries » de chaque page dépendent des annonces ; toute modification, prolongation ou sponsoring fait passer l'annonce dans « Fresh ». | `admin/include/common.php:46-48`, `admin/include/db-ad.php:178` |

## Historique des révisions

| Révision | Date | Ajouts | Corrections |
|---|---|---|---|
| 1 | 2026-11-24 | Première analyse : 13 features (`01_ad_placement` à `13_admin_ad_edit`), 34 règles, 32 défauts, 19 endpoints, 53 états d'écran, 20 scénarios, 90 règles d'acceptation ; tests écrits sous `verification/11_ads/` (`checks.md`, 12 scénarios d'écran, 3 fichiers joints). | Correction après relecture : R4 (était « … voit le message de succès d'un visiteur avec l'identifiant 666666, et rien n'est créé », source `templates/ad-placement.php:17-22`) ; R27 et `08_ad_extension` (étaient « une durée de la liste ») ; D12 étendu à la prolongation (`ad-extension.php:24-36`) ; Pages & routes `/ad-list.php` (était « liens du Pager absents de la vue ») ; cas limite « Prix décimal » (était « un prix non numérique est affiché tel quel derrière « $ » ») ; passés *à confirmer* : mention newsletter (cas limite ajouté), lien `ad-list.php?id=` de R16 et R23 ; ajouts : paramètres inutilisés de `GET /ad-list.php`, cas limite « Aucune catégorie ou région configurée », mention newsletter dans `depot-annonce/defaut`, comportement « Pré-remplissage du dépôt pour un membre » et D33, RA-01_ad_placement-21, RA-08_ad_extension-05 ; tests T111 à T120. ; Relecture indépendante : 289 relus, 4 corrigés, 2 à confirmer ; tests : 164 prouvés, 0 contredits, 8 non testés (T76 non probant ; 7 états d'écran dont la précondition « ACT-member propriétaire de l'annonce n° 1 » n'était pas remplie) ; inventaire : 4 oublis ajoutés, 0 écartés ; Relecture métier du 2026-11-24 : RA-01_ad_placement-14, RA-01_ad_placement-20, RA-01_ad_placement-21, RA-03_ad_listing-07, RA-08_ad_extension-04, RA-02_ad_activation-04, RA-11_admin_ad_sponsoring-03 passent *observé* ; dépôt d'un membre publié aussitôt, leurre `666666` pour un banni (à noter : le volet « adresse IP » de RA-01_ad_placement-14 et -21 ne joue pas en pratique, D32 de 10_users, à aligner à la prochaine relance de 11_ads), recherche par début de mot, prolongation sur l'ancienne date, réactivation qui rend l'annonce « fraîche » et sponsoring compté comme modification : voulus ; mention newsletter : la promesse actuelle est retirée et remplacée dans la cible par un vrai abonnement (case à cocher enregistrée, à spécifier) ; e-mail d'envoi à un ami : la cible mène à la page de l'annonce `ad.php?id=` au lieu de `ad-list.php?id=` (R16, R23) ; les 32 règles restées *à confirmer* sont confirmées comme défauts |
| 2 | 2026-11-24 | Relance : D34 (bannissement par IP inopérant au dépôt, cause `armscii8`, aligné sur D32 de `10_users`) ; D35 (identifiant du compte créé au dépôt non vérifié, index `bejnev` non unique) ; RA-01_ad_placement-22 et -23 ; tests T121 à T131, puis T132 à T139. | Corrections (le code contredit) : flux « Dépôt » étape 7, R4, état `depot-annonce/banni-leurre`, RA-01_ad_placement-14 et -21 — ancienne valeur « e-mail ou adresse IP bannis » ; corrigé : seul l'e-mail banni bloque, l'adresse IP ne correspond jamais (D34). Correction après relecture (même révision) : D34, flux étape 7 et R4 — ancienne valeur « ne correspond jamais » sans restriction ; précisé : IPv4 et IPv6 de plus de 20 caractères, IPv6 courte non essayée ; ajoutés D36 (membre banni encore connecté qui change l'e-mail posté), RA-01_ad_placement-24, champ caché `MAX_FILE_SIZE` à l'endpoint `POST /ad-placement.php`, tests T132 à T139. Correction ciblée de la session après la re-relecture : ligne « Déposer une annonce » de la matrice d'accès et note « Un banni n'est arrêté qu'au dépôt » alignées sur D34 et D36. Relecture indépendante : 18 relus, 4 corrigés, 0 à confirmer ; tests : 19 prouvés, 0 contredits, 0 non testés ; inventaire : 3 oublis ajoutés, 0 écartés ; Relecture métier du 2026-11-24 : RA-01_ad_placement-22, -23 et -24 confirmées comme défauts (D34, D35, D36) |
