# Analyse du module 01_tasks — Tâches

## Table des matières

- [Périmètre et fichiers](#périmètre-et-fichiers)
- [Fonctionnalités](#fonctionnalités)
- [Flux d'exécution interne](#flux-dexécution-interne)
- [Règles du métier](#règles-du-métier)
- [Interfaces exposées](#interfaces-exposées)
- [Scénarios et règles d'acceptation](#scénarios-et-règles-dacceptation)
- [Effets de bord et entrées-sorties](#effets-de-bord-et-entrées-sorties)
- [Historique des révisions](#historique-des-révisions)

## Périmètre et fichiers

| Fichier | Rôle |
|---|---|
| `src/Controller/TaskController.php` | Les cinq actions du module (liste, création, consultation, modification, suppression) sous le préfixe `/task`. |
| `src/Entity/Task.php` | L'entité tâche : identifiant, titre, description, date d'échéance, et ses setters typés non nuls. |
| `src/Form/TaskType.php` | Le formulaire de création et de modification, ses trois champs et leurs types devinés depuis Doctrine. |
| `src/Repository/TaskRepository.php` | Le repository Doctrine de l'entité, sans requête propre (seules les méthodes héritées servent). |
| `migrations/Version20250218203342.php` | La création de la table `task`, ses colonnes et leurs contraintes `NOT NULL`. |
| `templates/task/index.html.twig` | La page de liste : tableau des tâches, liens de consultation et de modification, lien de création. |
| `templates/task/new.html.twig` | La page de création, qui inclut le formulaire. |
| `templates/task/show.html.twig` | La fiche d'une tâche, avec les liens retour et modification et le bouton de suppression. |
| `templates/task/edit.html.twig` | La page de modification, qui inclut le formulaire et le bouton de suppression. |
| `templates/task/_form.html.twig` | Le fragment du formulaire : tous les champs, puis un bouton dont le libellé varie (« Save » ou « Update »). |
| `templates/task/_delete_form.html.twig` | Le fragment de suppression : confirmation du navigateur, jeton CSRF `delete<id>`, bouton « Delete ». |

Consommés sans en faire partie : `config/packages/csrf.yaml` (jeton sans état des formulaires) et `templates/base.html.twig` (gabarit), décrits dans les fiches transverses `01_config` et `02_layout` de `main.md`.

## Fonctionnalités

| ID | Nom | Description |
|---|---|---|
| `01_task_list` | Lister les tâches | Affiche toutes les tâches enregistrées dans un tableau, avec un lien vers la fiche et vers la modification de chacune. |
| `02_task_create` | Créer une tâche | Enregistre une nouvelle tâche à partir d'un titre, d'une description et d'une date d'échéance, puis revient à la liste. |
| `03_task_show` | Consulter une tâche | Affiche la fiche d'une tâche désignée par son identifiant. |
| `04_task_edit` | Modifier une tâche | Modifie le titre, la description ou la date d'échéance d'une tâche existante, puis revient à la liste. |
| `05_task_delete` | Supprimer une tâche | Supprime une tâche après confirmation, depuis sa fiche ou sa page de modification. |

Triées du plus indépendant au plus dépendant : la liste ne dépend de rien (c'est la page où reviennent toutes les autres) ; la consultation, la modification et la suppression supposent une tâche créée.

## Flux d'exécution interne

### Lister les tâches

1. `GET /task` atteint `TaskController::index` (`src/Controller/TaskController.php:17-18`).
2. `TaskRepository::findAll()` charge toutes les lignes de `task`, sans tri explicite ni limite (`src/Controller/TaskController.php:21`).
3. Rendu de `task/index.html.twig` : une ligne par tâche (identifiant, titre, description, date d'échéance au format `Y-m-d H:i:s`, liens « show » et « edit »), ou une ligne unique « no records found » si la liste est vide (`templates/task/index.html.twig:19-34`).
4. Lien « Create new » vers `/task/new` (`templates/task/index.html.twig:38`).

`GET /task/` (barre oblique finale) est redirigé en 301 vers `/task` par le routage du framework (`src/Controller/TaskController.php:14-17`).

### Créer une tâche

1. `GET|POST /task/new` atteint `TaskController::new` ; une `Task` vide est créée et liée au formulaire `TaskType` (`src/Controller/TaskController.php:25-29`).
2. `handleRequest` : en `GET`, le formulaire n'est pas soumis ; en `POST`, les champs `task[title]`, `task[description]`, `task[dueDate]` et `task[_token]` sont lus (`src/Controller/TaskController.php:30`, `src/Form/TaskType.php:14-20`).
3. À la soumission, chaque champ est **réduit de ses espaces de début et de fin** puis écrit dans l'entité par son setter (`setTitle`, `setDescription`, `setDueDate`), **avant** toute validation (`src/Entity/Task.php:36-64`). Un champ texte vide après réduction vaut `null`. Le formulaire n'appelle le setter que si la valeur change : à la création, le titre et la description valent déjà `null`, le setter n'est pas appelé, l'entité part avec `NULL` et c'est la contrainte `NOT NULL` de la base qui fait échouer l'`INSERT` en erreur serveur (`src/Entity/Task.php:18`, `src/Entity/Task.php:21`, `migrations/Version20250218203342.php:23`) ; en modification, la valeur change, le setter typé `string` reçoit `null` et lève une erreur de type. La date, elle, n'est pas liée par référence : son setter est appelé même quand elle vaut `null` comme la valeur actuelle — seule une date identique à l'existante n'est pas réécrite —, d'où l'erreur de type de `setDueDate` dès qu'elle est absente (voir D1, D2).
4. Le jeton CSRF sans état `submit` est contrôlé (en-tête `Origin` ou `Referer` du même site) ; un échec ajoute une erreur globale au formulaire (`config/packages/csrf.yaml:3-11`).
5. Formulaire soumis **et** valide → `persist` puis `flush`, et redirection 303 vers `/task` (`src/Controller/TaskController.php:32-36`).
6. Sinon (affichage initial, ou soumission invalide) → rendu de `task/new.html.twig` avec le formulaire et ses erreurs ; après une soumission invalide, la réponse porte le code 422 (`src/Controller/TaskController.php:39-42`).

#### Appels sortants

Aucun appel vers un autre module ni un service externe : le flux s'arrête à Doctrine (`src/Controller/TaskController.php:33-34`).

### Consulter une tâche

1. `GET /task/{id}` atteint `TaskController::show` ; la tâche est résolue depuis l'identifiant de l'URL par le résolveur d'entité de Doctrine (`src/Controller/TaskController.php:45-46`).
2. Identifiant inconnu ou non numérique → 404, sans passer par l'action.
3. Rendu de `task/show.html.twig` : tableau vertical (Id, Title, Description, DueDate), liens « back to list » et « edit », puis le fragment de suppression (`templates/task/show.html.twig:8-33`). Ce fragment génère un jeton `delete<id>` lié à la session, ce qui démarre la session et pose son cookie (`templates/task/_delete_form.html.twig:2`).

### Modifier une tâche

1. `GET|POST /task/{id}/edit` atteint `TaskController::edit` ; la tâche est résolue par l'identifiant (404 si inconnue) et liée au même `TaskType` (`src/Controller/TaskController.php:53-57`).
2. En `GET`, le formulaire s'affiche prérempli avec les valeurs de la tâche (`templates/task/edit.html.twig:8`).
3. En `POST`, même enchaînement que la création (étapes 3 et 4) : réduction des espaces, écriture dans l'entité, contrôle du jeton.
4. Soumis et valide → `flush` seul (l'entité est déjà gérée), redirection 303 vers la **liste**, pas vers la fiche (`src/Controller/TaskController.php:59-63`).
5. Sinon → rendu de `task/edit.html.twig` avec les erreurs (422 après une soumission invalide), le bouton « Update », le lien « back to list » et le fragment de suppression (`src/Controller/TaskController.php:65-68`, `templates/task/edit.html.twig:6-12`).

### Supprimer une tâche

1. Le bouton « Delete » de la fiche ou de la page de modification ouvre la boîte de confirmation du navigateur « Are you sure you want to delete this item? » ; « Annuler » n'envoie rien (`templates/task/_delete_form.html.twig:1`).
2. `POST /task/{id}` atteint `TaskController::delete` ; la tâche est résolue par l'identifiant (404 si inconnue) (`src/Controller/TaskController.php:71-72`).
3. Le jeton `_token` est comparé au jeton `delete<id>` de la session (`src/Controller/TaskController.php:74`).
4. Jeton valide → `remove` puis `flush` (`src/Controller/TaskController.php:75-76`).
5. Dans tous les cas, jeton valide ou non, redirection 303 vers `/task`, sans message (`src/Controller/TaskController.php:79`).

## Règles du métier

### Règles métier implémentées

| # | Règle | Source |
|---|---|---|
| R1 | La liste montre toutes les tâches enregistrées, sans tri explicite ni pagination ; une liste vide affiche « no records found ». | `src/Controller/TaskController.php:21`, `templates/task/index.html.twig:19-34` |
| R2 | Une tâche a toujours un titre, une description et une date d'échéance : les trois champs sont obligatoires dans le formulaire (attribut `required`) et en base (`NOT NULL`). | `src/Form/TaskType.php:15-19`, `src/Entity/Task.php:17-24`, `migrations/Version20250218203342.php:23` |
| R3 | Le titre est limité à 255 caractères, mais seulement par le navigateur (attribut `maxlength`, deviné de la longueur de colonne) : aucune contrainte serveur ne le contrôle. | `src/Form/TaskType.php:15`, `src/Entity/Task.php:17` |
| R4 | La date d'échéance se saisit en date et heure, à la minute (champ `datetime-local`) ; aucune contrainte ne porte sur sa valeur, une date passée est acceptée. | `src/Form/TaskType.php:17-19`, `src/Entity/Task.php:23-24` |
| R5 | Les espaces en début et en fin de titre et de description sont retirés avant l'enregistrement. | `src/Form/TaskType.php:15-16` |
| R6 | Une création ou une modification réussie revient à la liste (redirection 303), sans message de confirmation. | `src/Controller/TaskController.php:36`, `src/Controller/TaskController.php:62` |
| R7 | Un envoi de formulaire dont l'origine n'est pas le site lui-même (ni `Origin` ni `Referer` du même site) est refusé : rien n'est enregistré et le formulaire réaffiche « The CSRF token is invalid. Please try to resubmit the form. ». | `config/packages/csrf.yaml:3-11`, `src/Controller/TaskController.php:32`, `src/Controller/TaskController.php:59` |
| R8 | Une date d'échéance illisible est refusée avec « Please enter a valid date and time. », et rien n'est enregistré. | `src/Form/TaskType.php:17-19`, `src/Controller/TaskController.php:32` |
| R9 | Consulter, modifier ou supprimer une tâche inexistante répond 404. | `src/Controller/TaskController.php:46`, `src/Controller/TaskController.php:54`, `src/Controller/TaskController.php:72` |
| R10 | La suppression demande une confirmation du navigateur, puis exige le jeton de session `delete<id>` ; sans lui, rien n'est supprimé, et la page revient à la liste dans les deux cas. | `templates/task/_delete_form.html.twig:1-3`, `src/Controller/TaskController.php:74-79` |
| R11 | Une tâche ne se supprime que depuis sa fiche ou sa page de modification ; la liste n'offre que « show » et « edit ». | `templates/task/show.html.twig:33`, `templates/task/edit.html.twig:12`, `templates/task/index.html.twig:26-27` |
| R12 | La modification reprend le formulaire de création, prérempli, avec le bouton « Update » au lieu de « Save ». | `templates/task/edit.html.twig:8`, `templates/task/_form.html.twig:3` |
| R13 | Les textes saisis s'affichent tels quels mais échappés : une balise HTML dans un titre ou une description est montrée comme du texte, jamais interprétée. | `templates/task/index.html.twig:22-23`, `templates/task/show.html.twig:16`, `templates/task/show.html.twig:20` |
| R14 | Les dates s'affichent au format `Y-m-d H:i:s` dans la liste et la fiche. | `templates/task/index.html.twig:24`, `templates/task/show.html.twig:24` |

### Cas limites

- **Titre ou description faits seulement d'espaces** : la réduction des espaces les rend vides et la requête échoue en erreur serveur 500, au lieu d'un message de validation (D1) — à la création, par la contrainte `NOT NULL` de la base, l'`INSERT` partant avec `NULL` (`migrations/Version20250218203342.php:23`) ; en modification, par le typage du setter, qui reçoit `null` (`src/Entity/Task.php:36`, `src/Entity/Task.php:48`) (`src/Form/TaskType.php:15-16`).
- **Champ vide envoyé hors du navigateur** : l'attribut `required` ne protège que le navigateur ; un envoi direct sans date d'échéance échoue de la même façon (D2) (`src/Entity/Task.php:60`).
- **Titre de plus de 255 caractères envoyé directement** : aucun contrôle serveur ; SQLite n'applique pas la longueur `VARCHAR(255)` et enregistre le titre entier (D3) (`migrations/Version20250218203342.php:23`).
- **Barre oblique finale** : `/task/` redirige en 301 vers `/task` (`src/Controller/TaskController.php:14-17`).
- **Identifiant non numérique** : `/task/abc` répond 404, comme un identifiant inconnu (`src/Controller/TaskController.php:45-46`).
- **Jeton sans état sans JavaScript** : le champ caché porte la valeur fixe `csrf-token` et l'attribut `data-controller="csrf-protection"`, mais l'application ne charge aucun JavaScript ; seul le contrôle par `Origin` ou `Referer` fonctionne. Un navigateur qui n'envoie ni l'un ni l'autre voit ses envois refusés (R7) (`config/packages/csrf.yaml:3-11`, `templates/base.html.twig:12-13`).
- **Modification refusée** : après une soumission invalide de la modification, l'entité a déjà reçu les nouvelles valeurs en mémoire, mais rien n'est écrit, faute de `flush` (`src/Controller/TaskController.php:59-60`).

### Règles de validation

| Champ | Contrainte | Message exact | Source |
|---|---|---|---|
| `task[title]` | Obligatoire, côté navigateur seulement (`required`) | Message natif du navigateur, aucun message de l'application | `src/Form/TaskType.php:15` |
| `task[title]` | 255 caractères au plus, côté navigateur seulement (`maxlength="255"`) | Aucun : la saisie est bloquée à 255 caractères | `src/Form/TaskType.php:15`, `src/Entity/Task.php:17` |
| `task[title]` | Non vide côté serveur, sans contrainte de validation : à la création par la colonne `NOT NULL`, en modification par le typage du setter | Aucun message : erreur serveur 500 (D1) | `migrations/Version20250218203342.php:23`, `src/Entity/Task.php:36` |
| `task[description]` | Obligatoire, côté navigateur seulement (`required`) ; non vide côté serveur, à la création par la colonne `NOT NULL`, en modification par le typage du setter | Message natif du navigateur ; côté serveur, erreur 500 (D1) | `src/Form/TaskType.php:16`, `migrations/Version20250218203342.php:23`, `src/Entity/Task.php:48` |
| `task[dueDate]` | Obligatoire (`required`), date et heure au format `datetime-local` | Message natif du navigateur ; date illisible : « Please enter a valid date and time. » ; absente côté serveur : erreur 500 (D2) | `src/Form/TaskType.php:17-19`, `src/Entity/Task.php:60` |
| `task[_token]` | Envoi depuis le site (`Origin` ou `Referer`) | « The CSRF token is invalid. Please try to resubmit the form. » | `config/packages/csrf.yaml:3-5` |
| `_token` (suppression) | Jeton de session `delete<id>` | Aucun message : retour silencieux à la liste (D4) | `src/Controller/TaskController.php:74`, `templates/task/_delete_form.html.twig:2` |

#### Défauts constatés

| # | Défaut | Criticité | Catégorie | Impact | Source |
|---|---|---|---|---|---|
| D1 | Un titre ou une description faits seulement d'espaces (ou vides, envoyés hors navigateur) provoquent une erreur serveur 500 au lieu d'un message de validation, car aucune contrainte ne les contrôle : à la création, l'`INSERT` part avec `NULL` et la base le refuse (`NOT NULL`) ; en modification, le setter typé `string` reçoit `null`. Retenu en Moyenne : validation incomplète, rien n'est enregistré. | Moyenne | Qualité | Limité | `src/Form/TaskType.php:15-16`, `migrations/Version20250218203342.php:23`, `src/Entity/Task.php:36`, `src/Entity/Task.php:48`, `config/packages/validator.yaml:5-6` |
| D2 | Une date d'échéance absente, envoyée hors du navigateur, provoque une erreur serveur 500 au lieu d'un message de validation. | Basse | Qualité | Limité | `src/Form/TaskType.php:17-19`, `src/Entity/Task.php:60` |
| D3 | La longueur du titre n'est contrôlée que par le navigateur : un envoi direct enregistre un titre de plus de 255 caractères, que SQLite ne tronque pas et qu'une autre base refuserait. | Moyenne | Intégrité des données | Limité | `src/Form/TaskType.php:15`, `src/Entity/Task.php:17`, `migrations/Version20250218203342.php:23` |
| D4 | Une suppression au jeton invalide revient à la liste sans rien supprimer ni prévenir (constat `A5` de `main.md`). | Basse | Qualité | Limité | `src/Controller/TaskController.php:74-79` |
| D5 | La liste charge toutes les tâches, sans tri explicite ni pagination : l'ordre affiché est celui que rend la base (constat `A6`). | Basse | Performance | Limité | `src/Controller/TaskController.php:21` |
| D6 | Aucun contrôle d'accès : tout visiteur crée, modifie et supprime n'importe quelle tâche (constat `A1`). Accès ouvert confirmé voulu par le PO le 2026-11-25 : liste partagée, sans comptes. | Élevée | Sécurité | Modéré | `src/Controller/TaskController.php:14-80` |
| D7 | Les libellés mêlent français et anglais : titre « Gestion des tâches », tout le reste en anglais (« Create new », « show », « edit », « Delete », « Save »…) (constat `A8`). | Basse | Qualité | Modéré | `templates/task/index.html.twig:6`, `templates/task/index.html.twig:11-38`, `templates/task/new.html.twig:6`, `templates/task/_delete_form.html.twig:1-3` |

## Interfaces exposées

### Endpoints HTTP

| Méthode & chemin | Paramètres attendus | Réponse | Erreurs | Middlewares traversés |
|---|---|---|---|---|
| `GET /task` | aucun | 200, page HTML de la liste | aucune | aucun |
| `GET /task/new` | aucun | 200, page HTML du formulaire vide | aucune | aucun |
| `POST /task/new` | corps `application/x-www-form-urlencoded` : `task[title]` (texte), `task[description]` (texte), `task[dueDate]` (`AAAA-MM-JJTHH:MM`), `task[_token]` (valeur `csrf-token`) ; en-tête `Origin` ou `Referer` du site | 303 vers `/task` | 422 et formulaire réaffiché (jeton refusé, date illisible) ; 500 (champ texte vide ou fait d'espaces, date absente) | contrôle CSRF sans état du formulaire |
| `GET /task/{id}` | `id` dans le chemin | 200, fiche HTML | 404 si la tâche n'existe pas | résolution de l'entité par l'identifiant |
| `GET /task/{id}/edit` | `id` dans le chemin | 200, formulaire prérempli | 404 si la tâche n'existe pas | résolution de l'entité par l'identifiant |
| `POST /task/{id}/edit` | `id` dans le chemin ; même corps et mêmes en-têtes que `POST /task/new` | 303 vers `/task` | 404 si la tâche n'existe pas ; 422 et formulaire réaffiché ; 500 (comme la création) | résolution de l'entité ; contrôle CSRF sans état |
| `POST /task/{id}` | `id` dans le chemin ; corps : `_token` (jeton de session `delete<id>`) | 303 vers `/task`, que la suppression ait eu lieu ou non | 404 si la tâche n'existe pas ; jeton invalide : aucune erreur (D4) | résolution de l'entité ; jeton CSRF lié à la session, contrôlé dans l'action |

### Contrôle d'accès

| Action ou route | `ACT-visitor` | Contrôle |
|---|---|---|
| Lister (`GET /task`) | autorisé | aucun contrôle — `src/Controller/TaskController.php:17` |
| Afficher le formulaire de création (`GET /task/new`) | autorisé | aucun contrôle — `src/Controller/TaskController.php:25` |
| Créer (`POST /task/new`) | autorisé | aucun contrôle d'identité ; seulement l'origine de l'envoi (CSRF sans état) — `config/packages/csrf.yaml:3-5` |
| Consulter (`GET /task/{id}`) | autorisé, toute tâche | aucun contrôle — `src/Controller/TaskController.php:45` |
| Afficher la modification (`GET /task/{id}/edit`) | autorisé, toute tâche | aucun contrôle — `src/Controller/TaskController.php:53` |
| Modifier (`POST /task/{id}/edit`) | autorisé, toute tâche | aucun contrôle d'identité ; seulement l'origine de l'envoi — `config/packages/csrf.yaml:3-5` |
| Supprimer (`POST /task/{id}`) | autorisé, toute tâche | aucun contrôle d'identité ; seulement le jeton de session `delete<id>` — `src/Controller/TaskController.php:74` |

Toutes les actions sont ouvertes au seul acteur, `ACT-visitor`, sans restriction de périmètre : une tâche n'a pas de propriétaire (`src/Entity/Task.php:10-24`). Aucune action n'a de contrôle d'accès ; les jetons CSRF vérifient d'où vient la requête, pas qui la fait (D6).

### Pages & routes frontend

| Route | Composant racine | Composants enfants | Gardes | États visuels | Source |
|---|---|---|---|---|---|
| `/task` | `task/index.html.twig` | `base.html.twig` | aucune | liste remplie ; vide (« no records found ») ; pas d'état de chargement ni d'erreur | `templates/task/index.html.twig:1-39` |
| `/task/new` | `task/new.html.twig` | `task/_form.html.twig`, `base.html.twig` | aucune | formulaire vide ; erreurs de jeton ou de date (après envoi direct) ; pas d'état de succès (redirection vers la liste) | `templates/task/new.html.twig:1-11` |
| `/task/{id}` | `task/show.html.twig` | `task/_delete_form.html.twig`, `base.html.twig` | aucune (404 si la tâche n'existe pas) | fiche ; pas d'état vide ni d'erreur propre | `templates/task/show.html.twig:1-34` |
| `/task/{id}/edit` | `task/edit.html.twig` | `task/_form.html.twig`, `task/_delete_form.html.twig`, `base.html.twig` | aucune (404 si la tâche n'existe pas) | formulaire prérempli ; erreurs de jeton ou de date ; pas d'état de succès (redirection vers la liste) | `templates/task/edit.html.twig:1-13` |

### Écrans et états

| Écran | État | Feature | Comment l'atteindre | Ce qui l'atteste | Règle | Source |
|---|---|---|---|---|---|---|
| `liste` | `vide` | `01_task_list` | ouvrir la liste quand aucune tâche n'existe | « no records found » | R1 | `templates/task/index.html.twig:30-33` |
| `liste` | `avec-taches` | `01_task_list` | créer une tâche, puis ouvrir la liste | le titre de la tâche dans une ligne, suivi des liens « show » et « edit » | R1 | `templates/task/index.html.twig:19-29` |
| `creation` | `defaut` | `02_task_create` | cliquer « Create new » depuis la liste | titre « Create new Task », champs « Title », « Description », « Due date », bouton « Save » | R2 | `templates/task/new.html.twig:6-8` |
| `creation` | `succes` | `02_task_create` | remplir les trois champs et cliquer « Save » | retour sur « Gestion des tâches », la nouvelle tâche figure dans la liste | R6 | `src/Controller/TaskController.php:32-36` |
| `creation` | `titre-blanc` | `02_task_create` | saisir seulement des espaces dans le titre, remplir le reste, cliquer « Save » | page d'erreur serveur (HTTP 500) à la place du formulaire | D1 | `migrations/Version20250218203342.php:23` |
| `creation` | `jeton-refuse` | `02_task_create` | à fournir : envoi sans en-tête d'origine, qu'un navigateur ordinaire ne provoque pas | « The CSRF token is invalid. Please try to resubmit the form. » | R7 | `config/packages/csrf.yaml:3-5` |
| `creation` | `date-invalide` | `02_task_create` | à fournir : date illisible, que le champ date du navigateur empêche de saisir | « Please enter a valid date and time. » | R8 | `src/Form/TaskType.php:17-19` |
| `consultation` | `defaut` | `03_task_show` | cliquer « show » sur une tâche de la liste | titre « Task », tableau Id / Title / Description / DueDate, bouton « Delete » | R14 | `templates/task/show.html.twig:6-33` |
| `modification` | `defaut` | `04_task_edit` | cliquer « edit » sur une tâche de la liste | titre « Edit Task », champs préremplis, bouton « Update » | R12 | `templates/task/edit.html.twig:6-12` |
| `modification` | `succes` | `04_task_edit` | changer le titre et cliquer « Update » | retour sur « Gestion des tâches », le nouveau titre figure dans la liste | R6 | `src/Controller/TaskController.php:59-62` |
| `suppression` | `confirmee` | `05_task_delete` | sur la fiche, cliquer « Delete » puis accepter la confirmation | retour sur « Gestion des tâches », la tâche n'y figure plus | R10 | `src/Controller/TaskController.php:74-79` |
| `suppression` | `annulee` | `05_task_delete` | sur la fiche, cliquer « Delete » puis annuler la confirmation | la fiche reste affichée, titre « Task » et la tâche inchangée | R10 | `templates/task/_delete_form.html.twig:1` |

## Scénarios et règles d'acceptation

### `01_task_list` — Lister les tâches

**SC-01_task_list-01 — Consulter la liste des tâches**
- **Acteur** : `ACT-visitor`
- **Déclencheur** : ouverture de `/task`
- **Préconditions** : aucune
- **Étapes** : le visiteur ouvre la liste.
- **Résultat attendu** : un tableau « Id, Title, Description, DueDate, actions » montre toutes les tâches, chacune avec ses liens « show » et « edit » ; un lien « Create new » suit le tableau.
- **Postconditions** : aucune modification.
- **Variantes et erreurs** : sans tâche, une seule ligne « no records found ».
- **Source** : `src/Controller/TaskController.php:17-23`, `templates/task/index.html.twig:8-38`

- `RA-01_task_list-01` — Étant donné des tâches enregistrées, quand le visiteur ouvre la liste, alors chaque tâche y figure avec son identifiant, son titre, sa description et sa date d'échéance au format `AAAA-MM-JJ HH:MM:SS` — *observé*
- `RA-01_task_list-02` — Étant donné aucune tâche enregistrée, quand le visiteur ouvre la liste, alors la liste affiche « no records found » — *observé*
- `RA-01_task_list-03` — Étant donné une tâche dans la liste, quand le visiteur regarde sa ligne, alors il y trouve les liens « show » et « edit », mais aucun bouton de suppression — *observé*
- `RA-01_task_list-04` — Étant donné plusieurs tâches, quand le visiteur ouvre la liste, alors elles apparaissent dans l'ordre rendu par la base, sans tri choisi ni pagination (D5) — *non voulue — à corriger : trier la liste et la paginer (D5) — décidé par PO, 2026-11-25, relecture métier*
- `RA-01_task_list-05` — Étant donné une tâche dont le titre contient une balise HTML, quand le visiteur ouvre la liste, alors la balise s'affiche en texte, sans être interprétée — *observé*

### `02_task_create` — Créer une tâche

**SC-02_task_create-01 — Créer une tâche**
- **Acteur** : `ACT-visitor`
- **Déclencheur** : clic sur « Create new », puis « Save »
- **Préconditions** : aucune
- **Étapes** : le visiteur ouvre « Create new Task », saisit un titre, une description et une date d'échéance, puis clique « Save ».
- **Résultat attendu** : la page revient à la liste, où la nouvelle tâche figure.
- **Postconditions** : une ligne de plus dans `task`, titre et description sans leurs espaces de début et de fin.
- **Variantes et erreurs** : champ vide → le navigateur bloque l'envoi ; titre ou description faits d'espaces → erreur serveur 500 ; envoi d'une autre origine → « The CSRF token is invalid. Please try to resubmit the form. » ; date illisible → « Please enter a valid date and time. ».
- **Source** : `src/Controller/TaskController.php:25-43`, `src/Form/TaskType.php:14-20`

- `RA-02_task_create-01` — Étant donné un titre, une description et une date d'échéance remplis, quand le visiteur clique « Save », alors la tâche est enregistrée et la page revient à la liste, sans message de confirmation — *observé*
- `RA-02_task_create-02` — Étant donné un des trois champs laissé vide, quand le visiteur clique « Save », alors le navigateur bloque l'envoi et signale le champ — *observé*
- `RA-02_task_create-03` — Étant donné un titre de plus de 255 caractères, quand le visiteur le saisit dans le navigateur, alors la saisie s'arrête à 255 caractères ; envoyé directement, le titre entier est enregistré (D3) — *non voulue — à corriger : refuser côté serveur un titre de plus de 255 caractères, avec un message (D3) — décidé par PO, 2026-11-25, relecture métier*
- `RA-02_task_create-04` — Étant donné un titre entouré d'espaces, quand la tâche est enregistrée, alors le titre est enregistré sans ces espaces — *observé*
- `RA-02_task_create-05` — Étant donné un titre ou une description faits seulement d'espaces, quand le visiteur clique « Save », alors la page affiche une erreur serveur au lieu d'un message (D1) — *non voulue — à corriger : refuser l'envoi avec un message de validation sur le champ, sans erreur serveur (D1) — décidé par PO, 2026-11-25, relecture métier*
- `RA-02_task_create-06` — Étant donné une date d'échéance passée, quand le visiteur enregistre la tâche, alors elle est acceptée — *observé — confirmé par PO, 2026-11-25*
- `RA-02_task_create-07` — Étant donné un envoi venu d'une autre origine que le site, quand il arrive, alors rien n'est enregistré et le formulaire affiche « The CSRF token is invalid. Please try to resubmit the form. » — *observé*
- `RA-02_task_create-08` — Étant donné une date d'échéance illisible envoyée directement, quand elle arrive, alors rien n'est enregistré et le formulaire affiche « Please enter a valid date and time. » — *observé*
- `RA-02_task_create-09` — Étant donné une date d'échéance absente envoyée directement, quand elle arrive, alors la page répond par une erreur serveur (D2) — *non voulue — à corriger : refuser l'envoi avec un message de validation sur la date, sans erreur serveur (D2) — décidé par PO, 2026-11-25, relecture métier*
- `RA-02_task_create-10` — Étant donné n'importe quel visiteur, sans compte, quand il crée une tâche, alors la création est acceptée : aucune identification n'est demandée (D6) — *observé — confirmé par PO, 2026-11-25*

### `03_task_show` — Consulter une tâche

**SC-03_task_show-01 — Ouvrir la fiche d'une tâche**
- **Acteur** : `ACT-visitor`
- **Déclencheur** : clic sur « show » dans la liste, ou ouverture de `/task/{id}`
- **Préconditions** : la tâche existe
- **Étapes** : le visiteur clique « show » sur une ligne de la liste.
- **Résultat attendu** : la fiche « Task » montre Id, Title, Description et DueDate, puis les liens « back to list » et « edit » et le bouton « Delete ».
- **Postconditions** : aucune modification ; une session est ouverte pour porter le jeton de suppression.
- **Variantes et erreurs** : identifiant inconnu ou non numérique → 404.
- **Source** : `src/Controller/TaskController.php:45-51`, `templates/task/show.html.twig:6-33`

- `RA-03_task_show-01` — Étant donné une tâche existante, quand le visiteur ouvre sa fiche, alors il voit son identifiant, son titre, sa description et sa date d'échéance au format `AAAA-MM-JJ HH:MM:SS` — *observé*
- `RA-03_task_show-02` — Étant donné un identifiant qui ne correspond à aucune tâche, quand le visiteur ouvre `/task/<id>`, alors la réponse est 404 — *observé*
- `RA-03_task_show-03` — Étant donné n'importe quel visiteur, quand il ouvre la fiche de n'importe quelle tâche, alors elle s'affiche : aucune tâche n'est réservée (D6) — *observé — confirmé par PO, 2026-11-25*

### `04_task_edit` — Modifier une tâche

**SC-04_task_edit-01 — Modifier une tâche**
- **Acteur** : `ACT-visitor`
- **Déclencheur** : clic sur « edit », puis « Update »
- **Préconditions** : la tâche existe
- **Étapes** : le visiteur ouvre « Edit Task », change un ou plusieurs champs préremplis, puis clique « Update ».
- **Résultat attendu** : la page revient à la liste, où la tâche porte ses nouvelles valeurs.
- **Postconditions** : la ligne de `task` est mise à jour.
- **Variantes et erreurs** : mêmes refus que la création (navigateur, espaces seuls, origine, date illisible) ; identifiant inconnu → 404.
- **Source** : `src/Controller/TaskController.php:53-69`, `templates/task/edit.html.twig:6-12`

- `RA-04_task_edit-01` — Étant donné une tâche existante, quand le visiteur ouvre sa modification, alors le formulaire est prérempli avec ses valeurs et le bouton s'intitule « Update » — *observé*
- `RA-04_task_edit-02` — Étant donné des valeurs modifiées et valides, quand le visiteur clique « Update », alors la tâche est mise à jour et la page revient à la liste, pas à la fiche, sans message — *observé*
- `RA-04_task_edit-03` — Étant donné un envoi venu d'une autre origine que le site, quand il arrive, alors la tâche n'est pas modifiée et le formulaire affiche « The CSRF token is invalid. Please try to resubmit the form. » — *observé*
- `RA-04_task_edit-04` — Étant donné un identifiant qui ne correspond à aucune tâche, quand le visiteur ouvre `/task/<id>/edit`, alors la réponse est 404 — *observé*
- `RA-04_task_edit-05` — Étant donné un titre remplacé par des espaces, quand le visiteur clique « Update », alors la page affiche une erreur serveur et la tâche garde son ancien titre (D1) — *non voulue — à corriger : refuser l'envoi avec un message de validation sur le champ, sans erreur serveur (D1) — décidé par PO, 2026-11-25, relecture métier*
- `RA-04_task_edit-06` — Étant donné n'importe quel visiteur, quand il modifie n'importe quelle tâche, alors la modification est acceptée (D6) — *observé — confirmé par PO, 2026-11-25*

### `05_task_delete` — Supprimer une tâche

**SC-05_task_delete-01 — Supprimer une tâche**
- **Acteur** : `ACT-visitor`
- **Déclencheur** : clic sur « Delete » dans la fiche ou la page de modification
- **Préconditions** : la tâche existe ; la fiche ou la page de modification a été ouverte dans la même session
- **Étapes** : le visiteur clique « Delete », le navigateur demande « Are you sure you want to delete this item? », le visiteur accepte.
- **Résultat attendu** : la page revient à la liste, d'où la tâche a disparu.
- **Postconditions** : la ligne est supprimée de `task`.
- **Variantes et erreurs** : confirmation annulée → rien n'est envoyé, la page ne change pas ; jeton invalide → retour à la liste sans suppression ni message ; identifiant inconnu → 404.
- **Source** : `src/Controller/TaskController.php:71-80`, `templates/task/_delete_form.html.twig:1-4`

- `RA-05_task_delete-01` — Étant donné la fiche d'une tâche, quand le visiteur clique « Delete » et accepte la confirmation, alors la tâche est supprimée et la page revient à la liste, sans message — *observé*
- `RA-05_task_delete-02` — Étant donné la fiche d'une tâche, quand le visiteur clique « Delete » puis annule la confirmation, alors rien n'est supprimé et la fiche reste affichée — *observé*
- `RA-05_task_delete-03` — Étant donné un jeton de suppression invalide ou absent, quand la demande arrive, alors rien n'est supprimé et la page revient à la liste sans prévenir (D4) — *non voulue — à corriger : signaler à l'utilisateur que la suppression a échoué (D4) — décidé par PO, 2026-11-25, relecture métier*
- `RA-05_task_delete-04` — Étant donné un identifiant qui ne correspond à aucune tâche, quand une suppression le vise, alors la réponse est 404 — *observé*
- `RA-05_task_delete-05` — Étant donné n'importe quel visiteur, quand il supprime n'importe quelle tâche depuis sa fiche, alors la suppression est acceptée (D6) — *observé — confirmé par PO, 2026-11-25*

### Synthèse

| Feature | Scénarios | Règles | Dont à confirmer |
|---|---|---|---|
| `01_task_list` | 1 | 5 | 0 |
| `02_task_create` | 1 | 10 | 0 |
| `03_task_show` | 1 | 3 | 0 |
| `04_task_edit` | 1 | 6 | 0 |
| `05_task_delete` | 1 | 5 | 0 |

## Effets de bord et entrées-sorties

### Lectures en base

| Table | Opération | Déclencheur | Source |
|---|---|---|---|
| `task` | `SELECT` de toutes les lignes, sans `ORDER BY` ni `LIMIT` (`findAll`) | `GET /task` | `src/Controller/TaskController.php:21` |
| `task` | `SELECT … WHERE id = :id` (résolution de l'entité depuis l'URL) | `GET /task/{id}`, `GET\|POST /task/{id}/edit`, `POST /task/{id}` | `src/Controller/TaskController.php:46`, `src/Controller/TaskController.php:54`, `src/Controller/TaskController.php:72` |

### Écritures en base

| Table | Opération | Conditions | Source |
|---|---|---|---|
| `task` | `INSERT` (`title`, `description`, `due_date`) | `POST /task/new` soumis et valide | `src/Controller/TaskController.php:32-34` |
| `task` | `UPDATE … WHERE id = :id`, sur les seules colonnes changées | `POST /task/{id}/edit` soumis et valide | `src/Controller/TaskController.php:59-60` |
| `task` | `DELETE … WHERE id = :id` | `POST /task/{id}` avec un jeton `delete<id>` valide | `src/Controller/TaskController.php:74-76` |

- Hors base, l'affichage de la fiche et de la modification écrit le jeton `delete<id>` dans la session, ce qui démarre la session et pose son cookie (`templates/task/_delete_form.html.twig:2`).

### Événements émis

Aucun : le module n'émet ni événement applicatif ni message (`src/Controller/TaskController.php:14-80`).

### Appels externes

Aucun : ni API tierce, ni envoi d'e-mail, ni file de messages (`src/Controller/TaskController.php:14-80`).

### Effets induits sur d'autres modules

Aucun : `01_tasks` est le seul module fonctionnel ; il ne consomme que les modules transverses `01_config` et `02_layout`, sans effet sur eux.

## Historique des révisions

| Révision | Date | Ajouts | Corrections |
|---|---|---|---|
| 1 | 2026-11-25 | Première analyse : features `01_task_list` à `05_task_delete`, règles `R1` à `R14`, défauts `D1` à `D7`, 7 endpoints, 12 états d'écran. | Cause du 500 à la création corrigée (contrainte `NOT NULL` de la base, et non le typage du setter) : flux « Créer une tâche » étape 3, cas limite « espaces », validation `task[title]` et `task[description]`, D1, source de `creation` / `titre-blanc`. Relecture indépendante : 101 relus, 6 corrigés, 0 à confirmer ; tests : 50 prouvés, 0 contredits, 4 non testés ; inventaire : 0 oublis ajoutés, 0 écartés. Relecture métier (PO, 2026-11-25) : RA-02_task_create-06, RA-02_task_create-10, RA-03_task_show-03, RA-04_task_edit-06, RA-05_task_delete-05 confirmées ; RA-01_task_list-04 (D5), RA-02_task_create-03 (D3), RA-02_task_create-05 (D1), RA-02_task_create-09 (D2), RA-04_task_edit-05 (D1), RA-05_task_delete-03 (D4) non voulues, à corriger ; aucune reportée |
