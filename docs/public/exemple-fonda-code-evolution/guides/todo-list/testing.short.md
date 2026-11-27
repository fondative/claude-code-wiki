# Tests

## TODOLIST-TST-01 — Un dossier par nature de test, une classe `final` par fichier `*Test.php`

Les tests vivent sous `tests/<Nature>/` (`Functional`, `Unit`, `Tooling`), espace de noms `App\Tests\<Nature>` ; chaque classe est `final`, dans un fichier `<Sujet>Test.php`, avec un docblock qui dit ce qu'elle couvre.

## TODOLIST-TST-02 — L'environnement de test est déclaré dans `phpunit.dist.xml`

`APP_ENV=test`, le noyau, le secret et `DATABASE_URL` (base SQLite dédiée `var/test.db`) sont forcés dans `phpunit.dist.xml`, jamais dans un `.env` ; une dépréciation, une notice ou un avertissement font échouer la suite. La suite se lance par `php bin/phpunit`.

## TODOLIST-TST-03 — Une méthode `test<Comportement>` par comportement, en anglais

Chaque méthode de test nomme le comportement observable qu'elle vérifie (`testPastDueDateIsAccepted`), et n'en vérifie qu'un.

## TODOLIST-TST-04 — Un test fonctionnel étend `TaskWebTestCase`

La classe de base fournit le client HTTP (en-tête `Origin` du site), recrée le schéma de la base de test avant chaque test et enregistre une tâche par `createTask()` ; un test fonctionnel ne recrée ni client ni schéma lui-même.

## TODOLIST-TST-05 — Un test unitaire vit sous `tests/Unit/`, au chemin de la classe testée, sans noyau

`tests/Unit/<dossier de src>/<Classe>Test.php`, classe qui étend `PHPUnit\Framework\TestCase` et ne démarre ni noyau ni base : il instancie la classe et vérifie son comportement.

## TODOLIST-TST-06 — Un formulaire s'envoie en `POST` direct, avec le jeton `csrf-token`

Les champs partent dans un tableau `task[...]` complété de `_token` à `csrf-token`, la valeur fixe du jeton sans état ; l'en-tête `Origin` posé par la classe de base le rend valide.

## TODOLIST-TST-07 — Les assertions portent sur la réponse, par les assertions Symfony

Code de retour par `assertResponseStatusCodeSame`, redirection par `assertResponseRedirects('<chemin>', <code>)`, texte par `assertSelectorTextContains` ou par le Crawler ; jamais une comparaison du HTML brut.

## TODOLIST-TST-08 — Ce qui est enregistré se relit après `clear()` de l'EntityManager

Avant de vérifier une écriture, le test vide l'EntityManager (`clear()`) puis relit l'entité : il vérifie la base, pas l'objet resté en mémoire.

## TODOLIST-TST-09 — Un envoi d'un autre site se simule sans `Origin` ni `Referer`

`setServerParameters([])` puis `restart()` sur le client, avant la requête : elle part sans aucun en-tête d'origine, comme d'un site tiers.

## TODOLIST-TST-10 — Les fichiers qu'exécute un test d'outillage vivent sous `tests/Fixtures/<Outil>/`, en `*Case.php`

Leur nom ne finit pas par `Test.php` : la suite ne les ramasse pas, seul le test d'outillage qui les exécute les lance.
