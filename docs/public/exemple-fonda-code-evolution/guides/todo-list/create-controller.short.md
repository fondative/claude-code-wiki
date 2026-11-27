# Créer un contrôleur

## TODOLIST-CTL-01 — Routes déclarées par attributs sur le contrôleur

Une route se déclare par `#[Route(...)]` sur la classe ou l'action, jamais dans un fichier YAML : `config/routes.yaml` charge les attributs de `src/Controller/`.

## TODOLIST-CTL-02 — Noms de routes `app_<entité>_<action>`

Chaque route porte un nom `app_<entité>_<action>` (`app_task_index`, `app_task_new`, `app_task_show`, `app_task_edit`, `app_task_delete`) ; c'est ce nom que citent les redirections et les templates.

## TODOLIST-CTL-03 — `final class <Entité>Controller extends AbstractController`, préfixe de route sur la classe

Un contrôleur par entité, `final`, qui étend `AbstractController` ; le préfixe d'URL commun (`/task`) est posé une fois par `#[Route('/<entité>')]` sur la classe.

## TODOLIST-CTL-04 — Méthodes HTTP explicites sur chaque route

Chaque `#[Route]` d'action déclare `methods:` (`['GET']`, `['GET', 'POST']`, `['POST']`) ; une écriture n'accepte jamais `GET` seul.

## TODOLIST-CTL-05 — L'entité de l'URL est résolue par l'argument typé

Une action sur une ressource reçoit l'entité directement (`Task $task`) : Doctrine la charge depuis `{id}` et répond 404 si elle n'existe pas ; pas de `find()` à la main.

## TODOLIST-CTL-06 — Cycle d'un formulaire : soumis et valide → écriture → redirection 303

`createForm` → `handleRequest` → si `isSubmitted() && isValid()` : `persist`/`flush` puis `redirectToRoute(…, Response::HTTP_SEE_OTHER)` ; sinon `render` du template avec `'form' => $form`.

## TODOLIST-CTL-07 — Suppression en `POST` protégée par un jeton `delete<id>`

La suppression est une action `POST` sur `/<entité>/{id}` qui vérifie `isCsrfTokenValid('delete'.$id, …)` avant `remove`/`flush`, puis redirige vers la liste en 303.

## TODOLIST-CTL-08 — Les critères d'une liste se lisent par un formulaire GET dédié

Filtrer une liste passe par un formulaire `<Entité>FilterType` en `method: 'GET'`, sans protection CSRF, lu par `handleRequest` : le contrôleur transmet ses données au repository (TODOLIST-REP-02), jamais `$request->query` lu à la main.
