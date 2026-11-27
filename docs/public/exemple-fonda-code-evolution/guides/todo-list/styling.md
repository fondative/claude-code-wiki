# Styles

## TODOLIST-STY-01 — Une seule feuille de style globale, `public/css/style.css`

Le projet n'a ni outil de build front ni AssetMapper : le gabarit commun charge une feuille statique, la même pour toutes les pages (`templates/base.html.twig:8-10`). Un style nouveau (une ligne mise en évidence, un badge) s'y ajoute.

```twig
{% block stylesheets %}
    <link rel="stylesheet" href="{{ asset('css/style.css') }}">
{% endblock %}
```

Les classes `.new-task-page` et `.btn-back` de la feuille (`public/css/style.css:74-102`) ne sont utilisées par aucun template.
