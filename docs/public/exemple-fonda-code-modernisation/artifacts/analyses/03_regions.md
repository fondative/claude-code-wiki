# Analyse du module 03_regions — Régions

## Table des matières

- [Périmètre et fichiers](#périmètre-et-fichiers)
- [Fonctionnalités](#fonctionnalités)
- [Flux d'exécution interne](#flux-dexécution-interne)
  - [Liste d'administration et navigation dans l'arborescence](#liste-dadministration-et-navigation-dans-larborescence)
  - [Création d'une région et génération du slug](#création-dune-région-et-génération-du-slug)
  - [Modification d'une région](#modification-dune-région)
  - [Réordonnancement Up / Down](#réordonnancement-up--down)
  - [Suppression d'une région](#suppression-dune-région)
  - [Page publique des régions](#page-publique-des-régions)
  - [Sélecteur de région des formulaires](#sélecteur-de-région-des-formulaires)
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
| `admin/include/db-region.php` | Classe `Region` : table `region`, colonnes `name,slug,parent`, tri par défaut `ORDER BY \`order\`` ; toute la logique vient de `TreeTable`. |
| `admin/include/db-tree-table.php` | Classe `TreeTable` (transverse `03_db_access`) : création en fin de fratrie, lecture plate avec nombre d'enfants, lecture en arbre à deux niveaux, mise à jour avec changement de parent, échange d'ordre. |
| `admin/include/db-table.php` | Classe `Table` (transverse `03_db_access`) : `get_one`, `count`, `delete` utilisés tels quels par `Region`. |
| `admin/region-list.php` | Écran d'administration : liste paginée des régions d'un parent, suppression et déplacement Up/Down par lien GET, navigation vers les sous-régions. |
| `admin/region-create.php` | Écran d'administration : formulaire de création (parent, nom, slug) et génération du slug à partir du nom. |
| `admin/region-edit.php` | Écran d'administration : recherche par identifiant, modification du nom, du slug et — pour une sous-région — du parent. |
| `region-list.php` | Point d'entrée public de la page des régions. |
| `templates/region-list.php` | Gabarit public : régions racines par blocs de trois, chacune suivie de ses sous-régions, en liens vers la liste d'annonces filtrée. Sur l'environnement fourni, aucune sous-région ne lui parvient (D13). |
| `templates/parts/select-region.php` | Liste déroulante des régions incluse par les formulaires de dépôt, de modification d'annonce et de profil membre. |
| `admin/include/common.php` | Chargement de l'arbre `$regions` à chaque page (`:41`), fil d'Ariane et nom de groupe « Region » (`:53-67`), `slug()` (`:139-151`), `build_query_string()` (`:203-218`). |
| `db-install.sql` | Schéma de la table `region` (`:128-135`), sans index unique ni clé étrangère. |
| `db-sample.sql` | Jeu d'exemple : `Dummy City` (racine, id 1) et `Sub City` (sous-région de 1, id 2) (`:68-70`). |

## Fonctionnalités

Ordonnées du plus indépendant au plus dépendant : la création alimente la liste d'administration, d'où partent modification, déplacement et suppression ; la page publique et le sélecteur ne font que lire l'arbre.

| ID | Nom | Description |
|---|---|---|
| `01_region_create` | Création d'une région | L'administrateur crée une région racine ou une sous-région, avec un slug saisi ou généré à partir du nom. |
| `02_admin_region_list` | Liste d'administration des régions | L'administrateur parcourt les régions d'un niveau, page par page, et descend dans les sous-régions d'une racine. |
| `03_region_edit` | Modification d'une région | L'administrateur change le nom et le slug d'une région, et le rattachement d'une sous-région à une autre racine. |
| `04_region_reorder` | Réordonnancement des régions | L'administrateur monte ou descend une région d'un cran parmi les régions de même parent. |
| `05_region_delete` | Suppression d'une région | L'administrateur supprime une région depuis la liste, après une confirmation du navigateur. |
| `06_public_region_list` | Page publique des régions | Tout internaute voit l'arbre des régions, chaque région menant à la liste des annonces de cette région. |
| `07_region_selector` | Sélecteur de région des formulaires | Les formulaires de dépôt, de modification d'annonce et de profil proposent l'arbre des régions dans une liste déroulante, avec une présélection. |

## Flux d'exécution interne

Toutes les pages commencent par `admin/include/common.php`, qui ouvre la base et charge l'arbre complet des régions dans la variable globale `$regions` par `Region::get_tree()` (`admin/include/common.php:41`). Les trois écrans d'administration appliquent ensuite la garde « utilisateur connecté d'identifiant 1 », sinon redirection vers `index.php` (`admin/region-list.php:15-18`, `admin/region-create.php:14-17`, `admin/region-edit.php:14-17`).

### Liste d'administration et navigation dans l'arborescence

1. `parent` est lu dans `$_GET` et converti en entier, 0 par défaut : la liste montre les racines (`admin/region-list.php:20`).
2. Si `d` est présent et positif, `Region::delete($d)` (voir « Suppression ») (`admin/region-list.php:22-27`).
3. Si `o` est présent, `r` est ramené à 0 ou 1 et `Region::set_order($o, $parent, $r)` est appelé (voir « Réordonnancement ») (`admin/region-list.php:29-34`).
4. `Region::count(['parent' => $parent])` donne le total ; un pager PEAR « Sliding » de 10 lignes par page utilise la variable d'URL `pageID<parent>` et exclut `o`, `r`, `d`, `t`, `e` de ses liens (`admin/region-list.php:36-41`).
5. `Region::get_all(['r.parent' => $parent], '', '<offset>, 10')` lit les lignes avec, pour chacune, le nombre de ses enfants (`childcount`) (`admin/region-list.php:43`, `admin/include/db-tree-table.php:75-80`).
6. Rendu : liens du pager en tête si plus de 10 lignes, « No records. » si le total est nul, puis une ligne par région — `Id`, `Name`, liens `Edit`, `Delete` (confirmation JavaScript), `Up`, `Down`, et `Subcategories(<n>)` pour une racine seulement ; sous une racine, un lien `Up` remonte à la liste des racines (`admin/region-list.php:55-96`).
7. Tous les liens d'action sont construits par `build_query_string()`, qui **repart de `$_GET`** et n'y retire que les clés valant -1 (`admin/include/common.php:203-218`) : les paramètres `o`, `r`, `d` de l'action précédente restent dans les liens suivants (D4).

### Création d'une région et génération du slug

1. Bouton `Create` (`region_create`) : `parent` converti en entier, `name` et `slug` débarrassés des espaces de bord (`admin/region-create.php:19-23`).
2. Contrôles cumulés : nom invalide, nom vide, slug invalide, slug vide ; chaque échec ajoute son message à `$errors` (`admin/region-create.php:28-46`).
3. Si tout passe, `Region::create(['name', 'slug'], $parent)` (`admin/region-create.php:48-51`) : `INSERT` avec `parent` en entier et les valeurs échappées, lecture de `last_insert_id()`, lecture du `MAX(order)` de la fratrie, puis `UPDATE` de l'ordre à `max + 1` — quatre requêtes sans transaction (`admin/include/db-tree-table.php:22-51`).
4. Bouton `Generate` (`region_slug_generate`) : si le nom est vide ou invalide → « Invalid name! » ; sinon `slug($name)` remplit le champ slug, sans rien enregistrer (`admin/region-create.php:54-69`). Après une génération réussie, `$success` vaut `false` et `$errors` est vide : une liste `<ul class='errors'></ul>` vide est rendue au-dessus du formulaire (`admin/region-create.php:59-60`, `:90-94`). Avec un nom vide ou invalide, `$p_slug` n'est pas posé : le slug déjà saisi est perdu au réaffichage (`admin/region-create.php:62-67`, `:113`). `slug()` remplace l'apostrophe par un espace, translittère en ASCII par `iconv`, retire tout caractère hors `[a-zA-Z0-9/_|+ -]`, passe en minuscules et réduit chaque suite de séparateurs à un `-` (`admin/include/common.php:139-151`).
5. La liste des parents possibles est relue : racines seulement (`Region::get_all(['parent' => 0])`), précédées de `None` (`admin/region-create.php:71`, `:101-104`).
6. Rendu : erreurs en liste `ul.errors`, ou message de succès « Region created succesfuly. » suivi de l'identifiant créé en lien vers son écran de modification (`admin/region-create.php:89-96`). Les valeurs saisies ne sont réaffichées qu'en cas d'échec (`admin/region-create.php:103`, `:108`, `:113`).

### Modification d'une région

1. `id` est lu dans `$_REQUEST` (GET ou POST), 0 par défaut ; `Region::get_one($id)` (`admin/region-edit.php:19-23`). `get_one()` n'ajoute le filtre `id` que si l'identifiant est positif : avec 0, il renvoie la **première région de la table** dans l'ordre `order` (`admin/include/db-table.php:92-101`) (D6).
2. Identifiant positif inconnu → erreur « Region not exist. » et formulaire de saisie d'un identifiant (`Id` + bouton `Edit`) (`admin/region-edit.php:25-28`, `:110-117`).
3. Région trouvée → valeurs de la base chargées, identifiant ajouté au fil d'Ariane (`admin/region-edit.php:30-37`).
4. Bouton `Reset` → le navigateur demande « Do you really want to reset the form? » (`admin/region-edit.php:143`) ; sur refus rien n'est envoyé, sur accord `$_POST` est vidé et la page se réaffiche avec les valeurs de la base (`admin/region-edit.php:39`).
5. Bouton `Modify` (`region_edit`) : mêmes contrôles que la création (`admin/region-edit.php:41-68`). Le parent n'est transmis à la mise à jour que si la région est déjà une sous-région **et** que le parent soumis est positif (`admin/region-edit.php:72-74`). `TreeTable::update()` lit le parent actuel ; si le parent change, la région prend l'ordre `MAX(order) + 1` de sa nouvelle fratrie (`admin/include/db-tree-table.php:147-187`). La région est relue et « Region modified succesfuly. » s'affiche (`admin/region-edit.php:76-78`, `:106`).
6. Le champ `Parent` n'est affiché que pour une sous-région et ne propose que les racines, sans `None` (`admin/region-edit.php:82`, `:123-129`).

### Réordonnancement Up / Down

1. Liens `Up` (`r=0`) et `Down` (`r=1`) de chaque ligne, avec `o=<id>` et un horodatage `t` (`admin/region-list.php:80-81`).
2. `set_order()` lit l'ordre de la région `o` **dans le parent courant**, puis la voisine immédiate : ordre strictement inférieur le plus grand pour `Up`, strictement supérieur le plus petit pour `Down` (`admin/include/db-tree-table.php:205-220`).
3. Si une voisine existe, les deux ordres sont échangés par deux `UPDATE` ; sinon rien (`admin/include/db-tree-table.php:222-231`).
4. Si `o` n'appartient pas au parent courant, la première lecture ne rend rien ; la seconde compare alors l'ordre à `''` et, pour `Down`, retient la première région du parent d'ordre positif, dont l'ordre est réécrit à `''` (0 en MySQL non strict) (`admin/include/db-tree-table.php:213-229`) (D5).

### Suppression d'une région

1. Lien `Delete` de chaque ligne, avec `d=<id>` et une boîte `confirm("Are you sure to delete?")` côté navigateur (`admin/region-list.php:79`).
2. `Region::delete($d)` exécute `DELETE FROM region WHERE id=<d> LIMIT 1` (`admin/region-list.php:22-27`, `admin/include/db-table.php:226-246`). Aucune vérification des sous-régions, des annonces ni des profils qui pointent vers cette région (D1, D2).

### Page publique des régions

1. `region-list.php` charge `common.php` (donc `$regions = Region::get_tree()`), marque la page courante `regions` et inclut le gabarit (`region-list.php:10-14`).
2. `get_tree()` lit les racines (`parent='0'`) triées par `order` (`admin/include/db-tree-table.php:124-126`), puis prépare la lecture des enfants directs de chacune (`:128`). La liaison `$db->bind_param('i', $id)` passe par `call_user_func_array(..., func_get_args())`, donc **par valeur** (`admin/include/db.php:155-158`) ; sous PHP 5.6 (`Dockerfile:1`), `mysqli_stmt::bind_param` exige des références : la liaison échoue, `execute()` renvoie `false` sans poser de résultat (`admin/include/db.php:169`), `$db->rs` reste le résultat des racines déjà entièrement lu, et la boucle de `:133` ne récupère rien. **Aucune clé `childs` n'est posée : l'arbre ne contient que les racines** (D13). Même sans ce défaut, un troisième niveau, ou une région dont le parent n'est pas une racine existante, ne serait jamais lu.
3. Le gabarit écrit « Create Regions first! » si l'arbre est vide, sinon une boîte par racine, trois par bloc, un filet entre les blocs ; chaque racine et chaque sous-région est un lien `ad-list.php?region=<slug>&pageID=0`, qui reprend les autres paramètres de la requête courante (`templates/region-list.php:9-42`).

### Sélecteur de région des formulaires

1. Inclus par `templates/forms/ad-placement-form.php:67`, `templates/forms/ad-modification-form.php:64` et `templates/forms/user-profile-form.php:47`, il parcourt `$regions` (`templates/parts/select-region.php:1-20`).
2. Arbre vide → une seule option « Create a Régió first! » (`templates/parts/select-region.php:3`).
3. Une option par racine, puis une par sous-région, préfixée d'un retrait et d'un tiret (`templates/parts/select-region.php:8`, `:15`). Sur l'environnement fourni, `$regions` ne porte aucune sous-région (D13) : seules les racines sont proposées ; `$region['childs']` est lu sans `isset` (`templates/parts/select-region.php:9`), d'où un avis « Undefined index » par racine, non affiché (`admin/include/config.php:5`).
4. Présélection : la valeur `$p_region` si la page l'a posée ; sinon, pour un membre connecté, la racine égale à la propriété de session `region` et la sous-région égale à la propriété `regio`, qui n'existe pas (`templates/parts/select-region.php:6-7`, `:13-14`, `admin/include/db-user.php:113`, `:163-166`) (D10) ; cette branche n'est aujourd'hui jamais atteinte, faute de sous-région dans l'arbre (D13).

## Règles du métier

### Règles métier implémentées

| # | Règle | Source |
|---|---|---|
| R1 | La gestion des régions est réservée à l'utilisateur connecté d'identifiant 1 ; tout autre visiteur ou membre est redirigé vers la connexion de l'administration avant tout traitement. | `admin/region-list.php:15-18`, `admin/region-create.php:14-17`, `admin/region-edit.php:14-17` |
| R2 | Les régions forment un arbre à deux niveaux : une racine a `parent = 0`, une sous-région a pour parent l'identifiant d'une racine. L'arbre chargé pour l'affichage public et les formulaires (`get_tree()`) ne lit, sur l'environnement fourni, que les racines : la lecture des sous-régions échoue (D13) ; seule la liste d'administration montre les sous-régions. | `admin/include/db-tree-table.php:118-137`, `admin/include/db.php:155-158`, `admin/include/db.php:169`, `admin/region-list.php:43` |
| R3 | Une région nouvelle se place en dernier parmi les régions de même parent (ordre = plus grand ordre de la fratrie + 1). | `admin/include/db-tree-table.php:42-48` |
| R4 | Les régions s'affichent partout dans l'ordre de leur colonne `order`, fratrie par fratrie. | `admin/include/db-region.php:34`, `admin/include/db-tree-table.php:124`, `admin/include/db-tree-table.php:128` |
| R5 | Le nom est obligatoire et ne contient que lettres, chiffres, soulignés, tirets et espaces ; ponctuation et apostrophe sont refusées. | `admin/region-create.php:28-36`, `admin/region-edit.php:50-58` |
| R6 | Le slug est obligatoire et ne contient que lettres ASCII, chiffres, soulignés et tirets. | `admin/region-create.php:38-46`, `admin/region-edit.php:60-68` |
| R7 | Le slug peut être généré à partir du nom : translittération ASCII, minuscules, séparateurs réduits à un tiret ; la génération n'enregistre rien et refuse un nom vide ou invalide. | `admin/region-create.php:54-69`, `admin/include/common.php:139-151` |
| R8 | Toutes les erreurs d'un formulaire sont affichées ensemble ; en cas d'échec les valeurs saisies sont reproposées, après une création réussie le formulaire est vidé. | `admin/region-create.php:89-96`, `admin/region-create.php:103-113` |
| R9 | À la création, le parent se choisit parmi les seules racines, ou `None` pour créer une racine. | `admin/region-create.php:71`, `admin/region-create.php:101-104` |
| R10 | À la modification, seule une sous-région peut changer de parent, et seulement vers une autre racine ; une racine reste racine et une sous-région ne peut pas redevenir racine — *à confirmer* : règle voulue ou limite de l'écran (RA-03_region_edit-02) ? | `admin/region-edit.php:74`, `admin/region-edit.php:123-129` |
| R11 | Une sous-région qui change de parent se place en dernier dans sa nouvelle fratrie. | `admin/include/db-tree-table.php:169-179` |
| R12 | `Reset` abandonne la saisie et réaffiche les valeurs enregistrées. | `admin/region-edit.php:39` |
| R13 | `Up` et `Down` échangent la place d'une région avec sa voisine immédiate de même parent ; sans voisine, rien ne change. | `admin/region-list.php:29-34`, `admin/include/db-tree-table.php:201-232` |
| R14 | La suppression retire une seule région, désignée par son identifiant, après confirmation dans le navigateur. | `admin/region-list.php:22-27`, `admin/region-list.php:79`, `admin/include/db-table.php:226-246` |
| R15 | La liste d'administration montre les régions d'un seul parent, 10 par page, avec pour chaque racine le nombre de ses sous-régions et un lien pour les afficher. | `admin/region-list.php:20`, `admin/region-list.php:36-43`, `admin/region-list.php:82` |
| R16 | La page publique montre toutes les racines, par blocs de trois ; le gabarit prévoit les sous-régions sous chaque racine (`:23-32`), mais elles ne lui parviennent jamais (D13) : seules les racines s'affichent ; chaque région affichée mène à la liste des annonces filtrée par son slug. | `templates/region-list.php:9-42`, `admin/include/db-tree-table.php:131-133` |
| R17 | Le sélecteur de région présélectionne la valeur déjà soumise, sinon la région du profil du membre connecté. | `templates/parts/select-region.php:6-7`, `templates/parts/select-region.php:13-14` |

### Cas limites

- **Arbre vide** : la page publique écrit « Create Regions first! » (`templates/region-list.php:9`), le sélecteur propose une option unique « Create a Régió first! » de valeur 0 (`templates/parts/select-region.php:3`), la liste d'administration écrit « No records. » (`admin/region-list.php:69`).
- **Racine sans sous-région** : la clé `childs` est absente de l'arbre — sur l'environnement fourni, pour toutes les racines (D13) ; le gabarit public la teste par `isset` (`templates/region-list.php:23`), le sélecteur la lit sans `isset` puis ne teste que `is_array` : un avis « Undefined index » par racine, non affiché (`admin/include/db-tree-table.php:133`, `templates/parts/select-region.php:9-10`, `admin/include/config.php:5`).
- **Écran de modification sans identifiant** : la première région de la table est chargée sous l'identifiant 0 (`admin/region-edit.php:19-37`, `admin/include/db-table.php:96`) (D6).
- **Up sur la première, Down sur la dernière** : aucune voisine, aucune écriture (`admin/include/db-tree-table.php:222`).
- **Paramètre `r` absent** : converti en 0, le lien agit comme `Up` (`admin/region-list.php:31-32`).
- **Nom ou slug de plus de 50 caractères** : aucune limite côté serveur ; la colonne `varchar(50)` tronque en MySQL non strict (`admin/region-create.php:22-23`, `db-install.sql:130-131`) (D9).
- **Région orpheline** (parent supprimé ou inexistant) : absente de la page publique, des sélecteurs et de la liste des racines ; visible seulement par `region-list.php?parent=<ancien parent>` (`admin/include/db-tree-table.php:124-134`, `admin/region-list.php:43`) (D1, D8).
- **Génération réussie** : une liste d'erreurs `ul.errors` vide est rendue, sans message de succès (`admin/region-create.php:59-60`, `:90-94`).
- **Génération refusée** : avec un nom vide ou invalide, le slug déjà saisi n'est pas réaffiché (`admin/region-create.php:62-67`, `:113`).
- **Translittération du slug** : `iconv(... 'ASCII//TRANSLIT')` dépend de la locale du serveur ; une lettre accentuée peut devenir `?` puis disparaître au lieu d'être translittérée (`admin/include/common.php:145-146`) — *à confirmer* sur l'application.
- **Noms affichés sans échappement** : la règle R5 interdit `<`, `>`, `'` et `"` dans un nom saisi par les formulaires, ce qui limite la portée de l'absence d'échappement (A7) pour ce module (`admin/region-list.php:75`, `templates/region-list.php:21`). Exception : après un échec de validation, le nom et le slug soumis sont réécrits tels quels dans `value='…'` des formulaires de création et de modification, apostrophe comprise (D14) (`admin/region-create.php:108`, `:113`, `admin/region-edit.php:132`, `:137`).

### Comportements conditionnels

- **Racine ou sous-région à la modification** : le champ `Parent` n'existe que pour une sous-région (`admin/region-edit.php:123-129`) ; le parent soumis n'est pris en compte que dans ce cas (`admin/region-edit.php:74`).
- **Liste d'administration au niveau racine ou sous une racine** : le lien `Subcategories(<n>)` n'apparaît que sur une racine (`admin/region-list.php:82`) ; le lien de remontée `Up` n'apparaît que sous une racine (`admin/region-list.php:92`).
- **Pager** : les liens de page s'affichent en tête seulement au-delà de 10 lignes (`admin/region-list.php:55`), et toujours en pied (vides s'il n'y a qu'une page) (`admin/region-list.php:96`).
- **Présélection du sélecteur** : valeur soumise (`$p_region` posée) prioritaire ; à défaut, profil du membre connecté ; un visiteur n'a aucune présélection, la première option s'affiche (`templates/parts/select-region.php:6-7`).

### Règles de validation

| Champ | Contrainte | Message exact | Source |
|---|---|---|---|
| `name` (création, modification) | non vide après `trim` | `The name field is required !` | `admin/region-create.php:33-36`, `admin/region-edit.php:55-58` |
| `name` (création, modification) | `^[\w- ]*$` (Unicode) | `Invalid name!` | `admin/region-create.php:28-31`, `admin/region-edit.php:50-53` |
| `slug` (création, modification) | non vide après `trim` | `The slug field is required !` | `admin/region-create.php:43-46`, `admin/region-edit.php:65-68` |
| `slug` (création, modification) | `^[a-zA-Z0-9_-]*$` | `Invalid slug!` | `admin/region-create.php:38-41`, `admin/region-edit.php:60-63` |
| `slug` | `maxlength='50'`, côté navigateur seulement | — | `admin/region-create.php:113`, `admin/region-edit.php:137` |
| `name` (génération du slug) | non vide et `^[\w- ]*$` | `Invalid name!` | `admin/region-create.php:62-64` |
| `parent` | converti en entier, aucune vérification d'existence ni de niveau | — | `admin/region-create.php:21`, `admin/region-edit.php:43` |
| `id` (modification) | entier ; positif et inconnu → refus | `Region not exist.` | `admin/region-edit.php:19`, `admin/region-edit.php:25-28` |

#### Défauts constatés

| # | Défaut | Criticité | Catégorie | Impact | Source |
|---|---|---|---|---|---|
| D1 | La suppression d'une racine laisse ses sous-régions en base avec un parent disparu : elles quittent la page publique, les sélecteurs et la liste des racines, et ne sont plus atteignables que par l'URL `region-list.php?parent=<ancien id>` (page publique et sélecteurs ne montrent déjà aucune sous-région, D13 : l'effet visible est la liste d'administration). | Élevée | Intégrité des données | Modéré | `admin/region-list.php:22-27`, `admin/include/db-table.php:242-245`, `admin/include/db-tree-table.php:124-134` |
| D2 | La suppression ne vérifie ni les annonces ni les profils qui pointent vers la région : ils gardent un identifiant disparu, l'annonce perd son libellé de région et n'est plus trouvée par la recherche régionale. | Élevée | Intégrité des données | Étendu | `admin/region-list.php:25`, `admin/include/db-ad.php:96-104`, `ad-list.php:83` |
| D3 | Suppression et déplacement s'exécutent par simple lien GET, sans jeton anti-CSRF ; seule une boîte de confirmation côté navigateur précède la suppression. | Élevée | Sécurité | Limité | `admin/region-list.php:22-34`, `admin/region-list.php:79-81` |
| D4 | Les liens de la liste d'administration reprennent toute la requête courante : après un `Up`, `Down` ou `Delete`, les liens `Edit`, `Delete`, `Up`, `Down` et `Subcategories` portent encore `o`, `r` ou `d`, et le clic suivant — ou un rafraîchissement — rejoue l'action précédente. | Élevée | Intégrité des données | Limité | `admin/region-list.php:78-82`, `admin/include/common.php:203-218` |
| D5 | Un déplacement `Down` demandé pour une région absente du parent courant (cas produit par D4 : `Down` puis `Subcategories` d'une autre racine) réécrit à 0 l'ordre de la première région de ce parent ; répété, il ramène toute la fratrie à 0 et `Up`/`Down` n'ont plus d'effet. | Élevée | Intégrité des données | Limité | `admin/include/db-tree-table.php:208-230`, `admin/region-list.php:82` |
| D6 | L'écran de modification ouvert sans identifiant (lien `Edit` du menu d'administration) affiche la première région de la table sous « ( id: 0 ) » ; la soumission met à jour l'identifiant 0, ne modifie rien et affiche « Region modified succesfuly. ». Aucune donnée n'est altérée : niveau Moyenne retenu. | Moyenne | Qualité | Limité | `admin/region-edit.php:19-37`, `admin/region-edit.php:76-78`, `admin/region-edit.php:106`, `admin/include/db-table.php:92-100`, `admin/include/db-user.php:78` |
| D7 | Aucune unicité du slug : deux régions peuvent porter le même slug, et la recherche par région, qui retient la première trouvée, n'atteint jamais les annonces de l'autre. | Moyenne | Intégrité des données | Modéré | `admin/region-create.php:38-50`, `admin/region-edit.php:60-76`, `db-install.sql:128-135`, `ad-list.php:83` |
| D8 | Le parent soumis n'est pas vérifié côté serveur : une requête forgée crée une région sous un parent inexistant ou sous une sous-région (troisième niveau invisible), ou rattache une sous-région à elle-même. | Moyenne | Intégrité des données | Limité | `admin/region-create.php:21`, `admin/region-create.php:50`, `admin/region-edit.php:43`, `admin/region-edit.php:74` |
| D9 | La longueur du nom et du slug n'est pas contrôlée côté serveur : au-delà de 50 caractères, la valeur est tronquée en silence par la colonne `varchar(50)` (MySQL non strict) et le succès est affiché. | Moyenne | Qualité | Limité | `admin/region-create.php:22-23`, `admin/region-edit.php:44-45`, `db-install.sql:130-131` |
| D10 | Le sélecteur présélectionne une sous-région d'après la propriété de session `regio`, qui n'existe pas (la session porte `region`) ; même coquille dans la modification d'annonce de l'administration. Aujourd'hui masqué par D13 (aucune option de sous-région) ; une fois les sous-régions chargées, un profil rattaché à une sous-région ne serait pas présélectionné et un enregistrement sans correction changerait la région du membre ou de l'annonce. | Moyenne | Intégrité des données | Modéré | `templates/parts/select-region.php:14`, `admin/include/db-user.php:113`, `admin/ad-edit.php:250` |
| D11 | Libellés hérités d'un autre écran ou d'une autre langue : lien « Subcategories(n) » dans la liste des régions, option « Create a Régió first! » dans le sélecteur, « succesfuly » dans les messages de succès. | Basse | Qualité | Limité | `admin/region-list.php:82`, `templates/parts/select-region.php:3`, `admin/region-create.php:95`, `admin/region-edit.php:106` |
| D12 | La création s'exécute en quatre requêtes sans transaction ni contrôle d'échec : deux créations simultanées peuvent recevoir le même ordre, et un échec de l'insertion affiche quand même le succès. | Basse | Intégrité des données | Limité | `admin/include/db-tree-table.php:34-48`, `admin/region-create.php:48-51` |
| D13 | `get_tree()` ne charge aucune sous-région : `db::bind_param()` transmet ses arguments par valeur à `mysqli_stmt::bind_param`, qui exige des références sous PHP 5.6 ; la liaison échoue, l'exécution aussi, et la boucle relit le résultat des racines déjà épuisé. Page publique, sélecteur des formulaires, recherche d'annonces et dépôt d'annonce de l'administration ne proposent que les racines : une annonce ou un membre ne peut être rattaché à une sous-région par les formulaires. | Élevée | Qualité | Étendu | `admin/include/db.php:155-158`, `admin/include/db.php:169`, `admin/include/db-tree-table.php:128-134`, `Dockerfile:1`, `templates/region-list.php:23`, `templates/parts/select-region.php:9-10`, `templates/forms/ad-search-form.php:39-41`, `admin/ad-create.php:212-217` |
| D14 | Après un échec de validation, le nom et le slug soumis sont réécrits sans échappement dans l'attribut `value='…'` des formulaires de création et de modification : une apostrophe ferme l'attribut et injecte du HTML ou du JavaScript (XSS réfléchi dans l'administration), déclenchable par un POST forgé puisqu'aucun jeton n'est demandé ; il faut une session administrateur ouverte, d'où Élevée et non Critique. | Élevée | Sécurité | Limité | `admin/region-create.php:108`, `admin/region-create.php:113`, `admin/region-edit.php:132`, `admin/region-edit.php:137`, `admin/region-edit.php:44-45` |
| D15 | L'écran de modification fige la hiérarchie : une région racine ne reçoit aucun champ Parent et une sous-région n'a pas d'option « None », si bien qu'aucune ne peut changer de niveau (R10) ; jugé limite de l'écran, non voulue, à la relecture métier du 2026-11-24. | Moyenne | Qualité | Limité | `admin/region-edit.php:74`, `admin/region-edit.php:123-129` |

## Interfaces exposées

### Endpoints HTTP

| Méthode & chemin | Paramètres attendus | Réponse | Erreurs | Middlewares traversés |
|---|---|---|---|---|
| `GET /region-list.php` | aucun ; tout paramètre de la requête est recopié dans les liens (`templates/region-list.php:19`) | 200, page HTML de l'arbre des régions | aucun | aucun (page publique) |
| `GET /admin/region-list.php` | `$_GET` : `parent` (entier, 0 par défaut), `pageID<parent>` (page), `d` (id à supprimer), `o` (id à déplacer) et `r` (0 = Up, 1 = Down), `t` (horodatage ignoré) (`admin/region-list.php:20-43`) | 200, tableau paginé ; suppression ou déplacement exécutés avant l'affichage | 302 vers `index.php` si non administrateur ; erreurs SQL ignorées | garde administrateur (`admin/region-list.php:15-18`) |
| `GET /admin/region-create.php` | aucun | 200, formulaire de création | 302 vers `index.php` si non administrateur | garde administrateur (`admin/region-create.php:14-17`) |
| `POST /admin/region-create.php` (`region_create`) | corps urlencodé : `parent` (entier), `name`, `slug` (`admin/region-create.php:19-23`) | 200, message de succès avec l'id créé, ou liste d'erreurs | 200 avec messages de validation ; 302 si non administrateur | garde administrateur, validation `admin/region-create.php:28-46` |
| `POST /admin/region-create.php` (`region_slug_generate`) | corps : `parent`, `name` (`admin/region-create.php:54-57`) | 200, formulaire avec le slug généré, rien n'est enregistré | 200 avec « Invalid name! » ; 302 si non administrateur | garde administrateur |
| `GET /admin/region-edit.php` | `$_GET` : `id` (entier ; 0 ou absent → première région de la table, D6) (`admin/region-edit.php:19-21`) | 200, formulaire pré-rempli, ou formulaire de saisie d'un id | 200 avec « Region not exist. » ; 302 si non administrateur | garde administrateur (`admin/region-edit.php:14-17`) |
| `POST /admin/region-edit.php` (`region_get`) | corps : `id` (`admin/region-edit.php:113-117`) | 200, formulaire de la région demandée | 200 avec « Region not exist. » ; 302 si non administrateur | garde administrateur |
| `POST /admin/region-edit.php` (`region_edit`) | corps : `id` (caché), `parent` (sous-région seulement), `name`, `slug` (`admin/region-edit.php:41-45`) | 200, « Region modified succesfuly. » | 200 avec messages de validation ; 302 si non administrateur | garde administrateur, validation `admin/region-edit.php:50-68` |
| `POST /admin/region-edit.php` (`reset`) | corps : `id`, champs ignorés (`admin/region-edit.php:39`) | 200, formulaire aux valeurs enregistrées | 302 si non administrateur | garde administrateur |

### Contrôle d'accès

| Action ou route | `ACT-visitor` | `ACT-ad-link-holder` | `ACT-member` | `ACT-admin` | Contrôle |
|---|---|---|---|---|---|
| Voir la page publique des régions | oui | oui | oui | oui | aucun contrôle, publique par conception (`region-list.php:10-14`) |
| Utiliser le sélecteur de région d'un formulaire | oui (dépôt) | oui (modification d'annonce) | oui (dépôt, profil) | oui | contrôle de la page hôte, hors module (`templates/forms/ad-placement-form.php:67`) |
| Lister les régions en administration | non (redirigé) | non (redirigé) | non (redirigé) | oui | `admin/region-list.php:15-18` |
| Créer une région, générer un slug | non (redirigé) | non (redirigé) | non (redirigé) | oui | `admin/region-create.php:14-17` |
| Modifier une région | non (redirigé) | non (redirigé) | non (redirigé) | oui | `admin/region-edit.php:14-17` |
| Déplacer une région (Up/Down) | non (redirigé) | non (redirigé) | non (redirigé) | oui, par lien GET sans jeton (D3) | `admin/region-list.php:15-18` |
| Supprimer une région | non (redirigé) | non (redirigé) | non (redirigé) | oui, par lien GET sans jeton (D3) | `admin/region-list.php:15-18` |

- Aucune restriction de périmètre : l'administrateur agit sur toute région, quel que soit son parent ou son usage par des annonces.
- La garde est appliquée avant tout traitement et suivie d'un `exit`, sur les trois écrans.

### Pages & routes frontend

| Route | Composant racine | Composants enfants | Gardes | États visuels | Source |
|---|---|---|---|---|---|
| `/region-list.php` | `templates/region-list.php` | `templates/layout/page-top.php`, `templates/layout/page-right.php`, `templates/layout/page-footer.php` | aucune | succès (arbre), vide (« Create Regions first! ») ; ni chargement ni erreur | `region-list.php:14`, `templates/region-list.php:1-56` |
| `/admin/region-list.php` | `admin/region-list.php` | `admin/page-header.php`, `admin/page-left.php`, `admin/page-footer.php`, pager PEAR | administrateur (id 1), sinon redirection `index.php` | succès (tableau), vide (« No records. ») ; aucune erreur affichée, aucun retour après suppression ou déplacement | `admin/region-list.php:45-105` |
| `/admin/region-create.php` | `admin/region-create.php` | `admin/page-header.php`, `admin/page-left.php`, `admin/page-footer.php` | administrateur (id 1), sinon redirection `index.php` | initial, erreurs (`ul.errors`), succès (`p.success`), slug généré | `admin/region-create.php:73-127` |
| `/admin/region-edit.php` | `admin/region-edit.php` | `admin/page-header.php`, `admin/page-left.php`, `admin/page-footer.php` | administrateur (id 1), sinon redirection `index.php` | formulaire racine, formulaire sous-région, erreurs, succès, région inexistante (saisie d'un id) | `admin/region-edit.php:84-153` |
| fragment `templates/parts/select-region.php` | `templates/parts/select-region.php` | aucun | celles de la page hôte | liste, vide (« Create a Régió first! ») | `templates/parts/select-region.php:1-20` |

### Écrans et états

| Écran | État | Feature | Comment l'atteindre | Ce qui l'atteste | Règle | Source |
|---|---|---|---|---|---|---|
| `regions` | `defaut` | `06_public_region_list` | ouvrir la page « Regions » du site | les racines s'affichent en liens (« Dummy City » sur le jeu d'exemple), sans aucune sous-région : « Sub City » n'apparaît pas (D13) | R16 | `templates/region-list.php:11-42` |
| `regions` | `vide` | `06_public_region_list` | ouvrir la page quand aucune région n'existe — à fournir | « Create Regions first! » | `RA-06_public_region_list-02` | `templates/region-list.php:9` |
| `admin-regions-liste` | `defaut` | `02_admin_region_list` | administrateur connecté, ouvrir la liste des régions | tableau `Id` / `Name` / `Operations`, liens « Subcategories(n) » sur les racines | R15 | `admin/region-list.php:59-82` |
| `admin-regions-liste` | `sous-regions` | `02_admin_region_list` | cliquer « Subcategories » d'une racine | les sous-régions de la racine (« Sub City »), lien « Up » de remontée | R15 | `admin/region-list.php:43`, `admin/region-list.php:92` |
| `admin-regions-liste` | `vide` | `02_admin_region_list` | afficher les sous-régions d'une région qui n'en a pas | « No records. » | `RA-02_admin_region_list-03` | `admin/region-list.php:69` |
| `admin-region-creation` | `defaut` | `01_region_create` | administrateur connecté, ouvrir « Create » des régions | titre « Create Region », champs Parent (`None` + racines), Name, Slug, boutons Generate et Create | R9 | `admin/region-create.php:85`, `admin/region-create.php:99-119` |
| `admin-region-creation` | `vide-soumis` | `01_region_create` | cliquer « Create » sans rien saisir | « The name field is required ! » et « The slug field is required ! » | R5, R6 | `admin/region-create.php:33-46` |
| `admin-region-creation` | `nom-invalide` | `01_region_create` | saisir un nom avec une apostrophe et un slug valide, puis « Create » | « Invalid name! » | R5 | `admin/region-create.php:28-31` |
| `admin-region-creation` | `slug-invalide` | `01_region_create` | saisir un nom valide et un slug avec un espace, puis « Create » | « Invalid slug! » | R6 | `admin/region-create.php:38-41` |
| `admin-region-creation` | `slug-genere` | `01_region_create` | saisir « Haute Savoie » puis « Generate » | le champ Slug contient `haute-savoie`, aucun message de succès ; une liste d'erreurs vide est rendue (`admin/region-create.php:90-94`) | R7 | `admin/region-create.php:54-69`, `admin/region-create.php:113` |
| `admin-region-creation` | `generation-nom-invalide` | `01_region_create` | cliquer « Generate » sans nom | « Invalid name! » | R7 | `admin/region-create.php:62-64` |
| `admin-region-creation` | `succes` | `01_region_create` | saisir un nom et un slug valides, puis « Create » | « Region created succesfuly. » suivi de l'id créé, formulaire vidé | R3, R8 | `admin/region-create.php:95` |
| `admin-region-edition` | `racine` | `03_region_edit` | cliquer « Edit » d'une racine | titre « Edit Region ( id: n ) », pas de champ Parent | R10 | `admin/region-edit.php:96`, `admin/region-edit.php:123` |
| `admin-region-edition` | `sous-region` | `03_region_edit` | cliquer « Edit » d'une sous-région | champ « Parent » listant les racines, parent actuel sélectionné | R10 | `admin/region-edit.php:123-129` |
| `admin-region-edition` | `vide-soumis` | `03_region_edit` | vider le nom et le slug, puis « Modify » | « The name field is required ! » et « The slug field is required ! » | R5, R6 | `admin/region-edit.php:55-68` |
| `admin-region-edition` | `nom-invalide` | `03_region_edit` | saisir un nom avec une apostrophe, puis « Modify » | « Invalid name! » | R5 | `admin/region-edit.php:50-53` |
| `admin-region-edition` | `slug-invalide` | `03_region_edit` | saisir un slug avec un espace, puis « Modify » | « Invalid slug! » | R6 | `admin/region-edit.php:60-63` |
| `admin-region-edition` | `succes` | `03_region_edit` | modifier le nom d'une région, puis « Modify » | « Region modified succesfuly. » | `RA-03_region_edit-01` | `admin/region-edit.php:106` |
| `admin-region-edition` | `inexistante` | `03_region_edit` | ouvrir la modification d'un identifiant inconnu | « Region not exist. » et un champ Id avec un bouton Edit | `RA-03_region_edit-06` | `admin/region-edit.php:25-28`, `admin/region-edit.php:110-117` |
| `admin-region-edition` | `sans-id` | `03_region_edit` | cliquer « Edit » dans le menu d'administration, sans choisir de région | titre « Edit Region ( id: 0 ) » et les valeurs de la première région | D6 | `admin/region-edit.php:19-37`, `admin/region-edit.php:96` |
| `admin-region-edition` | `supprimee` | `05_region_delete` | supprimer une région depuis la liste, puis rouvrir sa modification | « Region not exist. » | R14 | `admin/region-list.php:22-27`, `admin/region-edit.php:25-28` |

- Le sélecteur de région (`07_region_selector`) n'a pas d'écran propre : ses états se voient dans les écrans de dépôt, de modification d'annonce et de profil, inventoriés par `11_ads` et `10_users`.

## Scénarios et règles d'acceptation

### `01_region_create` — Création d'une région

**SC-01_region_create-01 — Créer une région**
- **Acteur** : `ACT-admin`
- **Déclencheur** : bouton « Create » de l'écran de création des régions.
- **Préconditions** : connecté avec le compte d'identifiant 1.
- **Étapes** : choisir le parent (`None` pour une racine), saisir le nom et le slug, valider.
- **Résultat attendu** : « Region created succesfuly. » avec l'identifiant créé ; le formulaire est vidé.
- **Postconditions** : une ligne `region` de plus, placée en dernier dans la fratrie de son parent.
- **Variantes et erreurs** : nom ou slug vide, nom ou slug invalide : messages listés ensemble, valeurs reproposées ; un visiteur ou un membre est redirigé vers la connexion de l'administration.
- **Source** : `admin/region-create.php:19-96`, `admin/include/db-tree-table.php:22-51`

- `RA-01_region_create-01` — Étant donné l'administrateur connecté, quand il crée une région avec le parent `None`, un nom et un slug valides, alors « Region created succesfuly. » s'affiche avec l'id créé, et la région devient la dernière des racines — *observé*
- `RA-01_region_create-02` — Étant donné l'administrateur connecté, quand il choisit une racine comme parent, alors la nouvelle région devient la dernière sous-région de cette racine — *observé*
- `RA-01_region_create-03` — Étant donné le formulaire soumis sans nom ni slug, quand il valide, alors « The name field is required ! » et « The slug field is required ! » s'affichent ensemble et rien n'est créé — *observé*
- `RA-01_region_create-04` — Étant donné un nom contenant une apostrophe ou une ponctuation (« Côte d'Azur »), quand il valide, alors « Invalid name! » s'affiche et rien n'est créé — *observé*
- `RA-01_region_create-05` — Étant donné un slug contenant un espace ou un accent, quand il valide, alors « Invalid slug! » s'affiche et rien n'est créé — *observé*
- `RA-01_region_create-06` — Étant donné un visiteur ou un membre, quand il ouvre ou soumet l'écran de création, alors il est redirigé vers la connexion de l'administration et rien n'est créé — *observé*
- `RA-01_region_create-07` — Étant donné un slug déjà porté par une autre région, quand l'administrateur valide, alors la région est créée quand même, et la recherche par ce slug n'atteint qu'une des deux régions (D7) — *à confirmer*
- `RA-01_region_create-08` — Étant donné une requête forgée dont le parent n'existe pas ou n'est pas une racine, quand elle est soumise, alors la région est créée sous ce parent et n'apparaît nulle part dans l'arbre (D8) — *à confirmer*
- `RA-01_region_create-09` — Étant donné un nom ou un slug de plus de 50 caractères, quand l'administrateur valide, alors le succès s'affiche et la valeur est enregistrée tronquée à 50 caractères (D9) — *à confirmer*

**SC-01_region_create-02 — Générer le slug à partir du nom**
- **Acteur** : `ACT-admin`
- **Déclencheur** : bouton « Generate » de l'écran de création.
- **Préconditions** : connecté avec le compte d'identifiant 1.
- **Étapes** : saisir un nom, cliquer « Generate ».
- **Résultat attendu** : le champ Slug est rempli à partir du nom ; le nom et le parent restent saisis.
- **Postconditions** : rien n'est enregistré.
- **Variantes et erreurs** : nom vide ou invalide → « Invalid name! ».
- **Source** : `admin/region-create.php:54-69`, `admin/include/common.php:139-151`

- `RA-01_region_create-10` — Étant donné le nom « Haute Savoie », quand l'administrateur clique « Generate », alors le champ Slug vaut `haute-savoie` et aucune région n'est créée — *observé*
- `RA-01_region_create-11` — Étant donné un nom vide, quand l'administrateur clique « Generate », alors « Invalid name! » s'affiche — *observé*

### `02_admin_region_list` — Liste d'administration des régions

**SC-02_admin_region_list-01 — Parcourir l'arborescence**
- **Acteur** : `ACT-admin`
- **Déclencheur** : entrée « Region » du menu d'administration, ou lien « Subcategories » d'une racine.
- **Préconditions** : connecté avec le compte d'identifiant 1.
- **Étapes** : ouvrir la liste des racines, changer de page, cliquer « Subcategories(n) » d'une racine, revenir par « Up ».
- **Résultat attendu** : les régions du niveau, 10 par page, dans leur ordre, avec leurs actions.
- **Postconditions** : aucune.
- **Variantes et erreurs** : aucun enregistrement → « No records. » ; un visiteur ou un membre est redirigé vers la connexion de l'administration.
- **Source** : `admin/region-list.php:20-96`

- `RA-02_admin_region_list-01` — Étant donné l'administrateur connecté, quand il ouvre la liste, alors les racines s'affichent dans leur ordre, 10 par page, avec Id, Name, Edit, Delete, Up, Down et « Subcategories(n) » où n est le nombre de sous-régions — *observé*
- `RA-02_admin_region_list-02` — Étant donné une racine, quand l'administrateur clique « Subcategories », alors seules ses sous-régions s'affichent, sans lien « Subcategories », avec un lien « Up » qui ramène aux racines — *observé*
- `RA-02_admin_region_list-03` — Étant donné un niveau sans région, quand l'administrateur l'affiche, alors « No records. » s'affiche — *observé*
- `RA-02_admin_region_list-04` — Étant donné un visiteur ou un membre, quand il ouvre la liste, alors il est redirigé vers la connexion de l'administration — *observé*
- `RA-02_admin_region_list-05` — Étant donné la liste des régions, quand elle s'affiche, alors le lien vers les sous-régions s'intitule « Subcategories(n) » (D11) — *à confirmer*
- `RA-02_admin_region_list-06` — Étant donné une action Up, Down ou Delete qui vient d'être exécutée, quand l'administrateur clique un autre lien de la liste ou rafraîchit la page, alors l'action précédente est rejouée (D4) — *à confirmer*

### `03_region_edit` — Modification d'une région

**SC-03_region_edit-01 — Modifier une région**
- **Acteur** : `ACT-admin`
- **Déclencheur** : lien « Edit » d'une ligne de la liste, ou saisie d'un identifiant.
- **Préconditions** : connecté avec le compte d'identifiant 1 ; la région existe.
- **Étapes** : modifier le nom, le slug et, pour une sous-région, le parent ; cliquer « Modify ».
- **Résultat attendu** : « Region modified succesfuly. », formulaire aux nouvelles valeurs.
- **Postconditions** : la ligne `region` est mise à jour ; une sous-région changée de racine passe en dernier dans sa nouvelle fratrie.
- **Variantes et erreurs** : champs vides ou invalides → messages ; « Reset » → confirmation « Do you really want to reset the form? » (`admin/region-edit.php:143`), puis valeurs enregistrées, ou rien n'est envoyé si l'administrateur refuse ; identifiant inconnu → « Region not exist. » ; sans identifiant → première région affichée sous l'id 0 (D6).
- **Source** : `admin/region-edit.php:19-145`, `admin/include/db-tree-table.php:147-187`

- `RA-03_region_edit-01` — Étant donné une région existante, quand l'administrateur modifie son nom et son slug avec des valeurs valides, alors « Region modified succesfuly. » s'affiche et la région porte les nouvelles valeurs — *observé*
- `RA-03_region_edit-02` — Étant donné une racine, quand l'administrateur ouvre sa modification, alors aucun champ Parent n'est proposé : une racine ne peut pas devenir sous-région — *à confirmer*
- `RA-03_region_edit-03` — Étant donné une sous-région, quand l'administrateur choisit une autre racine comme parent, alors elle est rattachée à cette racine et placée en dernier parmi ses sous-régions ; la valeur `None` n'est pas proposée — *observé*
- `RA-03_region_edit-04` — Étant donné le nom et le slug vidés, quand l'administrateur valide, alors « The name field is required ! » et « The slug field is required ! » s'affichent et rien n'est modifié — *observé*
- `RA-03_region_edit-05` — Étant donné une saisie en cours, quand l'administrateur clique « Reset » et confirme, alors le formulaire reprend les valeurs enregistrées sans rien modifier — *observé*
- `RA-03_region_edit-06` — Étant donné un identifiant qui n'existe pas, quand l'administrateur ouvre sa modification, alors « Region not exist. » s'affiche avec un champ Id pour en saisir un autre — *observé*
- `RA-03_region_edit-07` — Étant donné l'écran ouvert sans identifiant (lien « Edit » du menu), quand il s'affiche, alors la première région de la table apparaît sous « ( id: 0 ) », et sa soumission affiche « Region modified succesfuly. » sans rien modifier (D6) — *à confirmer*
- `RA-03_region_edit-08` — Étant donné un visiteur ou un membre, quand il ouvre ou soumet la modification, alors il est redirigé vers la connexion de l'administration et rien n'est modifié — *observé*
- `RA-03_region_edit-09` — Étant donné une sous-région et une requête forgée dont le parent est inexistant ou la région elle-même, quand elle est soumise, alors le rattachement est enregistré et la région disparaît de l'arbre (D8) — *à confirmer*

### `04_region_reorder` — Réordonnancement des régions

**SC-04_region_reorder-01 — Monter ou descendre une région**
- **Acteur** : `ACT-admin`
- **Déclencheur** : lien « Up » ou « Down » d'une ligne de la liste.
- **Préconditions** : connecté avec le compte d'identifiant 1 ; la région a une voisine dans le sens demandé.
- **Étapes** : cliquer « Up » ou « Down ».
- **Résultat attendu** : la liste se réaffiche, la région a échangé sa place avec sa voisine.
- **Postconditions** : les colonnes `order` des deux régions sont échangées.
- **Variantes et erreurs** : sans voisine, rien ne change, sans message ; un visiteur ou un membre est redirigé.
- **Source** : `admin/region-list.php:29-34`, `admin/include/db-tree-table.php:201-232`

- `RA-04_region_reorder-01` — Étant donné une région qui n'est pas la première de sa fratrie, quand l'administrateur clique « Up », alors elle échange sa place avec la région qui la précède — *observé*
- `RA-04_region_reorder-02` — Étant donné une région qui n'est pas la dernière de sa fratrie, quand l'administrateur clique « Down », alors elle échange sa place avec la région qui la suit — *observé*
- `RA-04_region_reorder-03` — Étant donné la première région (Up) ou la dernière (Down), quand l'administrateur clique, alors rien ne change et aucun message ne s'affiche — *observé*
- `RA-04_region_reorder-04` — Étant donné un lien Up ou Down, quand il est ouvert par une simple requête GET, alors le déplacement s'exécute sans jeton ni confirmation (D3) — *à confirmer*
- `RA-04_region_reorder-05` — Étant donné un « Down » suivi d'un clic sur « Subcategories » d'une autre racine, quand la page s'affiche, alors l'ordre de la première sous-région de cette racine est remis à 0 (D4, D5) — *à confirmer*
- `RA-04_region_reorder-06` — Étant donné un visiteur ou un membre, quand il ouvre un lien de déplacement, alors il est redirigé et rien ne bouge — *observé*

### `05_region_delete` — Suppression d'une région

**SC-05_region_delete-01 — Supprimer une région**
- **Acteur** : `ACT-admin`
- **Déclencheur** : lien « Delete » d'une ligne de la liste.
- **Préconditions** : connecté avec le compte d'identifiant 1.
- **Étapes** : cliquer « Delete », confirmer « Are you sure to delete? ».
- **Résultat attendu** : la liste se réaffiche sans la région.
- **Postconditions** : la ligne `region` est supprimée ; ses sous-régions, annonces et profils rattachés restent inchangés.
- **Variantes et erreurs** : refus de la confirmation → rien n'est envoyé ; un visiteur ou un membre est redirigé.
- **Source** : `admin/region-list.php:22-27`, `admin/region-list.php:79`, `admin/include/db-table.php:226-246`

- `RA-05_region_delete-01` — Étant donné une région, quand l'administrateur la supprime et confirme, alors elle disparaît de la liste et sa modification affiche « Region not exist. » — *observé*
- `RA-05_region_delete-02` — Étant donné une racine qui a des sous-régions, quand elle est supprimée, alors ses sous-régions restent en base mais disparaissent de la page publique, des sélecteurs et de la liste des racines (D1) — *à confirmer*
- `RA-05_region_delete-03` — Étant donné une région utilisée par des annonces ou des profils, quand elle est supprimée, alors la suppression a lieu sans avertissement et ces annonces perdent leur région (D2) — *à confirmer*
- `RA-05_region_delete-04` — Étant donné un lien de suppression, quand il est ouvert par une simple requête GET, alors la suppression s'exécute sans jeton, la confirmation n'existant que dans le navigateur (D3) — *à confirmer*
- `RA-05_region_delete-05` — Étant donné un visiteur ou un membre, quand il ouvre un lien de suppression, alors il est redirigé et rien n'est supprimé — *observé*

### `06_public_region_list` — Page publique des régions

**SC-06_public_region_list-01 — Consulter les régions**
- **Acteur** : `ACT-visitor` (de même `ACT-ad-link-holder`, `ACT-member`, `ACT-admin`)
- **Déclencheur** : lien « Regions » du menu du site.
- **Préconditions** : aucune.
- **Étapes** : ouvrir la page, cliquer une région.
- **Résultat attendu** : les racines seules, les sous-régions n'étant jamais chargées (D13) ; le clic mène à la liste des annonces de la région (et, pour une racine, de ses sous-régions).
- **Postconditions** : aucune.
- **Variantes et erreurs** : aucune région → « Create Regions first! ».
- **Source** : `region-list.php:10-14`, `templates/region-list.php:9-42`

- `RA-06_public_region_list-01` — Étant donné des régions enregistrées, dont des sous-régions, quand un internaute ouvre la page, alors seules les racines s'affichent, par blocs de trois, chacune en lien `ad-list.php?region=<slug>&pageID=0`, et aucune sous-région n'apparaît (D13) — *à confirmer*
- `RA-06_public_region_list-02` — Étant donné aucune région, quand un internaute ouvre la page, alors « Create Regions first! » s'affiche — *observé*
- `RA-06_public_region_list-03` — Étant donné un internaute non connecté, quand il ouvre la page, alors elle s'affiche sans aucune connexion demandée — *observé*
- `RA-06_public_region_list-04` — Étant donné une région dont le parent n'existe pas ou n'est pas une racine, quand la page s'affiche, alors cette région n'apparaît pas — *observé*

### `07_region_selector` — Sélecteur de région des formulaires

**SC-07_region_selector-01 — Choisir une région dans un formulaire**
- **Acteur** : `ACT-member` (de même `ACT-visitor` au dépôt, `ACT-ad-link-holder` à la modification d'annonce)
- **Déclencheur** : affichage du formulaire de dépôt, de modification d'annonce ou de profil.
- **Préconditions** : au moins une région.
- **Étapes** : ouvrir le formulaire, déplier la liste « Region ».
- **Résultat attendu** : les racines seules, les sous-régions n'étant jamais chargées (D13) ; la région déjà choisie, ou à défaut celle du profil, est présélectionnée.
- **Postconditions** : aucune (l'enregistrement relève du formulaire hôte).
- **Variantes et erreurs** : aucune région → une seule option « Create a Régió first! » ; profil rattaché à une sous-région → sous-région absente de la liste (D13), et présélection lue sur la propriété `regio` (D10).
- **Source** : `templates/parts/select-region.php:1-20`

- `RA-07_region_selector-01` — Étant donné des régions enregistrées, dont des sous-régions, quand un formulaire hôte s'affiche, alors la liste ne propose que les racines, la valeur de chaque option étant l'identifiant de la région, et aucune sous-région (D13) — *à confirmer*
- `RA-07_region_selector-02` — Étant donné un formulaire réaffiché après une erreur, quand la liste s'affiche, alors la région soumise est présélectionnée — *observé*
- `RA-07_region_selector-03` — Étant donné un membre connecté dont le profil porte une région racine, quand il ouvre un formulaire hôte sans valeur soumise, alors cette racine est présélectionnée — *observé*
- `RA-07_region_selector-04` — Étant donné un membre connecté dont le profil porte une sous-région, quand il ouvre un formulaire hôte sans valeur soumise, alors cette sous-région n'est pas proposée (D13) ; une fois les sous-régions chargées, la présélection lirait la propriété `regio` et non `region` (D10) : la présélection d'une sous-région du profil doit-elle fonctionner, ou est-elle limitée aux racines ? — *à confirmer*
- `RA-07_region_selector-05` — Étant donné aucune région, quand un formulaire hôte s'affiche, alors la liste porte la seule option « Create a Régió first! » (D11) — *à confirmer*

### Synthèse

| Feature | Scénarios | Règles | Dont à confirmer |
|---|---|---|---|
| `01_region_create` | 2 | 11 | 3 |
| `02_admin_region_list` | 1 | 6 | 2 |
| `03_region_edit` | 1 | 9 | 3 |
| `04_region_reorder` | 1 | 6 | 2 |
| `05_region_delete` | 1 | 5 | 3 |
| `06_public_region_list` | 1 | 4 | 1 |
| `07_region_selector` | 1 | 5 | 3 |

## Effets de bord et entrées-sorties

### Lectures en base

| Table | Opération | Déclencheur | Source |
|---|---|---|---|
| `region` | `SELECT id,name,slug,parent FROM region WHERE parent='0' ORDER BY \`order\`` puis, par racine, `SELECT ... WHERE parent=? ORDER BY \`order\`` (requête préparée, dont la liaison échoue : aucune ligne lue, D13) | chaque page du site et de l'administration (`common.php`) | `admin/include/common.php:41`, `admin/include/db-tree-table.php:124-134`, `admin/include/db.php:155-158` |
| `region` | `SELECT COUNT(id) FROM region WHERE 1=1 AND parent='<parent>'` | liste d'administration | `admin/region-list.php:36`, `admin/include/db-table.php:154-156` |
| `region` | `SELECT r.id,r.name,r.slug,r.parent,(SELECT COUNT(c.id) FROM region c WHERE c.parent=r.id) AS childcount FROM region r WHERE 1=1 AND r.parent='<parent>' ORDER BY \`order\` LIMIT <offset>, 10` | liste d'administration | `admin/region-list.php:43`, `admin/include/db-tree-table.php:75-80` |
| `region` | même requête avec `AND parent='0'` sans limite | formulaires de création et de modification (liste des parents) | `admin/region-create.php:71`, `admin/region-edit.php:82` |
| `region` | même requête avec `AND id='<id>' LIMIT 1`, ou sans filtre `LIMIT 1` si l'id vaut 0 | ouverture et relecture de la modification | `admin/region-edit.php:21`, `admin/region-edit.php:78`, `admin/include/db-table.php:92-100` |
| `region` | `SELECT last_insert_id()` puis `SELECT MAX(\`order\`) FROM region WHERE parent=<parent>` | création | `admin/include/db-tree-table.php:37-45` |
| `region` | `SELECT parent FROM region WHERE id=<id>`, puis `SELECT MAX(\`order\`) ... WHERE parent=<nouveau>` si le parent change | modification | `admin/include/db-tree-table.php:160-177` |
| `region` | `SELECT id,\`order\` FROM region WHERE id=<o> AND parent=<parent>`, puis la voisine `WHERE \`order\`<'…' (ou >) AND parent=<parent> ORDER BY \`order\` DESC (ou ASC) LIMIT 1` | Up / Down | `admin/include/db-tree-table.php:208-220` |

### Écritures en base

| Table | Opération | Conditions | Source |
|---|---|---|---|
| `region` | `INSERT INTO region (id,parent,name,slug) VALUES ('', <parent>, '<name>', '<slug>')` puis `UPDATE region SET \`order\`='<max+1>' WHERE id='<last>'` | création validée | `admin/include/db-tree-table.php:26-48` |
| `region` | `UPDATE region SET name='…',slug='…'[,parent='…',\`order\`='<max+1>'] WHERE id=<id>` | modification validée ; parent et ordre seulement pour une sous-région qui change de racine | `admin/region-edit.php:72-76`, `admin/include/db-tree-table.php:181-185` |
| `region` | deux `UPDATE region SET \`order\`='…' WHERE id='…'` (échange) | Up / Down avec une voisine ; réécrit un ordre à `''` si `o` n'est pas dans le parent courant (D5) | `admin/include/db-tree-table.php:226-230` |
| `region` | `DELETE FROM region WHERE 1=1 AND id='<d>' LIMIT 1` | lien Delete, `d > 0` | `admin/region-list.php:22-27`, `admin/include/db-table.php:242-245` |

### Événements émis

Aucun : le module n'émet ni événement, ni message de file, ni journal (`admin/region-list.php:22-34`, `admin/region-create.php:48-51`, `admin/region-edit.php:70-79`).

### Appels externes

Aucun : ni e-mail, ni service distant ; tout se passe entre les pages PHP et la base (`admin/include/db-tree-table.php:22-232`).

### Effets induits sur d'autres modules

| Module | Effet | Source |
|---|---|---|
| `11_ads` | La recherche filtre les annonces par slug de région ; le slug d'une racine inclut les annonces de ses sous-régions ; la valeur du slug est concaténée sans échappement (A3). Un slug en double (D7) ou une région supprimée (D2) rend des annonces introuvables. | `ad-list.php:29`, `ad-list.php:83` |
| `11_ads` | Chaque annonce lue reçoit région principale et sous-région (nom, slug) par sous-requêtes sur `region` ; une région supprimée laisse ces libellés vides. | `admin/include/db-ad.php:96-104`, `templates/ad.php:33-34` |
| `11_ads` | Le formulaire de recherche, le dépôt et la modification d'annonce proposent l'arbre `$regions` ; dépôt et modification passent par le sélecteur du module (D10) ; aucun ne propose de sous-région (D13). | `templates/forms/ad-search-form.php:31-41`, `templates/forms/ad-placement-form.php:67`, `templates/forms/ad-modification-form.php:64`, `admin/ad-create.php:204-217`, `admin/ad-edit.php:236-251` |
| `10_users` | Le profil membre porte une région choisie dans le sélecteur du module, recopiée en session à la connexion ; les écrans d'administration des comptes ont leur propre liste ; aucune sous-région n'est proposée au profil (D13). | `templates/forms/user-profile-form.php:47`, `admin/include/db-user.php:113`, `admin/user-create.php:195-208`, `admin/user-edit.php:180-195`, `admin/setting-profile.php:184-197` |
| `07_layout` (transverse) | L'arbre des régions est lu à chaque page, qu'elle l'affiche ou non (A19) ; le menu du site porte le lien « Regions ». | `admin/include/common.php:41`, `templates/layout/page-top.php:41` |

## Historique des révisions

| Révision | Date | Ajouts | Corrections |
|---|---|---|---|
| 1 | 2026-11-24 | Première analyse : features `01_region_create` à `07_region_selector`, 17 règles, 12 défauts, 9 endpoints, 21 états d'écran, 7 fiches de scénarios ; tests sous `verification/03_regions/`. | Correction après relecture : R2 (ancien : « seuls ces deux niveaux sont lus pour l'affichage », source `admin/include/db-tree-table.php:118-137` seule) → seules les racines sont lues (D13) ; R16 (ancien : « chacune suivie de ses sous-régions ») → racines seules ; RA-06_public_region_list-01 (ancien : « chaque racine s'affiche suivie de ses sous-régions … — *observé* ») → racines seules, *à confirmer* ; RA-07_region_selector-01 (ancien : « chaque racine suivie de ses sous-régions préfixées « - » … — *observé* ») → racines seules, *à confirmer* ; écran `regions`/`defaut` (ancien : « chaque racine suivie de ses sous-régions (« Dummy City », « Sub City » …) ») → « Sub City » absent ; D10 impact reformulé, subordonné à D13, source `admin/ad-edit.php:250` ajoutée (ancien : « un profil rattaché à une sous-région n'est jamais présélectionné, la première option l'est… ») ; RA-07_region_selector-04 (ancien : « aucune option n'est présélectionnée et la première région s'affiche (D10) ») → question posée ; R10 passée *à confirmer* ; flux « Page publique » étape 2 (ancien : « puis, par une requête préparée, les enfants directs de chacune ») ; cas limite « Racine sans sous-région » (ancien : « le gabarit public et le sélecteur la testent avant de boucler ») ; précisions D1, flux sélecteur étapes 3-4, SC-06/SC-07, lectures en base, effets induits. Ajouts : D13 (sous-régions jamais chargées), D14 (XSS réfléchi des formulaires), flux Création étape 4 et cas limites « Génération réussie » / « Génération refusée », état `slug-genere` précisé ; tests T58 et regions/defaut corrigés, T01, T23, T59 réalignés, T60 à T65 ajoutés. ; correction ciblée de la session : flux « Modification » étape 4 et variantes de SC-03 — ancienne valeur « Reset → valeurs enregistrées » ; ajouté : confirmation « Do you really want to reset the form? » et variante du refus (`admin/region-edit.php:143`). Relecture indépendante : 128 relus, 13 corrigés, 3 à confirmer ; tests : 85 prouvés, 0 contredits, 0 non testés ; inventaire : 5 oublis ajoutés, 0 écartés ; Relecture métier du 2026-11-24 : RA-01_region_create-04 : voulu (passe *observé*) ; R10 : limite de l'écran, pas une règle voulue → défaut D15 ; D10 (RA-07_region_selector-04) : défaut confirmé, la sous-région du profil doit être présélectionnée ; règles liées à un défaut (16) confirmées comme défauts |
