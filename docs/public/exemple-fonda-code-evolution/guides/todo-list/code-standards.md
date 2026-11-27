# Standards de code

## TODOLIST-STD-01 — Une classe par fichier, espace de noms `App\` en PSR-4

L'autoload de Composer associe `App\` à `src/` (`composer.json:35-39`) : l'espace de noms d'une classe reprend son dossier, et le fichier porte exactement le nom de la classe. Une classe de test suivra `App\Tests\` sous `tests/` (`composer.json:40-44`).

Exemples du projet :
- `src/Controller/TaskController.php:3` — `namespace App\Controller;`, classe `TaskController` (`:15`)
- `src/Entity/Task.php:3` — `namespace App\Entity;`, classe `Task` (`:10`)
- `src/Form/TaskType.php:3` — `namespace App\Form;`, classe `TaskType` (`:10`)

## TODOLIST-STD-02 — Le suffixe de la classe dit son rôle

Le nom suffit à savoir ce que fait une classe et où la chercher. L'entité est le concept métier, au singulier, sans suffixe ; les classes qui la servent reprennent son nom suivi de leur rôle.

| Rôle | Forme | Exemple |
|---|---|---|
| Entité | `<Entité>` | `src/Entity/Task.php:10` |
| Contrôleur | `<Entité>Controller` | `src/Controller/TaskController.php:15` |
| Formulaire | `<Entité>Type` | `src/Form/TaskType.php:10` |
| Repository | `<Entité>Repository` | `src/Repository/TaskRepository.php:12` |

## TODOLIST-STD-03 — Paramètres et retours toujours typés

Toutes les méthodes du projet déclarent leurs types, y compris les accesseurs nullables et les setters fluides. Un constructeur n'a pas de type de retour.

```php
public function edit(Request $request, Task $task, EntityManagerInterface $entityManager): Response
```

Exemples du projet :
- `src/Controller/TaskController.php:18` — `index(TaskRepository $taskRepository): Response`
- `src/Entity/Task.php:31` — `getTitle(): ?string` ; `:36` — `setTitle(string $title): static`
- `src/Form/TaskType.php:12` — `buildForm(FormBuilderInterface $builder, array $options): void`

## TODOLIST-STD-04 — Imports un par ligne, triés par ordre alphabétique

Chaque classe utilisée est importée par son propre `use`, et les imports sont triés sur l'espace de noms complet. Le mapping Doctrine s'importe sous l'alias `ORM` (`use Doctrine\ORM\Mapping as ORM;`).

Exemples du projet :
- `src/Controller/TaskController.php:5-12` — de `App\Entity\Task` à `Symfony\Component\Routing\Attribute\Route`
- `src/Entity/Task.php:5-7` — `App\Repository\TaskRepository`, `Doctrine\DBAL\Types\Types`, `Doctrine\ORM\Mapping as ORM`
- `src/Form/TaskType.php:5-8` ; `src/Repository/TaskRepository.php:5-7`

## TODOLIST-STD-05 — Identifiants du code en anglais

Le code est écrit en anglais : noms de classes, de méthodes, de propriétés, de routes ; les colonnes en découlent (TODOLIST-ENT-02). La langue de ce que voit l'utilisateur est une autre question, réglée par TODOLIST-TPL-06.

Exemples du projet :
- `src/Entity/Task.php:18-24` — `title`, `description`, `dueDate`
- `src/Controller/TaskController.php:17` — route `app_task_index`, méthode `index`
- `src/Form/TaskType.php:15-17` — champs `title`, `description`, `dueDate`
