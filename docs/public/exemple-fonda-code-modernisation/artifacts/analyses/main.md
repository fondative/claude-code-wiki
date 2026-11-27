# Analyse — Classified Ads Script (legacy)

## Table des matières

- [Contexte et stack technique](#contexte-et-stack-technique)
  - [Objectif métier](#objectif-métier)
  - [Stack technique](#stack-technique)
  - [Racine et arborescence](#racine-et-arborescence)
  - [Conventions de nommage et organisation](#conventions-de-nommage-et-organisation)
- [Modules et flux](#modules-et-flux)
  - [Modules fonctionnels](#modules-fonctionnels)
  - [Modules transverses](#modules-transverses)
  - [Interactions entre modules fonctionnels](#interactions-entre-modules-fonctionnels)
  - [Consommation des modules transverses](#consommation-des-modules-transverses)
  - [Workflows et flux de données](#workflows-et-flux-de-données)
- [Intégrations externes](#intégrations-externes)
- [Acteurs et droits d'accès](#acteurs-et-droits-daccès)
  - [Acteurs](#acteurs)
  - [Hiérarchie et attribution des rôles](#hiérarchie-et-attribution-des-rôles)
  - [Droits d'accès par module](#droits-daccès-par-module)
  - [Mécanismes de contrôle](#mécanismes-de-contrôle)
- [Audit et recommandations](#audit-et-recommandations)
  - [Constats](#constats)
  - [Stratégie de tests](#stratégie-de-tests)
  - [Plan d'action](#plan-daction)
- [Historique des révisions](#historique-des-révisions)

## Contexte et stack technique

### Objectif métier

Site de petites annonces : un visiteur consulte et recherche des annonces classées par catégorie et par région ; il peut publier une annonce avec photo, même sans compte (un compte lui est alors créé automatiquement) et la gérer par un lien secret reçu par e-mail. Un membre connecté répond aux annonces, les met en favoris, note les annonces et les autres membres, et signale les abus. Un administrateur unique gère le référentiel (catégories, régions, durées de parution, contenus statiques et modèles d'e-mails), modère les contenus et bannit les utilisateurs. Le code date de 2004 et n'a pas été modernisé depuis (`README:3-11`).

Documentation existante consultée : `README` (installation, accès Docker), `docs/project-analysis.md` (liste de fonctionnalités, en anglais, non datée), `docs/feature-auth-analysis.md` et `docs/feature-category-analysis.md` (analyses de fonctionnalités antérieures), `db-install.sql` (schéma et données initiales). Aucune spécification d'API, aucun ADR, aucun test. Là où ces documents divergent du code, le code fait foi : `docs/project-analysis.md` mentionne par exemple un « Analytics and Monitoring » qui n'existe pas dans le code.

### Stack technique

| Élément | Valeur | Source |
|---|---|---|
| Langage | PHP 5.6 (README : « PHP 5.3+ »), balises courtes `<?` et `<?=` | `Dockerfile:1`, `README:23`, `admin/include/db.php:1` |
| Style | Scripts PHP procéduraux (un fichier = une page) + classes statiques d'accès aux tables | `admin/include/db-table.php:21` |
| Base de données | MySQL 5.5, InnoDB, utf8, extension `mysqli` (requêtes concaténées, aucune requête préparée utilisée) | `docker-compose.yml:23`, `admin/include/db.php:97` |
| Serveur web | Apache 2 (`mod_rewrite` activé, aucune règle définie) | `Dockerfile:19` |
| Bibliothèques | PEAR `Pager` (copiée deux fois : `Pager/` et `admin/Pager/`), GD (vignettes JPEG) | `Pager/Pager.php`, `admin/include/thumb.php:28` |
| Front | HTML XHTML 1.0 transitional, CSS statiques (`css/`, `admin/css/`), un fichier JavaScript de 57 lignes | `admin/page-header.php:1`, `js-func.js` |
| E-mail | fonction PHP `mail()`, Mailpit en environnement Docker | `docker/mailpit.ini`, `docker-compose.yml:49` |
| Gestion des dépendances | aucune (ni Composer, ni npm) | — |
| Tests | aucun | — |

Interface : web — pages HTML rendues côté serveur par des templates PHP natifs (`templates/`, `templates/forms/`, `templates/parts/`, `templates/layout/`) pour le site public, et par des pages PHP mêlant logique et HTML pour l'administration (`admin/*.php`). Aucun moteur de templates, aucun framework front, aucun design system ni fichier de tokens : les styles sont des CSS écrites à la main (`css/general.css`, `css/form.css`, `css/ad.css`…). Le passage vers la stack React cible implique donc une transposition vers la charte de la cible.

Points structurants de la stack :

- **Volumétrie** : 137 fichiers PHP, ~15700 lignes. 12 tables
- **Code embarqué** : 8 des 137 fichiers PHP (~5 000 lignes) sont les deux copies de PEAR `Pager` ; le code applicatif compte 129 fichiers et ~10 700 lignes.
- **Pile en fin de vie** : PHP 5.6 et MySQL 5.5 ne sont plus maintenus, et `common.php:38` appelle encore `mysql_error()`, supprimée en PHP 7 (constat A16).
- **Aucune gestion de dépendances** : les bibliothèques sont copiées dans le dépôt, sans Composer ni npm.

### Racine et arborescence

Racine : `classified-ads-legacy/`.

```
classified-ads-legacy/
├── *.php                 ← 25 points d'entrée publics (contrôleurs de page : ad-*.php, user-*.php, category-list.php…)
├── templates/            ← vues du site public
│   ├── layout/           ← page-top, page-right (connexion, compteurs), page-footer
│   ├── forms/            ← formulaires
│   └── parts/            ← fragments (liste d'annonces, avis, sélecteurs)
├── admin/                ← back-office : 37 écrans <table>-list|create|edit.php, setting-*.php
│   └── include/          ← cœur partagé : config, db, classes de tables, upload, vignettes
├── Pager/, admin/Pager/  ← bibliothèque PEAR Pager embarquée (deux copies)
├── css/, images/         ← ressources statiques
├── docs/                 ← analyses antérieures (en anglais)
├── db-install.sql, db-sample.sql
└── Dockerfile, docker-compose.yml, docker/
```

Les fichiers `admin/page-header.php`, `admin/page-left.php` et `admin/page-footer.php` sont des fragments de mise en page inclus par les écrans, pas des points d'entrée.

### Conventions de nommage et organisation

- **Pages publiques** : `<entité>-<action>.php` (`ad-placement.php`, `user-profile.php`), qui incluent leur vue homonyme dans `templates/`.
- **Pages d'administration** : `<table>-list|create|edit.php` ; le menu d'administration est généré à partir des noms de tables de la base (`SHOW TABLES`, `admin/include/db-user.php:70-79`), ce qui couple nom de table et nom de fichier.
- **Classes d'accès aux tables** : une classe par table dans `admin/include/db-<table>.php`, héritant de `Table` ou `TreeTable`.
- **Paramètres d'entrée** : préfixés selon leur source, `$p_` (POST), `$g_` (GET), `$r_` (REQUEST).
- **Amorçage commun** : toutes les pages commencent par `include("./admin/include/common.php")`, qui charge la configuration, ouvre la connexion, lit les arbres de catégories et de régions et calcule les compteurs de la colonne de droite (`admin/include/common.php:18-67`).

## Modules et flux

### Modules fonctionnels

Triés du plus indépendant au plus dépendant (nombre de dépendances sortantes : 0, 0, 0, 0, 1, 2, 2, 3, 3, 5, 7).

| ID | Nom | Responsabilité |
|---|---|---|
| `01_static_content` | Contenus statiques et modèles d'e-mails | Stocker et afficher les pages de contenu (conditions, aide…) et les six modèles d'e-mails système, éditables par l'administrateur. |
| `02_categories` | Catégories | Gérer l'arborescence à deux niveaux des catégories d'annonces et la page publique qui les liste. |
| `03_regions` | Régions | Gérer l'arborescence à deux niveaux des régions géographiques et la page publique qui les liste. |
| `04_expiry` | Durées de parution | Gérer la liste des durées de parution proposées au dépôt d'une annonce. |
| `05_user_reviews` | Avis sur les membres | Permettre à un membre connecté de noter et commenter un autre membre ; modération par l'administrateur. |
| `06_favourites` | Favoris | Permettre à un membre connecté d'ajouter, retirer et lister ses annonces favorites. |
| `07_ad_reviews` | Avis sur les annonces | Permettre à un membre connecté de noter et commenter une annonce, une seule fois par annonce ; modération par l'administrateur. |
| `08_responses` | Réponses aux annonces | Permettre à un membre connecté d'envoyer un message à l'annonceur, enregistré et transmis par e-mail ; modération par l'administrateur. |
| `09_reports` | Signalements d'abus | Permettre à un membre connecté de signaler une annonce, enregistrer le signalement et prévenir l'administrateur par e-mail. |
| `10_users` | Comptes utilisateurs | Inscription et activation, connexion et déconnexion, profil, changement et rappel de mot de passe, fiche publique d'un membre, bannissement, gestion des comptes par l'administrateur. |
| `11_ads` | Annonces | Dépôt (avec ou sans compte), activation, liste et recherche, consultation, impression, envoi à un ami, modification, prolongation et suppression par lien secret, sponsoring et gestion par l'administrateur. |

### Modules transverses

| ID | Nom | Responsabilité |
|---|---|---|
| `01_config` | Configuration | Fournir les paramètres du site (URL, e-mails, base, devise, chemin d'upload) en variables globales et démarrer la session. |
| `02_helpers` | Fonctions utilitaires | Formater prix, liens et chaînes de requête pour les vues. |
| `03_db_access` | Accès aux données | Ouvrir la connexion MySQL et fournir le CRUD générique des tables, plates ou arborescentes. |
| `04_picture_upload` | Upload d'images et vignettes | Valider, enregistrer une photo d'annonce et en générer la vignette. |
| `05_session_auth` | Session et contrôle d'accès | Exposer l'utilisateur connecté (session) et la garde « administrateur = utilisateur n° 1 ». |
| `06_mailing` | Envoi d'e-mails | Composer un e-mail à partir d'un modèle stocké en base et l'envoyer par `mail()`. |
| `07_layout` | Mise en page et navigation | Fournir l'en-tête, la colonne de droite (connexion, compteurs), le pied de page et le menu d'administration communs à toutes les pages. |

#### 01_config
- **Fichiers** : `admin/include/config.php`, `admin/include/config.docker.php` (monté à la place du précédent par `docker-compose.yml:7`).
- **Fonctions/API clés** : variables globales `$site_url`, `$upload_path`, `$site_title`, `$admin_mail`, `$noreply`, `$db_host`, `$db_name`, `$db_user`, `$db_pass`, `$currency` ; `session_start()` et en-tête `Content-Type` (`config.php:26-27`).
- **Points d'attention** : configuration en dur dans un fichier PHP versionné, lue par `global` dans tout le code ; fuseau horaire fixé à `America/Chicago` (`config.php:7`) ; `display_errors` désactivé sans journalisation de remplacement (`config.php:5`).
- **Décision de migration** : remplacer par la configuration par environnement de la cible (variables d'environnement, secrets hors dépôt).

#### 02_helpers
- **Fichiers** : `admin/include/common.php:82-233`.
- **Fonctions/API clés** : `str_to_currency()` (`common.php:163`), `create_web_link()` (`:82`), `create_mail_link()` (`:99`), `build_query_string()` (`:203`), utilisées par `Ad::get_all()` et les vues ; `slug()` (appelée par `admin/static-content-create.php:67`, `admin/category-create.php` et `admin/region-create.php` pour générer un slug) ; `get_host_from_url()` sans appelant ; `debug()` appelée en production (`ad-placement.php:225`).
- **Points d'attention** : `str_to_currency()` réimplémente à la main le formatage de nombre ; les liens sont construits par concaténation sans échappement HTML.
- **Décision de migration** : supprimer — formatage et génération d'URL natifs de la cible ; `debug()` ne doit pas être reprise.

#### 03_db_access
- **Fichiers** : `admin/include/db.php`, `admin/include/db-table.php`, `admin/include/db-tree-table.php`, et une classe par table dans `admin/include/db-*.php`.
- **Fonctions/API clés** : `db::connect()`, `db::query()`, `escape()` (`db.php:226`) ; `Table::create|get_one|get_all|count|update|exists|delete` (`db-table.php:54-246`) ; `TreeTable::get_tree|set_order|update` pour catégories et régions (`db-tree-table.php:118-235`).
- **Points d'attention** : SQL construit par concaténation ; `get_all()` accepte un fragment SQL brut (`$text_filter`) que les contrôleurs fabriquent à partir des entrées ; `Ad::get_all()` surcharge le filtre sans aucun échappement (`db-ad.php:78`) ; requêtes préparées utilisées à un seul endroit, `TreeTable::get_tree()` (`db-tree-table.php:128-132`), où elles échouent : `db::bind_param()` passe `func_get_args()` par valeur à `mysqli_stmt::bind_param`, qui exige des références sous PHP 5.6 (`db.php:155-158`, `Dockerfile:1`), si bien qu'aucune sous-catégorie ni sous-région n'est jamais chargée (A21) ; erreurs SQL ignorées (`db.php:131`) ; connexion globale `$db` ; `exit(mysql_error())` sur une connexion `mysqli` (`common.php:38`).
- **Décision de migration** : remplacer par l'ORM et les requêtes paramétrées de la cible ; le modèle de données (`db-install.sql`) est à reprendre avec de vraies clés étrangères.

#### 04_picture_upload
- **Fichiers** : `admin/include/picture-upload.php`, `admin/include/thumb.php`.
- **Fonctions/API clés** : inclusion de `picture-upload.php` avec `$p_picture`, `$picture_path`, `$thumb_path` en variables ; `create_thumb()` (`thumb.php:28`), `get_thumb_size()` (`thumb.php:105`).
- **Points d'attention** : le type de fichier n'est vérifié que par le type MIME fourni par le client (`picture-upload.php:48`) et le fichier est déplacé même si une vérification a échoué (`:63`) ; l'extension d'origine est conservée (`:54-59`) ; dossiers créés en `0777` sous la racine web (`:61`, `:70`) ; JPEG uniquement ; `admin/ad-create.php:112` inclut un `upload_picture.php` qui n'existe pas ; `create_thumb()` appelle `throww()`, définie nulle part, quand l'image ne se lit pas : un faux JPEG provoque une erreur fatale et une réponse 500 vide (`thumb.php:43`, `:52` ; A25).
- **Décision de migration** : remplacer par le stockage de fichiers de la cible (validation du contenu réel, stockage hors racine exécutable, redimensionnement par une bibliothèque).

#### 05_session_auth
- **Fichiers** : `admin/include/db-user.php:97-237`, garde répétée en tête de chaque page `admin/*.php` (ex. `admin/ad-list.php:15-18`) et de `user-ban.php:12`.
- **Fonctions/API clés** : `User::login()`, `User::is_logged_in()`, `User::get_id()`, `User::get_name()`, `User::get_email()`, `User::get_prop()` ; test `User::get_id() != 1` pour l'administration.
- **Points d'attention** : session PHP native contenant les données du profil ; le rôle d'administrateur est l'identifiant 1 en dur, sans notion de rôle ; plusieurs redirections ne sont pas suivies d'un `exit` (`user-profile.php:12`, `user-new-password.php:12`) ; la connexion ne vérifie pas que le compte est actif (`db-user.php:99`) ; `is_logged_in()` ne teste que `isset($_SESSION['userid'])` (`db-user.php:125-128`) : un compte banni ou supprimé garde sa session et ses droits de membre (A23) ; un membre connecté qui ouvre un écran d'administration arrive sur une page d'administration vide, sans formulaire de connexion, menu ni lien de déconnexion (`admin/index.php:55`, `:88-96`, `admin/page-left.php:7`, `admin/page-header.php:31`).
- **Décision de migration** : remplacer par l'authentification et les rôles de la cible (au moins `ROLE_USER` et `ROLE_ADMIN`), avec mots de passe hachés.

#### 06_mailing
- **Fichiers** : appels `mail()` dans `ad-placement.php:223-228`, `user-registration.php:113`, `user-lost-password.php:52`, `ad-respond.php:49`, `ad-report.php:51`, `ad-sending.php:58`, `admin/user-lost-password.php`, … ; modèles lus par `StaticContent::get_content()` (`admin/include/db-static-content.php:43`).
- **Fonctions/API clés** : `StaticContent::get_content($slug)` puis `eval("\$message = \"$message\";")` pour interpoler les variables locales dans le modèle, puis `mail($to, $subject, $message, "From: $noreply")`.
- **Points d'attention** : le modèle stocké en base est exécuté par `eval()` (exécution de code PHP par quiconque peut éditer un contenu statique) ; envois synchrones sans gestion d'échec ; plusieurs contenus sont aussi affichés à l'écran (`ad-placement.php:225`, `ad-report.php:48`) ; texte brut seulement.
- **Décision de migration** : remplacer par le service d'e-mail de la cible avec des modèles à variables nommées, sans évaluation de code ; reprendre le contenu des six modèles de `db-install.sql`.

#### 07_layout
- **Fichiers** : `templates/layout/page-top.php`, `templates/layout/page-right.php`, `templates/layout/page-footer.php`, `templates/parts/*.php`, `admin/page-header.php`, `admin/page-left.php`, `admin/page-footer.php`, initialisation dans `admin/include/common.php:40-67`.
- **Fonctions/API clés** : variables globales `$categories`, `$regions`, `$statics` (liens de pied de page), compteurs `$ct_fresh`, `$ct_all`, `$ct_expirys` (`common.php:46-48`), `$menu` d'administration (`User::get_menu()`, `db-user.php:66`), fil d'Ariane (`common.php:53-67`).
- **Points d'attention** : quatre requêtes de comptage et deux lectures d'arbre exécutées à chaque page, même quand la page ne les affiche pas ; menu d'administration dérivé de `SHOW TABLES` ; aucun échappement HTML des valeurs affichées ; le second lien du fil d'Ariane de l'administration mène à une adresse inexistante (`static content-content-list.php`…, `admin/include/common.php:57-63`) ; les liens du menu public sont écrits sans guillemets (`templates/layout/page-top.php:40-43`) ; le sélecteur de région partagé lit la propriété de session `regio` au lieu de `region` (`templates/parts/select-region.php:14`).
- **Décision de migration** : remplacer par le layout et le routage de l'application React cible ; les compteurs deviennent un appel d'API dédié.

Aucune logique métier résidente en base n'a été trouvée dans le dépôt : `db-install.sql` ne déclare ni procédure stockée, ni déclencheur, ni vue, et aucune tâche planifiée n'est décrite. Si la base de production en porte, ces éléments sont à ajouter ici par l'équipe.

### Interactions entre modules fonctionnels

| Module | Dépend de | Nature de l'interaction |
|---|---|---|
| `01_static_content` | — | Feuille : aucun appel sortant. |
| `02_categories` | — | Feuille : aucun appel sortant. |
| `03_regions` | — | Feuille : aucun appel sortant. |
| `04_expiry` | — | Feuille : aucun appel sortant. |
| `05_user_reviews` | `10_users` | Vérifie que le membre évalué existe et est actif (`user-review.php:14`) ; l'auteur est le membre connecté (`user-review.php:40`). |
| `06_favourites` | `10_users`, `11_ads` | Exige un membre connecté (`user-favourites.php:16`) ; vérifie que l'annonce est active (`:20`) et liste les favoris via `Ad::get_all()` (`admin/include/db-favourite.php:50`). |
| `07_ad_reviews` | `10_users`, `11_ads` | Vérifie que l'annonce est active (`ad-review.php:14`) ; un avis par membre et par annonce (`:28`). |
| `08_responses` | `01_static_content`, `10_users`, `11_ads` | Lit l'annonce et l'e-mail de l'annonceur (`ad-respond.php:18`) ; exige un membre connecté (`:20`) ; e-mail construit sur le modèle `ad-response-email` (`:46`). |
| `09_reports` | `01_static_content`, `10_users`, `11_ads` | Lit l'annonce (`ad-report.php:18`) ; exige un membre connecté (`:20`) ; e-mail à l'administrateur sur le modèle `abuse-report` (`:46`). |
| `10_users` | `01_static_content`, `02_categories`, `03_regions`, `05_user_reviews`, `11_ads` | Modèles `user-registration-email` et `user-lost-pasword-email` (`user-registration.php:110`, `user-lost-password.php:49`) ; catégorie et région préférées du profil (`templates/forms/user-profile-form.php:47`) ; la fiche publique affiche les avis reçus (`user-view.php:20`) ; le bannissement supprime une annonce du membre, la première trouvée (`user-ban.php:27`, limite par défaut de 1). |
| `11_ads` | `01_static_content`, `02_categories`, `03_regions`, `04_expiry`, `06_favourites`, `07_ad_reviews`, `10_users` | Modèles `ad-activation-email`, `user-registration-email`, `ad-sending-email` (`ad-placement.php:211-220`, `ad-sending.php:55`) ; filtres et libellés par catégorie et région (`ad-list.php:81-83`, `admin/include/db-ad.php:87-104`) ; durée choisie au dépôt (`ad-placement.php:157`) ; la page d'annonce affiche l'état favori et les avis (`ad.php:21-23`) ; crée le compte d'un déposant inconnu et vérifie la liste des bannis (`ad-placement.php:150`, `:199`). |

Couplages implicites, hors appels : `10_users` et `11_ads` partagent la colonne `ad.email`, qui sert de lien entre une annonce et son propriétaire (`admin/include/db-ad.php:55`), en plus de `ad.user_id` ; la session (`$_SESSION['email']`) décide de l'affichage des liens de gestion d'une annonce (`templates/ad.php:100`). `10_users` et `11_ads` dépendent l'un de l'autre : le dépôt crée des comptes, le bannissement supprime une annonce.

### Consommation des modules transverses

| Module fonctionnel | `01_config` | `02_helpers` | `03_db_access` | `04_picture_upload` | `05_session_auth` | `06_mailing` | `07_layout` |
|---|---|---|---|---|---|---|---|
| `01_static_content` | ✓ | ✓ (`build_query_string`, liste d'administration) | ✓ | — | ✓ (garde administrateur) | ✓ (fournit les modèles) | ✓ |
| `02_categories` | ✓ | ✓ (`build_query_string`) | ✓ (`TreeTable`) | — | ✓ (garde administrateur) | — | ✓ |
| `03_regions` | ✓ | ✓ (`build_query_string`) | ✓ (`TreeTable`) | — | ✓ (garde administrateur) | — | ✓ |
| `04_expiry` | ✓ | ✓ (`build_query_string`, liste d'administration) | ✓ | — | ✓ (garde administrateur) | — | ✓ |
| `05_user_reviews` | ✓ | ✓ (`build_query_string`, liste d'administration) | ✓ | — | ✓ | — | ✓ |
| `06_favourites` | ✓ | ✓ (via `Ad::get_all`) | ✓ | — | ✓ | — | ✓ |
| `07_ad_reviews` | ✓ | ✓ (`build_query_string`, liste d'administration) | ✓ | — | ✓ | — | ✓ |
| `08_responses` | ✓ | ✓ (`build_query_string`, liste d'administration) | ✓ | — | ✓ | ✓ | ✓ |
| `09_reports` | ✓ | ✓ (`build_query_string`, liste d'administration) | ✓ | — | ✓ | ✓ | ✓ |
| `10_users` | ✓ | ✓ (`build_query_string`, liste d'administration) | ✓ | — | ✓ | ✓ | ✓ |
| `11_ads` | ✓ | ✓ (`str_to_currency`, `create_web_link`, `create_mail_link`, `build_query_string`, `debug`) | ✓ | ✓ | ✓ | ✓ | ✓ |

### Workflows et flux de données

**Dépôt d'une annonce par un visiteur sans compte** (`ad-placement.php`).
1. Le formulaire est validé (nom, e-mail, titre, description ≤ 500 caractères, catégorie, région, durée, acceptation des conditions), la photo éventuelle est enregistrée sous `upload/AAAA/MM/JJ/picture/` avec sa vignette.
2. Si l'e-mail ou l'adresse IP figure dans `user_ban`, l'annonce n'est pas créée mais la page affiche un succès avec l'identifiant fictif 666666 (`ad-placement.php:152`). En pratique seul l'e-mail déclenche ce refus : la comparaison sur l'adresse IP ne correspond jamais (A22).
3. Sinon l'annonce est créée inactive avec un code secret (`md5(uniqid(rand()))`) et une date d'expiration = aujourd'hui + durée choisie.
4. Si l'e-mail est inconnu, un compte inactif est créé : identifiant = 6 premiers caractères de l'e-mail, mot de passe = 6 premiers caractères du code de l'annonce (`ad-placement.php:193-197`) ; un e-mail d'inscription contenant ce mot de passe est envoyé.
5. Un e-mail d'activation contient les liens d'activation, de modification, de prolongation et de suppression, tous porteurs de l'identifiant et du code.
6. Le clic sur le lien d'activation passe l'annonce à `active=1` (`ad-activation.php:22`). Le compte créé à l'étape 4 n'est pas activé, contrairement à ce qu'annonce le modèle d'e-mail.

**Dépôt par un membre connecté** : nom et e-mail sont repris de la session et l'annonce est activée immédiatement (`ad-placement.php:160-187`), sans e-mail.

**Gestion d'une annonce par lien secret** : `ad-modification.php`, `ad-extension.php`, `ad-removal.php` n'exigent pas de connexion, seulement le couple `id` + `code`. La page d'annonce n'affiche ces liens qu'au membre dont l'e-mail est celui de l'annonce, ou à l'administrateur (`templates/ad.php:100-104`).

**Liste et recherche** (`ad-list.php`) : trois listes prédéfinies (`all`, `fresh` = modifiées aujourd'hui, `expirys` = expirant aujourd'hui) ou une recherche par préfixe (`LIKE 'texte%'`) dans les champs cochés, filtrée par catégorie ou région (le parent inclut ses enfants) ; 15 annonces par page, sponsorisées en tête. Seul `active=1` est filtré : une annonce expirée reste visible (aucune tâche ne traite l'expiration, la colonne `expirednotice` n'est jamais écrite).

**Interactions entre membres** : réponse (enregistrée dans `response` + e-mail à l'annonceur), signalement (`report` + e-mail à l'administrateur), avis sur une annonce (`ad_review`) ou sur un membre (`user_review`), favoris (`favourite`). Toutes exigent une session, vérifiée au moment de l'envoi du formulaire seulement.

**Bannissement** (`user-ban.php`) : l'administrateur copie la ligne `user` dans `user_ban`, supprime **une seule** annonce du membre (`Ad::delete()` garde sa limite par défaut de 1, `user-ban.php:27`, `admin/include/db-table.php:226-237`) puis le compte. La liste `user_ban` est ensuite consultée à l'inscription et au dépôt d'annonce, par e-mail ou adresse IP, mais seul l'e-mail correspond en pratique (A22) ; la session du banni n'est pas fermée (A23).

**Administration** : chaque table a ses pages liste, création, édition. Les actions de suppression et de changement d'ordre passent par des paramètres GET (`admin/ad-list.php:21-34`, `admin/include/db-tree-table.php:201`).

## Intégrations externes

| Intégration | Usage | Source |
|---|---|---|
| Base MySQL 5.5 | Seule persistance : 12 tables (`ad`, `ad_review`, `category`, `expiry`, `favourite`, `region`, `report`, `response`, `static-content`, `user`, `user_ban`, `user_review`) sans clé étrangère | `db-install.sql`, `docker-compose.yml:22` |
| Serveur SMTP via `mail()` | Envoi des e-mails système ; Mailpit (port 8025) capte les e-mails en environnement Docker | `docker/mailpit.ini`, `docker-compose.yml:49` |
| Système de fichiers local | Photos et vignettes sous `./upload/AAAA/MM/JJ/` dans la racine web | `admin/include/config.php:10`, `admin/include/picture-upload.php:61` |
| phpMyAdmin | Outil d'administration de la base exposé sur le port 8081 en Docker (hors application) | `docker-compose.yml:37` |
| Validateurs W3C | Simples liens sortants en colonne de droite, aucun appel serveur | `templates/layout/page-right.php:87`, `:93` |

Aucune API tierce, aucun webhook, aucune file de messages, aucune API exposée : l'application ne sert que des pages HTML.

## Acteurs et droits d'accès

### Acteurs

| ID | Nom | Type | Description | Source |
|---|---|---|---|---|
| `ACT-visitor` | Visiteur | anonyme | Internaute non connecté : consulte, recherche, imprime et envoie des annonces à un ami, dépose une annonce (un compte lui est créé), s'inscrit, demande un rappel de mot de passe. | déduit |
| `ACT-ad-link-holder` | Détenteur d'un lien de gestion | anonyme | Toute personne en possession du lien reçu par e-mail au dépôt (identifiant + code) : active, modifie, prolonge ou supprime l'annonce sans se connecter. | `ad-modification.php:16`, `ad-extension.php:15`, `ad-removal.php:18` |
| `ACT-member` | Membre | humain | Utilisateur connecté : dépose des annonces publiées immédiatement, répond aux annonceurs, gère ses favoris, note annonces et membres, signale des abus, gère son profil et son mot de passe. | `db-install.sql` (table `user`), déduit (aucune colonne de rôle) |
| `ACT-admin` | Administrateur | humain | Le compte d'identifiant 1, unique : gère référentiels, contenus, comptes, annonces, avis, réponses et signalements, et bannit les membres. | `admin/ad-list.php:15`, `db-install.sql` (ligne `user` n° 1) |

Aucun acteur `système` : l'application n'a ni tâche planifiée, ni webhook entrant, ni consommateur d'API.

### Hiérarchie et attribution des rôles

- Il n'existe pas de rôle en base : un membre est une ligne de `user`, l'administrateur est la ligne d'identifiant 1, créée par `db-install.sql` (identifiant `admin`). Aucun autre compte ne peut devenir administrateur, et l'administrateur ne peut pas être modifié par l'écran d'édition des comptes (`admin/user-edit.php:17`, garde `$g_id < 2`).
- L'administrateur cumule les droits du membre sur le site public (même session, `templates/ad.php:100`).
- Un compte membre est créé par l'inscription (`user-registration.php:93`), automatiquement au premier dépôt d'annonce avec un e-mail inconnu (`ad-placement.php:199`), ou par l'administrateur (`admin/user-create.php`). Le champ `active` est posé à 0 puis passé à 1 par le lien d'activation (`user-registration.php:133`), mais il n'est contrôlé nulle part à la connexion.

### Droits d'accès par module

Le détail action par action figure dans la section Contrôle d'accès de chaque analyse de module (`<id>.md`).

| Module | `ACT-visitor` | `ACT-ad-link-holder` | `ACT-member` | `ACT-admin` |
|---|---|---|---|---|
| `01_static_content` | lecture | lecture | lecture | administration |
| `02_categories` | lecture | lecture | lecture | administration |
| `03_regions` | lecture | lecture | lecture | administration |
| `04_expiry` | lecture | lecture | lecture | administration |
| `05_user_reviews` | lecture | lecture | écriture | administration |
| `06_favourites` | — | — | écriture | écriture |
| `07_ad_reviews` | lecture | lecture | écriture | administration |
| `08_responses` | — | — | écriture | administration |
| `09_reports` | — | — | écriture | administration |
| `10_users` | écriture | écriture | écriture | administration |
| `11_ads` | écriture | écriture | écriture | administration |

### Mécanismes de contrôle

Quatre mécanismes, tous codés à la main dans les pages : authentification par formulaire, session PHP native, garde d'administration recopiée d'écran en écran, et code secret par annonce à la place d'un contrôle de propriété.

### Authentification

Formulaire identifiant + mot de passe sur le site (`templates/layout/page-right.php:9` → `user-login.php`) et sur l'administration (`admin/index.php:14`). `User::login()` cherche une ligne `user` avec l'identifiant et le mot de passe en clair (`admin/include/db-user.php:99`) ; le message d'erreur parle d'e-mail, mais seule la colonne `username` est comparée. Après connexion sur le site, l'utilisateur est renvoyé vers le `Referer` (`user-login.php:38`). Déconnexion par `?logout` (`session_destroy()`, `user-login.php:36`).

### Session

Session PHP native démarrée dans la configuration (`admin/include/config.php:26`) ; le profil (identifiant, nom, e-mail, téléphone, ville, région, catégorie, site web) y est copié à la connexion (`db-user.php:107-115`) et mis à jour avec le profil (`db-user.php:150-155`). Aucune régénération d'identifiant de session, aucune expiration applicative ; le bannissement et la suppression d'un compte ne ferment pas sa session (`user-ban.php:25-29`, `db-user.php:125-128` ; A23).

### Autorisation

Garde d'administration `if (!User::is_logged_in() || User::get_id() != 1) { header('Location: index.php'); exit(); }`, en tête de 35 des 37 écrans d'administration (ex. `admin/ad-list.php:15-18`) et de `user-ban.php:12` ; les deux écrans sans garde sont la connexion et le rappel de mot de passe. Les actions des membres testent seulement `User::is_logged_in()`, au moment du traitement du formulaire (`ad-respond.php:20`, `ad-review.php:20`, `ad-report.php:20`, `user-review.php:20`, `user-favourites.php:16`). Un membre connecté autre que le n° 1 que la garde d'administration renvoie vers `admin/index.php` y trouve une page vide, puisque le formulaire de connexion n'est affiché qu'à qui n'a pas de session (`admin/index.php:55`, `:88-96`).

### Restriction par propriété de la ressource

Les actions sur une annonce ne vérifient pas l'identité du propriétaire : elles exigent le code secret de l'annonce (`ad-modification.php:16`, `ad-extension.php:15`, `ad-removal.php:18`, `ad-activation.php:22`). La propriété ne sert qu'à décider d'afficher les liens, par comparaison de l'e-mail de session avec celui de l'annonce (`templates/ad.php:100`). Un membre ne modifie que son propre profil et son propre mot de passe (`User::get_id()`, `db-user.php:152`).

**Zones sans aucun contrôle d'accès**

publiques par conception : `index.php`, `ad-list.php`, `ad.php`, `ad-print.php`, `ad-sending.php`, `ad-placement.php`, `category-list.php`, `region-list.php`, `static-content.php`, `user-view.php`, `user-login.php`, `user-registration.php`, `user-lost-password.php`, `admin/index.php`, `admin/user-lost-password.php`

Sur `ad-respond.php`, `ad-review.php`, `ad-report.php` et `user-review.php`, la garde de traitement ne couvre que la branche d'envoi du formulaire (`:20`) ; la page s'ouvre sans connexion, mais un visiteur n'y voit que le panneau « Please log in to use this function », le formulaire n'étant inclus que pour un utilisateur connecté (`templates/ad-respond.php:7-11`, `:52` ; `templates/ad-review.php:52` ; `templates/ad-report.php:52` ; `templates/user-review.php:60`). Sur `user-profile.php` et `user-new-password.php`, la redirection d'un visiteur non connecté n'est pas suivie d'un `exit` (`:12`) : la suite de la page s'exécute quand même (A11). Sur `ad-activation.php`, `ad-modification.php`, `ad-extension.php` et `ad-removal.php`, seul le code secret de l'annonce est exigé.

**Écarts relevés, à arbitrer avant transposition** :

- Le droit d'administration est attaché au compte n° 1, sans notion de rôle (`admin/ad-list.php:15`) : reprendre un administrateur unique, ou introduire un rôle attribuable ? (A2)
- Une annonce se gère par simple lien secret, sans connexion (`ad-modification.php:16`) : conserver ce parcours pour les déposants sans compte, ou exiger la connexion du propriétaire ?
- Un compte non activé peut se connecter (`admin/include/db-user.php:99`) : reproduire, ou bloquer la connexion jusqu'à l'activation ? (A9)
- Une annonce expirée reste visible (`ad-list.php:42`) : masquer les annonces expirées ? (A10)
- Un membre connecté publie sans activation ni modération (`ad-placement.php:160-187`) : comportement à conserver ?
- L'envoi d'une annonce à un ami est ouvert aux visiteurs anonymes (`ad-sending.php:16`) : le réserver aux membres ou le limiter ? (A12)
- Un déposant banni voit un faux succès avec l'identifiant 666666 (`ad-placement.php:152`) : reproduire ce leurre, ou afficher un refus ?
- Le bannissement par adresse IP, prévu par le code, ne bloque jamais un banni (`db-install.sql:215`, `:251`) et sa session reste ouverte (`user-ban.php:25-29`) : faut-il un vrai bannissement par IP et la fermeture des sessions du banni dans la cible ? (A22, A23)

## Audit et recommandations

Audit statique : il repose sur la lecture du code et du schéma, sans exécution de l'application ni test d'intrusion.

### Constats

| # | Constat | Criticité | Catégorie | Impact | Source | Recommandation |
|---|---|---|---|---|---|---|
| A1 | Les mots de passe sont stockés en clair (colonne `varchar(10)`), comparés en SQL et renvoyés en clair par e-mail lors du rappel de mot de passe. | Critique | Sécurité | Étendu | `db-install.sql` (table `user`), `admin/include/db-user.php:99`, `user-lost-password.php:47-52` | Hacher les mots de passe et remplacer le rappel par une réinitialisation à lien à usage unique. |
| A2 | Le compte administrateur est livré avec des identifiants par défaut (`admin` / `admin12`) et le droit d'administration est attaché à l'identifiant 1 en dur. | Critique | Sécurité | Étendu | `db-install.sql` (insertion `user` n° 1), `admin/ad-list.php:15` | Supprimer les identifiants par défaut, imposer leur création à l'installation et introduire un rôle d'administration explicite. |
| A3 | Injections SQL accessibles sans authentification : `Ad::get_all()` insère les valeurs des filtres sans échappement, atteint avec `$_GET['id']` brut par `ad-print.php` et avec le code par `ad-modification.php` ; les slugs de catégorie et de région de la recherche sont concaténés tels quels. | Critique | Sécurité | Étendu | `admin/include/db-ad.php:78`, `ad-print.php:12`, `ad-modification.php:16`, `ad-list.php:81`, `ad-list.php:83` | Utiliser exclusivement des requêtes paramétrées et ne plus accepter de fragment SQL construit à partir d'entrées. |
| A4 | Le téléversement de photo conserve l'extension fournie, ne vérifie que le type MIME déclaré par le client, déplace le fichier même après un échec de validation et l'enregistre dans un dossier `0777` de la racine web : un script peut être déposé puis exécuté par le serveur. | Critique | Sécurité | Étendu | `admin/include/picture-upload.php:48`, `admin/include/picture-upload.php:54-63` | Valider le contenu réel du fichier, renommer avec une extension imposée et stocker les fichiers hors de toute zone exécutable. |
| A5 | Les modèles d'e-mails stockés en base sont exécutés par `eval()` : quiconque peut modifier un contenu statique exécute du code PHP sur le serveur. Limité à l'administrateur, donc niveau retenu Élevée. | Élevée | Sécurité | Étendu | `ad-placement.php:212`, `ad-respond.php:47`, `ad-report.php:47`, `user-lost-password.php:50`, `admin/static-content-edit.php:47` | Remplacer l'évaluation de code par une substitution de variables nommées dans les modèles. |
| A6 | Des traces de débogage affichent dans la page les e-mails envoyés, dont le mot de passe généré d'un compte et le code de gestion de l'annonce : en déposant une annonce avec l'e-mail d'un tiers, on obtient le mot de passe du compte créé à son nom. | Élevée | Sécurité | Modéré | `ad-placement.php:225`, `ad-placement.php:229`, `user-registration.php:112`, `ad-report.php:48` | Supprimer tout affichage de débogage et ne communiquer les secrets que par le canal de l'e-mail. |
| A7 | Aucune valeur n'est échappée à l'affichage (aucun appel à `htmlspecialchars` dans le code) ; seule une partie des entrées passe par `strip_tags`, et les valeurs sont injectées dans des attributs HTML entre apostrophes. | Élevée | Sécurité | Étendu | `templates/ad.php:39`, `templates/ad.php:75`, `templates/layout/page-right.php:55`, `admin/include/common.php:88` | Échapper systématiquement toute donnée à l'affichage selon son contexte (texte, attribut, URL). |
| A8 | Aucune protection CSRF : toutes les actions sont des formulaires sans jeton, et les suppressions, le sponsoring, le changement d'ordre et le bannissement s'exécutent par un simple lien GET. | Élevée | Sécurité | Étendu | `admin/ad-list.php:21-34`, `user-ban.php:17-30`, `ad-removal.php:20` | Exiger une requête POST avec jeton anti-CSRF pour toute action qui modifie des données. |
| A9 | La connexion ne vérifie pas que le compte est activé : un compte jamais confirmé, y compris créé automatiquement au nom d'un tiers, peut se connecter. | Élevée | Sécurité | Modéré | `admin/include/db-user.php:99`, `ad-placement.php:205` | Refuser la connexion des comptes non activés. |
| A10 | L'expiration des annonces n'est jamais appliquée : les listes ne filtrent que `active=1`, aucune tâche planifiée n'existe et la colonne `expirednotice` n'est jamais écrite. | Élevée | Intégrité des données | Modéré | `ad-list.php:42`, `admin/include/common.php:47`, `db-install.sql` (colonne `expirednotice`) | Filtrer les annonces expirées à l'affichage et traiter l'expiration par une tâche planifiée avec notification. |
| A11 | Plusieurs pages réservées redirigent sans interrompre l'exécution : le traitement qui suit l'en-tête `Location` est tout de même exécuté. | Moyenne | Sécurité | Modéré | `user-profile.php:12`, `user-new-password.php:12`, `user-registration.php:12`, `user-lost-password.php:12` | Interrompre systématiquement le traitement après un refus d'accès. |
| A12 | L'envoi d'une annonce à un ami est ouvert aux visiteurs anonymes, sans limite ni captcha, avec un nom d'expéditeur libre : le site peut servir de relais d'e-mails non sollicités. | Moyenne | Sécurité | Limité | `ad-sending.php:16-58` | Limiter le débit, exiger une vérification anti-robot ou une connexion pour tout envoi d'e-mail vers un tiers. |
| A13 | Le mot de passe d'un compte créé au dépôt est dérivé du code de gestion de l'annonce (6 premiers caractères), envoyé dans le même e-mail. | Moyenne | Sécurité | Limité | `ad-placement.php:197` | Générer des secrets indépendants et ne jamais transmettre de mot de passe. |
| A14 | Les messages d'inscription et de rappel de mot de passe révèlent si un e-mail ou un identifiant est déjà enregistré. | Basse | Sécurité | Limité | `user-registration.php:63`, `user-registration.php:77`, `user-lost-password.php:40` | Renvoyer une réponse identique que le compte existe ou non. |
| A15 | Configuration et secrets dans le dépôt : `config.php` porte les accès à la base, et un fichier `.env` est présent à la racine sans être exclu par `.gitignore`. | Moyenne | Sécurité | Étendu | `admin/include/config.php:19-22`, `.gitignore` | Sortir les secrets du dépôt et les fournir par l'environnement. |
| A16 | Pile en fin de vie : PHP 5.6 (fin de support 2018), MySQL 5.5, dépôts Debian archivés acceptés sans vérification de signature, bibliothèque PEAR copiée deux fois, balises PHP courtes, appel à l'extension `mysql` supprimée en PHP 7. | Élevée | Maintenabilité | Étendu | `Dockerfile:1-4`, `docker-compose.yml:23`, `admin/include/common.php:38`, `admin/include/db.php:1` | Migrer vers une version maintenue du langage et de la base, avec gestion des dépendances. |
| A17 | Aucune gestion d'erreurs ni journalisation : les erreurs sont masquées, les échecs de requête SQL sont ignorés et aucune trace n'est conservée. | Moyenne | Qualité | Étendu | `admin/include/config.php:5`, `admin/include/db.php:131` | Centraliser la gestion des erreurs et journaliser les échecs et les actions sensibles. |
| A18 | Aucune clé étrangère en base : les liens entre annonces, membres, avis, réponses, signalements et favoris ne sont garantis par rien, et la suppression d'une annonce ou d'un compte laisse des lignes orphelines. | Moyenne | Intégrité des données | Étendu | `db-install.sql`, `user-ban.php:27-29` | Déclarer les relations avec contraintes d'intégrité et règles de suppression explicites. |
| A19 | Chaque page exécute quatre requêtes de comptage et deux lectures d'arbre complètes, qu'elle les affiche ou non. | Basse | Performance | Étendu | `admin/include/common.php:40-48` | Ne charger les compteurs et référentiels qu'aux endroits qui les affichent, avec mise en cache. |
| A20 | Aucun test automatisé, aucune analyse statique. | Moyenne | Maintenabilité | Étendu | — (aucun dossier de tests dans le dépôt) | Écrire des tests de non-régression des parcours principaux avant et pendant la migration. |
| A21 | Les sous-niveaux de l'arbre des catégories et des régions ne sont jamais chargés : la requête préparée de `TreeTable::get_tree()` échoue parce que les paramètres sont liés par valeur ; aucune sous-catégorie ni sous-région n'apparaît sur les pages publiques, dans la recherche, le dépôt, le profil ni les listes de l'administration qui en dépendent. | Élevée | Intégrité des données | Étendu | `admin/include/db.php:155-158`, `admin/include/db-tree-table.php:128-132` | Charger l'arbre par une requête qui fonctionne réellement et couvrir son affichage par un test. |
| A22 | Le bannissement par adresse IP est inopérant : la colonne `ipaddr` de `user` et de `user_ban` est un `varchar(20)` en `armscii8`, les points d'une IPv4 y sont stockés `0xA9` et une IPv6 longue est tronquée, si bien que `ipaddr='…'` ne correspond jamais ; seul l'e-mail bloque l'inscription et le dépôt. | Élevée | Sécurité | Étendu | `db-install.sql:215`, `db-install.sql:251`, `user-registration.php:84-86`, `ad-placement.php:150` | Stocker les adresses dans un type et un jeu de caractères adaptés, et vérifier le bannissement par un test. |
| A23 | La session d'un compte banni ou supprimé reste valide : `is_logged_in()` ne teste que la présence de l'identifiant en session, et un membre banni encore connecté peut publier en changeant l'e-mail posté. | Élevée | Sécurité | Étendu | `admin/include/db-user.php:125-128`, `user-ban.php:25-29`, `ad-placement.php:150`, `ad-placement.php:160-162` | Invalider les sessions d'un compte banni ou supprimé et contrôler l'existence du compte à chaque requête authentifiée. |
| A24 | Plusieurs écrans d'administration suppriment sans vérifier que l'identifiant est positif : `?d=0` exécute `DELETE … WHERE 1=1 LIMIT 1` et efface une ligne quelconque (réponses, signalements, avis). | Élevée | Intégrité des données | Modéré | `admin/response-list.php:20-23`, `admin/report-list.php:20-23`, `admin/ad_review-list.php:20-23`, `admin/user_review-list.php:20-23`, `admin/include/db-table.php:226-237` | Refuser toute suppression sans identifiant valide et ne jamais exécuter de suppression sans condition. |
| A25 | `create_thumb()` appelle une fonction `throww()` définie nulle part : un fichier qui n'est pas une vraie image provoque une erreur fatale et une réponse 500 vide au dépôt. | Moyenne | Qualité | Limité | `admin/include/thumb.php:43`, `admin/include/thumb.php:52` | Traiter l'échec de lecture d'image par un message d'erreur et non par une erreur fatale. |

### Stratégie de tests

| Type | Présence | Couverture |
|---|---|---|
| Tests unitaires | Aucun | 0 % |
| Tests d'intégration | Aucun | 0 % |
| Tests fonctionnels / E2E | Aucun | 0 % |
| Analyse statique | Aucune | — |

### Plan d'action

| Priorité | Axe | Action |
|---|---|---|
| P0 | Sécurité | Corriger les failles exploitables sans authentification : requêtes paramétrées, téléversement sûr, suppression des traces de débogage (A3, A4, A6). |
| P0 | Sécurité | Hacher les mots de passe, supprimer les identifiants par défaut, contrôler l'activation à la connexion (A1, A2, A9). |
| P1 | Sécurité | Échapper les sorties, ajouter la protection CSRF, interrompre l'exécution après un refus, supprimer `eval()` des modèles d'e-mails (A5, A7, A8, A11). |
| P1 | Fonctionnel / performance | Appliquer l'expiration des annonces et déclarer l'intégrité référentielle (A10, A18). |
| P1 | Fonctionnel / performance | Rétablir le chargement des sous-catégories et sous-régions (A21). |
| P1 | Sécurité | Rendre effectif le bannissement (adresse IP et sessions du banni) et refuser les suppressions sans identifiant valide (A22, A23, A24). |
| P2 | Architecture | Migrer vers une pile maintenue avec configuration par environnement, journalisation et gestion d'erreurs centralisées, rôles explicites (A2, A15, A16, A17). |
| P2 | Sécurité | Limiter les envois d'e-mails vers des tiers, séparer mot de passe et code de gestion, uniformiser les messages d'erreur d'identification (A12, A13, A14). |
| P2 | Maintenabilité | Remplacer l'erreur fatale du traitement d'image par une erreur gérée (A25). |
| P3 | Maintenabilité | Couvrir les parcours par des tests et alléger le chargement commun des pages (A19, A20). |

## Historique des révisions

| Révision | Date | Ajouts | Corrections |
|---|---|---|---|
| 1 | 2026-11-23 | Première analyse : 11 modules fonctionnels, 7 transverses, 4 acteurs, 20 constats d'audit ; volumétrie, points d'entrée, mécanismes de contrôle, zones sans contrôle et écarts à arbitrer. | — |
| 2 | 2026-11-24 | Report des constats transverses des analyses de module : A21 (sous-niveaux de l'arbre jamais chargés), A22 (bannissement par IP inopérant), A23 (session conservée après bannissement), A24 (`?d=0` supprime une ligne quelconque), A25 (`throww()` non définie) et leurs actions au plan ; fiches `04_picture_upload`, `05_session_auth`, `07_layout` complétées ; page d'administration vide pour un membre (Autorisation) ; écart sur le bannissement. | Corrections (le code contredit) : fiche `03_db_access` — ancienne valeur « `prepare()`/`bind_param()` présentes mais jamais utilisées » ; fiche `02_helpers` — ancienne valeur « `slug()` … sans appelant » ; workflow « Bannissement » — ancienne valeur « supprime toutes les annonces du membre » ; workflow « Dépôt » étape 2 et « Bannissement » — le blocage par adresse IP ne joue pas ; « Zones sans aucun contrôle d'accès » — ancienne valeur « la page et son formulaire s'affichent sans connexion ». ; interactions de `10_users` et couplages implicites — ancienne valeur « le bannissement supprime les annonces du membre » ; corrigé : une seule annonce. |
