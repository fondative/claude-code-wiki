# Guide de Démarrage

## FRONT-GEN-01 — Prérequis

- **Node.js** 20+ et **npm**
- **API Backend** démarrée sur http://localhost:8000

## FRONT-GEN-02 — Installation

```bash
# Installer les dépendances
npm install

# Copier la configuration
cp .env.example .env
```

## FRONT-GEN-03 — Variables d'environnement

```env
# URL de l'API backend
VITE_API_BASE_URL=http://localhost:8000/api
```

## FRONT-GEN-04 — Démarrage

```bash
# Démarrer en mode développement
npm run dev
```

L'application est accessible sur http://localhost:5173

## FRONT-GEN-05 — Scripts Principaux

```bash
npm run dev       # Mode développement
npm run build     # Build production  
npm run test      # Tests
npm run lint      # Vérifier le code
npm run format    # Formater le code
```

## FRONT-GEN-06 — Workflow de Développement

1. **Démarrer** : `npm run dev`
2. **Tests en continu** : `npm run test --watch` 
3. **Avant commit** : `npm run lint && npm run test`

## FRONT-GEN-07 — Vérifications

```bash
# Frontend accessible  
curl http://localhost:5173
```

## FRONT-GEN-08 — Port occupé

```bash
npm run dev -- --port 3000
```

## FRONT-GEN-09 — Cache corrompu

```bash
rm -rf node_modules package-lock.json
npm install
```

## FRONT-GEN-10 — API inaccessible

Vérifier que le backend est démarré et `VITE_API_BASE_URL` est correct.

- **Architecture** : [Architecture](architecture.md)
- **Conventions** : [Code Standards](code-standards.md) 
- **Routing** : [Routing](routing.md)
