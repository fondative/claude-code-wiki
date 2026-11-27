# Tasks — Contenus statiques et modèles d'e-mails / 05_admin_delete — Suppression d'un contenu

**Mode :** migration
**Source :** artifacts/migrations/01_static_content.md
**Source section hash :** sha256:c906e76a6c04bed8a2026014ee9a8af1df47320650ede9aa26ffa329b0b1238f
**Date :** 2026-11-24
**Cibles :** back, front
**Interface :** reproduire — charte cible (TR-05) — références : artifacts/ui/01_static_content/05_admin_delete/
**Guide back :** guides/back — code-standards.short.md (BACK-STD) — universel ; architecture.short.md (BACK-ARC) — universel ; exception-handling.short.md (BACK-EXC) — universel ; getting-started.short.md (BACK-GEN) — universel ; request-lifecycle.short.md (BACK-RLC) — endpoint ; create-controller.short.md (BACK-CTL) — endpoint ; api-reference.short.md (BACK-API) — endpoint ; create-service.short.md (BACK-SVC) — service ; logging.short.md (BACK-LOG) — service ; jwt-auth.short.md (BACK-AUTH) — accès `ROLE_ADMIN` ; testing.short.md (BACK-TST) — tests ; tdd-conventions.short.md (BACK-TDD) — tests
**Guide front :** guides/front — code-standards.short.md (FRONT-STD) — universel ; code-documentation.short.md (FRONT-DOC) — universel ; architecture.short.md (FRONT-ARC) — universel ; getting-started.short.md (FRONT-GEN) — universel ; features.short.md (FRONT-FEA) — composant ; state-management.short.md (FRONT-STA) — hook ; api-integration.short.md (FRONT-API) — api-client ; styling.short.md (FRONT-STY) — composant, style ; testing.short.md (FRONT-TST) — tests ; tdd-conventions.short.md (FRONT-TDD) — tests ; mocking-strategies.short.md (FRONT-MOC) — tests

**Prérequis :** features `01_content_lookup` (entité `StaticContent`, `systemKey`, migration et données reprises), `02_public_page` (`StaticContentFixtures` : 6 modèles + 2 pages, base des tests) et `04_admin_list` (socle d'authentification JWT / `ROLE_ADMIN`, `GET /api/admin/static-contents`, route `/admin/static-contents`, tableau d'administration) livrées. Les fichiers livrés par ces features sont cités par leurs chemins du contrat commun, sans numéro de ligne (ils n'existent pas encore dans les cibles).

**Écarts au legacy (arbitrés) :**
- `05_admin_delete#E01` — *Reproduire*, recommandation « Sans objet (TR-03) » : la suppression par lien GET disparaît avec le passage à `DELETE /api/admin/static-contents/{id}` authentifié par jeton (delta « À supprimer »). Aucun AC de caractérisation : le défaut D2 n'est pas reproductible dans la cible, et `RA-05_admin_delete-03` (*à confirmer*) n'est pas figé.
- `05_admin_delete#E02` — *Corriger* : refus explicite (403) d'une suppression de modèle d'e-mail, le bouton restant absent de la liste → AC-T01-04, AC-T02-01.

**Écran touché :** `admin-contenus` (partagé avec `04_admin_list`). Cette feature ne construit que le bouton Delete de la ligne et sa boîte de confirmation ; T02 est la seule et dernière tâche de l'écran pour l'état `apres-suppression` et porte l'AC « écran entier ».

## Back

### T01 — Créer l'endpoint `DELETE /api/admin/static-contents/{id}`

**Cible :** back
**Type de test :** integration (service, vraie base), integration fonctionnelle HTTP (`WebTestCase`)

**Description :** Supprime un contenu statique identifié par son UUID (TR-08), pour un administrateur authentifié par JWT (TR-01, TR-03). Remplace la branche `?d=<id>` du legacy (`admin/static-content-list.php:20-23`, R8), avec deux changements : un modèle d'e-mail (contenu portant une `systemKey`, `01_content_lookup#E04`, R7) est refusé par un 403 explicite au lieu d'être ignoré en silence (E02), et un identifiant inconnu répond 404 au lieu de rien (TR-04). La règle « modèle non supprimable » vit dans le service ; le contrôleur délègue et répond 204 par le `ControllerHelper`. Prérequis : features `01_content_lookup`, `02_public_page` (`StaticContentFixtures`) et `04_admin_list` livrées.

**Fichiers :**
- `work/target-back/src/Service/StaticContentService.php` (livré par 01/04) — ajoute `deleteStaticContent(string $id)` : charge le contenu (404 si absent), refuse un modèle d'e-mail (`systemKey` non nulle) par `ForbiddenException` avant toute mutation, sinon `remove()` + `flush()` ; journalise début, refus (WARNING) et fin de la suppression.
- Contrôleur d'administration des contenus livré par 04 (`work/target-back/src/Controller/…`, nom fixé par le plan 04) — ajoute l'action `delete` routée `DELETE /api/admin/static-contents/{id}` (chemin complet, sans `name`), qui appelle le service et retourne `noContentResponse()`.
- `work/target-back/src/Helper/ControllerHelper.php:95-98` — réutilisé : `noContentResponse()` produit le 204.
- `work/target-back/src/Exception/ForbiddenException.php:10-19` — réutilisée : type `forbidden_error`, statut 403.
- `work/target-back/src/Exception/NotFoundException.php:10-19` — réutilisée : type `not_found_error`, statut 404.
- `work/target-back/src/Exception/ErrorMessages.php:7-38` — ajoute les codes `static_content_not_found` (« Static content not found ») et `email_template_not_deletable` (« Email templates cannot be deleted ») ; `static_content_not_found` est réutilisé s'il a déjà été ajouté par 02/04.
- `work/target-back/src/EventSubscriber/ExceptionSubscriber.php:59-80` — réutilisé : formate les erreurs `{ type, code, message, details }`.
- `work/target-back/config/packages/security.yaml` (modifié par 04, `access_control` `^/api/admin` → `ROLE_ADMIN`) — réutilisé tel quel : couvre la nouvelle route, aucune modification.
- `work/target-back/tests/Integration/StaticContentDeleteIntegrationTest.php` *(create)* — tests du service sur la vraie base (suppression, refus d'un modèle, inconnu).
- Test fonctionnel du contrôleur d'administration livré par 04 (`work/target-back/tests/Functional/…ControllerTest.php`) — ajoute les cas HTTP de la suppression (204, 401, 403 rôle, 403 modèle, 404).

**Schémas :**
- Request : `DELETE /api/admin/static-contents/{id}` — `id` UUID (chaîne) en paramètre de chemin ; en-tête `Authorization: Bearer <accessToken>` ; aucun corps.
- Response success : `204 No Content`, corps vide.
- Response erreurs (format BACK-API-06) :
  - `401` — sans jeton ou jeton invalide : `{ "type": "authentication_error", "code": "authentication_required" | "invalid_jwt_token", "message": string }`.
  - `403` — utilisateur sans `ROLE_ADMIN` : `{ "type": "forbidden_error", "code": "access_denied", "message": "Cannot access this resource" }`.
  - `403` — contenu modèle d'e-mail : `{ "type": "forbidden_error", "code": "email_template_not_deletable", "message": "Email templates cannot be deleted", "details": { "static_content_id": string, "system_key": string } }`.
  - `404` — UUID inconnu : `{ "type": "not_found_error", "code": "static_content_not_found", "message": "Static content not found", "details": { "static_content_id": string } }`.

**Fixtures :**
- `StaticContentFixtures` livrée par le plan `02_public_page` (`work/target-back/src/DataFixtures/StaticContentFixtures.php`), réutilisée sans être redéfinie : les 6 modèles d'e-mails avec leur `systemKey` (`ad-activation-email`, `ad-sending-email`, `user-registration-email`, `user-lost-pasword-email`, `ad-response-email`, `abuse-report`) et les pages « Terms of Use » (`terms-of-use`) et « Privacy Policy » (`privacy-policy`) sans `systemKey`. Les tests ne s'appuient pas sur les données de la migration : la purge des fixtures vide `static_content`.
- Administrateur de départ de la fixture 04 (`ROLE_ADMIN`, identifiants par variables d'environnement) et son jeton obtenu par `POST /api/login`.
- Un utilisateur `ROLE_USER` créé dans le `setUp()` du test fonctionnel, et son jeton.
- Un UUID v4 valide absent de la table, pour le cas 404.
- Fixtures purgées et rechargées dans `setUp()` (BACK-TST-12), `StaticContentFixtures` comprise.

**Acceptance criteria :**
1. `AC-T01-01` — `DELETE /api/admin/static-contents/{id}` par l'administrateur sur la page « Terms of Use » retourne 204 avec un corps vide (src: RA-05_admin_delete-01)
2. `AC-T01-02` — après AC-T01-01, le contenu n'existe plus en base et `GET /api/admin/static-contents` ne le liste plus, le total `meta.total` diminuant de 1 (src: RA-05_admin_delete-01)
3. `AC-T01-03` — après la suppression d'une page, `GET /api/pages` ne la liste plus et `GET /api/pages/{slug}` avec son slug retourne 404 (src: RA-05_admin_delete-05)
4. `AC-T01-04` — `DELETE /api/admin/static-contents/{id}` sur chacun des 6 modèles d'e-mails retourne 403 avec `type` = `forbidden_error` et `code` = `email_template_not_deletable`, et le modèle est toujours présent en base (src: 05_admin_delete#E02)
5. `AC-T01-05` — `StaticContentService::deleteStaticContent()` sur un modèle d'e-mail lève `ForbiddenException` de code `email_template_not_deletable` sans appeler `remove()` : le nombre de contenus en base est inchangé (src: 05_admin_delete#E02)
6. `AC-T01-06` — `DELETE /api/admin/static-contents/{id}` sur un UUID inconnu retourne 404 avec `type` = `not_found_error` et `code` = `static_content_not_found` (src: TR-04)
7. `AC-T01-07` — `DELETE /api/admin/static-contents/{id}` sans en-tête `Authorization` retourne 401 et le contenu est toujours présent en base (src: TR-03)
8. `AC-T01-08` — `DELETE /api/admin/static-contents/{id}` avec le jeton d'un utilisateur `ROLE_USER` retourne 403 avec `code` = `access_denied`, et le contenu est toujours présent en base (src: RA-05_admin_delete-04)
9. `AC-T01-09` — la suppression réussie journalise un message statique de fin au niveau INFO avec `static_content_id` et `deleted_by` dans le contexte ; le refus d'un modèle journalise un WARNING avant l'exception (src: delta)

**Règles applicables :** `BACK-CTL-02`, `BACK-CTL-09`, `BACK-CTL-10`, `BACK-CTL-11`, `BACK-CTL-13`, `BACK-CTL-15`, `BACK-CTL-17`, `BACK-API-01`, `BACK-API-06`, `BACK-API-08`, `BACK-API-13`, `BACK-SVC-05`, `BACK-SVC-07`, `BACK-SVC-16`, `BACK-SVC-17`, `BACK-SVC-18`, `BACK-EXC-03`, `BACK-EXC-10`, `BACK-EXC-11`, `BACK-EXC-18`, `BACK-EXC-19`, `BACK-EXC-20`, `BACK-EXC-21`, `BACK-LOG-01`, `BACK-LOG-02`, `BACK-LOG-08`, `BACK-STD-14`, `BACK-STD-15`, `BACK-TST-02`, `BACK-TST-03`, `BACK-TST-05`, `BACK-TST-06`, `BACK-TST-12`, `BACK-TDD-12`

## Front

### T02 — Ajouter le bouton Delete, sa confirmation et le rafraîchissement de la liste d'administration

**Cible :** front
**Type de test :** integration (RTL + MSW), visual

**Dépend de :** T01 (consomme `DELETE /api/admin/static-contents/{id}`) ; feature `04_admin_list` livrée (tableau, hook de liste et route `/admin/static-contents`).

**Description :** Sur la liste `/admin/static-contents`, chaque ligne qui n'est pas un modèle d'e-mail (`isEmailTemplate` = `false`) reçoit, après « Edit », un bouton « Delete ». Le clic ouvre une boîte de dialogue du design system (`alert-dialog`) qui remplace le `confirm('Are you sure to delete?')` du legacy (TR-06, `admin/static-content-list.php:70`). Sur confirmation, le front appelle `DELETE /api/admin/static-contents/{id}` (jeton ajouté par le client API), puis invalide les requêtes de liste : la liste se réaffiche sans la ligne, **sans aucun message de succès** (comportement legacy reproduit, R8). L'annulation ferme la boîte sans requête. Tâche unique et dernière de l'écran `admin-contenus` pour l'état `apres-suppression` : elle porte l'AC « écran entier ».

**Fichiers :**
- `work/target-front/src/api/static-contents.ts` (livré par 02/04) — ajoute la méthode `delete(id)` de l'objet API des contenus, qui appelle `DELETE /api/admin/static-contents/{id}` via `apiClient.delete`.
- `work/target-front/src/lib/api-client.ts:271` — réutilisé : `delete<T>()` ; l'en-tête `Authorization: Bearer` est ajouté par l'intercepteur (`src/lib/api-client.ts:77-87`) et un 401 déconnecte (`src/lib/api-client.ts:90-101`).
- `work/target-front/src/hooks/use-static-contents.ts` (livré par 02/04) — ajoute `useDeleteStaticContent()` (mutation) qui, au succès, invalide les clés de liste d'administration (`staticContentKeys.lists()` ou équivalent posé par 04), sans notification.
- `work/target-front/src/features/static-content/delete-static-content-button.tsx` *(create)* — composant métier : bouton « Delete » + `AlertDialog` de confirmation, déclenche la mutation sur « OK », ferme la boîte à la fin de la mutation.
- `work/target-front/src/components/ui/alert-dialog.tsx:7-143` — réutilisé : `AlertDialog`, `AlertDialogTrigger`, `AlertDialogContent`, `AlertDialogDescription`, `AlertDialogFooter`, `AlertDialogAction`, `AlertDialogCancel`.
- Tableau d'administration livré par 04 (`work/target-front/src/features/static-content/…`) — insère `DeleteStaticContentButton` dans la cellule Operations des lignes non-modèles, après « Edit ».
- `work/target-front/tests/mocks/handlers.ts` (créé par une feature précédente, sinon *(create)*) — ajoute le handler MSW de `DELETE /api/admin/static-contents/{id}` (204 ; 403 `email_template_not_deletable` pour un modèle).
- `work/target-front/tests/integration/static-content-admin-delete.integration.test.tsx` *(create)* — scénarios ouverture/annulation/confirmation et rafraîchissement de la liste.
- `work/target-front/tests/utils/test-utils.tsx:15-37` et `work/target-front/tests/utils/msw-utils.ts:31-50` — réutilisés : wrapper `BrowserRouter` + `QueryClient(retry: false)` et serveur MSW.

**Schémas :**
- Composant exposé : `DeleteStaticContentButton` — props `{ staticContentId: string }` ; rend un `button` d'intitulé « Delete » (variant `destructive`) ; boîte `alertdialog` de description « Are you sure to delete? », actions « Cancel » et « OK ».
- Appel consommé : `DELETE /api/admin/static-contents/{id}` → 204 (voir T01).

**Fixtures :**
- MSW : `GET /api/admin/static-contents?page=1&limit=10` renvoie d'abord 8 lignes (6 modèles `isEmailTemplate: true`, « Terms of Use » et « Privacy Policy » `isEmailTemplate: false`), puis, après la suppression, les 7 restantes.
- MSW : `DELETE /api/admin/static-contents/{id}` → 204 et enregistre les appels reçus (méthode, id, en-tête `Authorization`).
- Store d'authentification (04) initialisé avec un administrateur et un jeton dans `localStorage` (`auth-token`).
- Visuel : application et API cible lancées avec les données reprises ; scénario de la référence (`ui/01_static_content/05_admin_delete/scenarios/admin-contenus.mjs`, état `apres-suppression`) : créer un contenu jetable, le supprimer depuis la liste en confirmant, revenir sur la liste.

**Acceptance criteria :**
1. `AC-T02-01` — dans la liste, un bouton « Delete » figure sur chaque ligne `isEmailTemplate: false` et sur aucune des 6 lignes de modèle d'e-mail (src: 05_admin_delete#E02)
2. `AC-T02-02` — un clic sur « Delete » ouvre une boîte de rôle `alertdialog` affichant « Are you sure to delete? » avec les actions « Cancel » et « OK », sans envoyer de requête `DELETE` (src: TR-06)
3. `AC-T02-03` — un clic sur « Cancel » ferme la boîte, aucune requête `DELETE /api/admin/static-contents/{id}` n'est émise et la ligne reste affichée (src: TR-06)
4. `AC-T02-04` — un clic sur « OK » émet une seule requête `DELETE /api/admin/static-contents/{id}` avec l'UUID de la ligne et l'en-tête `Authorization: Bearer <jeton>` (src: TR-03)
5. `AC-T02-05` — après la réponse 204, la boîte se ferme, `GET /api/admin/static-contents` est rappelé et la ligne supprimée n'est plus affichée (src: RA-05_admin_delete-01)
6. `AC-T02-06` — après la suppression, aucun message de succès n'est affiché : ni toast, ni élément de rôle `status` ou `alert`, ni texte contenant « deleted » (src: delta)
7. `AC-T02-07` — l'écran admin-contenus dans l'état apres-suppression correspond à sa référence, pour le bouton Delete des lignes (src: ui:admin-contenus-apres-suppression)
8. `AC-T02-08` — l'écran admin-contenus dans l'état apres-suppression correspond à sa référence, écran entier (src: ui:admin-contenus-apres-suppression)

**Règles applicables :** `FRONT-FEA-02`, `FRONT-FEA-05`, `FRONT-FEA-06`, `FRONT-FEA-07`, `FRONT-STA-01`, `FRONT-STA-04`, `FRONT-STA-06`, `FRONT-API-06`, `FRONT-API-07`, `FRONT-STD-01`, `FRONT-STD-13`, `FRONT-STD-14`, `FRONT-STD-16`, `FRONT-STY-01`, `FRONT-STY-08`, `FRONT-STY-09`, `FRONT-ARC-07`, `FRONT-TST-02`, `FRONT-TST-07`, `FRONT-TST-11`, `FRONT-TST-15`, `FRONT-TST-16`, `FRONT-MOC-04`, `FRONT-MOC-05`, `FRONT-MOC-07`

## Points signalés

- **BACK-SVC-07** prescrit une `DomainException` (422) quand une suppression est interdite ; l'écart arbitré `05_admin_delete#E02` et le contrat imposent 403 (`ForbiddenException`). Le plan suit E02 ; BACK-SVC-07 n'est cité que pour la vérification avant suppression et le `remove()` + `flush()`.
- **Type d'erreur 403** : le back produit `forbidden_error` (`src/Exception/ForbiddenException.php:18`, FRONT-API-11) alors que BACK-API-08, `src/types/api.ts:32-33` et `src/lib/error-handler.ts:71` attendent `forbidden`. Sans effet sur T02 (le bouton est absent pour les modèles, aucun message n'est affiché), mais à aligner dans le front.
- **FRONT-ARC-09** décrit les mutations avec mise à jour optimiste et rollback ; le Mapping cible demande l'invalidation de la liste. Le plan retient l'invalidation après succès (FRONT-STA-05), plus fidèle au legacy (la liste se recharge) ; FRONT-ARC-09 n'est pas cité.
- **FRONT-FEA-02** montre `confirm()` en exemple ; TR-06 le remplace par l'`alert-dialog` du design system.
- Le contrat ne nomme ni le contrôleur d'administration (back) ni le composant de tableau (front) livrés par 04 : T01 et T02 les citent par leur rôle, à rattacher au nom fixé par le plan 04.
