# Tests

## TODOLIST-TST-01 — Un dossier par nature de test, une classe `final` par fichier `*Test.php`

`phpunit.dist.xml:26` collecte `tests/`, et l'autoload de développement associe `App\Tests\` à ce dossier (`composer.json:40-44`). Le sous-dossier dit la nature du test : `Functional` (requêtes HTTP sur l'application), `Unit` (une classe seule, TODOLIST-TST-05), `Tooling` (l'outillage de tests lui-même). PHPUnit ne ramasse que les fichiers qui finissent par `Test.php`. La classe est `final` et son docblock dit, en une phrase, ce qu'elle couvre.

```php
namespace App\Tests\Functional;

/**
 * Characterisation of the current task creation (POST /task/new).
 */
final class TaskCreateTest extends TaskWebTestCase
```

Exemples du projet : `tests/Functional/TaskCreateTest.php:7-10`, `tests/Functional/TaskListTest.php:7-10`, `tests/Tooling/TestEnvironmentTest.php:3-12`.

## TODOLIST-TST-02 — L'environnement de test est déclaré dans `phpunit.dist.xml`

Le dépôt ne versionne pas de `.env` (TODOLIST-DB-01) : l'environnement de test est entièrement forcé par `phpunit.dist.xml`, et `tests/bootstrap.php` ne lit un `.env` que s'il existe. La base de test est un fichier SQLite à part, jamais la base de développement. `failOnDeprecation`, `failOnNotice` et `failOnWarning` font d'une dépréciation un échec : un code neuf n'en émet pas.

```xml
<server name="APP_ENV" value="test" force="true" />
<server name="KERNEL_CLASS" value="App\Kernel" force="true" />
<server name="DATABASE_URL" value="sqlite:///%kernel.project_dir%/var/test.db" force="true" />
```

Exemples du projet : `phpunit.dist.xml:7-9`, `phpunit.dist.xml:16-21`, `tests/bootstrap.php:9-11`. La suite exige l'extension `pdo_sqlite` ; un poste qui ne l'a pas la lance dans un conteneur PHP qui l'a (commande de l'index).

## TODOLIST-TST-03 — Une méthode `test<Comportement>` par comportement, en anglais

Le nom de la méthode se lit comme le comportement attendu, et c'est lui qu'affiche un échec. Une méthode vérifie un comportement (un critère d'acceptation) ; plusieurs assertions sont admises quand elles décrivent ce même comportement.

Exemples du projet : `tests/Functional/TaskCreateTest.php:12` (`testValidCreationRedirectsToTheListAndStoresTheTask`), `tests/Functional/TaskListTest.php:12` (`testEmptyListShowsNoRecordsFound`), `tests/Functional/TaskShowTest.php:30` (`testUnknownTaskIsNotFound`).

## TODOLIST-TST-04 — Un test fonctionnel étend `TaskWebTestCase`

`TaskWebTestCase` est le point de départ de tout test fonctionnel : elle crée le client avec l'en-tête `Origin` du site (sans lequel le jeton CSRF sans état des formulaires est refusé, TODOLIST-DTO-02), supprime puis recrée le schéma de la base de test avant chaque test, et fournit `createTask()` pour poser une tâche directement en base. Un besoin commun à plusieurs tests fonctionnels s'y ajoute, plutôt que d'être recopié.

```php
final class TaskShowTest extends TaskWebTestCase
{
    public function testExistingTaskShowsItsFields(): void
    {
        $task = $this->createTask('Shown task', 'Shown description');
        $crawler = $this->client->request('GET', sprintf('/task/%d', $task->getId()));
```

Exemples du projet : `tests/Functional/TaskWebTestCase.php:15`, `:24-34` (client et schéma), `:36` (`createTask()`) ; ses cinq sous-classes, dont `tests/Functional/TaskListTest.php:10` et `tests/Functional/TaskDeleteTest.php:11`.

## TODOLIST-TST-05 — Un test unitaire vit sous `tests/Unit/`, au chemin de la classe testée, sans noyau

Un test unitaire vérifie une classe seule — une énumération, une règle portée par une entité — sans requête HTTP ni base. Il reprend sous `tests/Unit/` le dossier de la classe dans `src/`, étend la classe de base de PHPUnit et instancie directement ce qu'il teste ; une valeur qui dépend du temps se passe en argument.

```php
// tests/Unit/Enum/TaskPriorityTest.php
namespace App\Tests\Unit\Enum;

use App\Enum\TaskPriority;
use PHPUnit\Framework\TestCase;

final class TaskPriorityTest extends TestCase
{
    public function testStoredValuesAreLowMediumHigh(): void
    {
        self::assertSame(['LOW', 'MEDIUM', 'HIGH'], array_map(fn (TaskPriority $p): string => $p->value, TaskPriority::cases()));
    }
}
```

## TODOLIST-TST-06 — Un formulaire s'envoie en `POST` direct, avec le jeton `csrf-token`

Le jeton sans état des formulaires a la valeur fixe `csrf-token` ; il est accepté parce que la requête porte l'en-tête `Origin` du site (TODOLIST-TST-04). Le test envoie donc les champs directement, sans afficher le formulaire au préalable. Le formulaire de suppression, lui, porte un jeton de session : il se soumet depuis la fiche (`selectButton('Delete')->form()`).

```php
$this->client->request('POST', '/task/new', ['task' => [
    'title' => 'New task',
    'description' => 'New description',
    'dueDate' => '2026-12-01T10:30',
    '_token' => 'csrf-token',
]]);
```

Exemples du projet : `tests/Functional/TaskCreateTest.php:66`, `tests/Functional/TaskEditTest.php:58-63`, `tests/Functional/TaskDeleteTest.php:48-53`.

## TODOLIST-TST-07 — Les assertions portent sur la réponse, par les assertions Symfony

Les assertions de `WebTestCase` disent l'attendu dans le vocabulaire HTTP et donnent un message clair en cas d'échec. Une redirection se vérifie avec son code (303 après une écriture). Le contenu se vérifie par sélecteur ou par le Crawler, cellule par cellule quand l'ordre ou la colonne comptent.

Exemples du projet : `tests/Functional/TaskCreateTest.php:16` (`assertResponseRedirects('/task', 303)`), `tests/Functional/TaskShowTest.php:18` (`assertResponseStatusCodeSame(200)`), `tests/Functional/TaskCreateTest.php:50` (`assertSelectorTextContains`).

## TODOLIST-TST-08 — Ce qui est enregistré se relit après `clear()` de l'EntityManager

Sans `clear()`, Doctrine rend l'objet déjà chargé en mémoire, et le test passerait même si rien n'était écrit en base. La relecture vide donc l'EntityManager avant `find()` ou `findAll()`.

```php
$this->entityManager->clear();
$task = $this->entityManager->getRepository(Task::class)->find($id);
```

Exemples du projet : `tests/Functional/TaskCreateTest.php:76`, `tests/Functional/TaskEditTest.php:68-69`, `tests/Functional/TaskDeleteTest.php:78`.

## TODOLIST-TST-09 — Un envoi d'un autre site se simule sans `Origin` ni `Referer`

La classe de base pose l'en-tête `Origin` du site, et le client ajoute un `Referer` dès la deuxième requête. Pour tester le refus d'un envoi venu d'ailleurs, on retire tous les paramètres serveur et on vide l'historique avant la requête ; poser un `Origin` vide ne suffit pas, c'est un autre cas.

```php
$this->client->setServerParameters([]);
$this->client->restart();
```

Exemples du projet : `tests/Functional/TaskCreateTest.php:44-45`, `tests/Functional/TaskEditTest.php:40-41`.

## TODOLIST-TST-10 — Les fichiers qu'exécute un test d'outillage vivent sous `tests/Fixtures/<Outil>/`, en `*Case.php`

Un test d'outillage peut avoir besoin de lancer de vrais tests — un qui passe, un qui échoue — pour vérifier le comportement du lanceur. Ces fichiers ne doivent pas entrer dans la suite : leur nom finit par `Case.php`, que PHPUnit ne collecte pas, et le test d'outillage les lance explicitement (`--no-configuration`, `--do-not-cache-result`).

Exemples du projet : `tests/Fixtures/Phpunit/AlwaysPassesCase.php`, `tests/Fixtures/Phpunit/AlwaysFailsCase.php`, lancés par `tests/Tooling/TestEnvironmentTest.php`.
