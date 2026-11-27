# Analyse du module 09_reports — Signalements d'abus

## Table des matières

- [Périmètre et fichiers](#périmètre-et-fichiers)
- [Fonctionnalités](#fonctionnalités)
- [Flux d'exécution interne](#flux-dexécution-interne)
  - [Ouverture de la page de signalement](#ouverture-de-la-page-de-signalement)
  - [Envoi d'un signalement](#envoi-dun-signalement)
  - [Affichage de la liste d'administration](#affichage-de-la-liste-dadministration)
  - [Suppression d'un signalement](#suppression-dun-signalement)
  - [Modification d'un signalement](#modification-dun-signalement)
  - [Écran de création en administration](#écran-de-création-en-administration)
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
| `ad-report.php` | Contrôleur public : vérifie l'annonce active, valide le message d'un utilisateur connecté, enregistre le signalement, affiche une trace de débogage et envoie l'e-mail à l'administrateur. |
| `templates/ad-report.php` | Vue publique : choisit le panneau affiché (connexion requise, annonce inconnue, erreurs, succès) et n'inclut le formulaire que pour un utilisateur connecté. |
| `templates/forms/ad-report-form.php` | Formulaire « Report abuse » : champ « Ad id » en lecture seule, zone `message` avec compteur de 200 caractères, bouton Send et lien Cancel. |
| `admin/include/db-report.php` | Classe `Report` (table `report`, colonnes `ad_id, user_id, message`, tri `ORDER BY id DESC`), sans méthode propre. |
| `db-install.sql` | Schéma de la table `report` (sans date ni état) et modèle d'e-mail `abuse-report` (contenu statique n° 6). |
| `admin/report-list.php` | Écran d'administration : liste paginée (10 par page) et suppression par lien GET `?d=`. |
| `admin/report-edit.php` | Écran d'administration : recherche par identifiant, modification du seul message, Reset. |
| `admin/report-create.php` | Écran d'administration réduit à la phrase « Create abuse report on the frontend. ». |
| `admin/include/db-table.php` | CRUD générique hérité par `Report` (`create`, `get_one`, `get_all`, `count`, `update`, `delete`) et `exists` utilisé sur l'annonce. |
| `templates/parts/panels.php` | Rendu des panneaux d'information et d'erreur de la page publique. |
| `js-func.js` | Fonction `textCounter()` du compteur de caractères du formulaire public. |
| `templates/ad.php` | Page d'annonce (module `11_ads`) : porte le lien « Report abuse » vers `ad-report.php`. |

## Fonctionnalités

Ordonnées du plus indépendant au plus dépendant : l'envoi suppose la page de signalement ; les écrans d'administration travaillent sur les signalements enregistrés, la suppression et la modification partant de la liste.

| ID | Nom | Description |
|---|---|---|
| `01_report_form` | Page de signalement d'une annonce | Affiche, pour une annonce active, le formulaire « Report abuse » à un utilisateur connecté, ou un panneau qui demande de se connecter ou signale une annonce introuvable. |
| `02_report_submit` | Envoi d'un signalement | Valide le message d'un utilisateur connecté, l'enregistre avec l'annonce et l'auteur, puis prévient l'administrateur par e-mail. |
| `03_admin_report_list` | Liste d'administration des signalements | Affiche à l'administrateur les signalements, 10 par page, du plus récent au plus ancien, avec les actions Edit et Delete. |
| `04_admin_report_delete` | Suppression d'un signalement | Permet à l'administrateur de supprimer un signalement depuis la liste. |
| `05_admin_report_edit` | Modification d'un signalement | Permet à l'administrateur de retrouver un signalement par son identifiant, d'en lire et d'en changer le message. |
| `06_admin_report_create` | Création en administration | Entrée de menu « Create » qui renvoie l'administrateur au site public, sans formulaire. |

## Flux d'exécution interne

### Ouverture de la page de signalement

1. La page d'annonce affiche à tous le lien « Report abuse » vers `ad-report.php?id=<id>` (`templates/ad.php:84`, `templates/ad.php:98`).
2. `ad-report.php` charge l'environnement commun (`ad-report.php:10`), lit `id` dans `$_REQUEST` converti en entier, 0 par défaut (`ad-report.php:12`).
3. `Ad::exists($r_id, array('active' => 1))` (`ad-report.php:14`) passe par `Table::exists`, qui n'ajoute le filtre `id` que si l'identifiant est positif (`admin/include/db-table.php:198-218`, `admin/include/db-table.php:204`) :
   - `id` > 0 → `SELECT id FROM ad WHERE 1=1 AND active='1' AND id='<id>' LIMIT 1` ;
   - `id` absent, nul, négatif ou non numérique → `SELECT id FROM ad WHERE 1=1 AND active='1' LIMIT 1` : vrai dès qu'**une** annonce active existe (D3).
4. Si le test est vrai, `Ad::get_one($r_id)` relit l'annonce avec le filtre `id='<id>'` toujours posé (`ad-report.php:18`, `admin/include/db-ad.php:44-60`, `admin/include/db-ad.php:46`) : pour `id` = 0, `$ad` reste un tableau vide.
5. Sans `send` en POST, rien n'est traité ; le template est inclus (`ad-report.php:56`).
6. Le template décide du panneau, dans cet ordre (`templates/ad-report.php:7-44`) :
   - visiteur non connecté → panneau « Information » « Please log in to use this function or click here to register. », quel que soit l'état de l'annonce (`templates/ad-report.php:7-11`) ;
   - utilisateur connecté, annonce absente ou inactive → panneau « Error » « The requested Ad is not exist or inactive! » (`templates/ad-report.php:14-18`) ;
   - sinon, panneau de succès ou d'erreurs si un envoi a eu lieu (flux suivant).
7. Les panneaux sont rendus par `templates/parts/panels.php:1-19` ; le formulaire n'est inclus que pour un utilisateur connecté, **même si l'annonce n'existe pas** (`templates/ad-report.php:52`, D11). Il porte le champ visible « Ad id » en lecture seule, nommé `id`, et le lien Cancel vers `ad.php?id=` (`templates/forms/ad-report-form.php:11-12`, `templates/forms/ad-report-form.php:40`) ; annonce inconnue ou `id` = 0 → les deux valeurs sont vides.
8. Le compteur « The message can be … characters more. » est mis à jour à chaque frappe par `textCounter('message', 200, 'message-counter')` : il affiche le reste et encadre la zone en rouge au-delà de 200, sans tronquer ni bloquer l'envoi (`templates/forms/ad-report-form.php:21-23`, `js-func.js:55-61`).

### Envoi d'un signalement

1. Le formulaire poste `id`, `message` et `send` vers la même URL (pas d'attribut `action`) (`templates/forms/ad-report-form.php:7`, `templates/forms/ad-report-form.php:12`, `templates/forms/ad-report-form.php:32`). L'`id` du corps est celui que lit `$_REQUEST` (`ad-report.php:12`) : depuis une annonce inconnue, il est vide, donc 0 (D3).
2. Le traitement n'a lieu que si le test d'existence est vrai **et** que `send` est posté **et** qu'un utilisateur est connecté (`$_SESSION['userid']` présent) (`ad-report.php:16`, `ad-report.php:20`, `admin/include/db-user.php:125-128`). Un visiteur qui poste ne déclenche rien : il voit le panneau de connexion.
3. Le message est passé par `strip_tags()`, **sans `trim`** (`ad-report.php:25`).
4. Validation, erreurs cumulées (`ad-report.php:22-35`) : vide → « Please enter your message. » ; non vide et plus de 200 caractères (`/^[\s\S]{0,200}$/u`) → « The message must be no more than 200 character long. ».
5. Si valide (`ad-report.php:37-52`) :
   - `$userid = USER::get_id()` et `$username = USER::get_name()` sont lus de la session ; `$adid` reprend l'identifiant demandé, `$report` le message (`ad-report.php:39-42`, `admin/include/db-user.php:173-187`) ;
   - `Report::create(array('ad_id' => $adid, 'user_id' => $userid, 'message' => $report))` exécute `INSERT INTO report (id,ad_id,user_id,message) VALUES ('', '<ad>', '<user>', '<message échappé>')` puis `SELECT last_insert_id()` (`ad-report.php:44`, `admin/include/db-table.php:54-83`) ; le résultat n'est pas contrôlé ;
   - le modèle `abuse-report` est lu (`StaticContent::get_content`, `ad-report.php:46`, `admin/include/db-static-content.php:43-46`) puis interpolé par `eval("\$content = \"$content\";")` avec les variables `$site_url`, `$adid` et `$report` (`ad-report.php:47`, `db-install.sql:193`) ;
   - `print "content: ".$content;` écrit le corps de l'e-mail dans la réponse, **avant** l'en-tête HTML de la page (D4) (`ad-report.php:48`, `ad-report.php:56`, `templates/layout/page-top.php:1`) ;
   - `mail($admin_mail, 'Abuse report', $content, "From: ".$noreply)` envoie le texte à l'adresse d'administration de la configuration ; le retour de `mail()` est ignoré (`ad-report.php:49-51`, `admin/include/config.docker.php:16-17`).
6. Le template affiche (`templates/ad-report.php:20-42`) : en succès, le panneau « Information » « Your report has been successfuly sent! » et le lien « Back to the Ad » vers `ad.php?id=<id>` ; en échec, le panneau « Please correct the following errors » avec un `<li>` par erreur. Le formulaire est réaffiché dans les deux cas : vide après un succès, avec le message saisi (débarrassé de ses balises) après une erreur (`templates/forms/ad-report-form.php:21`).

#### Appels sortants

- `11_ads` : `Ad::exists`, `Ad::get_one` pour l'annonce (`ad-report.php:14`, `ad-report.php:18`).
- `10_users` : `User::is_logged_in`, `User::get_id`, `User::get_name` (session) (`ad-report.php:20`, `ad-report.php:39-40`).
- `01_static_content` / `06_mailing` (transverse) : modèle `abuse-report`, `eval()`, `mail()` (`ad-report.php:46-51`).

### Affichage de la liste d'administration

1. Garde : non connecté ou identifiant différent de 1 → `Location: index.php` puis `exit` (`admin/report-list.php:15-18`).
2. `Report::count()` donne le total ; le Pager PEAR (mode Sliding, 10 par page, delta 2, `excludeVars` `o, r, d, t, e`) calcule la tranche (`admin/report-list.php:25-30`).
3. `Report::get_all(array(), '', '<from-1>, 10')` exécute `SELECT id, ad_id, user_id, message FROM report WHERE 1=1 ORDER BY id DESC LIMIT <offset>, 10` (`admin/report-list.php:32`, `admin/include/db-report.php:27`, `admin/include/db-report.php:34`, `admin/include/db-table.php:112-136`).
4. Le tableau affiche les colonnes « Id », « Ad id » (lien `ad-edit.php?id=`), « User id » (lien `user-edit.php?id=`), « Operations » (Edit, Delete) ; le message n'est **pas** affiché ; total nul → « No records. » (`admin/report-list.php:48-78`, `admin/report-list.php:59`).
5. Les liens de pagination sont affichés en tête quand le total dépasse 10, et toujours en pied (`admin/report-list.php:44`, `admin/report-list.php:82`).

### Suppression d'un signalement

1. Le lien Delete pointe vers `<SCRIPT_NAME>?d=<id>&t=<time()>#table`, précédé d'un `confirm('Are you sure to delete?')` JavaScript (`admin/report-list.php:70`).
2. Après la garde, si `d` est présent : `$d = (int)$_GET['d']` puis `Report::delete($d)` **sans test `$d > 0`** (`admin/report-list.php:20-23`).
3. `Table::delete` ajoute le filtre `id` seulement si l'identifiant est positif, puis exécute `DELETE FROM report WHERE 1=1 AND id='<d>' LIMIT 1` — ou, pour `d` ≤ 0 ou non numérique, `DELETE FROM report WHERE 1=1 LIMIT 1`, qui supprime un signalement quelconque (D1) (`admin/include/db-table.php:226-246`, `admin/include/db-table.php:232`).
4. Aucun message ; la liste se réaffiche, revenue à la première page (le lien ne reprend pas `pageID`) (`admin/report-list.php:25-32`, `admin/report-list.php:70`).

### Modification d'un signalement

1. `id` est lu dans `$_REQUEST` (entier, 0 par défaut), puis la garde administrateur s'applique (`admin/report-edit.php:17-22`).
2. `Report::get_one(0, array('id' => $g_id))` cherche `WHERE id='<id>'` ; avec `id` = 0, le filtre `id='0'` ne trouve rien (`admin/report-edit.php:24`, `admin/include/db-table.php:92-101`).
3. `id` > 0 inconnu → erreur « Report not exist. » (`admin/report-edit.php:28-31`). Sans enregistrement, le formulaire n'offre qu'un champ « Id » et un bouton « Edit » (`report_get`), qui reposte l'identifiant (`admin/report-edit.php:97-104`).
4. Enregistrement trouvé : `ad_id`, `user_id`, `message` pré-remplis, titre « Edit Report ( id: N ) » (`admin/report-edit.php:33-40`, `admin/report-edit.php:83`). L'annonce et l'auteur sont affichés en liens vers `ad-edit.php` et `user-edit.php`, non modifiables (`admin/report-edit.php:110-116`). C'est le seul écran où l'administrateur lit le texte du signalement (`admin/report-edit.php:119`).
5. `reset` posté → `unset($_POST)` : la saisie est abandonnée, les valeurs enregistrées réaffichées (`admin/report-edit.php:42`, `admin/report-edit.php:125`).
6. `report_edit` posté sur un enregistrement existant : message passé par `strip_tags` puis `trim` ; vide → « The message field is required! » ; plus de 200 caractères → « The message must be no more than 200 character long. » (`admin/report-edit.php:44-59`).
7. Valide → `Report::update($g_id, array('message' => …))` (`UPDATE report SET message='<…>' WHERE id=<id>`) puis relecture ; « Report modified succesfuly. » (`admin/report-edit.php:61-68`, `admin/report-edit.php:93`, `admin/include/db-table.php:170-189`).

### Écran de création en administration

1. Garde administrateur (`admin/report-create.php:14-17`).
2. La page n'affiche que le titre « Create abuse report on the frontend. » ; aucun formulaire, aucune écriture (`admin/report-create.php:29`). L'entrée « Create » du menu vient de la liste des tables (`admin/include/db-user.php:75-78`).

## Règles du métier

### Règles métier implémentées

| # | Règle | Source |
|---|---|---|
| R1 | On ne signale qu'une annonce existante et active (`active = 1`) désignée par un identifiant positif ; l'expiration n'est pas contrôlée, et un identifiant absent ou nul passe le contrôle dès qu'une annonce active existe (D3). | `ad-report.php:12-16`, `admin/include/db-table.php:204` |
| R2 | Seul un utilisateur connecté (membre ou administrateur) peut envoyer un signalement ; un envoi sans session est ignoré sans message d'erreur propre. | `ad-report.php:20`, `templates/ad-report.php:7-11` |
| R3 | Un visiteur non connecté voit uniquement le panneau « Please log in to use this function or click here to register. », sans formulaire, même si l'annonce n'existe pas. | `templates/ad-report.php:7-11`, `templates/ad-report.php:52` |
| R4 | Le message est débarrassé de ses balises HTML, obligatoire et limité à 200 caractères ; les espaces ne sont pas retirés. | `ad-report.php:25-35` |
| R5 | Un signalement valide est enregistré avec l'identifiant de l'annonce demandée, l'identifiant de l'utilisateur connecté et le message, sans date ni état de traitement. | `ad-report.php:39-44`, `admin/include/db-report.php:27`, `db-install.sql:143-151` |
| R6 | Chaque signalement valide est envoyé par e-mail à l'adresse d'administration du site (`$admin_mail`), sujet « Abuse report », expéditeur `$noreply`, corps tiré du modèle `abuse-report` (lien vers l'annonce et message). | `ad-report.php:46-51`, `db-install.sql:193`, `admin/include/config.docker.php:16-17` |
| R7 | Après un envoi réussi, la page affiche « Your report has been successfuly sent! » avec un lien « Back to the Ad », puis le formulaire vide ; le corps de l'e-mail est écrit en tête de la réponse, précédé de « content: » (D4). | `templates/ad-report.php:22-27`, `templates/forms/ad-report-form.php:21`, `ad-report.php:48` |
| R8 | Après un envoi refusé, les erreurs sont listées sous « Please correct the following errors » et le message saisi est réaffiché. | `templates/ad-report.php:29-40`, `templates/forms/ad-report-form.php:21` |
| R9 | Les trois écrans d'administration des signalements sont réservés à l'utilisateur d'identifiant 1 ; tout autre visiteur est redirigé vers `admin/index.php` avant tout traitement. | `admin/report-list.php:15-18`, `admin/report-create.php:14-17`, `admin/report-edit.php:19-22` |
| R10 | La liste d'administration affiche 10 signalements par page, du plus récent au plus ancien, avec l'identifiant de l'annonce et de l'auteur, mais pas le message. | `admin/report-list.php:25-32`, `admin/report-list.php:51-66`, `admin/include/db-report.php:34` |
| R11 | La suppression retire un signalement désigné par `d`, sans contrôle d'existence ni message ; un `d` nul, négatif ou non numérique supprime un signalement quelconque (D1). | `admin/report-list.php:20-23`, `admin/include/db-table.php:226-246` |
| R12 | En administration, seul le message se modifie : obligatoire après suppression des balises et des espaces de bord, 200 caractères au plus ; l'annonce et l'auteur restent fixes. | `admin/report-edit.php:44-65`, `admin/report-edit.php:110-116` |
| R13 | L'édition d'un identifiant positif inconnu affiche « Report not exist. » ; sans identifiant, seul un champ « Id » est proposé. | `admin/report-edit.php:24-31`, `admin/report-edit.php:97-104` |
| R14 | Le bouton Reset, après confirmation JavaScript, abandonne la saisie et réaffiche le message enregistré. | `admin/report-edit.php:42`, `admin/report-edit.php:125` |
| R15 | Aucun signalement ne se crée en administration : l'écran « Create » renvoie au site public. | `admin/report-create.php:29` |
| R16 | Le signalement n'a aucune suite automatique : l'annonce signalée reste publiée, son auteur n'est pas prévenu, et modifier ou supprimer le signalement ne prévient personne. | `ad-report.php:37-52`, `admin/report-edit.php:61-68`, `admin/report-list.php:20-23` |

### Cas limites

- **Identifiant absent, nul ou non numérique** : `Ad::exists(0, …)` interroge `ad` sans filtre `id` et répond vrai dès qu'une annonce active existe ; un utilisateur connecté voit le formulaire avec un « Ad id » vide et sans erreur, et son envoi enregistre un signalement d'annonce 0, annoncé comme réussi avec un lien « Back to the Ad » vers `ad.php?id=0` (D3, `ad-report.php:12-18`, `admin/include/db-table.php:204`, `admin/include/db-ad.php:46`).
- **Membre connecté et annonce inconnue** : le panneau « Error » s'affiche **au-dessus du formulaire**, qui reste utilisable avec un « Ad id » vide ; l'envoyer poste `id` vide, donc 0, et retombe dans le cas précédent : le signalement est enregistré pour l'annonce 0 (D11, D3, `templates/ad-report.php:14-18`, `templates/ad-report.php:52`, `templates/forms/ad-report-form.php:12`).
- **Message fait d'espaces** : `strip_tags` sans `trim` le laisse non vide ; il est enregistré et envoyé (D8, `ad-report.php:25-27`). La modification en administration, elle, le refuse (`admin/report-edit.php:46-54`).
- **Message contenant `<` suivi d'un caractère** : `strip_tags` traite le reste du texte comme une balise et le supprime sans prévenir (« Prix <100 euros » devient « Prix ») ; la longueur est contrôlée sur le texte réduit (D9, `ad-report.php:25`, `ad-report.php:32`).
- **Longueur et retours à la ligne** : le compteur JavaScript compte un retour à la ligne pour un caractère, le serveur en reçoit deux (`\r\n`) : un message de 200 caractères au compteur peut être refusé (`js-func.js:57`, `ad-report.php:32`).
- **Annonce expirée mais active** : le signalement est accepté, seul `active = 1` est testé (`ad-report.php:14`).
- **Signalement de sa propre annonce** : rien ne l'empêche (`ad-report.php:20-52`).
- **Champ « Ad id » modifié** : le champ n'est en lecture seule que dans le navigateur ; un `id` posté différent désigne une autre annonce, qui doit seulement être active (`templates/forms/ad-report-form.php:12`, `ad-report.php:12-14`).
- **Envoi répété** : chaque envoi (double clic, rechargement du POST) crée une nouvelle ligne et un nouvel e-mail à l'administrateur ; un même membre peut signaler la même annonce autant de fois qu'il veut (D7, `ad-report.php:44-51`).
- **Modèle d'e-mail supprimé** : `get_content` renvoie une chaîne vide, l'e-mail part sans corps, la trace affiche « content: » seul et la page annonce le succès (`admin/include/db-static-content.php:43-46`, `ad-report.php:46-51`).
- **Annonce ou membre supprimés** : le signalement reste en base, ses liens « Ad id » / « User id » mènent à un enregistrement absent (D10, `db-install.sql:143-151`, `admin/report-list.php:65-66`).
- **Signalement de l'administrateur** : le lien « User id » mène à `user-edit.php?id=1`, que l'écran d'édition des comptes refuse de modifier (`admin/report-list.php:66`, `admin/user-edit.php:17`).
- **Page de liste au-delà de la dernière** : la liste passe `totalItems` sans `itemData`, le Pager plafonne la page courante au nombre de pages (au minimum 1) : un `pageID` au-delà de la dernière page affiche la dernière page, dont les liens « Edit » reprennent le `pageID` demandé (`report-edit.php?pageID=…&amp;id=…`) ; seule la table vide donne `LIMIT 0, 10` et « No records. » (`admin/report-list.php:28-32`, `admin/report-list.php:59`, `admin/report-list.php:70`, `admin/Pager/Common.php:416`, `admin/Pager/Common.php:646-650`, `admin/Pager/Common.php:844`, `admin/Pager/Common.php:1669`, `admin/Pager/Sliding.php:83`, `admin/include/common.php:207-214`).
- **Table vide** : la liste affiche « No records. » ; la base d'exemple ne contient aucun signalement (`admin/report-list.php:59`, `db-install.sql:143-151`).

### Comportements conditionnels

- L'ordre des panneaux publics est fixe : connexion d'abord, existence de l'annonce ensuite, résultat de l'envoi enfin (`templates/ad-report.php:7-44`).
- Les deux erreurs de validation publiques s'excluent : la longueur n'est contrôlée que sur un message non vide (`ad-report.php:27-35`) ; de même en administration (`admin/report-edit.php:51-59`).
- La trace de débogage n'apparaît qu'après un envoi valide (`ad-report.php:37-48`).
- Après un succès en administration, le message affiché est celui qui vient d'être enregistré (`admin/report-edit.php:46`, `admin/report-edit.php:119`).
- Le lien Edit de la liste recopie la chaîne de requête courante (`build_query_string`) : après une suppression, il emporte aussi `d` et `t`, que l'écran d'édition ignore (`admin/report-list.php:69`, `admin/include/common.php:203-218`).

### Règles de validation

| Champ | Contrainte | Message exact | Source |
|---|---|---|---|
| session (envoi public) | Utilisateur connecté | Please log in to use this function or click here to register. | `ad-report.php:20`, `templates/ad-report.php:7-11` |
| `id` (page publique) | Annonce existante avec `active = 1` (identifiant positif ; sinon, une annonce active quelconque suffit, D3) | The requested Ad is not exist or inactive! | `ad-report.php:14`, `templates/ad-report.php:14-18` |
| `message` (envoi public) | Obligatoire après `strip_tags`, sans `trim` | Please enter your message. | `ad-report.php:25-30` |
| `message` (envoi public) | `/^[\s\S]{0,200}$/u` : 200 caractères au plus | The message must be no more than 200 character long. | `ad-report.php:32-35` |
| `id` (modification) | Identifiant > 0 d'un signalement existant | Report not exist. | `admin/report-edit.php:28-31` |
| `message` (modification) | Obligatoire après `strip_tags` et `trim` | The message field is required! | `admin/report-edit.php:46-54` |
| `message` (modification) | `/^[\s\S]{0,200}$/u` : 200 caractères au plus | The message must be no more than 200 character long. | `admin/report-edit.php:56-59` |

#### Défauts constatés

| # | Défaut | Criticité | Catégorie | Impact | Source |
|---|---|---|---|---|---|
| D1 | La suppression de la liste d'administration n'exige pas un identifiant positif : `?d=0`, `?d=-1` ou `?d=abc` exécutent `DELETE FROM report WHERE 1=1 LIMIT 1` et suppriment un signalement quelconque, sans message. | Élevée | Intégrité des données | Limité | `admin/report-list.php:20-23`, `admin/include/db-table.php:230-245` |
| D2 | Aucune protection CSRF : la suppression s'exécute par un simple lien GET (confirmation JavaScript seulement), la modification et l'envoi public par un POST sans jeton ; une page tierce peut faire envoyer un signalement, donc un e-mail à l'administrateur, au nom d'un membre connecté. | Élevée | Sécurité | Limité | `admin/report-list.php:20-23`, `admin/report-list.php:70`, `admin/report-edit.php:44`, `ad-report.php:20` |
| D3 | Un identifiant d'annonce absent, nul ou non numérique passe le contrôle d'existence dès qu'une annonce active existe (`Table::exists` omet alors le filtre `id`) : le formulaire s'affiche sans erreur, et l'envoi enregistre un signalement d'annonce 0, annoncé comme réussi, avec un e-mail qui renvoie vers `ad.php?id=0`. C'est aussi ce que produit l'envoi du formulaire affiché sous l'erreur d'annonce inconnue (D11). | Élevée | Intégrité des données | Limité | `ad-report.php:12-18`, `ad-report.php:44`, `admin/include/db-table.php:204`, `admin/include/db-ad.php:46`, `templates/forms/ad-report-form.php:12` |
| D4 | Une trace de débogage écrit le corps de l'e-mail destiné à l'administrateur (« content: Abuse report: … ») dans la réponse, avant le `DOCTYPE` : la page passe en mode de compatibilité du navigateur, et toute variable ajoutée au modèle par l'administrateur serait montrée à l'auteur du signalement. Retenu `Moyenne` : le modèle livré n'y met que le lien de l'annonce et le message de l'auteur. | Moyenne | Sécurité | Limité | `ad-report.php:48`, `templates/layout/page-top.php:1`, `db-install.sql:193` |
| D5 | L'e-mail envoyé à l'administrateur ne dit ni qui signale ni quel signalement a été créé : `$userid` et `$username` sont calculés mais le modèle ne les utilise pas, et l'identifiant inséré n'est pas récupéré ; l'administrateur doit retrouver le signalement dans une liste qui n'affiche pas les messages. | Moyenne | Qualité | Limité | `ad-report.php:39-44`, `db-install.sql:193`, `admin/report-list.php:51-66` |
| D6 | Le succès est annoncé sans vérifier ni l'insertion ni l'envoi : le retour de `mail()` et l'échec éventuel de l'`INSERT` sont ignorés. | Moyenne | Qualité | Limité | `ad-report.php:44-51`, `admin/include/db.php:125-134` |
| D7 | Aucune limite d'envoi ni contrôle de doublon : chaque soumission, y compris le rechargement du POST, crée une ligne et un e-mail ; un membre peut signaler la même annonce sans fin et inonder la boîte de l'administrateur. | Moyenne | Sécurité | Limité | `ad-report.php:20-52` |
| D8 | L'envoi public ne retire pas les espaces : un message composé d'espaces ou de retours à la ligne est accepté, enregistré et envoyé, alors que la modification en administration le refuse. | Moyenne | Qualité | Limité | `ad-report.php:25-27`, `admin/report-edit.php:46-54` |
| D9 | `strip_tags` sert de filtre de saisie : tout texte qui suit un `<` collé à un caractère (« <100 », « <3 ») disparaît sans avertissement, et la longueur est contrôlée après coup ; le message enregistré et envoyé n'est pas celui saisi. | Moyenne | Intégrité des données | Limité | `ad-report.php:25`, `admin/report-edit.php:46` |
| D10 | Aucune clé étrangère, aucune date ni aucun état : supprimer une annonce (lien secret, administration, bannissement) ou un compte laisse ses signalements rattachés à des identifiants absents, et rien ne distingue un signalement traité d'un signalement en attente. | Moyenne | Intégrité des données | Modéré | `db-install.sql:143-151`, `ad-removal.php:20`, `user-ban.php:27-29`, `admin/ad-list.php:23`, `admin/user-list.php:23` |
| D11 | Pour un utilisateur connecté, la page d'une annonce inconnue ou inactive affiche l'erreur puis le formulaire quand même, avec un « Ad id » vide et un lien Cancel vers `ad.php?id=` ; l'envoyer crée un signalement d'annonce 0 (D3). | Basse | Qualité | Limité | `templates/ad-report.php:14-18`, `templates/ad-report.php:52`, `templates/forms/ad-report-form.php:12`, `templates/forms/ad-report-form.php:40` |
| D12 | Le corps de l'e-mail est produit par `eval()` sur le modèle stocké en base : quiconque peut modifier le contenu `abuse-report` exécute du code PHP à chaque signalement ; le message du membre n'est, lui, qu'une valeur interpolée. Retenu `Élevée` plutôt que `Critique` : la modification du modèle est réservée à l'administrateur. | Élevée | Sécurité | Limité | `ad-report.php:46-47` |
| D13 | L'entrée de menu « Create » mène à une page sans formulaire, qui se contente de dire « Create abuse report on the frontend. ». | Basse | Qualité | Limité | `admin/report-create.php:29`, `admin/include/db-user.php:78` |
| D14 | L'administrateur peut réécrire le message d'un signalement sans trace : seule la nouvelle valeur est gardée, sans auteur ni date de modification, si bien que le texte conservé n'est plus forcément celui de l'auteur. | Moyenne | Intégrité des données | Limité | `admin/report-edit.php:61-65`, `db-install.sql:143-151` |

## Interfaces exposées

### Endpoints HTTP

| Méthode & chemin | Paramètres attendus | Réponse | Erreurs | Middlewares traversés |
|---|---|---|---|---|
| `GET /ad-report.php?id=<id>` | `id` (`$_REQUEST`, entier, 0 par défaut) | 200, page HTML : panneau de connexion (visiteur) ou formulaire « Report abuse » (utilisateur connecté) (`templates/ad-report.php:1-60`) | aucun code d'erreur : 200 avec « The requested Ad is not exist or inactive! » pour un utilisateur connecté si l'annonce est absente ou inactive ; `id` absent ou nul : formulaire sans erreur (D3) | Session PHP (`admin/include/config.php:26`) ; aucune authentification exigée à l'affichage |
| `POST /ad-report.php?id=<id>` | corps urlencodé : `id` (entier, prioritaire sur l'URL), `message` (texte, ≤ 200 caractères), `send` (présence) | 200, trace « content: … » en tête puis panneau « Your report has been successfuly sent! », ou liste d'erreurs (`ad-report.php:20-52`, `templates/ad-report.php:20-42`) | 200 quoi qu'il arrive : messages de validation ; envoi sans session ignoré (panneau de connexion) ; échec d'insertion ou d'envoi non signalé (D6) | Session PHP ; test `User::is_logged_in()` sur le traitement seulement ; aucun jeton CSRF ; aucune limitation de débit |
| `GET /admin/report-list.php` | `pageID` (`$_GET`, entier, page du Pager, défaut 1) | 200, tableau des signalements de la page (`admin/report-list.php:44-82`) | 302 vers `index.php` si non administrateur (`admin/report-list.php:15-18`) ; sinon 200 | Session PHP, garde administrateur |
| `GET /admin/report-list.php?d=<id>` | `d` (`$_GET`, converti en entier), `t` (horodatage, ignoré) | 200, liste relue après `DELETE`, aucun message (`admin/report-list.php:20-23`) | 302 si non administrateur ; identifiant inconnu : 200 sans effet ; `d` ≤ 0 : 200 et un signalement quelconque supprimé (D1) | Garde administrateur ; aucun jeton CSRF |
| `GET /admin/report-create.php` | aucun | 200, « Create abuse report on the frontend. » (`admin/report-create.php:29`) | 302 si non administrateur | Garde administrateur |
| `GET /admin/report-edit.php?id=<id>` | `id` (`$_REQUEST`, entier) | 200, formulaire pré-rempli, ou champ « Id » seul si `id` absent ou ≤ 0 (`admin/report-edit.php:81-129`) | 200 « Report not exist. » si `id` > 0 inconnu ; 302 si non administrateur | Garde administrateur |
| `POST /admin/report-edit.php` | corps urlencodé : `id` (entier) + `report_edit` (présence) + `message` ; ou `reset` ; ou `report_get` + `id` (recherche) | 200, « Report modified succesfuly. » ou liste `ul.errors` (`admin/report-edit.php:42-94`) | 200 avec messages de validation ; 200 « Report not exist. » ; 302 si non administrateur | Garde administrateur ; aucun jeton CSRF |

### Contrôle d'accès

| Action ou route | `ACT-visitor` | `ACT-ad-link-holder` | `ACT-member` | `ACT-admin` | Contrôle |
|---|---|---|---|---|---|
| Voir la page de signalement (`ad-report.php`) | autorisé, panneau de connexion seul | autorisé, panneau de connexion seul | autorisé, formulaire | autorisé, formulaire | aucun contrôle à l'affichage ; formulaire réservé à la session : `templates/ad-report.php:7`, `templates/ad-report.php:52` |
| Envoyer un signalement (`POST ad-report.php`) | ignoré | ignoré | autorisé, toute annonce active, y compris la sienne, et l'annonce 0 (D3) | autorisé | `ad-report.php:20` |
| Voir la liste des signalements (`admin/report-list.php`) | redirigé | redirigé | redirigé | autorisé | `admin/report-list.php:15-18` |
| Supprimer un signalement (`?d=`) | redirigé | redirigé | redirigé | autorisé, tout signalement | `admin/report-list.php:15-18` |
| Ouvrir la création (`admin/report-create.php`) | redirigé | redirigé | redirigé | autorisé (page sans formulaire) | `admin/report-create.php:14-17` |
| Lire et modifier un signalement (`admin/report-edit.php`) | redirigé | redirigé | redirigé | autorisé, tout signalement | `admin/report-edit.php:19-22` |

- Un membre ne peut ni relire, ni modifier, ni retirer ses propres signalements : aucun écran public ne lit la table `report` (`ad-report.php:1-58`).
- L'administrateur est l'utilisateur d'identifiant 1, sans notion de rôle (`admin/include/db-user.php:173-177`, `admin/report-list.php:15`). La garde précède tout traitement et est suivie d'un `exit`.
- Un membre redirigé vers `admin/index.php` y garde sa session : il obtient une page d'administration vide, sans formulaire de connexion ni menu (`admin/index.php:55`, `admin/index.php:88-96`, `admin/page-left.php:7`).
- La garde publique ne porte que sur le traitement : la page s'affiche à tous, mais sans formulaire pour un visiteur (`templates/ad-report.php:52`).

### Pages & routes frontend

| Route | Composant racine | Composants enfants | Gardes | États visuels | Source |
|---|---|---|---|---|---|
| `/ad-report.php?id=<id>` | `templates/ad-report.php` | `templates/layout/page-top.php`, `templates/parts/panels.php`, `templates/forms/ad-report-form.php` (utilisateur connecté), `templates/layout/page-right.php` (formulaire de connexion), `templates/layout/page-footer.php` | aucune redirection ; formulaire affiché à un utilisateur connecté seulement | connexion requise, défaut (formulaire), annonce introuvable, sans identifiant, erreurs, succès (avec trace de débogage en tête) ; ni chargement, ni état vide | `templates/ad-report.php:1-60` |
| `/admin/report-list.php` | `admin/report-list.php` | `admin/page-header.php`, `admin/page-left.php`, liens PEAR Pager, `admin/page-footer.php` | administrateur (id 1), sinon redirection vers `index.php` | liste, vide (« No records. ») ; aucun message après suppression | `admin/report-list.php:34-90` |
| `/admin/report-create.php` | `admin/report-create.php` | `admin/page-header.php`, `admin/page-left.php`, `admin/page-footer.php` | administrateur (id 1), sinon redirection vers `index.php` | un seul état : texte « Create abuse report on the frontend. » | `admin/report-create.php:19-35` |
| `/admin/report-edit.php` | `admin/report-edit.php` | `admin/page-header.php`, `admin/page-left.php`, formulaire `#form_report_edit` (recherche par Id ou édition), `admin/page-footer.php` | administrateur (id 1), sinon redirection vers `index.php` | recherche par identifiant, inexistant, édition, erreurs (`ul.errors`), succès (`p.success`) | `admin/report-edit.php:71-135` |

### Écrans et états

| Écran | État | Feature | Comment l'atteindre | Ce qui l'atteste | Règle | Source |
|---|---|---|---|---|---|---|
| `signalement-annonce` | `non-connecte` | `01_report_form` | Sans être connecté, cliquer « Report abuse » sur une annonce | « Please log in to use this function or click here to register. », aucun formulaire | R3 | `templates/ad-report.php:7-11` |
| `signalement-annonce` | `defaut` | `01_report_form` | Connecté comme membre, cliquer « Report abuse » sur une annonce active | Formulaire « Report abuse », champ « Ad id » rempli en lecture seule, zone « Your message », compteur « The message can be 200 characters more. », bouton « Send », lien « Cancel » | R1 | `templates/forms/ad-report-form.php:5-42` |
| `signalement-annonce` | `annonce-introuvable` | `01_report_form` | Connecté comme membre, ouvrir le signalement d'une annonce inconnue ou inactive | « The requested Ad is not exist or inactive! », suivi du formulaire au « Ad id » vide | D11 | `templates/ad-report.php:14-18`, `templates/ad-report.php:52` |
| `signalement-annonce` | `sans-identifiant` | `01_report_form` | Connecté comme membre, ouvrir la page de signalement sans identifiant d'annonce | Le formulaire « Report abuse » au « Ad id » vide, sans aucun message d'erreur | D3 | `ad-report.php:12-18`, `templates/forms/ad-report-form.php:12` |
| `signalement-annonce` | `message-vide` | `02_report_submit` | Connecté, cliquer « Send » sans message | « Please enter your message. » sous « Please correct the following errors » | R4 | `ad-report.php:27-30`, `templates/ad-report.php:29-40` |
| `signalement-annonce` | `message-trop-long` | `02_report_submit` | Connecté, envoyer un message de 201 caractères | « The message must be no more than 200 character long. » | R4 | `ad-report.php:32-35` |
| `signalement-annonce` | `succes` | `02_report_submit` | Connecté, envoyer un message valide | « Your report has been successfuly sent! » et le lien « Back to the Ad », formulaire vide dessous ; en haut de la page, hors mise en page, le texte « content: Abuse report: … » | R7 | `templates/ad-report.php:22-27`, `ad-report.php:48` |
| `signalement-annonce` | `message-blanc-accepte` | `02_report_submit` | Connecté, envoyer un message fait seulement d'espaces | « Your report has been successfuly sent! » | D8 | `ad-report.php:25-27` |
| `signalement-annonce` | `envoi-annonce-introuvable` | `02_report_submit` | Connecté, ouvrir le signalement d'une annonce inconnue, saisir un message sous l'erreur et cliquer « Send » | « Your report has been successfuly sent! » | D3 | `templates/forms/ad-report-form.php:12`, `ad-report.php:12-44` |
| `admin-signalements` | `defaut` | `03_admin_report_list` | Se connecter à l'administration puis ouvrir la liste des signalements | Le tableau aux colonnes « Id », « Ad id », « User id », « Operations », chaque ligne avec Edit et Delete | R10 | `admin/report-list.php:48-75` |
| `admin-signalements` | `vide` | `03_admin_report_list` | Ouvrir la liste quand aucun signalement n'existe (base d'exemple neuve ; à fournir sinon) | « No records. » | R10 | `admin/report-list.php:59` |
| `admin-signalements` | `acces-refuse` | `03_admin_report_list` | Ouvrir la liste sans être connecté | Le formulaire de connexion de l'administration (« Login », lien « Lost password ») | R9 | `admin/report-list.php:15-18`, `admin/index.php:55-86` |
| `admin-signalements` | `apres-suppression` | `04_admin_report_delete` | Cliquer « Delete » sur un signalement et confirmer | La liste se réaffiche sans la ligne supprimée, sans message | R11 | `admin/report-list.php:20-23` |
| `admin-signalement-creation` | `defaut` | `06_admin_report_create` | Choisir « Create » dans le groupe « Report » du menu | « Create abuse report on the frontend. » | R15 | `admin/report-create.php:29` |
| `admin-signalement-edition` | `defaut` | `05_admin_report_edit` | Cliquer « Edit » sur un signalement de la liste | Titre « Edit Report ( id: N ) », liens « Ad id » et « User id », zone « Message », boutons « Modify » et « Reset » | R12 | `admin/report-edit.php:83`, `admin/report-edit.php:108-125` |
| `admin-signalement-edition` | `sans-id` | `05_admin_report_edit` | Choisir « Edit » dans le menu, sans identifiant | Titre « Edit Report », un champ « Id » et un bouton « Edit » | R13 | `admin/report-edit.php:97-104` |
| `admin-signalement-edition` | `inexistant` | `05_admin_report_edit` | Ouvrir l'édition d'un identifiant inconnu | « Report not exist. » et le champ « Id » | R13 | `admin/report-edit.php:28-31` |
| `admin-signalement-edition` | `message-vide` | `05_admin_report_edit` | Vider le message (ou n'y laisser que des espaces) et cliquer « Modify » | « The message field is required! » | R12 | `admin/report-edit.php:51-54` |
| `admin-signalement-edition` | `message-trop-long` | `05_admin_report_edit` | Saisir 201 caractères et cliquer « Modify » | « The message must be no more than 200 character long. » | R12 | `admin/report-edit.php:56-59` |
| `admin-signalement-edition` | `succes` | `05_admin_report_edit` | Saisir un message valide dans un signalement existant et cliquer « Modify » | « Report modified succesfuly. » | R12 | `admin/report-edit.php:93` |

## Scénarios et règles d'acceptation

### `01_report_form` — Page de signalement d'une annonce

**SC-01_report_form-01** — Ouvrir le signalement d'une annonce en étant connecté
- **Acteur** : `ACT-member` (aussi `ACT-admin`)
- **Déclencheur** : clic sur « Report abuse » depuis la page d'une annonce
- **Préconditions** : session ouverte ; annonce existante et active
- **Étapes** : le membre ouvre l'annonce, clique « Report abuse » ; la page affiche le formulaire.
- **Résultat attendu** : formulaire « Report abuse » avec le champ « Ad id » rempli et non modifiable, la zone « Your message », le compteur « The message can be 200 characters more. », « Send » et « Cancel » (retour à l'annonce).
- **Postconditions** : aucune écriture.
- **Variantes et erreurs** : annonce inconnue ou inactive → « The requested Ad is not exist or inactive! », avec le formulaire quand même (D11) ; aucun identifiant → le formulaire sans erreur, « Ad id » vide (D3).
- **Source** : `templates/ad.php:98`, `ad-report.php:12-18`, `templates/ad-report.php:14-18`, `templates/forms/ad-report-form.php:5-42`

- `RA-01_report_form-01` — Étant donné un membre connecté et une annonce active, quand il ouvre la page de signalement, alors le formulaire « Report abuse » s'affiche avec l'identifiant de l'annonce en lecture seule, le compteur à 200 et un lien « Cancel » vers l'annonce — *observé*
- `RA-01_report_form-02` — Étant donné un membre connecté, quand il ouvre la page de signalement d'une annonce inconnue ou inactive, alors « The requested Ad is not exist or inactive! » s'affiche — *observé*
- `RA-01_report_form-03` — Étant donné un membre connecté et une annonce inconnue, quand la page s'affiche, alors le formulaire de signalement est présenté sous l'erreur, avec un « Ad id » vide (D11) — *à confirmer*
- `RA-01_report_form-04` — Étant donné un membre connecté, quand il ouvre la page de signalement sans identifiant d'annonce alors qu'au moins une annonce active existe, alors le formulaire s'affiche sans erreur, avec un « Ad id » vide (D3) — *à confirmer*
- `RA-01_report_form-05` — Étant donné un membre qui saisit plus de 200 caractères, quand il tape, alors le compteur devient négatif et la zone s'encadre en rouge, sans bloquer l'envoi — *observé*

**SC-01_report_form-02** — Ouvrir le signalement sans être connecté
- **Acteur** : `ACT-visitor` (aussi `ACT-ad-link-holder`)
- **Déclencheur** : clic sur « Report abuse » depuis la page d'une annonce
- **Préconditions** : aucune session
- **Étapes** : le visiteur clique « Report abuse ».
- **Résultat attendu** : panneau « Please log in to use this function or click here to register. », lien vers l'inscription ; pas de formulaire de signalement ; le formulaire de connexion de la colonne de droite reste disponible.
- **Postconditions** : aucune écriture.
- **Variantes et erreurs** : le même panneau s'affiche pour une annonce inconnue.
- **Source** : `templates/ad-report.php:7-11`, `templates/ad-report.php:52`, `templates/layout/page-right.php:9`

- `RA-01_report_form-06` — Étant donné un visiteur non connecté, quand il ouvre la page de signalement d'une annonce, alors seul le panneau « Please log in to use this function or click here to register. » s'affiche, sans formulaire de signalement — *observé*
- `RA-01_report_form-07` — Étant donné un visiteur non connecté, quand il ouvre la page de signalement d'une annonce inconnue, alors il voit le même panneau de connexion et non l'erreur d'annonce — *observé*

### `02_report_submit` — Envoi d'un signalement

**SC-02_report_submit-01** — Signaler une annonce
- **Acteur** : `ACT-member` (aussi `ACT-admin`)
- **Déclencheur** : clic sur « Send »
- **Préconditions** : session ouverte ; annonce active ; modèle `abuse-report` présent
- **Étapes** : le membre saisit un message de 200 caractères au plus et clique « Send ».
- **Résultat attendu** : « Your report has been successfuly sent! » et le lien « Back to the Ad » ; le formulaire est réaffiché vide ; en tête de page, le texte de l'e-mail précédé de « content: » (D4).
- **Postconditions** : une ligne `report` (annonce, auteur, message), sans date ni état ; un e-mail « Abuse report » envoyé à l'adresse d'administration depuis l'adresse `noreply`, contenant le lien de l'annonce et le message, sans l'identité de l'auteur (D5) ; l'annonce reste publiée.
- **Variantes et erreurs** : message vide → « Please enter your message. » ; plus de 200 caractères → « The message must be no more than 200 character long. ».
- **Source** : `ad-report.php:20-52`, `templates/ad-report.php:20-42`, `db-install.sql:193`

- `RA-02_report_submit-01` — Étant donné un membre connecté et une annonce active, quand il envoie un message valide, alors « Your report has been successfuly sent! » s'affiche avec « Back to the Ad » et un signalement est enregistré avec l'annonce, son identifiant et le message — *observé*
- `RA-02_report_submit-02` — Étant donné un signalement valide, quand il est enregistré, alors un e-mail de sujet « Abuse report » part vers l'adresse d'administration du site, expédié par l'adresse `noreply`, avec le lien de l'annonce et le message — *observé*
- `RA-02_report_submit-03` — Étant donné un membre connecté, quand il clique « Send » sans message, alors « Please enter your message. » s'affiche et rien n'est enregistré — *observé*
- `RA-02_report_submit-04` — Étant donné un membre connecté, quand il envoie un message de 201 caractères, alors « The message must be no more than 200 character long. » s'affiche, le message reste dans la zone et rien n'est enregistré — *observé*
- `RA-02_report_submit-05` — Étant donné un signalement valide, quand la page de résultat s'affiche, alors le texte de l'e-mail adressé à l'administrateur apparaît en tête, précédé de « content: » (D4) — *à confirmer*
- `RA-02_report_submit-06` — Étant donné un membre connecté, quand il envoie un message fait d'espaces, alors le signalement est accepté, enregistré et envoyé (D8) — *à confirmer*
- `RA-02_report_submit-07` — Étant donné un message contenant « <100 », quand il est envoyé, alors tout ce qui suit le « < » est supprimé avant l'enregistrement et l'envoi (D9) — *à confirmer*
- `RA-02_report_submit-08` — Étant donné un signalement reçu par e-mail, quand l'administrateur le lit, alors il n'y trouve ni le nom ni l'identifiant de l'auteur, ni l'identifiant du signalement (D5) — *à confirmer*
- `RA-02_report_submit-09` — Étant donné un membre qui renvoie deux fois le même signalement, quand il clique à nouveau « Send », alors un second signalement et un second e-mail sont créés (D7) — *à confirmer*
- `RA-02_report_submit-10` — Étant donné un membre auteur de l'annonce, quand il la signale, alors le signalement est accepté — *observé*
- `RA-02_report_submit-11` — Étant donné une annonce dont la date d'expiration est passée mais encore active, quand un membre la signale, alors le signalement est accepté — *observé*
- `RA-02_report_submit-12` — Étant donné un membre connecté sur la page d'une annonce inconnue, quand il saisit un message sous l'erreur et clique « Send », alors « Your report has been successfuly sent! » s'affiche, avec un lien « Back to the Ad » vers `ad.php?id=0`, et un signalement d'annonce 0 est enregistré (D3) — *à confirmer*
- `RA-02_report_submit-13` — Étant donné un signalement enregistré, quand l'envoi se termine, alors l'annonce signalée reste publiée et son auteur n'est pas prévenu — *observé*

**SC-02_report_submit-02** — Envoyer sans être connecté
- **Acteur** : `ACT-visitor`
- **Déclencheur** : POST du formulaire (session expirée, ou requête forgée)
- **Préconditions** : aucune session
- **Étapes** : la requête porte `send` et un message.
- **Résultat attendu** : le panneau de connexion s'affiche ; aucune erreur de validation.
- **Postconditions** : aucune ligne `report`, aucun e-mail.
- **Variantes et erreurs** : aucune.
- **Source** : `ad-report.php:20`, `templates/ad-report.php:7-11`

- `RA-02_report_submit-14` — Étant donné un visiteur non connecté, quand il poste un message vers la page de signalement, alors rien n'est enregistré ni envoyé et le panneau « Please log in to use this function or click here to register. » s'affiche — *observé*

### `03_admin_report_list` — Liste d'administration des signalements

**SC-03_admin_report_list-01** — Consulter les signalements
- **Acteur** : `ACT-admin`
- **Déclencheur** : entrée « List » du groupe « Report » du menu d'administration
- **Préconditions** : connecté comme utilisateur n° 1
- **Étapes** : l'administrateur ouvre la liste ; il parcourt les pages.
- **Résultat attendu** : tableau « Id », « Ad id », « User id », « Operations », 10 lignes par page, les plus récents d'abord ; « Ad id » et « User id » mènent aux fiches d'annonce et de compte en administration.
- **Postconditions** : aucune écriture.
- **Variantes et erreurs** : table vide → « No records. » ; visiteur sans session → redirection vers la connexion de l'administration ; membre connecté autre que le n° 1 → redirection vers une page d'administration vide (ni formulaire, ni menu).
- **Source** : `admin/report-list.php:15-82`, `admin/index.php:55-96`, `admin/page-left.php:7`, `admin/page-header.php:31`

- `RA-03_admin_report_list-01` — Étant donné des signalements enregistrés, quand l'administrateur ouvre la liste, alors elle affiche les colonnes « Id », « Ad id », « User id » et « Operations », le plus récent en tête, sans le texte des messages — *observé*
- `RA-03_admin_report_list-02` — Étant donné plus de 10 signalements, quand l'administrateur ouvre la liste, alors 10 lignes s'affichent avec des liens de pagination en tête et en pied — *observé*
- `RA-03_admin_report_list-03` — Étant donné aucun signalement, quand l'administrateur ouvre la liste, alors « No records. » s'affiche — *observé*
- `RA-03_admin_report_list-04` — Étant donné un visiteur non connecté, quand il ouvre la liste, alors il est redirigé vers la connexion de l'administration — *observé*
- `RA-03_admin_report_list-05` — Étant donné un membre connecté autre que l'utilisateur n° 1, quand il ouvre la liste, alors il est redirigé vers `admin/index.php`, où, sa session étant ouverte, il obtient une page d'administration vide, sans formulaire « Login » ni menu — *observé*
- `RA-03_admin_report_list-06` — Étant donné un signalement dont l'annonce ou l'auteur n'existe pas (annonce supprimée, ou annonce 0), quand l'administrateur ouvre la liste, alors il s'affiche toujours, avec des liens vers des fiches absentes (D10, D3) — *à confirmer*

### `04_admin_report_delete` — Suppression d'un signalement

**SC-04_admin_report_delete-01** — Supprimer un signalement
- **Acteur** : `ACT-admin`
- **Déclencheur** : clic sur « Delete » dans la liste, confirmé
- **Préconditions** : connecté comme utilisateur n° 1 ; signalement existant
- **Étapes** : l'administrateur clique « Delete », confirme « Are you sure to delete? ».
- **Résultat attendu** : la liste se réaffiche, à la première page, sans le signalement.
- **Postconditions** : la ligne `report` est supprimée ; personne n'est prévenu ; l'annonce n'est pas touchée.
- **Variantes et erreurs** : identifiant inconnu → rien ne change ; identifiant nul ou non numérique → un signalement quelconque est supprimé (D1).
- **Source** : `admin/report-list.php:20-23`, `admin/report-list.php:70`, `admin/include/db-table.php:226-246`

- `RA-04_admin_report_delete-01` — Étant donné un signalement existant, quand l'administrateur le supprime depuis la liste, alors il disparaît de la base et de la liste, sans message — *observé*
- `RA-04_admin_report_delete-02` — Étant donné un identifiant inconnu, quand l'administrateur appelle la suppression, alors aucun signalement n'est supprimé et la liste s'affiche — *observé*
- `RA-04_admin_report_delete-03` — Étant donné l'adresse de suppression appelée avec `d=0` ou une valeur non numérique, quand l'administrateur l'ouvre, alors un signalement quelconque est supprimé (D1) — *à confirmer*
- `RA-04_admin_report_delete-04` — Étant donné un membre connecté autre que l'utilisateur n° 1, quand il appelle la suppression, alors il est redirigé et rien n'est supprimé — *observé*
- `RA-04_admin_report_delete-05` — Étant donné un administrateur connecté, quand une page tierce lui fait ouvrir l'adresse de suppression, alors le signalement est supprimé sans confirmation (D2) — *à confirmer*

### `05_admin_report_edit` — Modification d'un signalement

**SC-05_admin_report_edit-01** — Lire et corriger le message d'un signalement
- **Acteur** : `ACT-admin`
- **Déclencheur** : clic sur « Edit » dans la liste, ou saisie d'un identifiant
- **Préconditions** : connecté comme utilisateur n° 1 ; signalement existant
- **Étapes** : l'administrateur ouvre le signalement, lit le message, le modifie, clique « Modify ».
- **Résultat attendu** : « Report modified succesfuly. », message enregistré réaffiché.
- **Postconditions** : seul `report.message` change, sans trace de l'ancienne valeur (D14) ; aucun e-mail.
- **Variantes et erreurs** : message vide ou fait d'espaces → « The message field is required! » ; plus de 200 caractères → « The message must be no more than 200 character long. » ; identifiant inconnu → « Report not exist. » ; Reset → valeurs enregistrées.
- **Source** : `admin/report-edit.php:17-129`, `admin/index.php:55-96`, `admin/page-left.php:7`

- `RA-05_admin_report_edit-01` — Étant donné un signalement existant, quand l'administrateur en modifie le message et clique « Modify », alors « Report modified succesfuly. » s'affiche et le nouveau message, sans espaces de bord, remplace l'ancien sans en garder trace (D14) — *à confirmer*
- `RA-05_admin_report_edit-02` — Étant donné un signalement ouvert en édition, quand l'administrateur regarde le formulaire, alors le message du signalement est affiché, l'annonce et l'auteur en liens non modifiables — *observé*
- `RA-05_admin_report_edit-03` — Étant donné un signalement ouvert en édition, quand l'administrateur vide le message ou n'y laisse que des espaces et clique « Modify », alors « The message field is required! » s'affiche et rien n'est enregistré — *observé*
- `RA-05_admin_report_edit-04` — Étant donné un signalement ouvert en édition, quand l'administrateur saisit 201 caractères, alors « The message must be no more than 200 character long. » s'affiche — *observé*
- `RA-05_admin_report_edit-05` — Étant donné un identifiant positif inconnu, quand l'administrateur ouvre l'édition, alors « Report not exist. » s'affiche avec un champ « Id » et un bouton « Edit » — *observé*
- `RA-05_admin_report_edit-06` — Étant donné l'édition ouverte sans identifiant, quand la page s'affiche, alors seul un champ « Id » et un bouton « Edit » sont proposés, sans erreur — *observé*
- `RA-05_admin_report_edit-07` — Étant donné une saisie en cours, quand l'administrateur clique « Reset » et confirme, alors le message enregistré est réaffiché — *observé*
- `RA-05_admin_report_edit-08` — Étant donné un membre connecté autre que l'utilisateur n° 1, quand il ouvre l'édition d'un signalement, alors il est redirigé vers `admin/index.php`, où, sa session étant ouverte, il obtient une page d'administration vide, sans formulaire « Login » ni menu — *observé*

### `06_admin_report_create` — Création en administration

**SC-06_admin_report_create-01** — Ouvrir la création en administration
- **Acteur** : `ACT-admin`
- **Déclencheur** : entrée « Create » du groupe « Report »
- **Préconditions** : connecté comme utilisateur n° 1
- **Étapes** : l'administrateur choisit « Create ».
- **Résultat attendu** : « Create abuse report on the frontend. », sans formulaire.
- **Postconditions** : aucune écriture.
- **Variantes et erreurs** : non-administrateur → redirection.
- **Source** : `admin/report-create.php:14-29`, `admin/index.php:55-96`

- `RA-06_admin_report_create-01` — Étant donné l'administrateur connecté, quand il ouvre « Create » des signalements, alors seule la phrase « Create abuse report on the frontend. » s'affiche (D13) — *à confirmer*
- `RA-06_admin_report_create-02` — Étant donné un visiteur ou un membre, quand il ouvre la création, alors il est redirigé vers `admin/index.php` : le visiteur y trouve le formulaire de connexion de l'administration, le membre connecté une page d'administration vide — *observé*

### Synthèse

| Feature | Scénarios | Règles | Dont à confirmer |
|---|---|---|---|
| `01_report_form` | 2 | 7 | 2 |
| `02_report_submit` | 2 | 14 | 6 |
| `03_admin_report_list` | 1 | 6 | 1 |
| `04_admin_report_delete` | 1 | 5 | 2 |
| `05_admin_report_edit` | 1 | 8 | 1 |
| `06_admin_report_create` | 1 | 2 | 1 |
| **Total** | 8 | 42 | 13 |

## Effets de bord et entrées-sorties

### Lectures en base

| Table | Opération | Déclencheur | Source |
|---|---|---|---|
| `ad` | `SELECT id FROM ad WHERE 1=1 AND active='1' AND id='<id>' LIMIT 1`, ou sans filtre `id` si l'identifiant n'est pas positif (D3) | Chaque ouverture ou envoi de la page de signalement | `ad-report.php:14`, `admin/include/db-table.php:198-218` |
| `ad`, `category`, `region` | `SELECT id, <colonnes>, (sous-requêtes de libellés) FROM ad … WHERE 1=1 AND id='<id>' … LIMIT 1` | Test d'existence vrai | `ad-report.php:18`, `admin/include/db-ad.php:44-60`, `admin/include/db-ad.php:86-95` |
| `user` | `SELECT … FROM user WHERE 1=1 AND email='<email de l'annonce>' LIMIT 1` | Annonce trouvée (calcul de `user_id`, non utilisé ici) | `admin/include/db-ad.php:54-56` |
| `static-content` | `SELECT … WHERE slug='abuse-report' LIMIT 1` | Signalement valide | `ad-report.php:46`, `admin/include/db-static-content.php:43-46` |
| `report` | `SELECT COUNT(id) FROM report WHERE 1=1` | Affichage de la liste d'administration | `admin/report-list.php:25`, `admin/include/db-table.php:145-162` |
| `report` | `SELECT id, ad_id, user_id, message FROM report WHERE 1=1 ORDER BY id DESC LIMIT <offset>, 10` | Affichage d'une page de la liste | `admin/report-list.php:32` |
| `report` | `SELECT id, ad_id, user_id, message FROM report WHERE 1=1 AND id='<id>' ORDER BY id DESC LIMIT 1` | Ouverture et relecture de l'édition | `admin/report-edit.php:24`, `admin/report-edit.php:67`, `admin/include/db-table.php:92-101` |
| base entière | `SHOW TABLES` (groupe « Report » du menu) | Chaque page d'administration | `admin/include/db-user.php:70-78` |

### Écritures en base

| Table | Opération | Conditions | Source |
|---|---|---|---|
| `report` | `INSERT INTO report (id,ad_id,user_id,message) VALUES ('','<ad>','<user>','<message>')` puis `SELECT last_insert_id()` | Envoi public valide d'un utilisateur connecté, test d'existence vrai ; à chaque envoi (D7) ; `ad_id` = 0 si l'identifiant n'est pas positif (D3) | `ad-report.php:44`, `admin/include/db-table.php:54-83` |
| `report` | `UPDATE report SET message='<message>' WHERE id=<id>` | Modification valide en administration | `admin/report-edit.php:63-65`, `admin/include/db-table.php:170-189` |
| `report` | `DELETE FROM report WHERE 1=1 AND id='<d>' LIMIT 1`, ou `DELETE FROM report WHERE 1=1 LIMIT 1` si `d` ≤ 0 (D1) | Paramètre `d` présent, administrateur | `admin/report-list.php:20-23`, `admin/include/db-table.php:226-246` |

### Événements émis

| Événement | Charge utile | Déclencheur | Source |
|---|---|---|---|
| E-mail « Abuse report » | Destinataire : `$admin_mail` (variable `ADMIN_EMAIL` en Docker) ; expéditeur : `$noreply` ; corps : modèle `abuse-report` interpolé (`$site_url/ad.php?id=<ad>`, message) | Signalement valide enregistré | `ad-report.php:46-51`, `db-install.sql:193`, `admin/include/config.docker.php:16-17` |

### Appels externes

| Cible | Appel | Données transmises | Conditions | Source |
|---|---|---|---|---|
| Serveur SMTP (Mailpit en Docker) | `mail()` PHP, envoi synchrone, retour ignoré | L'e-mail ci-dessus (lien de l'annonce, message du membre) | Signalement valide | `ad-report.php:51`, `docker/mailpit.ini:2`, `docker-compose.yml:49` |

### Effets induits sur d'autres modules

| Module | Effet | Source |
|---|---|---|
| `11_ads` | La page d'annonce porte le lien « Report abuse », affiché à tous ; le signalement dépend de l'état `active` de l'annonce et ne la modifie pas. Supprimer une annonce ne supprime pas ses signalements (D10). | `templates/ad.php:98`, `ad-report.php:14-18`, `ad-removal.php:20`, `admin/ad-list.php:23` |
| `10_users` | Le signalement porte l'identifiant de l'utilisateur connecté ; bannir ou supprimer un compte laisse ses signalements (D10). La liste d'administration renvoie vers `user-edit.php`. | `ad-report.php:39`, `user-ban.php:27-29`, `admin/user-list.php:23`, `admin/report-list.php:66` |
| `01_static_content` | Le contenu `abuse-report` est le corps de l'e-mail ; il est exécuté par `eval()` (D12) et recopié dans la page (D4) ; le supprimer vide l'e-mail. | `ad-report.php:46-48`, `db-install.sql:193` |
| `07_layout` (transverse) | La table `report` fait apparaître le groupe « Report » (List, Edit, Create) dans le menu d'administration. | `admin/include/db-user.php:75-78` |

## Historique des révisions

| Révision | Date | Ajouts | Corrections |
|---|---|---|---|
| 1 | 2026-11-24 | Première analyse : 6 features (`01_report_form` à `06_admin_report_create`), 6 flux, 16 règles, 14 défauts (D1-D14), 7 endpoints, 4 routes, 20 états d'écran, 8 scénarios, 42 règles d'acceptation. | Cas limite « Page de liste au-delà de la dernière » corrigé (relecture : la dernière page s'affiche) ; ancienne valeur : « le Pager renvoie `(0, 0)`, la requête reçoit `LIMIT -1, 10`, échoue silencieusement et la page affiche un tableau vide sans « No records. » (`admin/report-list.php:30-32`, `admin/report-list.php:59`, `admin/Pager/Common.php:646-652`) ». Test ajouté : T52 de `checks.md`. ; Relecture indépendante : 134 relus, 1 corrigé, 0 à confirmer ; tests : 79 prouvés, 0 contredits, 0 non testés ; inventaire : 0 oubli ajouté, 0 écartés ; Relecture métier du 2026-11-24 : RA-02_report_submit-10, RA-02_report_submit-13 passent *observé* ; signaler sa propre annonce et annonce signalée laissée en ligne sans prévenir l'auteur : voulus ; les 13 règles restées *à confirmer* sont confirmées comme défauts |
