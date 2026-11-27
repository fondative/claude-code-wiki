# Logging des Actions Métier

## BACK-LOG-01 — Messages statiques pour la recherche

Les messages de log doivent être des chaînes littérales fixes, sans interpolation de variables. Cela permet le filtrage et l'agrégation efficace dans les outils de log (`grep`, Kibana, etc.).

```php
// CORRECT
$this->logger->info('User authentication attempt', ['user_id' => $userId]);
// INCORRECT
$this->logger->info("User $email authentication attempt");
```

## BACK-LOG-02 — Détails dans le contexte

Toutes les informations variables (IDs, valeurs, états) passent dans le tableau de contexte (second argument), jamais dans la chaîne du message. Le message reste constant, le contexte porte les données.

## BACK-LOG-03 — Niveau de gravité approprié

Utiliser les niveaux PSR-3 : DEBUG (traçabilité détaillée), INFO (actions métier normales), NOTICE (événements inhabituels), WARNING (problèmes potentiels), ERROR (erreurs d'exécution), CRITICAL (erreurs critiques), EMERGENCY (système inutilisable).

## BACK-LOG-04 — Injection du logger

Injecter `Psr\Log\LoggerInterface` par constructeur. Ne pas utiliser de façade statique ou de logger global. L'interface PSR-3 garantit la compatibilité avec n'importe quel handler Monolog.

```php
public function __construct(private LoggerInterface $logger) {}
```

## BACK-LOG-05 — Logging des actions de création

Logger `started` avant la création et `completed` après avec l'ID généré. En cas d'exception, logger `failed` avec le message d'erreur et la classe, puis relancer l'exception.

## BACK-LOG-06 — Logging des actions de recherche/lecture

Utiliser DEBUG pour initier et conclure une recherche, NOTICE si l'entité est introuvable. Inclure `searched_by` pour tracer qui a fait la requête.

## BACK-LOG-07 — Logging des actions de modification

Logger `started` avec les champs modifiés (`updated_fields`), `completed` avec les valeurs avant/après pour les champs critiques (ex. `original_email`, `new_email`).

## BACK-LOG-08 — Logging des actions de suppression

Logger `started` avec `deleted_by`. Si une règle métier bloque la suppression, logger WARNING avant de lancer l'exception. Logger `completed` après le `remove()`.

## BACK-LOG-09 — Logging des actions d'authentification

Logger la tentative avec `email` et `ip_address`. Logger WARNING pour chaque échec (utilisateur non trouvé, mot de passe invalide) avec le motif précis. Logger INFO pour le succès.

## BACK-LOG-10 — Logging des actions de validation métier

Logger `started` avec `rule_type` et les données pertinentes. Logger NOTICE si la règle échoue avec les compteurs (actuel vs maximum). Logger INFO si la règle passe.

## BACK-LOG-11 — Pattern DEBUG : traçabilité détaillée

Réservé aux informations de débogage fin : requêtes SQL exécutées, temps d'exécution, paramètres internes. Non visible en production par défaut.

## BACK-LOG-12 — Pattern INFO : actions métier importantes

Pour les actions métier qui se déroulent normalement : paiement traité, email envoyé, produit publié. Inclure les identifiants et montants pertinents.

## BACK-LOG-13 — Pattern NOTICE : événements inhabituels mais normaux

Pour les événements attendus mais non nominaux : compte bloqué après tentatives échouées, limite atteinte, ressource non trouvée. Pas une erreur, mais un signal à surveiller.

## BACK-LOG-14 — Pattern WARNING : problèmes potentiels

Pour les signaux d'alerte qui ne bloquent pas l'opération : utilisation mémoire élevée, dégradation de performance, comportement inattendu non bloquant.

## BACK-LOG-15 — Pattern ERROR : erreurs d'exécution

Pour les erreurs récupérables qui n'ont pas empêché le démarrage : appel API externe échoué, opération de fichier ratée. L'application continue de fonctionner.

## BACK-LOG-16 — Pattern CRITICAL : erreurs critiques

Pour les défaillances graves nécessitant une intervention immédiate : perte de connexion base de données, service tiers indisponible. Déclenche généralement une alerte.

## BACK-LOG-17 — Pattern EMERGENCY : système inutilisable

Pour les erreurs qui empêchent le démarrage ou le fonctionnement total de l'application : configuration manquante, infrastructure défaillante.

## BACK-LOG-18 — Logging des erreurs métier avec détails contextuels

Pour les opérations complexes (transfert de fonds, multi-étapes), logger `initiated` au départ, NOTICE sur chaque échec métier avec le déficit ou l'écart, `completed` avec les nouveaux états.

## BACK-LOG-19 — Bonne pratique : cohérence des messages

Adopter la convention `{Entity} {action} started/completed/failed` pour les CRUD et `Business rule validation started/passed/failed` pour les règles métier. Cette uniformité facilite le filtrage par pattern.

## BACK-LOG-20 — Bonne pratique : contexte pertinent

Inclure systématiquement les identifiants de l'entité concernée et l'auteur de l'action (`user_id`, `ad_id`, `updated_by`). Un log sans ID est inexploitable pour le debugging en production.

## BACK-LOG-21 — Bonne pratique : éviter les informations sensibles

Ne jamais logger de mots de passe, tokens, numéros de carte ou données personnelles sensibles. Logger uniquement les identifiants et métadonnées nécessaires au diagnostic.

## BACK-LOG-22 — Bonne pratique : performance et debugging

Mesurer le temps d'exécution des opérations lourdes avec `microtime(true)` et logger en DEBUG avec `execution_time_ms` et `memory_usage_mb`. Ces métriques sont filtrées en production.

## BACK-LOG-23 — Configuration des niveaux de log

En développement (`dev/monolog.yaml`) : `level: debug`. En production (`prod/monolog.yaml`) : `level: info`. Les niveaux DEBUG et NOTICE disparaissent ainsi automatiquement en production.

## BACK-LOG-24 — Recherche et filtrage des logs

Grâce aux messages statiques, utiliser `grep "User creation"` ou `grep '"level":"ERROR"'` directement sur les fichiers de log. Les IDs dans le contexte permettent de croiser les événements d'un même utilisateur.
