# Analyse — TODO-List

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

TODO-List est un gestionnaire de tâches minimal : il permet de créer une tâche (titre, description, date d'échéance), de lister toutes les tâches enregistrées, d'en consulter une, de la modifier et de la supprimer (`README.md`, section « Fonctionnalités »).

L'application ne connaît aucun utilisateur : toute personne qui atteint le serveur voit et modifie la même liste de tâches, partagée par tous.

### Stack technique

| Élément | Valeur | Source |
|---|---|---|
| Langage | PHP >= 8.2 | `composer.json:7` |
| Framework | Symfony 7.2 (framework-bundle, form, validator, security-csrf, twig-bundle) | `composer.json:14-24`, `composer.json:73` |
| ORM | Doctrine ORM ^3.3, DBAL ^3, mapping par attributs | `composer.json:10-13`, `config/packages/doctrine.yaml:20-26` |
| Migrations | doctrine-migrations-bundle ^3.4, une migration | `composer.json:12`, `migrations/Version20250218203342.php` |
| Base de données | SQLite (syntaxe `AUTOINCREMENT` / `CLOB` de la migration), via `DATABASE_URL` | `migrations/Version20250218203342.php:23`, `config/packages/doctrine.yaml:3`, `README.md` |
| Front | Twig côté serveur, une feuille CSS statique, aucun JavaScript applicatif | `templates/`, `public/css/style.css` |
| Outils de dev | symfony/maker-bundle (génération du CRUD) | `composer.json:77`, `config/bundles.php:7` |
| Tests | Aucun : pas de PHPUnit, pas de dossier `tests/` | `composer.json:40-44` (autoload-dev déclaré sans dossier) |

Interface : web — pages HTML rendues par Twig (`templates/base.html.twig`, `templates/task/*.html.twig`), formulaires Symfony Form, style par `public/css/style.css` ; aucun design system ni fichier de tokens.

Points structurants de la stack :

- **Volumétrie** : 5 fichiers PHP, ~230 lignes. 1 tables
- **CRUD généré** : le contrôleur, le formulaire et les templates sont la sortie de `make:crud Task`, presque sans retouche (`README.md`, « Commandes utiles » ; `src/Controller/TaskController.php`).
- **Pas de composant sécurité** : `symfony/security-bundle` n'est pas installé ; seul `symfony/security-csrf` l'est (`composer.json:21`).
- **Validation inactive** : `symfony/validator` est installé mais aucune contrainte n'est déclarée et l'auto-mapping depuis Doctrine est commenté (`config/packages/validator.yaml:5-6`, `src/Entity/Task.php`).
- **Version hors maintenance** : Symfony 7.2 est une version non LTS, dont la maintenance a pris fin en juillet 2025 (`composer.json:73`).

### Racine et arborescence

Racine : `work/TODO-List` (clone du dépôt `TODO-List`).

```
TODO-List/
├── bin/console                         ← console Symfony
├── config/
│   ├── packages/                       ← configuration des bundles (doctrine, csrf, framework, twig, validator…)
│   ├── routes.yaml                     ← routes par attributs sur src/Controller/
│   └── services.yaml                   ← autowiring de src/
├── migrations/
│   └── Version20250218203342.php       ← création de la table task
├── public/
│   ├── index.php                       ← contrôleur frontal unique
│   └── css/style.css                   ← feuille de style globale
├── src/
│   ├── Controller/TaskController.php   ← 5 points d'entrée publics (routes /task)
│   ├── Entity/Task.php                 ← seule entité persistée
│   ├── Form/TaskType.php               ← formulaire de création / modification
│   ├── Repository/TaskRepository.php   ← repository Doctrine, sans requête propre
│   └── Kernel.php
└── templates/
    ├── base.html.twig                  ← gabarit commun
    └── task/                           ← index, show, new, edit, _form, _delete_form
```

Aucune route n'est déclarée sur `/` : l'application ne répond qu'à partir de `/task` (`src/Controller/TaskController.php:14`, `config/routes.yaml`).

### Conventions de nommage et organisation

- **Organisation** : arborescence Symfony standard (`Controller`, `Entity`, `Form`, `Repository`), un fichier par classe, espace de noms `App\` en PSR-4 (`composer.json:35-39`).
- **Routes** : préfixe par entité au niveau de la classe (`#[Route('/task')]`), noms `app_<entité>_<action>` (`app_task_index`, `app_task_new`…) (`src/Controller/TaskController.php:14-71`).
- **Templates** : un dossier par entité, un fichier par action (`index`, `show`, `new`, `edit`), les fragments partagés préfixés d'un tiret bas (`_form`, `_delete_form`) (`templates/task/`).
- **Formulaires** : `<Entité>Type`, lié à l'entité par `data_class` (`src/Form/TaskType.php:10-27`).
- **Langue de l'interface** : libellés en anglais générés par le maker, sauf le titre de la liste en français (« Gestion des tâches », `templates/task/index.html.twig:6`).

## Modules et flux

### Modules fonctionnels

| ID | Nom | Responsabilité |
|---|---|---|
| `01_tasks` | Tâches | Créer, lister, consulter, modifier et supprimer les tâches (titre, description, date d'échéance). |

Triés du plus indépendant au plus dépendant.

### Modules transverses

| ID | Nom | Responsabilité |
|---|---|---|
| `01_config` | Configuration et noyau | Démarre l'application et configure les bundles, le routage, la base et la protection CSRF. |
| `02_layout` | Mise en page | Fournit le gabarit HTML commun et la feuille de style de toutes les pages. |

Triés du plus indépendant au plus dépendant.

#### 01_config
- **Fichiers** : `src/Kernel.php`, `public/index.php`, `config/` (`bundles.php`, `routes.yaml`, `services.yaml`, `packages/*.yaml`), `.env` (non versionné dans ce dépôt).
- **Fonctions/API clés** : `DATABASE_URL` (`config/packages/doctrine.yaml:3`), `APP_SECRET` (`config/packages/framework.yaml:3`), session activée (`config/packages/framework.yaml:6`), jetons CSRF sans état pour les formulaires (`config/packages/csrf.yaml:3-11`), routes par attributs (`config/routes.yaml:1-5`).
- **Points d'attention** : configuration par défaut de la recette Symfony, presque sans retouche ; `.env` absent du dépôt, donc à fournir pour faire tourner l'application ; préférence d'identité PostgreSQL déclarée alors que la base est SQLite (`config/packages/doctrine.yaml:17-18`), sans effet.
- **Décision de migration** : conserver.

#### 02_layout
- **Fichiers** : `templates/base.html.twig`, `public/css/style.css`.
- **Fonctions/API clés** : blocs Twig `title`, `stylesheets`, `javascripts`, `body` (`templates/base.html.twig:6-16`) ; feuille de style chargée par `asset('css/style.css')` (`templates/base.html.twig:9`).
- **Points d'attention** : titre par défaut « Welcome! » et favicon Symfony (`templates/base.html.twig:6-7`) ; aucune navigation commune.
- **Décision de migration** : conserver.

### Interactions entre modules fonctionnels

| Module | Dépend de | Nature de l'interaction |
|---|---|---|
| `01_tasks` | — | Feuille : aucun appel sortant, seul module fonctionnel. |

### Consommation des modules transverses

| Module fonctionnel | `01_config` | `02_layout` |
|---|---|---|
| `01_tasks` | ✓ (routage, Doctrine, CSRF, session) | ✓ (tous les templates étendent `base.html.twig`) |

### Workflows et flux de données

1. **Lister** : `GET /task` → `TaskRepository::findAll()` → `task/index.html.twig` (`src/Controller/TaskController.php:17-23`). Toutes les tâches sont chargées, sans tri explicite ni pagination.
2. **Créer** : `GET /task/new` affiche `TaskType` ; `POST /task/new` valide le formulaire, `persist` + `flush`, puis redirige vers la liste en 303 (`src/Controller/TaskController.php:25-43`).
3. **Consulter** : `GET /task/{id}`, la tâche est résolue par l'identifiant de l'URL (404 si absente) (`src/Controller/TaskController.php:45-51`).
4. **Modifier** : `GET|POST /task/{id}/edit`, même formulaire, `flush`, puis redirection vers la liste (`src/Controller/TaskController.php:53-69`).
5. **Supprimer** : `POST /task/{id}` avec un jeton CSRF `delete<id>` ; un jeton invalide redirige vers la liste sans rien supprimer ni signaler (`src/Controller/TaskController.php:71-80`, `templates/task/_delete_form.html.twig:1-4`).

Donnée unique : la table `task` (`id`, `title` VARCHAR(255), `description` CLOB, `due_date` DATETIME, toutes NOT NULL) (`migrations/Version20250218203342.php:23`).

## Intégrations externes

| Intégration | Type | Usage | Source |
|---|---|---|---|
| Base SQLite | Base de données | Stockage de la table `task`, via Doctrine et `DATABASE_URL` | `config/packages/doctrine.yaml:3`, `migrations/Version20250218203342.php:23` |

Aucune API tierce, aucun webhook, aucune file de messages, aucun envoi d'e-mails.

## Acteurs et droits d'accès

### Acteurs

| ID | Nom | Type | Description | Source |
|---|---|---|---|---|
| `ACT-visitor` | Visiteur | anonyme | Toute personne qui accède à l'application. Il gère la liste de tâches partagée : il crée, consulte, modifie et supprime n'importe quelle tâche. | déduit |

Aucun rôle, aucun compte utilisateur et aucun consommateur externe n'est défini.

### Hiérarchie et attribution des rôles

Sans objet : l'application ne définit aucun rôle et n'attribue rien. `symfony/security-bundle` n'est pas installé (`composer.json:6-25`).

### Droits d'accès par module

| Module | `ACT-visitor` |
|---|---|
| `01_tasks` | écriture |

Détail action par action : `01_tasks.md`, section Contrôle d'accès.

### Mécanismes de contrôle

Un seul mécanisme existe, la protection CSRF ; il ne contrôle pas qui agit, seulement que la requête vient d'un formulaire de l'application.

### Authentification

Aucune : pas de composant sécurité, pas de pare-feu, pas de connexion (`composer.json:6-25`, `config/packages/`).

### Session

Activée, démarrée seulement à la lecture ou à l'écriture (`config/packages/framework.yaml:5-6`). Elle ne sert qu'à porter le jeton CSRF de suppression, qui n'est pas déclaré sans état (`config/packages/csrf.yaml:7-11`, `templates/task/_delete_form.html.twig:2`).

### Autorisation

Aucune garde : aucune des 5 routes de `src/Controller/TaskController.php` ne vérifie de droit ; la seule vérification est le jeton CSRF de la suppression (`src/Controller/TaskController.php:74`), et les formulaires de création et de modification portent le jeton CSRF sans état `submit` (`config/packages/csrf.yaml:3-5`).

### Restriction par propriété de la ressource

Aucune : une tâche n'a pas de propriétaire, toute tâche est accessible par son identifiant (`src/Entity/Task.php:10-24`).

**Zones sans aucun contrôle d'accès** — publiques par conception : `src/Controller/TaskController.php`. Les cinq routes (liste, création, consultation, modification, suppression) sont ouvertes à tout visiteur ; la suppression n'exige qu'un jeton CSRF valide.

**Écarts relevés, à arbitrer avant transposition** :

- Toute personne qui atteint le serveur peut modifier ou supprimer n'importe quelle tâche (`src/Controller/TaskController.php:53-80`) : est-ce voulu (outil local mono-utilisateur) ou faut-il des comptes ? Voir `A1`.
- Les tâches ne sont rattachées à personne (`src/Entity/Task.php:10-24`) : une liste commune à tous est-elle le comportement attendu ? Voir `A1`.

## Audit et recommandations

Audit statique : il repose sur la lecture du code, sans exécution de l'application ni test d'intrusion.

### Constats

| # | Constat | Criticité | Catégorie | Impact | Source | Recommandation |
|---|---|---|---|---|---|---|
| A1 | Aucune authentification ni autorisation : tout visiteur crée, modifie et supprime n'importe quelle tâche. Retenu en Élevée plutôt que Critique : l'application ne détient ni compte ni donnée personnelle, et la suppression exige un jeton CSRF. | Élevée | Sécurité | Étendu | `composer.json:6-25`, `src/Controller/TaskController.php:14-80` | Décider avec le métier si l'application doit identifier ses utilisateurs, et protéger les actions d'écriture si oui. |
| A2 | Aucune contrainte de validation : ni contrainte sur l'entité ni auto-mapping Doctrine ; un titre ou une description vide n'est arrêté que par le typage des setters ou par la base (colonnes NOT NULL). | Moyenne | Intégrité des données | Modéré | `src/Entity/Task.php:17-24`, `config/packages/validator.yaml:5-6`, `migrations/Version20250218203342.php:23` | Déclarer les règles de validation des champs (obligatoires, longueurs) au niveau de l'entité ou du formulaire. |
| A3 | Symfony 7.2 n'est plus maintenu depuis juillet 2025 : plus aucun correctif de sécurité. | Moyenne | Sécurité | Étendu | `composer.json:14-24`, `composer.json:73` | Monter sur une version maintenue du framework, de préférence une LTS. |
| A4 | Aucun test automatisé ni outil d'analyse statique : PHPUnit absent, dossier `tests/` inexistant bien que déclaré à l'autoload. | Moyenne | Maintenabilité | Étendu | `composer.json:40-44`, `composer.json:76-78` | Mettre en place des tests fonctionnels du CRUD et une analyse statique. |
| A5 | Une suppression au jeton CSRF invalide redirige vers la liste sans rien supprimer ni prévenir l'utilisateur. | Basse | Qualité | Limité | `src/Controller/TaskController.php:74-79` | Signaler à l'utilisateur l'échec de la suppression. |
| A6 | La liste charge toutes les tâches, sans tri explicite ni pagination. | Basse | Performance | Limité | `src/Controller/TaskController.php:21` | Trier la liste et la paginer. |
| A7 | Aucune route sur `/` : la racine du site renvoie une erreur 404. | Basse | Qualité | Limité | `src/Controller/TaskController.php:14`, `config/routes.yaml:1-5` | Rediriger la racine vers la liste des tâches. |
| A8 | Interface en deux langues : titre de la liste en français, tous les autres libellés en anglais ; titre par défaut « Welcome! » dans le gabarit. | Basse | Qualité | Étendu | `templates/task/index.html.twig:6`, `templates/base.html.twig:6` | Harmoniser la langue des libellés et donner un titre à l'application. |
| A9 | Aucune journalisation applicative ni gestion d'erreurs propre : pas de bibliothèque de journaux, les erreurs suivent le comportement par défaut du framework. | Basse | Maintenabilité | Étendu | `composer.json:6-25`, `config/bundles.php:3-9` | Journaliser les erreurs et les actions d'écriture. |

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
| P0 | Sécurité | Trancher avec le métier le besoin de comptes utilisateurs et, s'il existe, protéger les actions d'écriture (`A1`). |
| P1 | Sécurité | Monter sur une version maintenue du framework (`A3`). |
| P1 | Fonctionnel / performance | Déclarer les règles de validation des tâches (`A2`). |
| P1 | Maintenabilité | Poser des tests fonctionnels du CRUD et une analyse statique avant toute évolution (`A4`). |
| P2 | Fonctionnel / performance | Trier et paginer la liste, signaler l'échec d'une suppression, rediriger la racine (`A5`, `A6`, `A7`). |
| P3 | Maintenabilité | Harmoniser les libellés et ajouter une journalisation des erreurs (`A8`, `A9`). |

## Historique des révisions

| Révision | Date | Ajouts | Corrections |
|---|---|---|---|
| 1 | 2026-11-24 | Première analyse : `01_tasks`, transverses `01_config` et `02_layout`, acteur `ACT-visitor`, constats `A1` à `A9`. | — |
