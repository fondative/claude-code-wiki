# Analyse du module 04_expiry — Durées de parution

## Table des matières

- [Périmètre et fichiers](#périmètre-et-fichiers)
- [Fonctionnalités](#fonctionnalités)
- [Flux d'exécution interne](#flux-dexécution-interne)
  - [Lecture des durées par les formulaires d'annonce](#lecture-des-durées-par-les-formulaires-dannonce)
  - [Affichage de la liste d'administration](#affichage-de-la-liste-dadministration)
  - [Création d'une durée](#création-dune-durée)
  - [Modification d'une durée](#modification-dune-durée)
  - [Suppression d'une durée](#suppression-dune-durée)
  - [Réordonnancement Up / Down](#réordonnancement-up--down)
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
| `admin/include/db-expiry.php` | Classe `Expiry` (table `expiry`, colonnes `name, period`, tri par `order`) et sa méthode `create()` propre, qui place la nouvelle durée en dernier. |
| `db-install.sql` | Schéma de la table `expiry` (`id`, `name` varchar(20), `period` varchar(20) « in day », `order`), sans donnée initiale. |
| `db-sample.sql` | Donnée d'exemple : une seule durée, « 1 week » de 7 jours. |
| `admin/expiry-list.php` | Écran d'administration : liste paginée, suppression (`?d=`) et réordonnancement (`?o=&r=`) par liens GET. |
| `admin/expiry-create.php` | Écran d'administration : formulaire de création et sa validation. |
| `admin/expiry-edit.php` | Écran d'administration : formulaire de modification, recherche par identifiant, bouton de réinitialisation. |
| `admin/include/db-table.php` | CRUD générique hérité par `Expiry` (`get_one`, `get_all`, `count`, `update`, `delete`). |
| `admin/include/common.php` | Charge `db-expiry.php` à chaque page et calcule le titre de groupe « Expiry » des écrans (`$current_group_page`). |
| `admin/include/db-user.php` | `User::get_menu()` : entrée de menu « Expiry » (List, Edit, Create) dérivée de `SHOW TABLES`. |
| `templates/ad-placement.php`, `templates/forms/ad-placement-form.php` | Consommateur (module `11_ads`) : liste déroulante des durées du formulaire de dépôt. |
| `templates/ad-extension.php`, `templates/forms/ad-extension-form.php` | Consommateur (module `11_ads`) : liste déroulante des durées du formulaire de prolongation. |
| `admin/ad-create.php`, `admin/ad-edit.php` | Consommateurs (module `11_ads`, administration) : mêmes listes à la création et à la prolongation d'une annonce. |

## Fonctionnalités

Ordonnées du plus indépendant au plus dépendant : la lecture des durées ne dépend que de la table ; les écrans d'administration s'appuient sur la liste.

| ID | Nom | Description |
|---|---|---|
| `01_expiry_options` | Durées proposées aux annonces | Fournit aux formulaires de dépôt et de prolongation d'annonce la liste ordonnée des durées, chaque option portant le nombre de jours. |
| `02_expiry_list` | Liste d'administration des durées | Affiche à l'administrateur les durées, 10 par page dans l'ordre d'affichage, avec les actions Edit, Delete, Up et Down. |
| `03_expiry_create` | Création d'une durée | Permet à l'administrateur d'ajouter une durée (nom, nombre de jours), placée en fin de liste. |
| `04_expiry_edit` | Modification d'une durée | Permet à l'administrateur de changer le nom et le nombre de jours d'une durée existante. |
| `05_expiry_delete` | Suppression d'une durée | Permet à l'administrateur de supprimer une durée depuis la liste. |
| `06_expiry_reorder` | Réordonnancement des durées | Prévoit de permuter une durée avec sa voisine (Up / Down) pour changer l'ordre d'affichage ; ne produit aucun effet dans le code actuel (D2). |

## Flux d'exécution interne

### Lecture des durées par les formulaires d'annonce

1. Le contrôleur de page du module `11_ads` inclut son template, qui appelle `Expiry::get_all()` sans filtre (`templates/ad-placement.php:39`, `templates/ad-extension.php:29`, `admin/ad-create.php:135`, `admin/ad-edit.php:143`).
2. `Table::get_all()` exécute ``SELECT id, name, period FROM expiry WHERE 1=1 ORDER BY `order` `` (`admin/include/db-table.php:112-136`, colonnes et tri de `admin/include/db-expiry.php:27`, `admin/include/db-expiry.php:34`).
3. Le formulaire rend une `<select>` dont chaque option a pour **valeur le nombre de jours** (`period`) et pour libellé le nom ; sans aucune durée, une option unique `value='0'` « Create Expiries first! » (`templates/forms/ad-placement-form.php:41-48`, `templates/forms/ad-extension-form.php:25-32`, `admin/ad-create.php:186-191`). Exception : la liste de prolongation de l'édition d'annonce en administration (`select name='extend'`) commence toujours par une option fixe « 0 » de valeur 0, avant les durées ou avant « Create Expiries first! » : la prolongation y est facultative par défaut (0 jour), et une table vide y donne deux options de valeur 0 (`admin/ad-edit.php:218-226`, option fixe `admin/ad-edit.php:219`, table vide `admin/ad-edit.php:221`).
4. À la soumission, `11_ads` relit un entier (`ad-placement.php:25`), refuse une valeur < 1 au dépôt (« Please enter the expiry », `ad-placement.php:110-113`) et à la prolongation publique (« Please enter extension. », `ad-extension.php:24-27`) — mais pas en édition d'annonce par l'administration, où `extend` est lu sans contrôle (`admin/ad-edit.php:55`) et toujours passé à `Ad::update`, qui exécute `ADDDATE(expiry,0)` à chaque enregistrement fait avec l'option par défaut (`admin/ad-edit.php:132`, `admin/include/db-ad.php:171`) — et calcule une **date** : aujourd'hui + n jours (`ad-placement.php:157`, `admin/ad-create.php:121`) ou `ADDDATE(expiry, n)` à la prolongation (`ad-extension.php:24-36`, `admin/include/db-ad.php:171`). L'annonce ne garde aucune référence à la ligne `expiry`.

#### Appels sortants

Aucun : le module ne fait que répondre à `Expiry::get_all()`. `templates/ad-modification.php:41` charge aussi la liste sans l'utiliser (le formulaire de modification n'affiche la date qu'en champ désactivé, `templates/forms/ad-modification-form.php:50-51`).

### Affichage de la liste d'administration

1. `admin/expiry-list.php` inclut l'amorçage commun et PEAR Pager (`admin/expiry-list.php:12-13`).
2. Garde : sans session ou si l'utilisateur n'est pas le n° 1, `Location: index.php` puis `exit` (`admin/expiry-list.php:15-18`).
3. Traitement éventuel d'une suppression (`?d=`, flux « Suppression ») puis d'un réordonnancement (`?o=`, flux « Réordonnancement »), **avant** la lecture : la liste affichée reflète l'action (`admin/expiry-list.php:20-48`).
4. Comptage `Expiry::count()` et pagination `Sliding`, 10 lignes par page, `delta` 2, variable `pageID`, les paramètres `o`, `r`, `d`, `t`, `e` exclus des liens (`admin/expiry-list.php:51-56`, `admin/Pager/Common.php:166`).
5. Lecture de la page : `Expiry::get_all(array(), '', "<offset>, 10")` (`admin/expiry-list.php:58`).
6. Rendu : liens de pagination en haut si plus de 10 durées, tableau Id / Name / Period (days) / Operations, « No records. » si la table est vide, puis liens de pagination en bas (`admin/expiry-list.php:72-110`).
7. Chaque ligne porte quatre liens : Edit (`expiry-edit.php?` + la chaîne de requête courante complétée de `id`, `admin/expiry-list.php:95`, `admin/include/common.php:203-218`), Delete avec `confirm()` JavaScript, Up (`r=0`) et Down (`r=1`), tous suffixés d'un horodatage `t` et de l'ancre `#table` (`admin/expiry-list.php:96-98`).

### Création d'une durée

1. Garde administrateur (`admin/expiry-create.php:14-17`).
2. Sur `POST expiry_create` : nom `trim`, nombre de jours converti en entier (`admin/expiry-create.php:19-22`).
3. Validation cumulative, toutes les erreurs affichées ensemble (`admin/expiry-create.php:24-42`, détail en « Règles de validation »).
4. Si valide : `Expiry::create($p_name, $p_period)` (`admin/expiry-create.php:44-47`) :
   - `INSERT INTO expiry (id, name, period) VALUES ('', <nom échappé, sans apostrophes>, <jours>)` (`admin/include/db-expiry.php:51-54`) — le nom n'étant pas mis entre apostrophes, la requête échoue dès qu'il n'est pas un nombre (D1) ;
   - `SELECT last_insert_id()` (`admin/include/db-expiry.php:56-59`) ;
   - ``SELECT MAX(`order`)`` puis ``UPDATE expiry SET `order` = max + 1 WHERE id = <dernier>`` (`admin/include/db-expiry.php:61-67`).
   Aucun retour d'erreur n'est testé : `db::query()` renvoie `false` sans que l'appelant le lise (`admin/include/db.php:129-131`).
5. Rendu : erreurs en liste `ul.errors`, ou « Expiry created succesfuly. ( id: N ) » avec un lien vers l'édition (`admin/expiry-create.php:66-73`) ; en cas d'erreur les champs sont pré-remplis avec les valeurs soumises, sans échappement (`admin/expiry-create.php:77`, `admin/expiry-create.php:82`).

### Modification d'une durée

1. Garde administrateur (`admin/expiry-edit.php:14-17`).
2. Identifiant lu dans `$_REQUEST['id']`, converti en entier (`admin/expiry-edit.php:19`) ; `Expiry::get_one($g_id)` (`admin/expiry-edit.php:21`). Pour un identifiant ≤ 0, `get_one()` n'ajoute aucun filtre et renvoie **la première durée** de la table (`admin/include/db-table.php:92-101`) : `$exists` est alors vrai (D3).
3. Identifiant > 0 inexistant → erreur « Expiry not exist. » et formulaire de recherche par identifiant (`admin/expiry-edit.php:25-28`, `admin/expiry-edit.php:94-101`).
4. Durée trouvée → pré-remplissage avec les valeurs en base et ajout de « ( id: N ) » au fil d'Ariane (`admin/expiry-edit.php:30-36`).
5. Bouton Reset : `unset($_POST)`, le formulaire reprend les valeurs en base, sans message (`admin/expiry-edit.php:38`).
6. Sur `POST expiry_edit` : nom `trim`, jours en entier, validation du nom seulement (`admin/expiry-edit.php:40-56`) ; si valide, `Expiry::update($g_id, array('name' => …, 'period' => …))` → `UPDATE expiry SET name='…', period='…' WHERE id=<g_id>` (`admin/expiry-edit.php:58-65`, `admin/include/db-table.php:170-189`), puis relecture.
7. Rendu : titre « Edit Expiry ( id: N ) », erreurs ou « Expiry modified succesfuly. », formulaire avec champ caché `id`, boutons Modify et Reset (`admin/expiry-edit.php:80-121`).

### Suppression d'une durée

1. Depuis la liste, le lien Delete demande une confirmation JavaScript puis appelle `expiry-list.php?d=<id>&t=<horodatage>#table` (`admin/expiry-list.php:96`).
2. Après la garde, si `d` converti en entier est > 0 : `Expiry::delete($d)` → `DELETE FROM expiry WHERE 1=1 AND id='<d>' LIMIT 1` (`admin/expiry-list.php:20-25`, `admin/include/db-table.php:226-246`).
3. Aucun contrôle d'existence, aucun message ; la liste est relue après la suppression (`admin/expiry-list.php:51-58`).

### Réordonnancement Up / Down

1. Depuis la liste, Up appelle `?o=<id>&r=0`, Down `?o=<id>&r=1` (`admin/expiry-list.php:97-98`).
2. `o` et `r` sont convertis en entiers, `r` ramené à 0 ou 1, qui choisit l'opérateur `<` (Up) ou `>` (Down) (`admin/expiry-list.php:27-32`).
3. Le code lit la durée courante puis sa voisine dans l'ordre, et permute leurs `order` par deux `UPDATE` (`admin/expiry-list.php:33-47`).
4. Mais les résultats sont lus par `mysql_fetch_row()` et `mysql_num_rows()` (extension `mysql`) sur un résultat `mysqli` (`admin/expiry-list.php:35`, `admin/expiry-list.php:41-42`, `admin/include/db.php:129`) : ces fonctions renvoient `NULL` avec un avertissement masqué (`display_errors` à 0, `admin/include/config.docker.php:5`), la condition `== 1` est fausse et aucun `UPDATE` ne s'exécute (D2). L'extension `mysql` est bien installée (`Dockerfile:15`) : pas d'erreur fatale, la page s'affiche normalement.

## Règles du métier

### Règles métier implémentées

| # | Règle | Source |
|---|---|---|
| R1 | Les trois écrans de gestion des durées sont réservés à l'utilisateur d'identifiant 1 ; tout autre visiteur ou membre est redirigé vers `admin/index.php` (connexion de l'administration) avant tout traitement. | `admin/expiry-list.php:15-18`, `admin/expiry-create.php:14-17`, `admin/expiry-edit.php:14-17` |
| R2 | Les durées sont toujours présentées dans l'ordre croissant de la colonne `order`, en administration comme dans les formulaires d'annonce. | `admin/include/db-expiry.php:34`, `admin/include/db-table.php:123` |
| R3 | La liste d'administration affiche 10 durées par page, avec une pagination glissante (deux pages de part et d'autre de la page courante). | `admin/expiry-list.php:52-58` |
| R4 | Une durée se compose d'un nom (libellé affiché) et d'un nombre de jours, stocké en texte (« in day »). | `db-install.sql:99-105`, `admin/include/db-expiry.php:27` |
| R5 | À la création, le nom est obligatoire et ne contient que lettres, chiffres, soulignés et espaces, 20 caractères au plus. | `admin/expiry-create.php:27-34` |
| R6 | À la création, le nombre de jours est un entier de 1 à 999. | `admin/expiry-create.php:35-42` |
| R7 | Une durée créée prend la dernière place de l'ordre d'affichage (`order` = plus grand ordre existant + 1). | `admin/include/db-expiry.php:61-67` |
| R8 | Seule une durée existante se modifie ; un identifiant inconnu affiche « Expiry not exist. » et un champ de saisie de l'identifiant. | `admin/expiry-edit.php:25-28`, `admin/expiry-edit.php:94-101` |
| R9 | À la modification, le nom est obligatoire et ne contient que lettres, chiffres, soulignés, tirets et espaces, sans limite de longueur ; le nombre de jours n'est pas contrôlé. | `admin/expiry-edit.php:42-56` |
| R10 | Le bouton Reset de la modification, après confirmation JavaScript, abandonne la saisie et réaffiche les valeurs enregistrées. | `admin/expiry-edit.php:38`, `admin/expiry-edit.php:119` |
| R11 | La suppression retire une seule durée, désignée par son identifiant positif, sans contrôle d'existence ni d'usage et sans message. | `admin/expiry-list.php:20-25`, `admin/include/db-table.php:226-246` |
| R12 | Le réordonnancement est prévu par permutation de l'ordre d'une durée avec sa voisine immédiate (Up : la précédente, Down : la suivante) ; il ne s'applique pas (D2). | `admin/expiry-list.php:27-48` |
| R13 | Dans les formulaires d'annonce, chaque durée devient une option dont la valeur est le nombre de jours et le libellé le nom ; sans durée, une option unique « Create Expiries first! » de valeur 0. Seule la prolongation de l'édition d'annonce en administration fait précéder la liste d'une option fixe « 0 » (valeur 0, sélectionnée par défaut), si bien qu'une table vide y donne deux options de valeur 0. | `templates/forms/ad-placement-form.php:41-48`, `templates/forms/ad-extension-form.php:25-32`, `admin/ad-edit.php:219-221` |
| R14 | Une annonce ne référence pas la durée choisie : elle stocke la date d'expiration calculée (aujourd'hui + n jours, ou date d'expiration actuelle + n jours à la prolongation), si bien que modifier ou supprimer une durée ne change aucune annonce existante. | `ad-placement.php:157`, `admin/ad-create.php:121`, `admin/include/db-ad.php:171` |

### Cas limites

- **Table vide** : la liste affiche « No records. » (`admin/expiry-list.php:85`) ; les formulaires d'annonce ne proposent que « Create Expiries first! » de valeur 0, et tout dépôt est refusé par « Please enter the expiry » (`templates/forms/ad-placement-form.php:43`, `ad-placement.php:110-113`). Rien n'empêche de supprimer la dernière durée (`admin/expiry-list.php:20-25`). L'installation (`db-install.sql`) ne crée aucune durée ; seul `db-sample.sql:78-79` en crée une.
- **Nom non numérique à la création** : la requête d'insertion échoue silencieusement et la page annonce un succès avec l'identifiant 0 (D1, `admin/include/db-expiry.php:51-59`, `admin/expiry-create.php:72`).
- **Édition sans identifiant** : `expiry-edit.php` sans `id`, avec `id=0` ou négatif — c'est le cas de l'entrée de menu « Edit » (`admin/include/db-user.php:78`) — affiche le formulaire pré-rempli avec la première durée, titre « ( id: 0 ) » ; la soumission met à jour `WHERE id=0`, ne modifie rien et affiche « Expiry modified succesfuly. » (D3, `admin/include/db-table.php:96`, `admin/expiry-edit.php:58-62`).
- **Nombre de jours à 0, négatif ou non numérique à la modification** : accepté et enregistré (`(int)` donne 0 pour un texte) ; l'option correspondante du formulaire de dépôt est refusée à la soumission (D4, `admin/expiry-edit.php:43`, `ad-placement.php:110-118`).
- **Nom de plus de 20 caractères à la modification** : accepté par la validation puis tronqué à 20 caractères par la colonne `varchar(20)` (MySQL 5.5 en mode non strict) (D5, `admin/expiry-edit.php:48`, `db-install.sql:101`).
- **Noms en double** : aucune unicité, deux durées peuvent porter le même nom (`db-install.sql:99-105`).
- **Page de liste au-delà de la dernière** : `pageID` trop grand donne un tableau vide sans « No records. », ce message ne dépendant que du total (`admin/expiry-list.php:56-58`, `admin/expiry-list.php:85`, `admin/Pager/Common.php:646-650`).
- **Up sur la première ou Down sur la dernière** : aucune voisine, rien ne change (`admin/expiry-list.php:41`) — sans objet tant que D2 empêche toute permutation.

### Comportements conditionnels

- La validation de création accumule les erreurs : nom vide et jours absents donnent deux messages ensemble ; un nom vide n'est pas soumis à l'expression régulière (`admin/expiry-create.php:27-42`).
- Après une erreur, les champs sont pré-remplis avec les valeurs soumises ; après un succès ils sont vidés à la création (`admin/expiry-create.php:77`, `admin/expiry-create.php:82`) et conservés à la modification (`admin/expiry-edit.php:108`, `admin/expiry-edit.php:113`).
- Le lien Edit de la liste recopie la chaîne de requête courante (`build_query_string`) : après une suppression ou un tri, il emporte aussi `d`, `o`, `r`, `t`, que l'écran d'édition ignore (`admin/expiry-list.php:95`, `admin/include/common.php:203-218`).

### Règles de validation

| Champ | Contrainte | Message exact | Source |
|---|---|---|---|
| `name` (création) | Obligatoire après `trim` | The name field is required. | `admin/expiry-create.php:31-34` |
| `name` (création) | `/^[\w ]{0,20}$/u` : lettres, chiffres, souligné, espace, 20 caractères au plus | Invalid name. | `admin/expiry-create.php:27-30` |
| `period` (création) | Entier ≥ 1 (un texte non numérique vaut 0) | Invalid or no period given. | `admin/expiry-create.php:35-38` |
| `period` (création) | Entier ≤ 999 | The max. period is 999. | `admin/expiry-create.php:39-42` |
| `id` (modification) | Identifiant > 0 d'une durée existante | Expiry not exist. | `admin/expiry-edit.php:25-28` |
| `name` (modification) | Obligatoire après `trim` | The name field is required ! | `admin/expiry-edit.php:53-56` |
| `name` (modification) | `/^[\w- ]*$/u` : lettres, chiffres, souligné, tiret, espace, sans limite de longueur | Invalid name! | `admin/expiry-edit.php:48-51` |
| `period` (modification) | Aucun contrôle (converti en entier) | — | `admin/expiry-edit.php:43` |

#### Défauts constatés

| # | Défaut | Criticité | Catégorie | Impact | Source |
|---|---|---|---|---|---|
| D1 | `Expiry::create()` insère le nom sans apostrophes (`VALUES ('', %s, %d)`) : tout nom qui n'est pas un nombre (« 2 weeks », « Month ») rend la requête invalide, l'erreur est ignorée et la page affiche « Expiry created succesfuly. ( id: 0 ) » sans rien créer ; seul un nom purement numérique (« 30 ») est enregistré. | Élevée | Qualité | Limité | `admin/include/db-expiry.php:51-59`, `admin/include/db.php:131`, `admin/expiry-create.php:72` |
| D2 | Le réordonnancement lit des résultats `mysqli` avec `mysql_fetch_row()` et `mysql_num_rows()` : ces appels renvoient `NULL`, aucune permutation n'a lieu et les liens Up / Down ne font rien, sans message ; l'ordre d'affichage ne peut donc plus être changé. | Élevée | Qualité | Limité | `admin/expiry-list.php:35`, `admin/expiry-list.php:41-42` |
| D3 | L'édition sans identifiant valide (entrée de menu « Edit », `id` absent, 0 ou négatif) affiche la première durée comme modifiable ; la soumission exécute `UPDATE … WHERE id=0`, ne modifie rien et annonce « Expiry modified succesfuly. ». | Élevée | Qualité | Limité | `admin/expiry-edit.php:19-23`, `admin/include/db-table.php:96`, `admin/expiry-edit.php:58-62`, `admin/include/db-user.php:78` |
| D4 | La modification n'applique aucune des règles de la création au nombre de jours : 0, négatif, supérieur à 999 ou non numérique (enregistré 0) sont acceptés ; une durée à 0 ou négative est alors proposée au dépôt d'annonce, qui la refuse. | Moyenne | Intégrité des données | Modéré | `admin/expiry-edit.php:43`, `admin/expiry-create.php:35-42`, `ad-placement.php:110-118` |
| D5 | La modification accepte un nom de longueur quelconque et avec tiret, contrairement à la création (20 caractères, sans tiret) ; au-delà de 20 caractères, le nom est tronqué sans avertissement par la colonne `varchar(20)`. | Moyenne | Intégrité des données | Limité | `admin/expiry-edit.php:48`, `admin/expiry-create.php:27`, `db-install.sql:101` |
| D6 | Les valeurs soumises sont réinjectées sans échappement dans l'attribut `value` des champs (nom et jours à la création, nom à la modification) : un nom invalide contenant une apostrophe et du HTML est réfléchi tel quel dans la page d'administration. | Moyenne | Sécurité | Limité | `admin/expiry-create.php:77`, `admin/expiry-create.php:82`, `admin/expiry-edit.php:108` |
| D7 | Suppression et réordonnancement s'exécutent par un simple lien GET, création et modification par un POST sans jeton : aucune protection CSRF, la confirmation de suppression n'est qu'un `confirm()` JavaScript. | Élevée | Sécurité | Limité | `admin/expiry-list.php:20-25`, `admin/expiry-list.php:96-98`, `admin/expiry-create.php:19`, `admin/expiry-edit.php:40` |
| D8 | La position d'une nouvelle durée est calculée après l'insertion par un `MAX(order)` puis un `UPDATE`, hors transaction : deux créations simultanées peuvent recevoir le même ordre, et une insertion échouée laisse lancer les deux requêtes suivantes sur l'identifiant 0. | Basse | Intégrité des données | Limité | `admin/include/db-expiry.php:56-67` |
| D9 | L'expression de la modification `[\w- ]` place un tiret après une classe `\w` : toléré par la PCRE de PHP 5.6, ce motif ne compile plus avec PCRE2 (PHP 7.3 et suivants), `preg_match` renvoie alors `false` et tout nom non vide serait refusé « Invalid name! ». | Basse | Maintenabilité | Limité | `admin/expiry-edit.php:48` |

## Interfaces exposées

### Endpoints HTTP

| Méthode & chemin | Paramètres attendus | Réponse | Erreurs | Middlewares traversés |
|---|---|---|---|---|
| `GET /admin/expiry-list.php` | `pageID` (`$_GET`, entier, page du Pager, défaut 1) | 200, page HTML : tableau des durées de la page (`admin/expiry-list.php:58-106`) | 302 vers `index.php` si non administrateur (`admin/expiry-list.php:15-18`) ; sinon 200 quoi qu'il arrive | Session PHP (`admin/include/config.php:26`), garde administrateur |
| `GET /admin/expiry-list.php?d=<id>` | `d` (`$_GET`, entier > 0), `t` (horodatage, ignoré) | 200, liste relue après `DELETE` ; aucun message (`admin/expiry-list.php:20-25`) | 302 si non administrateur ; identifiant inconnu ou ≤ 0 : 200 sans effet | Garde administrateur ; aucun jeton CSRF |
| `GET /admin/expiry-list.php?o=<id>&r=<0\|1>` | `o` (`$_GET`, entier), `r` (0 = Up, toute autre valeur = Down), `t` (ignoré) | 200, liste inchangée (D2) (`admin/expiry-list.php:27-48`) | 302 si non administrateur ; avertissements PHP masqués | Garde administrateur ; aucun jeton CSRF |
| `GET /admin/expiry-create.php` | aucun | 200, formulaire vide Name / Period (`admin/expiry-create.php:60-89`) | 302 si non administrateur | Garde administrateur |
| `POST /admin/expiry-create.php` | corps urlencodé : `expiry_create` (présence), `name` (texte), `period` (entier) | 200 : « Expiry created succesfuly. ( id: N ) » ou liste `ul.errors` (`admin/expiry-create.php:66-73`) | 200 avec messages de validation ; échec SQL : 200 et faux succès id 0 (D1) ; 302 si non administrateur | Garde administrateur ; aucun jeton CSRF |
| `GET /admin/expiry-edit.php?id=<id>` | `id` (`$_REQUEST`, entier) | 200, formulaire pré-rempli, ou première durée si `id` ≤ 0 (D3) (`admin/expiry-edit.php:19-36`) | 200 « Expiry not exist. » si `id` > 0 inconnu ; 302 si non administrateur | Garde administrateur |
| `POST /admin/expiry-edit.php` | corps urlencodé : `id` (entier), `expiry_edit` (présence) + `name`, `period` ; ou `reset` ; ou `expiry_get` + `id` (recherche) | 200 : « Expiry modified succesfuly. » ou liste `ul.errors` (`admin/expiry-edit.php:38-91`) | 200 avec messages de validation ; 200 « Expiry not exist. » ; 302 si non administrateur | Garde administrateur ; aucun jeton CSRF |

### Contrôle d'accès

| Action ou route | `ACT-visitor` | `ACT-ad-link-holder` | `ACT-member` | `ACT-admin` | Contrôle |
|---|---|---|---|---|---|
| Voir la liste des durées (`admin/expiry-list.php`) | redirigé | redirigé | redirigé | autorisé | `admin/expiry-list.php:15-18` |
| Supprimer une durée (`?d=`) | redirigé | redirigé | redirigé | autorisé, toute durée | `admin/expiry-list.php:15-18` |
| Réordonner (`?o=&r=`) | redirigé | redirigé | redirigé | autorisé (sans effet, D2) | `admin/expiry-list.php:15-18` |
| Créer une durée (`admin/expiry-create.php`) | redirigé | redirigé | redirigé | autorisé | `admin/expiry-create.php:14-17` |
| Modifier une durée (`admin/expiry-edit.php`) | redirigé | redirigé | redirigé | autorisé, toute durée | `admin/expiry-edit.php:14-17` |
| Voir les durées proposées dans les formulaires d'annonce (module `11_ads`) | autorisé (dépôt) | autorisé (prolongation) | autorisé | autorisé | aucun contrôle propre au module : `templates/ad-placement.php:39`, `templates/ad-extension.php:29` |

- L'administrateur est l'utilisateur d'identifiant 1, sans notion de rôle (`admin/include/db-user.php:173-177`, `admin/expiry-list.php:15`).
- La garde précède tout traitement et est suivie d'un `exit` : aucune action n'est exécutée pour un non-administrateur.

### Pages & routes frontend

| Route | Composant racine | Composants enfants | Gardes | États visuels | Source |
|---|---|---|---|---|---|
| `/admin/expiry-list.php` | `admin/expiry-list.php` | `admin/page-header.php` (en-tête, fil d'Ariane), `admin/page-left.php` (menu), liens PEAR Pager, `admin/page-footer.php` | administrateur (id 1), sinon redirection vers `index.php` | liste, vide (« No records. ») ; ni message de succès après suppression, ni erreur, ni chargement | `admin/expiry-list.php:60-120` |
| `/admin/expiry-create.php` | `admin/expiry-create.php` | `admin/page-header.php`, `admin/page-left.php`, formulaire `#form_expiry_create`, `admin/page-footer.php` | administrateur (id 1), sinon redirection vers `index.php` | défaut, erreurs (`ul.errors`), succès (`p.success`) | `admin/expiry-create.php:50-95` |
| `/admin/expiry-edit.php` | `admin/expiry-edit.php` | `admin/page-header.php`, `admin/page-left.php`, formulaire `#form_expiry_edit` (recherche par Id ou édition), `admin/page-footer.php` | administrateur (id 1), sinon redirection vers `index.php` | recherche par identifiant, édition, erreurs (`ul.errors`), succès (`p.success`) ; pas d'état vide propre | `admin/expiry-edit.php:68-129` |

### Écrans et états

| Écran | État | Feature | Comment l'atteindre | Ce qui l'atteste | Règle | Source |
|---|---|---|---|---|---|---|
| `duree-liste` | `defaut` | `02_expiry_list` | Se connecter à l'administration puis ouvrir la liste des durées | Le tableau aux colonnes « Id », « Name », « Period (days) », « Operations » ; chaque ligne porte Edit, Delete, Up, Down | R3 | `admin/expiry-list.php:74-106` |
| `duree-liste` | `vide` | `02_expiry_list` | Ouvrir la liste quand aucune durée n'existe (à fournir : supposerait de supprimer toutes les durées de la base de test) | « No records. » | R3 | `admin/expiry-list.php:85` |
| `duree-liste` | `acces-refuse` | `02_expiry_list` | Ouvrir la liste des durées sans être connecté | Le formulaire de connexion de l'administration (« Login », lien « Lost password ») remplace la liste | R1 | `admin/expiry-list.php:15-18`, `admin/index.php:55-86` |
| `duree-liste` | `tri-sans-effet` | `06_expiry_reorder` | Cliquer « Down » sur la première durée | La liste se réaffiche dans le même ordre | D2 | `admin/expiry-list.php:35-47` |
| `duree-creation` | `defaut` | `03_expiry_create` | Ouvrir l'écran de création | Champs Name et Period, notes « Required » et « Required, the length of period in days. », bouton « Create » | R5 | `admin/expiry-create.php:76-87` |
| `duree-creation` | `vide-soumis` | `03_expiry_create` | Soumettre le formulaire vide | « The name field is required. » et « Invalid or no period given. » | R5 | `admin/expiry-create.php:31-38` |
| `duree-creation` | `nom-invalide` | `03_expiry_create` | Saisir un nom avec un tiret (« 1-week ») et 7 jours | « Invalid name. » | R5 | `admin/expiry-create.php:27-30` |
| `duree-creation` | `periode-trop-longue` | `03_expiry_create` | Saisir un nom valide et 1000 jours | « The max. period is 999. » | R6 | `admin/expiry-create.php:39-42` |
| `duree-creation` | `succes` | `03_expiry_create` | Saisir un nom numérique (« 60 ») et 60 jours | « Expiry created succesfuly. » suivi de « ( id: N ) », N > 0 | R7 | `admin/expiry-create.php:72` |
| `duree-creation` | `faux-succes` | `03_expiry_create` | Saisir un nom avec des lettres (« Duree … ») et 14 jours | « Expiry created succesfuly. » suivi de « ( id: 0 ) » | D1 | `admin/include/db-expiry.php:51-59`, `admin/expiry-create.php:72` |
| `duree-edition` | `defaut` | `04_expiry_edit` | Cliquer « Edit » sur une durée de la liste | Titre « Edit Expiry ( id: N ) », champs pré-remplis, note « Required, in days », boutons « Modify » et « Reset » | R8 | `admin/expiry-edit.php:80`, `admin/expiry-edit.php:103-121` |
| `duree-edition` | `inexistante` | `04_expiry_edit` | Ouvrir l'édition d'un identifiant inconnu | « Expiry not exist. » et un champ « Id » avec le bouton « Edit » | R8 | `admin/expiry-edit.php:25-28`, `admin/expiry-edit.php:94-101` |
| `duree-edition` | `sans-id` | `04_expiry_edit` | Ouvrir l'édition depuis l'entrée de menu « Edit », sans identifiant | Titre « Edit Expiry ( id: 0 ) », formulaire pré-rempli avec la première durée | D3 | `admin/expiry-edit.php:19-36`, `admin/expiry-edit.php:80` |
| `duree-edition` | `faux-succes-sans-id` | `04_expiry_edit` | Depuis l'état `sans-id`, cliquer « Modify » | « Expiry modified succesfuly. » alors que rien n'est enregistré | D3 | `admin/expiry-edit.php:58-62`, `admin/expiry-edit.php:90` |
| `duree-edition` | `nom-vide` | `04_expiry_edit` | Vider le nom d'une durée et cliquer « Modify » | « The name field is required ! » | R9 | `admin/expiry-edit.php:53-56` |
| `duree-edition` | `nom-invalide` | `04_expiry_edit` | Saisir un nom avec une apostrophe et cliquer « Modify » | « Invalid name! » | R9 | `admin/expiry-edit.php:48-51` |
| `duree-edition` | `succes` | `04_expiry_edit` | Cliquer « Modify » sur une durée existante sans rien changer | « Expiry modified succesfuly. » | R9 | `admin/expiry-edit.php:90` |

## Scénarios et règles d'acceptation

### `01_expiry_options` — Durées proposées aux annonces

**SC-01_expiry_options-01** — Choisir une durée au dépôt d'une annonce
- **Acteur** : `ACT-visitor` (aussi `ACT-member`, `ACT-admin`)
- **Déclencheur** : ouverture du formulaire de dépôt d'annonce
- **Préconditions** : au moins une durée enregistrée
- **Étapes** : le visiteur ouvre le dépôt ; la liste « Expiry » propose les durées dans l'ordre d'affichage ; il en choisit une et publie.
- **Résultat attendu** : l'annonce reçoit une date d'expiration égale à aujourd'hui plus le nombre de jours de la durée choisie.
- **Postconditions** : l'annonce stocke une date, pas la durée ; la table des durées n'est pas modifiée.
- **Variantes et erreurs** : sans durée, la liste ne propose que « Create Expiries first! » et la publication est refusée par « Please enter the expiry ».
- **Source** : `templates/ad-placement.php:39`, `templates/forms/ad-placement-form.php:41-48`, `ad-placement.php:110-113`, `ad-placement.php:157`

- `RA-01_expiry_options-01` — Étant donné des durées enregistrées, quand un visiteur ouvre le dépôt d'annonce, alors la liste « Expiry » propose une option par durée, libellée par son nom, dans l'ordre d'affichage croissant — *observé*
- `RA-01_expiry_options-02` — Étant donné aucune durée enregistrée, quand un visiteur ouvre le dépôt et publie, alors la liste ne propose que « Create Expiries first! » et la publication est refusée avec « Please enter the expiry » — *observé*
- `RA-01_expiry_options-03` — Étant donné une annonce publiée avec la durée « 1 week » (7 jours), quand l'administrateur modifie ou supprime ensuite cette durée, alors la date d'expiration de l'annonce ne change pas — *observé*
- `RA-01_expiry_options-04` — Étant donné une durée dont le nombre de jours a été mis à 0 ou à une valeur négative par la modification (D4), quand un visiteur la choisit au dépôt, alors la publication est refusée avec « Please enter the expiry » bien que la durée soit proposée — *à confirmer*

**SC-01_expiry_options-02** — Choisir une durée de prolongation
- **Acteur** : `ACT-ad-link-holder` (aussi `ACT-admin` depuis l'édition d'annonce)
- **Déclencheur** : ouverture du lien de prolongation reçu par e-mail
- **Préconditions** : annonce active, code valide, au moins une durée enregistrée
- **Étapes** : le détenteur du lien ouvre la prolongation ; la liste « Extension » propose les mêmes durées ; il en choisit une et valide.
- **Résultat attendu** : la date d'expiration de l'annonce est repoussée du nombre de jours de la durée choisie.
- **Postconditions** : seule l'annonce change.
- **Variantes et erreurs** : sans durée, option unique « Create Expiries first! » et refus « Please enter extension. ».
- **Source** : `templates/ad-extension.php:29`, `templates/forms/ad-extension-form.php:25-32`, `ad-extension.php:24-36`, `admin/include/db-ad.php:171`

- `RA-01_expiry_options-05` — Étant donné des durées enregistrées, quand le détenteur du lien ouvre la prolongation d'une annonce, alors la liste « Extension » propose les mêmes durées que le dépôt, dans le même ordre — *observé*

### `02_expiry_list` — Liste d'administration des durées

**SC-02_expiry_list-01** — Consulter les durées
- **Acteur** : `ACT-admin`
- **Déclencheur** : menu « Expiry » → « List » de l'administration
- **Préconditions** : connecté en administrateur (compte n° 1)
- **Étapes** : l'administrateur ouvre la liste ; elle affiche 10 durées par page dans l'ordre d'affichage ; il navigue entre les pages.
- **Résultat attendu** : un tableau Id / Name / Period (days) / Operations, avec Edit, Delete, Up, Down par ligne.
- **Postconditions** : aucune.
- **Variantes et erreurs** : table vide → « No records. » ; non-administrateur → renvoyé à la connexion de l'administration.
- **Source** : `admin/expiry-list.php:15-18`, `admin/expiry-list.php:51-110`

- `RA-02_expiry_list-01` — Étant donné des durées enregistrées, quand l'administrateur ouvre la liste, alors chaque durée apparaît avec son identifiant, son nom, son nombre de jours et les actions Edit, Delete, Up, Down, dans l'ordre d'affichage — *observé*
- `RA-02_expiry_list-02` — Étant donné plus de 10 durées, quand l'administrateur ouvre la liste, alors seules 10 durées s'affichent et des liens de pagination apparaissent au-dessus et au-dessous du tableau — *observé*
- `RA-02_expiry_list-03` — Étant donné aucune durée enregistrée, quand l'administrateur ouvre la liste, alors le tableau affiche « No records. » — *observé*
- `RA-02_expiry_list-04` — Étant donné un visiteur non connecté, quand il ouvre la liste des durées, alors il est redirigé vers la connexion de l'administration sans voir la liste — *observé*
- `RA-02_expiry_list-05` — Étant donné un membre connecté autre que le compte n° 1, quand il ouvre la liste des durées, alors il est redirigé vers l'accueil de l'administration sans voir la liste — *observé*

### `03_expiry_create` — Création d'une durée

**SC-03_expiry_create-01** — Créer une durée
- **Acteur** : `ACT-admin`
- **Déclencheur** : menu « Expiry » → « Create », puis bouton « Create »
- **Préconditions** : connecté en administrateur
- **Étapes** : l'administrateur saisit un nom et un nombre de jours, puis soumet.
- **Résultat attendu** : « Expiry created succesfuly. ( id: N ) », avec un lien vers l'édition de la durée.
- **Postconditions** : une ligne de plus dans `expiry`, placée en dernier dans l'ordre d'affichage, proposée aux formulaires d'annonce.
- **Variantes et erreurs** : messages de validation (voir « Règles de validation ») ; nom non numérique → faux succès (SC-03_expiry_create-02).
- **Source** : `admin/expiry-create.php:19-73`, `admin/include/db-expiry.php:47-70`

- `RA-03_expiry_create-01` — Étant donné l'administrateur connecté, quand il crée la durée « 30 » de 30 jours, alors « Expiry created succesfuly. » s'affiche avec un identifiant non nul et la durée apparaît en dernière position de la liste — *observé*
- `RA-03_expiry_create-02` — Étant donné l'écran de création, quand l'administrateur soumet le formulaire vide, alors « The name field is required. » et « Invalid or no period given. » s'affichent ensemble et rien n'est créé — *observé*
- `RA-03_expiry_create-03` — Étant donné l'écran de création, quand le nom contient un caractère autre que lettre, chiffre, souligné ou espace, ou dépasse 20 caractères, alors « Invalid name. » s'affiche et rien n'est créé — *observé*
- `RA-03_expiry_create-04` — Étant donné l'écran de création, quand le nombre de jours est absent, nul, négatif ou non numérique, alors « Invalid or no period given. » s'affiche et rien n'est créé — *observé*
- `RA-03_expiry_create-05` — Étant donné l'écran de création, quand le nombre de jours dépasse 999, alors « The max. period is 999. » s'affiche et rien n'est créé — *observé*
- `RA-03_expiry_create-07` — Étant donné une soumission refusée, quand la page se réaffiche, alors les champs Name et Period reprennent les valeurs saisies — *observé*
- `RA-03_expiry_create-08` — Étant donné un visiteur ou un membre autre que le compte n° 1, quand il ouvre ou soumet l'écran de création, alors il est redirigé vers l'accueil de l'administration et rien n'est créé — *observé*

**SC-03_expiry_create-02** — Créer une durée au nom littéral
- **Acteur** : `ACT-admin`
- **Déclencheur** : bouton « Create »
- **Préconditions** : connecté en administrateur
- **Étapes** : l'administrateur saisit « 2 weeks » et 14 jours, puis soumet.
- **Résultat attendu** (tel que le code le fait) : « Expiry created succesfuly. ( id: 0 ) ».
- **Postconditions** : aucune ligne créée ; la durée n'apparaît ni dans la liste ni au dépôt.
- **Variantes et erreurs** : aucun message d'erreur.
- **Source** : `admin/include/db-expiry.php:51-59`, `admin/include/db.php:131`, `admin/expiry-create.php:72`

- `RA-03_expiry_create-06` — Étant donné l'administrateur connecté, quand il crée une durée dont le nom contient des lettres (« 2 weeks »), alors la page annonce « Expiry created succesfuly. ( id: 0 ) » mais aucune durée n'est enregistrée (D1) — *à confirmer*

### `04_expiry_edit` — Modification d'une durée

**SC-04_expiry_edit-01** — Modifier une durée
- **Acteur** : `ACT-admin`
- **Déclencheur** : lien « Edit » d'une ligne de la liste, puis bouton « Modify »
- **Préconditions** : connecté en administrateur ; la durée existe
- **Étapes** : l'administrateur ouvre l'édition (« Edit Expiry ( id: N ) »), change le nom et/ou le nombre de jours, puis soumet.
- **Résultat attendu** : « Expiry modified succesfuly. », les nouvelles valeurs restent affichées.
- **Postconditions** : la ligne `expiry` est mise à jour ; les annonces existantes ne changent pas.
- **Variantes et erreurs** : identifiant inconnu → « Expiry not exist. » ; nom vide → « The name field is required ! » ; nom invalide → « Invalid name! » ; Reset → valeurs enregistrées réaffichées.
- **Source** : `admin/expiry-edit.php:19-121`, `admin/include/db-table.php:170-189`

- `RA-04_expiry_edit-01` — Étant donné la durée n° 1 « 1 week », quand l'administrateur la renomme « 1 week » avec 7 jours et clique « Modify », alors « Expiry modified succesfuly. » s'affiche et la durée porte ces valeurs en base — *observé*
- `RA-04_expiry_edit-02` — Étant donné un identifiant de durée inexistant, quand l'administrateur ouvre son édition, alors « Expiry not exist. » s'affiche avec un champ « Id » et le bouton « Edit » — *observé*
- `RA-04_expiry_edit-03` — Étant donné l'édition d'une durée, quand l'administrateur vide le nom et clique « Modify », alors « The name field is required ! » s'affiche et rien n'est enregistré — *observé*
- `RA-04_expiry_edit-04` — Étant donné l'édition d'une durée, quand le nom contient un caractère autre que lettre, chiffre, souligné, tiret ou espace, alors « Invalid name! » s'affiche et rien n'est enregistré — *observé*
- `RA-04_expiry_edit-05` — Étant donné l'édition d'une durée, quand l'administrateur saisit 0, une valeur négative, plus de 999 ou un texte comme nombre de jours, alors la modification est acceptée et enregistrée (0 pour un texte), sans le contrôle appliqué à la création (D4) — *à confirmer*
- `RA-04_expiry_edit-06` — Étant donné l'édition d'une durée, quand l'administrateur saisit un nom de plus de 20 caractères ou avec un tiret, alors la modification est acceptée, le nom long étant tronqué à 20 caractères en base (D5) — *à confirmer*
- `RA-04_expiry_edit-08` — Étant donné une saisie en cours, quand l'administrateur clique « Reset » et confirme, alors le formulaire réaffiche les valeurs enregistrées, sans message — *observé*
- `RA-04_expiry_edit-09` — Étant donné un visiteur ou un membre autre que le compte n° 1, quand il ouvre ou soumet l'écran d'édition, alors il est redirigé vers l'accueil de l'administration et rien n'est modifié — *observé*

**SC-04_expiry_edit-02** — Ouvrir l'édition sans identifiant
- **Acteur** : `ACT-admin`
- **Déclencheur** : entrée de menu « Expiry » → « Edit » (`expiry-edit.php` sans paramètre)
- **Préconditions** : connecté en administrateur ; au moins une durée
- **Étapes** : l'administrateur ouvre l'édition sans identifiant ; le formulaire montre la première durée ; il clique « Modify ».
- **Résultat attendu** (tel que le code le fait) : titre « Edit Expiry ( id: 0 ) », puis « Expiry modified succesfuly. ».
- **Postconditions** : aucune ligne modifiée (`UPDATE … WHERE id=0`).
- **Variantes et erreurs** : table vide → champ « Id » de recherche, sans message.
- **Source** : `admin/expiry-edit.php:19-36`, `admin/include/db-table.php:92-101`, `admin/expiry-edit.php:58-62`

- `RA-04_expiry_edit-07` — Étant donné l'édition ouverte sans identifiant, quand l'administrateur modifie la durée affichée et clique « Modify », alors « Expiry modified succesfuly. » s'affiche mais aucune durée n'est modifiée en base (D3) — *à confirmer*

### `05_expiry_delete` — Suppression d'une durée

**SC-05_expiry_delete-01** — Supprimer une durée
- **Acteur** : `ACT-admin`
- **Déclencheur** : lien « Delete » d'une ligne de la liste
- **Préconditions** : connecté en administrateur
- **Étapes** : l'administrateur clique « Delete », confirme « Are you sure to delete? » ; la liste se réaffiche.
- **Résultat attendu** : la durée a disparu de la liste, sans message.
- **Postconditions** : une ligne de moins dans `expiry` ; la durée n'est plus proposée aux annonces ; les annonces déjà publiées gardent leur date.
- **Variantes et erreurs** : refus de la confirmation → rien ; identifiant inconnu → rien, sans message.
- **Source** : `admin/expiry-list.php:20-25`, `admin/expiry-list.php:96`

- `RA-05_expiry_delete-01` — Étant donné la liste des durées, quand l'administrateur clique « Delete » sur une durée et confirme, alors la liste se réaffiche sans cette durée et sans message — *observé*
- `RA-05_expiry_delete-02` — Étant donné la liste des durées, quand l'administrateur clique « Delete » puis annule la confirmation, alors rien n'est supprimé — *observé*
- `RA-05_expiry_delete-03` — Étant donné un identifiant inexistant ou non positif, quand la suppression est demandée, alors la liste s'affiche inchangée, sans message — *observé*
- `RA-05_expiry_delete-04` — Étant donné une seule durée enregistrée, quand l'administrateur la supprime, alors la suppression est acceptée et plus aucune annonce ne peut être déposée (« Please enter the expiry ») — *observé*
- `RA-05_expiry_delete-05` — Étant donné un administrateur connecté, quand il suit un simple lien `expiry-list.php?d=<id>` venu d'ailleurs, alors la durée est supprimée sans jeton ni confirmation côté serveur (D7) — *à confirmer*
- `RA-05_expiry_delete-06` — Étant donné un visiteur ou un membre autre que le compte n° 1, quand il appelle la suppression, alors il est redirigé et rien n'est supprimé — *observé*

### `06_expiry_reorder` — Réordonnancement des durées

**SC-06_expiry_reorder-01** — Changer l'ordre d'affichage
- **Acteur** : `ACT-admin`
- **Déclencheur** : lien « Up » ou « Down » d'une ligne de la liste
- **Préconditions** : connecté en administrateur ; au moins deux durées
- **Étapes** : l'administrateur clique « Down » sur la première durée ; la liste se réaffiche.
- **Résultat attendu** (tel que le code le fait) : l'ordre est inchangé, sans message.
- **Postconditions** : aucune modification de `expiry.order`.
- **Variantes et erreurs** : aucune.
- **Source** : `admin/expiry-list.php:27-48`

- `RA-06_expiry_reorder-01` — Étant donné deux durées, quand l'administrateur clique « Down » sur la première ou « Up » sur la seconde, alors l'ordre d'affichage ne change pas, sans message, alors que l'écran prévoit de les permuter (D2) — *à confirmer*
- `RA-06_expiry_reorder-02` — Étant donné la première durée de la liste, quand l'administrateur clique « Up », alors rien ne change — *observé*
- `RA-06_expiry_reorder-03` — Étant donné un visiteur ou un membre autre que le compte n° 1, quand il appelle le réordonnancement, alors il est redirigé et rien ne change — *observé*

### Synthèse

| Feature | Scénarios | Règles | Dont à confirmer |
|---|---|---|---|
| `01_expiry_options` | 2 | 5 | 1 |
| `02_expiry_list` | 1 | 5 | 0 |
| `03_expiry_create` | 2 | 8 | 1 |
| `04_expiry_edit` | 2 | 9 | 3 |
| `05_expiry_delete` | 1 | 6 | 1 |
| `06_expiry_reorder` | 1 | 3 | 1 |
| **Total** | 9 | 36 | 7 |

## Effets de bord et entrées-sorties

### Lectures en base

| Table | Opération | Déclencheur | Source |
|---|---|---|---|
| `expiry` | ``SELECT id, name, period FROM expiry WHERE 1=1 ORDER BY `order` `` | Affichage des formulaires de dépôt, de prolongation et d'administration des annonces | `admin/include/db-table.php:125-130`, `templates/ad-placement.php:39`, `templates/ad-extension.php:29`, `admin/ad-create.php:135`, `admin/ad-edit.php:143` |
| `expiry` | `SELECT COUNT(id) FROM expiry WHERE 1=1` | Affichage de la liste d'administration | `admin/expiry-list.php:51`, `admin/include/db-table.php:154-156` |
| `expiry` | ``SELECT id, name, period FROM expiry WHERE 1=1 ORDER BY `order` LIMIT <offset>, 10`` | Affichage d'une page de la liste | `admin/expiry-list.php:58` |
| `expiry` | ``SELECT id, name, period FROM expiry WHERE 1=1 AND id='<id>' ORDER BY `order` LIMIT 1`` (sans filtre `id` si ≤ 0) | Ouverture et relecture de l'édition | `admin/expiry-edit.php:21`, `admin/expiry-edit.php:64`, `admin/include/db-table.php:92-101` |
| `expiry` | `SELECT last_insert_id()` puis ``SELECT MAX(`order`) FROM expiry`` | Création | `admin/include/db-expiry.php:56-64` |
| `expiry` | ``SELECT id, `order` FROM expiry WHERE id='<o>'`` puis voisine ``WHERE `order` < ou > … ORDER BY `order` DESC/ASC LIMIT 1`` | Clic Up / Down (résultat illisible, D2) | `admin/expiry-list.php:33-40` |
| base entière | `SHOW TABLES` (entrée de menu « Expiry ») | Chaque page d'administration | `admin/include/db-user.php:70-78` |

### Écritures en base

| Table | Opération | Conditions | Source |
|---|---|---|---|
| `expiry` | `INSERT INTO expiry (id, name, period) VALUES ('', <nom non entouré d'apostrophes>, <jours>)` | Création valide ; échoue si le nom n'est pas numérique (D1) | `admin/include/db-expiry.php:51-54` |
| `expiry` | ``UPDATE expiry SET `order`='<max+1>' WHERE id='<dernier id>'`` | Après chaque tentative de création valide, même échouée (id 0) | `admin/include/db-expiry.php:66-67` |
| `expiry` | `UPDATE expiry SET name='<nom>', period='<jours>' WHERE id=<id>` | Modification valide ; `WHERE id=0` sans effet si l'édition est ouverte sans identifiant (D3) | `admin/expiry-edit.php:58-62`, `admin/include/db-table.php:170-189` |
| `expiry` | `DELETE FROM expiry WHERE 1=1 AND id='<d>' LIMIT 1` | `d` > 0, administrateur | `admin/expiry-list.php:20-25`, `admin/include/db-table.php:242-245` |
| `expiry` | Deux ``UPDATE expiry SET `order`=…`` permutant deux durées | Jamais atteints : la condition `mysql_num_rows(...) == 1` est toujours fausse (D2) | `admin/expiry-list.php:41-46` |

### Événements émis

Aucun : le module n'émet ni e-mail, ni message, ni journal (`admin/expiry-list.php`, `admin/expiry-create.php`, `admin/expiry-edit.php` n'appellent ni `mail()` ni aucune écriture de fichier).

### Appels externes

Aucun : seules des requêtes MySQL sur la connexion commune (`admin/include/db.php:125-134`).

### Effets induits sur d'autres modules

| Module | Effet | Source |
|---|---|---|
| `11_ads` | Les formulaires de dépôt, de prolongation et d'administration des annonces proposent les durées du module, dans leur ordre, avec le nombre de jours pour valeur ; table vide → dépôt impossible. La prolongation de l'édition d'annonce en administration y ajoute en tête une option fixe « 0 » (valeur 0), toujours présente. | `templates/forms/ad-placement-form.php:41-48`, `templates/forms/ad-extension-form.php:25-32`, `admin/ad-create.php:186-191`, `admin/ad-edit.php:218-226`, `admin/ad-edit.php:219` |
| `11_ads` | Le nombre de jours choisi sert à calculer la date d'expiration stockée dans `ad.expiry` ; aucune référence à `expiry.id` n'est conservée, donc modifier ou supprimer une durée n'a aucun effet sur les annonces existantes. | `ad-placement.php:157`, `admin/ad-create.php:121`, `admin/include/db-ad.php:171` |
| `07_layout` (transverse) | La table `expiry` fait apparaître le groupe « Expiry » (List, Edit, Create) dans le menu d'administration, et le titre « Expiry » des écrans vient du nom de fichier. | `admin/include/db-user.php:75-78`, `admin/include/common.php:55-63` |

## Historique des révisions

| Révision | Date | Ajouts | Corrections |
|---|---|---|---|
| 1 | 2026-11-24 | Première analyse : 6 features (`01_expiry_options` à `06_expiry_reorder`), 6 flux, 14 règles, 9 défauts (D1-D9), 7 endpoints, 3 routes, 17 états d'écran, 9 scénarios, 36 règles d'acceptation. | Relecture : flux « Lecture des durées » étape 3, R13 et Effets induits (`11_ads`) — ancienne valeur « même liste » pour `admin/ad-edit.php:218-226` (option unique « Create Expiries first! ») ; corrigé : option fixe « 0 » de valeur 0 toujours en tête de la liste `extend` (`admin/ad-edit.php:219`), deux options de valeur 0 sur table vide (`admin/ad-edit.php:221`). R14 — ancienne valeur « ou date actuelle + n jours à la prolongation » ; corrigé : « date d'expiration actuelle + n jours » (`admin/include/db-ad.php:171`). Test `duree-liste/acces-refuse` : portée `#content` → `#content, #form_login`. Tests ajoutés : T40-T41 (option fixe « 0 », R13). ; correction ciblée de la session : flux « Lecture des durées » étape 4 — ancienne valeur « refuse une valeur < 1 » sans distinction ; corrigé : refus au dépôt et à la prolongation publique, aucun contrôle en édition d'annonce par l'administration (`admin/ad-edit.php:55`, `:132`). Relecture indépendante : 119 relus, 4 corrigés, 0 à confirmer ; tests : 57 prouvés, 0 contredits, 0 non testés ; inventaire : 2 oublis ajoutés, 0 écartés ; Relecture métier du 2026-11-24 : RA-05_expiry_delete-04 : voulu (passe *observé*) ; règles liées à un défaut (7) confirmées comme défauts |
