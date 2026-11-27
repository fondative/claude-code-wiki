# Créer un contrôleur

## TODOLIST-CTL-01 — Routes déclarées par attributs sur le contrôleur

`config/routes.yaml:1-5` charge toutes les routes de `src/Controller/` par leurs attributs (`type: attribute`). Une nouvelle route s'écrit donc à côté de son action, et `debug:router` la liste sans autre déclaration.

Exemples du projet :
- `src/Controller/TaskController.php:14` — `#[Route('/task')]` sur la classe
- `src/Controller/TaskController.php:17` — `#[Route(name: 'app_task_index', methods: ['GET'])]`
- `src/Controller/TaskController.php:45` — `#[Route('/{id}', name: 'app_task_show', methods: ['GET'])]`

## TODOLIST-CTL-02 — Noms de routes `app_<entité>_<action>`

Le nom de route est l'identifiant stable d'une page : les redirections (`redirectToRoute`) et les liens des templates (`path()`) le citent, jamais l'URL. Il suit `app_<entité>_<action>`, l'action reprenant le nom de la méthode du contrôleur.

Exemples du projet :
- `src/Controller/TaskController.php:17`, `:25`, `:45`, `:53`, `:71` — les cinq routes `app_task_*`
- `src/Controller/TaskController.php:36` — `redirectToRoute('app_task_index', …)`
- `templates/task/index.html.twig:26-27` — `path('app_task_show', …)`, `path('app_task_edit', …)`

## TODOLIST-CTL-03 — `final class <Entité>Controller extends AbstractController`, préfixe de route sur la classe

Le contrôleur d'une entité regroupe toutes ses actions. Il est `final` (rien ne doit en hériter) et étend `AbstractController` pour disposer de `render`, `createForm`, `redirectToRoute` et `isCsrfTokenValid`. Le préfixe d'URL commun est porté par la classe, les actions n'écrivent que la fin du chemin.

```php
#[Route('/task')]
final class TaskController extends AbstractController
```

Exemple du projet : `src/Controller/TaskController.php:14-15`.

## TODOLIST-CTL-04 — Méthodes HTTP explicites sur chaque route

Une route sans `methods:` accepterait tous les verbes. Chaque action déclare les siens : `GET` pour lire, `GET` et `POST` pour une page de formulaire (affichage puis envoi), `POST` seul pour une action sans page (la suppression).

Exemples du projet : `src/Controller/TaskController.php:17` (`GET`), `:25` et `:53` (`GET`, `POST`), `:71` (`POST`).

## TODOLIST-CTL-05 — L'entité de l'URL est résolue par l'argument typé

Un argument typé par l'entité (`Task $task`) avec un paramètre `{id}` dans le chemin suffit : Doctrine charge la ligne, et une ressource absente donne un 404 sans code dans l'action.

Exemples du projet : `src/Controller/TaskController.php:46` (`show(Task $task)`), `:54` (`edit`), `:72` (`delete`).

## TODOLIST-CTL-06 — Cycle d'un formulaire : soumis et valide → écriture → redirection 303

La même action affiche et traite le formulaire. Une écriture réussie redirige en 303 (*See Other*) vers la liste, pour qu'un rechargement de page ne renvoie pas le formulaire. Sinon, le template est rendu avec le formulaire, qui porte ses erreurs (et Symfony répond 422 après un envoi invalide).

```php
$form = $this->createForm(TaskType::class, $task);
$form->handleRequest($request);

if ($form->isSubmitted() && $form->isValid()) {
    $entityManager->persist($task);
    $entityManager->flush();

    return $this->redirectToRoute('app_task_index', [], Response::HTTP_SEE_OTHER);
}

return $this->render('task/new.html.twig', ['task' => $task, 'form' => $form]);
```

Exemples du projet : `src/Controller/TaskController.php:28-42` (création), `:56-68` (modification, `flush` seul : l'entité est déjà gérée).

## TODOLIST-CTL-07 — Suppression en `POST` protégée par un jeton `delete<id>`

La suppression n'a pas de page : un petit formulaire `POST` (TODOLIST-TPL-04) envoie le jeton `csrf_token('delete' ~ id)`, et l'action le vérifie avant d'écrire. Ce jeton est lié à la session, contrairement à celui des formulaires (TODOLIST-DTO-02).

Exemples du projet :
- `src/Controller/TaskController.php:71-80` — `isCsrfTokenValid('delete'.$task->getId(), $request->getPayload()->getString('_token'))`
- `templates/task/_delete_form.html.twig:1-2` — formulaire `POST` et champ `_token`

## TODOLIST-CTL-08 — Les critères d'une liste se lisent par un formulaire GET dédié

Pour filtrer une liste, déclarer un formulaire de critères, non lié à l'entité, envoyé en `GET` pour que l'URL porte les filtres (partage, rechargement) ; la protection CSRF s'y désactive, puisqu'il ne modifie rien. Le formulaire convertit et valide les valeurs reçues ; le contrôleur passe ses données au repository.

```php
// src/Form/TaskFilterType.php
public function configureOptions(OptionsResolver $resolver): void
{
    $resolver->setDefaults(['method' => 'GET', 'csrf_protection' => false]);
}

// src/Controller/TaskController.php, action index
$filter = $this->createForm(TaskFilterType::class);
$filter->handleRequest($request);
$criteria = $filter->isSubmitted() && $filter->isValid() ? $filter->getData() : [];
```

Le nom de bloc du formulaire peut être vidé (`getBlockPrefix(): string { return ''; }`) pour obtenir des paramètres courts (`?priority=HIGH`) plutôt que `?task_filter[priority]=HIGH`.
