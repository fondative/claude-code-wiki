# Architecture

## TODOLIST-ARC-01 — Un dossier par type technique sous `src/`

`src/Controller`, `src/Entity`, `src/Form`, `src/Repository` : une classe va dans le dossier de son rôle, pas dans un dossier par fonctionnalité ; les templates dans `templates/<entité>/`.

## TODOLIST-ARC-02 — Dépendances injectées par le conteneur, jamais instanciées

Toute classe de `src/` (hors `Entity/` et `Kernel.php`) est un service autowiré : elle reçoit ses dépendances par son constructeur ou, dans un contrôleur, par les arguments de l'action.

## TODOLIST-ARC-03 — Pas de couche de services : le contrôleur orchestre

Le contrôleur appelle directement le repository pour lire et l'`EntityManagerInterface` pour écrire (`persist`, `flush`, `remove`) ; il n'y a pas de classe de service métier entre les deux.
