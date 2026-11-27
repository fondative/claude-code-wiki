# Tasks — Contenus statiques et modèles d'e-mails / Lecture d'un contenu par slug

**Mode :** migration
**Source :** artifacts/migrations/01_static_content.md
**Source section hash :** sha256:68e8b97dcd30723c6ebf3368c20521af88ba59224a05c25f4ec90d0c8aa01238
**Cibles :** back
**Guide back :** guides/back — code-standards.short.md (BACK-STD), architecture.short.md (BACK-ARC), exception-handling.short.md (BACK-EXC), getting-started.short.md (BACK-GEN) — universels ; create-entity.short.md (BACK-ENT) — entity ; create-repository.short.md (BACK-REP) — repository, db ; database-setup.short.md (BACK-DB) — migration, db ; create-service.short.md (BACK-SVC) — service ; create-mapper.short.md (BACK-MAP) — service, entity (chargé par scope, aucune règle citée : pas de mapper dans cette feature) ; logging.short.md (BACK-LOG) — logging, service ; testing.short.md (BACK-TST), tdd-conventions.short.md (BACK-TDD), mocking-strategies.short.md (BACK-MOC), debugging.short.md (BACK-DBG) — test-unit, test-integration
**Guide front :** guides/front — code-standards.short.md (FRONT-STD), code-documentation.short.md (FRONT-DOC), architecture.short.md (FRONT-ARC), getting-started.short.md (FRONT-GEN) — universels ; aucune tâche front dans ce plan : selon le contrat commun du périmètre, le hook de lecture par slug (`src/hooks/use-static-contents.ts`) est livré par `02_public_page`, son premier consommateur (sinon : tâche en attente)

Prérequis : aucun (première feature du périmètre). Cette feature livre le socle de données du module, réutilisé par les features 02 à 07, et le rendu des modèles d'e-mails consommé par les modules appelants (`main.md §06_mailing`).

Écarts couverts : E01 (unicité du slug, contrainte en base ; le message de validation « This slug is already used. » et le 409 relèvent de 06 et 07), E02, E03, E04, E05 (réécriture du modèle n° 4 à la reprise des données, décision utilisateur du 2026-11-24) — tous `Corriger`. Transpositions appliquées : TR-02, TR-08.

## Back

### T01 — Créer le socle `StaticContent` avec reprise des données legacy et lecture par slug

**Cible :** back
**Type de test :** integration

**Description :**
Remplace la table `static-content` et la classe `StaticContent` du legacy (TR-02) par l'entité Doctrine `App\Entity\StaticContent` (table `static_content`), son repository et `App\Service\StaticContentService`, qui expose la lecture d'un contenu par son slug. La migration Doctrine crée la table sur PostgreSQL avec un identifiant UUID (TR-08), une contrainte d'unicité sur `slug` (E01 : fin des doublons invisibles) et une colonne `system_key` nullable unique (E04 : les modèles d'e-mails sont repérés par leur nature, plus par leur identifiant 1 à 6). Elle **reprend les données legacy** : les six modèles d'e-mails de `db-install.sql:188-193`, à l'identique, chacun avec sa clé système, et les deux pages de `db-sample.sql:88-89` (« Terms of Use », « Privacy Policy ») sans clé système. Les anciens identifiants entiers ne sont pas conservés ; l'ordre d'insertion legacy (ordre des identifiants) est porté par des `created_at` strictement croissants, parce que les listes des features 03 et 04 trient par date de création puis titre (contrat commun).

Points d'implémentation :
- Les textes legacy contiennent des `\r\n` interprétés par MySQL comme CR LF : la migration insère de vrais CR LF, pas les quatre caractères `\`, `r`, `\`, `n`.
- Les textes contiennent des `$variable` (`$site_url`, `$adid`…) : la migration les passe en paramètres de `addSql()` ou en chaînes PHP entre apostrophes, jamais entre guillemets doubles (l'interpolation PHP les viderait).
- Le modèle n° 4 (`user-lost-pasword-email`) contient l'expression PHP `".ucfirst($username)."`, que seul `eval()` interprétait : la migration la réécrit en `$username` (« Dear $username! »), sans reproduire la capitalisation (E05) ; le reste de son texte est repris à l'identique.
- La lecture par slug ne renvoie jamais `null` : un slug inconnu lève une `NotFoundException` (`static_content_not_found`), que `02_public_page` traduira en 404 (02#E01). Elle ne filtre pas les modèles d'e-mails (lecture publique conservée, 02#E02).

**Fichiers :**
- `src/Entity/StaticContent.php` *(create)* — entité : `id` UUID v4 généré au constructeur, `title` string(50), `slug` string(50), `content` text, `systemKey` string(50) nullable, `createdAt` / `updatedAt` `DateTimeImmutable` via lifecycle callbacks ; contraintes `#[ORM\UniqueConstraint]` `static_content_slug_unique` et `static_content_system_key_unique` ; contraintes de validation de base sur `title` et `slug` (`NotBlank`, `Length(max: 50)`).
- `src/Repository/StaticContentRepository.php` *(create)* — étend `AbstractSearchableRepository` (`src/Repository/AbstractSearchableRepository.php:14`) ; `getFilterMapping()` / `getOrderMapping()` minimaux (`slug`, `createdAt`, `title`) que 03 et 04 enrichiront ; méthodes métier `findOneBySlug(string $slug)` et `findOneBySystemKey(string $systemKey)`.
- `src/Service/StaticContentService.php` *(create)* — `readonly class` ; `getContentBySlug(string $slug): StaticContent` qui lève `NotFoundException('static_content_not_found', ['slug' => …])` si absent, avec log NOTICE.
- `src/Exception/ErrorMessages.php:17-18` — ajoute le code `static_content_not_found` dans le bloc « Not found errors ».
- `migrations/Version<horodatage>.php` *(create)* — migration générée par `doctrine:migrations:diff` (création de la table, contraintes d'unicité) complétée des `INSERT` des 8 contenus, UUID par `gen_random_uuid()`, `created_at` croissants dans l'ordre des identifiants legacy 1 à 8 ; `down()` supprime la table.
- `tests/Integration/StaticContent/StaticContentIntegrationTest.php` *(create)* — tests sur la base de test migrée, rollback par transaction entre tests.

**Fixtures :**
- Base de test créée et migrée (`doctrine:database:create --env=test`, `doctrine:migrations:migrate --env=test`) : les 8 contenus repris par la migration sont la donnée de départ ; aucune fixture `doctrine:fixtures:load` (elle purgerait la table).
- Pour AC-T01-07 et AC-T01-08 : insertion, dans la transaction du test, d'un contenu supplémentaire au slug ou à la clé système déjà pris.

**Acceptance criteria :**
1. `AC-T01-01` — après migration, la table `static_content` contient exactement 8 lignes, chacune avec un `id` UUID valide (src: TR-08)
2. `AC-T01-02` — après migration, les six contenus de slugs `ad-activation-email`, `ad-sending-email`, `user-registration-email`, `user-lost-pasword-email`, `ad-response-email`, `abuse-report` portent un `system_key` égal à leur slug, et les titres legacy (« Ad activation email », « Ad sending email », « Registration email », « Lost password email », « Ad response email », « Abuse report ») (src: 01_content_lookup#E04)
3. `AC-T01-03` — après migration, « Terms of Use » (`terms-of-use`) et « Privacy Policy » (`privacy-policy`) existent avec `system_key` NULL, ce qui montre qu'une clé système NULL n'entre pas en conflit avec une autre (src: 01_content_lookup#E04)
4. `AC-T01-04` — le contenu repris du modèle `abuse-report` vaut exactement `"Abuse report:\r\n\r\n$site_url/ad.php?id=$adid\r\n\r\n$report"` (vrais CR LF, `$` littéraux) (src: delta)
5. `AC-T01-05` — le contenu repris du modèle `user-lost-pasword-email` commence exactement par `Dear $username!\r\n` et ne contient ni `ucfirst` ni guillemet double ; le reste du texte est celui de `db-install.sql:191` (src: 01_content_lookup#E05)
6. `AC-T01-06` — les `created_at` des 8 contenus repris sont strictement croissants dans l'ordre legacy `ad-activation-email`, `ad-sending-email`, `user-registration-email`, `user-lost-pasword-email`, `ad-response-email`, `abuse-report`, `terms-of-use`, `privacy-policy` (src: TR-02)
7. `AC-T01-07` — persister un second contenu de slug `terms-of-use` lève `Doctrine\DBAL\Exception\UniqueConstraintViolationException`, et la table garde un seul contenu à ce slug (src: 01_content_lookup#E01)
8. `AC-T01-08` — persister un contenu de `system_key` `abuse-report` sous un autre slug lève `UniqueConstraintViolationException` (src: 01_content_lookup#E04)
9. `AC-T01-09` — `StaticContentService::getContentBySlug('privacy-policy')` retourne l'entité de titre « Privacy Policy » dont le contenu commence par `<h3>Privacy Policy</h3>` (src: delta)
10. `AC-T01-10` — `StaticContentService::getContentBySlug('abuse-report')` retourne le modèle d'e-mail : la lecture par slug ne filtre pas les modèles (src: 02_public_page#E02)
11. `AC-T01-11` — `StaticContentService::getContentBySlug('inconnu')` lève `NotFoundException` de code `static_content_not_found` avec `details.slug = 'inconnu'`, au lieu de rendre un texte vide (src: 02_public_page#E01)

**Règles applicables :** `BACK-STD-01`, `BACK-STD-02`, `BACK-STD-10`, `BACK-STD-13`, `BACK-STD-15`, `BACK-ARC-04`, `BACK-ARC-05`, `BACK-ENT-01`, `BACK-ENT-06`, `BACK-ENT-08`, `BACK-ENT-09`, `BACK-ENT-12`, `BACK-ENT-14`, `BACK-ENT-17`, `BACK-ENT-20`, `BACK-REP-02`, `BACK-REP-08`, `BACK-REP-12`, `BACK-DB-01`, `BACK-SVC-01`, `BACK-SVC-05`, `BACK-SVC-16`, `BACK-EXC-03`, `BACK-EXC-11`, `BACK-EXC-19`, `BACK-LOG-01`, `BACK-LOG-02`, `BACK-LOG-06`, `BACK-TST-02`, `BACK-TST-05`, `BACK-TST-06`, `BACK-TST-10`, `BACK-TST-11`, `BACK-MOC-19`, `BACK-GEN-11`

### T02 — Créer `EmailTemplateRenderer` : rendu des modèles d'e-mails par clé système, sans évaluation de code

**Cible :** back
**Type de test :** unit, integration

**Description :**
Prérequis : T01. Remplace le couple `StaticContent::get_content($slug)` + `eval("\$message = \"$message\";")` des modules appelants (R16, `main.md §06_mailing`) par `App\Service\EmailTemplateRenderer`. `render(string $systemKey, array $variables): string` lit le modèle par sa **clé système** (E04 : un renommage du slug ne casse plus l'e-mail, contrairement à D4) via `StaticContentRepository::findOneBySystemKey()`, puis remplace chaque variable nommée `$nom` du texte par la valeur fournie, **par substitution simple et en un seul passage** (E02) : aucune expression n'est évaluée, une valeur insérée n'est jamais re-substituée, et une variable reconnue est un jeton `$` suivi du nom le plus long possible (`$site_url` et `$site_title` ne sont pas confondus avec un hypothétique `$site`). Une variable du texte non fournie reste écrite telle quelle (substitution simple : rien n'est inventé). Un modèle introuvable n'envoie plus un e-mail vide (E03) : le renderer journalise une erreur (message statique, clé dans le contexte) puis lève une `InternalException` de code `email_template_not_found` — erreur système, pas une ressource demandée par le client. Les six clés système sont exposées en constantes publiques du renderer pour les modules appelants.

**Fichiers :**
- `src/Service/EmailTemplateRenderer.php` *(create)* — `readonly class` ; constantes `AD_ACTIVATION_EMAIL`, `AD_SENDING_EMAIL`, `USER_REGISTRATION_EMAIL`, `USER_LOST_PASSWORD_EMAIL` (valeur `user-lost-pasword-email`, orthographe legacy conservée), `AD_RESPONSE_EMAIL`, `ABUSE_REPORT` ; `render()` : lecture par clé système, substitution par jetons en un passage, journalisation et exception si absent ; dépendances `StaticContentRepository` et `LoggerInterface`.
- `src/Exception/ErrorMessages.php:34-37` — ajoute le code `email_template_not_found` dans le bloc « Internal errors ».
- `tests/Unit/Service/EmailTemplateRendererTest.php` *(create)* — substitution, non-évaluation, cas d'absence, avec repository en stub et logger en mock.
- `tests/Integration/StaticContent/EmailTemplateRendererIntegrationTest.php` *(create)* — rendu des modèles réellement repris par la migration de T01.

**Schémas :**
- Contrat exposé aux modules appelants : `EmailTemplateRenderer::render(string $systemKey, array<string, string|int> $variables): string` — clés de `$variables` sans le `$` (`['adid' => '42', 'report' => '…']`) ; retour : texte du modèle substitué ; erreur : `App\Exception\InternalException`, `getErrorCode() = 'email_template_not_found'`, `getDetails() = ['system_key' => <clé>]`, HTTP 500 si elle remonte jusqu'au `ExceptionSubscriber`.

**Fixtures :**
- Unitaire : stub de `StaticContentRepository::findOneBySystemKey()` retournant un `StaticContent` au contenu choisi par le test, ou `null`.
- Intégration : base de test migrée par T01 ; pour AC-T02-08, modification dans la transaction du test du slug du modèle `abuse-report` en `abuse-report-renamed`.

**Acceptance criteria :**
1. `AC-T02-01` — `render('abuse-report', ['site_url' => 'https://ex.test', 'adid' => '42', 'report' => 'Spam'])` sur le modèle repris retourne exactement `"Abuse report:\r\n\r\nhttps://ex.test/ad.php?id=42\r\n\r\nSpam"` (src: 01_content_lookup#E02)
2. `AC-T02-02` — sur un modèle `"$site_url - $site_title"`, `render(…, ['site_url' => 'U', 'site_title' => 'T'])` retourne `"U - T"` : des noms de variables qui partagent un préfixe ne se remplacent pas l'un l'autre (src: 01_content_lookup#E02)
3. `AC-T02-03` — sur un modèle `"$response"`, une valeur `response = '$report {${phpinfo()}}'` avec `report = 'X'` également fourni donne exactement `'$report {${phpinfo()}}'` : la valeur insérée n'est ni re-substituée ni évaluée (src: 01_content_lookup#E02)
4. `AC-T02-04` — un modèle contenant `{${system('id')}}` et `".strtoupper($username)."` est rendu avec ces expressions en texte littéral (seul `$username` y est remplacé) et aucune fonction n'est appelée (src: 01_content_lookup#E02)
5. `AC-T02-05` — `render('user-lost-pasword-email', ['username' => 'alice', 'password' => 'p', 'site_title' => 'S', 'site_url' => 'U'])` sur le modèle repris retourne un texte qui commence par `Dear alice!` et ne contient plus aucune expression PHP (ni `ucfirst`, ni `".`) (src: 01_content_lookup#E05)
6. `AC-T02-06` — une variable présente dans le texte mais absente de `$variables` (`$code`) reste écrite `$code` dans le résultat (src: 01_content_lookup#E02)
7. `AC-T02-07` — `render('inconnu', [])` lève `InternalException` de code `email_template_not_found` avec `details.system_key = 'inconnu'`, et le logger reçoit un appel `error` de message statique avec `system_key` dans son contexte ; aucun texte vide n'est retourné (src: 01_content_lookup#E03)
8. `AC-T02-08` — après renommage du slug du modèle `abuse-report` en `abuse-report-renamed`, `render('abuse-report', […])` retourne toujours le texte du modèle : la lecture se fait par clé système, pas par slug (src: 01_content_lookup#E04)
9. `AC-T02-09` — chacune des six constantes du renderer désigne un modèle repris : `render(<constante>, [])` ne lève pas d'exception pour les six (src: 01_content_lookup#E04)

**Règles applicables :** `BACK-STD-01`, `BACK-STD-03`, `BACK-STD-10`, `BACK-STD-11`, `BACK-STD-15`, `BACK-ARC-07`, `BACK-SVC-01`, `BACK-SVC-03`, `BACK-SVC-13`, `BACK-SVC-17`, `BACK-EXC-03`, `BACK-EXC-13`, `BACK-EXC-17`, `BACK-EXC-19`, `BACK-EXC-20`, `BACK-LOG-01`, `BACK-LOG-02`, `BACK-LOG-04`, `BACK-LOG-15`, `BACK-LOG-21`, `BACK-TST-01`, `BACK-TST-02`, `BACK-TST-05`, `BACK-TST-06`, `BACK-TST-07`, `BACK-TST-11`, `BACK-TST-15`, `BACK-TDD-01`, `BACK-TDD-12`, `BACK-MOC-03`, `BACK-MOC-06`, `BACK-MOC-09`, `BACK-MOC-16`
