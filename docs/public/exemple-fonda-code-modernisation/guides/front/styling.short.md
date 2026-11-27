# Guide Styling

## FRONT-STY-01 — Pas de CSS custom
Jamais de CSS custom sauf cas exceptionnel. Utiliser exclusivement les classes Tailwind et les composants Shadcn existants.

## FRONT-STY-02 — Structure du projet
`components/ui/` pour les composants de base (Shadcn). `features/` organisé par fonctionnalité. Une page = un fichier dans `app/routes/`.

## FRONT-STY-03 — Structure des pages
Chaque page a un `<h1>` avec `text-2xl font-bold`. Espacement vertical principal : `space-y-6`. Actions principales en haut à droite de l'en-tête.

## FRONT-STY-04 — Layout par défaut
Container principal : `container mx-auto px-4 py-6`. Height minimum : `min-h-screen`. Background : `bg-background`.

## FRONT-STY-05 — Layouts spécifiques
Auth : centré avec `max-w-md`. Dashboard : grille 4 colonnes pour les métriques sur desktop. Sidebar : largeur fixe `w-64`.

## FRONT-STY-06 — Menu et navigation sidebar
Navigation sidebar : variant `ghost` + `justify-start`. Icônes : `h-4 w-4` avec `mr-2`. Header : hauteur fixe `h-16`.

## FRONT-STY-07 — Icônes lucide-react
Utiliser `lucide-react` exclusivement. Taille par défaut `h-4 w-4`, taille pour boutons `h-5 w-5`. Import individuel : `import { User, Settings } from 'lucide-react'`.

## FRONT-STY-08 — Couleurs des boutons par action
`default` (confirmer, créer), `secondary` (annuler, programmer), `outline` (modifier, voir), `destructive` (supprimer, abandonner), `ghost`/`link` (navigation).

## FRONT-STY-09 — Composants UI Shadcn
Ajouter progressivement selon les besoins. Toujours utiliser les composants Shadcn existants plutôt que d'en créer de nouveaux.
