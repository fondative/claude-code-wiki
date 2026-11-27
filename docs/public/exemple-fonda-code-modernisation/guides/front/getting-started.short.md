# Guide de Démarrage

## FRONT-GEN-01 — Prérequis
Node.js 20+ et npm sont requis. L'API backend doit être démarrée et accessible sur http://localhost:8000 avant de lancer le frontend.

## FRONT-GEN-02 — Installation
Installer les dépendances avec `npm install`, puis copier la configuration avec `cp .env.example .env`.

## FRONT-GEN-03 — Variables d'environnement
Une seule variable est requise : `VITE_API_BASE_URL` doit pointer vers l'URL de base de l'API backend (ex: `http://localhost:8000/api`).

## FRONT-GEN-04 — Démarrage
Lancer `npm run dev` pour démarrer le serveur de développement. L'application est ensuite accessible sur http://localhost:5173.

## FRONT-GEN-05 — Scripts Principaux
Cinq scripts couvrent l'essentiel du workflow : `dev` (développement), `build` (production), `test` (tests), `lint` (vérification du code) et `format` (formatage).

## FRONT-GEN-06 — Workflow de Développement
Démarrer avec `npm run dev`, lancer les tests en continu avec `npm run test --watch` pendant le développement, et exécuter `npm run lint && npm run test` avant chaque commit.

## FRONT-GEN-07 — Vérifications
Vérifier que le frontend répond avec `curl http://localhost:5173`. Un statut 200 confirme que le serveur de développement est opérationnel.

## FRONT-GEN-08 — Port occupé
Si le port 5173 est déjà utilisé, spécifier un port alternatif avec `npm run dev -- --port 3000`.

## FRONT-GEN-09 — Cache corrompu
En cas de comportements inattendus liés aux dépendances, supprimer `node_modules` et `package-lock.json`, puis relancer `npm install` pour repartir d'un état propre.

## FRONT-GEN-10 — API inaccessible
Vérifier que le backend est bien démarré et que la variable `VITE_API_BASE_URL` dans `.env` pointe vers la bonne URL. Les guides disponibles ensuite : Architecture, Code Standards et Routing.
