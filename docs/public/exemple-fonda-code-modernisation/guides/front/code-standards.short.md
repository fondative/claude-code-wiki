# Standards de Code

## FRONT-STD-01 — Conventions de Nommage : Fichiers et Dossiers

Kebab-case pour tous les fichiers et dossiers. Préfixe `use-` pour les hooks (`use-products.ts`), suffixe `-store.ts` pour les stores (`auth-store.ts`).

## FRONT-STD-02 — Conventions de Nommage : Code TypeScript/React

PascalCase pour composants et types, camelCase pour fonctions et variables, UPPER_SNAKE_CASE pour constantes. Préfixes `is`/`has`/`can` pour les booléens.

## FRONT-STD-03 — Style Guide : Indentation et espaces

2 espaces obligatoires (Prettier). Ligne vide après les imports. Pas d'espaces en fin de ligne.

## FRONT-STD-04 — Style Guide : Longueur de ligne

100 caractères maximum par ligne. Retours à la ligne pour les longues signatures de fonctions.

## FRONT-STD-05 — Style Guide : Formatting (Prettier)

Simple quotes pour les strings, pas de trailing commas, double quotes pour HTML/CSS, semicolons obligatoires.

## FRONT-STD-06 — Style Guide : Imports

Trois groupes ordonnés : React/externes, bibliothèques tierces, imports internes `@/`. Une ligne par import, `import type` pour les types, paths absolus `@/`, triés alphabétiquement dans chaque groupe.

```typescript
import { useState } from 'react';
import { useQuery } from '@tanstack/react-query';

import { Button } from '@/components/ui/button';
import type { User } from '@/types/user';
```

## FRONT-STD-07 — Documentation : Approche Pragmatique

TSDoc obligatoire pour hooks métier complexes, utilitaires, types complexes et composants avec logique métier. Optionnel pour hooks simples et pages. Interdit pour composants UI Shadcn et code évident.

## FRONT-STD-08 — Commentaires : Règles générales

Commentaires en anglais uniquement. Expliquer le pourquoi, jamais le quoi. Supprimer les commentaires obsolètes.

## FRONT-STD-09 — Commentaires : Commentaires TODO

Utiliser les préfixes standards `TODO:`, `FIXME:`, `NOTE:` pour baliser les dettes techniques ou les cas particuliers.

## FRONT-STD-10 — Linting & Formatting : ESLint

Configuration stricte avec règles React + TypeScript, React Hooks et React Refresh. Globals browser et es2020.

## FRONT-STD-11 — Linting & Formatting : Prettier

```json
{ "singleQuote": true, "trailingComma": "none", "printWidth": 100, "tabWidth": 2 }
```

## FRONT-STD-12 — Linting & Formatting : TypeScript

Mode strict activé. `noUnusedLocals`, `noUnusedParameters` et `noFallthroughCasesInSwitch` obligatoires. Typage explicite pour props et retours. Pas de `any` — utiliser `unknown`.

## FRONT-STD-13 — Conventions Spécifiques : Composants React

Function declaration (pas d'arrow function), destructuring des props dans la signature, interface exportée pour les props, handlers préfixés `handle`.

```typescript
export function ProductCard({ product, onSelect }: ProductCardProps) { ... }
export interface ProductCardProps { product: Product; onSelect?: (p: Product) => void; }
```

## FRONT-STD-14 — Conventions Spécifiques : Hooks personnalisés

Types de retour explicites, nommage `handle` pour les callbacks internes, retourner un objet `as const` pour l'inférence TypeScript.

## FRONT-STD-15 — Conventions Spécifiques : Stores (Zustand)

Interface d'état explicite, logique métier dans le store (pas dans les composants), pattern `create<State>()((set, get) => ...)`.

## FRONT-STD-16 — Conventions Spécifiques : API Clients

Structure CRUD standardisée — un objet exporté par ressource avec méthodes typées (`getAll`, `getById`, `create`, `update`, `delete`).

## FRONT-STD-17 — Code Review : Checklist

Nommage, TSDoc (complexes seulement), types sans `any`, tests unitaires, DRY, gestion d'erreurs, performance (memo), accessibilité, sécurité, imports absolus, pas de console.log, commentaires en anglais.
