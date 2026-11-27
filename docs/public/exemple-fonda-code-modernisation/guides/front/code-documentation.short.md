# Documentation de Code - JSDoc / TSDoc

## FRONT-DOC-01 — Quand Documenter : TSDoc OBLIGATOIRE

Hooks métier complexes, fonctions utilitaires (formatters, validators), types avec plus de 3 propriétés non évidentes, composants features avec logique métier, fonctions avec effets de bord (mutations, navigation).

## FRONT-DOC-02 — Quand Documenter : TSDoc OPTIONNEL

Composants pages simples, hooks d'API basiques (wrappers React Query), types et interfaces simples et évidentes.

## FRONT-DOC-03 — Quand Documenter : PAS de documentation

Composants UI de base (`@/components/ui/`), code auto-descriptif (getters/setters), types dont les noms de propriétés sont explicites.

## FRONT-DOC-04 — Tags JSDoc / TSDoc Essentiels

Neuf tags utiles : `@param`, `@returns`, `@example`, `@throws`, `@see`, `@deprecated`, `@default`, `@template`, `@link`. Ne jamais utiliser `@type`, `@typedef`, `@callback`, `@property`, `@class` — TypeScript les remplace.

## FRONT-DOC-05 — Tag `@param` — Documenter les paramètres

N'utiliser `@param` que si le nom et le type ne suffisent pas à comprendre l'usage. Documenter les sémantiques non évidentes (délais, comportements limites, unités).

```typescript
/** @param baseDelay - Initial delay in ms, doubled after each attempt */
export function withRetry<T>(fn: () => Promise<T>, maxRetries = 3, baseDelay = 1000): Promise<T>
```

## FRONT-DOC-06 — Tag `@returns` — Documenter le retour

Utiliser `@returns` quand le type seul ne décrit pas la valeur retournée — par exemple une valeur `null` avec sémantique particulière ou un sous-ensemble du type.

## FRONT-DOC-07 — Tag `@example` — Exemples d'utilisation

Obligatoire pour tous les hooks et utilitaires publics. L'exemple doit être concis, autonome et prêt à copier-coller dans un composant réel.

## FRONT-DOC-08 — Tag `@throws` — Erreurs possibles

Documenter chaque type d'exception avec `@throws {TypeErreur}` et la condition déclenchante. Obligatoire dès qu'une fonction peut lancer une exception.

## FRONT-DOC-09 — Tag `@deprecated` — Code obsolète

Toujours accompagner `@deprecated` de l'alternative recommandée et de la version de suppression prévue.

```typescript
/** @deprecated Use {@link useAuthStore} instead. Will be removed in v3.0. */
```

## FRONT-DOC-10 — Tags `@see` et `{@link}` — Références croisées

Utiliser `@see {@link Symbol}` pour renvoyer vers un symbole lié ou un fichier de documentation. Crée des liens navigables dans l'IDE.

## FRONT-DOC-11 — Tag `@template` — Génériques

Documenter chaque paramètre générique avec `@template T - Description` pour expliciter la contrainte ou le rôle attendu du type.

## FRONT-DOC-12 — Tag `@default` — Valeurs par défaut des props

Annoter les props optionnelles avec `@default valeur` directement dans le commentaire de la propriété de l'interface.

## FRONT-DOC-13 — Patterns par Type de Code : Hooks métier

Description + logique principale + comportement en cas d'erreur + `@example` avec composant consommateur. Le bloc `/** */` précède immédiatement `export function`.

## FRONT-DOC-14 — Patterns par Type de Code : Fonctions utilitaires

Description + comportements limites explicités + `@param` si sémantique non évidente + `@returns` + `@example` avec 2-3 cas concrets.

## FRONT-DOC-15 — Patterns par Type de Code : Types et interfaces complexes

Description globale du rôle + `@see` vers la doc associée + commentaire inline sur chaque propriété non évidente avec `@default` si applicable.

## FRONT-DOC-16 — Patterns par Type de Code : Stores Zustand

Description du périmètre de l'état global + `@example` montrant l'accès au store. Commentaires inline sur les propriétés d'état non évidentes.

## FRONT-DOC-17 — Patterns par Type de Code : Composants features complexes

Décrire le workflow métier (étapes), les comportements de persistance ou de reprise, puis un `@example` minimal avec les props essentielles.

## FRONT-DOC-18 — Commentaires Inline : Patterns recommandés

Expliquer les règles métier non évidentes, les workarounds (préfixe `NOTE:`), les décisions de performance (memoïsation), et les dettes techniques (`TODO:`, `FIXME:`, `HACK:`).

## FRONT-DOC-19 — Commentaires Inline : Prefixes standards

`TODO:` amélioration planifiée, `FIXME:` bug connu, `NOTE:` contexte important, `HACK:` workaround temporaire avec référence au problème.

## FRONT-DOC-20 — Règles d'Écriture : Langue et style

TSDoc et commentaires toujours en anglais. Style concis à l'impératif — commencer par un verbe (`Calculates`, `Returns`, `Handles`).

## FRONT-DOC-21 — Règles d'Écriture : Bonnes pratiques

Première ligne = résumé complet. Ligne vide avant détails supplémentaires. `@example` prêt à l'emploi. Mettre à jour la doc quand le code change.

## FRONT-DOC-22 — Règles d'Écriture : Anti-patterns

Ne pas redonder avec le type (`@param name - string`), ne pas reformuler le nom de la fonction (`Gets the user by ID`), ne pas laisser une documentation incorrecte ou trop verbeuse pour un code évident.

## FRONT-DOC-23 — Intégration avec l'Éditeur : Support IDE

TSDoc alimente les hover tooltips, l'autocomplétion, le panneau Quick Info (`@example`) et les liens navigables (`{@link}`). Bien documenter améliore directement l'expérience de développement.

## FRONT-DOC-24 — Intégration avec l'Éditeur : Snippets recommandés

Configurer les snippets `tsdoc` et `tsdocex` dans VS Code pour générer rapidement les blocs `/** */` avec les tags essentiels.
