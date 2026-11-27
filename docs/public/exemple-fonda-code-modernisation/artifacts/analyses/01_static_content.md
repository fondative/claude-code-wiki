# Analyse du module 01_static_content — Contenus statiques et modèles d'e-mails

## Table des matières

- [Périmètre et fichiers](#périmètre-et-fichiers)
- [Fonctionnalités](#fonctionnalités)
- [Flux d'exécution interne](#flux-dexécution-interne)
  - [Lecture d'un contenu par slug](#lecture-dun-contenu-par-slug)
  - [Affichage public d'une page de contenu](#affichage-public-dune-page-de-contenu)
  - [Liens de pied de page](#liens-de-pied-de-page)
  - [Liste et suppression en administration](#liste-et-suppression-en-administration)
  - [Création d'un contenu et génération du slug](#création-dun-contenu-et-génération-du-slug)
  - [Modification d'un contenu](#modification-dun-contenu)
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
  - [`01_content_lookup` — Lecture d'un contenu par slug](#01_content_lookup--lecture-dun-contenu-par-slug)
  - [`02_public_page` — Page publique de contenu](#02_public_page--page-publique-de-contenu)
  - [`03_footer_links` — Liens de pied de page](#03_footer_links--liens-de-pied-de-page)
  - [`04_admin_list` — Liste d'administration des contenus](#04_admin_list--liste-dadministration-des-contenus)
  - [`05_admin_delete` — Suppression d'un contenu](#05_admin_delete--suppression-dun-contenu)
  - [`06_admin_create` — Création d'un contenu](#06_admin_create--création-dun-contenu)
  - [`07_admin_edit` — Modification d'un contenu](#07_admin_edit--modification-dun-contenu)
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
| `admin/include/db-static-content.php` | Classe `StaticContent` : table `` `static-content` ``, colonnes `title,slug,content`, ordre par `id`, et `get_content($slug)` qui renvoie le texte d'un contenu. |
| `static-content.php` | Contrôleur public : lit le slug en GET, vérifie qu'il existe et prépare le contenu (`nl2br`). |
| `templates/static-content.php` | Vue publique : insère le contenu brut dans `<div id="static">` entre l'en-tête, la colonne de droite et le pied de page. |
| `templates/layout/page-footer.php` | Pied de page public : un lien par contenu d'identifiant supérieur à 6 (liste préparée par `admin/include/common.php:42`). |
| `admin/static-content-list.php` | Liste d'administration paginée (10 par page) et suppression par `?d=<id>`. |
| `admin/static-content-create.php` | Formulaire de création, validation, bouton « Generate » qui calcule le slug depuis le titre. |
| `admin/static-content-edit.php` | Formulaire de modification (chargement par `id`, validation, mise à jour, réinitialisation). |
| `admin/include/common.php` | Amorçage partagé : inclusion de la classe (`:28`), liste du pied de page (`:42`), fil d'Ariane (`:53-67`), fonction `slug()` (`:139-151`), `build_query_string()` (`:203-218`). |
| `admin/include/db-table.php` | CRUD générique hérité par `StaticContent` : `create`, `get_one`, `get_all`, `count`, `update`, `delete`. |
| `db-install.sql` | Schéma de la table (`:175-180`) et six modèles d'e-mails livrés (`:187-193`). |
| `db-sample.sql` | Données d'exemple : deux pages de contenu, « Terms of Use » et « Privacy Policy » (`:87-89`). |

## Fonctionnalités

Ordonnées du plus indépendant au plus dépendant : la lecture par slug sert toutes les autres ; la liste mène à la suppression et à la modification.

| ID | Nom | Description |
|---|---|---|
| `01_content_lookup` | Lecture d'un contenu par slug | Renvoie le texte d'un contenu à partir de son slug, pour la page publique et pour les modèles d'e-mails des autres modules. |
| `02_public_page` | Page publique de contenu | Affiche à tout visiteur le contenu d'un slug passé dans l'URL (`static-content.php?slug=…`). |
| `03_footer_links` | Liens de pied de page | Affiche en pied de chaque page publique un lien vers chaque contenu qui n'est pas un modèle d'e-mail. |
| `04_admin_list` | Liste d'administration des contenus | Présente à l'administrateur la liste paginée des contenus avec leurs actions. |
| `05_admin_delete` | Suppression d'un contenu | Supprime un contenu depuis la liste, sauf les six modèles d'e-mails. |
| `06_admin_create` | Création d'un contenu | Crée un contenu (titre, slug, texte) après validation, avec génération optionnelle du slug depuis le titre. |
| `07_admin_edit` | Modification d'un contenu | Modifie le titre, le slug et le texte d'un contenu existant, modèles d'e-mails compris. |

## Flux d'exécution interne

### Lecture d'un contenu par slug

1. L'appelant passe un slug à `StaticContent::get_content($slug)` (`admin/include/db-static-content.php:43`).
2. `get_all(array('slug' => $slug), '', '1')` construit `` SELECT id,title,slug,content FROM `static-content` WHERE 1=1 AND slug='<slug échappé>' ORDER BY id LIMIT 1 `` (`admin/include/db-static-content.php:44`, `admin/include/db-table.php:112-130`, ordre `admin/include/db-static-content.php:34`).
3. Retour : la colonne `content` de la première ligne, ou la chaîne vide si aucune ligne (`admin/include/db-static-content.php:45`).

#### Appelants hors module

Les modèles d'e-mails sont lus par slug puis interpolés par `eval()` dans les pages des autres modules (module transverse `06_mailing`) : `ad-activation-email` et `user-registration-email` (`ad-placement.php:211-212`, `:220-221`), `ad-sending-email` (`ad-sending.php:55-56`), `ad-response-email` (`ad-respond.php:46-47`), `abuse-report` (`ad-report.php:46-47`), `user-registration-email` (`user-registration.php:110-111`, `admin/user-create.php:128-129`, `admin/user-edit.php:108-109`), `user-lost-pasword-email` (`user-lost-password.php:49-50`, `admin/user-lost-password.php:49-50`).

### Affichage public d'une page de contenu

1. `static-content.php` inclut l'amorçage commun (`static-content.php:10`), qui charge aussi la liste du pied de page (`admin/include/common.php:42`).
2. Le slug est lu dans `$_GET['slug']` et passé par `strip_tags` (`static-content.php:12`) ; `$StaticContent` vaut `''` par défaut (`:14`).
3. Branche : si `StaticContent::count(array('slug' => $slug)) > 0` (`static-content.php:16`, requête `admin/include/db-table.php:145-161`), alors `$StaticContent = nl2br(StaticContent::get_content($slug))` (`static-content.php:18`) ; sinon la variable reste vide.
4. La vue `templates/static-content.php` inclut `page-top.php`, écrit `$StaticContent` sans échappement dans `<div id="static">` (`templates/static-content.php:7`), puis `page-right.php` et `page-footer.php` (`:13-15`). Réponse HTTP 200 dans tous les cas.

### Liens de pied de page

1. À chaque page, `admin/include/common.php:42` exécute `StaticContent::get_all(array(), 'id>6')` : tous les contenus d'identifiant supérieur à 6, ordonnés par `id`, sans limite.
2. `templates/layout/page-footer.php:13-18` parcourt `$statics` et écrit, séparés par ` &nbsp; | &nbsp; `, des liens `<a href='static-content.php?slug=<slug>'><titre></a>`, sans échappement.
3. Le pied de page est inclus par 22 des 23 vues publiques (`templates/ad-print.php` ne l'inclut pas). L'administration a son propre pied de page, sans ces liens (`admin/page-footer.php:6-10`).

### Liste et suppression en administration

1. Amorçage (`admin/static-content-list.php:12`), bibliothèque `Pager` (`:13`).
2. Garde : si l'utilisateur n'est pas connecté ou que son identifiant n'est pas 1, redirection `Location: index.php` (page de connexion de l'administration) et arrêt (`admin/static-content-list.php:15-18`).
3. Branche suppression : si `$_GET['d']` est présent, il est converti en entier ; s'il est supérieur à 6, `StaticContent::delete($d)` exécute `` DELETE FROM `static-content` WHERE 1=1 AND id='<d>' LIMIT 1 `` (`admin/static-content-list.php:20-23`, `admin/include/db-table.php:226-245`). Aucun message, aucun contrôle d'existence.
4. Comptage total (`admin/static-content-list.php:25`), pagination glissante de 10 lignes, variable `pageID`, en excluant `o, r, d, t, e` des liens (`:26-30`), puis lecture de la page `LIMIT <from-1>, 10` (`:32`).
5. Rendu : liens de pagination en haut si plus de 10 contenus (`:44`), tableau `Id | Title | Slug | Operations` (`:51-54`), « No records. » si le total est nul (`:59`), lien « Edit » vers `static-content-edit.php?<requête courante>&id=<id>` (`:69`, `admin/include/common.php:203-218`), lien « Delete » seulement pour `id > 6`, avec `confirm('Are you sure to delete?')` en JavaScript et un horodatage `t` anti-cache (`:70`), liens de pagination en bas (`:82`).

#### Navigation d'administration

Le menu de gauche est construit à partir des tables (`SHOW TABLES`) : la table `static-content` donne l'entrée « Static Content » avec les liens « List », « Edit » et « Create » vers `static-content-list.php`, `static-content-edit.php` (sans identifiant) et `static-content-create.php` (`admin/include/db-user.php:70-78`, `admin/page-left.php:9-17`). Le fil d'Ariane associe le préfixe `static` du script au groupe « Static Content » (`admin/include/common.php:61-62`), mais compose le lien de la sous-page en `static content-` suivi de la fin du nom du script courant : `static content-content-list.php` sur la liste, `static content-content-create.php` sur la création, `static content-content-edit.php` sur la modification, trois adresses inexistantes (`admin/include/common.php:57`, `:63`, affiché `admin/page-header.php:47`).

### Création d'un contenu et génération du slug

1. Amorçage, nom de groupe « Static Content », sous-page « Create » (`admin/static-content-create.php:12-15`), garde administrateur (`:17-20`).
2. Branche « Create » (`isset($_POST['static_create'])`, `:22`) : `title` et `slug` sont nettoyés par `trim`, `content` est pris tel quel (`:24-26`) ; quatre contrôles cumulés — format du titre, titre requis, format du slug, slug requis (`:31-48`) ; si tout passe, `StaticContent::create(...)` insère la ligne et renvoie le nouvel identifiant (`:50-53`, `admin/include/db-table.php:54-82`).
3. Branche « Generate » (`isset($_POST['static_slug_generate'])`, `:56`) : `$success` est forcé à `false` (`:60`) ; si le titre est vide ou hors de `/^[\w- ]*$/u`, l'erreur « Invalid title! » est ajoutée, sinon `$p_slug = slug($p_title)` (`:63-68`, `admin/include/common.php:139-151`). Le texte saisi n'est pas relu dans cette branche.
4. Rendu (`:82-117`) : titre `Create Static Content` (`:84`) ; en échec, liste `<ul class='errors'>` des erreurs (`:90-93`) ; en succès, « Static Content created succesfuly. » avec un lien vers l'édition du nouvel identifiant (`:94`). Les champs ne sont réaffichés qu'en échec (`:99`, `:104`, `:110`).

### Modification d'un contenu

1. Amorçage, groupe « Static Content », sous-page « Edit » (`admin/static-content-edit.php:12-15`) ; identifiant lu dans `$_REQUEST['id']` et converti en entier, 0 par défaut (`:17`) ; garde administrateur (`:19-22`).
2. `StaticContent::get_one($g_id)` (`:24`) : si `$g_id` n'est pas strictement positif, aucun filtre sur `id` n'est posé et la première ligne de la table est renvoyée (`admin/include/db-table.php:92-100`). `$exists` = une ligne a été trouvée (`:26`).
3. Branche : identifiant positif sans ligne → erreur « Static Content not exist. » (`:28-31`). Ligne trouvée → titre, slug, contenu préchargés et « ( id: N ) » ajouté à la sous-page (`:33-40`).
4. Branche « Reset » : `unset($_POST)` annule la soumission, les valeurs en base restent affichées (`:42`).
5. Branche « Modify » (`$exists && isset($_POST['static_edit'])`, `:44`) : mêmes quatre contrôles qu'à la création (`:53-70`) ; en succès, `StaticContent::update($g_id, ...)` exécute `` UPDATE `static-content` SET title=…,slug=…,content=… WHERE id=<g_id> `` puis relit la ligne (`:72-79`, `admin/include/db-table.php:170-188`).
6. Rendu (`:92-142`) : titre `Edit Static Content` suivi de « ( id: N ) » si une ligne a été trouvée (`:94`) ; erreurs ou « Static Content modified succesfuly. » (`:98-105`) ; sans ligne, un champ « Id » et un bouton « Edit » pour charger un contenu (`:108-116`) ; sinon identifiant caché, titre, slug, contenu, boutons « Modify » et « Reset » avec confirmation JavaScript (`:119-138`).

## Règles du métier

### Règles métier implémentées

| # | Règle | Source |
|---|---|---|
| R1 | Un contenu statique se compose d'un titre, d'un slug et d'un texte ; il est retrouvé par son slug, et seul le premier par ordre d'identifiant est servi. | `admin/include/db-static-content.php:20-34`, `admin/include/db-static-content.php:43-45` |
| R2 | Un slug inconnu donne un texte vide, sans erreur, à la page publique comme aux modèles d'e-mails. | `admin/include/db-static-content.php:45`, `static-content.php:14-19` |
| R3 | La page publique n'affiche le texte que si le slug existe ; les retours à la ligne deviennent des `<br />` et le HTML du texte est interprété tel quel. | `static-content.php:16-18`, `templates/static-content.php:7` |
| R4 | Le slug reçu en URL est débarrassé de ses balises (`strip_tags`) puis échappé dans la requête. | `static-content.php:12`, `admin/include/db-table.php:150` |
| R5 | Le titre d'un contenu n'est affiché ni sur sa page, ni dans le titre de la fenêtre (qui reste celui du site) : il ne sert qu'au lien de pied de page et à l'administration. | `templates/static-content.php:1-15`, `templates/layout/page-top.php:15`, `templates/layout/page-footer.php:16` |
| R6 | Le pied de chaque page publique liste tous les contenus d'identifiant supérieur à 6, par ordre d'identifiant, chacun par un lien `static-content.php?slug=<slug>` libellé par son titre, séparés par « \| ». | `admin/include/common.php:42`, `templates/layout/page-footer.php:13-18` |
| R7 | Les contenus d'identifiant 1 à 6 sont réservés aux modèles d'e-mails (`ad-activation-email`, `ad-sending-email`, `user-registration-email`, `user-lost-pasword-email`, `ad-response-email`, `abuse-report`) : ils ne sont ni supprimables, ni listés en pied de page. La réserve tient à l'identifiant, pas au slug. | `db-install.sql:188-193`, `admin/static-content-list.php:22`, `admin/static-content-list.php:70`, `admin/include/common.php:42` |
| R8 | La suppression se fait par l'administrateur, depuis la liste, par le paramètre `d` ; un identifiant inférieur ou égal à 6 est ignoré en silence, et aucune confirmation ni message n'est rendu par le serveur. | `admin/static-content-list.php:20-23` |
| R9 | La liste d'administration présente 10 contenus par page, par ordre d'identifiant, avec les colonnes Id, Title, Slug, Operations, et « No records. » quand la table est vide. | `admin/static-content-list.php:25-32`, `admin/static-content-list.php:51-59` |
| R10 | Une création valide insère le contenu, affiche « Static Content created succesfuly. » avec un lien vers son édition et vide le formulaire ; une création invalide réaffiche les valeurs saisies avec la liste des erreurs. | `admin/static-content-create.php:50-53`, `admin/static-content-create.php:89-95`, `admin/static-content-create.php:99-110` |
| R11 | Le bouton « Generate » remplace le slug par une version du titre translittérée en ASCII, en minuscules, apostrophes, espaces et séparateurs ramenés à un tiret, autres caractères supprimés. | `admin/static-content-create.php:56-70`, `admin/include/common.php:139-151` |
| R12 | La modification charge le contenu par son identifiant, applique les mêmes contrôles qu'à la création, enregistre les trois champs ensemble et affiche « Static Content modified succesfuly. ». | `admin/static-content-edit.php:24-40`, `admin/static-content-edit.php:44-79`, `admin/static-content-edit.php:104` |
| R13 | Le bouton « Reset » de la modification, après confirmation dans le navigateur, abandonne la saisie et réaffiche les valeurs enregistrées. | `admin/static-content-edit.php:42`, `admin/static-content-edit.php:138` |
| R14 | Le texte d'un contenu est libre : ni requis, ni validé, ni nettoyé à l'enregistrement (seulement échappé pour SQL). | `admin/static-content-create.php:25`, `admin/static-content-edit.php:47`, `admin/include/db-table.php:70`, `admin/include/db-table.php:177` |
| R15 | Seul l'administrateur (compte d'identifiant 1) accède aux trois écrans d'administration ; tout autre visiteur est renvoyé vers la connexion de l'administration. La page publique et le pied de page n'ont aucun contrôle. | `admin/static-content-list.php:15-18`, `admin/static-content-create.php:17-20`, `admin/static-content-edit.php:19-22`, `static-content.php:10-21` |
| R16 | Le texte d'un modèle d'e-mail est interpolé comme une chaîne PHP entre guillemets doubles par les modules appelants : les `$variables` y sont remplacées, et toute expression PHP qu'il contient est exécutée. | `ad-placement.php:211-212`, `ad-respond.php:46-47`, `user-lost-password.php:49-50`, `db-install.sql:191` |

### Cas limites

- **Paramètre `slug` absent** : `$_GET['slug']` non défini donne une chaîne vide (avis PHP masqué par la configuration), aucun contenu n'est trouvé et la page s'affiche vide (`static-content.php:12-19`).
- **Slug d'un modèle d'e-mail en URL** : `static-content.php?slug=abuse-report` affiche le modèle brut, avec ses noms de variables (`$adid`, `$report`) et, pour le rappel de mot de passe, le code PHP `".ucfirst($username)."` (`static-content.php:16-18`, `db-install.sql:191`, `db-install.sql:193`) (D6).
- **Deux contenus au même slug** : la création comme la modification l'acceptent ; la page publique et les e-mails servent le plus petit identifiant, le pied de page affiche deux liens vers la même adresse (`admin/static-content-create.php:40-53`, `admin/include/db-static-content.php:44`, `templates/layout/page-footer.php:15-16`) (D5).
- **Édition sans identifiant** : `static-content-edit.php` ouvert sans `id` (lien « Edit » du menu) affiche le contenu n° 1 sous « ( id: 0 ) » ; « Modify » y répond par un succès sans rien enregistrer, la mise à jour visant `id=0` (`admin/static-content-edit.php:17`, `:24-26`, `:76`, `admin/include/db-table.php:94-98`, `admin/include/db-user.php:78`) (D1).
- **Identifiant d'édition négatif ou non numérique** : converti en entier, il vaut 0 ou moins et charge aussi le contenu n° 1 (`admin/static-content-edit.php:17`, `admin/include/db-table.php:94-96`).
- **Suppression d'un identifiant inexistant** : la requête `DELETE` ne touche aucune ligne, la liste s'affiche sans message (`admin/static-content-list.php:20-23`).
- **Table vide** : « No records. » s'affiche, mais l'état est inatteignable par l'interface puisque les contenus 1 à 6 ne se suppriment pas (`admin/static-content-list.php:22`, `:59`).
- **Plus de 10 contenus** : les liens de pagination apparaissent au-dessus et au-dessous du tableau (`admin/static-content-list.php:44`, `:82`).
- **Titre de 21 caractères ou plus** : refusé (« Invalid title! ») alors que la colonne en accepte 50 (`admin/static-content-create.php:31`, `db-install.sql:177`) (D9).
- **Slug de plus de 50 caractères** : limité côté navigateur par `maxlength='50'` seulement ; le serveur ne contrôle pas la longueur et la colonne `varchar(50)` tronque ou refuse selon le mode SQL (`admin/static-content-create.php:104`, `db-install.sql:178`).
- **Guillemet double dans un modèle d'e-mail** : il termine la chaîne interpolée par `eval()` chez l'appelant ; le modèle n° 4 s'en sert volontairement pour appeler `ucfirst()` (`db-install.sql:191`, `user-lost-password.php:50`) (D3).

### Comportements conditionnels

- **Selon l'identifiant** : `id ≤ 6` (modèle d'e-mail) → pas de lien « Delete », suppression ignorée, absent du pied de page ; `id > 6` → contenu de page, supprimable et listé en pied de page (`admin/static-content-list.php:22`, `:70`, `admin/include/common.php:42`).
- **Selon le bouton du formulaire de création** : « Create » valide et enregistre ; « Generate » ne fait que calculer le slug et réaffiche le formulaire (`admin/static-content-create.php:22`, `:56`).
- **Touche Entrée dans le formulaire de création** : « Generate » (`static_slug_generate`) est le premier bouton d'envoi du formulaire, avant « Create » (`static_create`) ; la touche Entrée dans le champ Title ou Slug envoie donc « Generate » : le contenu n'est pas créé, le slug est recalculé depuis le titre et le texte saisi est perdu (D8). Voulu ou défaut : *à confirmer* (`admin/static-content-create.php:105`, `:115`, `:56-70`).
- **Selon le bouton du formulaire de modification** : « Modify » valide et enregistre ; « Reset » abandonne la saisie ; « Edit » (formulaire sans contenu chargé) charge l'identifiant saisi (`admin/static-content-edit.php:42`, `:44`, `:114-115`).

### Règles de validation

| Champ | Contrainte | Message exact | Source |
|---|---|---|---|
| `title` (création, modification) | Requis après `trim` | The title field is required ! | `admin/static-content-create.php:35-38`, `admin/static-content-edit.php:57-60` |
| `title` (création, modification) | 0 à 20 caractères parmi lettres, chiffres, `_` et espace (`/^[\w ]{0,20}$/u`) | Invalid title! | `admin/static-content-create.php:31-34`, `admin/static-content-edit.php:53-56` |
| `slug` (création, modification) | Requis après `trim` | The slug field is required ! | `admin/static-content-create.php:45-48`, `admin/static-content-edit.php:67-70` |
| `slug` (création, modification) | Lettres ASCII, chiffres, `_` et `-` seulement (`/^[a-zA-Z0-9_-]*$/`) | Invalid slug! | `admin/static-content-create.php:40-43`, `admin/static-content-edit.php:62-65` |
| `slug` (création, modification) | 50 caractères au plus, côté navigateur seulement (`maxlength`) | aucun | `admin/static-content-create.php:104`, `admin/static-content-edit.php:127` |
| `title` (bouton Generate) | Requis et limité à lettres, chiffres, `_`, `-` et espace (`/^[\w- ]*$/u`), sans limite de longueur | Invalid title! | `admin/static-content-create.php:63-65` |
| `content` | Aucune | aucun | `admin/static-content-create.php:25`, `admin/static-content-edit.php:47` |
| `id` (modification) | Doit désigner un contenu existant quand il est positif | Static Content not exist. | `admin/static-content-edit.php:28-31` |
| `d` (suppression) | Entier strictement supérieur à 6, sinon ignoré | aucun | `admin/static-content-list.php:21-22` |

Les erreurs se cumulent : un formulaire soumis vide affiche ensemble les deux messages « requis » (`admin/static-content-create.php:91-93`).

#### Défauts constatés

| # | Défaut | Criticité | Catégorie | Impact | Source |
|---|---|---|---|---|---|
| D1 | L'écran de modification ouvert sans identifiant — c'est le lien « Edit » du menu — affiche le contenu n° 1 sous « ( id: 0 ) », et « Modify » y annonce « Static Content modified succesfuly. » alors que la mise à jour vise `id=0` et n'enregistre rien. | Élevée | Intégrité des données | Limité | `admin/static-content-edit.php:17`, `admin/static-content-edit.php:24-26`, `admin/static-content-edit.php:76`, `admin/static-content-edit.php:104`, `admin/include/db-table.php:94-98`, `admin/include/db-user.php:78` |
| D2 | La suppression s'exécute sur un simple lien GET `?d=<id>`, sans jeton ni confirmation côté serveur, et les formulaires de création et de modification n'ont pas de jeton anti-CSRF : une page tierce visitée par l'administrateur connecté peut supprimer ou réécrire un contenu (A8). | Élevée | Sécurité | Limité | `admin/static-content-list.php:20-23`, `admin/static-content-list.php:70`, `admin/static-content-create.php:82`, `admin/static-content-edit.php:92` |
| D3 | Le texte des modèles d'e-mails, éditable sans contrôle, est exécuté par `eval()` dans les modules appelants : qui modifie un modèle exécute du code PHP sur le serveur, et un guillemet double mal placé casse l'e-mail (A5). Écrire un modèle est réservé à l'administrateur, d'où Élevée plutôt que Critique. | Élevée | Sécurité | Étendu | `admin/static-content-edit.php:47`, `admin/static-content-edit.php:76`, `ad-placement.php:212`, `user-lost-password.php:50`, `db-install.sql:191` |
| D4 | Le slug et le titre des six modèles d'e-mails sont modifiables comme ceux d'une page : renommer un slug fait renvoyer un texte vide à `get_content()` et les e-mails correspondants partent vides, sans erreur. | Moyenne | Intégrité des données | Modéré | `admin/static-content-edit.php:48`, `admin/static-content-edit.php:62-76`, `admin/include/db-static-content.php:44-45`, `admin/static-content-list.php:22` |
| D5 | Aucune unicité du slug, ni contrôlée par le code ni garantie par la base : un doublon est accepté, seule la ligne au plus petit identifiant est servie, et le pied de page montre deux liens vers la même page. | Moyenne | Intégrité des données | Limité | `admin/static-content-create.php:40-53`, `admin/static-content-edit.php:62-76`, `db-install.sql:175-180`, `admin/include/db-static-content.php:44` |
| D6 | Les modèles d'e-mails sont consultables publiquement par leur slug (`static-content.php?slug=abuse-report`), texte brut, variables et code PHP compris ; ils ne contiennent pas de secret, d'où Basse. | Basse | Sécurité | Limité | `static-content.php:16-18`, `db-install.sql:188-193` |
| D7 | Un slug inconnu ou absent rend une page vide en HTTP 200, sans message ni code 404. | Basse | Qualité | Limité | `static-content.php:14-19`, `templates/static-content.php:7` |
| D8 | Le bouton « Generate » efface le texte saisi (non relu dans sa branche) et affiche une liste d'erreurs vide quand la génération réussit. | Moyenne | Qualité | Limité | `admin/static-content-create.php:56-70`, `admin/static-content-create.php:89-93`, `admin/static-content-create.php:110` |
| D9 | Les règles du titre se contredisent : « Generate » accepte tirets et longueur illimitée, « Create » et « Modify » refusent ces mêmes titres (20 caractères, sans tiret), alors que la colonne en admet 50. | Basse | Qualité | Limité | `admin/static-content-create.php:31`, `admin/static-content-create.php:63`, `admin/static-content-edit.php:53`, `db-install.sql:177` |
| D10 | Le second lien du fil d'Ariane des écrans d'administration des contenus pointe vers une adresse inexistante, `static content-` suivi de la fin du nom du script courant : `static content-content-list.php` sur la liste, `static content-content-create.php` sur la création, `static content-content-edit.php` sur la modification. | Basse | Qualité | Limité | `admin/include/common.php:57`, `admin/include/common.php:61-63`, `admin/page-header.php:47` |
| D11 | Titre, slug et texte sont réaffichés sans échappement dans les attributs `value='…'` et dans la zone de texte : un texte contenant `</textarea>` casse le formulaire de modification (A7). | Basse | Qualité | Limité | `admin/static-content-edit.php:122`, `admin/static-content-edit.php:127`, `admin/static-content-edit.php:132`, `admin/static-content-create.php:110` |

## Interfaces exposées

### Endpoints HTTP

| Méthode & chemin | Paramètres attendus | Réponse | Erreurs | Middlewares traversés |
|---|---|---|---|---|
| `GET /static-content.php` | `slug` (`$_GET`, chaîne, balises retirées) | 200, page HTML avec le texte du contenu dans `#static`, vide si le slug est inconnu | aucun : 200 quoi qu'il arrive | amorçage commun (`admin/include/common.php`), aucun contrôle d'accès |
| `GET /admin/static-content-list.php` | `pageID` (`$_GET`, numéro de page, optionnel) | 200, tableau des contenus de la page | 302 vers `index.php` si non administrateur | amorçage commun, garde administrateur (`admin/static-content-list.php:15-18`) |
| `GET /admin/static-content-list.php?d=<id>` | `d` (`$_GET`, entier, pris en compte si > 6), `t` (horodatage ignoré) | 200, liste rafraîchie sans message | 302 vers `index.php` si non administrateur ; identifiant ≤ 6 ou inexistant ignoré | amorçage commun, garde administrateur ; aucun jeton CSRF |
| `GET /admin/static-content-create.php` | aucun | 200, formulaire vide | 302 vers `index.php` si non administrateur | amorçage commun, garde administrateur (`admin/static-content-create.php:17-20`) |
| `POST /admin/static-content-create.php` (`static_create`) | corps : `title`, `slug`, `content`, `static_create` | 200, message de succès avec l'identifiant créé | 200 avec liste d'erreurs de validation ; 302 si non administrateur | amorçage commun, garde administrateur, validation `:31-48` ; aucun jeton CSRF |
| `POST /admin/static-content-create.php` (`static_slug_generate`) | corps : `title`, `static_slug_generate` (`slug` et `content` ignorés) | 200, formulaire avec slug calculé | 200 avec « Invalid title! » ; 302 si non administrateur | amorçage commun, garde administrateur, validation `:63` |
| `GET /admin/static-content-edit.php` | `id` (`$_GET`, entier, optionnel) | 200, formulaire prérempli (contenu n° 1 si `id` absent ou ≤ 0) | 200 avec « Static Content not exist. » si `id` > 0 inconnu ; 302 si non administrateur | amorçage commun, garde administrateur (`admin/static-content-edit.php:19-22`) |
| `POST /admin/static-content-edit.php` (`static_content_get`) | corps : `id`, `static_content_get` | 200, formulaire du contenu demandé | 200 avec « Static Content not exist. » ; 302 si non administrateur | amorçage commun, garde administrateur |
| `POST /admin/static-content-edit.php` (`static_edit`) | corps : `id`, `title`, `slug`, `content`, `static_edit` | 200, « Static Content modified succesfuly. » | 200 avec liste d'erreurs ; 302 si non administrateur | amorçage commun, garde administrateur, validation `:53-70` ; aucun jeton CSRF |
| `POST /admin/static-content-edit.php` (`reset`) | corps : `id`, `reset` | 200, formulaire aux valeurs en base | 302 si non administrateur | amorçage commun, garde administrateur |

### Contrôle d'accès

| Action ou route | `ACT-visitor` | `ACT-ad-link-holder` | `ACT-member` | `ACT-admin` | Contrôle |
|---|---|---|---|---|---|
| Voir une page de contenu (`static-content.php`), modèles d'e-mails compris | oui | oui | oui | oui | aucun contrôle — `static-content.php:10-21` |
| Voir les liens de pied de page | oui | oui | oui | oui | aucun contrôle — `templates/layout/page-footer.php:13-18` |
| Lister les contenus (administration) | non, redirigé | non, redirigé | non, redirigé | oui | `admin/static-content-list.php:15-18` |
| Supprimer un contenu d'identifiant > 6 | non, redirigé | non, redirigé | non, redirigé | oui (aucun contenu ≤ 6) | `admin/static-content-list.php:15-18`, `admin/static-content-list.php:22` |
| Créer un contenu | non, redirigé | non, redirigé | non, redirigé | oui | `admin/static-content-create.php:17-20` |
| Modifier un contenu, modèles d'e-mails compris | non, redirigé | non, redirigé | non, redirigé | oui | `admin/static-content-edit.php:19-22` |

- La garde redirige vers `index.php` du dossier `admin/`, c'est-à-dire la connexion de l'administration, et s'arrête (`exit`).
- Aucune restriction de périmètre : l'administrateur agit sur tous les contenus ; la seule restriction d'état est la protection des identifiants 1 à 6 contre la suppression, pas contre la modification (D4).
- La page publique n'a aucun contrôle, par conception ; elle expose aussi les modèles d'e-mails (D6).

### Pages & routes frontend

| Route | Composant racine | Composants enfants | Gardes | États visuels | Source |
|---|---|---|---|---|---|
| `/static-content.php?slug=<slug>` | `templates/static-content.php` | `templates/layout/page-top.php`, `templates/layout/page-right.php`, `templates/layout/page-footer.php` | aucune | contenu affiché ; vide (slug inconnu, sans message) ; ni chargement ni erreur | `static-content.php:10-21`, `templates/static-content.php:1-15` |
| fragment de pied de page (toutes les pages publiques sauf l'impression d'annonce) | `templates/layout/page-footer.php` | — | aucune | liste de liens ; vide si aucun contenu > 6 (paragraphe vide) | `templates/layout/page-footer.php:10-23`, `admin/include/common.php:42` |
| `/admin/static-content-list.php` | `admin/static-content-list.php` | `admin/page-header.php`, `admin/page-left.php`, `admin/page-footer.php`, PEAR `Pager` | administrateur (id 1), sinon redirection vers `admin/index.php` | liste ; vide (« No records. ») ; paginée ; pas d'état d'erreur ni de confirmation de suppression | `admin/static-content-list.php:15-90` |
| `/admin/static-content-create.php` | `admin/static-content-create.php` | `admin/page-header.php`, `admin/page-left.php`, `admin/page-footer.php` | administrateur (id 1), sinon redirection | formulaire ; erreurs de validation ; slug généré ; succès | `admin/static-content-create.php:17-123` |
| `/admin/static-content-edit.php?id=<id>` | `admin/static-content-edit.php` | `admin/page-header.php`, `admin/page-left.php`, `admin/page-footer.php` | administrateur (id 1), sinon redirection | formulaire prérempli ; contenu inexistant (champ Id) ; erreurs de validation ; succès | `admin/static-content-edit.php:19-148` |

### Écrans et états

| Écran | État | Feature | Comment l'atteindre | Ce qui l'atteste | Règle | Source |
|---|---|---|---|---|---|---|
| `page-contenu` | `defaut` | `02_public_page` | Ouvrir la page « Terms of Use » depuis le pied de page | « Term of Use » en titre du texte | R3 | `static-content.php:16-18`, `db-sample.sql:88` |
| `page-contenu` | `slug-inconnu` | `02_public_page` | Ouvrir l'adresse d'une page avec un slug qui n'existe pas | la zone centrale est vide, aucun message | D7 | `static-content.php:14-19` |
| `page-contenu` | `modele-email` | `02_public_page` | Ouvrir l'adresse de la page avec le slug `abuse-report` | « Abuse report: » suivi des variables `$adid` et `$report` | D6 | `static-content.php:16-18`, `db-install.sql:193` |
| `pied-de-page` | `defaut` | `03_footer_links` | Ouvrir n'importe quelle page publique | liens « Terms of Use » et « Privacy Policy » séparés par « \| » | R6 | `templates/layout/page-footer.php:13-18` |
| `admin-contenus` | `defaut` | `04_admin_list` | Se connecter en administrateur, menu « Static Content » | tableau « Id Title Slug Operations », « Edit » sur chaque ligne, « Delete » seulement à partir de l'identifiant 7 | R9 | `admin/static-content-list.php:48-78` |
| `admin-contenus` | `vide` | `04_admin_list` | à fournir : inatteignable par l'interface, les contenus 1 à 6 ne se suppriment pas | « No records. » | R9 | `admin/static-content-list.php:59` |
| `admin-contenus` | `pagine` | `04_admin_list` | Avoir plus de 10 contenus, ouvrir la liste | liens de pagination au-dessus et au-dessous du tableau | R9 | `admin/static-content-list.php:44`, `admin/static-content-list.php:82` |
| `admin-contenus` | `apres-suppression` | `05_admin_delete` | Cliquer « Delete » sur un contenu et confirmer | la ligne a disparu, aucun message | R8 | `admin/static-content-list.php:20-23` |
| `admin-contenu-creation` | `defaut` | `06_admin_create` | Menu « Static Content » puis « Create » | titre « Create Static Content », champs Title, Slug, Content | R10 | `admin/static-content-create.php:84-115` |
| `admin-contenu-creation` | `vide-soumis` | `06_admin_create` | Cliquer « Create » sans rien saisir | « The title field is required ! » et « The slug field is required ! » | R10 | `admin/static-content-create.php:35-48` |
| `admin-contenu-creation` | `titre-invalide` | `06_admin_create` | Saisir un titre avec un tiret et un slug valide, cliquer « Create » | « Invalid title! » | R10 | `admin/static-content-create.php:31-34` |
| `admin-contenu-creation` | `slug-invalide` | `06_admin_create` | Saisir un titre valide et un slug avec une espace, cliquer « Create » | « Invalid slug! » | R10 | `admin/static-content-create.php:40-43` |
| `admin-contenu-creation` | `slug-genere` | `06_admin_create` | Saisir le titre « Hello World » et un texte, cliquer « Generate » | le champ Slug vaut « hello-world », la zone Content est vidée | R11 | `admin/static-content-create.php:56-70`, `admin/static-content-create.php:110` |
| `admin-contenu-creation` | `generation-titre-invalide` | `06_admin_create` | Cliquer « Generate » sans titre | « Invalid title! » | R11 | `admin/static-content-create.php:63-65` |
| `admin-contenu-creation` | `succes` | `06_admin_create` | Saisir un titre, un slug et un texte valides, cliquer « Create » | « Static Content created succesfuly. » avec l'identifiant créé | R10 | `admin/static-content-create.php:94` |
| `admin-contenu-edition` | `defaut` | `07_admin_edit` | Cliquer « Edit » sur la ligne « Privacy Policy » de la liste | titre « Edit Static Content( id: 8 ) », champs préremplis | R12 | `admin/static-content-edit.php:94`, `admin/static-content-edit.php:119-138` |
| `admin-contenu-edition` | `sans-id` | `07_admin_edit` | Menu « Static Content » puis « Edit » | « ( id: 0 ) » et le contenu « Ad activation email » | D1 | `admin/static-content-edit.php:17`, `admin/static-content-edit.php:24-26` |
| `admin-contenu-edition` | `inexistant` | `07_admin_edit` | Ouvrir l'édition d'un identifiant qui n'existe pas | « Static Content not exist. » et un champ Id | R12 | `admin/static-content-edit.php:28-31`, `admin/static-content-edit.php:108-116` |
| `admin-contenu-edition` | `vide-soumis` | `07_admin_edit` | Effacer titre et slug d'un contenu, cliquer « Modify » | « The title field is required ! » et « The slug field is required ! » | R12 | `admin/static-content-edit.php:57-70` |
| `admin-contenu-edition` | `titre-invalide` | `07_admin_edit` | Mettre un tiret dans le titre, cliquer « Modify » | « Invalid title! » | R12 | `admin/static-content-edit.php:53-56` |
| `admin-contenu-edition` | `slug-invalide` | `07_admin_edit` | Mettre une espace dans le slug, cliquer « Modify » | « Invalid slug! » | R12 | `admin/static-content-edit.php:62-65` |
| `admin-contenu-edition` | `succes` | `07_admin_edit` | Ouvrir un contenu, cliquer « Modify » | « Static Content modified succesfuly. » | R12 | `admin/static-content-edit.php:72-79`, `admin/static-content-edit.php:104` |
| `admin-contenu-edition` | `faux-succes` | `07_admin_edit` | Menu « Edit » sans identifiant, cliquer « Modify » | « Static Content modified succesfuly. » alors que rien n'est enregistré | D1 | `admin/static-content-edit.php:76`, `admin/static-content-edit.php:104` |
| `admin-contenu-edition` | `reinitialise` | `07_admin_edit` | Modifier le titre, cliquer « Reset » et confirmer | le titre reprend sa valeur enregistrée | R13 | `admin/static-content-edit.php:42`, `admin/static-content-edit.php:138` |

## Scénarios et règles d'acceptation

### `01_content_lookup` — Lecture d'un contenu par slug

**SC-01_content_lookup-01** — Lire le texte d'un contenu par son slug
- **Acteur** : `ACT-visitor` (par la page publique ou par un e-mail envoyé par un autre module)
- **Déclencheur** : événement système — une page ou un module demande le texte d'un slug
- **Préconditions** : la table des contenus contient au moins les six modèles livrés
- **Étapes** : le slug est cherché ; la première ligne par identifiant est retenue ; son texte est renvoyé
- **Résultat attendu** : le texte du contenu
- **Postconditions** : aucune modification
- **Variantes et erreurs** : slug inconnu → texte vide, sans erreur ; slug en doublon → le plus ancien contenu est servi
- **Source** : `admin/include/db-static-content.php:43-45`

- `RA-01_content_lookup-01` — Étant donné un contenu de slug `terms-of-use`, quand son texte est demandé par ce slug, alors le texte de ce contenu est renvoyé — *observé*
- `RA-01_content_lookup-02` — Étant donné qu'aucun contenu ne porte le slug demandé, quand son texte est demandé, alors un texte vide est renvoyé, sans erreur — *observé*
- `RA-01_content_lookup-03` — Étant donné deux contenus de même slug, quand le texte est demandé, alors seul celui au plus petit identifiant est renvoyé et l'autre n'est jamais visible (D5) — *à confirmer*
- `RA-01_content_lookup-04` — Étant donné qu'un modèle d'e-mail a été renommé (slug modifié), quand un module demande ce modèle par son slug d'origine, alors l'e-mail part avec un corps vide (D4) — *à confirmer*

### `02_public_page` — Page publique de contenu

**SC-02_public_page-01** — Consulter une page de contenu
- **Acteur** : `ACT-visitor` (de même `ACT-ad-link-holder`, `ACT-member`, `ACT-admin`)
- **Déclencheur** : action UI — clic sur un lien de pied de page, ou adresse `static-content.php?slug=<slug>`
- **Préconditions** : aucune session requise
- **Étapes** : le visiteur ouvre l'adresse ; le slug est cherché ; le texte est affiché dans la zone centrale, entre l'en-tête, la colonne de droite et le pied de page
- **Résultat attendu** : le texte du contenu, retours à la ligne conservés, mise en forme HTML interprétée
- **Postconditions** : aucune modification
- **Variantes et erreurs** : slug inconnu ou absent → zone centrale vide, sans message ni page d'erreur ; slug d'un modèle d'e-mail → le modèle brut s'affiche
- **Source** : `static-content.php:10-21`, `templates/static-content.php:1-15`

- `RA-02_public_page-01` — Étant donné le contenu « Terms of Use », quand un visiteur ouvre `static-content.php?slug=terms-of-use`, alors son texte s'affiche, avec le titre « Term of Use » mis en forme et des retours à la ligne conservés — *observé*
- `RA-02_public_page-02` — Étant donné un contenu quelconque, quand sa page s'affiche, alors son titre n'apparaît ni dans la page ni dans le titre de la fenêtre, qui reste celui du site — *observé*
- `RA-02_public_page-03` — Étant donné un slug inconnu ou absent, quand un visiteur ouvre la page, alors la zone centrale est vide, la réponse est un succès (200) et aucun message n'explique l'absence (D7) — *à confirmer*
- `RA-02_public_page-04` — Étant donné le modèle d'e-mail `abuse-report`, quand un visiteur ouvre `static-content.php?slug=abuse-report`, alors le modèle brut s'affiche (« Abuse report: », `$adid`, `$report`) (D6) — *observé*
- `RA-02_public_page-05` — Étant donné un visiteur non connecté, quand il ouvre une page de contenu, alors elle s'affiche sans aucun contrôle d'accès — *observé*

### `03_footer_links` — Liens de pied de page

**SC-03_footer_links-01** — Accéder aux pages de contenu depuis le pied de page
- **Acteur** : `ACT-visitor`
- **Déclencheur** : affichage de n'importe quelle page publique (sauf l'impression d'une annonce)
- **Préconditions** : des contenus d'identifiant supérieur à 6 existent (données d'exemple : « Terms of Use », « Privacy Policy »)
- **Étapes** : la page se termine par une ligne de liens, un par contenu, dans l'ordre de création
- **Résultat attendu** : chaque lien mène à la page de son contenu et porte son titre
- **Postconditions** : aucune modification
- **Variantes et erreurs** : aucun contenu au-delà des modèles → ligne vide ; slug en doublon → deux liens identiques
- **Source** : `admin/include/common.php:42`, `templates/layout/page-footer.php:13-18`

- `RA-03_footer_links-01` — Étant donné les contenus « Terms of Use » (7) et « Privacy Policy » (8), quand une page publique s'affiche, alors son pied de page porte les liens « Terms of Use » puis « Privacy Policy », séparés par « \| », vers `static-content.php?slug=terms-of-use` et `static-content.php?slug=privacy-policy` — *observé*
- `RA-03_footer_links-02` — Étant donné les six modèles d'e-mails (identifiants 1 à 6), quand une page publique s'affiche, alors aucun d'eux n'apparaît dans le pied de page — *observé*
- `RA-03_footer_links-03` — Étant donné un contenu tout juste créé par l'administrateur, quand une page publique s'affiche, alors son lien apparaît aussitôt en pied de page, sans étape de publication — *observé*
- `RA-03_footer_links-04` — Étant donné deux contenus de même slug, quand une page publique s'affiche, alors deux liens mènent à la même page, qui ne montre que le premier (D5) — *à confirmer*

### `04_admin_list` — Liste d'administration des contenus

**SC-04_admin_list-01** — Consulter la liste des contenus
- **Acteur** : `ACT-admin`
- **Déclencheur** : action UI — menu « Static Content » de l'administration
- **Préconditions** : session de l'administrateur (compte n° 1)
- **Étapes** : l'administrateur ouvre la liste ; les contenus s'affichent par ordre d'identifiant, 10 par page
- **Résultat attendu** : tableau Id, Title, Slug, Operations ; « Edit » sur chaque ligne, « Delete » à partir de l'identifiant 7
- **Postconditions** : aucune modification
- **Variantes et erreurs** : plus de 10 contenus → pagination ; table vide → « No records. » ; utilisateur non administrateur → renvoi vers la connexion de l'administration
- **Source** : `admin/static-content-list.php:15-90`

- `RA-04_admin_list-01` — Étant donné l'administrateur connecté, quand il ouvre la liste, alors les contenus s'affichent par ordre d'identifiant, 10 par page, avec les colonnes Id, Title, Slug et Operations — *observé*
- `RA-04_admin_list-02` — Étant donné la liste affichée, quand l'administrateur la parcourt, alors chaque ligne porte « Edit » et seules les lignes d'identifiant supérieur à 6 portent « Delete » — *observé*
- `RA-04_admin_list-03` — Étant donné plus de 10 contenus, quand la liste s'affiche, alors des liens de pagination apparaissent au-dessus et au-dessous du tableau — *observé*
- `RA-04_admin_list-04` — Étant donné une table sans contenu, quand la liste s'affiche, alors « No records. » remplace les lignes — *observé*
- `RA-04_admin_list-05` — Étant donné un visiteur non connecté ou un membre connecté, quand il ouvre la liste, alors il est renvoyé vers la connexion de l'administration (302 vers `index.php`) — *observé*
- `RA-04_admin_list-06` — Étant donné un écran d'administration des contenus, quand l'administrateur clique le second lien du fil d'Ariane, alors il mène à une adresse inexistante (`static content-content-list.php` sur la liste, `static content-content-create.php` sur la création, `static content-content-edit.php` sur la modification) (D10) — *à confirmer*

### `05_admin_delete` — Suppression d'un contenu

**SC-05_admin_delete-01** — Supprimer une page de contenu
- **Acteur** : `ACT-admin`
- **Déclencheur** : action UI — « Delete » sur une ligne de la liste, puis confirmation du navigateur
- **Préconditions** : session de l'administrateur ; contenu d'identifiant supérieur à 6
- **Étapes** : l'administrateur clique « Delete » ; le navigateur demande « Are you sure to delete? » ; après accord, la liste se recharge
- **Résultat attendu** : la ligne a disparu de la liste, sans message
- **Postconditions** : le contenu n'existe plus ; son lien disparaît du pied de page et sa page devient vide
- **Variantes et erreurs** : identifiant 1 à 6 → rien n'est supprimé, sans message ; identifiant inexistant → rien, sans message ; utilisateur non administrateur → renvoi vers la connexion
- **Source** : `admin/static-content-list.php:20-23`, `admin/static-content-list.php:70`

- `RA-05_admin_delete-01` — Étant donné l'administrateur connecté et un contenu d'identifiant supérieur à 6, quand il clique « Delete » et confirme, alors le contenu est supprimé et la liste se réaffiche sans message — *observé*
- `RA-05_admin_delete-02` — Étant donné un modèle d'e-mail (identifiant 1 à 6), quand une suppression est demandée pour lui, même par l'adresse directe `?d=1`, alors rien n'est supprimé et aucun message ne l'indique — *observé*
- `RA-05_admin_delete-03` — Étant donné l'administrateur connecté, quand une simple adresse `static-content-list.php?d=<id>` est ouverte (lien, image d'une page tierce), alors le contenu est supprimé sans jeton ni confirmation serveur (D2) — *à confirmer*
- `RA-05_admin_delete-04` — Étant donné un visiteur ou un membre, quand il ouvre `static-content-list.php?d=<id>`, alors il est renvoyé vers la connexion et rien n'est supprimé — *observé*
- `RA-05_admin_delete-05` — Étant donné un contenu supprimé, quand une page publique s'affiche, alors son lien n'est plus dans le pied de page et son adresse affiche une page vide — *observé*

### `06_admin_create` — Création d'un contenu

**SC-06_admin_create-01** — Créer une page de contenu
- **Acteur** : `ACT-admin`
- **Déclencheur** : action UI — menu « Static Content » puis « Create », bouton « Create »
- **Préconditions** : session de l'administrateur
- **Étapes** : l'administrateur saisit un titre, un slug et un texte ; il clique « Create » ; le formulaire est contrôlé ; le contenu est enregistré
- **Résultat attendu** : « Static Content created succesfuly. » et un lien vers l'édition du nouvel identifiant ; le formulaire est vidé
- **Postconditions** : une ligne de plus dans la table ; le contenu est en ligne et listé en pied de page
- **Variantes et erreurs** : champs vides → « The title field is required ! » et « The slug field is required ! » ; titre hors règle → « Invalid title! » ; slug hors règle → « Invalid slug! » ; en erreur, les valeurs saisies sont réaffichées ; utilisateur non administrateur → renvoi vers la connexion
- **Source** : `admin/static-content-create.php:17-53`, `admin/static-content-create.php:89-115`

- `RA-06_admin_create-01` — Étant donné l'administrateur connecté, quand il crée un contenu de titre « Test 1 », de slug `test-1` et d'un texte, alors « Static Content created succesfuly. » s'affiche avec l'identifiant créé et le formulaire est vidé — *observé*
- `RA-06_admin_create-02` — Étant donné le formulaire vide, quand l'administrateur clique « Create », alors « The title field is required ! » et « The slug field is required ! » s'affichent ensemble et rien n'est enregistré — *observé*
- `RA-06_admin_create-03` — Étant donné un titre contenant un tiret ou une ponctuation, ou de plus de 20 caractères, quand l'administrateur clique « Create », alors « Invalid title! » s'affiche et rien n'est enregistré — *observé*
- `RA-06_admin_create-04` — Étant donné un slug contenant une espace ou un caractère hors lettres ASCII, chiffres, `_` et `-`, quand l'administrateur clique « Create », alors « Invalid slug! » s'affiche et rien n'est enregistré — *observé*
- `RA-06_admin_create-05` — Étant donné un titre et un slug valides et un texte vide, quand l'administrateur clique « Create », alors le contenu est créé sans texte — *observé*
- `RA-06_admin_create-06` — Étant donné un slug déjà utilisé, quand l'administrateur crée un contenu avec ce slug, alors la création réussit et le nouveau contenu n'est jamais servi (D5) — *à confirmer*
- `RA-06_admin_create-07` — Étant donné un visiteur ou un membre, quand il ouvre ou soumet le formulaire de création, alors il est renvoyé vers la connexion et rien n'est enregistré — *observé*

**SC-06_admin_create-02** — Générer le slug depuis le titre
- **Acteur** : `ACT-admin`
- **Déclencheur** : action UI — bouton « Generate » à côté du champ Slug
- **Préconditions** : session de l'administrateur ; formulaire de création ouvert
- **Étapes** : l'administrateur saisit un titre et clique « Generate » ; le formulaire se réaffiche avec le slug calculé
- **Résultat attendu** : le champ Slug contient le titre translittéré, en minuscules, mots séparés par des tirets ; le titre est conservé
- **Postconditions** : aucune modification en base
- **Variantes et erreurs** : titre vide ou avec ponctuation autre que le tiret → « Invalid title! » ; le texte déjà saisi est perdu
- **Source** : `admin/static-content-create.php:56-70`, `admin/include/common.php:139-151`

- `RA-06_admin_create-08` — Étant donné le titre « Hello World », quand l'administrateur clique « Generate », alors le champ Slug vaut `hello-world` et le titre reste « Hello World » — *observé*
- `RA-06_admin_create-09` — Étant donné un texte déjà saisi, quand l'administrateur clique « Generate », alors la zone Content est vidée et une liste d'erreurs vide est rendue (D8) — *à confirmer*
- `RA-06_admin_create-10` — Étant donné un titre vide, quand l'administrateur clique « Generate », alors « Invalid title! » s'affiche — *observé*
- `RA-06_admin_create-11` — Étant donné un titre avec tirets ou de plus de 20 caractères, quand l'administrateur clique « Generate », alors un slug est produit, mais « Create » refuse ensuite ce même titre par « Invalid title! » (D9) — *à confirmer*
- `RA-06_admin_create-12` — Étant donné un titre et un texte saisis dans le formulaire de création, quand l'administrateur appuie sur Entrée dans le champ Title, alors c'est « Generate » qui est envoyé : rien n'est créé, le slug est calculé depuis le titre et la zone Content est vidée (D8) — *à confirmer*

### `07_admin_edit` — Modification d'un contenu

**SC-07_admin_edit-01** — Modifier une page de contenu
- **Acteur** : `ACT-admin`
- **Déclencheur** : action UI — « Edit » sur une ligne de la liste, bouton « Modify »
- **Préconditions** : session de l'administrateur ; contenu existant
- **Étapes** : l'administrateur ouvre le contenu ; le formulaire est prérempli ; il change titre, slug ou texte ; il clique « Modify »
- **Résultat attendu** : « Static Content modified succesfuly. » et les valeurs saisies — celles qui viennent d'être enregistrées — réaffichées dans le formulaire
- **Postconditions** : les trois champs du contenu sont mis à jour ; la page publique et le pied de page reflètent aussitôt le changement
- **Variantes et erreurs** : mêmes messages de validation qu'à la création ; identifiant inexistant → « Static Content not exist. » et un champ Id pour en saisir un autre ; « Reset » → abandon de la saisie ; sans identifiant → contenu n° 1 affiché sous « ( id: 0 ) », et « Modify » n'enregistre rien ; utilisateur non administrateur → renvoi vers la connexion
- **Source** : `admin/static-content-edit.php:17-148`

- `RA-07_admin_edit-01` — Étant donné le contenu n° 8, quand l'administrateur ouvre son édition, alors le titre « Edit Static Content( id: 8 ) » s'affiche avec ses titre, slug et texte préremplis — *observé*
- `RA-07_admin_edit-02` — Étant donné un contenu ouvert et des valeurs valides, quand l'administrateur clique « Modify », alors « Static Content modified succesfuly. » s'affiche et le contenu est mis à jour — *observé*
- `RA-07_admin_edit-03` — Étant donné un titre ou un slug vides ou hors règle, quand l'administrateur clique « Modify », alors les messages de la création s'affichent (« The title field is required ! », « Invalid title! », « The slug field is required ! », « Invalid slug! ») et rien n'est enregistré — *observé*
- `RA-07_admin_edit-04` — Étant donné un identifiant qui n'existe pas, quand l'administrateur ouvre son édition, alors « Static Content not exist. » s'affiche avec un champ Id et un bouton « Edit » — *observé*
- `RA-07_admin_edit-05` — Étant donné l'écran ouvert sans identifiant (lien « Edit » du menu), quand il s'affiche, alors le contenu n° 1 « Ad activation email » est présenté sous « ( id: 0 ) » (D1) — *à confirmer*
- `RA-07_admin_edit-06` — Étant donné l'écran ouvert sans identifiant, quand l'administrateur clique « Modify », alors « Static Content modified succesfuly. » s'affiche mais aucun contenu n'est modifié (D1) — *à confirmer*
- `RA-07_admin_edit-07` — Étant donné un titre modifié non enregistré, quand l'administrateur clique « Reset » et confirme, alors le formulaire reprend les valeurs enregistrées — *observé*
- `RA-07_admin_edit-08` — Étant donné un modèle d'e-mail (identifiant 1 à 6), quand l'administrateur modifie son slug, alors la modification est acceptée et l'e-mail correspondant part désormais vide (D4) — *à confirmer*
- `RA-07_admin_edit-09` — Étant donné un modèle d'e-mail, quand l'administrateur y écrit une expression PHP entre guillemets doubles, alors elle est exécutée au prochain envoi de cet e-mail (D3) — *à confirmer*
- `RA-07_admin_edit-10` — Étant donné un visiteur ou un membre, quand il ouvre ou soumet l'édition d'un contenu, alors il est renvoyé vers la connexion et rien n'est enregistré — *observé*

### Synthèse

| Feature | Scénarios | Règles | Dont à confirmer |
|---|---|---|---|
| `01_content_lookup` | 1 | 4 | 2 |
| `02_public_page` | 1 | 5 | 1 |
| `03_footer_links` | 1 | 4 | 1 |
| `04_admin_list` | 1 | 6 | 1 |
| `05_admin_delete` | 1 | 5 | 1 |
| `06_admin_create` | 2 | 12 | 4 |
| `07_admin_edit` | 1 | 10 | 4 |
| **Total** | 8 | 46 | 14 |

## Effets de bord et entrées-sorties

### Lectures en base

| Table | Opération | Déclencheur | Source |
|---|---|---|---|
| `static-content` | `` SELECT id,title,slug,content FROM `static-content` WHERE 1=1 AND id>6 ORDER BY id `` | chaque page (amorçage commun), pour le pied de page | `admin/include/common.php:42` |
| `static-content` | `` SELECT COUNT(id) FROM `static-content` WHERE 1=1 AND slug='<slug>' `` | page publique | `static-content.php:16`, `admin/include/db-table.php:154-156` |
| `static-content` | `` SELECT id,title,slug,content FROM `static-content` WHERE 1=1 AND slug='<slug>' ORDER BY id LIMIT 1 `` | page publique ; envoi d'un e-mail par un autre module | `admin/include/db-static-content.php:44` |
| `static-content` | `` SELECT COUNT(id) FROM `static-content` WHERE 1=1 `` puis `SELECT … ORDER BY id LIMIT <from-1>, 10` | liste d'administration | `admin/static-content-list.php:25`, `admin/static-content-list.php:32` |
| `static-content` | `SELECT … WHERE 1=1 AND id='<id>' ORDER BY id LIMIT 1` (sans filtre `id` si l'identifiant vaut 0) | ouverture et après enregistrement de l'édition | `admin/static-content-edit.php:24`, `admin/static-content-edit.php:78`, `admin/include/db-table.php:92-100` |

### Écritures en base

| Table | Opération | Conditions | Source |
|---|---|---|---|
| `static-content` | `` INSERT INTO `static-content` (id,title,slug,content) VALUES ('','<titre>','<slug>','<texte>') `` puis `SELECT last_insert_id()` | administrateur, bouton « Create », validation réussie | `admin/static-content-create.php:52`, `admin/include/db-table.php:74-80` |
| `static-content` | `` UPDATE `static-content` SET title='…',slug='…',content='…' WHERE id=<id> `` | administrateur, bouton « Modify », contenu chargé, validation réussie (sans effet si l'identifiant vaut 0) | `admin/static-content-edit.php:76`, `admin/include/db-table.php:183-187` |
| `static-content` | `` DELETE FROM `static-content` WHERE 1=1 AND id='<d>' LIMIT 1 `` | administrateur, paramètre `d` supérieur à 6 | `admin/static-content-list.php:22`, `admin/include/db-table.php:242-245` |

### Événements émis

Aucun.

### Appels externes

Aucun : le module n'envoie pas d'e-mail lui-même, il fournit les modèles que les autres modules envoient par `mail()`.

### Effets induits sur d'autres modules

| Module | Effet | Source |
|---|---|---|
| `11_ads` | Les modèles `ad-activation-email`, `user-registration-email` et `ad-sending-email` font le corps des e-mails de dépôt et d'envoi à un ami : les modifier, ou en renommer le slug, change ou vide ces e-mails. | `ad-placement.php:211-221`, `ad-sending.php:55-56` |
| `10_users` | Les modèles `user-registration-email` et `user-lost-pasword-email` font le corps des e-mails d'inscription, de création de compte par l'administrateur et de rappel de mot de passe. | `user-registration.php:110-111`, `user-lost-password.php:49-50`, `admin/user-create.php:128-129`, `admin/user-edit.php:108-109`, `admin/user-lost-password.php:49-50` |
| `08_responses` | Le modèle `ad-response-email` fait le corps de l'e-mail envoyé à l'annonceur. | `ad-respond.php:46-47` |
| `09_reports` | Le modèle `abuse-report` fait le corps de l'e-mail envoyé à l'administrateur, aussi affiché dans la page. | `ad-report.php:46-48` |
| `07_layout` (transverse) | La liste des contenus d'identifiant supérieur à 6 est lue à chaque page et rendue dans le pied de page public. | `admin/include/common.php:42`, `templates/layout/page-footer.php:13-18` |

## Historique des révisions

| Révision | Date | Ajouts | Corrections |
|---|---|---|---|
| 1 | 2026-11-24 | Première analyse : 7 features (`01_content_lookup` à `07_admin_edit`), 16 règles, 11 défauts, 10 endpoints, 24 états d'écran, 8 scénarios et 45 règles d'acceptation ; tests écrits sous `verification/01_static_content/`. | Correction après relecture : D10, RA-04_admin_list-06 et le flux « Liste et suppression » — lien de sous-page selon le script courant (ancienne valeur : « pointe vers `static content-content-list.php`, qui n'existe pas » ; ancrage `admin/include/common.php:57` ajouté) ; ancrages D9 et cas limite « Titre de 21 caractères ou plus » `db-install.sql:176` → `:177`, cas limite « Slug de plus de 50 caractères » `db-install.sql:177` → `:178` ; SC-07_admin_edit-01, résultat attendu (ancienne valeur : « les valeurs enregistrées réaffichées ») ; ajout du comportement conditionnel « Touche Entrée dans le formulaire de création » et de `RA-06_admin_create-12` (*à confirmer*) ; tests : T04 corrigé (`index.php` → `ad-list.php`), T43, T44 et l'état `admin-contenu-creation/entree-generate` ajoutés. ; Relecture indépendante : 119 relus, 4 corrigés, 1 à confirmer ; tests : 73 prouvés, 0 contredits, 0 non testés ; inventaire : 1 oubli ajouté, 0 écartés ; Relecture métier du 2026-11-24 : RA-02_public_page-02, RA-02_public_page-04 : voulu (passe *observé*) ; RA-02_public_page-04 voulu : la lecture publique des modèles (D6) est jugée acceptable par le métier, D6 est à requalifier à la migration ; règles liées à un défaut (14) confirmées comme défauts |
