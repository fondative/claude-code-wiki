# Templates Twig

## TODOLIST-TPL-01 — Un dossier par entité, un fichier par action, fragments préfixés `_`

Les pages d'une entité vivent dans `templates/<entité>/`, une par action (`index`, `show`, `new`, `edit`) ; un morceau réutilisé est un fragment `_<nom>.html.twig`.

## TODOLIST-TPL-02 — Toute page étend `base.html.twig` et remplit `title` et `body`

Une page commence par `{% extends 'base.html.twig' %}`, puis définit les blocs `title` et `body` ; elle n'écrit ni `<html>` ni `<head>`.

## TODOLIST-TPL-03 — Liens et actions par `path()` sur un nom de route

Toute URL interne se génère par `path('<nom de route>', {…})` ; jamais d'URL écrite en dur.

## TODOLIST-TPL-04 — Fragments inclus par `include()`

Un fragment s'insère par `{{ include('<entité>/_<nom>.html.twig', {…}) }}`, ses variables passées explicitement quand elles diffèrent de la page.

## TODOLIST-TPL-05 — Données affichées par `{{ }}`, échappées automatiquement

Toute donnée s'affiche par `{{ valeur }}` sous l'échappement automatique de Twig ; jamais de filtre `|raw` sur une donnée saisie.

## TODOLIST-TPL-06 — Libellés d'interface en français

Tout libellé nouveau — titres, libellés de champs, boutons, liens, messages — s'écrit en français ; les libellés anglais existants ne sont pas réécrits hors d'une tâche qui les touche.

## TODOLIST-TPL-07 — Formulaire rendu dans le fragment `_form`, partagé par création et modification

`_form.html.twig` rend tout le formulaire (`form_start`, `form_widget`, `form_end`) et un bouton dont le libellé vient de `button_label` ; `new` et `edit` l'incluent.

## TODOLIST-TPL-08 — Dates affichées au format `Y-m-d H:i:s`, avec garde sur l'absence

Une date s'affiche `{{ x ? x|date('Y-m-d H:i:s') : '' }}`.

## TODOLIST-TPL-09 — Classe `btn` sur les boutons, `table` sur les tableaux

Un `<button>` porte `class="btn"`, un `<table>` de données `class="table"`.
