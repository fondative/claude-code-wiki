# Créer un formulaire

## TODOLIST-DTO-01 — `<Entité>Type extends AbstractType`, lié à l'entité par `data_class`

Un formulaire d'édition est une classe `src/Form/<Entité>Type.php` qui étend `AbstractType` et déclare `data_class` ; ses champs ne précisent un type ou une option que si la déduction depuis Doctrine ne suffit pas.

## TODOLIST-DTO-02 — Protection CSRF sans état, automatique

Les formulaires Symfony portent le jeton sans état `submit` (`config/packages/csrf.yaml`) : rien à ajouter dans la classe ni dans le template ; ne pas le désactiver sur un formulaire qui écrit.

## TODOLIST-DTO-03 — Les règles de saisie sont des contraintes de validation sur l'entité

Toute règle de saisie se déclare par un attribut `#[Assert\…]` sur la propriété de l'entité (`NotBlank`, `Length(max: …)` aligné sur la colonne…), avec son message ; jamais par le seul `required` du navigateur ni par une exception de setter.

## TODOLIST-DTO-04 — Une valeur fermée se saisit par `EnumType`

Un champ dont les valeurs sont celles d'une énumération (TODOLIST-ENT-05) se déclare `EnumType` avec `class` et `choice_label` ; le formulaire refuse toute autre valeur.
