# Tasks — Contenus statiques et modèles d'e-mails / Liens de pied de page

**Mode :** migration
**Source :** artifacts/migrations/01_static_content.md
**Source section hash :** sha256:7c21f723b44e181a082290ed0ff217ada3b91576ca0d61bcb516148b162399b8
**Date :** 2026-11-24
**Cibles :** back, front
**Interface :** reproduire — charte cible (TR-05) — références : artifacts/ui/01_static_content/03_footer_links/
**Guide back :** guides/back — code-standards.short.md (BACK-STD, `*`), architecture.short.md (BACK-ARC, `*`), exception-handling.short.md (BACK-EXC, `*`), getting-started.short.md (BACK-GEN, `*`), request-lifecycle.short.md (BACK-RLC, endpoint), create-controller.short.md (BACK-CTL, controller), api-reference.short.md (BACK-API, endpoint), create-repository.short.md (BACK-REP, repository), create-service.short.md (BACK-SVC, service), create-entity.short.md (BACK-ENT, entity — champ `createdAt`), database-setup.short.md (BACK-DB, migration), testing.short.md (BACK-TST, test-integration), tdd-conventions.short.md (BACK-TDD, test-integration)
**Guide front :** guides/front — code-standards.short.md (FRONT-STD, `*`), code-documentation.short.md (FRONT-DOC, `*`), architecture.short.md (FRONT-ARC, `*`), getting-started.short.md (FRONT-GEN, `*`), features.short.md (FRONT-FEA, component, layout), state-management.short.md (FRONT-STA, hook), api-integration.short.md (FRONT-API, api-client), styling.short.md (FRONT-STY, style, layout), testing.short.md (FRONT-TST, test-component), tdd-conventions.short.md (FRONT-TDD, test-component), mocking-strategies.short.md (FRONT-MOC, test-component)
**Contrat commun :** contrat-01_static_content (décisions de session du 2026-11-24)

**Prérequis :** features `01_content_lookup` (entité `StaticContent`, clé `systemKey`, slug unique, migration des données legacy) et `02_public_page` (`GET /api/pages/{slug}`, route `/pages/:slug`, fichiers front `src/types/static-content.ts`, `src/api/static-contents.ts`, `src/hooks/use-static-contents.ts`) livrées. Ce plan ne refait rien de `02_public_page` : il étend ses fichiers.

**Écarts appliqués :** aucun écart propre à la feature ; `01_content_lookup#E04` (exclusion des modèles par leur clé système) et `01_content_lookup#E01` (slug unique, donc plus de lien en double — remplace `RA-03_footer_links-04`, *à confirmer*, qui n'est pas figé). Transpositions TR-01, TR-02, TR-05, TR-06, TR-08.

**Décisions de planification :**
- Ordre « legacy » = ordre d'insertion (R6, par identifiant). Les UUID (TR-08) n'étant pas ordonnés, le tri est `createdAt` croissant puis `title` croissant (contrat commun). Le contrat ne liste pas `createdAt` dans l'entité : T01 l'ajoute s'il n'a pas été livré par 01, et le renseigne pour les contenus repris dans l'ordre de leurs identifiants legacy (modèles 1 à 6, puis « Terms of Use » (7), puis « Privacy Policy » (8)). Sans cela, des contenus repris de même `createdAt` seraient triés par titre et « Privacy Policy » passerait devant « Terms of Use », contre la référence.
- Le pied de page liste **tous** les contenus hors modèles (R6) : `GET /api/pages` n'est pas paginé par la limite par défaut de `SearchDto` (10, `src/Dto/SearchDto.php:9`). Collection non bornée → AC de budget ; le budget retenu (200 contenus, 500 ms) est validé par l'utilisateur le 2026-11-24.
- La ligne de copyright « ©2004-<année> Classified Ads Script » fait partie de la référence (`#footer`, `templates/layout/page-footer.php:21`) ; elle relève du layout général (`main.md §07_layout`) mais le pied de page n'étant construit que par T02, T02 la porte pour que l'AC « écran entier » soit tenable.

## Back

### T01 — Créer l'endpoint `GET /api/pages` (liens de pied de page)

**Cible :** back
**Type de test :** integration
**Dépend de :** prérequis 01 et 02 (aucune tâche de ce plan)

**Description :** Exposer publiquement la liste des contenus qui ne sont pas des modèles d'e-mails (`systemKey` nul, 01#E04), dans l'ordre d'insertion legacy, pour alimenter le pied de page (R6 ; `admin/include/common.php:42`). Remplace le filtre legacy `id>6` par la clé système. Ajoute au besoin le champ `createdAt` qui porte cet ordre (TR-08). Aucune pagination effective : tous les contenus hors modèles sont rendus.

**Fichiers :**
- `src/Entity/StaticContent.php` (livré par 01) — ajoute `createdAt` (`DateTimeImmutable`, non nul, renseigné à la construction) s'il n'existe pas déjà ; aucune autre modification.
- `migrations/Version<horodatage>.php` *(create, seulement si `createdAt` est ajouté)* — ajoute la colonne `created_at` et la renseigne pour les contenus repris, en valeurs strictement croissantes dans l'ordre des identifiants legacy (6 modèles, `terms-of-use`, `privacy-policy`).
- `src/Repository/StaticContentRepository.php` (livré par 01) — ajoute une méthode métier `findPages()` : contenus à `systemKey` nul, triés `createdAt` puis `title` croissants, sans limite, retournant un `Paginator`.
- `src/Service/StaticContentService.php` (livré par 01) — ajoute `listPages()` qui délègue au repository.
- Contrôleur public portant `GET /api/pages/{slug}` (livré par 02, `src/Controller/PageController.php` attendu) — ajoute l'action `search` routée `GET /api/pages`, réponse par `okCollectionResponse` (`src/Helper/ControllerHelper.php:61-78`).
- `config/packages/security.yaml:10-28` — réutilisé tel quel : `/api/pages` reste hors `access_control` (le socle d'authentification du plan 04 devra le garder public).
- `src/DataFixtures/StaticContentFixtures.php` (livré par 02) — réutilisé tel quel, sans redéfinition : ses 6 modèles et 2 pages sont l'état de départ des tests fonctionnels (la purge de `BACK-TST-12` vide `static_content`, les données de migration ne sont donc pas disponibles en test fonctionnel). Les contenus propres à un cas (AC-T01-04 à -07, -10, -11) sont créés ou supprimés dans le test lui-même.
- `tests/Functional/PageControllerTest.php` (livré par 02) — ajoute les cas de `GET /api/pages`.

**Schémas :**
- Request : `GET /api/pages`, sans corps, sans authentification, sans paramètre requis.
- Response 200 : `{ "data": [ { "title": string (≤ 50), "slug": string (^[a-z0-9-]+$, ≤ 50) }, … ], "meta": { "page": 1, "count": int, "total": int } }` (BACK-API-04) ; `count` = `total` = nombre de contenus hors modèles ; `data` vide si aucun.
- Erreurs : aucune propre à la feature ; erreur serveur au format `{ type, code, message }` (BACK-EXC-14).

**Fixtures :** `StaticContentFixtures` de 02, chargée dans `setUp()` (BACK-TST-12) : les 6 modèles d'e-mails avec leur `systemKey` et les pages « Terms of Use » (`terms-of-use`) puis « Privacy Policy » (`privacy-policy`), dans cet ordre. Si cette fixture donne aux deux pages le même `createdAt`, l'ordre attendu par AC-T01-02 n'est pas garanti : le signaler, ne pas redéfinir la fixture. Ajouts propres au test : 200 contenus sans `systemKey` pour le budget, 10 pour AC-T01-07. AC-T01-09 ne passe pas par les fixtures : c'est un test d'intégration qui joue les migrations Doctrine sur une base de test vide.

**Acceptance criteria :**
1. `AC-T01-01` — `GET /api/pages` sans en-tête `Authorization` retourne 200 (src: `analyses/01_static_content.md` — Droits d'accès, « Voir les liens de pied de page »)
2. `AC-T01-02` — avec la fixture, `data` vaut, dans cet ordre, `{ title: "Terms of Use", slug: "terms-of-use" }` puis `{ title: "Privacy Policy", slug: "privacy-policy" }`, et `meta` vaut `{ page: 1, count: 2, total: 2 }` (src: RA-03_footer_links-01)
3. `AC-T01-03` — aucun des six contenus à `systemKey` non nul n'apparaît dans `data` (src: 01_content_lookup#E04)
4. `AC-T01-04` — un contenu sans `systemKey` dont le titre est « Abuse report » ou le slug `abuse-report-page` apparaît dans `data` : l'exclusion tient à la clé système, pas au titre ni au slug (src: 01_content_lookup#E04)
5. `AC-T01-05` — un contenu sans `systemKey` créé après la fixture apparaît en dernière position de `data` dès la requête suivante (src: RA-03_footer_links-03)
6. `AC-T01-06` — deux contenus de même `createdAt` sont rendus par titre croissant (src: delta)
7. `AC-T01-07` — avec 12 contenus sans `systemKey`, `data` en contient 12 (aucune troncature par la limite par défaut) (src: R6)
8. `AC-T01-08` — chaque `slug` de `data` est distinct (src: 01_content_lookup#E01)
9. `AC-T01-09` — après les migrations Doctrine sur une base vide, `GET /api/pages` rend « Terms of Use » avant « Privacy Policy » (src: TR-08)
10. `AC-T01-10` — sans aucun contenu hors modèles, `GET /api/pages` retourne 200 avec `data` vide et `meta.total` = 0 (src: `analyses/01_static_content.md` — Pages & routes, état « vide »)
11. `AC-T01-11` — avec 200 contenus sans `systemKey`, `GET /api/pages` répond en moins de 500 ms (budget validé par l'utilisateur le 2026-11-24 ; test lent, à isoler) (src: budget)

**Règles applicables :** `BACK-STD-01`, `BACK-STD-02`, `BACK-STD-14`, `BACK-STD-15`, `BACK-ARC-02`, `BACK-ARC-04`, `BACK-ARC-05`, `BACK-RLC-05`, `BACK-CTL-01`, `BACK-CTL-02`, `BACK-CTL-08`, `BACK-CTL-09`, `BACK-CTL-10`, `BACK-CTL-11`, `BACK-CTL-13`, `BACK-CTL-17`, `BACK-API-04`, `BACK-REP-08`, `BACK-REP-12`, `BACK-SVC-17`, `BACK-ENT-14`, `BACK-DB-01`, `BACK-DB-02`, `BACK-EXC-14`, `BACK-TST-03`, `BACK-TST-04`, `BACK-TST-05`, `BACK-TST-06`, `BACK-TST-12`, `BACK-TDD-01`

## Front

### T02 — Afficher les liens de pied de page dans `AppLayout`

**Cible :** front
**Type de test :** component, integration, visual
**Dépend de :** T01

**Description :** Remplacer le pied de page générique d'`AppLayout` par celui du legacy : une ligne de liens, un par contenu rendu par `GET /api/pages`, libellés par le titre, menant à `/pages/:slug` (route de 02), séparés par « | », puis la ligne de copyright (R6 ; `templates/layout/page-footer.php:10-23`). Données servies par une requête TanStack Query mise en cache, présentes sur toutes les pages publiques du layout (TR-06, TR-01). Styles jugés contre les tokens de la cible (TR-05). Dernière (et seule) tâche de l'écran `pied-de-page` : elle porte l'écran entier.

**Fichiers :**
- `src/types/static-content.ts` (livré par 02) — ajoute le schéma zod et le type d'un lien de page (`title`, `slug`) et de sa collection.
- `src/api/static-contents.ts` (livré par 02) — ajoute à l'objet API la méthode de lecture de `GET /api/pages`, validée par le schéma.
- `src/hooks/use-static-contents.ts` (livré par 02) — ajoute la clé `pages` aux query keys et le hook de lecture des liens.
- `src/features/static-content/footer-links.tsx` *(create)* — composant métier : consomme le hook, rend les liens `Link` vers `/pages/:slug` et les séparateurs ; rien si la liste est vide ou en erreur.
- `src/components/layout/app-layout.tsx:16-22` — le `<footer>` générique (« © App. Tous droits réservés. », `bg-gray-800`) devient le pied de page du legacy : `FooterLinks` puis la ligne « ©2004-<année courante> » et le lien « Classified Ads Script » vers `/` ; classes de tokens (`bg-background`, `text-muted-foreground`…) à la place des couleurs en dur.
- `tests/integration/footer-links.integration.test.tsx` *(create)* — cas du composant dans `AppLayout`, MSW sur `GET /api/pages`.
- `tests/mocks/` (handlers MSW, livrés par 02 ou créés ici si absents — importés par `tests/utils/msw-utils.ts:2`) — ajoute le handler de `GET /api/pages`.

**Schémas :**
- Consommé : `GET /api/pages` → `{ data: { title: string; slug: string }[]; meta: { page: number; count: number; total: number } }` (T01).
- Exposé : `FooterLinks` (`src/features/static-content/footer-links.tsx`), sans prop requise.

**Fixtures :** handler MSW de `GET /api/pages` rendant « Terms of Use » / `terms-of-use` puis « Privacy Policy » / `privacy-policy` ; variantes : liste vide, réponse 500.

**Acceptance criteria :**
1. `AC-T02-01` — sur une page rendue dans `AppLayout`, le pied de page affiche les liens « Terms of Use » puis « Privacy Policy », dans l'ordre de `data` (src: RA-03_footer_links-01)
2. `AC-T02-02` — le lien « Terms of Use » a pour cible `/pages/terms-of-use` et « Privacy Policy » `/pages/privacy-policy` (src: TR-01)
3. `AC-T02-03` — un clic sur « Terms of Use » affiche la route `/pages/terms-of-use` (src: SC-03_footer_links-01)
4. `AC-T02-04` — deux liens consécutifs sont séparés par exactement un « | » ; aucun « | » avant le premier ni après le dernier lien (src: R6)
5. `AC-T02-05` — avec une liste vide, le pied de page n'affiche aucun lien ni séparateur et la ligne de copyright reste affichée (src: `analyses/01_static_content.md` — Pages & routes, état « vide »)
6. `AC-T02-06` — si `GET /api/pages` répond 500, la page reste affichée, sans lien ni message d'erreur dans le pied de page (src: TR-06)
7. `AC-T02-07` — le pied de page affiche « ©2004-<année courante> » suivi du lien « Classified Ads Script » vers `/` (src: ui:pied-de-page-defaut)
8. `AC-T02-08` — deux pages successives du layout n'émettent qu'une requête `GET /api/pages` dans la durée de fraîcheur du cache (src: delta)
9. `AC-T02-09` — l'écran pied-de-page dans l'état defaut correspond à sa référence, écran entier (src: ui:pied-de-page-defaut)

**Règles applicables :** `FRONT-STD-01`, `FRONT-STD-02`, `FRONT-STD-13`, `FRONT-STD-14`, `FRONT-STD-16`, `FRONT-DOC-01`, `FRONT-ARC-06`, `FRONT-ARC-07`, `FRONT-FEA-01`, `FRONT-FEA-05`, `FRONT-FEA-07`, `FRONT-STA-01`, `FRONT-STA-04`, `FRONT-STA-06`, `FRONT-API-06`, `FRONT-API-07`, `FRONT-API-14`, `FRONT-STY-01`, `FRONT-STY-02`, `FRONT-STY-04`, `FRONT-STY-09`, `FRONT-TST-02`, `FRONT-TST-07`, `FRONT-TST-11`, `FRONT-TST-13`, `FRONT-TST-15`, `FRONT-TST-16`, `FRONT-TDD-02`, `FRONT-MOC-07`, `FRONT-MOC-15`
