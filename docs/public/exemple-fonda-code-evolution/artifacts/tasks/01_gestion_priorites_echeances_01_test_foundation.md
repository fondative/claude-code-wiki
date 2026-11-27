# Tasks — Gestion des priorités et des échéances / Socle de tests et non-régression

**Mode :** spec
**Source :** /home/ye/public_html/Fondative-projects/Modernisation/Demos/existant/artifacts/specs/01_gestion_priorites_echeances.md
**Source section hash :** sha256:f4a69122f0a289af34c1895ffea262e19f99aab222f7ba0e50c1b3d81516deb8
**Cibles :** todo_list
**Guide todo_list :** /home/ye/public_html/Fondative-projects/Modernisation/Demos/existant/guides/todo-list — code-standards.short.md (TODOLIST-STD), architecture.short.md (TODOLIST-ARC), database-setup.short.md (TODOLIST-DB), getting-started.short.md (TODOLIST-GEN)

Le guide n'a pas encore de règles de test : le sujet est absent tant que PHPUnit n'est pas installé. Une fois cette feature livrée, relancer `/fonda-code:generate-guide` pour les ajouter, et mettre à jour la section `## Commandes` du guide (`tests : aucun` aujourd'hui).

Contraintes d'environnement relevées à la planification :
- le dépôt ne versionne pas de `.env` (`TODOLIST-DB-01`) et les fichiers `.env*` ne s'écrivent pas depuis les skills : l'environnement de test se déclare dans `phpunit.xml.dist`, et le bootstrap des tests tolère l'absence de `.env` ;
- la base de test est une base SQLite dédiée (`var/test.db`) ; `dbname_suffix` de `config/packages/doctrine.yaml:30-34` n'agit pas sur SQLite ;
- les tests exigent l'extension `pdo_sqlite` : sur un poste qui ne l'a pas, ils se lancent dans un conteneur PHP qui l'a (ex. `php:8.3-cli`).

Ces tests figent un comportement existant : ils sont **verts dès leur écriture**, c'est attendu (tests de caractérisation, pas de cycle rouge).

## Todo_list

### T01 — Installer PHPUnit et figer le comportement de la liste

**Cible :** todo_list
**Type de test :** integration
**Dépend de :** —

**Description :**
Installe l'outillage de tests (PHPUnit, pack de test Symfony), configure un environnement `test` qui tourne sur une base SQLite dédiée remise à vide avant chaque test, et pose la classe de base des tests fonctionnels. La première suite fige le comportement actuel de la liste des tâches. C'est le bout-en-bout minimal du socle : une commande, une base de test, un test qui traverse l'application.

**Fichiers :**
- `composer.json:76-78` — modifié : `symfony/test-pack` ajouté en dépendance de développement
- `phpunit.xml.dist` *(create)* — déclare la suite `tests/`, `APP_ENV=test`, `KERNEL_CLASS=App\Kernel`, un `APP_SECRET` de test et `DATABASE_URL=sqlite:///%kernel.project_dir%/var/test.db` forcés
- `bin/phpunit` *(create)* — lanceur de la suite (recette du pack)
- `tests/bootstrap.php` *(create)* — charge l'autoload, et `.env` seulement s'il existe
- `tests/Functional/TaskWebTestCase.php` *(create)* — classe de base : client HTTP de test, schéma de la base de test recréé avant chaque test, aide pour enregistrer une tâche en base, en-tête `Origin` du site posé sur le client
- `tests/Functional/TaskListTest.php` *(create)* — tests de la liste
- `src/Controller/TaskController.php:17-23` — réutilisé : action de liste testée, non modifiée

**Fixtures :**
- Base de test vide pour l'état « aucune tâche ».
- Deux tâches enregistrées (titres distincts, dont un titre contenant `<b>…</b>`, échéance `2026-12-01 10:30:00`) pour l'état « liste remplie ».

**Acceptance criteria :**
1. `AC-T01-01` — `php bin/phpunit` exécute la suite et rend le code 0 quand tous les tests passent, un code non nul dès qu'un test échoue (src: §01_test_foundation)
2. `AC-T01-02` — les tests n'écrivent que dans `var/test.db` : la base de développement n'est ni créée ni modifiée par la suite (src: §01_test_foundation)
3. `AC-T01-03` — `GET /task` sur une base vide répond 200 et affiche « no records found » (src: RA-01_task_list-02)
4. `AC-T01-04` — `GET /task` avec deux tâches affiche, pour chacune, son identifiant, son titre, sa description et son échéance `2026-12-01 10:30:00` (src: RA-01_task_list-01)
5. `AC-T01-05` — chaque ligne de la liste porte un lien « show » vers `/task/{id}` et un lien « edit » vers `/task/{id}/edit`, et la page ne contient aucun bouton « Delete » (src: RA-01_task_list-03)
6. `AC-T01-06` — un titre `<b>Balise</b>` s'affiche échappé (`&lt;b&gt;Balise&lt;/b&gt;`), jamais interprété (src: RA-01_task_list-05)
7. `AC-T01-07` — un visiteur sans session ni compte obtient `GET /task` en 200, sans redirection (src: main.md — Droits d'accès par module)

**Règles applicables :** `TODOLIST-STD-01`, `TODOLIST-STD-03`, `TODOLIST-STD-04`, `TODOLIST-ARC-02`, `TODOLIST-DB-01`, `TODOLIST-GEN-01`

### T02 — Figer le comportement de la création et de la consultation

**Cible :** todo_list
**Type de test :** integration
**Dépend de :** T01

**Description :**
Fige par des tests fonctionnels ce que la création et la fiche font aujourd'hui et que le besoin ne change pas : redirection après création, retrait des espaces, date passée acceptée, refus d'un envoi d'une autre origine, refus d'une date illisible, contenu de la fiche, 404 sur une tâche inexistante. Les comportements que le besoin change (erreurs 500 sur champ vide, échéance obligatoire) ne sont pas figés ici.

**Fichiers :**
- `tests/Functional/TaskCreateTest.php` *(create)* — tests de `POST /task/new`
- `tests/Functional/TaskShowTest.php` *(create)* — tests de `GET /task/{id}`
- `tests/Functional/TaskWebTestCase.php` — réutilisé : base de test, aide d'enregistrement, en-tête `Origin`
- `src/Controller/TaskController.php:25-51` — réutilisé : actions testées, non modifiées

**Fixtures :**
- Pour la consultation : une tâche enregistrée (titre, description, échéance `2026-12-01 10:30:00`).
- Pour le refus d'origine : un client sans en-tête `Origin` ni `Referer`.

**Acceptance criteria :**
1. `AC-T02-01` — `POST /task/new` avec titre, description, échéance `2026-12-01T10:30` et le jeton `csrf-token` depuis le site répond 303 vers `/task`, et la tâche est en base (src: RA-02_task_create-01)
2. `AC-T02-02` — un titre `"  Titre  "` et une description `"  Desc  "` sont enregistrés `"Titre"` et `"Desc"` (src: RA-02_task_create-04)
3. `AC-T02-03` — une échéance `2000-01-01T00:00` est acceptée : 303 vers `/task`, tâche enregistrée avec `2000-01-01 00:00:00` (src: RA-02_task_create-06)
4. `AC-T02-04` — un `POST /task/new` sans en-tête `Origin` ni `Referer` répond 422, affiche « The CSRF token is invalid. Please try to resubmit the form. » et n'enregistre rien (src: RA-02_task_create-07)
5. `AC-T02-05` — un `POST /task/new` avec l'échéance `pas une date` répond 422, affiche « Please enter a valid date and time. » et n'enregistre rien (src: RA-02_task_create-08)
6. `AC-T02-06` — `GET /task/{id}` d'une tâche existante répond 200 et affiche son identifiant, son titre, sa description et son échéance `2026-12-01 10:30:00` (src: RA-03_task_show-01)
7. `AC-T02-07` — `GET /task/999999` répond 404 (src: R9)

**Règles applicables :** `TODOLIST-STD-01`, `TODOLIST-STD-03`

### T03 — Figer le comportement de la modification et de la suppression

**Cible :** todo_list
**Type de test :** integration
**Dépend de :** T01

**Description :**
Fige par des tests fonctionnels la modification (formulaire prérempli, redirection, refus d'une autre origine, 404) et la suppression (suppression confirmée, jeton invalide sans effet, 404), ainsi que l'accès ouvert à tout visiteur sur toutes les actions. La partie « sans message » de la suppression au jeton invalide (`D4`, hors périmètre) n'est pas figée : seul « rien n'est supprimé » l'est.

**Fichiers :**
- `tests/Functional/TaskEditTest.php` *(create)* — tests de `GET /task/{id}/edit` et `POST /task/{id}/edit`
- `tests/Functional/TaskDeleteTest.php` *(create)* — tests de `POST /task/{id}`
- `tests/Functional/TaskWebTestCase.php` — réutilisé
- `src/Controller/TaskController.php:53-80` — réutilisé : actions testées, non modifiées

**Fixtures :**
- Une tâche enregistrée (titre `Avant`, description, échéance `2026-12-01 10:30:00`).
- Pour la suppression confirmée : la fiche de la tâche ouverte par le client, pour obtenir le jeton de session `delete<id>` du formulaire.

**Acceptance criteria :**
1. `AC-T03-01` — `GET /task/{id}/edit` répond 200, affiche « Edit Task », les champs préremplis avec le titre, la description et l'échéance de la tâche, et le bouton « Update » (src: RA-04_task_edit-01)
2. `AC-T03-02` — `POST /task/{id}/edit` avec un titre `Apres` valide depuis le site répond 303 vers `/task` et le titre en base vaut `Apres` (src: RA-04_task_edit-02)
3. `AC-T03-03` — `POST /task/{id}/edit` sans en-tête `Origin` ni `Referer` répond 422 et la tâche garde le titre `Avant` (src: RA-04_task_edit-03)
4. `AC-T03-04` — `GET /task/999999/edit` et `POST /task/999999` répondent 404 (src: R9)
5. `AC-T03-05` — le formulaire « Delete » de la fiche, soumis avec son jeton, répond 303 vers `/task` et la tâche n'est plus en base (src: RA-05_task_delete-01)
6. `AC-T03-06` — `POST /task/{id}` avec `_token=invalide` répond 303 vers `/task` et la tâche est toujours en base (src: R10)
7. `AC-T03-07` — sans session préalable ni compte, un visiteur crée, consulte, modifie et supprime une tâche, sans redirection vers une connexion (src: main.md — Droits d'accès par module)

**Règles applicables :** `TODOLIST-STD-01`, `TODOLIST-STD-03`
