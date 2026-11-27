# Mocking Strategies

## BACK-MOC-01 — Quand utiliser les mocks selon le type de test
Tests unitaires : mocker TOUTES les dépendances externes. Tests d'intégration : mocker uniquement les services externes (API, emails). Tests fonctionnels : mocking minimal, vraie infrastructure.

## BACK-MOC-02 — Mock (avec expectations)
`createMock()` + `expects($this->once())->method('...')->with(...)`. Vérifie que la méthode est appelée avec les bons paramètres.

## BACK-MOC-03 — Stub (sans expectations)
`createStub()` + `method('...')->willReturn(...)`. Retourne une valeur prédéfinie sans vérifier si la méthode est appelée.

## BACK-MOC-04 — Spy (vérification avec expects sur mock)
`createMock()` + `expects($this->once())->method('...')->with($this->anything())`. Les vérifications s'exécutent automatiquement à la fin du test.

## BACK-MOC-05 — Mocking de EntityManagerInterface
```php
$em->expects($this->once())->method('persist')->with($this->isInstanceOf(User::class));
$em->expects($this->once())->method('flush');
```

## BACK-MOC-06 — Mocking d'un repository personnalisé
`createMock(UserRepository::class)` + `method('findByEmail')->with('...')->willReturn($user)`. Pour null, utiliser `->willReturn(null)`.

## BACK-MOC-07 — Mocking de ValidatorInterface
`method('validate')->willReturn(new ConstraintViolationList())` pour absence d'erreur. Ajouter des `ConstraintViolation` à la liste pour simuler des erreurs.

## BACK-MOC-08 — Mocking de SerializerInterface
`method('serialize')->with($this->anything(), 'json', ['groups' => ['default']])->willReturn('{"id": 1}')`.

## BACK-MOC-09 — Mocking de LoggerInterface : préférer NullLogger
Utiliser `new NullLogger()` par défaut. Utiliser `createMock(LoggerInterface::class)` uniquement si on doit vérifier qu'un message de log spécifique est émis.

## BACK-MOC-10 — Pattern avancé : callback pour validation complexe
`->with($this->callback(fn($user) => $user instanceof User && $user->getEmail() === 'test@example.com'))`.

## BACK-MOC-11 — Pattern avancé : retours consécutifs
`->willReturnOnConsecutiveCalls(null, $existingUser)` pour simuler des comportements différents sur plusieurs appels successifs.

## BACK-MOC-12 — Pattern avancé : exceptions mockées
`->willThrowException(new \Exception('Database connection failed'))`.

## BACK-MOC-13 — Pattern avancé : arguments complexes
Passer un tableau de critères, tri, limit, offset via `->with(['active' => true], ['createdAt' => 'DESC'], 10, 0)`.

## BACK-MOC-14 — Exemple complet : test unitaire de service
`setUp()` crée les mocks de repository, validator et emailService. Chaque test configure les expectations spécifiques puis appelle le service et vérifie le résultat.

## BACK-MOC-15 — Exemple complet : mock partiel
`getMockBuilder(UserService::class)->onlyMethods(['sendEmail'])->setConstructorArgs([$repo])->getMock()`. Les autres méthodes restent réelles.

## BACK-MOC-16 — Mocks réutilisés comme stubs : #[AllowMockObjectsWithoutExpectations]
Ajouter cet attribut sur les tests où un mock créé dans `setUp()` est utilisé uniquement comme stub (sans expectations).

## BACK-MOC-17 — Anti-pattern : over-mocking
Ne pas mocker des objets simples comme `\DateTime`. Utiliser `new \DateTime('2023-01-01')`.

## BACK-MOC-18 — Anti-pattern : mocks trop spécifiques
Éviter `$this->exactly(3)`. Préférer `$this->atLeastOnce()` pour rester centré sur le comportement, pas le nombre d'appels.

## BACK-MOC-19 — Anti-pattern : mocks en tests d'intégration
Ne pas mocker `EntityManagerInterface` dans les tests d'intégration. Utiliser la vraie base de données de test via `static::getContainer()->get('doctrine')->getManager()`.

## BACK-MOC-20 — Typage des propriétés mockées avec union types
```php
private UserRepository|MockObject|Stub $userRepository;
private EmailService|MockObject $emailService;
```

## BACK-MOC-21 — Outil : factory pour mocks répétitifs
Créer une classe `MockFactory` avec des méthodes statiques `createUserRepositoryMock(TestCase $tc)` pour centraliser la configuration des mocks communs.

## BACK-MOC-22 — Outil : trait pour mocks communs
Créer un `MockHelperTrait` avec `mockValidatorWithoutErrors()` et `mockValidatorWithErrors(array $errors)` pour réutiliser la configuration entre tests.
