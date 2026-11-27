# Tasks — Contenus statiques et modèles d'e-mails / Création d'un contenu (06_admin_create)

**Mode :** migration
**Source :** artifacts/migrations/01_static_content.md
**Source section hash :** sha256:fe71861a1d32375b19b5057ef1f88a3c266b057cfa59db4b63966e1ece10c3a9
**Date :** 2026-11-24 (mis à jour le 2026-11-25 : 06#E05, règle de titre validée)
**Cibles :** back, front
**Interface :** reproduire — charte cible (TR-05) — références : artifacts/ui/01_static_content/06_admin_create/
**Guide back :** guides/back — code-standards.short.md (BACK-STD, `*`), architecture.short.md (BACK-ARC, `*`), exception-handling.short.md (BACK-EXC, `*`), getting-started.short.md (BACK-GEN, `*`), request-lifecycle.short.md (BACK-RLC, endpoint), create-controller.short.md (BACK-CTL, controller), api-reference.short.md (BACK-API, endpoint), create-dto.short.md (BACK-DTO, dto), create-service.short.md (BACK-SVC, service), create-mapper.short.md (BACK-MAP, dto/service), create-repository.short.md (BACK-REP, repository — contrôle d'unicité du slug), logging.short.md (BACK-LOG, service), testing.short.md (BACK-TST, test), tdd-conventions.short.md (BACK-TDD, test), mocking-strategies.short.md (BACK-MOC, test-unit), debugging.short.md (BACK-DBG, test)
**Guide front :** guides/front — code-standards.short.md (FRONT-STD, `*`), code-documentation.short.md (FRONT-DOC, `*`), architecture.short.md (FRONT-ARC, `*`), getting-started.short.md (FRONT-GEN, `*`), features.short.md (FRONT-FEA, form/page), routing.short.md (FRONT-RTE, route), state-management.short.md (FRONT-STA, hook), api-integration.short.md (FRONT-API, api-client), styling.short.md (FRONT-STY, style/component), testing.short.md (FRONT-TST, test), tdd-conventions.short.md (FRONT-TDD, test), mocking-strategies.short.md (FRONT-MOC, test)
**Contrat commun :** contrat des plans de `01_static_content` (session du 2026-11-24) — chemins, endpoints, règles de validation et messages repris tels quels.

**Prérequis :** feature `01_content_lookup` livrée ; feature `02_public_page` livrée pour sa `StaticContentFixtures` (fixtures de test) ; feature `01_content_lookup` : (entité `App\Entity\StaticContent`, slug unique en base, `StaticContentRepository`, `StaticContentService`, `StaticContentMapper`, migration des données) ; feature `04_admin_list` livrée (socle d'authentification JWT, `access_control` `^/api/admin` → `ROLE_ADMIN`, fixture administrateur, controller d'administration des contenus, section front `/admin` protégée par loader `ROLE_ADMIN` et `AdminLayout`, `src/api/static-contents.ts`, `src/hooks/use-static-contents.ts`, `src/types/static-content.ts`, route `/admin/static-contents`). Les fichiers livrés par ces features sont cités par les chemins du contrat, sans numéro de ligne.

**Écarts traités :**
- `06_admin_create#E01` Corriger — « Generate » ne touche qu'au slug ; titre et texte restent ; aucune liste d'erreurs vide → T03.
- `06_admin_create#E02` Corriger — une seule règle de titre (requis, 50 caractères au plus, tirets admis) pour générer et créer → T01 (back), T02 (création), T03 (génération).
- `06_admin_create#E03` Corriger — « Create » est l'action par défaut (Entrée crée) ; « Generate » est un bouton secondaire qui n'envoie pas le formulaire → T02, T03.
- `06_admin_create#E04` Reproduire (Sans objet, TR-01) — rendu échappé par React ; AC de caractérisation en T02.
- `06_admin_create#E05` Corriger — slug restreint à `^[a-z0-9-]+$` (majuscules et `_` désormais refusés), message « Invalid slug! » inchangé (décision utilisateur du 2026-11-24) → T01, T02.
- `01_content_lookup#E01` Corriger — slug déjà pris refusé (409, « This slug is already used. ») → T01, T02.

**Règle de titre retenue (06#E02, validée par l'utilisateur le 2026-11-24) :** après `trim`, 1 à 50 caractères parmi lettres (Unicode), chiffres, `_`, espace et `-` (`/^[\w\- ]{1,50}$/u`) ; toute autre ponctuation reste refusée par « Invalid title! ». **Règle de slug retenue (06#E05) :** après `trim`, requis, `^[a-z0-9-]+$`, 50 caractères au plus ; le legacy acceptait `[a-zA-Z0-9_-]`.

**États d'écran affectés par un écart :** `titre-invalide` (06#E02 : « Bad-title » de la référence est désormais valide ; l'état s'obtient avec un titre hors règle, ex. « Bad!title » ou 51 caractères) ; `slug-genere` (06#E01 : la zone Content garde le texte saisi, pas de liste d'erreurs vide) ; `generation-titre-invalide` (06#E02 : même règle de titre que « Create »). Pour ces états, la référence vaut hors de l'écart cité.

## Back

### T01 — Créer l'endpoint `POST /api/admin/static-contents`

**Cible :** back
**Type de test :** integration, e2e (WebTestCase fonctionnel)
**Dépend de :** aucune dans ce plan (prérequis 01 et 04 livrées)

**Description :** Action de création d'un contenu réservée à `ROLE_ADMIN` (TR-03). Le corps JSON est désérialisé et validé par le `DtoResolver` dans un DTO qui porte les contraintes Symfony Validator avec les messages legacy à l'identique (TR-04, 06#E02) ; les erreurs se cumulent dans `details.violations` (422). Le service vérifie l'unicité du slug avant persistance et lève une `ConflictException` (409) si le slug est pris (01#E01). Le contenu créé est une page (`systemKey` nul, 01#E04) et la réponse 201 renvoie la ressource avec son UUID (TR-08), utilisé par le front pour le lien d'édition.

**Fichiers :**
- `src/Dto/StaticContent/CreateStaticContentDto.php` *(create)* — DTO `BodyContentDto` du corps de création : `title`, `slug`, `content` nullables, contraintes `#[Assert\*]` portant les messages legacy (normalisation `trim` sur titre et slug).
- Controller d'administration des contenus livré par `04_admin_list` (`src/Controller/…`, celui qui porte `GET /api/admin/static-contents`) — ajout de l'action `create` routée `POST /api/admin/static-contents`, qui appelle le service et répond par `ControllerHelper::createdResponse()` (`src/Helper/ControllerHelper.php:85`).
- `src/Service/StaticContentService.php` (livré par 01/04) — ajout de `createStaticContent()` : contrôle d'unicité du slug en tête, instanciation, mapping, `persist` + `flush`, journalisation started/completed/failed.
- `src/Mapper/StaticContentMapper.php` (livré par 01) — ajout de `mapCreateStaticContentDtoToStaticContent()` : copie titre et slug normalisés (`trim`), texte tel quel (R14, `null` → chaîne vide), `systemKey` laissé nul.
- `src/Repository/StaticContentRepository.php` (livré par 01) — ajout (ou réutilisation si 01 l'a déjà livrée) de `slugExists(string $slug): bool`.
- `src/Exception/ErrorMessages.php:7-38` — ajout du code `slug_already_used` → « This slug is already used. » au tableau `MESSAGES`.
- `tests/Functional/AdminStaticContentControllerTest.php` (créé par 04, nom à reprendre du plan 04) — cas HTTP de la création : 201, 422 cumulés, 409, 401, 403.
- `tests/Integration/StaticContentCreationIntegrationTest.php` *(create)* — service contre la vraie base de test : persistance, normalisation, unicité.

**Schémas :**
- Request `POST /api/admin/static-contents` — en-tête `Authorization: Bearer <accessToken>` ; corps JSON :
  - `title` : string, requis après `trim`, `/^[\w\- ]{1,50}$/u` ;
  - `slug` : string, requis après `trim`, `^[a-z0-9-]+$`, 50 caractères au plus ;
  - `content` : string, optionnel, libre (aucune contrainte).
- Response 201 : `{ "id": "<uuid>", "title": string, "slug": string, "content": string }`.
- Response 422 (BACK-API-07) : `{ "type": "validation_error", "code": "invalid_request_data", "message": "Request data is invalid", "details": { "violations": [ { "parameter": "title" | "slug", "message": <message legacy> } ] } }`. Messages : `title` vide → « The title field is required ! » ; `title` hors règle → « Invalid title! » ; `slug` vide → « The slug field is required ! » ; `slug` hors règle → « Invalid slug! ». Un champ vide ne produit que le message « required » (pas de « Invalid … » en plus).
- Response 409 : `{ "type": "domain_error", "code": "slug_already_used", "message": "This slug is already used.", "details": { "slug": <slug> } }` (`ConflictException`, `src/Exception/ConflictException.php:15`, type hérité de `src/Exception/DomainException.php:18`).
- Response 401 (sans jeton) / 403 (jeton sans `ROLE_ADMIN`) : format d'erreur standard (BACK-API-08).

**Fixtures :** fixture administrateur de `04_admin_list` (identifiants par variables d'environnement) et un utilisateur sans `ROLE_ADMIN` ; `StaticContentFixtures` livrée par `02_public_page` (6 modèles d'e-mails avec leur `systemKey`, pages `terms-of-use` et `privacy-policy`), réutilisée telle quelle et non redéfinie ici. La purge des fixtures vide `static_content` (les données legacy ne vivent que dans la migration) : les tests ne s'appuient donc jamais sur les données de migration. Base purgée et rechargée en `setUp()` pour les tests fonctionnels (BACK-TST-12), transaction annulée pour les tests d'intégration (BACK-TST-11).

**Acceptance criteria :**
1. `AC-T01-01` — `POST /api/admin/static-contents` en administrateur avec `{ "title": "Test 1", "slug": "test-1", "content": "Corps" }` retourne 201 avec `id` au format UUID, `title` « Test 1 », `slug` « test-1 », `content` « Corps », et une ligne `static_content` de ce slug existe avec `systemKey` nul (src: RA-06_admin_create-01)
2. `AC-T01-02` — avec `content` absent ou vide, la création retourne 201 et le contenu est enregistré avec un texte vide (src: RA-06_admin_create-05)
3. `AC-T01-03` — le texte est enregistré tel quel, balises HTML et retours à la ligne compris (`"<h3>A</h3>\r\nB"` relu à l'identique) (src: R14)
4. `AC-T01-04` — `title` « ␣␣Test 1␣ » et `slug` « ␣test-1␣ » sont enregistrés « Test 1 » et « test-1 » (src: §Flux « Création d'un contenu », étape 2)
5. `AC-T01-05` — corps `{}` (ou `title` et `slug` faits d'espaces) retourne 422 avec exactement deux violations, dans l'ordre `title` « The title field is required ! » puis `slug` « The slug field is required ! », et aucune ligne n'est créée (src: RA-06_admin_create-02)
6. `AC-T01-06` — `title` « Bad!title » (ponctuation hors tiret) retourne 422 avec la violation `title` « Invalid title! » et rien n'est enregistré (src: RA-06_admin_create-03)
7. `AC-T01-07` — `title` de 51 caractères retourne 422 avec « Invalid title! » ; `title` de 50 caractères est accepté (201) (src: 06_admin_create#E02)
8. `AC-T01-08` — `title` « Bad-title » (avec tiret) et `title` de 21 caractères sont acceptés (201), alors que le legacy les refusait (src: 06_admin_create#E02)
9. `AC-T01-09` — `slug` « bad slug » et un slug de 51 caractères retournent chacun 422 avec la violation `slug` « Invalid slug! » et rien n'est enregistré (src: RA-06_admin_create-04)
10. `AC-T01-10` — `slug` « My_Slug », « ABC » et « Bad-Slug » (majuscules ou `_`, acceptés par le legacy) retournent chacun 422 avec la violation `slug` « Invalid slug! » et rien n'est enregistré (src: 06_admin_create#E05)
11. `AC-T01-11` — titre et slug tous deux hors règle retournent 422 avec les deux violations cumulées « Invalid title! » et « Invalid slug! » (src: §Règles de validation — erreurs cumulées)
12. `AC-T01-12` — `slug` « terms-of-use » (déjà pris) retourne 409 avec `code` « slug_already_used » et `message` « This slug is already used. », et le nombre de contenus de ce slug reste 1 (src: 01_content_lookup#E01)
13. `AC-T01-13` — deux créations successives avec le même slug neuf : la première retourne 201, la seconde 409 (src: 01_content_lookup#E01)
14. `AC-T01-14` — `slug` « ad-activation-email » (slug d'un modèle d'e-mail) retourne 409 (src: 01_content_lookup#E01)
15. `AC-T01-15` — sans jeton, la requête retourne 401 ; avec le jeton d'un utilisateur sans `ROLE_ADMIN`, 403 ; dans les deux cas aucune ligne n'est créée (src: RA-06_admin_create-07, TR-03)
16. `AC-T01-16` — un corps JSON mal formé retourne 400 `invalid_request_body` (src: TR-04)

**Règles applicables :** `BACK-STD-01`, `BACK-STD-02`, `BACK-STD-10`, `BACK-STD-11`, `BACK-STD-14`, `BACK-STD-15`, `BACK-STD-16`, `BACK-ARC-02`, `BACK-ARC-04`, `BACK-CTL-01`, `BACK-CTL-02`, `BACK-CTL-09`, `BACK-CTL-10`, `BACK-CTL-11`, `BACK-CTL-13`, `BACK-CTL-15`, `BACK-CTL-17`, `BACK-API-06`, `BACK-API-07`, `BACK-API-08`, `BACK-API-11`, `BACK-DTO-03`, `BACK-DTO-06`, `BACK-DTO-10`, `BACK-DTO-11`, `BACK-DTO-14`, `BACK-DTO-16`, `BACK-SVC-04`, `BACK-SVC-15`, `BACK-SVC-16`, `BACK-SVC-17`, `BACK-SVC-18`, `BACK-MAP-02`, `BACK-MAP-08`, `BACK-MAP-09`, `BACK-MAP-11`, `BACK-REP-12`, `BACK-EXC-03`, `BACK-EXC-09`, `BACK-EXC-12`, `BACK-EXC-17`, `BACK-EXC-18`, `BACK-EXC-19`, `BACK-EXC-20`, `BACK-EXC-21`, `BACK-EXC-22`, `BACK-LOG-01`, `BACK-LOG-02`, `BACK-LOG-05`, `BACK-LOG-19`, `BACK-LOG-20`, `BACK-TST-02`, `BACK-TST-03`, `BACK-TST-05`, `BACK-TST-06`, `BACK-TST-07`, `BACK-TST-11`, `BACK-TST-12`, `BACK-TST-14`, `BACK-TDD-12`, `BACK-MOC-09`, `BACK-MOC-19`, `BACK-GEN-11`

## Front

### T02 — Créer la page `/admin/static-contents/new` et son formulaire de création

**Cible :** front
**Type de test :** unit, integration, visual
**Dépend de :** T01

**Description :** Route d'administration `/admin/static-contents/new` (TR-01), enfant de la section `/admin` protégée (loader `ROLE_ADMIN` de 04). La page affiche le titre « Create Static Content » et un formulaire react-hook-form + zod (champs Title, Slug, Content, mention « Required » sous Title et Slug, bouton principal « Create » de type `submit`, action par défaut du formulaire — 06#E03). Le schéma zod reprend la règle de T01 avec les mêmes messages ; les erreurs, du client comme du serveur (violations 422, message 409), s'affichent dans une liste au-dessus des champs, à l'emplacement de `ul.errors` legacy, avec les mêmes textes (TR-04). En succès : « Static Content created succesfuly. » suivi de « ( id: » et d'un lien libellé par l'UUID vers `/admin/static-contents/:id/edit` (route livrée par 07), puis formulaire vidé (R10). En échec, les valeurs saisies restent affichées. Le bouton « Generate » n'est pas construit ici (T03).

**Fichiers :**
- `src/types/static-content.ts` (livré par 01–04) — ajout du schéma zod du formulaire (`title`, `slug`, `content`) et du schéma de titre seul, avec les messages legacy, et des types `StaticContentFormData` / `CreateStaticContentDto` dérivés ; le schéma de titre est exporté pour T03 (et 07).
- `src/api/static-contents.ts` (livré par 04) — ajout de la méthode `create` de l'objet API, appel de `POST /api/admin/static-contents` via `apiClient.post` (`src/lib/api-client.ts:247`).
- `src/hooks/use-static-contents.ts` (livré par 04) — ajout de `useCreateStaticContent()` : mutation qui invalide les listes d'administration (`04`) et la liste du pied de page (`03`) après succès.
- `src/features/static-content/static-content-form.tsx` *(create)* — composant métier : `useForm` + `zodResolver`, liste d'erreurs (client et serveur, ordre title puis slug), message de succès avec `Link` d'édition, remise à zéro après succès, conservation des valeurs en échec ; composants `Field*` (`src/components/ui/field.tsx`), `Input`, `Textarea`, `Button` (variant `default`), `Alert` (`src/components/ui/alert.tsx:66`) pour le succès.
- `src/app/routes/admin/static-contents/new.tsx` *(create)* — page `StaticContentCreatePage` : titre de page et rendu du formulaire, export `{ Component }` pour le lazy loading.
- `src/app/router.tsx:7-22` — ajout de la route enfant `static-contents/new` sous la section `/admin` déclarée par 04 (lazy).
- `tests/mocks/handlers.ts` (créé par les features précédentes, sinon *(create)*) — handler MSW de `POST /api/admin/static-contents` (201, 422, 409) validant le corps.
- `tests/unit/types/static-content.test.ts` *(create)* — cas paramétrés du schéma zod (messages, bornes 50/51, tirets).
- `tests/integration/static-content-create.integration.test.tsx` *(create)* — parcours de la page avec MSW : validation, soumission, succès, erreurs serveur, touche Entrée.

**Schémas :**
- Composant exposé `StaticContentCreateForm` — aucune prop obligatoire ; consomme `useCreateStaticContent()`.
- Appel consommé : `POST /api/admin/static-contents` — schémas de T01 (201 `{ id, title, slug, content }`, 422 `details.violations[{ parameter, message }]`, 409 `{ type: "domain_error", code: "slug_already_used", message }`).
- Schéma zod du formulaire : `title` → `trim`, vide → « The title field is required ! », hors `/^[\w\- ]{1,50}$/u` → « Invalid title! » ; `slug` → `trim`, vide → « The slug field is required ! », hors `^[a-z0-9-]+$` ou > 50 → « Invalid slug! » ; `content` → string libre.

**Fixtures :** store d'authentification pré-rempli avec un administrateur (`src/stores/auth-store.ts`, 04) ; handlers MSW : 201 renvoyant `{ id: "3f1c…-uuid", title, slug, content }`, 422 avec violations, 409 `slug_already_used` ; requêtes non mockées en erreur.

**Acceptance criteria :**
1. `AC-T02-01` — la page `/admin/static-contents/new` affiche le titre « Create Static Content », les libellés Title, Slug, Content, la mention « Required » sous Title et sous Slug, et un bouton « Create » ; aucun message d'erreur ni de succès n'est rendu (src: ui:admin-contenu-creation-defaut)
2. `AC-T02-02` — cliquer « Create » sur le formulaire vide affiche la liste « The title field is required ! » puis « The slug field is required ! » et n'envoie aucune requête (src: RA-06_admin_create-02)
3. `AC-T02-03` — titre « Bad!title » et slug « bad-title » : « Create » affiche « Invalid title! » sans requête ; titre de 51 caractères : idem (src: RA-06_admin_create-03, 06_admin_create#E02)
4. `AC-T02-04` — titre « Bad-title » et slug « bad-title » : « Create » envoie la requête de création (le tiret est admis) (src: 06_admin_create#E02)
5. `AC-T02-05` — titre « Ok title » et slug « bad slug » : « Create » affiche « Invalid slug! » sans requête (src: RA-06_admin_create-04)
6. `AC-T02-06` — titre « Ok title » et slug « My_Slug », puis « ABC » : « Create » affiche « Invalid slug! » sans requête (src: 06_admin_create#E05)
7. `AC-T02-07` — titre « Test 1 », slug « test-1 », texte « Corps » : « Create » envoie `POST /api/admin/static-contents` avec `{ title: "Test 1", slug: "test-1", content: "Corps" }` ; à la réponse 201, « Static Content created succesfuly. » s'affiche avec un lien libellé par l'`id` reçu dont `href` est `/admin/static-contents/<id>/edit`, et les trois champs sont vidés (src: RA-06_admin_create-01)
8. `AC-T02-08` — avec un texte vide, la requête part avec `content: ""` et le succès s'affiche (src: RA-06_admin_create-05)
9. `AC-T02-09` — appuyer sur Entrée dans le champ Title, formulaire valide, envoie la création (même requête qu'un clic sur « Create ») (src: 06_admin_create#E03)
10. `AC-T02-10` — à une réponse 409 `slug_already_used`, la liste d'erreurs affiche « This slug is already used. » et les valeurs saisies restent dans les champs (src: 01_content_lookup#E01)
11. `AC-T02-11` — à une réponse 422 portant les violations `title` « Invalid title! » et `slug` « Invalid slug! », la liste affiche ces deux messages, dans cet ordre, et les valeurs saisies restent (src: TR-04)
12. `AC-T02-12` — une valeur saisie contenant `</textarea><b>x</b>` est réaffichée en texte, sans élément `<b>` créé dans le DOM (src: 06_admin_create#E04)
13. `AC-T02-13` — après une création réussie, les requêtes de la liste d'administration et de la liste du pied de page sont invalidées (refetch observé par MSW) (src: §SC-06_admin_create-01 — postconditions)
14. `AC-T02-14` — l'écran admin-contenu-creation dans l'état defaut correspond à sa référence, pour le formulaire (titre, champs, mentions « Required », bouton « Create ») (src: ui:admin-contenu-creation-defaut)
15. `AC-T02-15` — l'écran admin-contenu-creation dans l'état vide-soumis correspond à sa référence, pour la liste d'erreurs et le formulaire (src: ui:admin-contenu-creation-vide-soumis)
16. `AC-T02-16` — l'écran admin-contenu-creation dans l'état titre-invalide correspond à sa référence, pour la liste d'erreurs et le formulaire, la référence valant hors de 06_admin_create#E02 (état obtenu avec le titre « Bad!title », « Bad-title » étant désormais valide) (src: ui:admin-contenu-creation-titre-invalide)
17. `AC-T02-17` — l'écran admin-contenu-creation dans l'état slug-invalide correspond à sa référence, pour la liste d'erreurs et le formulaire (src: ui:admin-contenu-creation-slug-invalide)
18. `AC-T02-18` — l'écran admin-contenu-creation dans l'état succes correspond à sa référence, pour le message de succès et son lien d'édition (lien vers `/admin/static-contents/<uuid>/edit`, libellé UUID — TR-08) et le formulaire vidé (src: ui:admin-contenu-creation-succes)

**Règles applicables :** `FRONT-STD-01`, `FRONT-STD-02`, `FRONT-STD-06`, `FRONT-STD-12`, `FRONT-STD-13`, `FRONT-STD-14`, `FRONT-STD-16`, `FRONT-DOC-01`, `FRONT-DOC-17`, `FRONT-ARC-02`, `FRONT-ARC-06`, `FRONT-ARC-07`, `FRONT-ARC-10`, `FRONT-FEA-01`, `FRONT-FEA-02`, `FRONT-FEA-03`, `FRONT-FEA-05`, `FRONT-FEA-06`, `FRONT-FEA-07`, `FRONT-RTE-03`, `FRONT-RTE-04`, `FRONT-RTE-05`, `FRONT-RTE-08`, `FRONT-RTE-11`, `FRONT-STA-01`, `FRONT-STA-04`, `FRONT-STA-05`, `FRONT-STA-06`, `FRONT-API-06`, `FRONT-API-07`, `FRONT-API-10`, `FRONT-API-11`, `FRONT-API-12`, `FRONT-STY-01`, `FRONT-STY-03`, `FRONT-STY-08`, `FRONT-STY-09`, `FRONT-TST-01`, `FRONT-TST-02`, `FRONT-TST-05`, `FRONT-TST-07`, `FRONT-TST-08`, `FRONT-TST-10`, `FRONT-TST-11`, `FRONT-TST-13`, `FRONT-TST-15`, `FRONT-TST-16`, `FRONT-TDD-06`, `FRONT-TDD-14`, `FRONT-MOC-04`, `FRONT-MOC-07`, `FRONT-MOC-09`, `FRONT-MOC-16`

### T03 — Générer le slug depuis le titre par le bouton secondaire « Generate »

**Cible :** front
**Type de test :** unit, integration, visual
**Dépend de :** T02

**Description :** Utilitaire `slugify` (R11, sans endpoint — contrat) et bouton secondaire « Generate » placé à côté du champ Slug. « Generate » est un bouton `type="button"` qui n'envoie pas le formulaire (06#E03) : il valide le seul titre avec la règle unique de T02 (06#E02) et, si elle passe, remplace le slug par `slugify(titre)` sans toucher au titre ni au texte et sans rendre de liste d'erreurs (06#E01) ; sinon il affiche « Invalid title! » dans la liste d'erreurs et laisse le slug inchangé. Algorithme repris du legacy (`admin/include/common.php:139-151`) : apostrophe → espace, translittération ASCII (diacritiques retirés), suppression des caractères hors `[a-zA-Z0-9/_|+ -]`, minuscules, tirets de bord retirés, toute suite de `/ _ | + espace -` ramenée à un tiret. Dernière tâche de l'écran : elle porte l'écran entier, un AC par état d'`index.json`.

**Fichiers :**
- `src/lib/slugify.ts` *(create)* — fonction pure `slugify(title: string): string` (R11), documentée avec exemples.
- `src/features/static-content/static-content-form.tsx` (T02) — ajout du bouton « Generate » (variant `secondary`, `type="button"`) et de son handler : validation du titre par le schéma de titre de `src/types/static-content.ts`, `setValue('slug', …)` ou erreur « Invalid title! ».
- `tests/unit/lib/slugify.test.ts` *(create)* — cas paramétrés de R11.
- `tests/integration/static-content-create.integration.test.tsx` (T02) — ajout des parcours « Generate ».

**Schémas :** `slugify(title: string): string` — entrée quelconque, sortie dans `[a-z0-9-]*`, sans tiret de bord ni tiret double.

**Fixtures :** celles de T02 ; MSW configuré pour faire échouer toute requête non mockée (preuve qu'aucun appel ne part sur « Generate »).

**Acceptance criteria :**
1. `AC-T03-01` — `slugify` rend : « Hello World » → « hello-world », « I'll be back » → « i-ll-be-back », « Été à Paris » → « ete-a-paris », « a_b|c+d/e » → « a-b-c-d-e », « Hello, World! » → « hello-world », « -Hello  -  World- » → « hello-world » (src: R11)
2. `AC-T03-02` — titre « Hello World » et texte « Corps saisi » : cliquer « Generate » met le slug à « hello-world », laisse le titre « Hello World » et le texte « Corps saisi », et n'envoie aucune requête (src: RA-06_admin_create-08, 06_admin_create#E01)
3. `AC-T03-03` — après une génération réussie, aucune liste d'erreurs n'est rendue, ni vide ni remplie (y compris si une erreur précédente était affichée) (src: 06_admin_create#E01)
4. `AC-T03-04` — titre vide : cliquer « Generate » affiche « Invalid title! » et laisse le slug inchangé (src: RA-06_admin_create-10)
5. `AC-T03-05` — titre « Bad!title » ou titre de 51 caractères : « Generate » affiche « Invalid title! » ; titre « Mon-titre » ou de 21 à 50 caractères : « Generate » produit le slug, et « Create » accepte ensuite ce même titre (src: 06_admin_create#E02)
6. `AC-T03-06` — « Generate » est un bouton `type="button"` : appuyer sur Entrée dans Title ou Slug, formulaire valide, déclenche la création (`POST /api/admin/static-contents`) et non la génération ; titre « Entree Test », slug vide, texte saisi : Entrée affiche « The slug field is required ! » sans recalculer le slug ni vider le texte (src: 06_admin_create#E03)
7. `AC-T03-07` — l'écran admin-contenu-creation dans l'état slug-genere correspond à sa référence, pour le bouton « Generate » et le slug généré, la référence valant hors de 06_admin_create#E01 (la zone Content garde le texte saisi et aucune liste d'erreurs vide n'est rendue) (src: ui:admin-contenu-creation-slug-genere)
8. `AC-T03-08` — l'écran admin-contenu-creation dans l'état generation-titre-invalide correspond à sa référence, pour le bouton « Generate » et son message « Invalid title! », la référence valant hors de 06_admin_create#E02 (src: ui:admin-contenu-creation-generation-titre-invalide)
9. `AC-T03-09` — l'écran admin-contenu-creation dans l'état defaut correspond à sa référence, écran entier (src: ui:admin-contenu-creation-defaut)
10. `AC-T03-10` — l'écran admin-contenu-creation dans l'état vide-soumis correspond à sa référence, écran entier (src: ui:admin-contenu-creation-vide-soumis)
11. `AC-T03-11` — l'écran admin-contenu-creation dans l'état titre-invalide correspond à sa référence, écran entier, hors de 06_admin_create#E02 (titre « Bad!title ») (src: ui:admin-contenu-creation-titre-invalide)
12. `AC-T03-12` — l'écran admin-contenu-creation dans l'état slug-invalide correspond à sa référence, écran entier (src: ui:admin-contenu-creation-slug-invalide)
13. `AC-T03-13` — l'écran admin-contenu-creation dans l'état slug-genere correspond à sa référence, écran entier, hors de 06_admin_create#E01 (texte conservé, pas de liste vide) (src: ui:admin-contenu-creation-slug-genere)
14. `AC-T03-14` — l'écran admin-contenu-creation dans l'état generation-titre-invalide correspond à sa référence, écran entier, hors de 06_admin_create#E02 (src: ui:admin-contenu-creation-generation-titre-invalide)
15. `AC-T03-15` — l'écran admin-contenu-creation dans l'état succes correspond à sa référence, écran entier (lien d'édition vers `/admin/static-contents/<uuid>/edit`, TR-08) (src: ui:admin-contenu-creation-succes)

**Règles applicables :** `FRONT-STD-01`, `FRONT-STD-02`, `FRONT-STD-12`, `FRONT-STD-13`, `FRONT-DOC-01`, `FRONT-DOC-07`, `FRONT-DOC-14`, `FRONT-ARC-06`, `FRONT-FEA-02`, `FRONT-FEA-03`, `FRONT-STY-01`, `FRONT-STY-08`, `FRONT-STY-09`, `FRONT-TST-01`, `FRONT-TST-02`, `FRONT-TST-07`, `FRONT-TST-08`, `FRONT-TST-15`, `FRONT-TST-16`, `FRONT-TDD-01`, `FRONT-TDD-06`, `FRONT-MOC-09`, `FRONT-MOC-19`
