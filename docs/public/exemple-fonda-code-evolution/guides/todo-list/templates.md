# Templates Twig

## TODOLIST-TPL-01 — Un dossier par entité, un fichier par action, fragments préfixés `_`

Le chemin d'un template se déduit de l'action qui le rend (`render('task/new.html.twig', …)`). Un morceau commun à plusieurs pages, qui n'est pas une page, prend un tiret bas en tête de nom.

```
templates/task/
├── index.html.twig   show.html.twig   new.html.twig   edit.html.twig
└── _form.html.twig   _delete_form.html.twig
```

Exemples du projet : `src/Controller/TaskController.php:20`, `:39`, `:48`, `:65` (une page par action) ; `templates/task/_form.html.twig`, `templates/task/_delete_form.html.twig` (fragments).

## TODOLIST-TPL-02 — Toute page étend `base.html.twig` et remplit `title` et `body`

Le gabarit commun porte le document HTML, la feuille de style et les blocs `title`, `stylesheets`, `javascripts` et `body` (`templates/base.html.twig:6-16`). Une page ne redéfinit que ce qui la concerne.

```twig
{% extends 'base.html.twig' %}

{% block title %}New Task{% endblock %}

{% block body %}
    …
{% endblock %}
```

Exemples du projet : `templates/task/index.html.twig:1-5`, `templates/task/new.html.twig:1-5`, `templates/task/show.html.twig:1-5`, `templates/task/edit.html.twig:1-5`.

## TODOLIST-TPL-03 — Liens et actions par `path()` sur un nom de route

Le nom de route (TODOLIST-CTL-02) est la seule adresse qu'un template connaisse : un changement d'URL ne casse aucun lien. Les paramètres de route se passent en second argument.

Exemples du projet :
- `templates/task/index.html.twig:26-27` — `path('app_task_show', {'id': task.id})`, `path('app_task_edit', {'id': task.id})`
- `templates/task/index.html.twig:38`, `templates/task/new.html.twig:10`, `templates/task/show.html.twig:29` — liens vers la liste et la création
- `templates/task/_delete_form.html.twig:1` — `action="{{ path('app_task_delete', {'id': task.id}) }}"`

## TODOLIST-TPL-04 — Fragments inclus par `include()`

La fonction `include()` insère un fragment avec le contexte de la page, plus les variables passées en second argument : c'est ainsi que le même formulaire porte « Save » à la création et « Update » à la modification.

Exemples du projet : `templates/task/new.html.twig:8`, `templates/task/edit.html.twig:8` (`{'button_label': 'Update'}`), `templates/task/edit.html.twig:12`, `templates/task/show.html.twig:33` (fragment de suppression).

## TODOLIST-TPL-05 — Données affichées par `{{ }}`, échappées automatiquement

`config/packages/twig.yaml:1-2` laisse l'échappement automatique de Twig actif : une balise saisie dans un titre s'affiche comme du texte. On n'écrit donc pas d'échappement à la main, et on n'emploie pas `|raw` sur une donnée venue de l'utilisateur.

Exemples du projet : `templates/task/index.html.twig:21-24`, `templates/task/show.html.twig:12`, `:16`, `:20`.

## TODOLIST-TPL-06 — Libellés d'interface en français

Le maker a produit des libellés anglais (« Create new », « show », « edit », « Delete », « Save », « Update », « back to list », « no records found »), et le seul libellé écrit à la main est en français (« Gestion des tâches », `templates/task/index.html.twig:6`). Le français est la norme du code nouveau : libellés de champs (`'label' => 'Priorité'`), boutons, liens, messages de validation (TODOLIST-DTO-03) et textes d'état. Les libellés existants restent tels quels tant qu'aucune tâche ne les touche.

```twig
<span class="badge">En retard</span>
```

## TODOLIST-TPL-07 — Formulaire rendu dans le fragment `_form`, partagé par création et modification

Le formulaire est rendu une seule fois : `form_widget` affiche tous les champs avec leurs libellés et leurs erreurs, `form_end` ajoute les champs restants dont le jeton CSRF (TODOLIST-DTO-02). Le libellé du bouton est le seul point qui varie.

```twig
{{ form_start(form) }}
    {{ form_widget(form) }}
    <button class="btn">{{ button_label|default('Save') }}</button>
{{ form_end(form) }}
```

Exemple du projet : `templates/task/_form.html.twig:1-4`.

## TODOLIST-TPL-08 — Dates affichées au format `Y-m-d H:i:s`, avec garde sur l'absence

La garde évite une erreur quand la date est vide ; le format est le même dans la liste et la fiche.

Exemples du projet : `templates/task/index.html.twig:24`, `templates/task/show.html.twig:24`.

## TODOLIST-TPL-09 — Classe `btn` sur les boutons, `table` sur les tableaux

Les classes posées par le maker sont gardées sur les éléments nouveaux du même type ; la feuille de style ne les cible pas encore (elle stylise les éléments, TODOLIST-STY-01).

Exemples du projet : `templates/task/_form.html.twig:3`, `templates/task/_delete_form.html.twig:3` (`btn`) ; `templates/task/index.html.twig:8`, `templates/task/show.html.twig:8` (`table`).
