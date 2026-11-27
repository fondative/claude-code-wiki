# Planches → pages du wiki

Les pages refaites du wiki sont d'abord dessinées et validées sur des planches (artifact claude.ai « Planches menu Fonda-Code », qui fait foi), puis converties par ces scripts. On ne modifie pas à la main une page générée : on modifie la planche, puis on regénère.

Les scripts lisent le dossier `project/` de l'artifact, téléchargé en local (fichiers `*.dc.html`, `captures/`, `canvas.json`). Ci-dessous, `<project>` désigne ce dossier.

## Accueil (Méthodologie Fonda-Code)

| Script | Rôle |
|---|---|
| `home_board.py` | Écrit les planches `Accueil.dc.html`, `Accueil-Mobile.dc.html` et `Accueil-Tablette.dc.html` |
| `promesses.json` | Les 7 promesses et leurs 50 contrôles, lus par `home_board.py` (source unique depuis la suppression de l'ancienne page Méthodologie) |
| `home_to_vue.py` | Convertit la planche en composant `FondaHome.vue` (page d'accueil du wiki) |

```bash
python3 -I scripts/planches/home_board.py <project>
python3 -I scripts/planches/home_to_vue.py <project>/Accueil.dc.html docs/.vitepress/theme/components/fonda/FondaHome.vue
```

Les captures d'Insight Hub de la planche (`<project>/captures/`) sont les mêmes que celles du wiki (`docs/public/fonda-code/captures/`).

## Pages de contenu (Concepts, Bonnes pratiques, Référence)

| Script | Rôle |
|---|---|
| `board_to_page.py` | Convertit une planche en page Markdown (HTML dans `.fcx`, texte cherchable) ; la table `ROUTES` relie chaque planche à sa page |
| `board_css.py` | Ajoute à `fonda-concepts.css` la section CSS propre à une planche, préfixée par `.fcx` |
| `page_coverage.py` | Vérifie que la planche reprend tout l'ancien contenu (liens, ancres, code, blocs, phrases) |

```bash
python3 -I scripts/planches/board_to_page.py <project> Guide-1-Demarrage.dc.html "Démarrage rapide" "<description>" > docs/guide/getting-started.md
python3 -I scripts/planches/page_coverage.py <ancienne page.md> <project>/Guide-1-Demarrage.dc.html
```

## Vérifier une planche sans l'artifact

`render_board.mjs` exécute la logique d'une planche (état au choix), déroule ses boucles et conditions, et écrit une page HTML statique fidèle, à ouvrir ou à capturer :

```bash
node scripts/planches/render_board.mjs <project>/Accueil.dc.html /tmp/accueil.html '{"flow":"evo","step":3}'
```
