# Standards de code

## TODOLIST-STD-01 — Une classe par fichier, espace de noms `App\` en PSR-4

Toute classe vit sous `src/`, dans l'espace de noms `App\` suivi de son dossier (`App\Controller`, `App\Entity`…), seule dans un fichier qui porte son nom.

## TODOLIST-STD-02 — Le suffixe de la classe dit son rôle

`<Entité>Controller` pour un contrôleur, `<Entité>Type` pour un formulaire, `<Entité>Repository` pour un repository ; l'entité porte le nom du concept, au singulier, sans suffixe (`Task`).

## TODOLIST-STD-03 — Paramètres et retours toujours typés

Chaque méthode déclare le type de ses paramètres et de son retour (`Response`, `void`, `?string`, `static`) ; les propriétés sont typées.

## TODOLIST-STD-04 — Imports un par ligne, triés par ordre alphabétique

Un `use` par classe importée, sans import groupé, dans l'ordre alphabétique de l'espace de noms complet ; l'alias `ORM` pour `Doctrine\ORM\Mapping`.

## TODOLIST-STD-05 — Identifiants du code en anglais

Classes, méthodes, propriétés, routes et colonnes sont nommées en anglais (`Task`, `dueDate`, `app_task_index`) ; seule l'interface affichée suit TODOLIST-TPL-06.
