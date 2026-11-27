# Besoin — Gestion des priorités et des échéances

## Table des matières

- [Input original](#input-original)
- [Contexte et objectif](#contexte-et-objectif)
- [Périmètre fonctionnel](#périmètre-fonctionnel)
- [Modules concernés](#modules-concernés)
- [Approche retenue](#approche-retenue)
- [Contraintes](#contraintes)
- [Features](#features)
- [Cas limites et scénarios d'erreur](#cas-limites-et-scénarios-derreur)
- [Points ouverts](#points-ouverts)

## Input original

Objectif : Ajouter une fonctionnalité de gestion des priorités et des échéances aux tâches existantes.

Fonctionnalités attendues :

Ajouter un champ priority (LOW, MEDIUM, HIGH) à une tâche.

Ajouter un champ dueDate pour définir une date d'échéance.

Permettre de filtrer les tâches par priorité et par statut.

Identifier visuellement les tâches en retard.

Ajouter les validations nécessaires.

Contraintes techniques :

Respecter les bonnes pratiques Symfony et Doctrine.

Appliquer les principes SOLID et Clean Code.

Ajouter des tests unitaires et fonctionnels.

Fournir les migrations nécessaires.

## Contexte et objectif

TODO-List gère une liste de tâches partagée (titre, description, date d'échéance), sans priorité ni statut : rien ne dit quelle tâche traiter en premier, ni lesquelles sont en retard. La date d'échéance existe déjà (`01_tasks`, R4), obligatoire, en date et heure ; aucune notion de statut ni de tâche terminée n'existe.

L'objectif est de donner à chaque tâche une **priorité** et un **statut**, de **filtrer** la liste sur ces deux critères, de rendre **visibles les tâches en retard**, et de faire passer les contrôles de saisie côté serveur, sous la protection de tests automatisés.

Le besoin est atteint quand :

- toute tâche a une priorité et un statut ;
- la liste se filtre par priorité, par statut, ou les deux ;
- une tâche en retard se repère d'un coup d'œil dans la liste et sur sa fiche ;
- aucune saisie ne provoque plus d'erreur serveur 500 : chaque refus est un message sur le champ ;
- le CRUD existant est couvert par des tests fonctionnels, qui passent avant et après le besoin.

## Périmètre fonctionnel

**Inclus**

- **Priorité** : Basse / Moyenne / Haute (valeurs stockées `LOW`, `MEDIUM`, `HIGH`), obligatoire, « Moyenne » présélectionnée à la création.
- **Statut** : À faire / En cours / Terminée (valeurs stockées `TODO`, `IN_PROGRESS`, `DONE`), obligatoire, « À faire » à la création.
- **Échéance facultative** : la date d'échéance existante (date et heure) n'est plus obligatoire ; une tâche sans échéance s'affiche sans date.
- **Filtres** : deux listes déroulantes au-dessus du tableau de la liste, priorité et statut, « Toutes » par défaut, combinables, transmises dans l'URL (`/task?priority=HIGH&status=TODO`) : un filtre se partage par lien et survit au rechargement.
- **Tâches en retard** : une tâche est en retard si son échéance est strictement passée et qu'elle n'est pas « Terminée ». Dans la liste, sa ligne est mise en évidence et porte un badge « En retard » ; sa fiche porte le même badge. Le texte du badge porte l'information, la couleur ne la porte pas seule.
- **Validations serveur** : titre et description obligatoires et non vides, titre de 255 caractères au plus, priorité et statut dans leurs valeurs ; un refus est un message sur le champ, jamais une erreur 500 (corrige `D1` et `D3` de `01_tasks` ; `D2` disparaît avec l'échéance facultative).
- **Migrations** Doctrine du schéma, sans perte de données.
- **Tests** unitaires et fonctionnels du besoin, et tests fonctionnels de non-régression du CRUD existant.
- **Libellés** nouveaux en français (priorité, statut, filtres, badge, messages de validation).

**Exclu**

- Comptes, rôles et droits : l'accès ouvert à tous est voulu (`D6`, confirmé par le PO le 2026-11-25).
- Tri et pagination de la liste (`D5`) : la liste filtrée garde l'ordre actuel.
- Message à l'échec d'une suppression (`D4`).
- Traduction des libellés existants (`D7`).
- Notifications, rappels ou e-mails d'échéance.
- Filtre « seulement les tâches en retard ».

## Modules concernés

- 01_tasks — étend

`01_tasks` est analysé (`artifacts/analyses/01_tasks.md`, révision 1 du 2026-11-25, relue et testée sur l'application) : l'analyse est à jour, le code n'a pas changé depuis. Aucune migration ne porte sur ce module. Le besoin respecte le cadre applicatif de `main.md` : un seul acteur, `ACT-visitor`, sans authentification ; transverses `01_config` (routage, Doctrine, CSRF) et `02_layout` (gabarit, feuille de style) consommés sans changement de rôle.

## Approche retenue

**Énumérations PHP, formulaire de filtre, règle de retard dans l'entité** (approche A, retenue parmi trois).

- `TaskPriority` et `TaskStatus` sont des énumérations adossées à `string`, mappées par Doctrine (`enumType`) et saisies par `EnumType` ; chacune porte le libellé français de ses cas.
- Les filtres passent par un formulaire `TaskFilterType` en `GET`, sans protection CSRF, dont les données sont transmises à une méthode nommée de `TaskRepository`, écrite au QueryBuilder avec paramètres liés.
- La règle « en retard » est une méthode de l'entité, `Task::isOverdue(\DateTimeImmutable $now)` ; l'heure courante vient de `symfony/clock` (`ClockInterface`), injectée par le conteneur, pour que la règle se teste sans dépendre de l'horloge réelle.
- Les validations sont des contraintes `#[Assert\…]` sur l'entité, avec des messages en français.

**Pourquoi** : typage fort et valeurs fermées ; une responsabilité par classe (le formulaire lit les filtres, le repository interroge, l'entité porte sa règle) ; règle de retard testable en isolation ; c'est la pratique standard de Symfony 7 et de Doctrine ORM 3, et celle que fixe le guide de la cible.

**Écartées**

| Approche | Raison de l'écart |
|---|---|
| Tables de référence `priority` et `status` | Permettrait d'ajouter des valeurs sans code, mais les valeurs sont fixes : jointures, données de départ et administration inutiles (YAGNI). |
| Chaînes et constantes, filtres lus à la main, retard calculé dans Twig | Le moins de code, mais validation fragile, logique dispersée entre contrôleur et template, règle de retard non testable : contraire aux principes SOLID et Clean Code demandés. |

## Contraintes

- **Conventions** : guide `TODOLIST` de la cible (`guides/todo-list/`), en particulier :
  - `TODOLIST-ENT-05` — `TaskPriority` et `TaskStatus` en énumérations adossées à `string`, dans `src/Enum/`, mappées par `enumType` ;
  - `TODOLIST-DTO-03`, `TODOLIST-DTO-04` — contraintes `#[Assert\…]` sur l'entité, messages en français ; `EnumType` dans le formulaire ;
  - `TODOLIST-CTL-08`, `TODOLIST-REP-02` — `TaskFilterType` en `GET` sans CSRF ; requête de filtrage dans une méthode nommée du repository, au QueryBuilder ;
  - `TODOLIST-ARC-03` — pas de couche de services : `isOverdue()` dans l'entité, le contrôleur lui fournit l'heure courante ;
  - `TODOLIST-TPL-06` — libellés nouveaux en français ;
  - `TODOLIST-STY-01` — styles du badge et de la ligne en retard dans `public/css/style.css`.
- **Migrations** (`TODOLIST-DB-03`, `TODOLIST-DB-04`) : générées par `make:migration`, compatibles SQLite, sans perte de données — les tâches existantes reçoivent la priorité `MEDIUM` et le statut `TODO`, et gardent leur échéance.
- **Heure courante** : `symfony/clock` (`ClockInterface`), injecté par le conteneur (`TODOLIST-ARC-02`).
- **Tests** : PHPUnit et `symfony/test-pack` à installer ; classes `App\Tests\` sous `tests/` (`TODOLIST-STD-01`).
- **Compatibilité** : URL, noms de routes (`app_task_*`) et comportement actuels inchangés en dehors des ajouts.
- **Stack** : Symfony 7.2, Doctrine ORM 3.3, PHP 8.2 ou plus, SQLite.

## Features

Ordre : le socle de tests d'abord, pour que chaque évolution soit protégée ; puis les trois changements du modèle, une migration chacun ; la validation ensuite, qui porte sur tous les champs ; enfin les filtres et le retard, qui ont besoin du statut et de l'échéance facultative.

### `01_test_foundation` — Socle de tests et non-régression

Installe PHPUnit et le pack de test Symfony, et fige le comportement actuel du CRUD des tâches par des tests fonctionnels avant toute modification.

### `02_task_priority` — Priorité des tâches

Ajoute à chaque tâche une priorité Basse / Moyenne / Haute, Moyenne par défaut, saisie dans le formulaire et affichée dans la liste et la fiche.

Étend : `01_tasks/02_task_create`, `01_tasks/04_task_edit`, `01_tasks/01_task_list`, `01_tasks/03_task_show`

### `03_task_status` — Statut des tâches

Ajoute à chaque tâche un statut À faire / En cours / Terminée, À faire par défaut, saisi dans le formulaire et affiché dans la liste et la fiche.

Étend : `01_tasks/02_task_create`, `01_tasks/04_task_edit`, `01_tasks/01_task_list`, `01_tasks/03_task_show`

### `04_optional_due_date` — Échéance facultative

Rend la date d'échéance facultative, une tâche sans échéance s'affichant sans date dans la liste et la fiche.

Étend : `01_tasks/02_task_create`, `01_tasks/04_task_edit`

### `05_task_validation` — Validations serveur

Refuse par un message sur le champ un titre ou une description vides ou faits d'espaces, un titre de plus de 255 caractères, et une priorité ou un statut hors de leurs valeurs, sans plus aucune erreur serveur.

Étend : `01_tasks/02_task_create`, `01_tasks/04_task_edit`

### `06_task_filters` — Filtres de la liste

Filtre la liste des tâches par priorité et par statut, de façon combinable, les critères étant transmis dans l'URL.

Étend : `01_tasks/01_task_list`

### `07_overdue_tasks` — Tâches en retard

Signale par un badge « En retard » et une ligne mise en évidence toute tâche dont l'échéance est passée et qui n'est pas terminée.

Étend : `01_tasks/01_task_list`, `01_tasks/03_task_show`

## Cas limites et scénarios d'erreur

- **Échéance égale à l'instant présent** : la tâche n'est pas encore en retard ; « passée » veut dire strictement antérieure à l'instant courant.
- **Tâche terminée à l'échéance passée** : jamais en retard.
- **Tâche sans échéance** : jamais en retard.
- **Échéance passée à la création** : acceptée (règle confirmée par le PO le 2026-11-25) ; la tâche apparaît aussitôt en retard si elle n'est pas terminée.
- **Valeur de filtre inconnue dans l'URL** (`?priority=URGENT`) : ignorée — la liste n'est pas filtrée sur ce critère, sans erreur.
- **Filtres sans résultat** : la liste affiche « no records found », les filtres restent sélectionnés.
- **Priorité ou statut hors valeurs envoyés directement** : refusés par un message sur le champ, sans erreur 500, rien n'est enregistré.
- **Titre ou description vides ou faits d'espaces, titre de plus de 255 caractères** : refusés par un message sur le champ, rien n'est enregistré.
- **Migration sur une base remplie** : toutes les tâches existantes reçoivent `MEDIUM` et `TODO` et gardent leur échéance ; aucune ligne n'est perdue.
- **Modification d'une tâche existante** : la priorité et le statut sont préremplis avec leurs valeurs ; une échéance vidée est enregistrée comme absente.

## Points ouverts

- **Guide à activer** : le guide `TODOLIST` est écrit dans `guides/todo-list.relance/` ; il devient le guide déclaré une fois l'ancien dossier remplacé (`mv guides/todo-list guides/todo-list.ancien && mv guides/todo-list.relance guides/todo-list`). Sans ce remplacement, les règles citées en « Contraintes » ne sont pas celles que lira `plan-tasks`.
- **Règles de test du guide** : le sujet « tests » du guide est absent tant que PHPUnit n'est pas installé ; une fois `01_test_foundation` livrée, relancer `/fonda-code:generate-guide` pour y ajouter les règles de test.
- **Ordre de la liste** : sans tri explicite (`D5`, hors périmètre), la liste filtrée garde l'ordre rendu par la base.
- **Défauts restants** de `01_tasks`, hors périmètre : `D4` (suppression silencieuse), `D5` (tri et pagination), `D7` (libellés mêlant français et anglais).
