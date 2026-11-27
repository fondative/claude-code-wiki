# Débogage

## BACK-DBG-01 — Symfony Profiler

Le Profiler est accessible à `/_profiler` en mode dev et fournit des informations sur les requêtes DB, la performance, les logs et les events. Il s'active automatiquement en environnement de développement.

## BACK-DBG-02 — Logs

Les logs sont consultables en temps réel via `tail -f var/log/dev.log`. Utiliser `grep "ERROR"` pour filtrer les erreurs. Le fichier de log principal en dev est `var/log/dev.log`.

## BACK-DBG-03 — Xdebug (si configuré)

Xdebug permet le step debugging avec breakpoints dans l'IDE et l'inspection des variables. Il doit être configuré séparément dans l'environnement de développement.

## BACK-DBG-04 — Commandes Doctrine

Trois commandes essentielles : `doctrine:schema:validate` pour vérifier la cohérence du schéma, `doctrine:query:sql` pour exécuter du SQL brut, et `doctrine:mapping:info` pour inspecter le mapping d'une entité.

## BACK-DBG-05 — Commandes Services

`debug:container` liste tous les services ou inspecte un service spécifique. `debug:autowiring` filtre les services autowirables correspondant à un type. Ces commandes aident à diagnostiquer les problèmes d'injection de dépendance.

## BACK-DBG-06 — Commandes Routes

`debug:router` liste toutes les routes ou détaille une route spécifique par son nom. Indispensable pour vérifier les URL, méthodes HTTP et controllers associés.

## BACK-DBG-07 — Dump et DD

`dump($variable)` affiche une variable sans arrêter l'exécution. `dd($variable)` affiche et arrête immédiatement l'exécution (Die and Dump). Disponibles dans le code PHP et dans Twig via `{{ dump(variable) }}`.

## BACK-DBG-08 — Assertions pour le développement

Les assertions PHP permettent de valider des hypothèses en développement avec un message explicite en cas d'échec. Elles sont désactivées en production et n'ont pas d'impact sur les performances.

## BACK-DBG-09 — Logging personnalisé

Injecter `LoggerInterface` dans un service pour logger aux niveaux `info`, `debug`, `warning`, `error`. Passer le contexte comme second argument tableau pour enrichir les messages de log.

## BACK-DBG-10 — Doctrine Query Log

Activer le logging Doctrine dans `config/packages/dev/doctrine.yaml` avec `logging: true` et `profiling_collect_backtrace: true` pour tracer toutes les requêtes SQL générées.

## BACK-DBG-11 — Memory usage

Les fonctions `memory_get_usage(true)` et `memory_get_peak_usage(true)` permettent de mesurer la consommation mémoire courante et le pic. Utile pour détecter les fuites mémoire ou dimensionner les limites PHP.

## BACK-DBG-12 — Symfony Stopwatch

Le composant `Stopwatch` mesure précisément la durée d'une opération via `start()`/`stop()`. `$event->getDuration()` retourne la durée en millisecondes. Utile pour identifier les goulots d'étranglement.

## BACK-DBG-13 — Débogage des erreurs de validation

Injecter `ValidatorInterface` et appeler `validate($dto)` pour obtenir les violations directement. Utiliser `dump($violations)` pour inspecter le détail des contraintes non respectées.

## BACK-DBG-14 — Débogage des erreurs de sérialisation

Entourer la sérialisation d'un try/catch pour capturer les exceptions du serializer. Dumper le JSON produit ou le message d'erreur pour identifier les problèmes de groupes de sérialisation ou de propriétés circulaires.

## BACK-DBG-15 — Problèmes d'injection de dépendance

La commande `debug:container --show-private` liste aussi les services privés. Utile pour diagnostiquer les erreurs "service not found" ou les conflits d'autowiring.

## BACK-DBG-16 — Base de données de test

Réinitialiser la base de test en trois étapes : drop `--force --env=test`, create `--env=test`, puis migrate `--no-interaction --env=test`. À exécuter avant une suite de tests pour repartir d'un état propre.

## BACK-DBG-17 — Tests avec débogage

L'option `--debug` de PHPUnit affiche les tests au fur et à mesure de leur exécution. Combinée avec `--verbose`, elle fournit le détail complet des assertions et des erreurs.

## BACK-DBG-18 — Adminer

Interface web d'administration PostgreSQL accessible à `http://localhost:9001`. Permet l'accès direct à la base, l'exécution de requêtes SQL en temps réel et la navigation dans les tables.

## BACK-DBG-19 — Mailpit

Serveur de mail de développement accessible à `http://localhost:8025`. Capture tous les emails sortants de l'application sans les envoyer réellement. Permet de déboguer les templates d'email.

## BACK-DBG-20 — API Documentation (Swagger UI)

La Swagger UI est accessible à `http://localhost:8081`. Elle permet de tester les endpoints directement depuis le navigateur et de valider les réponses sans outil externe.
