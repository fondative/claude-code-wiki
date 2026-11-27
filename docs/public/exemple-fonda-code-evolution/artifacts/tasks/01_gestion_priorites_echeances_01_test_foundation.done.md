# Progression — 01_gestion_priorites_echeances / 01_test_foundation

Base SHA todo_list : ea8b6fc
Commit feature todo_list : e75b3d0
Terminée le : 2026-11-26 01:41
Correctif post-finalisation todo_list : 5f5ee87 — PHP 8.3 exigé par PHPUnit 12 (issue I-001 du rapport de conformité V1)
Branche todo_list : feature/01_gestion_priorites_echeances
Baseline todo_list tests : 0/0 — aucun (aucun test ni PHPUnit avant T01)
Baseline todo_list lint : propre
Baseline todo_list typecheck : non mesuré
Guide todo_list : /home/ye/public_html/Fondative-projects/Modernisation/Demos/existant/guides/todo-list — code-standards.short.md (TODOLIST-STD), architecture.short.md (TODOLIST-ARC), database-setup.short.md (TODOLIST-DB), getting-started.short.md (TODOLIST-GEN)
Résultat todo_list tests : 23/23
Résultat todo_list couverture : non mesurée
Commande todo_list tests : docker run --rm --user 1000:1000 -v /home/ye/public_html/Fondative-projects/Modernisation/Demos/existant/work/TODO-List:/app -w /app php:8.3-cli php bin/phpunit
Commande todo_list lint : docker run --rm --user 1000:1000 -v /home/ye/public_html/Fondative-projects/Modernisation/Demos/existant/work/TODO-List:/src:ro php:8.3-cli sh -c 'mkdir -p /tmp/app && tar -C /src --exclude=./var -cf - . | tar -C /tmp/app -xf - && touch /tmp/app/.env && cd /tmp/app && export APP_ENV=dev APP_SECRET=lint DATABASE_URL=sqlite:////tmp/lint.db && php bin/console lint:twig templates && php bin/console lint:yaml config && php bin/console lint:container'

## T01 — Installer PHPUnit et figer le comportement de la liste
- Statut : done
- Commit : d838ad3
- Review : 3 tour(s)
- Défauts : R1.1 Important tests/Functional/TaskListTest.php:31 — identifiant cherché dans tout le texte de la ligne (faux positif dû à la date) ; R1.2 Important tests/Functional/TaskWebTestCase.php:52-65 — deux aides inutilisées, Origin posé vide ; R1.3 Minor tests/Tooling/TestEnvironmentTest.php:44 — vendor/bin/phpunit au lieu de bin/phpunit ; R1.4 Minor tests/Functional/TaskListTest.php:20 — fixture « liste remplie » sans titre HTML ; R1.5 Minor tests/Functional/TaskListTest.php:28 — closures non typées ; R2.1 Important tests/Tooling/TestEnvironmentTest.php:42 — cache de résultats écrit dans bin/ (tous corrigés)
- Remarques : la recette PHPUnit 12 crée `phpunit.dist.xml` (et non `phpunit.xml.dist`) ; `.env.test`, créé par la recette, reste non suivi et hors commit (fichiers `.env*` hors périmètre des skills) — à versionner ou non par l'utilisateur ; la commande de lint copie le dépôt avec `tar --exclude=./var` (un `rm -rf` dans le conteneur est bloqué par le hook du plugin)
- Sous-tâches : aucune

## T02 — Figer le comportement de la création et de la consultation
- Statut : done
- Commit : 2d76ccf
- Review : 1 tour(s)
- Défauts : R1.1 Minor tests/Functional/TaskShowTest.php:18-20 — lecture de la fiche par l'API DOM brute au lieu du Crawler (corrigé)
- Remarques : tests de caractérisation, verts dès leur écriture (contrôleur non modifié)
- Sous-tâches : aucune

## T03 — Figer le comportement de la modification et de la suppression
- Statut : done
- Commit : fab7dfc
- Review : 1 tour(s)
- Défauts : R1.1 Minor tests/Functional/TaskDeleteTest.php:45 — appel sur une valeur possiblement nulle ; R1.2 Minor tests/Functional/TaskEditTest.php:54 — 404 de la suppression rangé dans TaskEditTest ; R1.3 Minor tests/Functional/TaskDeleteTest.php:41-52 — tableaux sur une ligne et aides de relecture dupliquées (corrigés, sauf la duplication)
- Remarques : les aides de relecture `reload()` (TaskEditTest) et `find()` (TaskDeleteTest) restent séparées, à factoriser dans TaskWebTestCase si une tâche suivante en a besoin ; SHAs de tâche invalides depuis le squash
- Sous-tâches : aucune
