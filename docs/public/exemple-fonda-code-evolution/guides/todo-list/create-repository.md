# Créer un repository

## TODOLIST-REP-01 — `<Entité>Repository extends ServiceEntityRepository`

Le repository est un service (TODOLIST-ARC-02) relié à son entité (TODOLIST-ENT-04). L'annotation générique `@extends` dit aux outils d'analyse quel type rendent `find()` et `findAll()`.

```php
/**
 * @extends ServiceEntityRepository<Task>
 */
class TaskRepository extends ServiceEntityRepository
{
    public function __construct(ManagerRegistry $registry)
    {
        parent::__construct($registry, Task::class);
    }
}
```

Exemple du projet : `src/Repository/TaskRepository.php:9-17`. Les méthodes d'exemple laissées en commentaire par le maker (`:19-42`) ne sont pas du code actif.

## TODOLIST-REP-02 — Une requête filtrée est une méthode nommée du repository, au QueryBuilder

Le contrôleur demande ce qu'il veut (« les tâches de cette priorité et de ce statut ») ; le repository sait comment l'obtenir. Un critère absent n'ajoute pas de condition. Les valeurs passent par `setParameter`, jamais par concaténation.

```php
/** @return Task[] */
public function findByCriteria(?TaskPriority $priority, ?TaskStatus $status): array
{
    $qb = $this->createQueryBuilder('t');

    if ($priority !== null) {
        $qb->andWhere('t.priority = :priority')->setParameter('priority', $priority);
    }
    if ($status !== null) {
        $qb->andWhere('t.status = :status')->setParameter('status', $status);
    }

    return $qb->getQuery()->getResult();
}
```

Le nom de la méthode et ses critères sont ceux du besoin ; l'extrait n'en est qu'une forme.
