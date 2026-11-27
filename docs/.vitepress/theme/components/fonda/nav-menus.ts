// Menus de la barre du haut (planche validée « 1 bis · Navigation globale ») : une entrée par rubrique,
// Plugin en premier. Rendus par FondaNavMenu.vue (méga-menu au survol, accordéon dans le menu mobile).
// Seul endroit où figure la version du plugin affichée dans la barre.

export const PLUGIN_VERSION = '1.19.0'

export interface NavItem { text: string; desc?: string; link: string; icon?: string; ext?: boolean }
export interface NavCol { title: string; color: string; tag?: string; isNew?: boolean; items: NavItem[] }
export interface NavMenu {
  label: string
  // page en cours dans la rubrique : testé sur page.relativePath (ex. « concepts/hooks.md »)
  match: string
  kind: 'plugin' | 'wide' | 'small'
  head?: { title: string; version: string; desc: string }
  cols: NavCol[]
  foot?: { label: string; item: NavItem; code?: string; all: NavItem }
}

// Icônes : contenu d'un <svg viewBox="0 0 24 24"> au trait
const I = {
  map: '<path d="m9 3-6 3v15l6-3 6 3 6-3V3l-6 3z"/><path d="M9 3v15M15 6v15"/>',
  chart: '<path d="M3 3v18h18"/><path d="m7 15 4-4 3 3 5-6"/>',
  grid: '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>',
  layers: '<path d="m12 2 10 5-10 5L2 7z"/><path d="m2 17 10 5 10-5"/><path d="m2 12 10 5 10-5"/>',
  shield: '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
  folder: '<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
  compass: '<circle cx="12" cy="12" r="10"/><path d="m16.2 7.8-2.1 6.3-6.3 2.1 2.1-6.3z"/>',
  alert: '<path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"/><path d="M12 9v4M12 17h.01"/>',
  bulb: '<path d="M9 18h6"/><path d="M10 22h4"/><path d="M12 2a7 7 0 0 0-4 12.7V17h8v-2.3A7 7 0 0 0 12 2z"/>',
  file: '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/><path d="M8 13h8M8 17h6"/>',
  list: '<path d="m3 7 2 2 4-4"/><path d="m3 17 2 2 4-4"/><path d="M13 6h8M13 12h8M13 18h8"/>',
  spark: '<path d="M12 3l1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9z"/>',
  sliders: '<path d="M4 21v-7M4 10V3M12 21v-9M12 8V3M20 21v-5M20 12V3M1 14h6M9 8h6M17 16h6"/>',
  bolt: '<path d="M13 2 3 14h9l-1 8 10-12h-9z"/>',
  bot: '<rect x="3" y="8" width="18" height="12" rx="2"/><path d="M12 8V4"/><path d="M9 13v2M15 13v2"/>',
  plug: '<path d="M12 22v-5"/><path d="M9 8V2"/><path d="M15 8V2"/><path d="M18 8v5a4 4 0 0 1-4 4h-4a4 4 0 0 1-4-4V8z"/>',
  box: '<path d="M21 8 12 3 3 8v8l9 5 9-5z"/><path d="M3 8l9 5 9-5"/><path d="M12 13v8"/>',
  term: '<path d="m4 17 6-6-6-6"/><path d="M12 19h8"/>',
  rocket: '<path d="M4.5 16.5c-1.5 1.3-2 5-2 5s3.7-.5 5-2c.7-.8.7-2.1-.1-2.9a2.2 2.2 0 0 0-2.9-.1z"/><path d="M12 15l-3-3a22 22 0 0 1 2-4A12.9 12.9 0 0 1 22 2c0 2.7-.8 7.5-6 11a22 22 0 0 1-4 2z"/>',
  star: '<path d="M12 2l3 6.5 7 .8-5.2 4.7 1.5 7L12 17.5 5.7 21l1.5-7L2 9.3l7-.8z"/>',
  book: '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/>'
}

// Couleurs : familles des pages Concepts (Contexte bleu, Contrôle rose, Extension marine), Démarrer ardoise
const C = { slate: '#334155', blue: '#003CBE', pink: '#C81E5B', navy: '#00287F' }

// La Méthodologie est la page d'accueil du wiki
const METHODO = '/'
const MANUEL = '/fonda-code/manuel/'
const MOD = '/exemple-fonda-code-modernisation/'
const EVO = '/exemple-fonda-code-evolution/'

const fr: Record<string, NavMenu> = {
  plugin: {
    label: 'Plugin Fonda-Code', match: '^(fonda-code/|index\\.md$)', kind: 'plugin',
    head: { title: 'Fonda-Code', version: `Version ${PLUGIN_VERSION} · dernière version`, desc: 'Le plugin qui mène de la spécification au code livré, avec des garde-fous à chaque étape.' },
    cols: [
      { title: 'Mis en avant', color: C.pink, items: [
        { text: 'Méthodologie Fonda-Code', desc: 'Les atouts, les garde-fous et la méthode', link: METHODO, icon: I.map },
        { text: 'Cas réel : modernisation ↗', desc: 'L’Insight Hub d’un legacy migré', link: MOD, icon: I.chart, ext: true },
        { text: 'Cas réel : évolution ↗', desc: 'L’Insight Hub d’un projet qui évolue', link: EVO, icon: I.chart, ext: true }
      ] },
      { title: 'Manuel d’utilisation', color: C.navy, isNew: true, items: [
        { text: 'Vue d’ensemble', desc: 'Par où commencer, selon le projet', link: MANUEL, icon: I.grid },
        { text: 'Pipeline', desc: 'Les étapes, de la demande au code', link: MANUEL + 'pipeline', icon: I.layers },
        { text: 'Contrôle qualité', desc: 'Relectures, note sur 100, arrêts', link: MANUEL + 'qualite', icon: I.shield }
      ] },
      { title: 'Référence du plugin', color: C.blue, items: [
        { text: 'Structure du plugin', desc: 'Skills, sous-agents, hooks', link: MANUEL + 'structure', icon: I.folder },
        { text: 'Stratégie de modèles', desc: 'Quel modèle pour quelle tâche', link: MANUEL + 'modeles', icon: I.compass },
        { text: 'Garde-fous et arrêts', desc: 'Quand le plugin s’arrête', link: MANUEL + 'qualite#arrets', icon: I.alert },
        { text: 'Fonda Insight Hub', desc: 'La documentation tenue à jour', link: METHODO + '#preuve', icon: I.chart }
      ] }
    ]
  },
  concepts: {
    label: 'Concepts', match: '^(concepts|introduction)/', kind: 'wide',
    cols: [
      { title: 'Démarrer', color: C.slate, items: [
        { text: 'Philosophie & Vision', desc: 'La boucle agentique, les trois familles', link: '/introduction/', icon: I.bulb },
        { text: 'Architecture .claude/', desc: 'Où vit la configuration', link: '/introduction/architecture', icon: I.folder },
        { text: 'L’essentiel : quelle brique ?', desc: 'Les 8 hésitations et leur réponse', link: '/concepts/which-mechanism', icon: I.compass }
      ] },
      { title: 'Contexte', tag: 'informe', color: C.blue, items: [
        { text: 'CLAUDE.md', desc: 'Les instructions de chaque session', link: '/concepts/claude-md', icon: I.file },
        { text: 'Rules', desc: 'Des consignes ciblées par fichiers', link: '/concepts/rules', icon: I.list },
        { text: 'Skills', desc: 'Le savoir-faire chargé à la demande', link: '/concepts/skills', icon: I.spark }
      ] },
      { title: 'Contrôle', tag: 'contraint', color: C.pink, items: [
        { text: 'Settings', desc: 'Autoriser, demander, refuser', link: '/concepts/settings', icon: I.sliders },
        { text: 'Hooks', desc: 'Des scripts lancés par Claude Code', link: '/concepts/hooks', icon: I.bolt }
      ] },
      { title: 'Extension', tag: 'ajoute', color: C.navy, items: [
        { text: 'Agents', desc: 'Déléguer à un contexte neuf', link: '/concepts/agents', icon: I.bot },
        { text: 'MCP', desc: 'Des outils pour les services externes', link: '/concepts/mcp', icon: I.plug },
        { text: 'Plugins', desc: 'Empaqueter et partager', link: '/concepts/plugins', icon: I.box }
      ] }
    ],
    foot: {
      label: 'Ancien format',
      item: { text: 'Commands : l’ancien format des skills', link: '/concepts/commands', icon: I.term },
      code: '/nom',
      all: { text: 'Toutes les pages Concepts →', link: '/introduction/' }
    }
  },
  guide: {
    label: 'Bonnes pratiques', match: '^guide/', kind: 'small',
    cols: [{ title: 'Bonnes pratiques', color: C.blue, items: [
      { text: 'Démarrage rapide', desc: 'Configurer un projet en 7 étapes', link: '/guide/getting-started', icon: I.rocket },
      { text: 'Règles d’or', desc: '24 règles et la check-list de 169 points', link: '/guide/best-practices', icon: I.star },
      { text: 'Catalogue des pièges', desc: '54 erreurs classées par gravité', link: '/guide/warns', icon: I.alert }
    ] }]
  },
  reference: {
    label: 'Référence', match: '^reference/', kind: 'small',
    cols: [{ title: 'Référence', color: C.navy, items: [
      { text: 'Glossaire', desc: '83 termes de A à W', link: '/reference/glossary', icon: I.book },
      { text: 'Cheatsheet', desc: 'Raccourcis, commandes et modes en un coup d’œil', link: '/reference/cheatsheet', icon: I.grid }
    ] }]
  }
}

// Anglais : mêmes menus ; la documentation du plugin n'existe qu'en français
const en: Record<string, NavMenu> = {
  plugin: {
    label: 'Fonda-Code plugin', match: '^(en/)?fonda-code/', kind: 'plugin',
    head: { title: 'Fonda-Code', version: `Version ${PLUGIN_VERSION} · latest`, desc: 'From specification to shipped code, with guardrails at every step. Documentation in French.' },
    cols: [
      { title: 'Featured', color: C.pink, items: [
        { text: 'Fonda-Code methodology (FR)', desc: 'Strengths, guardrails and method', link: METHODO, icon: I.map },
        { text: 'Real case: modernisation ↗', desc: 'The Insight Hub of a migrated legacy', link: MOD, icon: I.chart, ext: true },
        { text: 'Real case: evolution ↗', desc: 'The Insight Hub of an evolving project', link: EVO, icon: I.chart, ext: true }
      ] },
      { title: 'User manual (FR)', color: C.navy, items: [
        { text: 'Overview', desc: 'Where to start, by project type', link: MANUEL, icon: I.grid },
        { text: 'Pipeline', desc: 'The steps, from request to code', link: MANUEL + 'pipeline', icon: I.layers },
        { text: 'Quality control', desc: 'Reviews, score out of 100, stops', link: MANUEL + 'qualite', icon: I.shield }
      ] },
      { title: 'Plugin reference (FR)', color: C.blue, items: [
        { text: 'Plugin structure', desc: 'Skills, subagents, hooks', link: MANUEL + 'structure', icon: I.folder },
        { text: 'Model strategy', desc: 'Which model for which task', link: MANUEL + 'modeles', icon: I.compass },
        { text: 'Guardrails and stops', desc: 'When the plugin stops', link: MANUEL + 'qualite#arrets', icon: I.alert },
        { text: 'Fonda Insight Hub', desc: 'Documentation kept up to date', link: METHODO + '#preuve', icon: I.chart }
      ] }
    ]
  },
  concepts: {
    label: 'Concepts', match: '^en/(concepts|introduction)/', kind: 'wide',
    cols: [
      { title: 'Get started', color: C.slate, items: [
        { text: 'Philosophy & Vision', desc: 'The agentic loop, the three families', link: '/en/introduction/', icon: I.bulb },
        { text: 'Architecture .claude/', desc: 'Where the configuration lives', link: '/en/introduction/architecture', icon: I.folder },
        { text: 'Essentials: which building block?', desc: 'The 8 common hesitations, answered', link: '/en/concepts/which-mechanism', icon: I.compass }
      ] },
      { title: 'Context', tag: 'informs', color: C.blue, items: [
        { text: 'CLAUDE.md', desc: 'Instructions for every session', link: '/en/concepts/claude-md', icon: I.file },
        { text: 'Rules', desc: 'Instructions scoped to files', link: '/en/concepts/rules', icon: I.list },
        { text: 'Skills', desc: 'Know-how loaded on demand', link: '/en/concepts/skills', icon: I.spark }
      ] },
      { title: 'Control', tag: 'constrains', color: C.pink, items: [
        { text: 'Settings', desc: 'Allow, ask, deny', link: '/en/concepts/settings', icon: I.sliders },
        { text: 'Hooks', desc: 'Scripts run by Claude Code', link: '/en/concepts/hooks', icon: I.bolt }
      ] },
      { title: 'Extension', tag: 'adds', color: C.navy, items: [
        { text: 'Agents', desc: 'Delegate to a fresh context', link: '/en/concepts/agents', icon: I.bot },
        { text: 'MCP', desc: 'Tools for external services', link: '/en/concepts/mcp', icon: I.plug },
        { text: 'Plugins', desc: 'Package and share', link: '/en/concepts/plugins', icon: I.box }
      ] }
    ],
    foot: {
      label: 'Former format',
      item: { text: 'Commands: the former skill format', link: '/en/concepts/commands', icon: I.term },
      code: '/name',
      all: { text: 'All Concepts pages →', link: '/en/introduction/' }
    }
  },
  guide: {
    label: 'Best Practices', match: '^en/guide/', kind: 'small',
    cols: [{ title: 'Best Practices', color: C.blue, items: [
      { text: 'Getting Started', desc: 'Set up a project in 7 steps', link: '/en/guide/getting-started', icon: I.rocket },
      { text: 'Golden Rules', desc: 'The rules and the full checklist', link: '/en/guide/best-practices', icon: I.star },
      { text: 'Pitfall Catalog', desc: 'Common mistakes, ranked by severity', link: '/en/guide/warns', icon: I.alert }
    ] }]
  },
  reference: {
    label: 'Reference', match: '^en/reference/', kind: 'small',
    cols: [{ title: 'Reference', color: C.navy, items: [
      { text: 'Glossary', desc: 'Every term, A to W', link: '/en/reference/glossary', icon: I.book },
      { text: 'Cheatsheet', desc: 'Shortcuts, commands and modes at a glance', link: '/en/reference/cheatsheet', icon: I.grid }
    ] }]
  }
}

export const MENUS: Record<'fr' | 'en', Record<string, NavMenu>> = { fr, en }
