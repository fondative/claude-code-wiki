# Analyse du module 02_categories — Catégories

## Table des matières

- [Périmètre et fichiers](#périmètre-et-fichiers)
- [Fonctionnalités](#fonctionnalités)
- [Flux d'exécution interne](#flux-dexécution-interne)
  - [Chargement de l'arbre des catégories à chaque page](#chargement-de-larbre-des-catégories-à-chaque-page)
  - [Affichage de la page publique des catégories](#affichage-de-la-page-publique-des-catégories)
  - [Liste d'administration et actions par lien](#liste-dadministration-et-actions-par-lien)
  - [Création d'une catégorie](#création-dune-catégorie)
  - [Modification d'une catégorie](#modification-dune-catégorie)
  - [Rendu du sélecteur de catégorie](#rendu-du-sélecteur-de-catégorie)
- [Règles du métier](#règles-du-métier)
  - [Règles métier implémentées](#règles-métier-implémentées)
  - [Cas limites](#cas-limites)
  - [Comportements conditionnels](#comportements-conditionnels)
  - [Règles de validation](#règles-de-validation)
  - [Défauts constatés](#défauts-constatés)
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
| `admin/include/db-category.php` | Classe `Category` : table `category`, colonnes `name,slug,parent`, tri par défaut `` ORDER BY `order` ``, héritée de `TreeTable`. |
| `admin/include/db-tree-table.php` | `TreeTable` (transverse `03_db_access`) : création avec calcul de l'ordre, liste avec nombre d'enfants, lecture de l'arbre à deux niveaux, modification avec changement de parent, déplacement haut/bas. |
| `admin/include/db-table.php` | `Table` (transverse `03_db_access`) : `get_one`, `count`, `delete` utilisés tels quels par `Category`. |
| `db-install.sql` | Schéma de la table `category` (`db-install.sql:84-91`) : aucune contrainte d'unicité, aucun index hors clé primaire. |
| `db-sample.sql` | Données d'exemple : une racine `Dummy Category` (id 1) et une sous-catégorie `Sub Category` (id 2) (`db-sample.sql:58-60`). |
| `category-list.php` | Point d'entrée public : amorce `common.php` puis inclut la vue. |
| `templates/category-list.php` | Vue publique : catégories racines par blocs de trois, avec leurs sous-catégories, liens vers la liste d'annonces filtrée. |
| `templates/parts/select-category.php` | Fragment partagé : liste déroulante des catégories (racines et sous-catégories) incluse par les formulaires de dépôt, de modification d'annonce et de profil. |
| `admin/category-list.php` | Écran d'administration : liste paginée d'un niveau de l'arbre, suppression et déplacement par paramètres GET. |
| `admin/category-create.php` | Écran d'administration : formulaire de création, génération du slug à partir du nom. |
| `admin/category-edit.php` | Écran d'administration : saisie d'un identifiant, formulaire de modification, changement de parent d'une sous-catégorie. |
| `admin/include/common.php` | Amorçage (transverse) : lecture de l'arbre `$categories` à chaque page (`admin/include/common.php:40`), fonction `slug()` (`admin/include/common.php:139-151`), `build_query_string()` (`admin/include/common.php:203-218`), titres d'écran (`admin/include/common.php:53-67`). |
| `admin/include/db.php` | Connexion (transverse) : `prepare()`, `bind_param()`, `execute()` utilisés par la lecture de l'arbre (`admin/include/db.php:141-183`), `escape()` (`admin/include/db.php:226-229`). |

## Fonctionnalités

Les fonctionnalités sont ordonnées de la plus indépendante à la plus dépendante : la création alimente l'arbre, que les écrans d'administration puis les vues publiques consomment.

| ID | Nom | Description |
|---|---|---|
| `01_admin_category_create` | Création d'une catégorie | L'administrateur crée une catégorie racine ou une sous-catégorie d'une racine, avec un nom et un slug qu'il peut faire générer depuis le nom. |
| `02_admin_category_list` | Liste d'administration des catégories | L'administrateur parcourt l'arbre niveau par niveau, dix lignes par page, avec le nombre de sous-catégories de chaque racine. |
| `03_admin_category_edit` | Modification d'une catégorie | L'administrateur modifie le nom et le slug d'une catégorie et peut rattacher une sous-catégorie à une autre racine. |
| `04_admin_category_delete` | Suppression d'une catégorie | L'administrateur supprime une catégorie depuis la liste, après une confirmation du navigateur. |
| `05_admin_category_order` | Réordonnancement des catégories | L'administrateur fait monter ou descendre une catégorie d'un rang parmi ses sœurs. |
| `06_public_category_list` | Page publique des catégories | Tout internaute voit les catégories racines et leurs sous-catégories, chacune menant à la liste de ses annonces. Sur la pile du legacy, seules les racines s'affichent (D11). |
| `07_category_selector` | Sélecteur de catégorie | Les formulaires du site proposent une liste déroulante de toutes les catégories, présélectionnée sur la valeur saisie ou la catégorie préférée du membre. Sur la pile du legacy, seules les racines sont proposées (D11). |

## Flux d'exécution interne

### Chargement de l'arbre des catégories à chaque page

1. Toute page, publique ou d'administration, inclut `admin/include/common.php`, qui appelle `Category::get_tree()` et range le résultat dans la variable globale `$categories` (`admin/include/common.php:40`).
2. `TreeTable::get_tree()` lit les racines : `` SELECT id,name,slug,parent FROM category WHERE parent='0' ORDER BY `order` `` (`admin/include/db-tree-table.php:124-126`).
3. Elle prépare une requête des enfants `` ... WHERE parent=? ORDER BY `order` `` (`admin/include/db-tree-table.php:128`), puis, pour chaque racine, lie l'identifiant par `$db->bind_param('i', …)`, exécute et ajoute chaque ligne à `$records[$i]['childs']` (`admin/include/db-tree-table.php:130-134`). Une racine sans enfant n'a pas de clé `childs`. Sur la pile du legacy (`Dockerfile:1`, `php:5.6-apache`), la liaison échoue (étape 4) : `execute()` rend `false` (`admin/include/db.php:169`), `$db->rs` reste le jeu des racines déjà parcouru et aucune ligne n'est ajoutée — aucune racine ne reçoit de clé `childs` (D11, prouvé par T04 et T05).
4. `db::bind_param()` relaie ses arguments par `call_user_func_array(array($this->stmt, "bind_param"), func_get_args())` (`admin/include/db.php:155-158`) ; `db::execute(GET_RESULT)` place le jeu de résultats dans `$db->rs` (`admin/include/db.php:167-174`). `func_get_args()` transmet des valeurs, alors que `mysqli_stmt::bind_param` exige des références : la liaison est refusée et l'exécution échoue (cas limite « Liaison des paramètres de l'arbre », D11).
5. Seuls deux niveaux sont demandés : une catégorie dont le parent n'est pas une racine existante n'apparaît jamais dans l'arbre. En pratique, seul le niveau racine est chargé (étape 3, D11).

### Affichage de la page publique des catégories

1. `category-list.php` inclut `common.php` (arbre chargé), pose `$curr_page = "categories"` puis inclut `templates/category-list.php` (`category-list.php:10-14`).
2. La vue inclut l'en-tête public, dont le menu met le lien « Categories » en page courante (`templates/layout/page-top.php:42`).
3. Arbre vide → le texte « Create Categories first! » (`templates/category-list.php:9`).
4. Sinon, pour chaque racine : ouverture d'un bloc `category-block` toutes les trois racines (`templates/category-list.php:13`), lien de la racine vers `ad-list.php?category=<slug>&pageID=0` (`:19-21`), puis un lien par sous-catégorie sur le même modèle si la racine porte une clé `childs` (`:23-31`) — jamais le cas sur la pile du legacy (D11) ; fermeture du bloc après la troisième racine ou la dernière, et un `<hr />` entre deux blocs (`:36-41`).
5. Les liens sont construits par `build_query_string()`, qui reprend les paramètres GET de la page courante (`admin/include/common.php:203-214`).
6. Colonne de droite et pied de page communs (`templates/category-list.php:53-55`).

### Liste d'administration et actions par lien

1. `admin/category-list.php` inclut `common.php` et la bibliothèque `Pager` (`admin/category-list.php:12-13`).
2. Garde : pas connecté ou identifiant différent de 1 → redirection vers `index.php` et arrêt (`admin/category-list.php:15-18`).
3. Niveau affiché : `$parent = (int) $_GET['parent']`, 0 par défaut (`:20`).
4. Si `d` est présent et positif → `Category::delete($d)` (`:22-27`), soit `DELETE FROM category WHERE 1=1 AND id='<d>' LIMIT 1` (`admin/include/db-table.php:226-245`).
5. Si `o` est présent → `$r = (int) $_GET['r']`, ramené à 1 s'il n'est pas nul, puis `Category::set_order($o, $parent, $r)` (`admin/category-list.php:29-34`).
6. Comptage du niveau : `Category::count(array('parent' => $parent))` (`:36`) ; pagination glissante de 10 lignes, variable de page `pageID<parent>`, paramètres d'action `o, r, d, t, e` exclus des liens de pagination (`:37-41`).
7. Lecture de la page : `Category::get_all(array('r.parent' => $parent), '', ($from - 1) . ", 10")` (`:43`), qui ajoute à chaque ligne le nombre d'enfants (`childcount`) par sous-requête (`admin/include/db-tree-table.php:75-80`).
8. Rendu : liens de pagination en tête s'il y a plus de 10 lignes (`admin/category-list.php:55`), tableau `Id | Name | Operations` (`:59-90`), « No records. » si le niveau est vide (`:69`), et par ligne les liens Edit, Delete (avec `confirm("Are you sure to delete?")`), Up, Down, et, pour une racine, `Subcategories(<n>)` (`:78-82`). Sous une racine, un lien « Up » de remontée au niveau racine retire les paramètres d'action (`:92`). Liens de pagination en pied (`:96`).

#### Déplacement d'un rang (`set_order`)

1. Lecture de la catégorie dans le niveau : `` SELECT id,`order` FROM category WHERE id=<o> AND parent=<parent> `` (`admin/include/db-tree-table.php:208-213`).
2. Recherche de la voisine : ordre strictement inférieur trié décroissant pour Up (`r=0`), strictement supérieur trié croissant pour Down (`r=1`), une seule ligne, dans le même parent (`admin/include/db-tree-table.php:205-220`).
3. Voisine trouvée → échange des deux valeurs `order` par deux `UPDATE` (`admin/include/db-tree-table.php:222-231`) ; sinon rien.

#### Suppression

La suppression ne lit ni les enfants ni les annonces : seule la ligne visée est effacée (`admin/category-list.php:22-27`, `admin/include/db-table.php:242-245`). La page se réaffiche sans message.

### Création d'une catégorie

1. `admin/category-create.php` inclut `common.php`, applique la garde d'administration (`admin/category-create.php:12-17`).
2. Bouton « Create » (`category_create`) : lecture de `parent` (entier), `name` et `slug` (espaces de bord retirés) (`:19-23`) ; contrôles du nom puis du slug (`:28-46`).
3. Tout est valide → `Category::create(array('name'=>…, 'slug'=>…), $p_parent)` (`:48-51`) :
   - `INSERT INTO category (id,parent,name,slug) VALUES ('', <parent>, '<name>', '<slug>')`, valeurs échappées par `escape()` (`admin/include/db-tree-table.php:26-35`) ;
   - lecture de `last_insert_id()` (`:37-40`) ;
   - `` SELECT MAX(`order`) FROM category WHERE parent=<parent> `` puis `` UPDATE category SET `order`=<max+1> WHERE id=<id> `` (`:42-48`).
4. Bouton « Generate » (`category_slug_generate`) : nom vide ou invalide → « Invalid name! » ; sinon `$p_slug = slug($p_name)` (`admin/category-create.php:54-69`). `$success` vaut `false` dans les deux cas : rien n'est enregistré et le formulaire réaffiche les saisies.
5. Lecture des racines pour la liste « Parent » : `Category::get_all(array('parent' => 0))` (`:71`).
6. Rendu : titre « Create Category » (`:85`, titre composé par `admin/include/common.php:53-63`), erreurs en liste `ul.errors` ou message de succès avec lien vers la fiche créée (`:90-96`), liste « Parent » (« None » + racines) (`:99-104`), champ Name (`:107-110`), champ Slug limité à 50 caractères par le navigateur et bouton Generate (`:112-116`), bouton Create (`:118-119`). Les saisies ne sont réaffichées qu'après un échec (`:103`, `:108`, `:113`).

### Modification d'une catégorie

1. `admin/category-edit.php` : garde d'administration (`admin/category-edit.php:12-17`).
2. `$g_id = (int) $_REQUEST['id']` (`:19`) ; lecture `Category::get_one($g_id)` (`:21`) ; identifiant positif inconnu → erreur « Category not exist. » (`:25-28`). Sans identifiant (ou id vide, 0), `$g_id = 0` : `get_one(0)` n'ajoute aucun filtre (`admin/include/db-table.php:94-99`) et renvoie la première catégorie dans l'ordre `order`, tous niveaux confondus (`admin/include/db-tree-table.php:62-80`, `admin/include/db-category.php:34`) ; `$exists` est vrai (`admin/category-edit.php:23`) dès que la table n'est pas vide.
3. Catégorie trouvée → valeurs initiales depuis la base et suffixe « ( id: N ) » ajouté au fil d'Ariane (`:30-37`).
4. Bouton « Reset » → le navigateur demande « Do you really want to reset the form? » (`:143`) ; sur refus rien n'est envoyé, sur accord `$_POST` est vidé : la page se réaffiche avec les valeurs en base (`:39`).
5. Bouton « Modify » (`category_edit`) sur une catégorie existante : lecture de `parent`, `name`, `slug` ; mêmes contrôles qu'à la création (`:41-68`).
6. Tout est valide → mise à jour de `name` et `slug` ; `parent` n'est ajouté que si la catégorie est déjà une sous-catégorie **et** que le parent posté est positif (`:70-76`). `TreeTable::update()` relit le parent actuel ; si le parent change, la catégorie reçoit `order = MAX(order du nouveau parent) + 1` (`admin/include/db-tree-table.php:147-186`). La catégorie est relue (`admin/category-edit.php:78`). Avec `$g_id = 0`, `TreeTable::update(0, …)` exécute `UPDATE … WHERE id=0`, qui ne touche aucune ligne ; le résultat n'est pas contrôlé et le succès s'affiche quand même (`admin/include/db-tree-table.php:181-185`, `admin/category-edit.php:106`) (D13).
7. Rendu : titre « Edit Category » suivi de « ( id: N ) » si elle existe (`:96`) — « ( id: 0 ) » pour la première catégorie ouverte sans identifiant —, erreurs ou « Category modified succesfuly. » (`:101-107`) ; sans catégorie trouvée (identifiant positif inconnu, ou table vide), un champ Id et un bouton « Edit » (`category_get`) (`:110-118`) ; sinon champ caché `id` (vide quand `$g_id = 0`, `:121`), liste « Parent » des racines **seulement pour une sous-catégorie** (`:123-129`), champs Name et Slug, boutons Modify et Reset (avec confirmation) (`:131-143`).

### Rendu du sélecteur de catégorie

1. Inclus par `templates/forms/ad-placement-form.php:71`, `templates/forms/ad-modification-form.php:68` et `templates/forms/user-profile-form.php:51`, le fragment lit la variable globale `$categories` (`templates/parts/select-category.php:1-20`).
2. Arbre vide → une seule option « Create a category first! » de valeur 0 (`templates/parts/select-category.php:3`).
3. Pour chaque racine, une option de valeur `id` ; puis, si `childs` est un tableau, une option par sous-catégorie préfixée de `&nbsp;&nbsp;-&nbsp;` (`templates/parts/select-category.php:4-17`) — jamais le cas sur la pile du legacy : seules les racines sont proposées (D11).
4. Présélection : l'option dont l'identifiant vaut `$p_category` si la variable existe ; sinon, pour un membre connecté, celle de sa catégorie préférée `User::get_prop('category')` (`templates/parts/select-category.php:6-7`, `:13-14`).

## Règles du métier

### Règles métier implémentées

| # | Règle | Source |
|---|---|---|
| R1 | L'arbre des catégories a deux niveaux : une racine a `parent = 0`, une sous-catégorie a pour parent une racine ; seuls ces deux niveaux sont demandés, et sur la pile du legacy seul le niveau racine est effectivement chargé dans l'arbre `$categories` (D11). | `admin/include/db-tree-table.php:124-134`, `admin/include/db.php:155-158`, `admin/include/db.php:169` |
| R2 | Au sein d'un même parent, les catégories s'affichent par valeur `order` croissante. | `admin/include/db-category.php:34`, `admin/include/db-tree-table.php:124`, `admin/include/db-tree-table.php:128` |
| R3 | Une catégorie créée est placée en dernier parmi ses sœurs : son `order` vaut le plus grand `order` du même parent plus un. | `admin/include/db-tree-table.php:42-48` |
| R4 | Le nom est obligatoire et ne peut contenir que des lettres, chiffres, `_`, `-` et espaces. | `admin/category-create.php:28-36`, `admin/category-edit.php:50-58` |
| R5 | Le slug est obligatoire et ne peut contenir que des lettres ASCII, chiffres, `_` et `-`. | `admin/category-create.php:38-46`, `admin/category-edit.php:60-68` |
| R6 | Ni le nom ni le slug ne sont contrôlés en unicité : deux catégories peuvent porter le même slug. | `admin/category-create.php:48-51`, `db-install.sql:84-91` |
| R7 | Le bouton « Generate » calcule le slug à partir du nom (translittération ASCII, minuscules, séparateurs ramenés à un tiret) sans rien enregistrer. | `admin/category-create.php:54-69`, `admin/include/common.php:139-151` |
| R8 | À la création, le parent proposé est « None » (racine) ou l'une des racines existantes. | `admin/category-create.php:71`, `admin/category-create.php:99-104` |
| R9 | À la modification, une racine reste une racine et une sous-catégorie ne peut que changer de racine, jamais devenir racine. *À confirmer* : règle voulue, ou limite de l'écran (aucune option « None » ni liste Parent pour une racine) ? | `admin/category-edit.php:74`, `admin/category-edit.php:123-129` |
| R10 | Une sous-catégorie qui change de parent est placée en dernier parmi ses nouvelles sœurs. | `admin/include/db-tree-table.php:169-179` |
| R11 | La suppression efface la seule catégorie visée, sans vérifier ses sous-catégories ni les annonces qui la référencent. | `admin/category-list.php:22-27`, `admin/include/db-table.php:226-245` |
| R12 | Monter ou descendre une catégorie échange sa valeur `order` avec celle de la sœur immédiatement avant ou après elle ; sans voisine, rien ne change. | `admin/category-list.php:29-34`, `admin/include/db-tree-table.php:201-232` |
| R13 | La liste d'administration montre un seul niveau de l'arbre à la fois, dix lignes par page, avec le nombre de sous-catégories de chaque racine. | `admin/category-list.php:20`, `admin/category-list.php:36-43`, `admin/category-list.php:82` |
| R14 | La page publique groupe les racines par trois et fait de chaque racine — et de chaque sous-catégorie chargée dans l'arbre, aucune sur la pile du legacy (D11) — un lien vers la liste des annonces filtrée par son slug. | `templates/category-list.php:13-41`, `templates/category-list.php:23-31` |
| R15 | Le sélecteur propose les racines et les sous-catégories chargées dans l'arbre — sur la pile du legacy, les racines seules (D11) —, toutes sélectionnables, et présélectionne la valeur saisie, à défaut la catégorie préférée du membre connecté. | `templates/parts/select-category.php:4-17` |
| R16 | Les trois écrans d'administration des catégories sont réservés au compte d'identifiant 1 ; tout autre visiteur est redirigé vers la page de connexion de l'administration. | `admin/category-list.php:15-18`, `admin/category-create.php:14-17`, `admin/category-edit.php:14-17` |
| R17 | L'écran de modification attend un identifiant. Sans identifiant, il ouvre la première catégorie dans l'ordre `order` (tous niveaux confondus) sous le titre « Edit Category ( id: 0 ) », dont « Modify » n'enregistre rien mais annonce un succès (D13) ; un identifiant inconnu affiche « Category not exist. » avec un champ Id et un bouton « Edit » pour en saisir un autre ; le champ Id seul n'apparaît sans identifiant que si la table est vide. | `admin/category-edit.php:19-28`, `admin/category-edit.php:96`, `admin/category-edit.php:110-121`, `admin/include/db-table.php:94-99` |
| R18 | Le bouton « Reset » de la modification, après la confirmation « Do you really want to reset the form? » du navigateur, réaffiche les valeurs enregistrées en abandonnant la saisie. | `admin/category-edit.php:39`, `admin/category-edit.php:143` |

### Cas limites

- **Racine sans sous-catégorie** : la clé `childs` est absente de l'arbre — sur la pile du legacy, pour toutes les racines (D11) ; la page publique la teste (`templates/category-list.php:23`), le sélecteur la lit sans test et lève une notice masquée pour chaque racine (`templates/parts/select-category.php:9`, D9).
- **Liaison des paramètres de l'arbre** : `db::bind_param()` transmet `func_get_args()` — des valeurs, non des références — à `mysqli_stmt::bind_param` par `call_user_func_array` (`admin/include/db.php:155-158`). Sous PHP 5.6 (`Dockerfile:1`), ce passage est refusé (« expected to be a reference ») : `execute()` échoue et `$db->rs` reste le jeu des racines déjà parcouru, si bien qu'aucune sous-catégorie n'est chargée (`admin/include/db-tree-table.php:130-134`, `admin/include/db.php:169`). Avéré sur l'application (T04, T05) : c'est le défaut D11 (`RA-06_public_category_list-04`). La même méthode sert `Region::get_tree()` (transverse `03_db_access`).
- **Nom accentué** : le motif du nom porte le modificateur `u` (`admin/category-create.php:28`) ; selon la version de PCRE embarquée, `\w` accepte ou non les lettres accentuées (« Électroménager »). À vérifier (`RA-01_admin_category_create-06`).
- **Motif du nom incompatible PCRE2** : `[\w- ]` (`admin/category-create.php:28`, `:62`, `admin/category-edit.php:50`) est accepté par PCRE 1 (PHP 5.6) comme un tiret littéral, mais refusé à la compilation par PCRE2 (PHP 7.3 et suivants, « invalid range in character class ») : à réécrire `[\w\- ]` lors d'une transposition.
- **Longueur** : aucune limite côté serveur ; le slug est limité à 50 caractères par l'attribut `maxlength` (`admin/category-create.php:113`, `admin/category-edit.php:137`), le nom pas du tout, alors que les deux colonnes font 50 caractères (`db-install.sql:86-87`) (D6).
- **Échec d'insertion non détecté** : le résultat de l'`INSERT` n'est pas contrôlé (`admin/include/db-tree-table.php:34-35`, `admin/include/db.php:131`) ; si la base refuse la ligne, `last_insert_id()` vaut 0 et l'écran affiche quand même « Category created succesfuly. » avec « ( id: 0 ) » (`admin/category-create.php:48-51`, `:95`).
- **Modification sans identifiant** : l'écran ouvre la première catégorie (ordre `order`, tous niveaux : une sous-catégorie si son ordre est le plus petit, avec alors la liste « Parent ») sous « ( id: 0 ) », avec un champ caché `id` vide (`admin/category-edit.php:19-23`, `:96`, `:121`) ; « Modify » renvoie `id=''`, soit 0, et `UPDATE … WHERE id=0` ne touche aucune ligne, mais « Category modified succesfuly. » s'affiche avec les valeurs saisies (`admin/category-edit.php:70-79`, `:106`, `admin/include/db-tree-table.php:181-185`) (D13).
- **Saisie réinjectée sans échappement** : après un échec de validation, le nom et le slug saisis sont réécrits tels quels dans `value='…'` (`admin/category-create.php:108`, `:113`, `admin/category-edit.php:132`, `:137`) ; une apostrophe ferme l'attribut et la suite devient du HTML (D12).
- **Génération de slug d'un nom vide ou invalide** : « Invalid name! » est affiché, et c'est la seule erreur possible de ce bouton (`admin/category-create.php:62-64`).
- **Génération réussie** : `$success` vaut `false` (`admin/category-create.php:59`), si bien qu'une liste d'erreurs vide `<ul class='errors'></ul>` est émise (`:90-94`) et que nom, slug et parent sont réaffichés (`:103`, `:108`, `:113`).
- **Paramètre `r` absent** : `(int) $_GET['r']` vaut 0, le déplacement se fait vers le haut (`admin/category-list.php:31`).
- **Identifiant de déplacement hors du niveau** : si `o` n'appartient pas au `parent` de l'URL, la catégorie n'est pas trouvée, la recherche de voisine compare `order` à une chaîne vide (`order > ''`, soit `order > 0` pour Down), et la première sœur trouvée reçoit `order = ''` — 0 en mode SQL non strict — tandis que l'autre `UPDATE` ne touche aucune ligne (`admin/include/db-tree-table.php:208-230`) (D3).
- **Ordres égaux** : la voisine est cherchée par comparaison stricte ; deux sœurs de même `order` ne peuvent plus être permutées entre elles (`admin/include/db-tree-table.php:216`) (D8).
- **Deux liens « Up »** : sous une racine, le lien de remontée au niveau racine porte le même libellé « Up » que le déplacement d'une ligne (`admin/category-list.php:80`, `:92`).
- **Liste d'un parent quelconque** : `?parent=<id>` accepte n'importe quel entier, y compris une sous-catégorie ou un identifiant inexistant ; la liste est alors vide (« No records. ») ou montre un troisième niveau invisible ailleurs (`admin/category-list.php:20`, `:43`, `:69`).
- **Slug en double et filtre des annonces** : le filtre de `ad-list.php` ne retient que la première catégorie portant le slug (`LIMIT 1`, `ad-list.php:81`) ; les annonces d'une catégorie homonyme ne sont pas trouvées par son lien (D4).

### Comportements conditionnels

- **Racine ou sous-catégorie à la modification** : la liste « Parent » n'est affichée que pour une sous-catégorie (`admin/category-edit.php:123-129`), et le parent n'est mis à jour que dans ce cas (`:74`).
- **Changement effectif de parent** : `order` n'est recalculé que si le parent posté diffère du parent actuel (`admin/include/db-tree-table.php:169-179`) ; sinon l'ordre est conservé.
- **Ligne racine ou non dans la liste d'administration** : le lien `Subcategories(<n>)` n'apparaît que pour une ligne de `parent = 0` (`admin/category-list.php:82`) ; le lien de remontée n'apparaît que sous une racine (`:92`).
- **Pagination** : les liens de pagination ne sont affichés en tête qu'au-delà de 10 lignes (`admin/category-list.php:55`).
- **Présélection du sélecteur** : valeur saisie prioritaire, puis catégorie préférée du membre connecté, sinon la première option (`templates/parts/select-category.php:6-7`).

### Règles de validation

| Champ | Contrainte | Message exact | Source |
|---|---|---|---|
| `name` (création, modification) | Non vide après suppression des espaces de bord | « The name field is required ! » | `admin/category-create.php:33-36`, `admin/category-edit.php:55-58` |
| `name` (création, modification) | Motif `/^[\w- ]*$/u` | « Invalid name! » | `admin/category-create.php:28-31`, `admin/category-edit.php:50-53` |
| `name` (bouton Generate) | Non vide et motif `/^[\w- ]*$/u` | « Invalid name! » | `admin/category-create.php:62-64` |
| `slug` (création, modification) | Non vide après suppression des espaces de bord | « The slug field is required ! » | `admin/category-create.php:43-46`, `admin/category-edit.php:65-68` |
| `slug` (création, modification) | Motif `/^[a-zA-Z0-9_-]*$/` | « Invalid slug! » | `admin/category-create.php:38-41`, `admin/category-edit.php:60-63` |
| `slug` | 50 caractères au plus, par l'attribut `maxlength` du navigateur seulement | aucun | `admin/category-create.php:113`, `admin/category-edit.php:137` |
| `parent` | Converti en entier, aucune vérification d'existence ni de niveau | aucun | `admin/category-create.php:21`, `admin/category-edit.php:43` |
| `id` (modification) | Entier ; s'il est positif, la catégorie doit exister ; absent, vide, 0, négatif ou non numérique (`?id=-5`, `?id=abc`) → la première catégorie est ouverte, sans erreur (titre « ( id: -5 ) » pour un négatif, et « Modify » y donne le même faux succès que D13, `admin/category-edit.php:96`, `admin/include/db-table.php:94-96`) | « Category not exist. » | `admin/category-edit.php:19-28` |

- Un formulaire soumis vide affiche ensemble « The name field is required ! » et « The slug field is required ! », dans cet ordre (`admin/category-create.php:33-46`).
- Le titre « Category » des messages vient du nom de script (`admin/include/common.php:57-62`) : « Category created succesfuly. » et « Category not exist. » (`admin/category-create.php:95`, `admin/category-edit.php:27`).

#### Défauts constatés

| # | Défaut | Criticité | Catégorie | Impact | Source |
|---|---|---|---|---|---|
| D1 | Supprimer une racine laisse ses sous-catégories avec un parent inexistant : elles restent en base sans être effacées, mais plus aucun lien de la liste d'administration n'y mène (seule l'URL `?parent=<id supprimé>` les montre) ; les annonces et profils qui référencent une catégorie supprimée gardent un identifiant mort. | Élevée | Intégrité des données | Modéré | `admin/category-list.php:22-27`, `admin/category-list.php:20`, `admin/category-list.php:82`, `admin/include/db-table.php:242-245` |
| D2 | La suppression et le déplacement s'exécutent sur un simple lien GET, sans jeton anti-CSRF ; la suppression n'est protégée que par une confirmation JavaScript. | Élevée | Sécurité | Limité | `admin/category-list.php:22-34`, `admin/category-list.php:79-81` |
| D3 | Les paramètres d'action (`d`, `o`, `r`) restent dans l'URL : recharger la page rejoue l'action, et les liens Edit, Delete, Up, Down et `Subcategories(n)` les recopient, si bien qu'ouvrir les sous-catégories après un « Down » relance le déplacement dans le mauvais niveau et force à 0 l'ordre de la première sous-catégorie. Retenu Moyenne : seul l'ordre d'affichage est altéré. | Moyenne | Intégrité des données | Limité | `admin/category-list.php:29-34`, `admin/category-list.php:78-82`, `admin/include/common.php:203-214`, `admin/include/db-tree-table.php:208-230` |
| D4 | Le slug n'est contrôlé en unicité ni par l'écran ni par la base ; deux catégories de même slug rendent le filtre des annonces ambigu (seule la première est retenue). | Moyenne | Intégrité des données | Modéré | `admin/category-create.php:38-51`, `admin/category-edit.php:60-76`, `db-install.sql:84-91`, `ad-list.php:81` |
| D5 | Le parent posté n'est pas vérifié côté serveur : une requête forgée crée ou déplace une catégorie sous une sous-catégorie, sous un identifiant inexistant ou sous elle-même, et la rend invisible partout sauf dans la liste d'administration de ce parent. | Moyenne | Intégrité des données | Limité | `admin/category-create.php:21`, `admin/category-create.php:50`, `admin/category-edit.php:43`, `admin/category-edit.php:74` |
| D6 | La longueur du nom n'est pas contrôlée et celle du slug ne l'est que par le navigateur, alors que les colonnes font 50 caractères : au-delà, la valeur est tronquée en silence (MySQL en mode non strict) au lieu d'être refusée. | Moyenne | Qualité | Limité | `admin/category-create.php:28-46`, `admin/category-create.php:108`, `admin/category-create.php:113`, `db-install.sql:86-87` |
| D7 | L'arbre des catégories est relu à chaque page, publique ou d'administration, par une requête des racines plus une requête par racine, qu'il soit affiché ou non. | Moyenne | Performance | Étendu | `admin/include/common.php:40`, `admin/include/db-tree-table.php:124-134` |
| D8 | La création insère la ligne sans `order` puis calcule l'ordre dans deux requêtes non atomiques : deux créations simultanées dans le même parent obtiennent le même ordre, que le déplacement ne sait plus départager. | Basse | Intégrité des données | Limité | `admin/include/db-tree-table.php:34-48`, `admin/include/db-tree-table.php:216` |
| D9 | Le sélecteur lit `$category['childs']` sans tester son existence : une notice est émise pour chaque racine sans sous-catégorie chargée — sur la pile du legacy, pour toutes les racines (D11) — (masquée par la configuration). | Basse | Qualité | Limité | `templates/parts/select-category.php:9` |
| D10 | Les messages de succès portent une faute d'orthographe (« succesfuly »). | Basse | Qualité | Limité | `admin/category-create.php:95`, `admin/category-edit.php:106` |
| D11 | Les sous-catégories ne sont jamais chargées dans l'arbre : `db::bind_param` transmet des valeurs là où `mysqli_stmt::bind_param` exige des références, l'exécution de la requête des enfants échoue sans erreur visible ; la page publique et tous les sélecteurs ne montrent que les racines, et aucune sous-catégorie ne peut être choisie dans les formulaires du site. | Élevée | Qualité | Étendu | `admin/include/db.php:155-158`, `admin/include/db.php:169`, `admin/include/db-tree-table.php:128-134`, `templates/category-list.php:23-31`, `templates/parts/select-category.php:9-17` |
| D12 | Après un échec de validation, le nom et le slug saisis sont réinjectés sans échappement dans l'attribut `value='…'` des écrans de création et de modification : XSS réfléchi dans l'administration, déclenchable depuis un autre site faute de jeton CSRF. Retenu Élevée et non Critique : la victime doit être l'administrateur connecté. | Élevée | Sécurité | Limité | `admin/category-create.php:108`, `admin/category-create.php:113`, `admin/category-edit.php:132`, `admin/category-edit.php:137` |
| D13 | Le résultat de la mise à jour n'est pas contrôlé : ouverte sans identifiant, la modification affiche « Category modified succesfuly. » et les valeurs saisies alors que `UPDATE … WHERE id=0` n'a touché aucune ligne ; la saisie est perdue. | Élevée | Intégrité des données | Limité | `admin/category-edit.php:19-23`, `admin/category-edit.php:70-79`, `admin/category-edit.php:106`, `admin/include/db-tree-table.php:181-185` |
| D14 | L'écran de modification fige la hiérarchie : une catégorie racine ne reçoit aucun champ Parent et une sous-catégorie n'a pas d'option « None », si bien qu'aucune ne peut changer de niveau (R9) ; jugé limite de l'écran, non voulue, à la relecture métier du 2026-11-24. | Moyenne | Qualité | Limité | `admin/category-edit.php:74`, `admin/category-edit.php:123-129` |

## Interfaces exposées

### Endpoints HTTP

| Méthode & chemin | Paramètres attendus | Réponse | Erreurs | Middlewares traversés |
|---|---|---|---|---|
| `GET /category-list.php` | aucun (les paramètres GET présents sont recopiés dans les liens) | 200, page HTML des catégories (`category-list.php:10-14`) | aucun | amorçage `common.php` (session, arbre, compteurs) |
| `GET /admin/category-list.php` | `$_GET['parent']` entier (défaut 0), `$_GET['pageID<parent>']` numéro de page (`admin/category-list.php:20`, `:39`) | 200, tableau HTML d'un niveau (`:59-90`) | 302 vers `index.php` si non administrateur (`:15-18`) | amorçage `common.php`, garde administrateur |
| `GET /admin/category-list.php?d=<id>` | `$_GET['d']` entier positif, `$_GET['t']` horodatage anti-cache ignoré (`:22-27`, `:79`) | 200, liste réaffichée sans message | 302 si non administrateur ; identifiant inconnu : aucune erreur | amorçage, garde administrateur ; aucun jeton CSRF |
| `GET /admin/category-list.php?o=<id>&r=<0\|1>` | `$_GET['o']` entier, `$_GET['r']` 0 = haut, sinon bas, `$_GET['parent']` niveau (`:29-34`, `:80-81`) | 200, liste réaffichée sans message | 302 si non administrateur ; sans voisine : aucune erreur | amorçage, garde administrateur ; aucun jeton CSRF |
| `GET /admin/category-create.php` | aucun | 200, formulaire de création (`admin/category-create.php:83-121`) | 302 si non administrateur (`:14-17`) | amorçage, garde administrateur |
| `POST /admin/category-create.php` (`category_create`) | corps urlencodé : `parent` entier, `name`, `slug` (`:19-23`) | 200, formulaire avec « Category created succesfuly. » et l'identifiant créé (`:95`) | 200 avec liste `ul.errors` si validation en échec (`:90-94`) ; 302 si non administrateur | amorçage, garde administrateur ; aucun jeton CSRF |
| `POST /admin/category-create.php` (`category_slug_generate`) | corps urlencodé : `parent`, `name` (`:54-57`) | 200, formulaire réaffiché avec le slug calculé (`:66`, `:113`) | 200 avec « Invalid name! » (`:62-64`) ; 302 si non administrateur | amorçage, garde administrateur |
| `GET /admin/category-edit.php` | `$_REQUEST['id']` entier, facultatif (`admin/category-edit.php:19`) | 200 : formulaire de modification (`:119-145`) ; sans id, celui de la première catégorie dans l'ordre `order`, titre « Edit Category ( id: 0 ) » (`:19-23`, `:96`) ; le formulaire de saisie d'Id seulement si la table est vide (`:110-118`) | 200 avec « Category not exist. » si l'id est inconnu (`:25-28`) ; 302 si non administrateur (`:14-17`) | amorçage, garde administrateur |
| `POST /admin/category-edit.php` (`category_get`) | corps : `id` (`:113-117`) ; le serveur ne lit jamais `category_get`, seul `$_REQUEST['id']` compte (`:19`) : un Id vide vaut 0 et ouvre la première catégorie au lieu de redemander un Id ; le bouton n'existe qu'après un identifiant inconnu (`?id=<id inconnu>`) ou sur une table vide (`:25-28`, `:110-118`) | 200, formulaire de modification de la catégorie | 200 avec « Category not exist. » ; 302 si non administrateur | amorçage, garde administrateur |
| `POST /admin/category-edit.php` (`category_edit`) | corps : `id`, `name`, `slug`, `parent` (sous-catégorie seulement) (`:41-45`, `:121-137`) | 200, « Category modified succesfuly. » (`:106`) | 200 avec liste `ul.errors` (`:102-105`) ; `id` vide ou 0 : 200 avec un faux succès, rien d'enregistré (D13) ; 302 si non administrateur | amorçage, garde administrateur ; aucun jeton CSRF |
| `POST /admin/category-edit.php` (`reset`) | corps : `id` (`:39`, `:143`) | 200, formulaire aux valeurs enregistrées | 302 si non administrateur | amorçage, garde administrateur |

### Contrôle d'accès

| Action ou route | `ACT-visitor` | `ACT-ad-link-holder` | `ACT-member` | `ACT-admin` | Contrôle |
|---|---|---|---|---|---|
| Voir la page publique des catégories | oui | oui | oui | oui | aucun contrôle, page publique par conception (`category-list.php:10-14`) |
| Voir le sélecteur de catégorie (dans les formulaires de dépôt, modification d'annonce, profil) | selon la page hôte | selon la page hôte | selon la page hôte | selon la page hôte | aucun contrôle propre ; celui de la page qui l'inclut (`templates/parts/select-category.php:1`) |
| Lister les catégories en administration | non (302) | non (302) | non (302) | oui | `admin/category-list.php:15-18` |
| Supprimer une catégorie (`?d=`) | non (302) | non (302) | non (302) | oui, toute catégorie | `admin/category-list.php:15-18` |
| Déplacer une catégorie (`?o=&r=`) | non (302) | non (302) | non (302) | oui | `admin/category-list.php:15-18` |
| Créer une catégorie | non (302) | non (302) | non (302) | oui | `admin/category-create.php:14-17` |
| Modifier une catégorie | non (302) | non (302) | non (302) | oui | `admin/category-edit.php:14-17` |

- L'administrateur est le seul compte d'identifiant 1 ; il n'existe pas de rôle (`admin/category-list.php:15`). Aucune restriction de périmètre : toute catégorie peut être modifiée, déplacée ou supprimée.

### Pages & routes frontend

| Route | Composant racine | Composants enfants | Gardes | États visuels | Source |
|---|---|---|---|---|---|
| `/category-list.php` | `category-list.php` | `templates/category-list.php`, `templates/layout/page-top.php`, `templates/layout/page-right.php`, `templates/layout/page-footer.php` | aucune | liste par blocs ; vide (« Create Categories first! ») ; pas d'état de chargement ni d'erreur | `category-list.php:10-14`, `templates/category-list.php:1-55` |
| `/admin/category-list.php` | `admin/category-list.php` | `admin/page-header.php`, `admin/page-left.php`, `admin/page-footer.php`, `Pager` | administrateur (id 1), sinon redirection `index.php` | tableau ; vide (« No records. ») ; pagination ; aucun message après suppression ou déplacement | `admin/category-list.php:12-106` |
| `/admin/category-create.php` | `admin/category-create.php` | `admin/page-header.php`, `admin/page-left.php`, `admin/page-footer.php` | administrateur (id 1), sinon redirection `index.php` | formulaire ; erreurs `ul.errors` ; succès `p.success` avec lien vers la fiche | `admin/category-create.php:12-127` |
| `/admin/category-edit.php` | `admin/category-edit.php` | `admin/page-header.php`, `admin/page-left.php`, `admin/page-footer.php` | administrateur (id 1), sinon redirection `index.php` | sans id : première catégorie sous « ( id: 0 ) » ; saisie d'Id (table vide) ; inexistante (avec champ Id) ; formulaire racine ou sous-catégorie ; erreurs ; succès | `admin/category-edit.php:12-153` |
| fragment `templates/parts/select-category.php` | `templates/parts/select-category.php` | aucun | celles de la page hôte | liste remplie ; vide (« Create a category first! ») | `templates/parts/select-category.php:1-20` |

### Écrans et états

| Écran | État | Feature | Comment l'atteindre | Ce qui l'atteste | Règle | Source |
|---|---|---|---|---|---|---|
| `categories` | `defaut` | `06_public_category_list` | Ouvrir la page « Categories » du site | Les catégories racines s'affichent en liens (données d'exemple : « Dummy Category ») ; aucune sous-catégorie n'apparaît sur la pile du legacy (D11) | R14, D11 | `templates/category-list.php:11-42` |
| `categories` | `vide` | `06_public_category_list` | Ouvrir la page sans aucune catégorie en base — à fournir (base vide) | « Create Categories first! » | R14 | `templates/category-list.php:9` |
| `admin-categories` | `racines` | `02_admin_category_list` | Administrateur connecté, ouvrir la liste des catégories | Tableau « Id / Name / Operations », lien « Subcategories( » sur chaque racine | R13 | `admin/category-list.php:59-82` |
| `admin-categories` | `sous-categories` | `02_admin_category_list` | Depuis la liste, cliquer « Subcategories(n) » d'une racine | Les sous-catégories de la racine, sans lien « Subcategories », et un lien « Up » de remontée sous le tableau | R13 | `admin/category-list.php:82`, `admin/category-list.php:92` |
| `admin-categories` | `vide` | `02_admin_category_list` | Ouvrir les sous-catégories d'une racine qui n'en a pas | « No records. » | R13 | `admin/category-list.php:69` |
| `admin-categories` | `acces-refuse` | `02_admin_category_list` | Ouvrir la liste sans être connecté comme administrateur | La page de connexion de l'administration s'affiche (titre « Login ») | R16 | `admin/category-list.php:15-18` |
| `admin-categories` | `suppression` | `04_admin_category_delete` | Supprimer une racine qui a une sous-catégorie | Aucun message ; la ligne disparaît de la liste | R11, D1, D2 | `admin/category-list.php:22-27` |
| `admin-categories` | `deplacement-haut` | `05_admin_category_order` | Cliquer « Up » sur une catégorie qui a une sœur avant elle | Aucun message ; la catégorie passe avant sa voisine | R12 | `admin/category-list.php:29-34` |
| `admin-categories` | `rechargement-deplacement` | `05_admin_category_order` | Cliquer « Up » puis recharger la page | Aucun message ; la catégorie remonte d'un rang de plus, au-dessus de la sœur qui la précédait | D3 | `admin/category-list.php:29-34` |
| `admin-categories` | `lien-sous-categories` | `05_admin_category_order` | Cliquer « Down » sur une racine, puis « Subcategories(n) » de cette racine | Les sous-catégories s'affichent ; la première a désormais l'ordre 0 | D3 | `admin/category-list.php:82`, `admin/include/db-tree-table.php:215-230` |
| `admin-categorie-creation` | `defaut` | `01_admin_category_create` | Administrateur connecté, ouvrir « Create » du menu Category | Titre « Create Category », champs Parent, Name, Slug, boutons Generate et Create | R8 | `admin/category-create.php:85-119` |
| `admin-categorie-creation` | `vide-soumis` | `01_admin_category_create` | Cliquer « Create » sans rien saisir | « The name field is required ! » et « The slug field is required ! » | R4, R5 | `admin/category-create.php:33-46` |
| `admin-categorie-creation` | `nom-invalide` | `01_admin_category_create` | Saisir un nom contenant « & » et un slug valide, cliquer « Create » | « Invalid name! » | R4 | `admin/category-create.php:28-31` |
| `admin-categorie-creation` | `slug-invalide` | `01_admin_category_create` | Saisir un nom valide et un slug contenant une espace, cliquer « Create » | « Invalid slug! » | R5 | `admin/category-create.php:38-41` |
| `admin-categorie-creation` | `slug-genere` | `01_admin_category_create` | Saisir « Maison Jardin », cliquer « Generate » | Le champ Slug contient « maison-jardin », le nom est conservé, aucun message de succès | R7 | `admin/category-create.php:54-69`, `admin/category-create.php:113` |
| `admin-categorie-creation` | `generation-nom-invalide` | `01_admin_category_create` | Cliquer « Generate » sans nom | « Invalid name! » | R7 | `admin/category-create.php:62-64` |
| `admin-categorie-creation` | `succes` | `01_admin_category_create` | Saisir un nom et un slug valides, parent « None », cliquer « Create » | « Category created succesfuly. » suivi de « ( id: N ) » | R3 | `admin/category-create.php:95` |
| `admin-categorie-creation` | `succes-sous-categorie` | `01_admin_category_create` | Choisir une racine comme parent, saisir nom et slug, cliquer « Create » | « Category created succesfuly. » | R3, R8 | `admin/category-create.php:50`, `admin/category-create.php:95` |
| `admin-categorie-modification` | `saisie-id` | `03_admin_category_edit` | Ouvrir « Edit » du menu Category sans identifiant alors qu'aucune catégorie n'existe — à fournir (base vide) | Titre « Edit Category » sans « ( id: … ) », un champ Id et un bouton « Edit » | R17 | `admin/category-edit.php:21-23`, `admin/category-edit.php:110-118` |
| `admin-categorie-modification` | `sans-id` | `03_admin_category_edit` | Ouvrir « Edit » du menu Category sans identifiant | Titre « Edit Category ( id: 0 ) », formulaire de la première catégorie dans l'ordre `order`, sans champ Id | R17 | `admin/category-edit.php:19-23`, `admin/category-edit.php:96`, `admin/category-edit.php:121` |
| `admin-categorie-modification` | `faux-succes` | `03_admin_category_edit` | Depuis l'écran ouvert sans identifiant, saisir un nom et un slug valides, cliquer « Modify » | « Category modified succesfuly. » ; rien n'est enregistré | R17, D13 | `admin/category-edit.php:70-79`, `admin/category-edit.php:106` |
| `admin-categorie-modification` | `inexistante` | `03_admin_category_edit` | Ouvrir l'écran avec un identifiant qui n'existe pas (lien `category-edit.php?id=<id inconnu>`) | « Category not exist. », un champ Id et un bouton « Edit » | R17 | `admin/category-edit.php:25-28`, `admin/category-edit.php:110-118` |
| `admin-categorie-modification` | `racine` | `03_admin_category_edit` | Ouvrir la modification d'une racine (« Edit » depuis la liste) | Titre « Edit Category ( id: N ) », champs Name et Slug, pas de champ Parent | R9 | `admin/category-edit.php:96`, `admin/category-edit.php:123-137` |
| `admin-categorie-modification` | `sous-categorie` | `03_admin_category_edit` | Ouvrir la modification d'une sous-catégorie | Champ « Parent » listant les racines, la racine actuelle sélectionnée | R9 | `admin/category-edit.php:123-129` |
| `admin-categorie-modification` | `vide-soumis` | `03_admin_category_edit` | Vider le nom et le slug, cliquer « Modify » | « The name field is required ! » et « The slug field is required ! » | R4, R5 | `admin/category-edit.php:55-68` |
| `admin-categorie-modification` | `succes` | `03_admin_category_edit` | Modifier le nom d'une catégorie, cliquer « Modify » | « Category modified succesfuly. » | R9 | `admin/category-edit.php:106` |
| `admin-categorie-modification` | `changement-parent` | `03_admin_category_edit` | Sur une sous-catégorie, choisir une autre racine, cliquer « Modify » | « Category modified succesfuly. » et la nouvelle racine sélectionnée | R10 | `admin/category-edit.php:74-76`, `admin/category-edit.php:126` |

- Le sélecteur `07_category_selector` n'a pas d'écran propre : ses états (liste remplie, « Create a category first! ») se voient dans les écrans de dépôt d'annonce et de profil, rattachés à `11_ads` et `10_users`.

## Scénarios et règles d'acceptation

### `01_admin_category_create` — Création d'une catégorie

**SC-01_admin_category_create-01 — Créer une catégorie**
- **Acteur** : `ACT-admin`
- **Déclencheur** : bouton « Create » de l'écran de création
- **Préconditions** : administrateur connecté (compte n° 1)
- **Étapes** : ouvrir l'écran de création ; choisir le parent (« None » ou une racine) ; saisir le nom et le slug ; valider.
- **Résultat attendu** : message « Category created succesfuly. » avec l'identifiant créé en lien vers sa fiche ; formulaire vidé.
- **Postconditions** : une ligne de plus dans `category`, avec le parent choisi et un ordre égal au plus grand ordre de ses sœurs plus un.
- **Variantes et erreurs** : champs vides, nom ou slug invalides → liste d'erreurs, saisies conservées (sans échappement, D12), rien d'enregistré ; visiteur non administrateur → page de connexion de l'administration.
- **Source** : `admin/category-create.php:19-51`, `admin/include/db-tree-table.php:22-51`

- `RA-01_admin_category_create-01` — Étant donné l'administrateur sur l'écran de création, quand il crée « Maison » au slug « maison » sans parent, alors « Category created succesfuly. ( id: N ) » s'affiche et la catégorie est une racine placée après les racines existantes — *observé*
- `RA-01_admin_category_create-02` — Étant donné une racine existante, quand l'administrateur la choisit comme parent et crée une catégorie, alors la nouvelle catégorie est une sous-catégorie de cette racine, placée après ses sœurs — *observé*
- `RA-01_admin_category_create-03` — Étant donné le formulaire vide, quand l'administrateur clique « Create », alors s'affichent « The name field is required ! » puis « The slug field is required ! » et rien n'est enregistré — *observé*
- `RA-01_admin_category_create-04` — Étant donné un nom contenant « & » (« Maison & Jardin »), quand l'administrateur valide, alors « Invalid name! » s'affiche — *observé*
- `RA-01_admin_category_create-05` — Étant donné un slug contenant une espace, quand l'administrateur valide, alors « Invalid slug! » s'affiche — *observé*
- `RA-01_admin_category_create-06` — Étant donné un nom accentué (« Électroménager »), quand l'administrateur valide, alors la catégorie est créée (l'acceptation des lettres accentuées dépend de la bibliothèque d'expressions régulières du serveur) — *observé — confirmé par PO et Tech lead, 2026-11-25*
- `RA-01_admin_category_create-07` — Étant donné une catégorie de slug « maison », quand l'administrateur crée une autre catégorie au même slug, alors elle est créée sans avertissement (D4) — *non voulue — à corriger : slug unique (contrainte en base) ; un doublon est refusé avec « This slug is already used. » (409) — décidé par PO et Tech lead, 2026-11-25, atelier métier*
- `RA-01_admin_category_create-08` — Étant donné une requête forgée dont le parent est un identifiant inexistant ou une sous-catégorie, quand elle est envoyée, alors la catégorie est créée sous ce parent et n'apparaît ni sur la page publique ni dans les sélecteurs (D5) — *non voulue — à corriger : le serveur vérifie le parent, vide (racine) ou catégorie racine existante, sinon refus en erreur de validation (422) — décidé par PO et Tech lead, 2026-11-25, atelier métier*
- `RA-01_admin_category_create-09` — Étant donné un nom de plus de 50 caractères, quand l'administrateur valide, alors la catégorie est créée avec un nom tronqué à 50 caractères, sans message (D6) — *non voulue — à corriger : nom et slug limités à 50 caractères côté serveur ; au-delà, refus avec un message de validation, sans troncature — décidé par PO et Tech lead, 2026-11-25, atelier métier*
- `RA-01_admin_category_create-10` — Étant donné un visiteur ou un membre, quand il ouvre l'écran de création ou y poste un formulaire, alors il est redirigé vers la connexion de l'administration et rien n'est créé — *observé*
- `RA-01_admin_category_create-13` — Étant donné une création refusée, quand le formulaire se réaffiche, alors le parent, le nom et le slug saisis sont conservés ; après un succès, les champs sont vides — *observé*
- `RA-01_admin_category_create-14` — Étant donné un nom contenant une apostrophe suivie d'un attribut HTML (« x' data-xss='1 »), quand la création est refusée, alors la saisie est réécrite telle quelle dans l'attribut `value` du champ, qui reçoit l'attribut injecté (D12) — *non voulue — à corriger : la saisie est réaffichée échappée, comme une valeur de champ ordinaire ; aucun attribut ni balise n’est interprété — décidé par PO et Tech lead, 2026-11-25, atelier métier*

**SC-01_admin_category_create-02 — Générer le slug depuis le nom**
- **Acteur** : `ACT-admin`
- **Déclencheur** : bouton « Generate » à côté du champ Slug
- **Préconditions** : administrateur connecté, un nom saisi
- **Étapes** : saisir le nom ; cliquer « Generate ».
- **Résultat attendu** : le formulaire se réaffiche avec le nom saisi et le slug calculé (minuscules, accents translittérés, espaces et séparateurs remplacés par un tiret).
- **Postconditions** : rien n'est enregistré.
- **Variantes et erreurs** : nom vide ou invalide → « Invalid name! ».
- **Source** : `admin/category-create.php:54-69`, `admin/include/common.php:139-151`

- `RA-01_admin_category_create-11` — Étant donné le nom « Maison Jardin », quand l'administrateur clique « Generate », alors le champ Slug contient « maison-jardin », le nom est conservé et aucune catégorie n'est créée — *observé*
- `RA-01_admin_category_create-12` — Étant donné un nom vide, quand l'administrateur clique « Generate », alors « Invalid name! » s'affiche — *observé*

### `02_admin_category_list` — Liste d'administration des catégories

**SC-02_admin_category_list-01 — Parcourir l'arbre en administration**
- **Acteur** : `ACT-admin`
- **Déclencheur** : entrée « List » du menu Category
- **Préconditions** : administrateur connecté
- **Étapes** : ouvrir la liste (racines) ; cliquer « Subcategories(n) » d'une racine ; revenir par « Up ».
- **Résultat attendu** : un tableau Id / Name / Operations, dix lignes par page, trié par ordre ; pour une racine, le nombre de sous-catégories.
- **Postconditions** : aucune.
- **Variantes et erreurs** : niveau vide → « No records. » ; plus de dix lignes → liens de pagination en tête et en pied ; non administrateur → connexion de l'administration.
- **Source** : `admin/category-list.php:20-96`

- `RA-02_admin_category_list-01` — Étant donné des catégories racines, quand l'administrateur ouvre la liste, alors il voit les racines dans leur ordre, chacune avec Edit, Delete, Up, Down et « Subcategories(n) » où n est son nombre de sous-catégories — *observé*
- `RA-02_admin_category_list-02` — Étant donné une racine qui a des sous-catégories, quand l'administrateur clique « Subcategories(n) », alors seules ses sous-catégories s'affichent, sans lien « Subcategories », et un lien « Up » ramène aux racines — *observé*
- `RA-02_admin_category_list-03` — Étant donné une racine sans sous-catégorie, quand l'administrateur ouvre ses sous-catégories, alors « No records. » s'affiche — *observé*
- `RA-02_admin_category_list-04` — Étant donné plus de dix catégories dans un niveau, quand l'administrateur ouvre ce niveau, alors dix lignes s'affichent et des liens de pagination apparaissent au-dessus et en dessous du tableau — *observé*
- `RA-02_admin_category_list-05` — Étant donné un visiteur ou un membre, quand il ouvre la liste d'administration, alors il est redirigé vers la connexion de l'administration — *observé*

### `03_admin_category_edit` — Modification d'une catégorie

**SC-03_admin_category_edit-01 — Modifier une catégorie**
- **Acteur** : `ACT-admin`
- **Déclencheur** : lien « Edit » de la liste, ou lien `category-edit.php?id=<id>`
- **Préconditions** : administrateur connecté
- **Étapes** : ouvrir la catégorie ; modifier nom et slug (et, pour une sous-catégorie, la racine) ; cliquer « Modify ».
- **Résultat attendu** : « Category modified succesfuly. », les nouvelles valeurs affichées.
- **Postconditions** : nom et slug mis à jour ; une sous-catégorie qui change de racine passe en dernier de ses nouvelles sœurs.
- **Variantes et erreurs** : sans identifiant → la première catégorie s'ouvre sous « ( id: 0 ) », et « Modify » y affiche un succès sans rien enregistrer (D13) ; table vide → champ Id ; identifiant inconnu → « Category not exist. » et champ Id ; champs invalides → mêmes messages qu'à la création ; « Reset » → valeurs enregistrées réaffichées ; non administrateur → connexion de l'administration.
- **Source** : `admin/category-edit.php:19-145`, `admin/include/db-tree-table.php:147-186`

- `RA-03_admin_category_edit-01` — Étant donné l'administrateur et au moins une catégorie en base, quand il ouvre l'écran de modification sans identifiant, alors la première catégorie dans l'ordre `order` (tous niveaux) s'ouvre sous le titre « Edit Category ( id: 0 ) », sans champ Id — *observé*
- `RA-03_admin_category_edit-02` — Étant donné un identifiant qui n'existe pas, quand l'administrateur l'ouvre, alors « Category not exist. » s'affiche avec le champ Id — *observé*
- `RA-03_admin_category_edit-03` — Étant donné une racine, quand l'administrateur l'ouvre, alors aucun champ Parent n'est proposé, et la modification du nom affiche « Category modified succesfuly. » — *observé*
- `RA-03_admin_category_edit-04` — Étant donné une sous-catégorie, quand l'administrateur choisit une autre racine et valide, alors elle est rattachée à cette racine et placée après ses nouvelles sœurs — *observé*
- `RA-03_admin_category_edit-05` — Étant donné une sous-catégorie, quand l'administrateur la modifie, alors il ne peut pas en faire une racine (la liste Parent ne propose pas « None ») — *observé*
- `RA-03_admin_category_edit-06` — Étant donné une racine, quand l'administrateur la modifie, alors elle ne peut pas devenir une sous-catégorie — *observé*
- `RA-03_admin_category_edit-07` — Étant donné le nom et le slug vidés, quand l'administrateur clique « Modify », alors s'affichent « The name field is required ! » et « The slug field is required ! » et rien n'est modifié — *observé*
- `RA-03_admin_category_edit-08` — Étant donné une saisie en cours, quand l'administrateur clique « Reset » et confirme, alors les valeurs enregistrées sont réaffichées — *observé*
- `RA-03_admin_category_edit-09` — Étant donné une requête forgée sur une sous-catégorie dont le parent est un identifiant inexistant, une autre sous-catégorie ou elle-même, quand elle est envoyée, alors la modification est acceptée et la catégorie disparaît de l'arbre (D5) — *non voulue — à corriger : le serveur vérifie le parent, catégorie racine existante et autre que la catégorie elle-même, sinon refus en erreur de validation (422) — décidé par PO et Tech lead, 2026-11-25, atelier métier*
- `RA-03_admin_category_edit-10` — Étant donné un visiteur ou un membre, quand il ouvre l'écran de modification, alors il est redirigé vers la connexion de l'administration — *observé*
- `RA-03_admin_category_edit-11` — Étant donné l'écran ouvert sans identifiant, quand l'administrateur modifie le nom et le slug et clique « Modify », alors « Category modified succesfuly. » s'affiche mais aucune catégorie n'est modifiée (D13) — *non voulue — à corriger : la modification vise toujours une catégorie existante ; un identifiant absent ou inconnu renvoie 404 « catégorie introuvable », jamais un faux succès — décidé par PO et Tech lead, 2026-11-25, atelier métier*
- `RA-03_admin_category_edit-12` — Étant donné aucune catégorie en base, quand l'administrateur ouvre l'écran sans identifiant, alors un champ Id et un bouton « Edit » s'affichent — *observé*
- `RA-03_admin_category_edit-13` — Étant donné un nom contenant une apostrophe suivie d'un attribut HTML, quand la modification est refusée, alors la saisie est réécrite telle quelle dans l'attribut `value` du champ (D12) — *non voulue — à corriger : la saisie est réaffichée échappée, comme une valeur de champ ordinaire ; aucun attribut ni balise n’est interprété — décidé par PO et Tech lead, 2026-11-25, atelier métier*

### `04_admin_category_delete` — Suppression d'une catégorie

**SC-04_admin_category_delete-01 — Supprimer une catégorie**
- **Acteur** : `ACT-admin`
- **Déclencheur** : lien « Delete » d'une ligne de la liste
- **Préconditions** : administrateur connecté, la catégorie affichée dans la liste
- **Étapes** : cliquer « Delete » ; confirmer « Are you sure to delete? ».
- **Résultat attendu** : la liste se réaffiche sans la catégorie, sans message.
- **Postconditions** : la ligne est supprimée de `category` ; ses sous-catégories, les annonces et les profils qui la référencent sont conservés tels quels.
- **Variantes et erreurs** : refus de la confirmation → rien ; identifiant inconnu → rien, sans message ; non administrateur → connexion de l'administration.
- **Source** : `admin/category-list.php:22-27`, `admin/category-list.php:79`, `admin/include/db-table.php:226-245`

- `RA-04_admin_category_delete-01` — Étant donné une catégorie sans sous-catégorie, quand l'administrateur clique « Delete » et confirme, alors elle disparaît de la liste, sans message — *observé*
- `RA-04_admin_category_delete-02` — Étant donné une racine qui a des sous-catégories, quand l'administrateur la supprime, alors ses sous-catégories restent en base mais n'apparaissent plus nulle part sur le site (D1) — *non voulue — à corriger : une racine qui a des sous-catégories ne peut pas être supprimée : refus 409, avec un message qui demande de supprimer ou de déplacer ses sous-catégories d’abord — décidé par PO et Tech lead, 2026-11-25, atelier métier*
- `RA-04_admin_category_delete-03` — Étant donné des annonces classées dans une catégorie, quand l'administrateur la supprime, alors la suppression est acceptée et les annonces gardent une catégorie qui n'existe plus (D1) — *non voulue — à corriger : une catégorie qui a des annonces ne peut pas être supprimée : refus 409 avec le nombre d’annonces concernées ; une clé étrangère en base empêche tout identifiant mort — décidé par PO et Tech lead, 2026-11-25, atelier métier*
- `RA-04_admin_category_delete-04` — Étant donné l'administrateur connecté, quand il ouvre un lien `category-list.php?d=<id>` (par exemple depuis une autre page), alors la catégorie est supprimée sans confirmation ni jeton (D2) — *non voulue — à corriger : la suppression passe par un appel DELETE de l’API authentifié par JWT dans l’en-tête, jamais par un GET, après confirmation dans l’écran — décidé par PO et Tech lead, 2026-11-25, atelier métier*
- `RA-04_admin_category_delete-05` — Étant donné un visiteur ou un membre, quand il ouvre un lien de suppression, alors il est redirigé vers la connexion de l'administration et rien n'est supprimé — *observé*

### `05_admin_category_order` — Réordonnancement des catégories

**SC-05_admin_category_order-01 — Déplacer une catégorie d'un rang**
- **Acteur** : `ACT-admin`
- **Déclencheur** : lien « Up » ou « Down » d'une ligne de la liste
- **Préconditions** : administrateur connecté, au moins deux catégories dans le niveau
- **Étapes** : cliquer « Up » (ou « Down ») sur une ligne.
- **Résultat attendu** : la catégorie échange sa place avec sa voisine immédiate ; la liste se réaffiche sans message.
- **Postconditions** : les valeurs `order` des deux catégories sont échangées.
- **Variantes et erreurs** : première ligne et « Up », dernière et « Down » → rien ; recharger la page rejoue le déplacement ; non administrateur → connexion de l'administration.
- **Source** : `admin/category-list.php:29-34`, `admin/include/db-tree-table.php:201-232`

- `RA-05_admin_category_order-01` — Étant donné deux catégories voisines A puis B, quand l'administrateur clique « Up » sur B, alors B s'affiche avant A — *observé*
- `RA-05_admin_category_order-02` — Étant donné deux catégories voisines A puis B, quand l'administrateur clique « Down » sur A, alors A s'affiche après B — *observé*
- `RA-05_admin_category_order-03` — Étant donné la première catégorie d'un niveau, quand l'administrateur clique « Up », alors rien ne change ; de même pour « Down » sur la dernière — *observé*
- `RA-05_admin_category_order-04` — Étant donné un déplacement qui vient d'être fait, quand l'administrateur recharge la page, alors le déplacement est rejoué (D3) — *non voulue — à corriger : un déplacement est un appel API (POST ou PATCH) déclenché par le bouton ; l’URL ne porte jamais l’action et recharger la page ne rejoue rien — décidé par PO et Tech lead, 2026-11-25, atelier métier*
- `RA-05_admin_category_order-05` — Étant donné un « Down » qui vient d'être fait sur une racine, quand l'administrateur clique « Subcategories(n) » de cette racine, alors la première de ses sous-catégories voit son ordre forcé à 0 (D3) — *non voulue — à corriger : les liens de navigation (Subcategories, Edit) ne portent aucune action ; ouvrir les sous-catégories ne modifie jamais un ordre — décidé par PO et Tech lead, 2026-11-25, atelier métier*
- `RA-05_admin_category_order-06` — Étant donné deux sœurs de même ordre, quand l'administrateur clique « Up » sur l'une, alors elles ne sont pas permutées entre elles (D8) — *non voulue — à corriger : l’ordre est calculé de façon atomique à la création, deux sœurs n’ont jamais le même ordre et Up/Down permutent toujours deux voisines ; les ex-aequo existants sont renumérotés à la reprise des données — décidé par PO et Tech lead, 2026-11-25, atelier métier*
- `RA-05_admin_category_order-07` — Étant donné un visiteur ou un membre, quand il ouvre un lien de déplacement, alors il est redirigé vers la connexion de l'administration et l'ordre ne change pas — *observé*

### `06_public_category_list` — Page publique des catégories

**SC-06_public_category_list-01 — Consulter les catégories**
- **Acteur** : `ACT-visitor` (de même `ACT-ad-link-holder`, `ACT-member`, `ACT-admin`)
- **Déclencheur** : lien « Categories » du menu du site
- **Préconditions** : aucune
- **Étapes** : ouvrir la page ; cliquer une catégorie ou une sous-catégorie.
- **Résultat attendu** : les racines par blocs de trois, chacune suivie de ses sous-catégories (aucune sur la pile du legacy, D11) ; chaque lien ouvre la liste des annonces de la catégorie (`ad-list.php?category=<slug>&pageID=0`).
- **Postconditions** : aucune.
- **Variantes et erreurs** : aucune catégorie → « Create Categories first! ».
- **Source** : `category-list.php:10-14`, `templates/category-list.php:9-42`

- `RA-06_public_category_list-01` — Étant donné les racines « Dummy Category » et sa sous-catégorie « Sub Category », quand un visiteur ouvre la page des catégories, alors « Dummy Category » est un lien vers `ad-list.php?category=dummy-category&pageID=0` et « Sub Category » n'est pas listée sous elle, aucune sous-catégorie n'étant chargée (D11) — *observé*
- `RA-06_public_category_list-02` — Étant donné aucune catégorie en base, quand un visiteur ouvre la page, alors « Create Categories first! » s'affiche — *observé*
- `RA-06_public_category_list-03` — Étant donné une catégorie dont le parent n'est pas une racine existante, quand un visiteur ouvre la page, alors elle n'apparaît pas — *observé*
- `RA-06_public_category_list-04` — Étant donné des sous-catégories en base, quand la page est affichée sur la pile PHP 5.6 du legacy, alors aucune sous-catégorie n'est chargée ni affichée : la liaison des paramètres de la requête des enfants échoue (D11) — *observé*
- `RA-06_public_category_list-05` — Étant donné n'importe quel internaute, connecté ou non, quand il ouvre la page, alors elle s'affiche sans contrôle d'accès — *observé*

### `07_category_selector` — Sélecteur de catégorie

**SC-07_category_selector-01 — Choisir une catégorie dans un formulaire**
- **Acteur** : `ACT-visitor` (dépôt d'annonce), `ACT-ad-link-holder` (modification d'annonce), `ACT-member` (dépôt, profil)
- **Déclencheur** : affichage du formulaire de dépôt, de modification d'annonce ou de profil
- **Préconditions** : la page hôte est accessible à l'acteur
- **Étapes** : ouvrir le formulaire ; dérouler la liste « Category ».
- **Résultat attendu** : chaque racine, suivie de ses sous-catégories en retrait (« - ») — aucune sur la pile du legacy (D11) —, toutes sélectionnables ; présélection sur la valeur déjà saisie, sinon sur la catégorie préférée du membre connecté.
- **Postconditions** : aucune (la valeur choisie est traitée par la page hôte).
- **Variantes et erreurs** : aucune catégorie → seule option « Create a category first! » (valeur 0).
- **Source** : `templates/parts/select-category.php:1-20`

- `RA-07_category_selector-01` — Étant donné l'arbre d'exemple, quand un visiteur ouvre le formulaire de dépôt, alors la liste ne propose que « Dummy Category », sans « - Sub Category » (D11) — *observé*
- `RA-07_category_selector-02` — Étant donné une racine qui a des sous-catégories, quand un déposant la choisit, alors elle est acceptée comme catégorie de l'annonce, au même titre qu'une sous-catégorie — *observé — confirmé par PO et Tech lead, 2026-11-25*
- `RA-07_category_selector-03` — Étant donné un membre connecté dont le profil porte une catégorie préférée, quand il ouvre un formulaire sans saisie préalable, alors cette catégorie est présélectionnée ; après une saisie refusée, c'est la valeur saisie qui l'est — *observé*
- `RA-07_category_selector-04` — Étant donné aucune catégorie en base, quand un formulaire s'affiche, alors la liste ne propose que « Create a category first! » — *observé*

### Synthèse

| Feature | Scénarios | Règles | Dont à confirmer |
|---|---|---|---|
| `01_admin_category_create` | 2 | 14 | 5 |
| `02_admin_category_list` | 1 | 5 | 0 |
| `03_admin_category_edit` | 1 | 13 | 3 |
| `04_admin_category_delete` | 1 | 5 | 3 |
| `05_admin_category_order` | 1 | 7 | 3 |
| `06_public_category_list` | 1 | 5 | 0 |
| `07_category_selector` | 1 | 4 | 1 |

## Effets de bord et entrées-sorties

### Lectures en base

| Table | Opération | Déclencheur | Source |
|---|---|---|---|
| `category` | `` SELECT id,name,slug,parent FROM category WHERE parent='0' ORDER BY `order` `` | toute page (amorçage `common.php`) | `admin/include/common.php:40`, `admin/include/db-tree-table.php:124` |
| `category` | requête préparée `` SELECT id,name,slug,parent FROM category WHERE parent=? ORDER BY `order` ``, une exécution par racine | toute page (amorçage `common.php`) | `admin/include/db-tree-table.php:128-134` |
| `category` | `SELECT COUNT(id) FROM category WHERE 1=1 AND parent='<parent>'` | liste d'administration | `admin/category-list.php:36`, `admin/include/db-table.php:154-156` |
| `category` | `` SELECT r.id,r.name,r.slug,r.parent,(SELECT COUNT(c.id) FROM category c WHERE c.parent=r.id) as childcount FROM category r WHERE 1=1 AND r.parent='<parent>' ORDER BY `order` LIMIT <from-1>, 10 `` | liste d'administration | `admin/category-list.php:43`, `admin/include/db-tree-table.php:75-80` |
| `category` | même requête avec `AND parent='0'`, sans limite | écrans de création et de modification (liste Parent) | `admin/category-create.php:71`, `admin/category-edit.php:82` |
| `category` | même requête avec `AND id='<id>' LIMIT 1` (`get_one`) ; sans id, sans filtre : la première ligne dans l'ordre `order` | écran de modification, avant et après mise à jour | `admin/category-edit.php:21`, `admin/category-edit.php:78`, `admin/include/db-table.php:92-101` |
| `category` | `` SELECT MAX(`order`) FROM category WHERE parent=<parent> `` | création ; modification avec changement de parent | `admin/include/db-tree-table.php:42`, `admin/include/db-tree-table.php:173` |
| `category` | `SELECT parent FROM category WHERE id=<id>` | modification | `admin/include/db-tree-table.php:160` |
| `category` | `` SELECT id,`order` FROM category WHERE id=<o> AND parent=<parent> `` puis recherche de la voisine `` WHERE `order`<'<ordre>' `` (ou `>`) `` AND parent=<parent> ORDER BY `order` DESC `` (ou `ASC`) `LIMIT 1` | déplacement | `admin/include/db-tree-table.php:208-220` |

### Écritures en base

| Table | Opération | Conditions | Source |
|---|---|---|---|
| `category` | `INSERT INTO category (id,parent,name,slug) VALUES ('', <parent>, '<name>', '<slug>')` | création valide | `admin/include/db-tree-table.php:26-35` |
| `category` | `` UPDATE category SET `order`='<max+1>' WHERE id='<id>' `` | juste après l'insertion | `admin/include/db-tree-table.php:47-48` |
| `category` | `` UPDATE category SET name='<name>',slug='<slug>'[,parent='<parent>'][,`order`='<max+1>'] WHERE id=<id> `` | modification valide ; `parent` pour une sous-catégorie et un parent posté positif ; `order` si le parent change ; `id` vide ou 0 → aucune ligne touchée, résultat non contrôlé, succès affiché (D13) | `admin/category-edit.php:72-76`, `admin/include/db-tree-table.php:153-185` |
| `category` | `DELETE FROM category WHERE 1=1 AND id='<d>' LIMIT 1` | `?d=` positif, administrateur | `admin/category-list.php:22-27`, `admin/include/db-table.php:242-245` |
| `category` | deux `` UPDATE category SET `order`='<valeur>' WHERE id='<id>' `` échangeant les ordres | `?o=` avec une voisine trouvée | `admin/include/db-tree-table.php:222-231` |

### Événements émis

Aucun.

### Appels externes

Aucun.

### Effets induits sur d'autres modules

| Module | Effet | Source |
|---|---|---|
| `11_ads` | La liste des annonces filtre par slug de catégorie, en incluant les sous-catégories d'une racine ; un slug en double n'en retient qu'une (D4). | `ad-list.php:81` |
| `11_ads` | Les libellés et slugs de catégorie et de catégorie parente d'une annonce sont calculés par sous-requêtes sur `category` ; une catégorie supprimée laisse ces champs vides (D1). | `admin/include/db-ad.php:87-95` |
| `11_ads` | Les formulaires de dépôt et de modification d'annonce incluent le sélecteur ; le formulaire de recherche et les écrans d'administration des annonces recopient leur propre version de la liste. | `templates/forms/ad-placement-form.php:71`, `templates/forms/ad-modification-form.php:68`, `templates/forms/ad-search-form.php:54-64`, `admin/ad-create.php:229-234`, `admin/ad-edit.php:262-268` |
| `10_users` | Le profil enregistre une catégorie préférée par le sélecteur ; elle présélectionne la catégorie des formulaires ; une catégorie supprimée laisse une préférence morte (D1). Les écrans d'administration des comptes et des réglages recopient leur propre liste. | `templates/forms/user-profile-form.php:51`, `templates/parts/select-category.php:7`, `admin/user-create.php:220-225`, `admin/user-edit.php:207-213`, `admin/setting-profile.php:209-214` |
| `07_layout` (transverse) | Le menu du site porte le lien « Categories » ; le menu d'administration produit le groupe « Category » à partir du nom de la table. | `templates/layout/page-top.php:42`, `admin/include/db-user.php:70-79` |

## Historique des révisions

| Révision | Date | Ajouts | Corrections |
|---|---|---|---|
| 1 | 2026-11-24 | Première analyse : 7 features (`01_admin_category_create` à `07_category_selector`), 18 règles, 10 défauts, 11 endpoints, 25 états d'écran, 49 règles d'acceptation. | Correction après relecture et tests : R1 (ancien : « seuls ces deux niveaux sont lus et affichés ») → seul le niveau racine est chargé, ancrages `admin/include/db.php:155-158`, `:169` ; flux « Chargement de l'arbre » étapes 3 à 5 (ancien : liaison « voir le cas limite », « Seuls deux niveaux sont lus ») ; cas limite « Liaison des paramètres de l'arbre » (ancien : « peut être refusé … Le code seul ne tranche pas : à vérifier ») → avéré, D11 ; cas limite « Racine sans sous-catégorie » et D9 (ancien : notice « pour chaque racine sans sous-catégorie ») → pour toutes les racines ; D1 (ancien : « elles disparaissent de l'arbre, de la page publique et des sélecteurs sans être effacées », ancrage `admin/include/db-tree-table.php:124-134`) → plus aucun lien d'administration n'y mène, ancrages `admin/category-list.php:20`, `:82` ; R14 (ancien : « fait de chaque catégorie et sous-catégorie un lien ») ; R15 (ancien : « propose racines et sous-catégories ») ; RA-06_public_category_list-01 (ancien : « « Sub Category » est listée sous elle ») ; RA-06_public_category_list-04 (ancien : « les sous-catégories sont effectivement chargées … — *à confirmer* ») → *observé*, résultat inverse ; RA-07_category_selector-01 (ancien : « propose « Dummy Category » puis « - Sub Category » en retrait ») ; écran `categories/defaut` (ancien : « leurs sous-catégories en dessous ») ; descriptions de `06_public_category_list`, `07_category_selector`, résultats attendus de SC-06 et SC-07, étapes des flux page publique et sélecteur complétés (D11) ; R17 (ancien : « sans identifiant il propose de le saisir ») → première catégorie ouverte sous « ( id: 0 ) », ancrages `admin/category-edit.php:96`, `:110-121`, `admin/include/db-table.php:94-99` ; RA-03_admin_category_edit-01 (ancien : « sans identifiant, alors un champ Id et un bouton « Edit » s'affichent ») ; endpoint `GET /admin/category-edit.php` (ancien : « formulaire de saisie d'Id (sans id) ») ; endpoint `POST … (category_get)` : atteignable seulement après `?id=<id inconnu>` ou sur table vide ; flux « Modification » étapes 2, 6 et 7, validation `id`, route `/admin/category-edit.php` (ancien : « saisie d'Id ; inexistante ») ; SC-03 déclencheur (ancien : « entrée « Edit » du menu puis saisie d'un identifiant ») et variantes (ancien : « sans identifiant → champ Id ») ; écran `admin-categorie-modification/saisie-id` (ancien : « Ouvrir « Edit » du menu Category sans identifiant », source `admin/category-edit.php:110-118`) → table vide, à fournir ; écran `admin-categorie-modification/inexistante` (ancien : « Saisir un identifiant qui n'existe pas ») → par l'URL `?id=` ; R9 passé *à confirmer* (règle voulue ou limite de l'écran). Ajouts : D11 (sous-catégories jamais chargées), D12 (XSS réfléchi des saisies réinjectées), D13 (faux succès de la modification sans identifiant) ; cas limites « Modification sans identifiant » et « Saisie réinjectée sans échappement » ; états `admin-categorie-modification/sans-id` et `faux-succes` ; RA-01_admin_category_create-14, RA-03_admin_category_edit-11, -12, -13. Tests : T04, T05, T30 réécrits sur l'analyse corrigée ; T15 sur un parent non pollué par T25 ; T44 à T49 ajoutés ; scénarios `admin-categorie-modification` (`saisie-id` non scénarisé, `inexistante` par l'URL, `sans-id`, `faux-succes`) et `admin-categories` (portée `#content, #form_login`, `vide` sur une racine créée) corrigés. ; corrections ciblées de la session après la re-relecture : ancrage de la liste « Parent » (`:121-129` → `:123-129`) ; validation `id` étendue aux valeurs négatives ou non numériques ; endpoint `category_get` (Id vide → première catégorie) ; texte de confirmation du Reset (flux étape 4, R18). Statuts conservés après désaccord avec le relecteur : RA-01_admin_category_create-14, RA-03_admin_category_edit-11 et -13 restent *à confirmer* (défauts D12 et D13, qu'une règle d'acceptation ne valide pas), RA-03_admin_category_edit-12 reste *observé* (établi par le code, état « table vide » à fournir). Relecture indépendante : 134 relus, 15 corrigés, 4 à confirmer ; tests : 79 prouvés, 0 contredits, 1 non testé ; inventaire : 6 oublis ajoutés, 0 écartés ; Relecture métier du 2026-11-24 : R9 : limite de l'écran, pas une règle voulue → défaut D14 ; règles liées à un défaut (13) confirmées comme défauts |
| 2 | 2026-11-25 | Décisions tranchées par resolve-decisions : `RA-01_admin_category_create-06`, `RA-01_admin_category_create-07`, `RA-01_admin_category_create-08`, `RA-01_admin_category_create-09`, `RA-01_admin_category_create-14`, `RA-03_admin_category_edit-09`, `RA-03_admin_category_edit-11`, `RA-03_admin_category_edit-13`, `RA-04_admin_category_delete-02`, `RA-04_admin_category_delete-03`, `RA-04_admin_category_delete-04`, `RA-05_admin_category_order-04`, `RA-05_admin_category_order-05`, `RA-05_admin_category_order-06`, `RA-07_category_selector-02` (2 confirmées, 13 non voulues — à corriger), par PO et Tech lead en atelier métier. | — |
