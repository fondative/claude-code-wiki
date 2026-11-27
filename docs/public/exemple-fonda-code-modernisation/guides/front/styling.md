# Guide Styling

## FRONT-STY-01 — Pas de CSS custom

**Jamais de CSS custom sauf cas exceptionnel.** Utiliser exclusivement les classes Tailwind et les composants Shadcn existants.

## FRONT-STY-02 — Structure du projet

Respecter la structure : `components/ui/` pour les composants de base, organiser par fonctionnalités dans `features/`, une page = un fichier dans `app/routes/`.

## FRONT-STY-03 — Structure des pages

Chaque page doit avoir un titre `<h1>` avec `text-2xl font-bold`. Utiliser `space-y-6` pour l'espacement vertical principal. Actions principales en haut à droite de l'en-tête.

## FRONT-STY-04 — Layout par défaut

Container principal : `container mx-auto px-4 py-6`. Height minimum : `min-h-screen`. Background : `bg-background`.

## FRONT-STY-05 — Layouts spécifiques

- Auth : centré avec `max-w-md`
- Dashboard : grille 4 colonnes pour les métriques sur desktop
- Sidebar : largeur fixe `w-64`

## FRONT-STY-06 — Menu et navigation

Navigation sidebar : toujours variant `ghost` avec `justify-start`. Icônes : taille `h-4 w-4` avec `mr-2`. Header : hauteur fixe `h-16`.

## FRONT-STY-07 — Icônes

Utiliser les icônes de `lucide-react`. Taille par défaut : `h-4 w-4` (16px). Taille pour boutons : `h-5 w-5` (20px). Import individuel : `import { User, Settings } from 'lucide-react'`.

## FRONT-STY-08 — Couleurs des boutons par action

- **Actions principales** : `variant="default"` (Confirmer, Enregistrer, Créer)
- **Actions secondaires** : `variant="secondary"` (Annuler, Programmer)
- **Actions neutres** : `variant="outline"` (Modifier, Voir)
- **Actions destructives** : `variant="destructive"` (Supprimer, Abandonner)
- **Navigation** : `variant="ghost"` ou `variant="link"`

## FRONT-STY-09 — Composants UI

Ajouter progressivement selon les besoins. Toujours utiliser les composants Shadcn existants.
