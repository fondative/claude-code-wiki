# Tasks — Contenus statiques et modèles d'e-mails / Page publique de contenu

**Mode :** migration
**Source :** artifacts/migrations/01_static_content.md
**Source section hash :** sha256:ae30712445410ed200356671145e42c51d069d3fd23a3dd874d08949f1f798d6
**Date :** 2026-11-24
**Cibles :** back, front
**Interface :** reproduire — charte cible (TR-05) — références : artifacts/ui/01_static_content/02_public_page/
**Guide back :** guides/back — code-standards.short.md (BACK-STD, `*`), architecture.short.md (BACK-ARC, `*`), exception-handling.short.md (BACK-EXC, `*`), getting-started.short.md (BACK-GEN, `*`), request-lifecycle.short.md (BACK-RLC, controller/endpoint), create-controller.short.md (BACK-CTL, controller/endpoint), api-reference.short.md (BACK-API, endpoint), create-entity.short.md (BACK-ENT, entity — groupes de sérialisation de la réponse), database-setup.short.md (BACK-DB, db — fixture des contenus), testing.short.md (BACK-TST, test-integration), tdd-conventions.short.md (BACK-TDD, test-unit/test-integration)
**Guide front :** guides/front — code-standards.short.md (FRONT-STD, `*`), architecture.short.md (FRONT-ARC, `*`), getting-started.short.md (FRONT-GEN, `*`), routing.short.md (FRONT-RTE, page/route), features.short.md (FRONT-FEA, page/layout/component), state-management.short.md (FRONT-STA, hook), api-integration.short.md (FRONT-API, api-client), styling.short.md (FRONT-STY, style/component), testing.short.md (FRONT-TST, test-component), tdd-conventions.short.md (FRONT-TDD, test-component), mocking-strategies.short.md (FRONT-MOC, test-component)

**Prérequis :** feature `01_content_lookup` livrée : entité `App\Entity\StaticContent` (UUID, `title`, `slug` unique, `content`, `systemKey`), `App\Repository\StaticContentRepository`, `App\Service\StaticContentService::getContentBySlug()` (lève `NotFoundException('static_content_not_found')`, code ajouté à `ErrorMessages` par 01), migration Doctrine avec reprise des données (6 modèles et pages « Terms of Use », « Privacy Policy »).
**Hors périmètre :** le pied de page des liens de contenus (feature `03_footer_links`) ; le socle d'authentification (feature `04_admin_list`), qui devra laisser `GET /api/pages/{slug}` public.
**Écarts traités :** E01 `Corriger` (404 et page `not-found`), E02 `Reproduire` (lecture publique des modèles, AC de caractérisation), E03 `Corriger` (HTML assaini). Aucun écart `À arbitrer`.
**Décision de plan :** sur un 404, la page rend le composant de la route `not-found` existante (`src/app/routes/not-found.tsx`) à la place du contenu, URL inchangée : la route `not-found` est la route joker `*` (`src/app/router.tsx:18-21`), elle n'a pas de chemin vers lequel rediriger. Décision utilisateur du 2026-11-24 : la page `not-found` passe en anglais, comme les textes legacy (contrat) — titre « Page not found », texte « The page you are looking for does not exist. », lien « Back to home » vers `/` ; le plan 07 s'appuie sur ce composant. La référence `slug-inconnu` est annotée dans `index.json` (`ecart: E01`) : sa zone de contenu ne se compare pas, seul le reste de l'écran.

## Back

### T01 — Créer l'endpoint public `GET /api/pages/{slug}`

**Cible :** back
**Type de test :** integration
**Dépend de :** aucune (prérequis : feature `01_content_lookup`)

**Description :** exposer à tout visiteur, sans authentification, la lecture d'un contenu par son slug (TR-01), pour remplacer `static-content.php?slug=…`. Un slug inconnu répond 404 au format d'erreur du guide au lieu d'un 200 vide (E01, TR-04). Les modèles d'e-mails restent lisibles par leur slug, texte brut et variables non substituées, comme le legacy (E02 `Reproduire`, RA-02_public_page-04). Le texte est renvoyé tel qu'enregistré : l'assainissement se fait à l'affichage (T02, E03). La tâche livre aussi `StaticContentFixtures`, qui recharge les 8 contenus legacy après la purge des tests fonctionnels ; les plans 03 à 07 s'appuient dessus.

**Fichiers :**
- `src/Controller/PageController.php` *(create)* — action `show` routée `GET /api/pages/{slug}`, sans préfixe ni nom de route ; délègue la lecture au service et répond par `ControllerHelper::okResponse()` (`src/Helper/ControllerHelper.php:48-53`, groupe `default` posé `:30`).
- `src/Service/StaticContentService.php` (livré par 01) — réutilisé sans modification : `getContentBySlug(string $slug): StaticContent`, qui lève `NotFoundException('static_content_not_found', ['slug' => …])` sur un slug inconnu ; le controller l'appelle et laisse l'`ExceptionSubscriber` produire le 404.
- `src/Entity/StaticContent.php` (livré par 01) — vérifier que `id`, `title`, `slug`, `content` portent le groupe `default` et que `systemKey` ne le porte pas (la réponse publique n'expose pas la clé système).
- `src/DataFixtures/StaticContentFixtures.php` *(create)* — livrable ferme : fixture dédiée à l'entité, qui recharge les 8 contenus legacy que seule la migration Doctrine insère (la purge `--purge-with-truncate` des tests fonctionnels vide la table) : les 6 modèles d'e-mails avec leur `systemKey` et leurs textes de `db-install.sql:188-193` (CR LF réels, `$variables` non interpolées), puis les 2 pages « Terms of Use » (`terms-of-use`) et « Privacy Policy » (`privacy-policy`) de `db-sample.sql:88-89` ; `createdAt` **strictement croissants** dans l'ordre legacy — les 6 modèles (identifiants 1 à 6), puis « Terms of Use », puis « Privacy Policy » — posés explicitement par la fixture (le callback `PrePersist` de l'entité ne doit pas les écraser), comme la migration de 01 ; références exposées en constantes publiques. Socle de données des tests fonctionnels des features 03 à 07.
- `src/DataFixtures/AppFixtures.php:10-16` — inchangé (squelette vide) ; `StaticContentFixtures` est une fixture autonome découverte par le bundle.
- `tests/Functional/PageControllerTest.php` *(create)* — tests HTTP de l'endpoint (WebTestCase, fixtures rechargées dans `setUp()`).

**Schémas :**
- Request : `GET /api/pages/{slug}` — `slug` : chaîne, segment de chemin ; aucun corps, aucun en-tête `Authorization` requis.
- Response 200 : `{ "id": string (UUID), "title": string (≤ 50), "slug": string (≤ 50), "content": string (texte libre tel qu'enregistré, `\r\n` compris) }` — aucune autre clé.
- Response 404 : `{ "type": "not_found_error", "code": "static_content_not_found", "message": "Static content not found", "details": { "slug": string } }`.

**Fixtures :** `StaticContentFixtures` rechargée dans `setUp()` : 6 modèles (`ad-activation-email`, `ad-sending-email`, `user-registration-email`, `user-lost-pasword-email`, `ad-response-email`, `abuse-report`, `systemKey` égale au slug, textes de `db-install.sql:188-193`) et 2 pages à `systemKey` nulle — `terms-of-use` (titre « Terms of Use », texte `<h3>Term of Use</h3>\r\n\r\nLorem ipsum…` de `db-sample.sql:88`) et `privacy-policy` (titre « Privacy Policy », `db-sample.sql:89`). Aucun utilisateur ni jeton.

**Acceptance criteria :**
1. `AC-T01-01` — `GET /api/pages/terms-of-use` retourne 200 avec `title` = « Terms of Use », `slug` = « terms-of-use », `id` au format UUID et `content` identique au texte enregistré, retours à la ligne `\r\n` compris (src: TR-01)
2. `AC-T01-02` — la réponse 200 de `GET /api/pages/terms-of-use` a exactement les clés `id`, `title`, `slug`, `content` : `systemKey` n'y figure pas (src: §02_public_page Mapping cible)
3. `AC-T01-03` — `GET /api/pages/absent-xyz-0` retourne 404 avec `type` = « not_found_error », `code` = « static_content_not_found » et `details.slug` = « absent-xyz-0 » (src: 02_public_page#E01)
4. `AC-T01-04` — `GET /api/pages/terms-of-use` envoyé sans en-tête `Authorization` retourne 200 (src: RA-02_public_page-05)
5. `AC-T01-05` — `GET /api/pages/abuse-report` retourne 200 avec `content` = « Abuse report: $site_url/ad.php?id=$adid $report », variables non substituées (src: 02_public_page#E02)
6. `AC-T01-06` — après chargement de `StaticContentFixtures` sur une table purgée, la table compte 8 contenus : 6 à `systemKey` non nulle (les 6 modèles, textes identiques à `db-install.sql:188-193`) et 2 à `systemKey` nulle (`terms-of-use`, `privacy-policy`), avec des `createdAt` strictement croissants dans l'ordre legacy : les 6 modèles, puis `terms-of-use`, puis `privacy-policy` (src: TR-02)

**Règles applicables :** `BACK-ARC-02`, `BACK-ARC-04`, `BACK-STD-01`, `BACK-STD-10`, `BACK-STD-14`, `BACK-STD-15`, `BACK-CTL-01`, `BACK-CTL-02`, `BACK-CTL-09`, `BACK-CTL-10`, `BACK-CTL-11`, `BACK-CTL-15`, `BACK-CTL-17`, `BACK-RLC-05`, `BACK-RLC-06`, `BACK-API-03`, `BACK-API-06`, `BACK-API-08`, `BACK-ENT-05`, `BACK-DB-02`, `BACK-DB-03`, `BACK-DB-10`, `BACK-EXC-03`, `BACK-EXC-11`, `BACK-EXC-18`, `BACK-EXC-19`, `BACK-EXC-20`, `BACK-EXC-21`, `BACK-TST-03`, `BACK-TST-05`, `BACK-TST-06`, `BACK-TST-12`, `BACK-GEN-11`

## Front

### T02 — Créer la page publique `/pages/:slug` avec rendu assaini du contenu

**Cible :** front
**Type de test :** component, unit, visual
**Dépend de :** T01 (consomme `GET /api/pages/{slug}`)

**Description :** créer la route publique `/pages/:slug` dans `AppLayout` (TR-01, TR-06), qui lit le contenu par `GET /api/pages/{slug}` via TanStack Query, sans jeton (lecture publique, RA-02_public_page-05), et affiche son texte dans la zone de contenu : retours à la ligne rendus comme le `nl2br` legacy (R3), HTML interprété **après assainissement** par liste blanche de balises de mise en forme, scripts, attributs d'événement et URL `javascript:` retirés (E03). Le titre du contenu n'est affiché ni dans la page ni dans le titre de la fenêtre (R5, RA-02_public_page-02). Un 404 de l'API affiche la page `not-found` de la cible (E01), dont les textes passent en anglais (décision utilisateur du 2026-11-24). Les modèles d'e-mails restent affichés en brut (E02 `Reproduire`). Seule tâche de l'écran `page-contenu` : elle porte aussi l'écran entier. Le pied de page de `AppLayout` n'est pas modifié (feature `03_footer_links`).

**Fichiers :**
- `package.json:20-53` — ajout de la dépendance `dompurify` (assainissement HTML ; aucune bibliothèque d'assainissement dans les dépendances actuelles).
- `src/types/static-content.ts` *(create)* — type et schéma zod de la page publique (`id`, `title`, `slug`, `content`).
- `src/api/static-contents.ts` *(create)* — objet `staticContentsApi` avec la lecture publique par slug, appel `apiClient.get` en `skipAuth: true` (`src/lib/api-client.ts:75-88`, `:240-245`) et validation du corps par le schéma zod.
- `src/hooks/use-static-contents.ts` *(create)* — clés de requête hiérarchiques `staticContentKeys` (niveau `page` par slug) et hook `useStaticContentPage(slug)` ; réutilise le client de `src/app/query-client.ts:3-13`.
- `src/lib/render-static-content.ts` *(create)* — utilitaire pur : conversion des retours à la ligne (`\r\n`, `\n`, `\r`) en `<br />` comme `nl2br`, puis assainissement DOMPurify par liste blanche (`h1`–`h6`, `p`, `br`, `strong`, `b`, `em`, `i`, `u`, `ul`, `ol`, `li`, `blockquote`, `a` avec le seul attribut `href`).
- `src/features/static-content/static-content-body.tsx` *(create)* — composant qui rend le HTML assaini dans la zone de contenu ; mise en forme des balises du contenu par classes Tailwind et tokens du thème, sans CSS custom ni valeur en dur.
- `src/app/routes/not-found.tsx:6-15` — textes passés en anglais : titre `<h1>` « Page not found » (`:6`), texte « The page you are looking for does not exist. » (`:7-9`), lien « Back to home » vers `/` (`:10-15`) ; structure et classes inchangées.
- `tests/integration/not-found.integration.test.tsx` *(create)* — test des libellés de la page `not-found` sur une route inconnue.
- `src/app/routes/static-content-page.tsx` *(create)* — page `StaticContentPage` : lit `slug` par `useParams`, loader de préchargement de la requête, rend `StaticContentBody` ; sur une `ApiError` de statut 404, rend le composant `NotFound` de `src/app/routes/not-found.tsx:3-18` ; les autres erreurs remontent à l'`ErrorFallback` existant.
- `src/app/router.tsx:11-16` — ajout de l'enfant `pages/:slug` sous la route `AppLayout`.
- `tests/mocks/server.ts` *(create)* — exporte `handlers` (importé par `tests/utils/msw-utils.ts:2`, absent de la cible) avec le handler de `GET /api/pages/{slug}`.
- `tests/unit/render-static-content.test.ts` *(create)* — tests paramétrés de l'utilitaire.
- `tests/integration/static-content-page.integration.test.tsx` *(create)* — tests de la page sous router et QueryClient, API mockée par MSW.

**Schémas :**
- Consommé : `GET /api/pages/{slug}` — 200 `{ id: string (UUID), title: string, slug: string, content: string }` ; 404 `{ type: "not_found_error", code: "static_content_not_found", message, details: { slug } }` (contrat de T01).
- Route : `/pages/:slug` (enfant de `AppLayout`), paramètre `slug` : chaîne.

**Fixtures :** handlers MSW : `terms-of-use` → 200 avec le texte `<h3>Term of Use</h3>\r\n\r\nLorem ipsum…` (`db-sample.sql:88`), titre « Terms of Use » ; `abuse-report` → 200 avec « Abuse report: $site_url/ad.php?id=$adid $report » ; `absent-xyz-0` → 404 au format de T01 ; un contenu piégé `<p onclick="steal()">ok</p><script>alert(1)</script><img src="x" onerror="steal()"><a href="javascript:steal()">lien</a>` ; un jeton `auth-token` présent dans `localStorage` pour le test de lecture publique.

**Acceptance criteria :**
1. `AC-T02-01` — `/pages/terms-of-use` rend, dans `AppLayout`, un titre de niveau 3 « Term of Use » issu du texte et le paragraphe « Lorem ipsum… » (src: RA-02_public_page-01)
2. `AC-T02-02` — sur `/pages/terms-of-use`, le titre « Terms of Use » n'apparaît nulle part dans la page et `document.title` reste celui du site (src: RA-02_public_page-02)
3. `AC-T02-03` — `renderStaticContent('a\r\nb\nc')` retourne `a<br />` … `b<br />` … `c` : chaque retour à la ligne donne un `<br />`, et la page rend un élément `br` entre « a » et « b » (src: R3)
4. `AC-T02-04` — le contenu piégé rendu sur la page ne contient aucun élément `script`, aucun attribut `onclick` ni `onerror`, aucun `href` en `javascript:` ; le texte « ok » et le libellé « lien » restent affichés (src: 02_public_page#E03)
5. `AC-T02-05` — les balises de mise en forme de la liste blanche (`h3`, `strong`, `em`, `ul`/`li`, `a href="https://…"`) sont conservées et rendues comme éléments HTML (src: 02_public_page#E03)
6. `AC-T02-06` — `/pages/absent-xyz-0`, l'API répondant 404, affiche le titre « Page not found » et le lien « Back to home » de la page `not-found`, et aucune zone de contenu (src: 02_public_page#E01)
7. `AC-T02-07` — `/pages/abuse-report` affiche le texte « Abuse report: $site_url/ad.php?id=$adid $report » tel quel, variables non substituées (src: 02_public_page#E02)
8. `AC-T02-08` — la requête `GET /api/pages/terms-of-use` part sans en-tête `Authorization` même quand un jeton est présent dans `localStorage` (src: RA-02_public_page-05)
9. `AC-T02-09` — l'écran page-contenu dans l'état defaut correspond à sa référence, pour la zone de contenu (src: ui:page-contenu-defaut)
10. `AC-T02-10` — l'écran page-contenu dans l'état slug-inconnu correspond à sa référence, pour l'en-tête et la mise en page autour de la zone de contenu ; la zone de contenu n'est pas comparée (référence annotée `ecart: E01` dans `index.json`), son contenu est vérifié par AC-T02-06 (src: ui:page-contenu-slug-inconnu)
11. `AC-T02-11` — l'écran page-contenu dans l'état modele-email correspond à sa référence, pour la zone de contenu (src: ui:page-contenu-modele-email)
12. `AC-T02-12` — l'écran page-contenu dans l'état defaut correspond à sa référence, écran entier (hors pied de page, livré par `03_footer_links`) (src: ui:page-contenu-defaut)
13. `AC-T02-13` — l'écran page-contenu dans l'état slug-inconnu correspond à sa référence, écran entier hors zone de contenu (annotation `ecart: E01` d'`index.json`) et hors pied de page (livré par `03_footer_links`) (src: ui:page-contenu-slug-inconnu)
14. `AC-T02-14` — l'écran page-contenu dans l'état modele-email correspond à sa référence, écran entier (hors pied de page, livré par `03_footer_links`) (src: ui:page-contenu-modele-email)
15. `AC-T02-15` — une route inconnue (`/route-inexistante`) affiche la page `not-found` avec le titre « Page not found », le texte « The page you are looking for does not exist. » et le lien « Back to home » qui mène à `/` (src: décision utilisateur du 2026-11-24, contrat — textes legacy en anglais)

**Règles applicables :** `FRONT-ARC-06`, `FRONT-ARC-07`, `FRONT-ARC-08`, `FRONT-STD-01`, `FRONT-STD-02`, `FRONT-STD-06`, `FRONT-STD-07`, `FRONT-STD-12`, `FRONT-STD-13`, `FRONT-STD-14`, `FRONT-STD-16`, `FRONT-RTE-04`, `FRONT-RTE-07`, `FRONT-RTE-08`, `FRONT-RTE-10`, `FRONT-FEA-01`, `FRONT-FEA-05`, `FRONT-FEA-06`, `FRONT-FEA-07`, `FRONT-STA-01`, `FRONT-STA-04`, `FRONT-STA-05`, `FRONT-STA-06`, `FRONT-API-01`, `FRONT-API-02`, `FRONT-API-06`, `FRONT-API-07`, `FRONT-API-11`, `FRONT-API-14`, `FRONT-STY-01`, `FRONT-STY-02`, `FRONT-TST-01`, `FRONT-TST-02`, `FRONT-TST-05`, `FRONT-TST-08`, `FRONT-TST-11`, `FRONT-TST-13`, `FRONT-TST-15`, `FRONT-TST-16`, `FRONT-TDD-01`, `FRONT-TDD-03`, `FRONT-MOC-04`, `FRONT-MOC-07`, `FRONT-MOC-16`
