# Créer un repository

## TODOLIST-REP-01 — `<Entité>Repository extends ServiceEntityRepository`

Un repository par entité, dans `src/Repository/`, qui étend `ServiceEntityRepository`, se construit avec `ManagerRegistry` et porte l'annotation `@extends ServiceEntityRepository<Entité>`.

## TODOLIST-REP-02 — Une requête filtrée est une méthode nommée du repository, au QueryBuilder

Toute requête au-delà de `find`/`findAll`/`findBy` est une méthode du repository au nom métier, écrite au QueryBuilder avec des paramètres liés (`setParameter`) ; jamais de requête construite dans le contrôleur ni de valeur concaténée dans le DQL.
