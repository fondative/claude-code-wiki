# Créer un formulaire

## TODOLIST-DTO-01 — `<Entité>Type extends AbstractType`, lié à l'entité par `data_class`

Le formulaire d'une entité sert à la création comme à la modification. Il reste court : un champ ajouté sans type est deviné depuis le mapping Doctrine (texte pour une chaîne, zone de texte pour `TEXT`, `required` et `maxlength` depuis la colonne). Un type ou une option ne s'écrit que lorsque la déduction ne convient pas, comme le widget de la date.

```php
class TaskType extends AbstractType
{
    public function buildForm(FormBuilderInterface $builder, array $options): void
    {
        $builder
            ->add('title')
            ->add('description')
            ->add('dueDate', null, ['widget' => 'single_text']);
    }

    public function configureOptions(OptionsResolver $resolver): void
    {
        $resolver->setDefaults(['data_class' => Task::class]);
    }
}
```

Exemple du projet : `src/Form/TaskType.php:10-28`.

## TODOLIST-DTO-02 — Protection CSRF sans état, automatique

`config/packages/csrf.yaml:3-11` donne aux formulaires le jeton `submit`, déclaré sans état : il est validé par l'en-tête `Origin` ou `Referer` du même site, sans session. Le champ caché est rendu par `form_end` (TODOLIST-TPL-07). Seul un formulaire qui ne modifie rien (filtres, TODOLIST-CTL-08) le désactive. Le jeton de suppression, lui, reste lié à la session (TODOLIST-CTL-07).

Exemples du projet : `config/packages/csrf.yaml:3-5` (jeton des formulaires), `:7-11` (jetons sans état) ; `templates/task/_form.html.twig:1-4` (aucun jeton écrit à la main).

## TODOLIST-DTO-03 — Les règles de saisie sont des contraintes de validation sur l'entité

Le composant Validator est installé (`composer.json:23`), mais la déduction automatique des contraintes est désactivée (`config/packages/validator.yaml:5-6`) : une contrainte n'existe que si elle est écrite. On l'écrit sur la propriété de l'entité, pour qu'elle vaille quel que soit le formulaire, et on aligne les longueurs sur les colonnes. Le message est rédigé dans la langue de l'interface (TODOLIST-TPL-06).

```php
use Symfony\Component\Validator\Constraints as Assert;

#[ORM\Column(length: 255)]
#[Assert\NotBlank(message: 'Le titre est obligatoire.')]
#[Assert\Length(max: 255, maxMessage: 'Le titre ne doit pas dépasser {{ limit }} caractères.')]
private ?string $title = null;
```

`NotBlank` refuse aussi une chaîne faite d'espaces, que le formulaire réduit à vide.

## TODOLIST-DTO-04 — Une valeur fermée se saisit par `EnumType`

Pour une propriété typée par une énumération, `EnumType` propose ses cas et convertit la valeur reçue ; une valeur hors de l'énumération est refusée par le formulaire, avec un message, sans atteindre l'entité.

```php
use Symfony\Component\Form\Extension\Core\Type\EnumType;

->add('priority', EnumType::class, [
    'class' => TaskPriority::class,
    'choice_label' => fn (TaskPriority $p) => $p->label(),
])
```
