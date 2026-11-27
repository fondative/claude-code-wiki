# Migration — Catégories

- **Module source** : `02_categories` (analyse `analyses/02_categories.md`, révision 2 du 2026-11-25)
- **Stack source** : PHP 5.6 procédural, pages rendues côté serveur (templates PHP), MySQL 5.5 en `mysqli` concaténé, arbre lu par `TreeTable`, session PHP native, garde « administrateur = compte n° 1 »
- **Stack cible** : back Symfony 7.4 (PHP 8.2, Doctrine ORM 3, PostgreSQL, API JSON, authentification JWT) ; front React 19 (Vite, React Router 7, TanStack Query, react-hook-form + zod, Tailwind 4, composants shadcn/ui)
- **Cibles** : back, front

## Table des matières

- [Transpositions techniques](#transpositions-techniques)
- [Décisions structurantes](#decisions-structurantes)
- [01_admin_category_create](#01_admin_category_create)
- [02_admin_category_list](#02_admin_category_list)
- [03_admin_category_edit](#03_admin_category_edit)
- [04_admin_category_delete](#04_admin_category_delete)
- [05_admin_category_order](#05_admin_category_order)
- [06_public_category_list](#06_public_category_list)
- [07_category_selector](#07_category_selector)

## Transpositions techniques

Changements imposés par le seul passage de la stack source à la stack cible, admis sans arbitrage.

- **TR-01 — Rendu serveur → API JSON + application React.** Chaque page PHP devient un appel d'API Symfony et une route React ; les valeurs affichées sont rendues échappées par React. **Conséquence : les anciennes URL ne répondent plus** — `category-list.php`, `admin/category-list.php?parent=…`, `admin/category-create.php`, `admin/category-edit.php?id=…` — et les liens de la page publique vers `ad-list.php?category=<slug>&pageID=0` deviennent la route de la liste des annonces de la SPA, toujours filtrée par slug. Exemple : `category-list.php:10-14`, `templates/category-list.php:19-21`.
- **TR-02 — Accès aux données `mysqli` et `TreeTable` → Doctrine ORM.** Une entité `Category` à parent auto-référencé et son repository remplacent `Category`/`TreeTable`/`Table` ; les requêtes deviennent paramétrées, la table `category` est reprise par une migration Doctrine avec ses données. La liaison `db::bind_param` (D11) disparaît avec elle. Exemple : `admin/include/db-tree-table.php:22-235`, `admin/include/db.php:155-158` (`main.md §03_db_access`).
- **TR-03 — Session PHP et garde « compte n° 1 » → authentification JWT et rôle `ROLE_ADMIN`.** Les écrans d'administration exigent un jeton portant `ROLE_ADMIN` au lieu du test `User::get_id() != 1`, et un visiteur non autorisé est renvoyé vers la connexion de la cible ; le jeton n'étant pas envoyé automatiquement par le navigateur, une page tierce ne peut plus déclencher d'action au nom de l'administrateur. Le socle d'authentification est livré par `01_static_content` (`04_admin_list`, « Socle d'authentification ») : les fonctionnalités d'administration de ce module en dépendent. Exemple : `admin/category-list.php:15-18`, `admin/category-create.php:14-17` (`main.md §05_session_auth`).
- **TR-04 — Codes de retour et format d'erreur.** Le legacy répond 200 quoi qu'il arrive, avec une liste `ul.errors` dans la page ; la cible répond par des codes HTTP (422 validation, 401/403 accès, 404 introuvable, 409 conflit) et le format d'erreur JSON du guide back, `{ type, code, message }` avec `details.violations` pour la validation (exceptions `ValidationException`, `NotFoundException`, `ForbiddenException`, `ConflictException`), que le front affiche à l'emplacement des erreurs legacy avec les **mêmes textes** ; une erreur d'écriture en base lève une exception au lieu de passer inaperçue. Exemple : `admin/category-create.php:90-96`, `admin/include/db.php:131`.
- **TR-05 — Charte cible : les styles suivent le design system de la cible.** Le front cible porte un design system (shadcn/ui, tokens Tailwind de `src/index.css`) que le legacy n'a pas (CSS écrites à la main, `main.md` « Interface ») : la structure des écrans se compare au legacy, leurs styles aux tokens de la cible (`tokens.json`, relevés au premier passage d'`implement-tasks`, le front cible ne tournant pas encore).
- **TR-06 — Configuration et mise en page communes.** L'arbre `$categories` lu à chaque page par l'amorçage, qu'il soit affiché ou non, devient un appel d'API dédié, mis en cache par les seuls écrans qui l'affichent ; le menu d'administration dérivé de `SHOW TABLES` devient le menu du layout d'administration ; la confirmation `confirm()` du navigateur devient une boîte de dialogue du design system. Exemple : `admin/include/common.php:40`, `admin/category-list.php:79`, `admin/category-edit.php:143` (`main.md §07_layout`, `main.md §01_config`).
- **TR-07 — Pagination PEAR `Pager` → pagination d'API.** La page `pageID<parent>` devient des paramètres de page de l'API et un composant de pagination du front ; 10 lignes par page conservées. Exemple : `admin/category-list.php:37-41`.
- **TR-08 — MySQL et identifiants entiers → PostgreSQL et identifiants UUID.** La cible tourne sur PostgreSQL et identifie ses ressources par UUID : les catégories reprises reçoivent un UUID et les anciens identifiants ne sont pas conservés. **Conséquence : les références entières à une catégorie ne se reprennent pas telles quelles** — `category.parent`, `ad.category` (`11_ads`) et la catégorie préférée `user.category` (`10_users`) sont converties à la reprise par une table de correspondance —, les URL de niveau et d'édition portent l'UUID, et le message de succès de la création désigne la catégorie par son UUID au lieu de « ( id: N ) ». Exemple : `db-install.sql:84-91`, `admin/category-create.php:95`.
- **TR-09 — Expressions de validation réécrites pour la cible.** Les motifs PCRE du legacy sont réécrits en contraintes Symfony Validator et en schémas zod : `[\w- ]`, accepté par PCRE 1 mais refusé par PCRE2 (« invalid range in character class »), devient une classe explicite lettres Unicode, chiffres, `_`, `-` et espace, les lettres accentuées restant acceptées (`RA-01_admin_category_create-06`, confirmé). Exemple : `admin/category-create.php:28`, `admin/category-edit.php:50`.

## Décisions structurantes

Choix qui tranchent des écarts dans plusieurs features à la fois ; les tableaux d'écarts y renvoient.

**D-A — Le slug d'une catégorie est unique** (`01_admin_category_create#E01`). Une contrainte d'unicité en base garantit le slug ; une création ou une modification avec un slug déjà pris est refusée (409, « This slug is already used. »). Elle résout `03_admin_category_edit#E04`, et rend sans ambiguïté le filtre des annonces par slug (`11_ads`). Arbitrage de l'utilisateur du 2026-11-25. Conséquence assumée : les doublons des données legacy sont renommés à la reprise (`01_admin_category_create#E09`).

**D-B — Le parent d'une catégorie est vérifié par le serveur** (`01_admin_category_create#E02`). Le parent est vide (racine) ou une catégorie racine existante, et jamais la catégorie elle-même ; sinon la demande est refusée en erreur de validation (422). Elle résout `03_admin_category_edit#E02`. Arbitrage de l'utilisateur du 2026-11-25.

**D-C — Le nom et le slug font 50 caractères au plus, contrôlés par le serveur** (`01_admin_category_create#E03`). Au-delà, la demande est refusée avec un message de validation, sans troncature. Elle résout `03_admin_category_edit#E05`. Arbitrage de l'utilisateur du 2026-11-25.

**D-D — Une saisie refusée est réaffichée échappée** (`01_admin_category_create#E04`). Le nom et le slug saisis sont réaffichés comme des valeurs de champ ordinaires ; aucun attribut ni balise n'est interprété. Elle résout `03_admin_category_edit#E03`. Arbitrage de l'utilisateur du 2026-11-25.

**D-E — Une action de l'administration est un appel d'API, jamais un lien** (`04_admin_category_delete#E03`). La suppression et le déplacement passent par un appel d'API authentifié par le JWT, déclenché par un bouton (`DELETE` pour la suppression, après confirmation dans l'écran) ; aucune URL ne porte d'action, si bien que recharger une page ou suivre un lien de navigation ne rejoue rien. Elle résout `05_admin_category_order#E01` et `05_admin_category_order#E02`. Arbitrage de l'utilisateur du 2026-11-25.

**D-F — Deux sœurs n'ont jamais le même ordre** (`05_admin_category_order#E03`). L'ordre d'une catégorie est calculé de façon atomique à la création et au changement de parent, et son unicité dans un même parent est garantie ; « Up » et « Down » permutent donc toujours deux voisines. Elle résout `01_admin_category_create#E05`. Arbitrage de l'utilisateur du 2026-11-25. Conséquence assumée : les ex-aequo des données legacy sont renumérotés à la reprise, dans leur ordre d'identifiant.

**D-G — Les sous-catégories sont chargées et affichées** (`06_public_category_list#E01`). L'arbre complet, racines et sous-catégories, est lu par l'API ; la page publique liste chaque sous-catégorie sous sa racine et les sélecteurs la proposent en retrait. Elle résout `07_category_selector#E01`. Conséquence assumée : des sous-catégories jamais visibles sur le legacy apparaissent sur la page publique et dans les formulaires de dépôt, de modification d'annonce et de profil (`11_ads`, `10_users`), et les références `categories-defaut` du legacy n'en montrent aucune.

---

## 01_admin_category_create

### Description

- L'administrateur crée une catégorie racine ou une sous-catégorie d'une racine, avec un nom et un slug qu'il peut faire générer depuis le nom.
- **Interface** : reproduire — charte cible (TR-05)

### Baseline résumée

- `POST /admin/category-create.php` (`category_create`) : parent « None » ou une racine (R8), nom requis au motif `/^[\w- ]*$/u` (R4), slug requis au motif `/^[a-zA-Z0-9_-]*$/` (R5), sans contrôle d'unicité (R6) ni de longueur côté serveur (D6) ; placement en dernier parmi les sœurs (R3) ; « Category created succesfuly. » suivi de « ( id: N ) » en lien vers la fiche, formulaire vidé ; saisies conservées après un refus (`admin/category-create.php:19-51`, `:83-121`, `admin/include/db-tree-table.php:22-51`).
- « Generate » (`category_slug_generate`) : slug calculé depuis le nom sans rien enregistrer (R7), « Invalid name! » si le nom est vide ou invalide, liste d'erreurs vide émise après une génération réussie (`admin/category-create.php:54-69`, `:90-94`, `admin/include/common.php:139-151`).
- Parent posté non vérifié (D5), ordre calculé en deux requêtes non atomiques (D8), saisies réinjectées sans échappement (D12), échec d'insertion non détecté (cas limite « Échec d'insertion non détecté »).
- Références d'interface : `ui/02_categories/01_admin_category_create/` (états `defaut`, `vide-soumis`, `nom-invalide`, `slug-invalide`, `slug-genere`, `generation-nom-invalide`, `succes`, `succes-sous-categorie`).

### Delta

- **Porté tel quel** : champs Parent, Name, Slug et boutons Generate et Create ; parent « None » ou une racine ; motifs du nom et du slug et leurs messages exacts (« The name field is required ! », « Invalid name! », « The slug field is required ! », « Invalid slug! ») ; lettres accentuées acceptées dans le nom (RA-01_admin_category_create-06, confirmé) ; calcul du slug depuis le nom (R7) ; placement en dernier parmi les sœurs (R3) ; message de succès « Category created succesfuly. », faute comprise (E07), avec lien vers la catégorie créée ; saisies conservées après un refus, champs vidés après un succès.
- **À recréer** : formulaire react-hook-form + schéma zod et validation côté back avec les mêmes messages (TR-04, TR-09) ; action de création `ROLE_ADMIN` (TR-01, TR-03) ; génération du slug dans le front ou par l'API (TR-01) ; catégorie désignée par son UUID (TR-08).
- **À changer fonctionnellement** : slug unique (E01) ; parent vérifié par le serveur (E02) ; longueur contrôlée par le serveur (E03) ; saisie refusée réaffichée échappée (E04) ; ordre calculé de façon atomique (E05) ; liste d'erreurs vide supprimée après « Generate » (E08) ; doublons de slug des données legacy renommés à la reprise (E09).
- **À supprimer ou simplifier** : faux succès « ( id: 0 ) » d'une insertion refusée par la base (E06).

### Écarts au legacy

| ID | Comportement legacy (source) | Nature | Proposition | Recommandation | Décision |
|----|------------------------------|--------|-------------|----------------|----------|
| E01 | Un slug déjà pris est accepté sans avertissement (`RA-01_admin_category_create-07`, D4 ; `admin/category-create.php:38-51`, `db-install.sql:84-91`) | Intégrité des données | Slug unique (contrainte en base) ; un doublon est refusé avec « This slug is already used. » (409) | Corriger | Corriger : D-A — slug unique (contrainte en base) ; un doublon est refusé avec « This slug is already used. » (409) — décidé par PO et Tech lead, 2026-11-25, atelier métier |
| E02 | Une requête forgée dont le parent est inexistant ou une sous-catégorie crée la catégorie sous ce parent, invisible ensuite sur la page publique et dans les sélecteurs (`RA-01_admin_category_create-08`, D5 ; `admin/category-create.php:21`, `:50`) | Intégrité des données | Le serveur vérifie le parent, vide (racine) ou catégorie racine existante, sinon refus en erreur de validation (422) | Corriger | Corriger : D-B — le serveur vérifie le parent, vide (racine) ou catégorie racine existante, sinon refus en erreur de validation (422) — décidé par PO et Tech lead, 2026-11-25, atelier métier |
| E03 | Un nom de plus de 50 caractères est tronqué en silence ; le slug n'est limité que par l'attribut `maxlength` du navigateur (`RA-01_admin_category_create-09`, D6 ; `admin/category-create.php:108`, `:113`, `db-install.sql:86-87`) | Intégrité des données | Nom et slug limités à 50 caractères côté serveur ; au-delà, refus avec un message de validation, sans troncature | Corriger | Corriger : D-C — nom et slug limités à 50 caractères côté serveur ; au-delà, refus avec un message de validation, sans troncature — décidé par PO et Tech lead, 2026-11-25, atelier métier |
| E04 | Après un refus, le nom et le slug saisis sont réécrits sans échappement dans `value='…'` : une saisie « x' data-xss='1 » injecte un attribut (`RA-01_admin_category_create-14`, D12 ; `admin/category-create.php:108`, `:113`) | Sécurité | La saisie est réaffichée échappée, comme une valeur de champ ordinaire ; aucun attribut ni balise n'est interprété | Corriger | Corriger : D-D — la saisie est réaffichée échappée, comme une valeur de champ ordinaire ; aucun attribut ni balise n'est interprété — décidé par PO et Tech lead, 2026-11-25, atelier métier |
| E05 | L'ordre est calculé après l'insertion, en deux requêtes non atomiques : deux créations simultanées dans un parent reçoivent le même ordre (D8 ; `admin/include/db-tree-table.php:34-48`) | Intégrité des données | Ordre calculé de façon atomique, unique dans un parent | Corriger | Corriger : D-F — décidé par PO et Tech lead, 2026-11-25, atelier métier |
| E06 | Une insertion refusée par la base n'est pas détectée : `last_insert_id()` vaut 0 et l'écran affiche « Category created succesfuly. » avec « ( id: 0 ) » (cas limite « Échec d'insertion non détecté » ; `admin/include/db-tree-table.php:34-35`, `admin/category-create.php:95`) | Bug | Une écriture refusée lève une erreur journalisée et l'écran l'affiche ; jamais de faux succès | Sans objet (TR-04) | Reproduire — décidé par PO et Tech lead, 2026-11-25, recommandation acceptée |
| E07 | Le message de succès porte la faute « succesfuly » (D10 ; `admin/category-create.php:95`) | Libellé | Texte repris à l'identique, faute comprise, comme les autres textes du legacy | Reproduire | Reproduire — décidé par PO et Tech lead, 2026-11-25, recommandation acceptée |
| E08 | Une génération de slug réussie émet une liste d'erreurs vide `<ul class='errors'></ul>` (cas limite « Génération réussie » ; `admin/category-create.php:59`, `:90-94`) | Interface | « Generate » remplit le slug et conserve les saisies, sans liste d'erreurs vide | Corriger | Corriger : « Generate » remplit le slug et conserve les saisies, sans liste d'erreurs vide — décidé par PO et Tech lead, 2026-11-25, recommandation acceptée |
| E09 | Les données legacy peuvent contenir deux catégories de même slug, qu'aucune contrainte n'a empêchées (D4 ; `db-install.sql:84-91`) | Intégrité des données | À la reprise, le second slug d'un doublon et les suivants reçoivent un suffixe `-2`, `-3`… ; chaque renommage est listé dans le rapport de reprise | Corriger | Corriger : à la reprise, le second slug d'un doublon et les suivants reçoivent un suffixe `-2`, `-3`… ; chaque renommage est listé dans le rapport de reprise — décidé par PO et Tech lead, 2026-11-25, recommandation acceptée |

### Mapping cible

- **Back** : entité Doctrine `Category` (UUID, nom, slug unique, parent auto-référencé facultatif, ordre) et son repository ; action de création `ROLE_ADMIN` sur un DTO validé (contraintes Symfony Validator reprenant les messages legacy, TR-09), 409 sur slug déjà pris (`ConflictException`), 422 sur parent invalide ; calcul de l'ordre dans la transaction d'insertion ; migration Doctrine qui reprend la table `category` (UUID, correspondance des identifiants, doublons de slug suffixés).
- **Front** : route `/admin` de création dans le layout d'administration ; formulaire react-hook-form + schéma zod ; liste Parent alimentée par les racines ; bouton secondaire de génération du slug ; message de succès avec lien vers la catégorie créée (`components/ui/alert`).

## 02_admin_category_list

### Description

- L'administrateur parcourt l'arbre niveau par niveau, dix lignes par page, avec le nombre de sous-catégories de chaque racine.
- **Interface** : reproduire — charte cible (TR-05)

### Baseline résumée

- `GET /admin/category-list.php?parent=<id>` : un niveau de l'arbre trié par ordre, 10 lignes par page, colonnes Id, Name, Operations, « No records. » si vide ; par ligne Edit, Delete, Up, Down, et `Subcategories(n)` pour une racine ; sous une racine, un lien « Up » de remontée (R13 ; `admin/category-list.php:20-96`) ; garde administrateur (R16).
- `parent` accepte n'importe quel entier : liste vide ou troisième niveau invisible ailleurs (cas limite « Liste d'un parent quelconque » ; `admin/category-list.php:20`, `:43`, `:69`).
- Références d'interface : `ui/02_categories/02_admin_category_list/` (états `racines`, `sous-categories`, `vide`, `acces-refuse`).

### Delta

- **Porté tel quel** : un niveau à la fois, trié par ordre, 10 lignes par page, colonnes et actions par ligne, nombre de sous-catégories d'une racine, « No records. » pour un niveau vide, lien de remontée sous une racine (libellé « Up » conservé).
- **À recréer** : route d'administration de la SPA par niveau (racines, ou sous-catégories d'une racine désignée par son UUID) et action d'API listée et paginée (TR-01, TR-07, TR-08) ; accès `ROLE_ADMIN`, un visiteur étant renvoyé vers la connexion de la cible (TR-03) ; layout et menu d'administration (TR-06).
- **À changer fonctionnellement** : seul le niveau d'une racine existante s'affiche (E01).
- **À supprimer ou simplifier** : aucun.

### Écarts au legacy

| ID | Comportement legacy (source) | Nature | Proposition | Recommandation | Décision |
|----|------------------------------|--------|-------------|----------------|----------|
| E01 | `?parent=<id>` accepte n'importe quel entier, y compris une sous-catégorie ou un identifiant inexistant : la liste est vide ou montre un troisième niveau (cas limite « Liste d'un parent quelconque » ; `admin/category-list.php:20`, `:43`, `:69`) | Bug | Un niveau n'est affiché que pour une racine existante ; sinon 404 et page « introuvable » de la cible | Corriger | Corriger : un niveau n'est affiché que pour une racine existante ; sinon 404 et page « introuvable » de la cible — décidé par PO et Tech lead, 2026-11-25, recommandation acceptée |

### Mapping cible

- **Back** : action d'administration listée et paginée (`ROLE_ADMIN`) d'un niveau de l'arbre, avec le nombre de sous-catégories par racine ; 404 (`NotFoundException`) pour un parent qui n'est pas une racine existante.
- **Front** : route `/admin` des catégories (niveau racine) et de leurs sous-catégories ; tableau (`components/ui/table`) et pagination du design system ; requête TanStack Query paginée, invalidée par la création, la modification, la suppression et le déplacement.
- **Dépendance** : socle d'authentification livré par `01_static_content` (`04_admin_list`, TR-03).

## 03_admin_category_edit

### Description

- L'administrateur modifie le nom et le slug d'une catégorie et peut rattacher une sous-catégorie à une autre racine.
- **Interface** : reproduire — charte cible (TR-05)

### Baseline résumée

- `GET/POST /admin/category-edit.php?id=<id>` : mêmes contrôles qu'à la création (R4, R5) ; liste Parent des racines pour une sous-catégorie seulement, une racine restant racine (R9, D14) ; une sous-catégorie qui change de racine passe en dernier de ses nouvelles sœurs (R10) ; « Category modified succesfuly. » ; « Reset » après la confirmation « Do you really want to reset the form? » réaffiche les valeurs enregistrées (R18) (`admin/category-edit.php:19-145`, `admin/include/db-tree-table.php:147-186`).
- Sans identifiant, la première catégorie s'ouvre sous « ( id: 0 ) » et « Modify » annonce un succès sans rien enregistrer (R17, D13) ; un identifiant inconnu affiche « Category not exist. » et un champ Id ; une table vide affiche le champ Id seul.
- Parent posté non vérifié (D5), saisies réinjectées sans échappement (D12), aucune unicité du slug (D4) ni limite de longueur côté serveur (D6).
- Références d'interface : `ui/02_categories/03_admin_category_edit/` (états `sans-id`, `faux-succes`, `inexistante`, `racine`, `sous-categorie`, `vide-soumis`, `succes`, `changement-parent` ; `saisie-id` non capturé, il n'existe que sur une table vide et disparaît avec E01).

### Delta

- **Porté tel quel** : champs Name et Slug, leurs motifs et messages exacts ; changement de racine d'une sous-catégorie, placée en dernier de ses nouvelles sœurs (R10) ; message « Category modified succesfuly. », faute comprise (E07) ; « Reset » après confirmation (R18).
- **À recréer** : formulaire prérempli react-hook-form + zod et action de modification `ROLE_ADMIN` (TR-01, TR-03, TR-04, TR-09) ; catégorie désignée par son UUID dans l'URL (TR-08) ; confirmation de Reset par le design system (TR-06).
- **À changer fonctionnellement** : modification réservée à une catégorie existante, 404 sinon (E01) ; parent vérifié par le serveur (E02) ; saisie refusée réaffichée échappée (E03) ; slug unique (E04) ; longueur contrôlée par le serveur (E05) ; changement de niveau possible (E06).
- **À supprimer ou simplifier** : écran ouvert sans identifiant, faux succès et champ de saisie d'Id (E01).

### Écarts au legacy

| ID | Comportement legacy (source) | Nature | Proposition | Recommandation | Décision |
|----|------------------------------|--------|-------------|----------------|----------|
| E01 | Ouvert sans identifiant, l'écran affiche la première catégorie sous « ( id: 0 ) » et « Modify » annonce un succès sans rien enregistrer ; un identifiant inconnu affiche « Category not exist. » et un champ Id (`RA-03_admin_category_edit-11`, D13, R17 ; `admin/category-edit.php:19-28`, `:70-79`, `:106`, `:110-118`) | Intégrité des données | La modification vise toujours une catégorie existante ; un identifiant absent ou inconnu renvoie 404 « catégorie introuvable », jamais un faux succès | Corriger | Corriger : la modification vise toujours une catégorie existante ; un identifiant absent ou inconnu renvoie 404 « catégorie introuvable », jamais un faux succès — décidé par PO et Tech lead, 2026-11-25, atelier métier |
| E02 | Une requête forgée sur une sous-catégorie dont le parent est inexistant, une autre sous-catégorie ou elle-même est acceptée, et la catégorie disparaît de l'arbre (`RA-03_admin_category_edit-09`, D5 ; `admin/category-edit.php:43`, `:74`) | Intégrité des données | Le serveur vérifie le parent, catégorie racine existante et autre que la catégorie elle-même, sinon refus en erreur de validation (422) | Corriger | Corriger : D-B — le serveur vérifie le parent, catégorie racine existante et autre que la catégorie elle-même, sinon refus en erreur de validation (422) — décidé par PO et Tech lead, 2026-11-25, atelier métier |
| E03 | Après un refus, la saisie est réécrite sans échappement dans `value='…'` (`RA-03_admin_category_edit-13`, D12 ; `admin/category-edit.php:132`, `:137`) | Sécurité | La saisie est réaffichée échappée, comme une valeur de champ ordinaire ; aucun attribut ni balise n'est interprété | Corriger | Corriger : D-D — décidé par PO et Tech lead, 2026-11-25, atelier métier |
| E04 | La modification accepte un slug déjà porté par une autre catégorie (D4 ; `admin/category-edit.php:60-76`) | Intégrité des données | Slug déjà pris refusé (409, « This slug is already used. ») | Corriger | Corriger : D-A — décidé par PO et Tech lead, 2026-11-25, recommandation acceptée |
| E05 | La longueur du nom n'est pas contrôlée et celle du slug ne l'est que par le navigateur : au-delà de 50 caractères, la valeur est tronquée en silence (D6 ; `admin/category-edit.php:132`, `:137`, `db-install.sql:86-87`) | Intégrité des données | Nom et slug limités à 50 caractères côté serveur, refus au-delà | Corriger | Corriger : D-C — décidé par PO et Tech lead, 2026-11-25, recommandation acceptée |
| E06 | La hiérarchie est figée : une racine n'a pas de champ Parent et une sous-catégorie n'a pas d'option « None », si bien qu'aucune ne change de niveau ; jugé limite de l'écran à la relecture métier du 2026-11-24 (D14, R9 ; `admin/category-edit.php:74`, `:123-129`) | Interface | Une sous-catégorie peut devenir racine (option « None ») ; une racine sans sous-catégorie peut devenir sous-catégorie d'une autre racine ; une racine qui a des sous-catégories garde son niveau | Corriger | Corriger : une sous-catégorie peut devenir racine (option « None ») ; une racine sans sous-catégorie peut devenir sous-catégorie d'une autre racine ; une racine qui a des sous-catégories garde son niveau — décidé par PO et Tech lead, 2026-11-25, recommandation acceptée |
| E07 | Le message de succès porte la faute « succesfuly » (D10 ; `admin/category-edit.php:106`) | Libellé | Texte repris à l'identique, faute comprise, comme les autres textes du legacy | Reproduire | Reproduire — décidé par PO et Tech lead, 2026-11-25, recommandation acceptée |

### Mapping cible

- **Back** : action de lecture par UUID et action de modification (`ROLE_ADMIN`) sur un DTO validé ; 404 (`NotFoundException`) pour un identifiant inconnu, 409 sur slug déjà pris, 422 sur parent invalide ou sur un changement de niveau interdit (racine qui a des sous-catégories) ; ordre recalculé dans la transaction quand le parent change.
- **Front** : route `/admin` d'édition par UUID ; formulaire prérempli react-hook-form + zod ; liste Parent avec « None » et les autres racines, absente pour une racine qui a des sous-catégories ; Reset avec boîte de confirmation (`components/ui/alert-dialog`) ; page « introuvable » de la cible sur 404 ; le menu « Edit » du legacy n'a pas d'équivalent, l'édition s'ouvre depuis la liste.

## 04_admin_category_delete

### Description

- L'administrateur supprime une catégorie depuis la liste, après une confirmation.
- **Interface** : reproduire — charte cible (TR-05)

### Baseline résumée

- `GET /admin/category-list.php?d=<id>` après la confirmation `confirm("Are you sure to delete?")` : seule la ligne visée est effacée, sans vérifier ses sous-catégories ni les annonces et profils qui la référencent ; liste réaffichée sans message ; identifiant inconnu ignoré (R11 ; `admin/category-list.php:22-27`, `:79`, `admin/include/db-table.php:226-245`).
- Sous-catégories orphelines et identifiants morts dans `ad` et `user` (D1) ; suppression par simple lien GET, sans jeton (D2).
- Références d'interface : `ui/02_categories/04_admin_category_delete/` (état `suppression`).

### Delta

- **Porté tel quel** : suppression depuis la liste après confirmation, liste rafraîchie sans message de succès.
- **À recréer** : boîte de confirmation du design system (TR-06) ; accès `ROLE_ADMIN` (TR-03) ; 404 pour un identifiant inconnu (TR-04).
- **À changer fonctionnellement** : racine qui a des sous-catégories non supprimable (E01) ; catégorie qui a des annonces non supprimable (E02) ; suppression par appel `DELETE` (E03) ; références mortes vidées à la reprise et préférence de profil vidée à la suppression (E04).
- **À supprimer ou simplifier** : suppression par lien GET (E03).

### Écarts au legacy

| ID | Comportement legacy (source) | Nature | Proposition | Recommandation | Décision |
|----|------------------------------|--------|-------------|----------------|----------|
| E01 | Supprimer une racine qui a des sous-catégories les laisse en base avec un parent inexistant : elles n'apparaissent plus nulle part (`RA-04_admin_category_delete-02`, D1 ; `admin/category-list.php:22-27`, `:82`) | Intégrité des données | Une racine qui a des sous-catégories ne peut pas être supprimée : refus 409, avec un message qui demande de supprimer ou de déplacer ses sous-catégories d'abord | Corriger | Corriger : une racine qui a des sous-catégories ne peut pas être supprimée : refus 409, avec un message qui demande de supprimer ou de déplacer ses sous-catégories d'abord — décidé par PO et Tech lead, 2026-11-25, atelier métier |
| E02 | Supprimer une catégorie qui a des annonces est accepté, et les annonces gardent l'identifiant d'une catégorie qui n'existe plus (`RA-04_admin_category_delete-03`, D1 ; `admin/include/db-table.php:242-245`, `admin/include/db-ad.php:87-95`) | Intégrité des données | Une catégorie qui a des annonces ne peut pas être supprimée : refus 409 avec le nombre d'annonces concernées ; une clé étrangère en base empêche tout identifiant mort | Corriger | Corriger : une catégorie qui a des annonces ne peut pas être supprimée : refus 409 avec le nombre d'annonces concernées ; une clé étrangère en base empêche tout identifiant mort — décidé par PO et Tech lead, 2026-11-25, atelier métier |
| E03 | Un simple lien GET `category-list.php?d=<id>`, ouvert depuis n'importe quelle page par l'administrateur connecté, supprime la catégorie sans confirmation ni jeton (`RA-04_admin_category_delete-04`, D2 ; `admin/category-list.php:22-27`, `:79`) | Sécurité | La suppression passe par un appel `DELETE` de l'API authentifié par JWT dans l'en-tête, jamais par un GET, après confirmation dans l'écran | Corriger | Corriger : D-E — la suppression passe par un appel `DELETE` de l'API authentifié par JWT dans l'en-tête, jamais par un GET, après confirmation dans l'écran — décidé par PO et Tech lead, 2026-11-25, atelier métier |
| E04 | Les annonces et les profils (catégorie préférée) qui référencent une catégorie supprimée gardent un identifiant mort (D1 ; `admin/include/db-ad.php:87-95`, `templates/parts/select-category.php:7`) | Intégrité des données | À la reprise, une catégorie d'annonce ou une préférence de profil qui désigne une catégorie inexistante est vidée et listée dans le rapport de reprise ; ensuite, la suppression d'une catégorie vide la préférence des profils qui la portent | Corriger | Corriger : à la reprise, une catégorie d'annonce ou une préférence de profil qui désigne une catégorie inexistante est vidée et listée dans le rapport de reprise ; ensuite, la suppression d'une catégorie vide la préférence des profils qui la portent — décidé par PO et Tech lead, 2026-11-25, recommandation acceptée |

### Mapping cible

- **Back** : action `DELETE` (`ROLE_ADMIN`) ; refus 409 (`ConflictException`) pour une racine qui a des sous-catégories ou une catégorie qui a des annonces, avec le nombre d'annonces ; 404 si inexistante ; clés étrangères `category.parent` et `ad.category` sans suppression en cascade, `user.category` remise à vide à la suppression. Les tables `ad` et `user` appartiennent à `11_ads` et `10_users` : tant qu'elles ne sont pas migrées, le comptage des annonces et la remise à vide des préférences s'appliquent dès leur reprise, et la migration de ces modules les reprend.
- **Front** : bouton Delete de la ligne, boîte de dialogue (`components/ui/alert-dialog`), message d'erreur du 409 affiché dans la liste, invalidation de la requête de liste.

## 05_admin_category_order

### Description

- L'administrateur fait monter ou descendre une catégorie d'un rang parmi ses sœurs.
- **Interface** : reproduire — charte cible (TR-05)

### Baseline résumée

- `GET /admin/category-list.php?o=<id>&r=<0|1>&parent=<id>` : échange des valeurs `order` avec la sœur immédiatement avant (`r=0`) ou après ; sans voisine, rien ne change ; liste réaffichée sans message (R12 ; `admin/category-list.php:29-34`, `admin/include/db-tree-table.php:201-232`).
- Les paramètres d'action restent dans l'URL : recharger rejoue le déplacement, et le lien `Subcategories(n)` qui les recopie force à 0 l'ordre d'une sous-catégorie (D3) ; deux sœurs de même ordre ne se permutent pas (D8) ; aucun jeton (D2).
- Références d'interface : `ui/02_categories/05_admin_category_order/` (états `deplacement-haut`, `rechargement-deplacement`, `lien-sous-categories`).

### Delta

- **Porté tel quel** : échange avec la voisine immédiate dans le même parent, première ligne sans « Up » utile et dernière sans « Down » utile, liste rafraîchie sans message.
- **À recréer** : appel d'API de déplacement `ROLE_ADMIN` déclenché par les boutons Up et Down (TR-01, TR-03).
- **À changer fonctionnellement** : recharger la page ne rejoue rien (E01) ; les liens de navigation ne portent aucune action (E02) ; deux sœurs n'ont jamais le même ordre (E03).
- **À supprimer ou simplifier** : paramètres d'action `o`, `r` et `t` dans l'URL (E01, E02).

### Écarts au legacy

| ID | Comportement legacy (source) | Nature | Proposition | Recommandation | Décision |
|----|------------------------------|--------|-------------|----------------|----------|
| E01 | Après un déplacement, l'action reste dans l'URL : recharger la page rejoue le déplacement (`RA-05_admin_category_order-04`, D3 ; `admin/category-list.php:29-34`) | Intégrité des données | Un déplacement est un appel API (POST ou PATCH) déclenché par le bouton ; l'URL ne porte jamais l'action et recharger la page ne rejoue rien | Corriger | Corriger : D-E — un déplacement est un appel API (POST ou PATCH) déclenché par le bouton ; l'URL ne porte jamais l'action et recharger la page ne rejoue rien — décidé par PO et Tech lead, 2026-11-25, atelier métier |
| E02 | Après un « Down » sur une racine, le lien `Subcategories(n)` recopie l'action : le déplacement est rejoué dans le mauvais niveau et la première sous-catégorie reçoit l'ordre 0 (`RA-05_admin_category_order-05`, D3 ; `admin/category-list.php:78-82`, `admin/include/common.php:203-214`, `admin/include/db-tree-table.php:208-230`) | Intégrité des données | Les liens de navigation (Subcategories, Edit) ne portent aucune action ; ouvrir les sous-catégories ne modifie jamais un ordre | Corriger | Corriger : D-E — les liens de navigation (Subcategories, Edit) ne portent aucune action ; ouvrir les sous-catégories ne modifie jamais un ordre — décidé par PO et Tech lead, 2026-11-25, atelier métier |
| E03 | Deux sœurs de même ordre ne peuvent pas être permutées : la voisine est cherchée par comparaison stricte (`RA-05_admin_category_order-06`, D8 ; `admin/include/db-tree-table.php:216`) | Intégrité des données | L'ordre est calculé de façon atomique à la création, deux sœurs n'ont jamais le même ordre et Up/Down permutent toujours deux voisines ; les ex-aequo existants sont renumérotés à la reprise des données | Corriger | Corriger : D-F — l'ordre est calculé de façon atomique à la création, deux sœurs n'ont jamais le même ordre et Up/Down permutent toujours deux voisines ; les ex-aequo existants sont renumérotés à la reprise des données — décidé par PO et Tech lead, 2026-11-25, atelier métier |

### Mapping cible

- **Back** : action de déplacement (`ROLE_ADMIN`) d'une catégorie désignée par son UUID, vers le haut ou le bas : la voisine est cherchée dans le parent de la catégorie lue en base, jamais dans un parent passé par la requête ; échange des deux ordres dans une transaction ; sans voisine, réponse sans changement.
- **Front** : boutons Up et Down de la ligne (appel de mutation TanStack Query), invalidation de la requête de liste ; aucun paramètre d'action dans l'URL.

## 06_public_category_list

### Description

- Tout internaute voit les catégories racines et leurs sous-catégories, chacune menant à la liste de ses annonces.
- **Interface** : reproduire — charte cible (TR-05)

### Baseline résumée

- `GET /category-list.php` : racines par blocs de trois séparés d'un `<hr />`, chacune en lien vers `ad-list.php?category=<slug>&pageID=0`, puis ses sous-catégories si l'arbre en porte ; « Create Categories first! » si l'arbre est vide ; aucun contrôle d'accès (R14 ; `category-list.php:10-14`, `templates/category-list.php:9-42`).
- Sur la pile du legacy, aucune sous-catégorie n'est chargée ni affichée (D11) ; une catégorie dont le parent n'est pas une racine existante n'apparaît jamais (RA-06_public_category_list-03).
- Références d'interface : `ui/02_categories/06_public_category_list/` (état `defaut` ; `vide` sans capture, il exige une base sans catégorie, et son texte « Create Categories first! » est porté par l'analyse).

### Delta

- **Porté tel quel** : racines par blocs de trois, liens vers la liste des annonces filtrée par slug, « Create Categories first! » pour un arbre vide, page publique sans contrôle d'accès.
- **À recréer** : route publique de la SPA et appel d'API de l'arbre mis en cache (TR-01, TR-06) ; lien vers la route de la liste des annonces (TR-01).
- **À changer fonctionnellement** : sous-catégories affichées sous leur racine (E01) ; catégories orphelines des données legacy reprises comme racines (E02).
- **À supprimer ou simplifier** : recopie des paramètres GET de la page courante dans les liens (`admin/include/common.php:203-214`), remplacée par les routes de la SPA (TR-01).

### Écarts au legacy

| ID | Comportement legacy (source) | Nature | Proposition | Recommandation | Décision |
|----|------------------------------|--------|-------------|----------------|----------|
| E01 | Les sous-catégories ne sont jamais chargées : la liaison des paramètres de la requête des enfants échoue, la page ne montre que les racines (D11, RA-06_public_category_list-04 ; `admin/include/db.php:155-158`, `admin/include/db-tree-table.php:128-134`, `templates/category-list.php:23-31`) | Bug | Arbre complet lu par l'API ; chaque sous-catégorie listée sous sa racine, en lien vers la liste de ses annonces | Corriger | Corriger : D-G — décidé par PO et Tech lead, 2026-11-25, recommandation acceptée |
| E02 | Les données legacy peuvent contenir des catégories dont le parent est inexistant ou n'est pas une racine (D1, D5), invisibles partout (RA-06_public_category_list-03 ; `admin/include/db-tree-table.php:124-134`) | Intégrité des données | À la reprise, une catégorie dont le parent est inexistant ou n'est pas une racine est reprise comme racine, placée en dernier, et listée dans le rapport de reprise | Corriger | Corriger : à la reprise, une catégorie dont le parent est inexistant ou n'est pas une racine est reprise comme racine, placée en dernier, et listée dans le rapport de reprise — décidé par PO et Tech lead, 2026-11-25, recommandation acceptée |

### Mapping cible

- **Back** : action publique (sans authentification) qui rend l'arbre à deux niveaux trié par ordre (racines et sous-catégories : nom, slug), partagée avec `07_category_selector`.
- **Front** : route publique des catégories dans le layout commun ; requête TanStack Query mise en cache ; blocs de trois racines et leurs sous-catégories ; liens vers la route de la liste des annonces filtrée par slug (`11_ads`).

## 07_category_selector

### Description

- Les formulaires du site proposent une liste déroulante de toutes les catégories, présélectionnée sur la valeur saisie ou la catégorie préférée du membre.

### Baseline résumée

- Fragment `templates/parts/select-category.php` inclus par les formulaires de dépôt, de modification d'annonce et de profil : une option par racine, puis ses sous-catégories préfixées de « - » si l'arbre en porte, toutes sélectionnables (R15, RA-07_category_selector-02 confirmé) ; présélection sur la valeur saisie, sinon sur la catégorie préférée du membre connecté ; « Create a category first! » (valeur 0) si l'arbre est vide (`templates/parts/select-category.php:1-20`).
- Sur la pile du legacy, seules les racines sont proposées (D11) ; une notice est émise pour chaque racine (D9) ; l'arbre est relu à chaque page (D7).
- Pas d'écran propre : ses états se voient dans les écrans de dépôt d'annonce et de profil, rattachés à `11_ads` et `10_users`.

### Delta

- **Porté tel quel** : racines et sous-catégories toutes sélectionnables, une racine restant un choix valide pour une annonce (RA-07_category_selector-02, confirmé) ; présélection sur la valeur saisie, puis la catégorie préférée du membre connecté ; option unique « Create a category first! » si l'arbre est vide.
- **À recréer** : composant de sélection du design system alimenté par l'appel d'API de l'arbre mis en cache (TR-01, TR-06), consommé par les formulaires de `11_ads` et `10_users`.
- **À changer fonctionnellement** : sous-catégories proposées en retrait sous leur racine (E01).
- **À supprimer ou simplifier** : notice PHP (E02) ; lecture de l'arbre à chaque page (E03).

### Écarts au legacy

| ID | Comportement legacy (source) | Nature | Proposition | Recommandation | Décision |
|----|------------------------------|--------|-------------|----------------|----------|
| E01 | Les sous-catégories ne sont jamais chargées : seules les racines sont proposées et aucune sous-catégorie ne peut être choisie (D11, RA-07_category_selector-01 ; `templates/parts/select-category.php:9-17`) | Bug | Chaque racine suivie de ses sous-catégories en retrait, toutes sélectionnables | Corriger | Corriger : D-G — décidé par PO et Tech lead, 2026-11-25, recommandation acceptée |
| E02 | Le sélecteur lit `$category['childs']` sans tester son existence : une notice est émise pour chaque racine, masquée par la configuration (D9 ; `templates/parts/select-category.php:9`) | Bug | Aucune notice : la structure de l'arbre est typée par l'API | Sans objet (TR-01) | Reproduire — décidé par PO et Tech lead, 2026-11-25, recommandation acceptée |
| E03 | L'arbre est relu à chaque page, publique ou d'administration, par une requête des racines plus une par racine, qu'il soit affiché ou non (D7 ; `admin/include/common.php:40`, `admin/include/db-tree-table.php:124-134`) | Performance | L'arbre est lu par un appel d'API dédié, mis en cache par les seuls écrans qui l'affichent | Sans objet (TR-06) | Reproduire — décidé par PO et Tech lead, 2026-11-25, recommandation acceptée |

### Mapping cible

- **Back** : l'action publique de l'arbre de `06_public_category_list`, réutilisée telle quelle.
- **Front** : composant partagé de sélection de catégorie (`components/ui/select` du design system) avec options en retrait pour les sous-catégories et présélection passée par le formulaire hôte ; hook de lecture de l'arbre (TanStack Query) partagé avec `06_public_category_list`.
