# Migration — Contenus statiques et modèles d'e-mails

- **Module source** : `01_static_content` (analyse `analyses/01_static_content.md`, révision 1 du 2026-11-24)
- **Stack source** : PHP 5.6 procédural, pages rendues côté serveur (templates PHP), MySQL 5.5 en `mysqli` concaténé, session PHP native, garde « administrateur = compte n° 1 »
- **Stack cible** : back Symfony 7.4 (PHP 8.2, Doctrine ORM 3, API JSON, authentification JWT, Symfony Mailer) ; front React 19 (Vite, React Router 7, TanStack Query, react-hook-form + zod, Tailwind 4, composants shadcn/ui)
- **Cibles** : back, front

## Table des matières

- [Transpositions techniques](#transpositions-techniques)
- [Décisions structurantes](#decisions-structurantes)
- [01_content_lookup](#01_content_lookup)
- [02_public_page](#02_public_page)
- [03_footer_links](#03_footer_links)
- [04_admin_list](#04_admin_list)
- [05_admin_delete](#05_admin_delete)
- [06_admin_create](#06_admin_create)
- [07_admin_edit](#07_admin_edit)

## Transpositions techniques

Changements imposés par le seul passage de la stack source à la stack cible, admis sans arbitrage.

- **TR-01 — Rendu serveur → API JSON + application React.** Chaque page PHP devient un appel d'API Symfony et une route React ; les URL changent (`static-content.php?slug=…` → route de la SPA, `admin/static-content-*.php` → routes `/admin/…`). **Conséquence : les anciennes URL des pages et de l'administration ne répondent plus**, un lien externe vers `static-content.php?slug=…` est cassé. Exemple : `static-content.php:10-21`, `admin/static-content-list.php:15-90`.
- **TR-02 — Accès aux données `mysqli` concaténé → Doctrine ORM.** Une entité et son repository remplacent `Table`/`StaticContent` ; les requêtes deviennent paramétrées, la table `static-content` est reprise par une migration Doctrine avec ses données (contenus 1 à 8 et au-delà). Exemple : `admin/include/db-static-content.php:20-45`, `admin/include/db-table.php:54-246` (`main.md §03_db_access`).
- **TR-03 — Session PHP et garde « compte n° 1 » → authentification JWT et rôle `ROLE_ADMIN`.** Les écrans d'administration exigent un jeton portant `ROLE_ADMIN` (`JwtAuthenticator` de la cible) au lieu du test `User::get_id() != 1` ; le jeton n'étant pas envoyé automatiquement par le navigateur, une page tierce ne peut plus déclencher d'action en son nom. Exemple : `admin/static-content-list.php:15-18`, `admin/include/db-user.php:125-128` (`main.md §05_session_auth`).
- **TR-04 — Codes de retour et format d'erreur.** Le legacy répond 200 quoi qu'il arrive, avec une liste `ul.errors` dans la page ; la cible répond par des codes HTTP (422 validation, 401/403 accès, 404 introuvable, 409 conflit) et le format d'erreur JSON du guide back, `{ type, code, message }` avec `details.violations` pour la validation (BACK-API-06 à BACK-API-08 ; exceptions du squelette `ValidationException`, `NotFoundException`, `ForbiddenException`, `ConflictException`), que le front affiche à l'emplacement des erreurs legacy avec les **mêmes textes**. Exemple : `admin/static-content-create.php:89-93`, `static-content.php:14-19`.
- **TR-05 — Charte cible : les styles suivent le design system de la cible.** Le front cible porte un design system (shadcn/ui, tokens Tailwind de `src/index.css`) que le legacy n'a pas (CSS écrites à la main, `main.md` « Interface ») : la structure des écrans se compare au legacy, leurs styles aux tokens de la cible (`tokens.json`, relevés au premier passage d'`implement-tasks`, la cible ne tournant pas encore).
- **TR-06 — Configuration et mise en page communes.** Les variables globales chargées à chaque page (`$statics` du pied de page, compteurs, menu dérivé de `SHOW TABLES`) deviennent un layout React et des appels d'API dédiés ; la confirmation `confirm()` du navigateur devient une boîte de dialogue du design system. Exemple : `admin/include/common.php:40-67`, `admin/page-left.php:6-17` (`main.md §07_layout`, `main.md §01_config`).
- **TR-07 — Pagination PEAR `Pager` → pagination d'API.** La page `pageID` devient des paramètres de page de l'API et un composant de pagination du front ; 10 lignes par page conservées. Exemple : `admin/static-content-list.php:25-32`.
- **TR-08 — MySQL et identifiants entiers → PostgreSQL et identifiants UUID.** La cible tourne sur PostgreSQL (`docker-compose.yml` de la cible, `postgres:16-alpine` ; BACK-ARC-03) et identifie ses ressources par UUID (BACK-API-10) : les contenus repris reçoivent un UUID, les anciens identifiants ne sont pas conservés (les modèles d'e-mails sont repérés par leur clé système, `01_content_lookup#E04`) et les URL d'édition portent l'UUID. **Conséquence : aucun tri ni repérage par l'identifiant entier n'est plus possible**, ce qui oblige le pied de page et la liste d'administration à trier par date de création puis titre, et les modèles d'e-mails à être reconnus par leur clé système (D-A). Exemple : `db-install.sql:175-180`, `admin/static-content-edit.php:17`.

## Décisions structurantes

Choix qui tranchent des écarts dans plusieurs features à la fois ; les tableaux d'écarts y renvoient.

**D-A — Les modèles d'e-mails sont reconnus par une clé système** (`01_content_lookup#E04`). Les six modèles reçoivent à la reprise des données une clé système stable, au lieu d'être repérés par leurs identifiants 1 à 6 ; tout ce qui les distingue des pages s'appuie sur elle. Elle résout `05_admin_delete#E02` (suppression d'un modèle refusée en 403) et `07_admin_edit#E02` (slug d'un modèle en lecture seule), et elle exclut les modèles du pied de page (`03_footer_links`). Conséquence assumée : un contenu créé depuis l'administration n'est jamais un modèle d'e-mail.

**D-B — Le slug est unique et restreint aux minuscules, chiffres et tirets** (`01_content_lookup#E01`). Un slug déjà pris est refusé en création comme en modification (409, « This slug is already used. »), et seul `^[a-z0-9-]+$` est accepté, message « Invalid slug! » inchangé. Elle résout `06_admin_create#E05`, et s'applique à la modification (`07_admin_edit`). La restriction des caractères est un arbitrage de l'utilisateur du 2026-11-24. Conséquence assumée : un slug en majuscules ou avec `_`, accepté par le legacy, ne peut plus être saisi.

**D-C — Une ressource introuvable répond 404 et affiche la page « introuvable » de la cible** (`02_public_page#E01`). L'API répond 404 au lieu d'une page vide en 200, et le front affiche la page `not-found` de la cible, en anglais comme les textes du legacy (arbitrage de l'utilisateur du 2026-11-24). Elle résout `07_admin_edit#E03`, où la page propose le retour à la liste. Conséquence assumée : la référence `slug-inconnu` du legacy ne se compare plus dans sa zone de contenu.

---

## 01_content_lookup

### Description

- Renvoie le texte d'un contenu à partir de son slug, pour la page publique et pour les modèles d'e-mails des autres modules.

### Baseline résumée

- `StaticContent::get_content($slug)` lit le premier contenu au plus petit identifiant pour ce slug, texte vide si inconnu (R1, R2 ; `admin/include/db-static-content.php:43-45`).
- Les six modèles d'e-mails sont les contenus 1 à 6 (R7 ; `db-install.sql:188-193`) ; les modules appelants interpolent leur texte par `eval()` (R16 ; `ad-placement.php:211-212`, `user-lost-password.php:49-50`).
- Effets : lecture `static-content` par slug ; aucune écriture.

### Delta

- **Porté tel quel** : recherche par slug ; contenu des six modèles repris à l'identique (textes de `db-install.sql:188-193`), sauf l'expression PHP du modèle n° 4 (E05).
- **À recréer** : service de lecture par slug dans le back (TR-02), consommé par la page publique (TR-01) et par le service d'e-mails des modules appelants.
- **À changer fonctionnellement** : unicité du slug (E01) ; interpolation des modèles sans évaluation de code (E02) ; modèle d'e-mail introuvable signalé au lieu d'un e-mail vide (E03) ; modèles identifiés par une clé système et non par leur identifiant (E04) ; expression PHP du modèle « mot de passe perdu » réécrite en variable nommée (E05).
- **À supprimer ou simplifier** : aucun.

### Écarts au legacy

| ID | Comportement legacy (source) | Nature | Proposition | Recommandation | Décision |
|----|------------------------------|--------|-------------|----------------|----------|
| E01 | Aucune unicité du slug : un doublon est accepté et seul le premier par identifiant est servi, l'autre est invisible (D5 ; `admin/static-content-create.php:40-53`, `db-install.sql:175-180`) | Intégrité des données | Slug unique en base ; création ou modification avec un slug déjà pris refusée par un message de validation | Corriger | Corriger : D-B |
| E02 | Le texte d'un modèle d'e-mail est interpolé par `eval()` : toute expression PHP du modèle est exécutée, un guillemet mal placé casse l'e-mail (D3, A5 ; `ad-placement.php:212`, `db-install.sql:191`) | Sécurité | Variables nommées (`$adid`, `$report`…) remplacées par substitution simple, sans évaluation de code | Corriger | Corriger : Variables nommées (`$adid`, `$report`…) remplacées par substitution simple, sans évaluation de code |
| E03 | Un slug de modèle inconnu donne un texte vide et l'e-mail part vide, sans erreur (R2, D4 ; `admin/include/db-static-content.php:45`) | Bug | Modèle introuvable : l'envoi échoue avec une erreur journalisée au lieu d'un e-mail vide | Corriger | Corriger : Modèle introuvable : l'envoi échoue avec une erreur journalisée au lieu d'un e-mail vide |
| E04 | La réserve des modèles d'e-mails tient à leur identifiant (1 à 6), pas à leur nature (R7 ; `admin/static-content-list.php:22`, `admin/include/common.php:42`) | Intégrité des données | Les modèles portent une clé système stable (attribut « modèle d'e-mail ») reprise à la migration des données ; suppression, pied de page et verrou du slug s'appuient sur elle | Corriger | Corriger : D-A |
| E05 | Le modèle n° 4 (`user-lost-pasword-email`) contient l'expression PHP `".ucfirst($username)."`, que seul `eval()` interprétait : sans évaluation (E02), elle s'afficherait telle quelle dans l'e-mail (`db-install.sql:191`, `user-lost-password.php:49`) | Bug | Texte réécrit à la reprise des données en `Dear $username!` ; la capitalisation du nom n'est pas reproduite | Corriger | Corriger : Texte réécrit à la reprise des données en `Dear $username!` ; la capitalisation du nom n'est pas reproduite (décision utilisateur du 2026-11-24) |

### Mapping cible

- **Back** : entité Doctrine `StaticContent` (titre, slug unique, texte, indicateur de modèle système) et son repository ; service de lecture par slug réutilisé par le service d'e-mails (Symfony Mailer) des modules appelants (`main.md §06_mailing`) ; migration Doctrine qui reprend la table `static-content` et marque les contenus 1 à 6 comme modèles.
- **Front** : aucun écran propre ; hook de lecture par slug (TanStack Query) partagé avec `02_public_page`.

## 02_public_page

### Description

- Affiche à tout visiteur le contenu d'un slug passé dans l'URL (`static-content.php?slug=…`).
- **Interface** : reproduire — charte cible (TR-05)

### Baseline résumée

- `GET /static-content.php?slug=` : slug débarrassé de ses balises (R4), texte affiché avec retours à la ligne en `<br />` et HTML interprété tel quel (R3), titre jamais affiché (R5, voulu par le métier : RA-02_public_page-02) ; 200 quoi qu'il arrive (`static-content.php:10-21`, `templates/static-content.php:1-15`).
- Modèles d'e-mails lisibles publiquement par leur slug (D6), jugé voulu à la relecture métier du 2026-11-24 (RA-02_public_page-04).
- Références d'interface : `ui/01_static_content/02_public_page/` (états `defaut`, `slug-inconnu`, `modele-email`).

### Delta

- **Porté tel quel** : titre non affiché (R5) ; retours à la ligne rendus ; lecture publique des modèles d'e-mails (E02, décision métier).
- **À recréer** : route publique de la SPA et appel d'API par slug (TR-01, TR-04) ; mise en page commune (TR-06).
- **À changer fonctionnellement** : slug inconnu signalé (E01) ; HTML du contenu assaini avant affichage (E03).
- **À supprimer ou simplifier** : aucun.

### Écarts au legacy

| ID | Comportement legacy (source) | Nature | Proposition | Recommandation | Décision |
|----|------------------------------|--------|-------------|----------------|----------|
| E01 | Un slug inconnu ou absent rend une page vide en HTTP 200, sans message (D7 ; `static-content.php:14-19`, `templates/static-content.php:7`) | Interface | API en 404 ; la page affiche la page « introuvable » de la cible (`not-found`) | Corriger | Corriger : D-C |
| E02 | Les modèles d'e-mails sont consultables publiquement par leur slug (D6 ; `static-content.php:16-18`) | Sécurité | Conserver la lecture publique, jugée voulue par le métier (RA-02_public_page-04, relecture du 2026-11-24) | Reproduire | Reproduire |
| E03 | Le HTML du texte est interprété tel quel : un contenu peut injecter du script dans la page publique (R3 ; `templates/static-content.php:7`) | Sécurité | Interpréter le HTML du contenu après assainissement (liste blanche de balises de mise en forme), scripts et attributs d'événement retirés | Corriger | Corriger : Interpréter le HTML du contenu après assainissement (liste blanche de balises de mise en forme), scripts et attributs d'événement retirés |

### Mapping cible

- **Back** : action publique de lecture par slug (sans authentification), réponse JSON titre/slug/texte, 404 par `NotFoundException`.
- **Front** : route React Router publique par slug dans le layout commun ; requête TanStack Query ; rendu du texte assaini ; redirection vers la route `not-found` de la cible sur 404.

## 03_footer_links

### Description

- Affiche en pied de chaque page publique un lien vers chaque contenu qui n'est pas un modèle d'e-mail.
- **Interface** : reproduire — charte cible (TR-05)

### Baseline résumée

- Pied de page : contenus d'identifiant > 6, par ordre d'identifiant, lien libellé par le titre, séparés par « | » (R6 ; `admin/include/common.php:42`, `templates/layout/page-footer.php:13-18`).
- Références d'interface : `ui/01_static_content/03_footer_links/` (état `defaut`).

### Delta

- **Porté tel quel** : liste et ordre des liens, libellé par le titre, présence sur toutes les pages publiques.
- **À recréer** : composant de pied de page du layout React et appel d'API dédié (TR-06, TR-01).
- **À changer fonctionnellement** : exclusion des modèles par leur clé système (`01_content_lookup#E04`) ; plus de lien en double (`01_content_lookup#E01`).
- **À supprimer ou simplifier** : aucun.

### Écarts au legacy

Aucun écart identifié.

### Mapping cible

- **Back** : action publique qui liste les contenus hors modèles d'e-mails (titre, slug), triés par identifiant.
- **Front** : composant de pied de page du layout public (`components/layout`), alimenté par une requête mise en cache.

## 04_admin_list

### Description

- Présente à l'administrateur la liste paginée des contenus avec leurs actions.
- **Interface** : reproduire — charte cible (TR-05)

### Baseline résumée

- `GET /admin/static-content-list.php` : 10 contenus par page, colonnes Id, Title, Slug, Operations, « No records. » si vide (R9) ; garde administrateur (R15) ; lien de suppression masqué pour les modèles (R7) (`admin/static-content-list.php:15-90`).
- Fil d'Ariane de l'administration vers une adresse inexistante (D10 ; `admin/include/common.php:57-63`).
- Références d'interface : `ui/01_static_content/04_admin_list/` (états `defaut`, `pagine` ; `vide` inatteignable, les modèles n'étant pas supprimables).

### Delta

- **Porté tel quel** : colonnes, ordre par identifiant, 10 lignes par page, actions Edit et Delete, Delete absent pour les modèles.
- **À recréer** : route d'administration de la SPA, action d'API listée et paginée (TR-01, TR-07), accès `ROLE_ADMIN` (TR-03), layout et menu d'administration (TR-06).
- **À changer fonctionnellement** : aucun (le fil d'Ariane est refait par TR-06, E01).
- **À supprimer ou simplifier** : aucun.

### Écarts au legacy

| ID | Comportement legacy (source) | Nature | Proposition | Recommandation | Décision |
|----|------------------------------|--------|-------------|----------------|----------|
| E01 | Le second lien du fil d'Ariane pointe vers une adresse inexistante (`static content-content-list.php`) (D10 ; `admin/include/common.php:61-63`) | Interface | Fil d'Ariane du layout de la cible, vers la liste des contenus | Sans objet (TR-06) | Reproduire |

### Mapping cible

- **Back** : action d'administration listée et paginée (`ROLE_ADMIN`), indicateur « supprimable » par ligne.
- **Front** : route `/admin` des contenus dans le layout d'administration ; tableau (`components/ui/table`) et pagination du design system ; requête TanStack Query paginée.
- **Socle d'authentification (TR-03, `main.md §05_session_auth`)** : première fonctionnalité d'administration migrée, elle porte le socle minimal que la cible n'a pas encore — back : entité `User` (e-mail, mot de passe haché, rôles), `POST /api/login` délivrant le JWT, firewall `api` stateless avec `JwtAuthenticator`, accès `ROLE_ADMIN` aux routes d'administration, compte administrateur de départ en fixture ; front : store d'authentification, page de connexion, garde des routes `/admin`. Le module `10_users` l'étendra (inscription, profil, reprise des comptes legacy).

## 05_admin_delete

### Description

- Supprime un contenu depuis la liste, sauf les six modèles d'e-mails.
- **Interface** : reproduire — charte cible (TR-05)

### Baseline résumée

- `GET /admin/static-content-list.php?d=<id>` : suppression si `id` > 6, ignorée en silence sinon, sans confirmation serveur ni message (R8 ; `admin/static-content-list.php:20-23`) ; confirmation `confirm()` dans le navigateur (`admin/static-content-list.php:70`) ; aucune protection CSRF (D2).
- Références d'interface : `ui/01_static_content/05_admin_delete/` (état `apres-suppression`).

### Delta

- **Porté tel quel** : suppression depuis la liste après confirmation, liste rafraîchie sans message de succès, modèles non supprimables.
- **À recréer** : requête `DELETE` authentifiée (TR-01, TR-03) ; boîte de confirmation du design system (TR-06).
- **À changer fonctionnellement** : suppression d'un modèle refusée explicitement (E02).
- **À supprimer ou simplifier** : suppression par lien GET (E01).

### Écarts au legacy

| ID | Comportement legacy (source) | Nature | Proposition | Recommandation | Décision |
|----|------------------------------|--------|-------------|----------------|----------|
| E01 | Suppression par simple lien GET, sans jeton : une page tierce visitée par l'administrateur peut supprimer un contenu (D2, A8 ; `admin/static-content-list.php:20-23`) | Sécurité | Requête `DELETE` portant le jeton JWT de l'administrateur | Sans objet (TR-03) | Reproduire |
| E02 | Une demande de suppression d'un modèle d'e-mail est ignorée en silence (R8 ; `admin/static-content-list.php:22`) | Bug | Refus explicite (403) d'une suppression de modèle, le bouton restant absent de la liste | Corriger | Corriger : D-A |

### Mapping cible

- **Back** : action `DELETE` (`ROLE_ADMIN`), refus par `ForbiddenException` pour un modèle (clé système, `01_content_lookup#E04`), 404 si inexistant.
- **Front** : bouton Delete de la ligne, boîte de dialogue (`components/ui/alert-dialog`), invalidation de la requête de liste.

## 06_admin_create

### Description

- Crée un contenu (titre, slug, texte) après validation, avec génération optionnelle du slug depuis le titre.
- **Interface** : reproduire — charte cible (TR-05)

### Baseline résumée

- `POST /admin/static-content-create.php` : titre requis, 20 caractères au plus et sans tiret ; slug requis, caractères `[a-zA-Z0-9_-]` (majuscules et `_` acceptés) ; texte libre (R10, R14, règles de validation ; `admin/static-content-create.php:31-53`) ; succès « Static Content created succesfuly. » avec lien d'édition, formulaire vidé (R10).
- « Generate » : slug calculé depuis le titre (R11 ; `admin/static-content-create.php:56-70`), mais texte saisi effacé (D8) et règles du titre différentes de « Create » (D9) ; la touche Entrée envoie « Generate » au lieu de « Create » (RA-06_admin_create-12).
- Références d'interface : `ui/01_static_content/06_admin_create/` (états `defaut`, `vide-soumis`, `titre-invalide`, `slug-invalide`, `slug-genere`, `generation-titre-invalide`, `succes`).

### Delta

- **Porté tel quel** : champs, messages de validation et de succès (textes exacts de l'analyse), calcul du slug depuis le titre (R11), texte libre.
- **À recréer** : formulaire react-hook-form + zod et validation côté back avec les mêmes messages (TR-04), action de création `ROLE_ADMIN` (TR-03), génération du slug dans le front ou par l'API (TR-01).
- **À changer fonctionnellement** : texte conservé par « Generate » (E01) ; une seule règle de titre (E02) ; Entrée crée le contenu (E03) ; slug restreint aux minuscules, chiffres et tirets (E05) ; slug déjà pris refusé (`01_content_lookup#E01`).
- **À supprimer ou simplifier** : liste d'erreurs vide affichée après une génération réussie (E01).

### Écarts au legacy

| ID | Comportement legacy (source) | Nature | Proposition | Recommandation | Décision |
|----|------------------------------|--------|-------------|----------------|----------|
| E01 | « Generate » efface le texte saisi et affiche une liste d'erreurs vide (D8 ; `admin/static-content-create.php:56-70`, `:110`) | Bug | « Generate » ne touche qu'au slug ; titre et texte saisis restent, aucune liste d'erreurs vide | Corriger | Corriger : « Generate » ne touche qu'au slug ; titre et texte saisis restent, aucune liste d'erreurs vide |
| E02 | Les règles du titre se contredisent : « Generate » accepte tirets et longueur libre, « Create » refuse plus de 20 caractères et les tirets, la colonne en admet 50 (D9 ; `admin/static-content-create.php:31`, `:63`, `db-install.sql:177`) | Bug | Une seule règle de titre pour générer, créer et modifier : requis, 50 caractères au plus, tirets admis | Corriger | Corriger : Une seule règle de titre pour générer, créer et modifier : requis, 50 caractères au plus, tirets admis |
| E03 | La touche Entrée dans un champ envoie « Generate » au lieu de « Create » : rien n'est créé (RA-06_admin_create-12 ; `admin/static-content-create.php:105`, `:115`) | Interface | « Create » est l'action par défaut du formulaire ; « Generate » est un bouton secondaire qui n'envoie pas le formulaire | Corriger | Corriger : « Create » est l'action par défaut du formulaire ; « Generate » est un bouton secondaire qui n'envoie pas le formulaire |
| E04 | Valeurs réaffichées sans échappement dans le formulaire (D11 ; `admin/static-content-create.php:110`) | Sécurité | Rendu échappé par React | Sans objet (TR-01) | Reproduire |
| E05 | Le slug accepte majuscules et `_` (`^[a-zA-Z0-9_-]*$`), alors que « Generate » produit des minuscules : deux slugs qui ne diffèrent que par la casse désignent des URL distinctes (`admin/static-content-create.php:40`, `admin/static-content-edit.php:62`) | Intégrité des données | Slug restreint à `^[a-z0-9-]+$`, message « Invalid slug! » inchangé ; les slugs repris sont déjà conformes | Corriger | Corriger : D-B |

### Mapping cible

- **Back** : action de création (`ROLE_ADMIN`), DTO validé (contraintes Symfony Validator reprenant les messages legacy), 409 sur slug déjà pris (`ConflictException`).
- **Front** : route `/admin` de création ; formulaire react-hook-form + schéma zod ; bouton secondaire de génération du slug ; message de succès avec lien vers l'édition (`components/ui/alert`).

## 07_admin_edit

### Description

- Modifie le titre, le slug et le texte d'un contenu existant, modèles d'e-mails compris.
- **Interface** : reproduire — charte cible (TR-05)

### Baseline résumée

- `GET/POST /admin/static-content-edit.php` : chargement par identifiant, mêmes contrôles qu'à la création, enregistrement des trois champs, « Static Content modified succesfuly. » (R12) ; « Reset » après confirmation réaffiche les valeurs enregistrées (R13) ; identifiant inconnu → « Static Content not exist. » et champ de saisie de l'identifiant (`admin/static-content-edit.php:17-148`).
- Sans identifiant (lien « Edit » du menu), le contenu n° 1 s'affiche sous « ( id: 0 ) » et « Modify » annonce un succès sans rien enregistrer (D1).
- Le slug des modèles d'e-mails est modifiable, ce qui fait partir leurs e-mails vides (D4).
- Références d'interface : `ui/01_static_content/07_admin_edit/` (états `defaut`, `sans-id`, `inexistant`, `vide-soumis`, `titre-invalide`, `slug-invalide`, `succes`, `faux-succes`, `reinitialise`).

### Delta

- **Porté tel quel** : champs, messages de validation et de succès, modification des modèles (titre et texte), Reset avec confirmation (R13).
- **À recréer** : formulaire react-hook-form + zod et action de modification `ROLE_ADMIN` (TR-01, TR-03, TR-04) ; confirmation de Reset par le design system (TR-06).
- **À changer fonctionnellement** : plus d'écran de modification sans identifiant (E01) ; slug des modèles verrouillé (E02) ; règle de titre de `06_admin_create#E02` ; règle de slug de `06_admin_create#E05` ; slug déjà pris refusé (`01_content_lookup#E01`).
- **À supprimer ou simplifier** : champ de saisie d'identifiant de l'écran « inexistant », remplacé par la page « introuvable » (E03).

### Écarts au legacy

| ID | Comportement legacy (source) | Nature | Proposition | Recommandation | Décision |
|----|------------------------------|--------|-------------|----------------|----------|
| E01 | Sans identifiant, l'écran affiche le contenu n° 1 sous « ( id: 0 ) » et « Modify » annonce un succès sans rien enregistrer (D1 ; `admin/static-content-edit.php:17`, `:24-26`, `:76`, `:104`) | Bug | La modification n'existe que pour un identifiant ; le menu mène à la liste des contenus | Corriger | Corriger : La modification n'existe que pour un identifiant ; le menu mène à la liste des contenus |
| E02 | Le slug des six modèles d'e-mails est modifiable : renommé, le modèle n'est plus trouvé et l'e-mail part vide (D4 ; `admin/static-content-edit.php:48`, `:62-76`) | Intégrité des données | Slug des modèles en lecture seule (titre et texte restent modifiables) | Corriger | Corriger : D-A |
| E03 | Un identifiant inconnu affiche « Static Content not exist. » et un champ de saisie d'identifiant (`admin/static-content-edit.php:24-40`, `:110-118`) | Interface | 404 de l'API et page « introuvable » de la cible, avec retour à la liste | Corriger | Corriger : D-C |
| E04 | Valeurs réaffichées sans échappement : un texte contenant `</textarea>` casse le formulaire (D11 ; `admin/static-content-edit.php:122-132`) | Sécurité | Rendu échappé par React | Sans objet (TR-01) | Reproduire |

### Mapping cible

- **Back** : action de lecture par identifiant et action de modification (`ROLE_ADMIN`), DTO validé, 404 (`NotFoundException`), 409 sur slug déjà pris, slug d'un modèle refusé (`ForbiddenException` ou validation).
- **Front** : route `/admin` d'édition par identifiant ; formulaire prérempli react-hook-form + zod ; Reset avec boîte de confirmation (`components/ui/alert-dialog`) ; slug en lecture seule pour un modèle.
