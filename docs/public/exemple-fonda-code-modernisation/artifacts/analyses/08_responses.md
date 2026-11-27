# Analyse du module 08_responses — Réponses aux annonces

## Table des matières

- [Périmètre et fichiers](#périmètre-et-fichiers)
- [Fonctionnalités](#fonctionnalités)
- [Flux d'exécution interne](#flux-dexécution-interne)
  - [Ouverture de la page de réponse](#ouverture-de-la-page-de-réponse)
  - [Envoi d'une réponse](#envoi-dune-réponse)
  - [Affichage de la liste d'administration](#affichage-de-la-liste-dadministration)
  - [Suppression d'une réponse](#suppression-dune-réponse)
  - [Modification d'une réponse](#modification-dune-réponse)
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
| `ad-respond.php` | Contrôleur public : vérifie l'annonce active, valide le message d'un membre connecté, enregistre la réponse et envoie l'e-mail à l'annonceur. |
| `templates/ad-respond.php` | Vue publique : choisit le panneau affiché (connexion requise, annonce inconnue, erreurs, succès) et n'inclut le formulaire que pour un membre connecté. |
| `templates/forms/ad-respond-form.php` | Formulaire « Respond to this ad » : champ caché `id`, zone `message` avec compteur de 500 caractères, boutons Send et Cancel. |
| `admin/include/db-response.php` | Classe `Response` (table `response`, colonnes `ad_id, user_id, message`, tri `ORDER BY id DESC`), sans méthode propre. |
| `db-install.sql` | Schéma de la table `response` et modèle d'e-mail `ad-response-email` (contenu statique n° 5). |
| `db-sample.sql` | Donnée d'exemple : une réponse n° 1 sur l'annonce 2 par le membre 2. |
| `admin/response-list.php` | Écran d'administration : liste paginée (10 par page) et suppression par lien GET `?d=`. |
| `admin/response-edit.php` | Écran d'administration : recherche par identifiant, modification du seul message, Reset. |
| `admin/response-create.php` | Écran d'administration réduit à la phrase « Create response on the frontend. ». |
| `admin/include/db-table.php` | CRUD générique hérité par `Response` (`create`, `get_one`, `get_all`, `count`, `update`, `delete`) et `exists` utilisé sur l'annonce. |
| `templates/parts/panels.php` | Rendu des panneaux d'information et d'erreur de la page publique. |
| `js-func.js` | Fonction `textCounter()` du compteur de caractères du formulaire public. |
| `templates/ad.php` | Page d'annonce (module `11_ads`) : porte le lien « Respond » vers `ad-respond.php`. |

## Fonctionnalités

Ordonnées du plus indépendant au plus dépendant : l'envoi suppose la page de réponse ; les écrans d'administration travaillent sur les réponses enregistrées, la suppression et la modification partant de la liste.

| ID | Nom | Description |
|---|---|---|
| `01_response_form` | Page de réponse à une annonce | Affiche, pour une annonce active, le formulaire de réponse à un membre connecté, ou un panneau qui demande de se connecter ou signale une annonce introuvable. |
| `02_response_submit` | Envoi d'une réponse | Valide le message d'un membre connecté, l'enregistre avec l'annonce et l'auteur, puis l'envoie par e-mail à l'adresse de l'annonce. |
| `03_admin_response_list` | Liste d'administration des réponses | Affiche à l'administrateur les réponses, 10 par page, de la plus récente à la plus ancienne, avec les actions Edit et Delete. |
| `04_admin_response_delete` | Suppression d'une réponse | Permet à l'administrateur de supprimer une réponse depuis la liste. |
| `05_admin_response_edit` | Modification d'une réponse | Permet à l'administrateur de retrouver une réponse par son identifiant et d'en changer le message. |
| `06_admin_response_create` | Création en administration | Entrée de menu « Create » qui renvoie l'administrateur au site public, sans formulaire. |

## Flux d'exécution interne

### Ouverture de la page de réponse

1. La page d'annonce affiche à tous le lien « Respond » vers `ad-respond.php?id=<id>` (`templates/ad.php:84`, `templates/ad.php:88`).
2. `ad-respond.php` charge l'environnement commun (`ad-respond.php:10`), lit `id` dans `$_REQUEST` converti en entier, 0 par défaut (`ad-respond.php:12`).
3. `Ad::exists($r_id, array('active' => 1))` exécute `SELECT id FROM ad WHERE 1=1 AND active='1' AND id='<id>' LIMIT 1` (`ad-respond.php:14`, `admin/include/db-table.php:198-217`). Si l'annonce existe, `Ad::get_one()` la relit avec ses libellés de catégorie et de région, puis cherche l'utilisateur dont l'e-mail est celui de l'annonce (`ad-respond.php:18`, `admin/include/db-ad.php:44-60`).
4. Sans `send` en POST, rien n'est traité ; le template est inclus (`ad-respond.php:54`).
5. Le template décide du panneau, dans cet ordre (`templates/ad-respond.php:7-44`) :
   - visiteur non connecté → panneau « Information » « Please log in to use this function or click here to register. », quel que soit l'état de l'annonce (`templates/ad-respond.php:7-11`) ;
   - membre connecté, annonce absente ou inactive → panneau « Error » « The requested Ad is not exist or inactive! » (`templates/ad-respond.php:14-18`) ;
   - sinon, panneau de succès ou d'erreurs si un envoi a eu lieu (flux suivant).
6. Les panneaux sont rendus par `templates/parts/panels.php:1-19` ; le formulaire n'est inclus que pour un membre connecté, **même si l'annonce n'existe pas** (`templates/ad-respond.php:52`, D9). Il porte le champ caché `id` et le lien Cancel vers `ad.php?id=` (`templates/forms/ad-respond-form.php:9`, `templates/forms/ad-respond-form.php:33`).
7. Le compteur « The message can be … characters more. » est mis à jour à chaque frappe par `textCounter('message', 500, 'message-counter')` : il affiche le reste et encadre la zone en rouge au-delà de 500, sans tronquer ni bloquer l'envoi (`templates/forms/ad-respond-form.php:14-16`, `js-func.js:55-61`).

### Envoi d'une réponse

1. Le formulaire poste `id`, `message` et `send` vers la même URL (pas d'attribut `action`) (`templates/forms/ad-respond-form.php:7-9`, `templates/forms/ad-respond-form.php:25`).
2. Le traitement n'a lieu que si l'annonce active existe **et** que `send` est posté **et** qu'un membre est connecté (`$_SESSION['userid']` présent) (`ad-respond.php:16`, `ad-respond.php:20`, `admin/include/db-user.php:125-128`). Un visiteur qui poste ne déclenche rien : il voit le panneau de connexion.
3. Le message est passé par `strip_tags()`, **sans `trim`** (`ad-respond.php:25`).
4. Validation, erreurs cumulées (`ad-respond.php:22-35`) : vide → « Please enter your message. » ; non vide et plus de 500 caractères (`/^[\s\S]{0,500}$/u`) → « The message must be no more than 500 character long. ».
5. Si valide (`ad-respond.php:37-50`) :
   - `$userid = USER::get_id()` et `$username = USER::get_name()` sont lus de la session (`ad-respond.php:39-40`) ;
   - `Response::create(array('ad_id' => $adid, 'user_id' => $userid, 'message' => $response))` exécute `INSERT INTO response (id,ad_id,user_id,message) VALUES ('', '<ad>', '<user>', '<message échappé>')` puis `SELECT last_insert_id()` (`ad-respond.php:44`, `admin/include/db-table.php:54-83`) ; le résultat n'est pas contrôlé ;
   - le modèle `ad-response-email` est lu (`StaticContent::get_content`, `ad-respond.php:46`, `admin/include/db-static-content.php:43-46`) puis interpolé par `eval("\$content = \"$content\";")` avec les variables locales `$response`, `$adid`, `$site_url`, `$site_title` (`ad-respond.php:47`, `db-install.sql:192`) ;
   - `mail($ad['email'], 'Response to your ad', $content, "From: ".$noreply)` envoie le texte à l'adresse portée par l'annonce ; le retour de `mail()` est ignoré (`ad-respond.php:49`).
6. Le template affiche (`templates/ad-respond.php:20-42`) : en succès, le panneau « Information » « Your response has been successfuly sent! » et le lien « Back to the Ad » vers `ad.php?id=<id>` ; en échec, le panneau « Please correct the following errors » avec un `<li>` par erreur. Le formulaire est réaffiché dans les deux cas : vide après un succès, avec le message saisi (débarrassé de ses balises) après une erreur (`templates/forms/ad-respond-form.php:14`).

#### Appels sortants

- `11_ads` : `Ad::exists`, `Ad::get_one` pour l'annonce et son adresse e-mail (`ad-respond.php:14`, `ad-respond.php:18`).
- `10_users` : `User::is_logged_in`, `User::get_id`, `User::get_name` (session) (`ad-respond.php:20`, `ad-respond.php:39-40`).
- `01_static_content` / `06_mailing` (transverse) : modèle `ad-response-email`, `eval()`, `mail()` (`ad-respond.php:46-49`).

### Affichage de la liste d'administration

1. Garde : non connecté ou identifiant différent de 1 → `Location: index.php` puis `exit` (`admin/response-list.php:15-18`).
2. `Response::count()` donne le total ; le Pager PEAR (mode Sliding, 10 par page, delta 2, `excludeVars` `o, r, d, t, e`) calcule la tranche (`admin/response-list.php:25-30`).
3. `Response::get_all(array(), '', '<from-1>, 10')` exécute `SELECT id, ad_id, user_id, message FROM response WHERE 1=1 ORDER BY id DESC LIMIT <offset>, 10` (`admin/response-list.php:32`, `admin/include/db-response.php:27`, `admin/include/db-response.php:34`, `admin/include/db-table.php:112-136`).
4. Le tableau affiche les colonnes « Id », « Ad id » (lien `ad-edit.php?id=`), « User id » (lien `user-edit.php?id=`), « Operations » (Edit, Delete) ; le message n'est **pas** affiché ; total nul → « No records. » (`admin/response-list.php:48-78`, `admin/response-list.php:59`).
5. Les liens de pagination sont affichés en tête quand le total dépasse 10, et toujours en pied (`admin/response-list.php:44`, `admin/response-list.php:82`).

### Suppression d'une réponse

1. Le lien Delete pointe vers `<SCRIPT_NAME>?d=<id>&t=<time()>#table`, précédé d'un `confirm('Are you sure to delete?')` JavaScript (`admin/response-list.php:70`).
2. Après la garde, si `d` est présent : `$d = (int)$_GET['d']` puis `Response::delete($d)` **sans test `$d > 0`** (`admin/response-list.php:20-23`).
3. `Table::delete` ajoute le filtre `id` seulement si l'identifiant est positif, puis exécute `DELETE FROM response WHERE 1=1 AND id='<d>' LIMIT 1` — ou, pour `d` ≤ 0 ou non numérique, `DELETE FROM response WHERE 1=1 LIMIT 1`, qui supprime une réponse quelconque (D1) (`admin/include/db-table.php:226-246`).
4. Aucun message ; la liste se réaffiche, revenue à la première page (le lien ne reprend pas `pageID`) (`admin/response-list.php:25-32`, `admin/response-list.php:70`).

### Modification d'une réponse

1. `id` est lu dans `$_REQUEST` (entier, 0 par défaut), puis la garde administrateur s'applique (`admin/response-edit.php:17-22`).
2. `Response::get_one(0, array('id' => $g_id))` cherche `WHERE id='<id>'` ; avec `id` = 0, le filtre `id='0'` ne trouve rien (`admin/response-edit.php:24`, `admin/include/db-table.php:92-101`).
3. `id` > 0 inconnu → erreur « Response not exist. » (`admin/response-edit.php:28-31`). Sans enregistrement, le formulaire n'offre qu'un champ « Id » et un bouton « Edit » (`response_get`), qui reposte l'identifiant (`admin/response-edit.php:97-104`).
4. Enregistrement trouvé : `ad_id`, `user_id`, `message` pré-remplis, titre « Edit Response ( id: N ) » (`admin/response-edit.php:33-40`, `admin/response-edit.php:83`). L'annonce et l'auteur sont affichés en liens vers `ad-edit.php` et `user-edit.php`, non modifiables (`admin/response-edit.php:110-116`).
5. `reset` posté → `unset($_POST)` : la saisie est abandonnée, les valeurs enregistrées réaffichées (`admin/response-edit.php:42`, `admin/response-edit.php:125`).
6. `response_edit` posté sur un enregistrement existant : message passé par `strip_tags` puis `trim` ; vide → « The message field is required! » ; plus de 500 caractères → « The message must be no more than 500 character long. » (`admin/response-edit.php:44-59`).
7. Valide → `Response::update($g_id, array('message' => …))` (`UPDATE response SET message='<…>' WHERE id=<id>`) puis relecture ; « Response modified succesfuly. » (`admin/response-edit.php:61-68`, `admin/response-edit.php:93`, `admin/include/db-table.php:170-189`).

### Écran de création en administration

1. Garde administrateur (`admin/response-create.php:14-17`).
2. La page n'affiche que le titre « Create response on the frontend. » ; aucun formulaire, aucune écriture (`admin/response-create.php:29`). L'entrée « Create » du menu vient de la liste des tables (`admin/include/db-user.php:75-78`).

## Règles du métier

### Règles métier implémentées

| # | Règle | Source |
|---|---|---|
| R1 | On ne répond qu'à une annonce existante et active (`active = 1`) ; l'expiration n'est pas contrôlée. | `ad-respond.php:14-16` |
| R2 | Seul un utilisateur connecté (membre ou administrateur) peut envoyer une réponse ; un envoi sans session est ignoré sans message d'erreur propre. | `ad-respond.php:20`, `templates/ad-respond.php:7-11` |
| R3 | Un visiteur non connecté voit uniquement le panneau « Please log in to use this function or click here to register. », sans formulaire, même si l'annonce n'existe pas. | `templates/ad-respond.php:7-11`, `templates/ad-respond.php:52` |
| R4 | Le message est débarrassé de ses balises HTML, obligatoire et limité à 500 caractères ; les espaces ne sont pas retirés. | `ad-respond.php:25-35` |
| R5 | Une réponse valide est enregistrée avec l'annonce, l'identifiant du membre connecté et le message. | `ad-respond.php:39-44`, `admin/include/db-response.php:27` |
| R6 | Chaque réponse valide est envoyée par e-mail à l'adresse de l'annonce, sujet « Response to your ad », expéditeur `$noreply`, corps tiré du modèle `ad-response-email` (message, lien vers l'annonce, nom et URL du site). | `ad-respond.php:46-49`, `db-install.sql:192` |
| R7 | Après un envoi réussi, la page affiche « Your response has been successfuly sent! » avec un lien « Back to the Ad », puis le formulaire vide. | `templates/ad-respond.php:22-27`, `templates/forms/ad-respond-form.php:14` |
| R8 | Après un envoi refusé, les erreurs sont listées sous « Please correct the following errors » et le message saisi est réaffiché. | `templates/ad-respond.php:29-40`, `templates/forms/ad-respond-form.php:14` |
| R9 | Les trois écrans d'administration des réponses sont réservés à l'utilisateur d'identifiant 1 ; tout autre visiteur est redirigé vers `admin/index.php` avant tout traitement. | `admin/response-list.php:15-18`, `admin/response-create.php:14-17`, `admin/response-edit.php:19-22` |
| R10 | La liste d'administration affiche 10 réponses par page, de la plus récente à la plus ancienne, avec l'identifiant de l'annonce et de l'auteur, mais pas le message. | `admin/response-list.php:25-32`, `admin/response-list.php:51-66`, `admin/include/db-response.php:34` |
| R11 | La suppression retire une réponse désignée par `d`, sans contrôle d'existence ni message ; un `d` nul, négatif ou non numérique supprime une réponse quelconque (D1). | `admin/response-list.php:20-23`, `admin/include/db-table.php:226-246` |
| R12 | En administration, seul le message se modifie : obligatoire après suppression des balises et des espaces de bord, 500 caractères au plus ; l'annonce et l'auteur restent fixes. | `admin/response-edit.php:44-65`, `admin/response-edit.php:110-116` |
| R13 | L'édition d'un identifiant positif inconnu affiche « Response not exist. » ; sans identifiant, seul un champ « Id » est proposé. | `admin/response-edit.php:24-31`, `admin/response-edit.php:97-104` |
| R14 | Le bouton Reset, après confirmation JavaScript, abandonne la saisie et réaffiche le message enregistré. | `admin/response-edit.php:42`, `admin/response-edit.php:125` |
| R15 | Aucune réponse ne se crée en administration : l'écran « Create » renvoie au site public. | `admin/response-create.php:29` |
| R16 | Modifier ou supprimer une réponse en administration ne prévient personne ; l'e-mail déjà envoyé à l'annonceur n'est pas concerné. | `admin/response-edit.php:61-68`, `admin/response-list.php:20-23` |

### Cas limites

- **Message fait d'espaces** : `strip_tags` sans `trim` le laisse non vide ; il est enregistré et envoyé (D6, `ad-respond.php:25-27`). La modification en administration, elle, le refuse (`admin/response-edit.php:46-54`).
- **Message contenant `<` suivi d'un caractère** : `strip_tags` traite le reste du texte comme une balise et le supprime sans prévenir (« Prix <100 euros » devient « Prix ») ; la longueur est contrôlée sur le texte réduit (D7, `ad-respond.php:25`, `ad-respond.php:32`).
- **Longueur et retours à la ligne** : le compteur JavaScript compte un retour à la ligne pour un caractère, le serveur en reçoit deux (`\r\n`) : un message de 500 caractères au compteur peut être refusé (`js-func.js:57`, `ad-respond.php:32`).
- **Annonce expirée mais active** : la réponse est acceptée, seul `active = 1` est testé (`ad-respond.php:14`).
- **Réponse à sa propre annonce** : rien ne l'empêche ; l'e-mail part à l'adresse de l'annonce, donc à l'auteur lui-même (`ad-respond.php:20-49`).
- **Membre connecté et annonce inconnue** : le panneau « Error » s'affiche **au-dessus du formulaire**, qui reste utilisable avec un `id` vide ; le renvoyer redonne la même erreur (D9, `templates/ad-respond.php:14-18`, `templates/ad-respond.php:52`, `templates/forms/ad-respond-form.php:9`).
- **Envoi répété** : chaque envoi (double clic, rechargement du POST) crée une nouvelle ligne et un nouvel e-mail (D5, `ad-respond.php:44-49`).
- **Modèle d'e-mail supprimé** : `get_content` renvoie une chaîne vide, l'e-mail part sans corps et la page annonce le succès (`admin/include/db-static-content.php:43-46`, `ad-respond.php:46-49`).
- **Annonce ou membre supprimés** : la réponse reste en base, ses liens « Ad id » / « User id » mènent à un enregistrement absent ; la donnée d'exemple n° 1 pointe déjà l'annonce 2, inexistante (D8, `db-sample.sql:49-50`, `admin/response-list.php:65-66`).
- **Réponse de l'administrateur** : le lien « User id » mène à `user-edit.php?id=1`, que l'écran d'édition des comptes refuse de modifier (`admin/response-list.php:66`, `admin/user-edit.php:17`).
- **Page de liste au-delà de la dernière** : le Pager renvoie `(0, 0)`, la requête reçoit `LIMIT -1, 10`, échoue silencieusement et la page affiche un tableau vide sans « No records. » (`admin/response-list.php:30-32`, `admin/response-list.php:59`, `admin/Pager/Common.php:646-652`).
- **Table vide** : la liste affiche « No records. » (`admin/response-list.php:59`).

### Comportements conditionnels

- L'ordre des panneaux publics est fixe : connexion d'abord, existence de l'annonce ensuite, résultat de l'envoi enfin (`templates/ad-respond.php:7-44`).
- Les deux erreurs de validation publiques s'excluent : la longueur n'est contrôlée que sur un message non vide (`ad-respond.php:27-35`) ; de même en administration (`admin/response-edit.php:51-59`).
- Après un succès en administration, le message affiché est celui qui vient d'être enregistré (`admin/response-edit.php:46`, `admin/response-edit.php:119`).
- Le lien Edit de la liste recopie la chaîne de requête courante (`build_query_string`) : après une suppression, il emporte aussi `d` et `t`, que l'écran d'édition ignore (`admin/response-list.php:69`, `admin/include/common.php:203-218`).

### Règles de validation

| Champ | Contrainte | Message exact | Source |
|---|---|---|---|
| session (envoi public) | Utilisateur connecté | Please log in to use this function or click here to register. | `ad-respond.php:20`, `templates/ad-respond.php:7-11` |
| `id` (page publique) | Annonce existante avec `active = 1` | The requested Ad is not exist or inactive! | `ad-respond.php:14`, `templates/ad-respond.php:14-18` |
| `message` (envoi public) | Obligatoire après `strip_tags`, sans `trim` | Please enter your message. | `ad-respond.php:25-30` |
| `message` (envoi public) | `/^[\s\S]{0,500}$/u` : 500 caractères au plus | The message must be no more than 500 character long. | `ad-respond.php:32-35` |
| `id` (modification) | Identifiant > 0 d'une réponse existante | Response not exist. | `admin/response-edit.php:28-31` |
| `message` (modification) | Obligatoire après `strip_tags` et `trim` | The message field is required! | `admin/response-edit.php:46-54` |
| `message` (modification) | `/^[\s\S]{0,500}$/u` : 500 caractères au plus | The message must be no more than 500 character long. | `admin/response-edit.php:56-59` |

#### Défauts constatés

| # | Défaut | Criticité | Catégorie | Impact | Source |
|---|---|---|---|---|---|
| D1 | La suppression de la liste d'administration n'exige pas un identifiant positif : `?d=0`, `?d=-1` ou `?d=abc` exécutent `DELETE FROM response WHERE 1=1 LIMIT 1` et suppriment une réponse quelconque, sans message (les écrans voisins, comme celui des durées, testent `$d > 0`). | Élevée | Intégrité des données | Limité | `admin/response-list.php:20-23`, `admin/include/db-table.php:230-245` |
| D2 | Aucune protection CSRF : la suppression s'exécute par un simple lien GET (confirmation JavaScript seulement), la modification et l'envoi public par un POST sans jeton ; une page tierce peut faire envoyer une réponse, donc un e-mail, au nom d'un membre connecté. | Élevée | Sécurité | Limité | `admin/response-list.php:20-23`, `admin/response-list.php:70`, `admin/response-edit.php:44`, `ad-respond.php:20` |
| D3 | L'e-mail envoyé à l'annonceur ne contient ni le nom, ni l'adresse, ni l'identifiant de l'auteur, et part de l'adresse `$noreply` sans `Reply-To` : `$userid` et `$username` sont calculés mais le modèle ne les utilise pas, si bien que l'annonceur ne peut répondre que si le message contient lui-même un contact. | Élevée | Qualité | Limité | `ad-respond.php:39-40`, `ad-respond.php:49`, `db-install.sql:192` |
| D4 | Le succès est annoncé sans vérifier ni l'insertion ni l'envoi : le retour de `mail()` et l'échec éventuel de l'`INSERT` sont ignorés. | Moyenne | Qualité | Limité | `ad-respond.php:44-49`, `admin/include/db.php:125-134` |
| D5 | Aucune limite d'envoi ni contrôle de doublon : chaque soumission, y compris le rechargement du POST, crée une ligne et un e-mail ; un membre peut ainsi inonder un annonceur depuis l'adresse du site. | Moyenne | Sécurité | Limité | `ad-respond.php:20-50` |
| D6 | L'envoi public ne retire pas les espaces : un message composé d'espaces ou de retours à la ligne est accepté, enregistré et envoyé, alors que la modification en administration le refuse. | Moyenne | Qualité | Limité | `ad-respond.php:25-27`, `admin/response-edit.php:46-54` |
| D7 | `strip_tags` sert de filtre de saisie : tout texte qui suit un `<` collé à un caractère (« <100 », « <3 ») disparaît sans avertissement, et la longueur est contrôlée après coup ; le message enregistré et envoyé n'est pas celui saisi. | Moyenne | Intégrité des données | Limité | `ad-respond.php:25`, `admin/response-edit.php:46` |
| D8 | Aucune clé étrangère ni suppression en cascade : supprimer une annonce (lien secret, administration, bannissement) ou un compte laisse ses réponses en base, rattachées à des identifiants absents ; la donnée d'exemple référence déjà l'annonce 2, qui n'existe pas. | Moyenne | Intégrité des données | Modéré | `db-install.sql:159-167`, `ad-removal.php:20`, `user-ban.php:27-29`, `admin/ad-list.php:23`, `db-sample.sql:49-50` |
| D9 | Pour un membre connecté, la page d'une annonce inconnue ou inactive affiche l'erreur puis le formulaire quand même, avec un champ `id` vide et un lien Cancel vers `ad.php?id=`. | Basse | Qualité | Limité | `templates/ad-respond.php:14-18`, `templates/ad-respond.php:52`, `templates/forms/ad-respond-form.php:9`, `templates/forms/ad-respond-form.php:33` |
| D10 | Le corps de l'e-mail est produit par `eval()` sur le modèle stocké en base : quiconque peut modifier le contenu `ad-response-email` exécute du code PHP à chaque réponse ; le message du membre n'est, lui, qu'une valeur interpolée. Retenu `Élevée` plutôt que `Critique` : la modification du modèle est réservée à l'administrateur. | Élevée | Sécurité | Limité | `ad-respond.php:46-47` |
| D11 | L'entrée de menu « Create » mène à une page sans formulaire, qui se contente de dire « Create response on the frontend. ». | Basse | Qualité | Limité | `admin/response-create.php:29`, `admin/include/db-user.php:78` |

## Interfaces exposées

### Endpoints HTTP

| Méthode & chemin | Paramètres attendus | Réponse | Erreurs | Middlewares traversés |
|---|---|---|---|---|
| `GET /ad-respond.php?id=<id>` | `id` (`$_REQUEST`, entier, 0 par défaut) | 200, page HTML : panneau de connexion (visiteur) ou formulaire « Respond to this ad » (membre) (`templates/ad-respond.php:1-60`) | aucun code d'erreur : 200 avec « The requested Ad is not exist or inactive! » pour un membre si l'annonce est absente ou inactive | Session PHP (`admin/include/config.php:26`) ; aucune authentification exigée à l'affichage |
| `POST /ad-respond.php?id=<id>` | corps urlencodé : `id` (entier), `message` (texte, ≤ 500 caractères), `send` (présence) | 200, panneau « Your response has been successfuly sent! » ou liste d'erreurs (`ad-respond.php:20-50`, `templates/ad-respond.php:20-42`) | 200 quoi qu'il arrive : messages de validation ; envoi sans session ignoré (panneau de connexion) ; échec d'insertion ou d'envoi non signalé (D4) | Session PHP ; test `User::is_logged_in()` sur le traitement seulement ; aucun jeton CSRF ; aucune limitation de débit |
| `GET /admin/response-list.php` | `pageID` (`$_GET`, entier, page du Pager, défaut 1) | 200, tableau des réponses de la page (`admin/response-list.php:44-82`) | 302 vers `index.php` si non administrateur (`admin/response-list.php:15-18`) ; sinon 200 | Session PHP, garde administrateur |
| `GET /admin/response-list.php?d=<id>` | `d` (`$_GET`, converti en entier), `t` (horodatage, ignoré) | 200, liste relue après `DELETE`, aucun message (`admin/response-list.php:20-23`) | 302 si non administrateur ; identifiant inconnu : 200 sans effet ; `d` ≤ 0 : 200 et une réponse quelconque supprimée (D1) | Garde administrateur ; aucun jeton CSRF |
| `GET /admin/response-create.php` | aucun | 200, « Create response on the frontend. » (`admin/response-create.php:29`) | 302 si non administrateur | Garde administrateur |
| `GET /admin/response-edit.php?id=<id>` | `id` (`$_REQUEST`, entier) | 200, formulaire pré-rempli, ou champ « Id » seul si `id` absent ou ≤ 0 (`admin/response-edit.php:81-129`) | 200 « Response not exist. » si `id` > 0 inconnu ; 302 si non administrateur | Garde administrateur |
| `POST /admin/response-edit.php` | corps urlencodé : `id` (entier) + `response_edit` (présence) + `message` ; ou `reset` ; ou `response_get` + `id` (recherche) | 200, « Response modified succesfuly. » ou liste `ul.errors` (`admin/response-edit.php:42-94`) | 200 avec messages de validation ; 200 « Response not exist. » ; 302 si non administrateur | Garde administrateur ; aucun jeton CSRF |

### Contrôle d'accès

| Action ou route | `ACT-visitor` | `ACT-ad-link-holder` | `ACT-member` | `ACT-admin` | Contrôle |
|---|---|---|---|---|---|
| Voir la page de réponse (`ad-respond.php`) | autorisé, panneau de connexion seul | autorisé, panneau de connexion seul | autorisé, formulaire | autorisé, formulaire | aucun contrôle à l'affichage ; formulaire réservé à la session : `templates/ad-respond.php:7`, `templates/ad-respond.php:52` |
| Envoyer une réponse (`POST ad-respond.php`) | ignoré | ignoré | autorisé, toute annonce active, y compris la sienne | autorisé | `ad-respond.php:20` |
| Voir la liste des réponses (`admin/response-list.php`) | redirigé | redirigé | redirigé | autorisé | `admin/response-list.php:15-18` |
| Supprimer une réponse (`?d=`) | redirigé | redirigé | redirigé | autorisé, toute réponse | `admin/response-list.php:15-18` |
| Ouvrir la création (`admin/response-create.php`) | redirigé | redirigé | redirigé | autorisé (page sans formulaire) | `admin/response-create.php:14-17` |
| Modifier une réponse (`admin/response-edit.php`) | redirigé | redirigé | redirigé | autorisé, toute réponse | `admin/response-edit.php:19-22` |

- Un membre ne peut ni relire, ni modifier, ni supprimer ses propres réponses : aucun écran public ne liste la table `response` (`ad-respond.php:1-56`).
- L'administrateur est l'utilisateur d'identifiant 1, sans notion de rôle (`admin/include/db-user.php:173-177`, `admin/response-list.php:15`). La garde précède tout traitement et est suivie d'un `exit`.
- La garde publique ne porte que sur le traitement : la page s'affiche à tous, mais sans formulaire pour un visiteur (`templates/ad-respond.php:52`).

### Pages & routes frontend

| Route | Composant racine | Composants enfants | Gardes | États visuels | Source |
|---|---|---|---|---|---|
| `/ad-respond.php?id=<id>` | `templates/ad-respond.php` | `templates/layout/page-top.php`, `templates/parts/panels.php`, `templates/forms/ad-respond-form.php` (membre connecté), `templates/layout/page-right.php` (formulaire de connexion), `templates/layout/page-footer.php` | aucune redirection ; formulaire affiché à un utilisateur connecté seulement | connexion requise, défaut (formulaire), annonce introuvable, erreurs, succès ; ni chargement, ni état vide | `templates/ad-respond.php:1-60` |
| `/admin/response-list.php` | `admin/response-list.php` | `admin/page-header.php`, `admin/page-left.php`, liens PEAR Pager, `admin/page-footer.php` | administrateur (id 1), sinon redirection vers `index.php` | liste, vide (« No records. ») ; aucun message après suppression | `admin/response-list.php:34-90` |
| `/admin/response-create.php` | `admin/response-create.php` | `admin/page-header.php`, `admin/page-left.php`, `admin/page-footer.php` | administrateur (id 1), sinon redirection vers `index.php` | un seul état : texte « Create response on the frontend. » | `admin/response-create.php:19-35` |
| `/admin/response-edit.php` | `admin/response-edit.php` | `admin/page-header.php`, `admin/page-left.php`, formulaire `#form_response_edit` (recherche par Id ou édition), `admin/page-footer.php` | administrateur (id 1), sinon redirection vers `index.php` | recherche par identifiant, inexistante, édition, erreurs (`ul.errors`), succès (`p.success`) | `admin/response-edit.php:71-135` |

### Écrans et états

| Écran | État | Feature | Comment l'atteindre | Ce qui l'atteste | Règle | Source |
|---|---|---|---|---|---|---|
| `reponse-annonce` | `non-connecte` | `01_response_form` | Sans être connecté, cliquer « Respond » sur une annonce | « Please log in to use this function or click here to register. », aucun formulaire | R3 | `templates/ad-respond.php:7-11` |
| `reponse-annonce` | `defaut` | `01_response_form` | Connecté comme membre, cliquer « Respond » sur une annonce active | Formulaire « Respond to this ad », zone « Your message », compteur « The message can be 500 characters more. », boutons « Send » et « Cancel » | R1 | `templates/forms/ad-respond-form.php:5-35` |
| `reponse-annonce` | `annonce-introuvable` | `01_response_form` | Connecté comme membre, ouvrir la réponse d'une annonce inconnue ou inactive | « The requested Ad is not exist or inactive! », suivi du formulaire | D9 | `templates/ad-respond.php:14-18`, `templates/ad-respond.php:52` |
| `reponse-annonce` | `message-vide` | `02_response_submit` | Connecté, cliquer « Send » sans message | « Please enter your message. » sous « Please correct the following errors » | R4 | `ad-respond.php:27-30`, `templates/ad-respond.php:29-40` |
| `reponse-annonce` | `message-trop-long` | `02_response_submit` | Connecté, envoyer un message de 501 caractères | « The message must be no more than 500 character long. » | R4 | `ad-respond.php:32-35` |
| `reponse-annonce` | `succes` | `02_response_submit` | Connecté, envoyer un message valide | « Your response has been successfuly sent! » et le lien « Back to the Ad », formulaire vide dessous | R7 | `templates/ad-respond.php:22-27` |
| `reponse-annonce` | `message-blanc-accepte` | `02_response_submit` | Connecté, envoyer un message fait seulement d'espaces | « Your response has been successfuly sent! » | D6 | `ad-respond.php:25-27` |
| `admin-reponses` | `defaut` | `03_admin_response_list` | Se connecter à l'administration puis ouvrir la liste des réponses | Le tableau aux colonnes « Id », « Ad id », « User id », « Operations », chaque ligne avec Edit et Delete | R10 | `admin/response-list.php:48-75` |
| `admin-reponses` | `vide` | `03_admin_response_list` | Ouvrir la liste quand aucune réponse n'existe (à fournir : supposerait de vider la table) | « No records. » | R10 | `admin/response-list.php:59` |
| `admin-reponses` | `acces-refuse` | `03_admin_response_list` | Ouvrir la liste sans être connecté | Le formulaire de connexion de l'administration (« Login », lien « Lost password ») | R9 | `admin/response-list.php:15-18`, `admin/index.php:55-86` |
| `admin-reponses` | `apres-suppression` | `04_admin_response_delete` | Cliquer « Delete » sur une réponse et confirmer | La liste se réaffiche sans la ligne supprimée, sans message | R11 | `admin/response-list.php:20-23` |
| `admin-reponse-creation` | `defaut` | `06_admin_response_create` | Choisir « Create » dans le groupe « Response » du menu | « Create response on the frontend. » | R15 | `admin/response-create.php:29` |
| `admin-reponse-edition` | `defaut` | `05_admin_response_edit` | Cliquer « Edit » sur une réponse de la liste | Titre « Edit Response ( id: N ) », liens « Ad id » et « User id », zone « Message », boutons « Modify » et « Reset » | R12 | `admin/response-edit.php:83`, `admin/response-edit.php:108-125` |
| `admin-reponse-edition` | `sans-id` | `05_admin_response_edit` | Choisir « Edit » dans le menu, sans identifiant | Titre « Edit Response », un champ « Id » et un bouton « Edit » | R13 | `admin/response-edit.php:97-104` |
| `admin-reponse-edition` | `inexistante` | `05_admin_response_edit` | Ouvrir l'édition d'un identifiant inconnu | « Response not exist. » et le champ « Id » | R13 | `admin/response-edit.php:28-31` |
| `admin-reponse-edition` | `message-vide` | `05_admin_response_edit` | Vider le message (ou n'y laisser que des espaces) et cliquer « Modify » | « The message field is required! » | R12 | `admin/response-edit.php:51-54` |
| `admin-reponse-edition` | `message-trop-long` | `05_admin_response_edit` | Saisir 501 caractères et cliquer « Modify » | « The message must be no more than 500 character long. » | R12 | `admin/response-edit.php:56-59` |
| `admin-reponse-edition` | `succes` | `05_admin_response_edit` | Saisir un message valide dans une réponse existante et cliquer « Modify » | « Response modified succesfuly. » | R12 | `admin/response-edit.php:93` |

## Scénarios et règles d'acceptation

### `01_response_form` — Page de réponse à une annonce

**SC-01_response_form-01** — Ouvrir la réponse à une annonce en étant connecté
- **Acteur** : `ACT-member` (aussi `ACT-admin`)
- **Déclencheur** : clic sur « Respond » depuis la page d'une annonce
- **Préconditions** : session ouverte ; annonce existante et active
- **Étapes** : le membre ouvre l'annonce, clique « Respond » ; la page affiche le formulaire.
- **Résultat attendu** : formulaire « Respond to this ad » avec la zone « Your message », le compteur « The message can be 500 characters more. », « Send » et « Cancel » (retour à l'annonce).
- **Postconditions** : aucune écriture.
- **Variantes et erreurs** : annonce inconnue ou inactive → « The requested Ad is not exist or inactive! », avec le formulaire quand même (D9).
- **Source** : `templates/ad.php:88`, `ad-respond.php:12-18`, `templates/ad-respond.php:14-18`, `templates/forms/ad-respond-form.php:5-35`

- `RA-01_response_form-01` — Étant donné un membre connecté et une annonce active, quand il ouvre la page de réponse, alors le formulaire « Respond to this ad » s'affiche avec le compteur à 500 et un lien « Cancel » vers l'annonce — *observé*
- `RA-01_response_form-02` — Étant donné un membre connecté, quand il ouvre la page de réponse d'une annonce inconnue ou inactive, alors « The requested Ad is not exist or inactive! » s'affiche — *observé*
- `RA-01_response_form-03` — Étant donné un membre connecté et une annonce inconnue, quand la page s'affiche, alors le formulaire de réponse est présenté sous l'erreur, avec un identifiant vide (D9) — *à confirmer*
- `RA-01_response_form-04` — Étant donné un membre qui saisit plus de 500 caractères, quand il tape, alors le compteur devient négatif et la zone s'encadre en rouge, sans bloquer l'envoi — *observé*

**SC-01_response_form-02** — Ouvrir la réponse sans être connecté
- **Acteur** : `ACT-visitor` (aussi `ACT-ad-link-holder`)
- **Déclencheur** : clic sur « Respond » depuis la page d'une annonce
- **Préconditions** : aucune session
- **Étapes** : le visiteur clique « Respond ».
- **Résultat attendu** : panneau « Please log in to use this function or click here to register. », lien vers l'inscription ; pas de formulaire de réponse ; le formulaire de connexion de la colonne de droite reste disponible.
- **Postconditions** : aucune écriture.
- **Variantes et erreurs** : le même panneau s'affiche pour une annonce inconnue.
- **Source** : `templates/ad-respond.php:7-11`, `templates/ad-respond.php:52`, `templates/layout/page-right.php:9`

- `RA-01_response_form-05` — Étant donné un visiteur non connecté, quand il ouvre la page de réponse d'une annonce, alors seul le panneau « Please log in to use this function or click here to register. » s'affiche, sans formulaire de réponse — *observé*
- `RA-01_response_form-06` — Étant donné un visiteur non connecté, quand il ouvre la page de réponse d'une annonce inconnue, alors il voit le même panneau de connexion et non l'erreur d'annonce — *observé*

### `02_response_submit` — Envoi d'une réponse

**SC-02_response_submit-01** — Répondre à une annonce
- **Acteur** : `ACT-member` (aussi `ACT-admin`)
- **Déclencheur** : clic sur « Send »
- **Préconditions** : session ouverte ; annonce active ; modèle `ad-response-email` présent
- **Étapes** : le membre saisit un message de 500 caractères au plus et clique « Send ».
- **Résultat attendu** : « Your response has been successfuly sent! » et le lien « Back to the Ad » ; le formulaire est réaffiché vide.
- **Postconditions** : une ligne `response` (annonce, membre, message) ; un e-mail « Response to your ad » envoyé à l'adresse de l'annonce depuis l'adresse `noreply`, contenant le message et le lien de l'annonce, sans l'identité de l'auteur (D3).
- **Variantes et erreurs** : message vide → « Please enter your message. » ; plus de 500 caractères → « The message must be no more than 500 character long. ».
- **Source** : `ad-respond.php:20-50`, `templates/ad-respond.php:20-42`, `db-install.sql:192`

- `RA-02_response_submit-01` — Étant donné un membre connecté et une annonce active, quand il envoie un message valide, alors « Your response has been successfuly sent! » s'affiche avec « Back to the Ad » et une réponse est enregistrée avec l'annonce, son identifiant et le message — *observé*
- `RA-02_response_submit-02` — Étant donné une réponse valide, quand elle est enregistrée, alors un e-mail de sujet « Response to your ad » part vers l'adresse e-mail de l'annonce, expédié par l'adresse `noreply` du site — *observé*
- `RA-02_response_submit-03` — Étant donné un membre connecté, quand il clique « Send » sans message, alors « Please enter your message. » s'affiche et rien n'est enregistré — *observé*
- `RA-02_response_submit-04` — Étant donné un membre connecté, quand il envoie un message de 501 caractères, alors « The message must be no more than 500 character long. » s'affiche, le message reste dans la zone et rien n'est enregistré — *observé*
- `RA-02_response_submit-05` — Étant donné un membre connecté, quand il envoie un message fait d'espaces, alors la réponse est acceptée, enregistrée et envoyée (D6) — *à confirmer*
- `RA-02_response_submit-06` — Étant donné un message contenant « <100 », quand il est envoyé, alors tout ce qui suit le « < » est supprimé avant l'enregistrement et l'envoi (D7) — *à confirmer*
- `RA-02_response_submit-07` — Étant donné une réponse reçue par e-mail, quand l'annonceur la lit, alors il n'y trouve ni le nom ni l'adresse de l'auteur et ne peut lui répondre que si le message les contient (D3) — *à confirmer*
- `RA-02_response_submit-08` — Étant donné un membre qui renvoie deux fois le même message, quand il clique à nouveau « Send », alors une seconde réponse et un second e-mail sont créés (D5) — *à confirmer*
- `RA-02_response_submit-09` — Étant donné un membre auteur de l'annonce, quand il y répond, alors la réponse est acceptée et l'e-mail lui est adressé — *observé*
- `RA-02_response_submit-10` — Étant donné une annonce dont la date d'expiration est passée mais encore active, quand un membre y répond, alors la réponse est acceptée — *observé*

**SC-02_response_submit-02** — Envoyer sans être connecté
- **Acteur** : `ACT-visitor`
- **Déclencheur** : POST du formulaire (session expirée, ou requête forgée)
- **Préconditions** : aucune session
- **Étapes** : la requête porte `send` et un message.
- **Résultat attendu** : le panneau de connexion s'affiche ; aucune erreur de validation.
- **Postconditions** : aucune ligne `response`, aucun e-mail.
- **Variantes et erreurs** : aucune.
- **Source** : `ad-respond.php:20`, `templates/ad-respond.php:7-11`

- `RA-02_response_submit-11` — Étant donné un visiteur non connecté, quand il poste un message vers la page de réponse, alors rien n'est enregistré ni envoyé et le panneau « Please log in to use this function or click here to register. » s'affiche — *observé*

### `03_admin_response_list` — Liste d'administration des réponses

**SC-03_admin_response_list-01** — Consulter les réponses
- **Acteur** : `ACT-admin`
- **Déclencheur** : entrée « List » du groupe « Response » du menu d'administration
- **Préconditions** : connecté comme utilisateur n° 1
- **Étapes** : l'administrateur ouvre la liste ; il parcourt les pages.
- **Résultat attendu** : tableau « Id », « Ad id », « User id », « Operations », 10 lignes par page, les plus récentes d'abord ; « Ad id » et « User id » mènent aux fiches d'annonce et de compte en administration.
- **Postconditions** : aucune écriture.
- **Variantes et erreurs** : table vide → « No records. » ; visiteur sans session → redirection vers la connexion de l'administration ; membre connecté autre que le n° 1 → redirection vers une page d'administration vide (ni formulaire, ni menu).
- **Source** : `admin/response-list.php:15-82`, `admin/index.php:55-96`, `admin/page-left.php:7`, `admin/page-header.php:31`

- `RA-03_admin_response_list-01` — Étant donné des réponses enregistrées, quand l'administrateur ouvre la liste, alors elle affiche les colonnes « Id », « Ad id », « User id » et « Operations », la plus récente en tête, sans le texte des messages — *observé*
- `RA-03_admin_response_list-02` — Étant donné plus de 10 réponses, quand l'administrateur ouvre la liste, alors 10 lignes s'affichent avec des liens de pagination en tête et en pied — *observé*
- `RA-03_admin_response_list-03` — Étant donné aucune réponse, quand l'administrateur ouvre la liste, alors « No records. » s'affiche — *observé*
- `RA-03_admin_response_list-04` — Étant donné un visiteur non connecté, quand il ouvre la liste, alors il est redirigé vers la connexion de l'administration — *observé*
- `RA-03_admin_response_list-05` — Étant donné un membre connecté autre que l'utilisateur n° 1, quand il ouvre la liste, alors il est redirigé vers `admin/index.php`, où, sa session étant ouverte, il obtient une page d'administration vide (ni formulaire « Login », ni menu, contenu réduit à un espace) ; le menu est vidé par `admin/page-left.php:7` et ni « Welcome » ni « Logout » ne s'affichent (`admin/page-header.php:31`) : aucun moyen visible d'en sortir, la déconnexion n'étant possible qu'en tapant `index.php?logout` — *observé*
- `RA-03_admin_response_list-06` — Étant donné une réponse dont l'annonce ou l'auteur a été supprimé, quand l'administrateur ouvre la liste, alors elle s'affiche toujours, avec des liens vers des fiches absentes (D8) — *à confirmer*

### `04_admin_response_delete` — Suppression d'une réponse

**SC-04_admin_response_delete-01** — Supprimer une réponse
- **Acteur** : `ACT-admin`
- **Déclencheur** : clic sur « Delete » dans la liste, confirmé
- **Préconditions** : connecté comme utilisateur n° 1 ; réponse existante
- **Étapes** : l'administrateur clique « Delete », confirme « Are you sure to delete? ».
- **Résultat attendu** : la liste se réaffiche, à la première page, sans la réponse.
- **Postconditions** : la ligne `response` est supprimée ; personne n'est prévenu.
- **Variantes et erreurs** : identifiant inconnu → rien ne change ; identifiant nul ou non numérique → une réponse quelconque est supprimée (D1).
- **Source** : `admin/response-list.php:20-23`, `admin/response-list.php:70`, `admin/include/db-table.php:226-246`

- `RA-04_admin_response_delete-01` — Étant donné une réponse existante, quand l'administrateur la supprime depuis la liste, alors elle disparaît de la base et de la liste, sans message — *observé*
- `RA-04_admin_response_delete-02` — Étant donné un identifiant inconnu, quand l'administrateur appelle la suppression, alors aucune réponse n'est supprimée et la liste s'affiche — *observé*
- `RA-04_admin_response_delete-03` — Étant donné l'adresse de suppression appelée avec `d=0` ou une valeur non numérique, quand l'administrateur l'ouvre, alors une réponse quelconque est supprimée (D1) — *à confirmer*
- `RA-04_admin_response_delete-04` — Étant donné un membre connecté autre que l'utilisateur n° 1, quand il appelle la suppression, alors il est redirigé et rien n'est supprimé — *observé*
- `RA-04_admin_response_delete-05` — Étant donné un administrateur connecté, quand une page tierce lui fait ouvrir l'adresse de suppression, alors la réponse est supprimée sans confirmation (D2) — *à confirmer*

### `05_admin_response_edit` — Modification d'une réponse

**SC-05_admin_response_edit-01** — Corriger le message d'une réponse
- **Acteur** : `ACT-admin`
- **Déclencheur** : clic sur « Edit » dans la liste, ou saisie d'un identifiant
- **Préconditions** : connecté comme utilisateur n° 1 ; réponse existante
- **Étapes** : l'administrateur ouvre la réponse, modifie le message, clique « Modify ».
- **Résultat attendu** : « Response modified succesfuly. », message enregistré réaffiché.
- **Postconditions** : seul `response.message` change ; aucun e-mail.
- **Variantes et erreurs** : message vide ou fait d'espaces → « The message field is required! » ; plus de 500 caractères → « The message must be no more than 500 character long. » ; identifiant inconnu → « Response not exist. » ; Reset → valeurs enregistrées.
- **Source** : `admin/response-edit.php:17-129`, `admin/index.php:55-96`, `admin/page-left.php:7`, `admin/page-header.php:31`

- `RA-05_admin_response_edit-01` — Étant donné une réponse existante, quand l'administrateur en modifie le message et clique « Modify », alors « Response modified succesfuly. » s'affiche et le nouveau message est enregistré — *observé*
- `RA-05_admin_response_edit-02` — Étant donné une réponse ouverte en édition, quand l'administrateur regarde le formulaire, alors l'annonce et l'auteur sont affichés en liens, non modifiables — *observé*
- `RA-05_admin_response_edit-03` — Étant donné une réponse ouverte en édition, quand l'administrateur vide le message ou n'y laisse que des espaces et clique « Modify », alors « The message field is required! » s'affiche et rien n'est enregistré — *observé*
- `RA-05_admin_response_edit-04` — Étant donné une réponse ouverte en édition, quand l'administrateur saisit 501 caractères, alors « The message must be no more than 500 character long. » s'affiche — *observé*
- `RA-05_admin_response_edit-05` — Étant donné un identifiant positif inconnu, quand l'administrateur ouvre l'édition, alors « Response not exist. » s'affiche avec un champ « Id » et un bouton « Edit » — *observé*
- `RA-05_admin_response_edit-06` — Étant donné l'édition ouverte sans identifiant, quand la page s'affiche, alors seul un champ « Id » et un bouton « Edit » sont proposés, sans erreur — *observé*
- `RA-05_admin_response_edit-07` — Étant donné une saisie en cours, quand l'administrateur clique « Reset » et confirme, alors le message enregistré est réaffiché — *observé*
- `RA-05_admin_response_edit-08` — Étant donné un membre connecté autre que l'utilisateur n° 1, quand il ouvre l'édition d'une réponse, alors il est redirigé vers `admin/index.php`, où, sa session étant ouverte, il obtient une page d'administration vide (ni formulaire « Login », ni menu, contenu réduit à un espace) ; le menu est vidé par `admin/page-left.php:7` et ni « Welcome » ni « Logout » ne s'affichent (`admin/page-header.php:31`) : aucun moyen visible d'en sortir, la déconnexion n'étant possible qu'en tapant `index.php?logout` — *observé*

### `06_admin_response_create` — Création en administration

**SC-06_admin_response_create-01** — Ouvrir la création en administration
- **Acteur** : `ACT-admin`
- **Déclencheur** : entrée « Create » du groupe « Response »
- **Préconditions** : connecté comme utilisateur n° 1
- **Étapes** : l'administrateur choisit « Create ».
- **Résultat attendu** : « Create response on the frontend. », sans formulaire.
- **Postconditions** : aucune écriture.
- **Variantes et erreurs** : non-administrateur → redirection.
- **Source** : `admin/response-create.php:14-29`, `admin/index.php:55-96`, `admin/page-left.php:7`, `admin/page-header.php:31`

- `RA-06_admin_response_create-01` — Étant donné l'administrateur connecté, quand il ouvre « Create » des réponses, alors seule la phrase « Create response on the frontend. » s'affiche (D11) — *à confirmer*
- `RA-06_admin_response_create-02` — Étant donné un visiteur ou un membre, quand il ouvre la création, alors il est redirigé vers `admin/index.php` : le visiteur y trouve le formulaire de connexion de l'administration, le membre connecté une page d'administration vide (ni formulaire « Login », ni menu) ; le menu est vidé par `admin/page-left.php:7` et ni « Welcome » ni « Logout » ne s'affichent (`admin/page-header.php:31`) : aucun moyen visible d'en sortir, la déconnexion n'étant possible qu'en tapant `index.php?logout` — *observé*

### Synthèse

| Feature | Scénarios | Règles | Dont à confirmer |
|---|---|---|---|
| `01_response_form` | 2 | 6 | 1 |
| `02_response_submit` | 2 | 11 | 4 |
| `03_admin_response_list` | 1 | 6 | 1 |
| `04_admin_response_delete` | 1 | 5 | 2 |
| `05_admin_response_edit` | 1 | 8 | 0 |
| `06_admin_response_create` | 1 | 2 | 1 |
| **Total** | 8 | 38 | 9 |

## Effets de bord et entrées-sorties

### Lectures en base

| Table | Opération | Déclencheur | Source |
|---|---|---|---|
| `ad` | `SELECT id FROM ad WHERE 1=1 AND active='1' AND id='<id>' LIMIT 1` | Chaque ouverture ou envoi de la page de réponse | `ad-respond.php:14`, `admin/include/db-table.php:198-217` |
| `ad`, `category`, `region` | `SELECT id, <colonnes>, (sous-requêtes de libellés) FROM ad h WHERE 1=1 AND id='<id>' … LIMIT 1` | Annonce active trouvée | `ad-respond.php:18`, `admin/include/db-ad.php:44-60`, `admin/include/db-ad.php:73-108` |
| `user` | `SELECT … FROM user WHERE 1=1 AND email='<email de l'annonce>' LIMIT 1` | Annonce active trouvée (calcul de `user_id`, non utilisé ici) | `admin/include/db-ad.php:54-56` |
| `static-content` | `SELECT … WHERE slug='ad-response-email' LIMIT 1` | Réponse valide | `ad-respond.php:46`, `admin/include/db-static-content.php:43-46` |
| `response` | `SELECT COUNT(id) FROM response WHERE 1=1` | Affichage de la liste d'administration | `admin/response-list.php:25`, `admin/include/db-table.php:145-162` |
| `response` | `SELECT id, ad_id, user_id, message FROM response WHERE 1=1 ORDER BY id DESC LIMIT <offset>, 10` | Affichage d'une page de la liste | `admin/response-list.php:32` |
| `response` | `SELECT id, ad_id, user_id, message FROM response WHERE 1=1 AND id='<id>' ORDER BY id DESC LIMIT 1` | Ouverture et relecture de l'édition | `admin/response-edit.php:24`, `admin/response-edit.php:67`, `admin/include/db-table.php:92-101` |
| base entière | `SHOW TABLES` (groupe « Response » du menu) | Chaque page d'administration | `admin/include/db-user.php:70-78` |

### Écritures en base

| Table | Opération | Conditions | Source |
|---|---|---|---|
| `response` | `INSERT INTO response (id,ad_id,user_id,message) VALUES ('','<ad>','<user>','<message>')` puis `SELECT last_insert_id()` | Envoi public valide d'un utilisateur connecté sur une annonce active ; à chaque envoi (D5) | `ad-respond.php:44`, `admin/include/db-table.php:54-83` |
| `response` | `UPDATE response SET message='<message>' WHERE id=<id>` | Modification valide en administration | `admin/response-edit.php:63-65`, `admin/include/db-table.php:170-189` |
| `response` | `DELETE FROM response WHERE 1=1 AND id='<d>' LIMIT 1`, ou `DELETE FROM response WHERE 1=1 LIMIT 1` si `d` ≤ 0 (D1) | Paramètre `d` présent, administrateur | `admin/response-list.php:20-23`, `admin/include/db-table.php:226-246` |

### Événements émis

| Événement | Charge utile | Déclencheur | Source |
|---|---|---|---|
| E-mail « Response to your ad » | Destinataire : `ad.email` ; expéditeur : `$noreply` ; corps : modèle `ad-response-email` interpolé (message, `$site_url/ad.php?id=<ad>`, `$site_title`, `$site_url`) | Réponse valide enregistrée | `ad-respond.php:46-49`, `db-install.sql:192` |

### Appels externes

| Cible | Appel | Données transmises | Conditions | Source |
|---|---|---|---|---|
| Serveur SMTP (Mailpit en Docker) | `mail()` PHP, envoi synchrone, retour ignoré | L'e-mail ci-dessus (adresse de l'annonceur, message du membre) | Réponse valide | `ad-respond.php:49`, `docker-compose.yml:49` |

### Effets induits sur d'autres modules

| Module | Effet | Source |
|---|---|---|
| `11_ads` | La page d'annonce porte le lien « Respond », affiché à tous ; la réponse dépend de l'état `active` et de l'adresse e-mail de l'annonce. Supprimer une annonce ne supprime pas ses réponses (D8). | `templates/ad.php:88`, `ad-respond.php:14-18`, `ad-removal.php:20`, `admin/ad-list.php:23` |
| `10_users` | La réponse porte l'identifiant du membre connecté ; bannir ou supprimer un compte laisse ses réponses (D8). La liste d'administration renvoie vers `user-edit.php`. | `ad-respond.php:39`, `user-ban.php:27-29`, `admin/user-list.php:23`, `admin/response-list.php:66` |
| `01_static_content` | Le contenu `ad-response-email` est le corps de l'e-mail ; il est exécuté par `eval()` (D10) ; le supprimer vide l'e-mail. | `ad-respond.php:46-47`, `db-install.sql:192` |
| `07_layout` (transverse) | La table `response` fait apparaître le groupe « Response » (List, Edit, Create) dans le menu d'administration. | `admin/include/db-user.php:75-78` |

## Historique des révisions

| Révision | Date | Ajouts | Corrections |
|---|---|---|---|
| 1 | 2026-11-24 | Première analyse : 6 features (`01_response_form` à `06_admin_response_create`), 6 flux, 16 règles, 11 défauts (D1-D11), 7 endpoints, 4 routes, 18 états d'écran, 8 scénarios, 38 règles d'acceptation. | Relecture (correction) : `RA-03_admin_response_list-05`, `RA-05_admin_response_edit-08` — ancienne valeur « il est redirigé vers la connexion de l'administration », or `admin/index.php:55` ne montre le formulaire qu'à qui n'a pas de session et un membre connecté tombe dans la branche `admin/index.php:88-96` (page vide) ; `RA-06_admin_response_create-02` — ancienne valeur « il est redirigé vers la connexion de l'administration », juste pour le visiteur seulement ; SC-03 « Variantes et erreurs » — ancienne valeur « non-administrateur → redirection vers la connexion de l'administration » ; ancrage `admin/index.php:55-96` ajouté aux sources de SC-03, SC-05, SC-06. Tests T42 à T44 ajoutés. ; correction ciblée de la session après la re-relecture : ancrages `admin/page-left.php:7` (menu vidé) et `admin/page-header.php:31` (ni Welcome ni Logout) ajoutés aux sources de SC-03, SC-05, SC-06 et aux trois règles ; RA-03_admin_response_list-05, RA-05_admin_response_edit-08 et RA-06_admin_response_create-02 passent *à confirmer* (page d'administration vide sans moyen visible d'en sortir : à garder, ou refus explicite / retour au site ?). Relecture indépendante : 115 relus, 4 corrigés, 3 à confirmer ; tests : 67 prouvés, 0 contredits, 0 non testés ; inventaire : 0 oubli ajouté, 0 écartés ; Relecture métier du 2026-11-24 : RA-02_response_submit-09, RA-02_response_submit-10, RA-03_admin_response_list-05, RA-05_admin_response_edit-08, RA-06_admin_response_create-02 : voulus (passent *observé*) ; répondre à sa propre annonce, réponse sur une annonce expirée encore active et page d'administration vide pour un membre : voulus ; les 9 règles restées *à confirmer* sont confirmées comme défauts |
