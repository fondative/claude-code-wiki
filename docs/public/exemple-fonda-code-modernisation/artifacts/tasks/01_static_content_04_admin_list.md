# Tasks — Contenus statiques et modèles d'e-mails / 04_admin_list

**Mode :** migration
**Source :** artifacts/migrations/01_static_content.md
**Source section hash :** sha256:4cc7ce68b87eec6486f11c395a665650adac718c7a0854686e7329f5c6a068e2
**Date :** 2026-11-24
**Cibles :** back, front
**Interface :** reproduire — charte cible (TR-05) — références : artifacts/ui/01_static_content/04_admin_list/
**Guide back :** guides/back (index présent, versions `*.short.md`) — code-standards (BACK-STD, `*`), architecture (BACK-ARC, `*`), request-lifecycle (BACK-RLC, endpoint), create-controller (BACK-CTL, controller), create-dto (BACK-DTO, dto), create-entity (BACK-ENT, entity), create-repository (BACK-REP, repository), create-mapper (BACK-MAP, entity/service), create-service (BACK-SVC, service), exception-handling (BACK-EXC, `*`), logging (BACK-LOG, service), jwt-auth (BACK-AUTH, auth/security — version complète `jwt-auth.md` lue pour `security.yaml`), database-setup (BACK-DB, db/migration), api-reference (BACK-API, endpoint), testing (BACK-TST, test-*), tdd-conventions (BACK-TDD, test-*), mocking-strategies (BACK-MOC, test-unit), debugging (BACK-DBG, test-*), getting-started (BACK-GEN, `*`)
**Guide front :** guides/front (index présent, versions `*.short.md`) — code-standards (FRONT-STD, `*`), code-documentation (FRONT-DOC, `*`), architecture (FRONT-ARC, `*`), features (FRONT-FEA, component/layout/page), routing (FRONT-RTE, page/route), state-management (FRONT-STA, store/hook), api-integration (FRONT-API, api-client), authentication (FRONT-AUTH, auth/store/hook), styling (FRONT-STY, style/component), testing (FRONT-TST, test-*), tdd-conventions (FRONT-TDD, test-*), mocking-strategies (FRONT-MOC, test-*), getting-started (FRONT-GEN, `*`)

**Prérequis :** feature `01_content_lookup` livrée (entité `StaticContent` avec `systemKey`, `StaticContentRepository`, `StaticContentService`, migration des données) ; `02_public_page` et `03_footer_links` livrées avant, dans l'ordre du contrat (endpoints publics `GET /api/pages/{slug}` et `GET /api/pages`, fixture `StaticContentFixtures` créée par 02 : 6 modèles + 2 pages, réutilisée ici sans être redéfinie).

**Décisions tracées :**
- Socle d'authentification porté par ce plan (décision utilisateur du 2026-11-24, TR-03, puce « Socle d'authentification » du Mapping cible).
- État `admin-contenus/vide` : retiré d'`index.json` le 2026-11-25 (rangé sous `etats_retires`, recode 1.16 n'admet plus d'état « non atteint ») (inatteignable sur le legacy, les modèles ne se suppriment pas). Décision utilisateur du 2026-11-24 : planifié **sans AC visuel**, par un AC fonctionnel (« No records. » quand la liste est vide, R9 / RA-04_admin_list-04).
- `04_admin_list#E01` (fil d'Ariane vers une adresse inexistante, D10) : décision `Reproduire`, recommandation « Sans objet (TR-06) ». Le fil d'Ariane est refait par le layout d'administration (TR-06) et mène à la liste ; le lien mort n'est **pas** caractérisé (RA-04_admin_list-06 est « à confirmer », il n'est pas figé).
- Le bouton Delete et sa confirmation appartiennent à `05_admin_delete` : ce plan livre la colonne Operations avec Edit et l'**emplacement** des actions de ligne, réservé aux contenus qui ne sont pas des modèles (R7). Les AC visuels « écran entier » de ce plan excluent donc le lien Delete.
- Budget des lectures non bornées : aucun budget chiffré dans les guides (BACK-TST-20 et FRONT-TST-20 ne fixent que des durées de suites). Valeurs **validées par l'utilisateur le 2026-11-24** : 10 000 contenus, réponse sous 500 ms, nombre de requêtes SQL constant (≤ 3).
- Accès : `GET /api/pages` et `GET /api/pages/{slug}` restent publics (firewall `api_public` + `PUBLIC_ACCESS`, AC-T01-10) ; seul `^/api/admin` exige `ROLE_ADMIN` ; `GET /api/me` exige un jeton valide, quel que soit le rôle.
- Points d'extension pour 05 à 07 : contrôleur back `src/Controller/AdminStaticContentController.php` (T02, recevra `delete`, `create`, `show`, `update`) ; tableau front `src/features/static-content/admin-static-content-table.tsx` (T05, prop `rowActions` où 05 place Delete) ; menu `src/components/layout/admin-menu.ts` (T04/T05).
- Ordre de la liste : identifiants UUID (TR-08) → « ordre par identifiant » (R9) transposé en ordre de création puis titre, comme le contrat le fixe pour 03.

## Back

### T01 — Créer le socle d'authentification JWT : `POST /api/login` et `GET /api/me`

**Cible :** back
**Type de test :** unit, integration
**Dépend de :** aucune (de-risk : premier usage du `JwtAuthenticator` et du firewall réel)

**Description :** La cible n'a qu'un provider mémoire (`config/packages/security.yaml:7-8`) et un `JwtAuthenticator` qui référence un `UserRepository` inexistant (`src/Security/JwtAuthenticator.php:5,23,67`). Cette tâche livre le socle minimal décidé (TR-03, `main.md §05_session_auth`) : entité `User` (e-mail identifiant, mot de passe haché, rôles), connexion qui délivre le JWT, lecture de l'utilisateur courant, firewalls de BACK-AUTH-08, compte administrateur de départ en fixture à partir de variables d'environnement. Les endpoints publics des features 02/03 restent hors authentification. Le module `10_users` étendra ce socle (inscription, profil, reprise des comptes legacy).

**Fichiers :**
- `src/Entity/User.php` *(create)* — entité `user` : `id` UUID, `email` unique, `password` haché, `roles` ; implémente `UserInterface` et `PasswordAuthenticatedUserInterface`, `getRoles()` préfixe `ROLE_` et ajoute `ROLE_USER` ; mot de passe hors de tout groupe de sérialisation.
- `src/Repository/UserRepository.php` *(create)* — étend `AbstractSearchableRepository`, implémente `PasswordUpgraderInterface`, `findByEmail()`, `emailExists()`.
- `migrations/Version<horodatage>.php` *(create)* — création de la table `user` et de son index unique sur `email`.
- `src/Dto/Auth/LoginDto.php` *(create)* — corps de `POST /api/login` (`email`, `password`).
- `src/Service/UserService.php` *(create)* — `login()` : recherche par e-mail, vérification du hash, `AuthenticationException('invalid_credentials')` sinon, génération du jeton via `JwtService::generateToken()` ; journalise la tentative, l'échec et le succès.
- `src/Controller/AuthController.php` *(create)* — actions `login` (`POST /api/login`) et `me` (`GET /api/me`, `$this->getUser()`), réponses par `ControllerHelper`.
- `src/Security/JwtAuthenticator.php:19,84-95` — devient aussi point d'entrée (`AuthenticationEntryPointInterface::start()`) : 401 au format d'erreur du guide quand aucun jeton n'est fourni ; `onAuthenticationFailure()` répond au même format (aujourd'hui `{ message }` seul).
- `src/Service/JwtService.php:35-49` — réutilisé tel quel (`jti` = e-mail).
- `src/Exception/ErrorMessages.php:8-12` — ajout du code `invalid_credentials`.
- `config/packages/security.yaml:7-28` — provider `entity` (`App\Entity\User`, propriété `email`) à la place de `users_in_memory` ; firewalls `api_public` (`^/api/(login|pages)`, `security: false`) et `api` (`^/api`, stateless, `JwtAuthenticator`, point d'entrée) ; `access_control` : `^/api/(login|pages)` en `PUBLIC_ACCESS`, `^/api` en `IS_AUTHENTICATED_FULLY`.
- `src/DataFixtures/UserFixtures.php` *(create)* — administrateur de départ (`roles: ['admin']`) dont l'e-mail et le mot de passe viennent de `ADMIN_EMAIL` / `ADMIN_PASSWORD` ; échoue explicitement si l'une manque.
- `config/services.yaml:22-28` — liaison des variables `ADMIN_EMAIL` / `ADMIN_PASSWORD` vers `UserFixtures`.
- `.env` — déclaration vide de `ADMIN_EMAIL` / `ADMIN_PASSWORD` (aucune valeur commitée) ; `.env.test` — valeurs propres au test.
- `tests/Unit/Entity/UserTest.php` *(create)*, `tests/Functional/AuthControllerTest.php` *(create)*.

**Schémas :**
- `POST /api/login` — request `{ "email": string (requis, e-mail), "password": string (requis) }`.
  - 200 `{ "accessToken": string }` (JWT HS256, `jti` = e-mail, `exp` = `JWT_TOKEN_TTL`).
  - 401 `{ "type": "authentication_error", "code": "invalid_credentials", "message": string }` — même réponse pour e-mail inconnu et mot de passe faux.
  - 422 `{ "type": "validation_error", "code": "invalid_request_data", "message", "details": { "violations": [{ "parameter", "message" }] } }`.
- `GET /api/me` — header `Authorization: Bearer <jwt>`.
  - 200 `{ "id": uuid, "email": string, "roles": string[] }` (pas de `password`).
  - 401 sans jeton `{ "type": "authentication_error", "code": "authentication_required", "message" }` ; jeton invalide ou expiré : `code: "invalid_jwt_token"`.

**Fixtures :** `UserFixtures` (administrateur `ROLE_ADMIN` d'après `.env.test`) ; dans le test, un membre `ROLE_USER` créé dans `setUp()` ; un jeton expiré généré par un `JwtService` de TTL négatif ; `StaticContentFixtures` (de 02) pour la non-régression publique.

**Acceptance criteria :**
1. `AC-T01-01` — `POST /api/login` avec les identifiants de l'administrateur de la fixture retourne 200 et un `accessToken` dont le claim `jti` vaut son e-mail (src: TR-03)
2. `AC-T01-02` — `POST /api/login` avec un mot de passe faux, puis avec un e-mail inconnu, retourne 401 `{ type: "authentication_error", code: "invalid_credentials" }`, corps identiques (src: TR-03)
3. `AC-T01-03` — `POST /api/login` sans `email` ou sans `password` retourne 422 avec une violation sur le champ manquant (src: TR-04)
4. `AC-T01-04` — `GET /api/me` avec le jeton de l'administrateur retourne 200 `{ id, email, roles }`, `roles` contient `ROLE_ADMIN` et `ROLE_USER`, aucune clé `password` (src: TR-03)
5. `AC-T01-05` — `GET /api/me` sans en-tête `Authorization` retourne 401 `{ type: "authentication_error", code: "authentication_required" }` (src: TR-04)
6. `AC-T01-06` — `GET /api/me` avec un jeton expiré ou de signature invalide retourne 401 `code: "invalid_jwt_token"` (src: TR-03)
7. `AC-T01-07` — le mot de passe stocké de l'administrateur de la fixture n'est pas égal à sa valeur en clair et se vérifie par le hasher (src: main.md §05_session_auth)
8. `AC-T01-08` — le chargement de `UserFixtures` sans `ADMIN_EMAIL` ou sans `ADMIN_PASSWORD` échoue avec une erreur qui nomme la variable manquante (src: delta — socle, « identifiants par variables d'environnement »)
9. `AC-T01-09` — `User::getRoles()` d'un utilisateur de rôles `['admin']` retourne `ROLE_ADMIN` et `ROLE_USER` sans doublon (src: TR-03)
10. `AC-T01-10` — non-régression : `GET /api/pages` et `GET /api/pages/terms-of-use` répondent 200 sans jeton **et** avec un jeton expiré (src: main.md — Droits d'accès par module)

**Règles applicables :** `BACK-AUTH-01`, `BACK-AUTH-02`, `BACK-AUTH-03`, `BACK-AUTH-04`, `BACK-AUTH-05`, `BACK-AUTH-06`, `BACK-AUTH-07`, `BACK-AUTH-08`, `BACK-AUTH-10`, `BACK-ENT-05`, `BACK-ENT-08`, `BACK-ENT-12`, `BACK-ENT-17`, `BACK-REP-02`, `BACK-REP-10`, `BACK-DTO-03`, `BACK-DTO-06`, `BACK-DTO-14`, `BACK-SVC-01`, `BACK-SVC-16`, `BACK-CTL-02`, `BACK-CTL-09`, `BACK-CTL-10`, `BACK-CTL-17`, `BACK-EXC-03`, `BACK-EXC-06`, `BACK-EXC-14`, `BACK-EXC-18`, `BACK-EXC-19`, `BACK-API-06`, `BACK-API-08`, `BACK-LOG-09`, `BACK-LOG-21`, `BACK-DB-01`, `BACK-DB-02`, `BACK-DB-03`, `BACK-STD-10`, `BACK-STD-11`, `BACK-TST-01`, `BACK-TST-03`, `BACK-TST-06`, `BACK-TST-10`, `BACK-TST-12`

### T02 — Créer l'endpoint `GET /api/admin/static-contents` réservé à `ROLE_ADMIN`

**Cible :** back
**Type de test :** integration
**Dépend de :** T01

**Description :** Action d'administration listée et paginée (TR-01, TR-07) : 10 contenus par page, ordre de création puis titre, indicateur `isEmailTemplate` par ligne qui sert d'indicateur « supprimable » (R7 via `01_content_lookup#E04`). Pose l'`access_control` `^/api/admin` → `ROLE_ADMIN` et la réponse 403 au format du guide (TR-03, TR-04), qui servira aussi aux endpoints de 05 à 07.

**Fichiers :**
- `src/Controller/AdminStaticContentController.php` *(create)* — action `search` sur `GET /api/admin/static-contents`, `SearchDto` en entrée, `okCollectionResponse()` en sortie (`src/Helper/ControllerHelper.php:61-78`).
- `src/Service/StaticContentService.php` — méthode de recherche d'administration : délègue à `findWithCriteria()` (`src/Repository/AbstractSearchableRepository.php:41-62`) avec l'ordre par défaut `createdAt` puis `title` quand aucun `orderBy` n'est fourni.
- `src/Repository/StaticContentRepository.php` — tris `createdAt` et `title` dans `getOrderMapping()` (s'ils manquent après 01/03).
- `src/Entity/StaticContent.php` — `isEmailTemplate()` (vrai quand `systemKey` n'est pas nul) exposé à la sérialisation de la liste ; index sur `createdAt`.
- `migrations/Version<horodatage>.php` *(create, si l'index manque)* — index `createdAt`.
- `src/Security/AccessDeniedHandler.php` *(create)* — 403 `{ type: "forbidden", code: "access_denied", message }` pour un utilisateur authentifié sans le rôle.
- `config/packages/security.yaml` — `access_control` `^/api/admin` → `ROLE_ADMIN` **avant** la règle `^/api` ; `access_denied_handler` du firewall `api`.
- `tests/Functional/AdminStaticContentControllerTest.php` *(create)* — cas nominaux, accès et budget (le cas budget est lent, marqué `#[Group('slow')]`).

**Schémas :**
- `GET /api/admin/static-contents?page={page}&limit={limit}` — `page` entier ≥ 1, défaut 1 ; `limit` défaut 10 (`src/Dto/SearchDto.php:9`).
  - 200 `{ "data": [{ "id": uuid, "title": string, "slug": string, "isEmailTemplate": boolean }], "meta": { "page": int, "count": int, "total": int } }` — `content` non renvoyé.
  - 401 `{ type: "authentication_error", code: "authentication_required" | "invalid_jwt_token" }`.
  - 403 `{ type: "forbidden", code: "access_denied", message }`.

**Fixtures :** `UserFixtures` (administrateur) + membre `ROLE_USER` créé dans `setUp()` ; `StaticContentFixtures` de 02 (6 modèles + 2 pages), complétée dans le test par 3 contenus de `createdAt` croissants (total 11) ; fixture de volume : 10 000 contenus insérés en masse (DBAL) dans le seul test de budget.

**Acceptance criteria :**
1. `AC-T02-01` — avec le jeton administrateur et 11 contenus, `GET /api/admin/static-contents` retourne 200, 10 éléments, `meta = { page: 1, count: 10, total: 11 }` (src: R9)
2. `AC-T02-02` — `GET /api/admin/static-contents?page=2` retourne le 11ᵉ contenu seul, `meta.count = 1` (src: TR-07)
3. `AC-T02-03` — les éléments sont triés par `createdAt` croissant puis `title` croissant (src: R9, TR-08)
4. `AC-T02-04` — chaque élément porte exactement `id`, `title`, `slug`, `isEmailTemplate` ; `isEmailTemplate` vaut `true` pour les 6 modèles et `false` pour « Terms of Use » et « Privacy Policy » (src: R7, 01_content_lookup#E04)
5. `AC-T02-05` — sans jeton, la réponse est 401 `{ type: "authentication_error", code: "authentication_required" }` (src: TR-03, RA-04_admin_list-05)
6. `AC-T02-06` — avec le jeton d'un membre `ROLE_USER`, la réponse est 403 `{ type: "forbidden", code: "access_denied" }` (src: TR-03, RA-04_admin_list-05)
7. `AC-T02-07` — table vide : 200 `{ data: [], meta: { page: 1, count: 0, total: 0 } }` (src: R9)
8. `AC-T02-08` — budget : avec 10 000 contenus, `GET /api/admin/static-contents?page=500` répond en moins de 500 ms avec 10 éléments, et le nombre de requêtes SQL exécutées (≤ 3) est identique à celui d'une table de 11 contenus (src: budget)

**Règles applicables :** `BACK-CTL-01`, `BACK-CTL-02`, `BACK-CTL-04`, `BACK-CTL-08`, `BACK-CTL-09`, `BACK-CTL-10`, `BACK-CTL-11`, `BACK-CTL-13`, `BACK-CTL-17`, `BACK-DTO-02`, `BACK-SVC-08`, `BACK-REP-01`, `BACK-REP-06`, `BACK-ENT-05`, `BACK-ENT-13`, `BACK-API-04`, `BACK-API-06`, `BACK-API-08`, `BACK-API-09`, `BACK-AUTH-08`, `BACK-EXC-10`, `BACK-EXC-14`, `BACK-RLC-08`, `BACK-STD-02`, `BACK-STD-17`, `BACK-TST-03`, `BACK-TST-06`, `BACK-TST-12`, `BACK-TST-20`

## Front

### T03 — Créer la connexion : store d'authentification, API d'auth et page `/login`

**Cible :** front
**Type de test :** unit, component, integration
**Dépend de :** T01

**Description :** Côté front, le jeton est aujourd'hui lu sous la clé `auth-token` de `localStorage` (`src/lib/api-client.ts:79`) et effacé à la main sur 401 (`src/lib/api-client.ts:91-103`), sans store ni page de connexion. Cette tâche livre le store persistant, `authApi` (`POST /api/login`, `GET /api/me`), le hook `useLogin` et la page `/login` (formulaire e-mail + mot de passe, textes d'erreur legacy de `admin/index.php:22-35`). Après connexion, l'administrateur arrive sur `/admin` (legacy : retour à `admin/index.php`).

**Fichiers :**
- `src/stores/auth-store.ts` *(create)* — store Zustand persisté : `token`, `user`, `isAuthenticated`, `login()`, `logout()`, `getToken()`, `clearToken()`.
- `src/types/auth.ts` *(create)* — schéma zod du formulaire (messages legacy) et de l'utilisateur courant `{ id, email, roles }`.
- `src/api/auth.ts` *(create)* — `authApi.login()` (`skipAuth`) et `authApi.me()`.
- `src/hooks/use-auth.ts` *(create)* — `useLogin()` (login → `me()` → store → navigation `/admin`), `useLogout()`, `useCurrentUser()` et clés de requête.
- `src/lib/api-client.ts:75-103` — l'intercepteur de requête lit le jeton dans le store ; l'intercepteur 401 appelle `logout()` du store et redirige vers `/login` hors de `/login`.
- `src/features/auth/login-form.tsx` *(create)* — formulaire react-hook-form + zod, erreurs de champ et erreur d'identifiants dans une liste au-dessus du formulaire.
- `src/app/routes/login.tsx` *(create)* — page `LoginPage`, mise en page centrée.
- `src/app/router.tsx:7-22` — route `/login` en import direct, hors `AppLayout`.
- `tests/unit/stores/auth-store.test.ts`, `tests/integration/auth/login-page.test.tsx` *(create)* ; `tests/mocks/handlers.ts` — handlers MSW de `POST /api/login` et `GET /api/me`.

**Fixtures :** handlers MSW : `POST /api/login` → 200 `{ accessToken: "jwt-admin" }` pour `admin@example.test` / `secret`, 401 `invalid_credentials` sinon ; `GET /api/me` → 200 `{ id, email, roles: ["ROLE_ADMIN","ROLE_USER"] }` ; store remis à zéro par `setState` dans `beforeEach`.

**Acceptance criteria :**
1. `AC-T03-01` — soumettre le formulaire vide affiche « Please enter your username or email. » et « Please enter your password. » sans appel à `POST /api/login` (src: admin/index.php:22-30)
2. `AC-T03-02` — identifiants valides : `POST /api/login` est appelé avec `{ email, password }`, le store contient le jeton et l'utilisateur renvoyé par `GET /api/me`, et la page navigue vers `/admin` (src: TR-03)
3. `AC-T03-03` — réponse 401 `invalid_credentials` : « Incorrect username or password. » s'affiche, l'URL reste `/login`, le store reste vide (src: admin/index.php:33-35, TR-04)
4. `AC-T03-04` — une requête de `apiClient` faite avec un jeton dans le store porte `Authorization: Bearer <jeton>` ; une requête `skipAuth` ne le porte pas (src: TR-03)
5. `AC-T03-05` — une réponse 401 sur une requête authentifiée hors `/login` vide le store (jeton et utilisateur) et redirige vers `/login` (src: TR-03)
6. `AC-T03-06` — le jeton survit à un rechargement : un store recréé depuis le stockage persistant expose le même `getToken()` (src: TR-03)

**Règles applicables :** `FRONT-AUTH-01`, `FRONT-AUTH-02`, `FRONT-AUTH-03`, `FRONT-AUTH-04`, `FRONT-AUTH-06`, `FRONT-AUTH-07`, `FRONT-API-01`, `FRONT-API-02`, `FRONT-API-07`, `FRONT-API-12`, `FRONT-FEA-03`, `FRONT-FEA-06`, `FRONT-STA-02`, `FRONT-STD-01`, `FRONT-STD-13`, `FRONT-STD-15`, `FRONT-RTE-04`, `FRONT-RTE-06`, `FRONT-RTE-10`, `FRONT-STY-01`, `FRONT-STY-05`, `FRONT-DOC-13`, `FRONT-DOC-16`, `FRONT-TST-09`, `FRONT-TST-10`, `FRONT-TST-11`, `FRONT-TST-13`, `FRONT-TST-16`, `FRONT-MOC-07`, `FRONT-MOC-08`

### T04 — Protéger la section `/admin` par `ROLE_ADMIN` et créer l'`AdminLayout`

**Cible :** front
**Type de test :** component, integration
**Dépend de :** T01, T03

**Description :** Section d'administration de la SPA (TR-01, TR-06) : un loader sur la route parente `/admin` vérifie le jeton et le rôle `ROLE_ADMIN` via `GET /api/me` et renvoie vers `/login` sinon (R15 transposé par TR-03) ; l'`AdminLayout` reprend la structure legacy (`admin/page-header.php:27-49`, `admin/page-left.php`) : titre « Classified Ad Admin », « Welcome: <e-mail> | Logout », fil d'Ariane avec le lien d'accueil, menu latéral, zone de contenu. L'accueil `/admin` est vide, comme `admin/index.php:92-96`.

**Fichiers :**
- `src/app/routes/auth-loader.ts` *(create)* — `adminLoader` : sans jeton → redirection `/login` ; `authApi.me()` via le cache de requêtes ; rôle `ROLE_ADMIN` absent ou 401 → redirection `/login`.
- `src/components/layout/admin-layout.tsx` *(create)* — en-tête, fil d'Ariane (composant `breadcrumb` du design system), menu latéral alimenté par la configuration du menu, `Outlet`.
- `src/components/layout/admin-menu.ts` *(create)* — configuration des groupes et entrées du menu et des libellés de fil d'Ariane (vide à ce stade, complétée par T05).
- `src/features/auth/admin-user-menu.tsx` *(create)* — « Welcome: <e-mail> » et « Logout » (via `useLogout()`).
- `src/app/routes/admin/index.tsx` *(create)* — accueil d'administration vide.
- `src/app/router.tsx:7-22` — route `/admin` (loader `adminLoader`, `AdminLayout`, enfant index).
- `tests/integration/admin/admin-section.test.tsx` *(create)*.

**Fixtures :** handlers MSW de T03 ; variante `GET /api/me` → `roles: ["ROLE_USER"]` (membre) et → 401.

**Acceptance criteria :**
1. `AC-T04-01` — sans jeton, ouvrir `/admin` redirige vers `/login` sans appeler `GET /api/me` (src: RA-04_admin_list-05, TR-03)
2. `AC-T04-02` — avec le jeton d'un membre (`ROLE_USER` seul), ouvrir `/admin` redirige vers `/login` (src: RA-04_admin_list-05, R15)
3. `AC-T04-03` — avec un jeton refusé (`GET /api/me` → 401), ouvrir `/admin` vide le store et redirige vers `/login` (src: TR-03)
4. `AC-T04-04` — avec le jeton administrateur, `/admin` affiche « Classified Ad Admin », « Welcome: admin@example.test », un lien « Logout » et le lien d'accueil du fil d'Ariane (src: TR-06)
5. `AC-T04-05` — cliquer « Logout » vide le store et le cache de requêtes, puis navigue vers `/login` ; rouvrir `/admin` redirige vers `/login` (src: TR-03)

**Règles applicables :** `FRONT-AUTH-05`, `FRONT-RTE-03`, `FRONT-RTE-08`, `FRONT-RTE-11`, `FRONT-RTE-04`, `FRONT-ARC-07`, `FRONT-FEA-05`, `FRONT-STA-07`, `FRONT-STD-13`, `FRONT-STY-01`, `FRONT-STY-04`, `FRONT-STY-06`, `FRONT-STY-09`, `FRONT-TST-11`, `FRONT-TST-16`, `FRONT-MOC-04`

### T05 — Créer la page `/admin/static-contents` : liste paginée des contenus

**Cible :** front
**Type de test :** unit, component, integration, visual
**Dépend de :** T02, T04

**Description :** Écran `admin-contenus` (TR-01, TR-07) : tableau Id / Title / Slug / Operations (composant `table` du design system), 10 lignes par page, pagination au-dessus et au-dessous du tableau quand il y a plus de 10 contenus, fenêtre glissante de 2 pages de part et d'autre de la page courante (`admin/static-content-list.php:28,44,82`), « No records. » si la liste est vide. Chaque ligne porte « Edit » vers `/admin/static-contents/{id}/edit` (route de 07) ; l'emplacement des autres actions n'est rendu que pour les contenus qui ne sont pas des modèles d'e-mails — `05_admin_delete` y placera Delete. Ajoute l'entrée de menu « Static Content › List » et le fil d'Ariane « Static Content › Content list », dont les deux liens mènent à la liste (04#E01, TR-06). Cette tâche construit toutes les parties de l'écran et en porte l'écran entier.

**Fichiers :**
- `src/types/static-content.ts` — schéma zod d'une ligne d'administration `{ id, title, slug, isEmailTemplate }` et de la réponse paginée.
- `src/api/static-contents.ts` — `adminStaticContentApi.getAll({ page, limit: 10 })` sur `GET /api/admin/static-contents`.
- `src/hooks/use-static-contents.ts` — clé `staticContentKeys.adminList(page)` et `useAdminStaticContents(page)` (données précédentes conservées pendant le changement de page).
- `src/lib/pagination.ts` *(create)* — calcul de la fenêtre de pages (page courante ± 2, bornée à `[1, dernière]`).
- `src/components/ui/pagination.tsx` *(create, composant shadcn)* — pagination du design system.
- `src/features/static-content/admin-static-content-table.tsx` *(create)* — tableau, ligne « No records. », cellule Operations (Edit + emplacement `rowActions` appelé seulement si `isEmailTemplate` est faux).
- `src/features/static-content/admin-static-content-pagination.tsx` *(create)* — liens de page, « « » / « » », page courante non cliquable ; lien vers `?page=<n>`.
- `src/app/routes/admin/static-contents/index.tsx` *(create)* — page avec `loader` de préchargement, page lue par `useSearchParams`, pagination en haut (si total > 10) et en bas.
- `src/app/router.tsx` — route enfant `static-contents` de `/admin` (chargement différé).
- `src/components/layout/admin-menu.ts` — groupe « Static Content », entrée « List », libellé « Content list ».
- `tests/unit/lib/pagination.test.ts`, `tests/integration/admin/static-content-list.test.tsx` *(create)* ; `tests/mocks/handlers.ts` — handler `GET /api/admin/static-contents`.

**Fixtures :** handler MSW `GET /api/admin/static-contents` : jeu de la référence, 11 contenus (les 6 modèles `isEmailTemplate: true` dans l'ordre legacy, « Terms of Use », « Privacy Policy » et 3 contenus de scénario), `limit` 10 ; variante vide (`total: 0`) ; variante volume `meta.total = 10 000` qui génère la page demandée à la volée. Visuel : même jeu servi au front lancé, administrateur connecté, viewport 1280×900, comparaison sur la zone de contenu.

**Acceptance criteria :**
1. `AC-T05-01` — la page affiche un tableau aux en-têtes « Id », « Title », « Slug », « Operations » et une ligne par contenu de la page, dans l'ordre de l'API (src: R9, RA-04_admin_list-01)
2. `AC-T05-02` — chaque ligne porte un lien « Edit » vers `/admin/static-contents/{id}/edit` (src: RA-04_admin_list-02)
3. `AC-T05-03` — l'emplacement `rowActions` est rendu pour « Terms of Use » et « Privacy Policy » et jamais pour les 6 modèles d'e-mails (src: R7, RA-04_admin_list-02, 01_content_lookup#E04)
4. `AC-T05-04` — liste vide (`total: 0`) : une seule ligne « No records. » couvrant les 4 colonnes, aucune pagination (src: R9, RA-04_admin_list-04)
5. `AC-T05-05` — avec 11 contenus, la pagination apparaît au-dessus et au-dessous du tableau ; page 1 : « 1 » non cliquable, lien « 2 » et lien « » » vers `?page=2` (src: RA-04_admin_list-03, ui:admin-contenus-pagine)
6. `AC-T05-06` — avec 10 contenus ou moins, aucune pagination n'est affichée au-dessus du tableau (src: admin/static-content-list.php:44)
7. `AC-T05-07` — cliquer « 2 » met `?page=2` dans l'URL et affiche les lignes de `GET /api/admin/static-contents?page=2&limit=10` (src: TR-07)
8. `AC-T05-08` — la fenêtre de pages vaut page courante ± 2, bornée : page 1 sur 3 → 1, 2, 3 ; page 5 sur 9 → 3 à 7 ; « « » absent en page 1, « » » absent en dernière page (src: TR-07, admin/static-content-list.php:28)
9. `AC-T05-09` — le menu latéral contient « Static Content › List » et le fil d'Ariane « Static Content › Content list », dont les deux liens mènent à `/admin/static-contents` (src: 04_admin_list#E01, TR-06)
10. `AC-T05-10` — budget : avec `meta.total = 10 000` en page 500, la page affiche 10 lignes et au plus 5 liens de numéro de page dans chaque pagination (src: budget)
11. `AC-T05-11` — l'écran admin-contenus dans l'état defaut correspond à sa référence, écran entier, hors lien Delete construit par 05_admin_delete (src: ui:admin-contenus-defaut)
12. `AC-T05-12` — l'écran admin-contenus dans l'état pagine correspond à sa référence, écran entier, hors lien Delete construit par 05_admin_delete (src: ui:admin-contenus-pagine)

**Règles applicables :** `FRONT-API-06`, `FRONT-API-07`, `FRONT-API-13`, `FRONT-API-14`, `FRONT-API-15`, `FRONT-STA-04`, `FRONT-STA-05`, `FRONT-STA-06`, `FRONT-FEA-01`, `FRONT-FEA-02`, `FRONT-FEA-04`, `FRONT-FEA-06`, `FRONT-FEA-07`, `FRONT-RTE-03`, `FRONT-RTE-04`, `FRONT-RTE-05`, `FRONT-RTE-07`, `FRONT-ARC-08`, `FRONT-STY-01`, `FRONT-STY-03`, `FRONT-STY-08`, `FRONT-STY-09`, `FRONT-STD-13`, `FRONT-DOC-14`, `FRONT-TST-06`, `FRONT-TST-07`, `FRONT-TST-08`, `FRONT-TST-11`, `FRONT-TST-16`, `FRONT-MOC-07`
