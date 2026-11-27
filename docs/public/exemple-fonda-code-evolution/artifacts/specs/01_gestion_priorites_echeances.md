# Spec — Gestion des priorités et des échéances

## Table des matières

- [Sources et mesure de l'impact](#sources-et-mesure-de-limpact)
- [01_test_foundation](#01_test_foundation)
- [02_task_priority](#02_task_priority)
- [03_task_status](#03_task_status)
- [04_optional_due_date](#04_optional_due_date)
- [05_task_validation](#05_task_validation)
- [06_task_filters](#06_task_filters)
- [07_overdue_tasks](#07_overdue_tasks)

## Sources et mesure de l'impact

- **Besoin** : `needs/explored/01_gestion_priorites_echeances.md` (approuvé le 2026-11-26).
- **Module concerné** : `01_tasks` — étend. Impact **mesuré depuis l'analyse** `analyses/01_tasks.md` (révision 1 du 2026-11-25, relue et testée sur l'application) ; elle est à jour : aucune livraison ni aucun commit sur la cible depuis.
- **Périmètre fermé** : `01_tasks` est le seul module fonctionnel et n'a aucun consommateur (`main.md §Interactions entre modules fonctionnels`) ; aucun module n'est `impacté`. Les transverses `01_config` (dépendances, configuration) et `02_layout` (feuille de style) sont modifiés pour accueillir le besoin, mais leur seul consommateur est `01_tasks` (`main.md §Consommation des modules transverses`).
- **Conventions** : guide `TODOLIST` de la cible (`guides/todo-list/`).
- **Interface** : pas de maquette. Les écrans touchés sont « à concevoir — écran existant » : les captures actuelles de TODO-List sont la référence de ce que le besoin ne change pas (`ui/01_gestion_priorites_echeances/<feature_id>/`, `source: actuel`, capturées le 2026-11-26) ; la partie nouvelle suit cette spec et la charte relevée dans `tokens.json` (`public/css/style.css`).
- **Libellés** : tout libellé nouveau est en français (`TODOLIST-TPL-06`) ; les libellés existants, en anglais, ne changent pas.

## 01_test_foundation

### Fonctionnel

Installe l'outillage de tests et fige par des tests fonctionnels le comportement actuel du CRUD des tâches, pour l'équipe qui fait évoluer TODO-List, avant toute modification.

**Scénario nominal**

1. PHPUnit et le pack de test Symfony sont installés ; une commande unique lance toute la suite.
2. Les tests fonctionnels s'exécutent contre une base SQLite de test dédiée, distincte de la base de développement, remise dans un état connu avant chaque test.
3. Chaque comportement listé en « À préserver » ci-dessous est couvert par au moins un test, qui passe sur le code actuel.

**Scénarios d'erreur et cas limites**

- Un test qui échoue fait échouer la commande (code de sortie non nul).
- Les comportements que le besoin va changer ne sont **pas** figés ici : champs obligatoires côté serveur et erreurs 500 (`D1`, `D2`, `D3`), échéance obligatoire (`R2`, `R4`), absence de filtres (`R1`). Ils sont testés par les features qui les changent.

### Périmètre technique haut niveau

- Dépendances de développement : PHPUnit et `symfony/test-pack` ; configuration de PHPUnit et de l'environnement `test` (base SQLite dédiée).
- Tests fonctionnels du CRUD (client HTTP de test de Symfony), sous `tests/`, espace de noms `App\Tests\` (`TODOLIST-STD-01`).
- Transverse `01_config` modifié : dépendances et configuration de test, sans effet sur les environnements `dev` et `prod`.
- Dépendances : aucune feature ; c'est la première.

### Impact sur l'existant

| Module | Feature | Statut | Éléments touchés | Référence |
|---|---|---|---|---|
| `01_tasks` | `01_task_list`, `02_task_create`, `03_task_show`, `04_task_edit`, `05_task_delete` | modifié | ajout de tests ; aucun comportement changé | `analyses/01_tasks.md §Scénarios et règles d'acceptation` |

- **À préserver** :
  - sans tâche, la liste affiche « no records found » (src: RA-01_task_list-02)
  - chaque tâche de la liste montre son identifiant, son titre, sa description et sa date d'échéance (src: RA-01_task_list-01)
  - chaque ligne de la liste porte les liens « show » et « edit », et aucun bouton de suppression (src: RA-01_task_list-03)
  - une balise HTML saisie dans un titre s'affiche comme du texte (src: RA-01_task_list-05)
  - une création valide enregistre la tâche et redirige vers la liste en 303 (src: RA-02_task_create-01)
  - les espaces en début et en fin de titre et de description sont retirés à l'enregistrement (src: RA-02_task_create-04)
  - une date d'échéance passée est acceptée (src: RA-02_task_create-06)
  - un envoi d'une autre origine que le site n'enregistre rien et affiche « The CSRF token is invalid. Please try to resubmit the form. » (src: RA-02_task_create-07)
  - une date d'échéance illisible n'enregistre rien et affiche « Please enter a valid date and time. » (src: RA-02_task_create-08)
  - la fiche d'une tâche montre son identifiant, son titre, sa description et sa date au format `AAAA-MM-JJ HH:MM:SS` (src: RA-03_task_show-01)
  - une tâche inexistante répond 404 en consultation, en modification et en suppression (src: R9)
  - la modification affiche le formulaire prérempli avec le bouton « Update » (src: RA-04_task_edit-01)
  - une modification valide enregistre les valeurs et redirige vers la liste en 303 (src: RA-04_task_edit-02)
  - une modification d'une autre origine que le site ne modifie rien (src: RA-04_task_edit-03)
  - une suppression confirmée supprime la tâche et revient à la liste (src: RA-05_task_delete-01)
  - une suppression au jeton invalide ne supprime rien (src: R10)
  - tout visiteur, sans compte, peut lister, créer, consulter, modifier et supprimer une tâche (src: main.md — Droits d'accès par module)

## 02_task_priority

### Fonctionnel

Ajoute à chaque tâche une priorité Basse, Moyenne ou Haute, que le visiteur choisit en créant ou en modifiant la tâche et qu'il voit dans la liste et sur la fiche.

- **Interface** : à concevoir — écran existant

**Règles**

- La priorité prend une valeur parmi trois : Basse, Moyenne, Haute (valeurs stockées `LOW`, `MEDIUM`, `HIGH`).
- Elle est obligatoire ; le formulaire de création propose « Moyenne » présélectionnée.
- Le champ est libellé « Priorité », ses options « Basse », « Moyenne », « Haute », dans cet ordre.
- La liste affiche une colonne « Priorité » ; la fiche, une ligne « Priorité » ; la valeur s'y lit en toutes lettres (« Haute »), jamais en code (`HIGH`).
- À l'installation de la feature, toute tâche existante reçoit la priorité Moyenne, sans perdre aucune autre valeur.

**Scénario nominal**

1. Le visiteur ouvre « Create new » : le formulaire porte, en plus des champs actuels, « Priorité » avec « Moyenne » sélectionnée.
2. Il choisit « Haute », remplit le reste et enregistre : la liste affiche la tâche avec la priorité « Haute ».
3. Sur la fiche, la ligne « Priorité » indique « Haute ».
4. En modification, le champ « Priorité » est prérempli avec la valeur de la tâche ; le visiteur la change et enregistre.

**Scénarios d'erreur et cas limites**

- Une priorité hors des trois valeurs, envoyée directement, est refusée par un message sur le champ, sans erreur serveur, et rien n'est enregistré (message : voir `05_task_validation`).
- Une tâche créée avant la feature s'affiche avec la priorité « Moyenne ».

### Périmètre technique haut niveau

- Énumération de priorité adossée à des chaînes, avec le libellé français de chaque cas (`TODOLIST-ENT-05`) ; nouvelle propriété de l'entité tâche, valeur par défaut Moyenne.
- Champ de choix dans le formulaire de tâche (`TODOLIST-DTO-04`).
- Migration du schéma : nouvelle colonne obligatoire de la table `task`, valeur `MEDIUM` pour les lignes existantes (`TODOLIST-DB-03`, `TODOLIST-DB-04`).
- Templates de la liste et de la fiche : une colonne et une ligne de plus.
- Dépendances : `01_test_foundation` (les tests de non-régression doivent exister avant la modification).

### Impact sur l'existant

| Module | Feature | Statut | Éléments touchés | Référence |
|---|---|---|---|---|
| `01_tasks` | `02_task_create` | modifié | `R2`, `POST /task/new`, table `task` | `analyses/01_tasks.md §Règles métier implémentées` |
| `01_tasks` | `04_task_edit` | modifié | `R12`, `POST /task/{id}/edit` | `analyses/01_tasks.md §Règles métier implémentées` |
| `01_tasks` | `01_task_list` | modifié | `R1`, `GET /task` | `analyses/01_tasks.md §Règles métier implémentées` |
| `01_tasks` | `03_task_show` | modifié | `R14`, `GET /task/{id}` | `analyses/01_tasks.md §Règles métier implémentées` |

- **Interfaces modifiées** : les formulaires de création et de modification acceptent un champ priorité, obligatoire ; la liste et la fiche affichent la priorité ; la table `task` gagne une colonne.
- **À préserver** :
  - une création valide enregistre la tâche et redirige vers la liste en 303 (src: RA-02_task_create-01)
  - les espaces en début et en fin de titre et de description sont retirés à l'enregistrement (src: RA-02_task_create-04)
  - un envoi d'une autre origine que le site n'enregistre rien (src: RA-02_task_create-07)
  - la modification affiche le titre, la description et l'échéance de la tâche préremplis, avec le bouton « Update » (src: RA-04_task_edit-01)
  - une modification valide redirige vers la liste en 303 (src: RA-04_task_edit-02)
  - la liste montre l'identifiant, le titre, la description et l'échéance de chaque tâche (src: RA-01_task_list-01)
  - la fiche montre l'identifiant, le titre, la description et l'échéance au format `AAAA-MM-JJ HH:MM:SS` (src: RA-03_task_show-01)
  - après la migration, toute tâche existante garde son titre, sa description et son échéance (src: RA-03_task_show-01)

## 03_task_status

### Fonctionnel

Ajoute à chaque tâche un statut À faire, En cours ou Terminée, que le visiteur choisit en créant ou en modifiant la tâche et qu'il voit dans la liste et sur la fiche.

- **Interface** : à concevoir — écran existant

**Règles**

- Le statut prend une valeur parmi trois : À faire, En cours, Terminée (valeurs stockées `TODO`, `IN_PROGRESS`, `DONE`).
- Il est obligatoire ; le formulaire de création propose « À faire » présélectionné.
- Tout statut peut être choisi à tout moment : il n'y a pas d'ordre imposé entre les statuts (une tâche terminée peut repasser « À faire »).
- Le champ est libellé « Statut », ses options « À faire », « En cours », « Terminée », dans cet ordre.
- La liste affiche une colonne « Statut » ; la fiche, une ligne « Statut » ; la valeur s'y lit en toutes lettres.
- À l'installation de la feature, toute tâche existante reçoit le statut À faire, sans perdre aucune autre valeur.

**Scénario nominal**

1. Le visiteur ouvre « Create new » : le formulaire porte « Statut » avec « À faire » sélectionné.
2. Il enregistre : la liste affiche la tâche avec le statut « À faire ».
3. En modification, il choisit « Terminée » et enregistre : la liste et la fiche affichent « Terminée ».

**Scénarios d'erreur et cas limites**

- Un statut hors des trois valeurs, envoyé directement, est refusé par un message sur le champ, sans erreur serveur, et rien n'est enregistré (message : voir `05_task_validation`).
- Une tâche créée avant la feature s'affiche avec le statut « À faire ».

### Périmètre technique haut niveau

- Énumération de statut adossée à des chaînes, avec le libellé français de chaque cas (`TODOLIST-ENT-05`) ; nouvelle propriété de l'entité tâche, valeur par défaut À faire.
- Champ de choix dans le formulaire de tâche (`TODOLIST-DTO-04`).
- Migration du schéma : nouvelle colonne obligatoire de la table `task`, valeur `TODO` pour les lignes existantes (`TODOLIST-DB-03`, `TODOLIST-DB-04`).
- Templates de la liste et de la fiche : une colonne et une ligne de plus.
- Dépendances : `01_test_foundation` ; même forme que `02_task_priority`, sans en dépendre.

### Impact sur l'existant

| Module | Feature | Statut | Éléments touchés | Référence |
|---|---|---|---|---|
| `01_tasks` | `02_task_create` | modifié | `R2`, `POST /task/new`, table `task` | `analyses/01_tasks.md §Règles métier implémentées` |
| `01_tasks` | `04_task_edit` | modifié | `R12`, `POST /task/{id}/edit` | `analyses/01_tasks.md §Règles métier implémentées` |
| `01_tasks` | `01_task_list` | modifié | `R1`, `GET /task` | `analyses/01_tasks.md §Règles métier implémentées` |
| `01_tasks` | `03_task_show` | modifié | `R14`, `GET /task/{id}` | `analyses/01_tasks.md §Règles métier implémentées` |

- **Interfaces modifiées** : les formulaires de création et de modification acceptent un champ statut, obligatoire ; la liste et la fiche affichent le statut ; la table `task` gagne une colonne.
- **À préserver** :
  - une création valide enregistre la tâche et redirige vers la liste en 303 (src: RA-02_task_create-01)
  - un envoi d'une autre origine que le site n'enregistre rien (src: RA-02_task_create-07)
  - la modification affiche les valeurs de la tâche préremplies, avec le bouton « Update » (src: RA-04_task_edit-01)
  - une modification valide redirige vers la liste en 303 (src: RA-04_task_edit-02)
  - la liste montre l'identifiant, le titre, la description et l'échéance de chaque tâche (src: RA-01_task_list-01)
  - la fiche montre l'identifiant, le titre, la description et l'échéance (src: RA-03_task_show-01)
  - après la migration, toute tâche existante garde son titre, sa description, son échéance et sa priorité (src: RA-03_task_show-01)

## 04_optional_due_date

### Fonctionnel

Rend la date d'échéance facultative : le visiteur peut créer ou modifier une tâche sans échéance, et une tâche sans échéance s'affiche sans date.

- **Interface** : à concevoir — écran existant

**Règles**

- Le champ « Due date » n'est plus obligatoire ; il garde son libellé, son format (date et heure, à la minute) et son contrôle de date illisible.
- Une tâche sans échéance s'affiche avec une date vide dans la liste et sur la fiche.
- Vider l'échéance d'une tâche en modification l'enregistre sans échéance.
- Une tâche sans échéance n'est jamais en retard (voir `07_overdue_tasks`).
- Les tâches existantes gardent leur échéance.

**Scénario nominal**

1. Le visiteur crée une tâche en laissant « Due date » vide : elle est enregistrée et figure dans la liste, la colonne de date vide.
2. En modification, il saisit une échéance et enregistre : la date s'affiche au format `AAAA-MM-JJ HH:MM:SS`.
3. Il revient en modification, vide le champ et enregistre : la tâche n'a plus d'échéance.

**Scénarios d'erreur et cas limites**

- Une date illisible reste refusée avec « Please enter a valid date and time. ».
- Une échéance absente, envoyée directement, est acceptée : elle ne provoque plus d'erreur serveur (`D2` disparaît).

### Périmètre technique haut niveau

- Propriété d'échéance de l'entité rendue nullable, setter compris (`TODOLIST-ENT-03`).
- Migration du schéma : colonne `due_date` de la table `task` rendue nullable, valeurs existantes conservées (`TODOLIST-DB-04` : SQLite recrée la table).
- Formulaire : le champ n'est plus requis ; les templates affichent déjà une date vide grâce à leur garde (`TODOLIST-TPL-08`).
- Dépendances : `01_test_foundation`.

### Impact sur l'existant

| Module | Feature | Statut | Éléments touchés | Référence |
|---|---|---|---|---|
| `01_tasks` | `02_task_create` | modifié | `R2`, `R4`, `D2`, `RA-02_task_create-09`, `POST /task/new`, table `task` | `analyses/01_tasks.md §Règles du métier` |
| `01_tasks` | `04_task_edit` | modifié | `R4`, `POST /task/{id}/edit` | `analyses/01_tasks.md §Règles du métier` |

- **Interfaces modifiées** : la date d'échéance devient facultative à la création et à la modification ; la colonne `due_date` accepte l'absence de valeur.
- **À préserver** :
  - une date d'échéance passée est acceptée (src: RA-02_task_create-06)
  - une date d'échéance illisible n'enregistre rien et affiche « Please enter a valid date and time. » (src: RA-02_task_create-08)
  - une échéance renseignée s'affiche au format `AAAA-MM-JJ HH:MM:SS` dans la liste et sur la fiche (src: R14)
  - la modification affiche l'échéance existante préremplie (src: RA-04_task_edit-01)
  - après la migration, toute tâche existante garde son échéance (src: RA-03_task_show-01)

## 05_task_validation

### Fonctionnel

Contrôle côté serveur chaque champ du formulaire de tâche et refuse une saisie invalide par un message sur le champ, au lieu d'une erreur serveur, à la création comme à la modification.

- **Interface** : à concevoir — écran existant

**Règles et messages**

| Champ | Règle | Message affiché sous le champ |
|---|---|---|
| Titre | obligatoire, non vide après retrait des espaces | « Le titre est obligatoire. » |
| Titre | 255 caractères au plus | « Le titre ne doit pas dépasser 255 caractères. » |
| Description | obligatoire, non vide après retrait des espaces | « La description est obligatoire. » |
| Priorité | une des trois valeurs | « Choisissez une priorité valide. » |
| Statut | une des trois valeurs | « Choisissez un statut valide. » |

- Une saisie refusée réaffiche le formulaire avec les valeurs saisies et les messages, rien n'est enregistré, et la réponse a le code 422.
- Plusieurs champs invalides affichent chacun leur message, en une seule fois.
- Les contrôles du navigateur restent en place (champs `required`, titre limité à 255 caractères) : le serveur les double, il ne les remplace pas.

**Scénario nominal**

1. Le visiteur saisit un titre fait seulement d'espaces et enregistre : le formulaire se réaffiche avec « Le titre est obligatoire. » sous le titre, et la tâche n'est pas créée.
2. Il corrige le titre et enregistre : la tâche est créée, la page revient à la liste.

**Scénarios d'erreur et cas limites**

- Titre de 255 caractères exactement : accepté ; de 256 : refusé.
- Description faite d'espaces, en modification : refusée, la tâche garde ses anciennes valeurs.
- Envoi direct d'une priorité ou d'un statut inconnus : refusé par le message de son champ.
- Envoi d'une autre origine que le site : toujours refusé par le message CSRF existant, en plus des éventuels messages de champ.

### Périmètre technique haut niveau

- Contraintes de validation déclarées sur l'entité tâche, messages en français (`TODOLIST-DTO-03`) ; message d'invalidité des champs de choix (`TODOLIST-DTO-04`).
- Aucun changement de schéma.
- Dépendances : `02_task_priority` et `03_task_status` (leurs champs sont contrôlés ici) ; `04_optional_due_date` (l'échéance n'a pas de règle d'obligation).

### Impact sur l'existant

| Module | Feature | Statut | Éléments touchés | Référence |
|---|---|---|---|---|
| `01_tasks` | `02_task_create` | modifié | `R3`, `D1`, `D3`, `RA-02_task_create-03`, `RA-02_task_create-05`, `POST /task/new` | `analyses/01_tasks.md §Règles du métier` |
| `01_tasks` | `04_task_edit` | modifié | `D1`, `RA-04_task_edit-05`, `POST /task/{id}/edit` | `analyses/01_tasks.md §Règles du métier` |

- **Interfaces modifiées** : la création et la modification répondent 422 avec des messages de champ là où elles répondaient 500 (titre ou description vides, titre trop long) ; règles **modifiées** : `R3` (la longueur du titre est contrôlée par le serveur), `RA-02_task_create-03`, `RA-02_task_create-05` et `RA-04_task_edit-05` (un message à la place de l'erreur serveur).
- **À préserver** :
  - une création valide enregistre la tâche et redirige vers la liste en 303 (src: RA-02_task_create-01)
  - un champ vide est signalé par le navigateur avant tout envoi (src: RA-02_task_create-02)
  - les espaces en début et en fin de titre et de description sont retirés à l'enregistrement (src: RA-02_task_create-04)
  - un envoi d'une autre origine que le site n'enregistre rien (src: RA-02_task_create-07)
  - une date d'échéance illisible n'enregistre rien (src: RA-02_task_create-08)
  - une modification valide redirige vers la liste en 303 (src: RA-04_task_edit-02)
  - une modification d'une autre origine que le site ne modifie rien (src: RA-04_task_edit-03)

## 06_task_filters

### Fonctionnel

Permet au visiteur de filtrer la liste des tâches par priorité et par statut, seuls ou combinés, les critères restant dans l'adresse de la page.

- **Interface** : à concevoir — écran existant

**Règles**

- Au-dessus du tableau de la liste, deux listes déroulantes : « Priorité » (Toutes, Basse, Moyenne, Haute) et « Statut » (Toutes, À faire, En cours, Terminée), et un bouton « Filtrer ».
- « Toutes » est la valeur par défaut des deux filtres ; avec « Toutes » partout, la liste montre toutes les tâches, comme aujourd'hui.
- Les deux filtres se combinent : la liste ne montre que les tâches qui satisfont les deux.
- Les critères sont transmis dans l'adresse (`/task?priority=HIGH&status=TODO`) : une adresse filtrée se partage et se recharge à l'identique ; les filtres affichés reprennent les critères de l'adresse.
- Le filtre ne change pas l'ordre des tâches.

**Scénario nominal**

1. Le visiteur choisit « Haute » dans « Priorité » et clique « Filtrer » : seules les tâches de priorité Haute restent, l'adresse porte `priority=HIGH`.
2. Il choisit aussi « À faire » dans « Statut » et filtre : seules les tâches Haute et À faire restent.
3. Il recharge la page : la même liste filtrée s'affiche, filtres sélectionnés.
4. Il remet « Toutes » partout et filtre : toutes les tâches reviennent.

**Scénarios d'erreur et cas limites**

- Valeur inconnue dans l'adresse (`?priority=URGENT`) : ignorée — la liste n'est pas filtrée sur ce critère, sans erreur ni message.
- Aucun résultat : la liste affiche « no records found », les filtres restent sélectionnés.
- Adresse sans critère (`/task`) : toutes les tâches, comme aujourd'hui.

### Périmètre technique haut niveau

- Formulaire de critères en `GET`, sans protection CSRF, non lié à l'entité (`TODOLIST-CTL-08`).
- Requête de filtrage dans une méthode nommée du repository des tâches, au QueryBuilder (`TODOLIST-REP-02`) ; l'action de liste passe les critères du formulaire au repository (`TODOLIST-ARC-03`).
- Template de la liste : le formulaire de filtres au-dessus du tableau.
- Dépendances : `02_task_priority` et `03_task_status` (les critères filtrés).

### Impact sur l'existant

| Module | Feature | Statut | Éléments touchés | Référence |
|---|---|---|---|---|
| `01_tasks` | `01_task_list` | modifié | `R1`, `GET /task`, lecture de `task` | `analyses/01_tasks.md §Règles métier implémentées` |

- **Interfaces modifiées** : `GET /task` accepte deux paramètres facultatifs, priorité et statut ; règle **modifiée** : `R1` (la liste montre les tâches qui satisfont les filtres, toutes sans filtre).
- **À préserver** :
  - sans filtre, la liste montre toutes les tâches avec leur identifiant, leur titre, leur description et leur échéance (src: RA-01_task_list-01)
  - une liste sans tâche affiche « no records found » (src: RA-01_task_list-02)
  - chaque ligne porte les liens « show » et « edit », et aucun bouton de suppression (src: RA-01_task_list-03)
  - une balise HTML saisie dans un titre s'affiche comme du texte (src: RA-01_task_list-05)
  - tout visiteur, sans compte, peut lister les tâches (src: main.md — Droits d'accès par module)

## 07_overdue_tasks

### Fonctionnel

Signale au visiteur les tâches en retard, par un badge « En retard » et une ligne mise en évidence dans la liste, et par le même badge sur la fiche.

- **Interface** : à concevoir — écran existant

**Règles**

- Une tâche est **en retard** si elle a une échéance, que cette échéance est strictement antérieure à l'instant présent, et que son statut n'est pas « Terminée ».
- Dans la liste, la ligne d'une tâche en retard est mise en évidence et porte un badge « En retard » ; une tâche qui n'est pas en retard n'a ni l'un ni l'autre.
- Sur la fiche, une tâche en retard porte le même badge « En retard ».
- Le badge porte l'information par son texte ; la couleur de la ligne s'y ajoute, elle ne la porte pas seule. Les couleurs reprennent la charte existante (`tokens.json`).
- L'instant présent est celui du serveur au moment de l'affichage.

**Scénario nominal**

1. Une tâche « À faire » a une échéance hier : dans la liste, sa ligne est mise en évidence et porte « En retard » ; sa fiche aussi.
2. Le visiteur la passe à « Terminée » : le badge et la mise en évidence disparaissent.

**Scénarios d'erreur et cas limites**

- Échéance égale à l'instant présent : pas encore en retard.
- Échéance passée, statut « En cours » : en retard.
- Tâche sans échéance : jamais en retard.
- Tâche terminée à l'échéance passée : jamais en retard.
- Tâche créée avec une échéance passée : aussitôt en retard si elle n'est pas terminée.
- Les filtres (`06_task_filters`) n'affectent pas le signalement : une tâche en retard le reste dans une liste filtrée.

### Périmètre technique haut niveau

- Règle « en retard » portée par l'entité tâche, l'instant présent lui étant fourni (`TODOLIST-ARC-03`) ; horloge du framework (`symfony/clock`) injectée par le conteneur, pour tester la règle à un instant choisi (`TODOLIST-ARC-02`).
- Templates de la liste et de la fiche : badge et mise en évidence ; styles ajoutés à la feuille globale (`TODOLIST-STY-01`, transverse `02_layout`).
- Transverse `01_config` modifié : dépendance `symfony/clock`.
- Dépendances : `03_task_status` (« Terminée ») et `04_optional_due_date` (tâche sans échéance).

### Impact sur l'existant

| Module | Feature | Statut | Éléments touchés | Référence |
|---|---|---|---|---|
| `01_tasks` | `01_task_list` | modifié | `R1`, `GET /task` | `analyses/01_tasks.md §Règles métier implémentées` |
| `01_tasks` | `03_task_show` | modifié | `R14`, `GET /task/{id}` | `analyses/01_tasks.md §Règles métier implémentées` |

- **Interfaces modifiées** : la liste et la fiche signalent les tâches en retard ; aucun changement de données ni d'adresse.
- **À préserver** :
  - la liste montre l'identifiant, le titre, la description et l'échéance de chaque tâche (src: RA-01_task_list-01)
  - chaque ligne porte les liens « show » et « edit » (src: RA-01_task_list-03)
  - la fiche montre l'identifiant, le titre, la description et l'échéance au format `AAAA-MM-JJ HH:MM:SS` (src: RA-03_task_show-01)
  - une tâche inexistante répond 404 en consultation (src: RA-03_task_show-02)
