# Architecture

## TODOLIST-ARC-01 — Un dossier par type technique sous `src/`

Le projet suit l'arborescence standard de Symfony : le dossier dit le type technique de la classe. Les entités sont dans `src/Entity`, seul dossier lu par le mapping Doctrine (`config/packages/doctrine.yaml:20-25`). Les templates sont rangés par entité, sous `templates/<entité>/` (TODOLIST-TPL-01).

```
src/
├── Controller/TaskController.php
├── Entity/Task.php
├── Form/TaskType.php
└── Repository/TaskRepository.php
```

Exemples du projet : `src/Controller/TaskController.php:3`, `src/Entity/Task.php:3`, `src/Form/TaskType.php:3`, `src/Repository/TaskRepository.php:3`.

## TODOLIST-ARC-02 — Dépendances injectées par le conteneur, jamais instanciées

`config/services.yaml:10-21` enregistre toute classe de `src/` comme service, avec `autowire` et `autoconfigure`, sauf `src/Entity/` et `src/Kernel.php`. Une classe déclare donc ce dont elle a besoin par son type, et le conteneur le lui fournit ; on n'écrit pas de `new` pour un service, ni de définition dans `services.yaml` tant que l'autowiring suffit.

Exemples du projet :
- `src/Controller/TaskController.php:18` — l'action `index` reçoit `TaskRepository`
- `src/Controller/TaskController.php:26` — l'action `new` reçoit `EntityManagerInterface`
- `src/Repository/TaskRepository.php:14` — le repository reçoit `ManagerRegistry` par son constructeur

Une entité n'est pas un service : elle s'instancie par `new` (`src/Controller/TaskController.php:28`).

## TODOLIST-ARC-03 — Pas de couche de services : le contrôleur orchestre

Les actions lisent par le repository et écrivent par l'`EntityManagerInterface`, directement. Une règle métier propre à une entité (un état calculé, par exemple) va dans l'entité elle-même ; une requête, dans le repository (TODOLIST-REP-02) ; le contrôleur enchaîne les deux.

Exemples du projet :
- `src/Controller/TaskController.php:21` — lecture : `$taskRepository->findAll()`
- `src/Controller/TaskController.php:33-34` — création : `persist` puis `flush`
- `src/Controller/TaskController.php:60` et `:75-76` — modification (`flush`) et suppression (`remove`, `flush`)
