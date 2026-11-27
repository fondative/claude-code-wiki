# Tasks — Contenus statiques et modèles d'e-mails / 07_admin_edit — Modification d'un contenu

**Mode :** migration
**Source :** artifacts/migrations/01_static_content.md
**Source section hash :** sha256:88c201070dabb56e6568181adfe660129323711f6c13348ebce598b9ba1a7bc8
**Date :** 2026-11-25
**Cibles :** back, front
**Interface :** reproduire — charte cible (TR-05) — références : artifacts/ui/01_static_content/07_admin_edit/
**Guide back :** guides/back (`BACK_GUIDE_PATH`, index présent) — code-standards.short.md (BACK-STD) universel, architecture.short.md (BACK-ARC) universel, exception-handling.short.md (BACK-EXC) universel, getting-started.short.md (BACK-GEN) universel, request-lifecycle.short.md (BACK-RLC) endpoint, create-controller.short.md (BACK-CTL) endpoint, api-reference.short.md (BACK-API) endpoint, create-dto.short.md (BACK-DTO) DTO, create-mapper.short.md (BACK-MAP) DTO/service, create-service.short.md (BACK-SVC) service, logging.short.md (BACK-LOG) service, testing.short.md (BACK-TST) tests, tdd-conventions.short.md (BACK-TDD) tests, mocking-strategies.short.md (BACK-MOC) test-unit, debugging.short.md (BACK-DBG) tests
**Guide front :** guides/front (`FRONT_GUIDE_PATH`, index présent) — code-standards.short.md (FRONT-STD) universel, code-documentation.short.md (FRONT-DOC) universel, architecture.short.md (FRONT-ARC) universel, getting-started.short.md (FRONT-GEN) universel, features.short.md (FRONT-FEA) formulaire/page, routing.short.md (FRONT-RTE) route, state-management.short.md (FRONT-STA) hook, api-integration.short.md (FRONT-API) api-client, styling.short.md (FRONT-STY) composant, testing.short.md (FRONT-TST) tests, tdd-conventions.short.md (FRONT-TDD) tests, mocking-strategies.short.md (FRONT-MOC) tests

**Prérequis :** features `01_content_lookup` (entité `StaticContent` avec `slug` unique et `systemKey`, migration des données), `04_admin_list` (socle d'authentification `ROLE_ADMIN`, liste `/admin/static-contents`, `AdminLayout` et son menu, loader de protection `/admin`) et `06_admin_create` (validation 06#E02 avec les messages legacy, 409 « This slug is already used. », schéma zod et formulaire de contenu) livrées. Les fichiers livrés par ces features sont cités par les chemins du contrat commun, sans numéro de ligne.

**Écarts traités :** E01 `Corriger` (plus d'écran sans identifiant, le menu mène à la liste) ; E02 `Corriger` (slug des modèles verrouillé) ; E03 `Corriger` (identifiant inconnu → page « introuvable » avec retour à la liste) ; E04 `Reproduire` (sans objet, TR-01 : rendu échappé par React — AC de caractérisation). Règle de titre de `06_admin_create#E02` (requis, 50 caractères au plus, tirets admis), règle de slug de `06_admin_create#E05` (`^[a-z0-9-]+$`, message « Invalid slug! » inchangé) et slug déjà pris `01_content_lookup#E01` appliqués. Aucun écart `À arbitrer`.

**Décision 07#E02 — 422 et non 403 :** le refus d'un slug modifié sur un modèle d'e-mail répond **422 `domain_error`** (`DomainException`, code `email_template_slug_locked`, message « The slug of an email template cannot be modified. »). L'administrateur a bien le droit de modifier la ressource (titre et texte restent modifiables) : ce n'est pas un défaut de permission, que `ForbiddenException` décrit (BACK-EXC-10 : accès refusé par manque de rôle), mais une règle métier sur l'état de l'entité, que le guide range sous `DomainException` en 422 (BACK-SVC-09, BACK-EXC-17, BACK-API-08). Le 403 de `05_admin_delete#E02` reste cohérent : il refuse l'action entière, pas un champ. Un slug envoyé **identique** à celui du modèle est accepté.

**Règles à confirmer de l'analyse :** `RA-07_admin_edit-05`, `-06` (D1), `-08` (D4) et `-09` (D3) ne sont pas préservées : elles sont corrigées par E01, E02 et `01_content_lookup#E02` ; aucun AC ne les fige.

**États de référence (index.json, 9 états de l'écran `admin-contenu-edition`) :**
- Cibles visuelles (AC « correspond à sa référence ») : `defaut`, `vide-soumis`, `titre-invalide`, `slug-invalide`, `succes`, `reinitialise`. Le titre de l'écran porte l'UUID au lieu de l'entier (« Edit Static Content( id: <uuid> ) », TR-08). `titre-invalide` s'atteint désormais par un titre de 51 caractères : le titre à tiret « Privacy-Policy » de la capture est accepté (06#E02) ; la structure (liste d'erreurs « Invalid title! » au-dessus du formulaire) reste la cible.
- **Plus des cibles visuelles** :
  - `sans-id` et `faux-succes` — **disparaissent** (07_admin_edit#E01) : l'écran n'existe plus sans identifiant, le menu ne propose plus « Edit » et mène à la liste ; couverts par AC-T01-08 et AC-T04-04, AC-T04-05.
  - `inexistant` — **remplacé** (07_admin_edit#E03) : l'API répond 404 et l'écran est la page « introuvable » de la cible avec un retour à la liste, sans message « Static Content not exist. » ni champ Id ; couvert par AC-T01-07 et AC-T04-03.

**Ordre :** T01 → T02 → T03 → T04 (T03 consomme T01 et T02 ; T04 complète l'écran construit par T03 et porte l'écran entier).

## Back

### T01 — Créer `GET /api/admin/static-contents/{id}` et `PUT /api/admin/static-contents/{id}`

**Cible :** back
**Type de test :** integration, unit
**Dépend de :** — (prérequis 01, 04, 06 livrées)

**Description :** Porte la lecture par identifiant et la modification des trois champs d'un contenu (R12), modèles d'e-mails compris, réservées à `ROLE_ADMIN` (TR-03). La modification reprend la validation de la création (06#E02 pour le titre, 06#E05 pour le slug, messages legacy à l'identique, TR-04), refuse un slug déjà pris par un autre contenu (01#E01, 409) et répond 404 pour un identifiant inconnu (07#E03, côté API). L'identifiant est l'UUID (TR-08) ; il n'existe aucune route de modification sans identifiant (07#E01). Le changement est visible aussitôt par la page publique (R12, postcondition).

**Fichiers :**
- `src/Controller/AdminStaticContentController.php` (livré par 04, étendu par 05 et 06) — ajoute les actions `show` et `update`, routes complètes `/api/admin/static-contents/{id}` avec exigence UUID sur `{id}`, réponse par `ControllerHelper::okResponse` (`src/Helper/ControllerHelper.php:48`).
- `src/Dto/StaticContent/UpdateStaticContentDto.php` *(create)* — corps de la modification (`title`, `slug`, `content`), mêmes contraintes et messages que le DTO de création de 06, implémente `BodyContentDto` (`src/Dto/BodyContentDto.php`).
- `src/Service/StaticContentService.php` (livré par 01, étendu par 04 à 06) — ajoute la lecture par identifiant (404 si absent) et `updateStaticContent` : vérifie l'unicité du slug hors contenu courant, délègue au mapper, `flush`, journalise la modification.
- `src/Mapper/StaticContentMapper.php` (livré par 01/06) — ajoute `mapUpdateStaticContentDtoToStaticContent`, qui recopie les trois champs et retourne l'entité.
- `src/Exception/ErrorMessages.php` — réutilise les codes `static_content_not_found` (ajouté par 01/05) et `slug_already_used` (« This slug is already used. », ajouté par 06) ; aucun ajout.
- `tests/Functional/AdminStaticContentControllerTest.php` (livré par 04) — tests HTTP des deux endpoints.
- `tests/Unit/Service/StaticContentServiceTest.php` *(create)* — cas du service : nominal, introuvable, slug pris, slug inchangé.

**Schémas :**
- `GET /api/admin/static-contents/{id}` — `id` : UUID.
  - 200 : `{ "id": "uuid", "title": "string", "slug": "string", "content": "string", "isEmailTemplate": boolean }` (`isEmailTemplate` = `systemKey` non nul).
  - 404 : `{ "type": "not_found_error", "code": "static_content_not_found", "message": "...", "details": { "static_content_id": "<id>" } }` — aussi pour un `id` qui n'est pas un UUID.
  - 401 sans jeton (`authentication_error`), 403 sans `ROLE_ADMIN` (`forbidden`).
- `PUT /api/admin/static-contents/{id}` — corps JSON `{ "title": string, "slug": string, "content": string|null }` ; remplacement des trois champs.
  - `title` : requis après `trim` (« The title field is required ! ») ; 50 caractères au plus, tirets admis, sinon « Invalid title! ».
  - `slug` : requis après `trim` (« The slug field is required ! ») ; `^[a-z0-9-]+$` et 50 caractères au plus, sinon « Invalid slug! ».
  - `content` : libre, ni requis ni validé (R14).
  - 200 : même forme que le `GET`, valeurs enregistrées.
  - 422 : `{ "type": "validation_error", "code": "invalid_request_data", "message": "...", "details": { "violations": [ { "parameter": "title"|"slug", "message": "<message legacy>" } ] } }` — violations cumulées.
  - 409 : `{ "type": "domain_error", "code": "slug_already_used", "message": "This slug is already used.", "details": { "slug": "<slug>" } }` (`ConflictException` étend `DomainException`, `src/Exception/ConflictException.php:15` : type `domain_error`, statut 409 ; le front distingue 409 et 422 par le statut et le `code`).
  - 404, 401, 403 : comme le `GET`.

**Fixtures :** la purge vide `static_content` (les données legacy ne vivent que dans la migration) : les tests s'appuient sur `src/DataFixtures/StaticContentFixtures.php` livrée par 02 (6 modèles avec leur `systemKey`, pages « Terms of Use » `terms-of-use` et « Privacy Policy » `privacy-policy`), **sans la redéfinir** ; administrateur de départ (fixture de 04) et un compte sans `ROLE_ADMIN` ; jetons obtenus par `POST /api/login`. Purge et rechargement dans `setUp()` (BACK-TST-12).

**Acceptance criteria :**
1. `AC-T01-01` — `GET /api/admin/static-contents/{id}` de « Privacy Policy » avec un jeton administrateur retourne 200 avec `id`, `title` « Privacy Policy », `slug` « privacy-policy », son `content` et `isEmailTemplate` false (src: R12)
2. `AC-T01-02` — `GET /api/admin/static-contents/{id}` du modèle `abuse-report` retourne 200 avec `isEmailTemplate` true (src: 01_content_lookup#E04)
3. `AC-T01-03` — `PUT /api/admin/static-contents/{id}` de « Privacy Policy » avec `{ title: "Privacy Notice", slug: "privacy-notice", content: "<p>New</p>" }` retourne 200 avec ces trois valeurs, et un `GET` suivant les renvoie (src: R12)
4. `AC-T01-04` — après ce `PUT`, `GET /api/pages/privacy-notice` retourne 200 avec le nouveau `content` et `GET /api/pages/privacy-policy` retourne 404 (src: R12)
5. `AC-T01-05` — `PUT` avec `title` et `slug` vides retourne 422 avec les deux violations « The title field is required ! » (`title`) et « The slug field is required ! » (`slug`), et le contenu en base est inchangé (src: RA-07_admin_edit-03)
6. `AC-T01-06` — `PUT` avec un `title` de 51 caractères retourne 422 « Invalid title! » ; avec `title` « Privacy-Policy » (tiret) et un slug valide retourne 200 (src: 06_admin_create#E02)
7. `AC-T01-07` — `GET` et `PUT /api/admin/static-contents/{id}` avec un UUID inconnu retournent 404 `not_found_error` / `static_content_not_found` avec l'identifiant dans `details` ; avec un `id` non UUID (« 999999 ») retournent 404 (src: 07_admin_edit#E03)
8. `AC-T01-08` — aucune route de modification sans identifiant : `PUT /api/admin/static-contents` ne modifie aucun contenu et ne répond pas 200 (src: 07_admin_edit#E01)
9. `AC-T01-09` — `PUT` de « Privacy Policy » avec `slug` « terms-of-use » retourne 409 « This slug is already used. » et le contenu est inchangé (src: 01_content_lookup#E01)
10. `AC-T01-10` — `PUT` de « Privacy Policy » en conservant son propre slug « privacy-policy » et un nouveau titre retourne 200 (pas de faux conflit avec lui-même) (src: 01_content_lookup#E01)
11. `AC-T01-11` — `PUT` du modèle `abuse-report` avec son slug inchangé, un nouveau titre et un nouveau texte retourne 200 et enregistre titre et texte (src: delta)
12. `AC-T01-12` — `PUT` avec un `content` contenant `</textarea><script>x</script>` retourne 200 et le `GET` suivant renvoie ce texte octet pour octet, sans nettoyage (src: R14)
13. `AC-T01-13` — `GET` et `PUT /api/admin/static-contents/{id}` sans jeton retournent 401 ; avec le jeton d'un compte sans `ROLE_ADMIN` retournent 403, et le contenu est inchangé (src: RA-07_admin_edit-10)
14. `AC-T01-14` — `PUT` avec `slug` « privacy policy » (espace), « Privacy » (majuscule) ou « privacy_policy » (`_`) retourne 422 « Invalid slug! » et le contenu est inchangé ; avec un slug de 51 caractères retourne 422 « Invalid slug! » (src: 06_admin_create#E05)

**Règles applicables :** `BACK-CTL-09`, `BACK-CTL-10`, `BACK-CTL-11`, `BACK-CTL-13`, `BACK-CTL-17`, `BACK-STD-14`, `BACK-STD-15`, `BACK-STD-16`, `BACK-DTO-03`, `BACK-DTO-06`, `BACK-DTO-11`, `BACK-DTO-14`, `BACK-SVC-05`, `BACK-SVC-06`, `BACK-SVC-18`, `BACK-SVC-13`, `BACK-LOG-07`, `BACK-MAP-02`, `BACK-MAP-11`, `BACK-EXC-03`, `BACK-EXC-09`, `BACK-EXC-11`, `BACK-EXC-17`, `BACK-EXC-19`, `BACK-EXC-20`, `BACK-EXC-21`, `BACK-EXC-22`, `BACK-API-06`, `BACK-API-07`, `BACK-API-08`, `BACK-API-10`, `BACK-API-12`, `BACK-TST-03`, `BACK-TST-05`, `BACK-TST-12`, `BACK-TDD-01`, `BACK-TDD-11`, `BACK-TDD-12`

### T02 — Verrouiller le slug des modèles d'e-mails dans `PUT /api/admin/static-contents/{id}`

**Cible :** back
**Type de test :** integration, unit
**Dépend de :** T01

**Description :** Corrige D4 (07#E02) : un modèle d'e-mail (repéré par sa clé système, 01#E04) garde son slug ; titre et texte restent modifiables. Le refus est une règle métier contrôlée avant toute mutation, en 422 `domain_error` (choix motivé dans l'en-tête), avec un message explicite que le front affiche à l'emplacement des erreurs. Les e-mails des autres modules continuent de trouver leur modèle.

**Fichiers :**
- `src/Service/StaticContentService.php` — dans `updateStaticContent`, avant le contrôle d'unicité et toute mutation : si le contenu porte un `systemKey` et que le slug reçu diffère du slug enregistré, lève `DomainException` (`src/Exception/DomainException.php:8`) code `email_template_slug_locked` avec `static_content_id` et `system_key` en détails ; journalise le refus.
- `src/Exception/ErrorMessages.php:27-28` — ajoute `email_template_slug_locked` → « The slug of an email template cannot be modified. » dans les erreurs de domaine.
- `tests/Functional/AdminStaticContentControllerTest.php` — cas HTTP du verrou.
- `tests/Unit/Service/StaticContentServiceTest.php` — cas du service : slug de modèle changé refusé sans `flush`, slug inchangé accepté.

**Schémas :**
- `PUT /api/admin/static-contents/{id}` sur un modèle, slug différent : 422 `{ "type": "domain_error", "code": "email_template_slug_locked", "message": "The slug of an email template cannot be modified.", "details": { "static_content_id": "<id>", "system_key": "<clé>" } }`.
- Ordre des contrôles : validation du DTO (422 `validation_error`) → existence (404) → verrou du slug (422 `domain_error`) → unicité (409).

**Fixtures :** celles de T01 — `StaticContentFixtures` de 02 (modèle `abuse-report`, page « Privacy Policy », page « Terms of Use »), non redéfinie.

**Acceptance criteria :**
1. `AC-T02-01` — `PUT /api/admin/static-contents/{id}` du modèle `abuse-report` avec `slug` « abuse-report-v2 » retourne 422 `domain_error` / `email_template_slug_locked` avec le message « The slug of an email template cannot be modified. », et titre, slug et texte en base sont inchangés (src: 07_admin_edit#E02)
2. `AC-T02-02` — après ce refus, le rendu du modèle par `EmailTemplateRenderer` pour la clé `abuse-report` réussit (le modèle est toujours trouvé) (src: 07_admin_edit#E02)
3. `AC-T02-03` — `PUT` du modèle `abuse-report` avec `slug` « terms-of-use » (pris) retourne 422 `email_template_slug_locked` et non 409 (le verrou passe avant l'unicité) (src: 07_admin_edit#E02)
4. `AC-T02-04` — `PUT` de la page « Privacy Policy » (sans `systemKey`) avec un nouveau slug libre retourne 200 : le verrou ne touche que les modèles (src: 07_admin_edit#E02)

**Règles applicables :** `BACK-SVC-09`, `BACK-SVC-18`, `BACK-SVC-13`, `BACK-EXC-03`, `BACK-EXC-08`, `BACK-EXC-17`, `BACK-EXC-19`, `BACK-EXC-20`, `BACK-API-08`, `BACK-LOG-07`, `BACK-TST-03`, `BACK-TST-05`, `BACK-TDD-12`, `BACK-MOC-09`

## Front

### T03 — Construire le formulaire de modification sur la route `/admin/static-contents/:id/edit`

**Cible :** front
**Type de test :** integration, component, visual
**Dépend de :** T01, T02

**Description :** Route d'administration d'édition par identifiant (TR-01), dans la section `/admin` protégée par le loader `ROLE_ADMIN` de 04 ; le loader précharge le contenu (`GET /api/admin/static-contents/{id}`). Le formulaire de 06 est réutilisé en mode édition : prérempli, boutons « Modify » et « Reset » (Reset rendu ici, inactif jusqu'à T04), pas de « Generate ». « Modify » envoie `PUT /api/admin/static-contents/{id}` ; succès → « Static Content modified succesfuly. » et formulaire recalé sur les valeurs enregistrées (R12) ; erreurs 422/409 affichées dans la liste d'erreurs au-dessus du formulaire avec les textes legacy (TR-04). Slug en lecture seule pour un modèle (07#E02). Rendu échappé par React (E04). Les requêtes de liste, de page publique et de pied de page sont invalidées après succès.

**Fichiers :**
- `src/app/routes/admin/static-contents/edit.tsx` *(create)* — page `StaticContentEditPage` : lit `:id`, loader de préchargement React Query, titre « Edit Static Content( id: <id> ) », branche le formulaire en mode édition et le hook de mutation.
- `src/app/router.tsx:7-22` — déclare l'enfant `static-contents/:id/edit` sous la route `/admin` (protégée, `AdminLayout`) ajoutée par 04.
- `src/api/static-contents.ts` (livré par 02 à 06) — ajoute `getById(id)` et `update(id, dto)` à l'objet `staticContentsApi`.
- `src/hooks/use-static-contents.ts` (livré par 02 à 06) — ajoute la clé `staticContentKeys.detail(id)`, `useStaticContent(id)` et `useUpdateStaticContent()` (invalide `detail(id)`, la liste d'administration, la liste des pages et la page par slug).
- `src/types/static-content.ts` (livré par 01 à 06) — ajoute le type du détail (`isEmailTemplate`) et le DTO de modification ; réutilise le schéma zod de 06 (règles 06#E02 et 06#E05, messages legacy).
- `src/features/static-content/static-content-form.tsx` (livré par 06) — reçoit un mode édition : valeurs initiales, libellés « Modify »/« Reset », sans « Generate », prop de slug en lecture seule, affichage des erreurs serveur 409 et `domain_error` dans la liste d'erreurs.
- `tests/integration/static-content-edit.integration.test.tsx` *(create)* — parcours d'édition avec MSW.
- `tests/mocks/handlers.ts` (créé par les features précédentes) — handlers MSW des deux endpoints (200, 422, 409, 404, `domain_error`) ; serveur et wrapper réutilisés depuis `tests/utils/msw-utils.ts` et `tests/utils/test-utils.tsx`.

**Schémas :** consomme les contrats de T01 et T02. Props ajoutées au formulaire (composant exposé) : `mode: 'create' | 'edit'` (défaut `'create'`), `defaultValues?: { title; slug; content }`, `isSlugReadOnly?: boolean` (défaut false), `onReset?: () => void`.

**Fixtures :** MSW : « Privacy Policy » (`isEmailTemplate` false), modèle `abuse-report` (`isEmailTemplate` true) ; store d'authentification initialisé avec un administrateur (`setState` dans `beforeEach`).

**Acceptance criteria :**
1. `AC-T03-01` — ouvrir `/admin/static-contents/<id de Privacy Policy>/edit` affiche le titre « Edit Static Content( id: <id> ) » et les champs Title « Privacy Policy », Slug « privacy-policy », Content préremplis, avec les boutons « Modify » et « Reset » et sans bouton « Generate » (src: RA-07_admin_edit-01)
2. `AC-T03-02` — changer le titre en « Privacy Notice » puis cliquer « Modify » envoie `PUT /api/admin/static-contents/{id}` avec les trois champs, affiche « Static Content modified succesfuly. » et laisse « Privacy Notice » dans le champ Title (src: R12)
3. `AC-T03-03` — la touche Entrée dans le champ Title soumet « Modify » (src: 06_admin_create#E03)
4. `AC-T03-04` — vider Title et Slug puis cliquer « Modify » affiche ensemble « The title field is required ! » et « The slug field is required ! » et n'envoie aucune requête (src: RA-07_admin_edit-03)
5. `AC-T03-05` — un titre de 51 caractères affiche « Invalid title! » ; un titre « Privacy-Policy » est accepté et envoyé (src: 06_admin_create#E02)
6. `AC-T03-06` — une réponse 409 au `PUT` affiche « This slug is already used. » dans la liste d'erreurs, sans message de succès (src: 01_content_lookup#E01)
7. `AC-T03-07` — pour le modèle `abuse-report`, le champ Slug est en lecture seule (non modifiable au clavier) et « Modify » envoie le slug enregistré inchangé ; titre et texte restent modifiables (src: 07_admin_edit#E02)
8. `AC-T03-08` — une réponse 422 `domain_error` au `PUT` affiche « The slug of an email template cannot be modified. » dans la liste d'erreurs (src: 07_admin_edit#E02)
9. `AC-T03-09` — un contenu dont le texte contient `</textarea><b>x</b>` s'affiche intact dans la zone Content, sans casser le formulaire ni interpréter le HTML (src: 07_admin_edit#E04)
10. `AC-T03-10` — après un succès, la liste d'administration et le pied de page affichent le nouveau titre sans rechargement manuel (requêtes invalidées) (src: R12)
11. `AC-T03-11` — l'écran `admin-contenu-edition` dans l'état `defaut` correspond à sa référence, pour le titre de l'écran et le formulaire prérempli (src: ui:admin-contenu-edition-defaut)
12. `AC-T03-12` — l'écran `admin-contenu-edition` dans l'état `vide-soumis` correspond à sa référence, pour la liste des messages d'erreur et le formulaire (src: ui:admin-contenu-edition-vide-soumis)
13. `AC-T03-13` — l'écran `admin-contenu-edition` dans l'état `titre-invalide` (atteint par un titre de 51 caractères) correspond à sa référence, pour la liste des messages d'erreur et le formulaire (src: ui:admin-contenu-edition-titre-invalide)
14. `AC-T03-14` — l'écran `admin-contenu-edition` dans l'état `slug-invalide` correspond à sa référence, pour la liste des messages d'erreur et le formulaire (src: ui:admin-contenu-edition-slug-invalide)
15. `AC-T03-15` — l'écran `admin-contenu-edition` dans l'état `succes` correspond à sa référence, pour le message de succès et le formulaire (src: ui:admin-contenu-edition-succes)
16. `AC-T03-16` — le formulaire de création de 06 reste inchangé après l'ajout du mode édition au formulaire partagé : en mode `create` (défaut), il affiche toujours « Create » et « Generate », sans « Reset », et les tests de `tests/integration/static-content-create.integration.test.tsx` passent sans modification (src: 06_admin_create)
17. `AC-T03-17` — un slug « privacy policy » (espace) ou « Privacy » (majuscule) affiche « Invalid slug! » et n'envoie aucune requête (src: 06_admin_create#E05)

**Règles applicables :** `FRONT-RTE-04`, `FRONT-RTE-07`, `FRONT-RTE-11`, `FRONT-ARC-08`, `FRONT-STA-04`, `FRONT-STA-06`, `FRONT-API-07`, `FRONT-API-12`, `FRONT-FEA-02`, `FRONT-FEA-03`, `FRONT-FEA-05`, `FRONT-FEA-07`, `FRONT-STY-01`, `FRONT-STY-03`, `FRONT-STY-08`, `FRONT-STY-09`, `FRONT-STD-01`, `FRONT-TST-02`, `FRONT-TST-10`, `FRONT-TST-11`, `FRONT-MOC-04`, `FRONT-MOC-07`

### T04 — Ajouter Reset avec confirmation, la page introuvable et le menu sans « Edit » à l'écran d'édition

**Cible :** front
**Type de test :** integration, component, visual
**Dépend de :** T03

**Description :** Termine l'écran d'édition. « Reset » ouvre une boîte de confirmation du design system (TR-06, `src/components/ui/alert-dialog.tsx`) ; confirmé, il abandonne la saisie et réaffiche les valeurs enregistrées, sans message ni erreur (R13) ; annulé, il ne change rien. Un identifiant inconnu (404 de T01) affiche la page « introuvable » de la cible avec un retour à la liste des contenus (07#E03). Le menu d'administration ne propose aucune entrée d'édition sans identifiant : l'entrée « Static Content » mène à la liste (07#E01). Dernière tâche de l'écran : porte l'écran entier.

**Fichiers :**
- `src/features/static-content/static-content-form.tsx` — le bouton « Reset » (bouton secondaire, pas d'envoi) ouvre la confirmation et appelle `onReset` après acceptation.
- `src/features/static-content/reset-confirm-dialog.tsx` *(create)* — boîte de confirmation de Reset bâtie sur `alert-dialog`.
- `src/app/routes/admin/static-contents/edit.tsx` — `onReset` recale le formulaire sur les valeurs enregistrées du cache (`detail(id)`) et efface erreurs et message de succès ; un 404 du loader rend la page introuvable avec retour vers `/admin/static-contents`.
- `src/app/routes/not-found.tsx` (version anglaise livrée par 02 : « Page not found », « Back to home ») — accepte une destination et un libellé de retour optionnels, défaut inchangé (`/`, « Back to home ») ; l'écran d'édition passe `/admin/static-contents` et « Back to the list ».
- `src/components/layout/admin-menu.ts` (livré par 04) — vérifie que le menu « Static Content » ne contient pas d'entrée « Edit » ; le retire s'il existe.
- `tests/integration/static-content-edit.integration.test.tsx` — cas Reset, introuvable, menu.

**Schémas :** props ajoutées à `NotFound` : `backTo?: string` (défaut `/`), `backLabel?: string` (défaut « Back to home »).

**Fixtures :** celles de T03 ; handler MSW 404 `not_found_error` pour un UUID inconnu.

**Acceptance criteria :**
1. `AC-T04-01` — changer le titre en « Draft », cliquer « Reset » puis confirmer dans la boîte de dialogue : le champ Title reprend « Privacy Policy », aucun message de succès ni d'erreur n'est affiché et aucune requête `PUT` n'est envoyée (src: R13)
2. `AC-T04-02` — cliquer « Reset » puis annuler : la saisie « Draft » est conservée (src: R13)
3. `AC-T04-03` — ouvrir `/admin/static-contents/<uuid inconnu>/edit` (API 404) affiche la page introuvable, sans « Static Content not exist. » ni champ Id, avec « Page not found » et un lien « Back to the list » qui mène à `/admin/static-contents` (src: 07_admin_edit#E03)
4. `AC-T04-04` — le menu d'administration ne propose aucun lien vers l'édition sans identifiant ; l'entrée « Static Content » mène à `/admin/static-contents` (remplace l'état de référence `sans-id`) (src: 07_admin_edit#E01)
5. `AC-T04-05` — ouvrir `/admin/static-contents/edit` (sans identifiant) n'affiche jamais de formulaire de modification ni « Static Content modified succesfuly. » (remplace l'état de référence `faux-succes`) (src: 07_admin_edit#E01)
6. `AC-T04-06` — un visiteur non connecté qui ouvre `/admin/static-contents/<id>/edit` est renvoyé vers `/login` sans appel `PUT` (src: RA-07_admin_edit-10)
7. `AC-T04-07` — l'écran `admin-contenu-edition` dans l'état `reinitialise` correspond à sa référence, écran entier (src: ui:admin-contenu-edition-reinitialise)
8. `AC-T04-08` — l'écran `admin-contenu-edition` dans l'état `defaut` correspond à sa référence, écran entier (src: ui:admin-contenu-edition-defaut)
9. `AC-T04-09` — l'écran `admin-contenu-edition` dans l'état `vide-soumis` correspond à sa référence, écran entier (src: ui:admin-contenu-edition-vide-soumis)
10. `AC-T04-10` — l'écran `admin-contenu-edition` dans l'état `titre-invalide` correspond à sa référence, écran entier (src: ui:admin-contenu-edition-titre-invalide)
11. `AC-T04-11` — l'écran `admin-contenu-edition` dans l'état `slug-invalide` correspond à sa référence, écran entier (src: ui:admin-contenu-edition-slug-invalide)
12. `AC-T04-12` — l'écran `admin-contenu-edition` dans l'état `succes` correspond à sa référence, écran entier (src: ui:admin-contenu-edition-succes)
13. `AC-T04-13` — état `inexistant` d'`index.json` : n'est plus une cible visuelle ; l'écran est la page introuvable avec retour à la liste, prouvée par AC-T04-03 (src: 07_admin_edit#E03)
14. `AC-T04-14` — états `sans-id` et `faux-succes` d'`index.json` : ne sont plus des cibles visuelles, l'écran n'existe plus sans identifiant, prouvé par AC-T04-04 et AC-T04-05 (src: 07_admin_edit#E01)

**Règles applicables :** `FRONT-FEA-02`, `FRONT-FEA-05`, `FRONT-FEA-07`, `FRONT-RTE-04`, `FRONT-RTE-11`, `FRONT-STY-01`, `FRONT-STY-08`, `FRONT-STY-09`, `FRONT-STD-01`, `FRONT-TST-02`, `FRONT-TST-11`, `FRONT-MOC-04`
