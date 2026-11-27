# Standards de Code

## BACK-STD-01 — Conventions de nommage des classes

Utiliser **PascalCase** pour toutes les classes. Toujours appliquer un suffixe explicite indiquant le rôle de la classe : `Controller`, `Service`, `Repository`, `Dto`, `Exception`.

## BACK-STD-02 — Conventions de nommage des méthodes et propriétés

Utiliser **camelCase** pour les méthodes et propriétés. Les méthodes retournant un booléen doivent être préfixées par `is`, `has` ou `can` (ex. `isActive()`, `hasRole()`).

## BACK-STD-03 — Conventions de nommage des constantes

Les constantes s'écrivent en **UPPER_SNAKE_CASE** : `MAX_RETRY_COUNT`, `DEFAULT_TIMEOUT`.

## BACK-STD-04 — Conventions de nommage des fichiers et dossiers

Les fichiers de classes utilisent le **PascalCase**. Les fichiers de documentation utilisent le **kebab-case** (ex. `code-standards.md`).

## BACK-STD-05 — Standards PSR

Les trois standards PSR sont obligatoires : **PSR-1** (conventions de base), **PSR-12** (style étendu), **PSR-4** (autoloading).

## BACK-STD-06 — Indentation et espaces

Indenter avec **4 espaces** (jamais des tabs). Ajouter une ligne vide après les blocs `namespace` et `use`. Aucun espace en fin de ligne.

## BACK-STD-07 — Longueur de ligne

La longueur maximale est de **120 caractères** par ligne. Les signatures de méthodes longues doivent être découpées sur plusieurs lignes.

## BACK-STD-08 — Accolades

Les accolades ouvrantes des classes et méthodes vont **sur la ligne suivante**. Pour les structures de contrôle (`if`, `elseif`, `else`), l'accolade ouvrante reste **sur la même ligne**.

```php
class UserService
{
    public function createUser(): User
    {
        // ...
    }
}

if ($condition) {
    // ...
} elseif ($otherCondition) {
    // ...
}
```

## BACK-STD-09 — Imports et use statements

Les `use` statements doivent être triés alphabétiquement, groupés (PHP natif, vendor, App), un par ligne. Toujours préférer les `use` aux noms de classes entièrement qualifiés.

## BACK-STD-10 — Documentation PHPDoc

PHPDoc obligatoire pour toutes les méthodes publiques, avec types de retour explicites et descriptions claires. Documenter les exceptions levées avec `@throws`.

## BACK-STD-11 — Commentaires

Les commentaires inline sont rédigés **en anglais uniquement**. Ne pas répéter ce que le code exprime déjà ; expliquer le **pourquoi**, pas le quoi.

## BACK-STD-12 — Linting & Formatting avec PHP_CodeSniffer

PHP_CodeSniffer est configuré via `phpcs.xml.dist` avec la règle `PSR12` appliquée aux dossiers `src/` et `tests/`.

## BACK-STD-13 — Convention d'écriture des Entities

Les entités utilisent les attributs `#[ORM\Entity]` et `#[ORM\Column]`. Les propriétés sont privées et nullables, accessibles via des getters explicites.

## BACK-STD-14 — Convention d'écriture des Controllers

Les controllers étendent `AbstractController` et déclarent leurs routes via l'attribut `#[Route]` directement sur chaque méthode d'action.

## BACK-STD-15 — Convention d'écriture des Services

Les services utilisent `readonly class` avec injection des dépendances via le constructeur en propriétés `private`.

## BACK-STD-16 — Convention d'écriture des DTOs

Les propriétés des DTOs sont publiques, avec des contraintes de validation déclarées via les attributs `#[Assert\*]`.

## BACK-STD-17 — Checklist de Code Review

Avant toute fusion, vérifier : conformité PSR-12, PHPDoc complet, tests unitaires présents, absence de duplication, gestion d'erreurs, sécurité (validation/sanitisation) et absence de requêtes N+1.
