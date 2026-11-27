# Créer une entité

## TODOLIST-ENT-01 — Mapping Doctrine par attributs, entités dans `src/Entity`

Une entité se mappe par attributs PHP (`#[ORM\Entity]`, `#[ORM\Column]`…) dans `src/Entity/`, espace de noms `App\Entity` : c'est le seul emplacement et le seul format lus par Doctrine.

## TODOLIST-ENT-02 — Propriétés en camelCase, colonnes en snake_case

Les noms de colonnes ne s'écrivent pas : la stratégie de nommage traduit `dueDate` en `due_date` ; ne déclarer `name:` que pour s'en écarter.

## TODOLIST-ENT-03 — Propriétés privées nullables, accesseurs typés, setters fluides

Chaque propriété est `private ?<type> $x = null`, avec un getter `get<X>(): ?<type>` et un setter `set<X>(<type> $x): static` qui retourne `$this`.

## TODOLIST-ENT-04 — L'entité déclare son repository et ses types par constantes

`#[ORM\Entity(repositoryClass: <Entité>Repository::class)]` ; un type de colonne autre que celui déduit s'écrit par une constante `Types::` (`Types::TEXT`, `Types::DATETIME_MUTABLE`).

## TODOLIST-ENT-05 — Une valeur fermée est une énumération PHP mappée par `enumType`

Un ensemble fixe de valeurs est une `enum` adossée à `string` dans `src/Enum/`, mappée par `#[ORM\Column(enumType: …)]` ; la valeur stockée est celle du cas (`HIGH`), le libellé affiché vient de l'énumération.
