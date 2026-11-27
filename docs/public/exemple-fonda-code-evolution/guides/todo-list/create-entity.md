# Créer une entité

## TODOLIST-ENT-01 — Mapping Doctrine par attributs, entités dans `src/Entity`

`config/packages/doctrine.yaml:20-26` déclare un seul mapping : `type: attribute`, dossier `src/Entity`, préfixe `App\Entity`. Une classe mappée ailleurs, ou en XML ou YAML, ne serait pas vue. Une entité nouvelle se génère de préférence par `make:entity` (TODOLIST-GEN-03).

Exemples du projet :
- `src/Entity/Task.php:9` — `#[ORM\Entity(repositoryClass: TaskRepository::class)]`
- `src/Entity/Task.php:12-14` — `#[ORM\Id]`, `#[ORM\GeneratedValue]`, `#[ORM\Column]`
- `src/Entity/Task.php:17`, `:20`, `:23` — une `#[ORM\Column]` par propriété persistée

## TODOLIST-ENT-02 — Propriétés en camelCase, colonnes en snake_case

`config/packages/doctrine.yaml:16` règle la stratégie `underscore_number_aware` : le nom de colonne est déduit de la propriété. La propriété `dueDate` (`src/Entity/Task.php:24`) donne la colonne `due_date` (`migrations/Version20250218203342.php:23`) ; la table prend le nom de la classe (`task`).

## TODOLIST-ENT-03 — Propriétés privées nullables, accesseurs typés, setters fluides

L'état de l'entité n'est accessible que par ses méthodes. Les propriétés valent `null` tant qu'elles ne sont pas renseignées ; le getter le reflète par un type nullable, le setter n'accepte qu'une valeur non nulle et retourne l'entité pour chaîner les appels.

```php
#[ORM\Column(length: 255)]
private ?string $title = null;

public function getTitle(): ?string
{
    return $this->title;
}

public function setTitle(string $title): static
{
    $this->title = $title;

    return $this;
}
```

Exemples du projet : `src/Entity/Task.php:17-18`, `:31-41` (titre), `:43-53` (description), `:55-65` (échéance).

## TODOLIST-ENT-04 — L'entité déclare son repository et ses types par constantes

Le lien `repositoryClass` permet d'injecter `<Entité>Repository` (TODOLIST-REP-01). Quand le type déduit du typage PHP ne convient pas, il s'écrit par une constante de `Doctrine\DBAL\Types\Types`, jamais par une chaîne.

Exemples du projet : `src/Entity/Task.php:9` (repository), `:20` (`Types::TEXT`), `:23` (`Types::DATETIME_MUTABLE`).

## TODOLIST-ENT-05 — Une valeur fermée est une énumération PHP mappée par `enumType`

Doctrine ORM 3 (`composer.json:13`) stocke une `enum` adossée dans une colonne `VARCHAR` et la rend typée à la lecture. L'énumération porte ses cas, leur valeur stockée en majuscules, et ce qui en dépend (le libellé affiché) ; une valeur par défaut se pose sur la propriété.

```php
// src/Enum/TaskPriority.php
namespace App\Enum;

enum TaskPriority: string
{
    case Low = 'LOW';
    case Medium = 'MEDIUM';
    case High = 'HIGH';
}

// src/Entity/Task.php
#[ORM\Column(enumType: TaskPriority::class)]
private TaskPriority $priority = TaskPriority::Medium;
```
