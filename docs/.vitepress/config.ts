import { defineConfig } from 'vitepress'
import { withMermaid } from 'vitepress-plugin-mermaid'
import { existsSync } from 'node:fs'
import { join } from 'node:path'

// Chemin de base du site (miroir GitHub Pages : servi sous /fonda-code/, le nom du dépôt)
const SITE_BASE = '/fonda-code/'

// Démos Fonda-Code (sous-sites statiques dans public/, construits par scripts/sync-example-wiki.sh) :
// exemple-fonda-code-modernisation (legacy migré) et exemple-fonda-code-evolution (projet qui évolue)
const EXAMPLE_WIKIS = ['exemple-fonda-code-modernisation', 'exemple-fonda-code-evolution'].map((d) => `${SITE_BASE}${d}/`)
const publicDir = join(__dirname, '..', 'public')

// ---- Menu et barres latérales : comprendre → appliquer → outiller → consulter ----
// Les pages gardent leurs URLs ; seuls les regroupements changent.

// Ordre de lecture des pages Concepts = les familles de la page Philosophie & Vision :
// contexte (CLAUDE.md, Rules, Skills), contrôle (Settings, Hooks), extension (Agents, MCP, Plugins), puis l'ancien format
const conceptsFr = [
  { text: 'L\'essentiel : quelle brique ?', link: '/concepts/which-mechanism' },
  { text: 'CLAUDE.md', link: '/concepts/claude-md' },
  { text: 'Rules', link: '/concepts/rules' },
  { text: 'Skills', link: '/concepts/skills' },
  { text: 'Settings', link: '/concepts/settings' },
  { text: 'Hooks', link: '/concepts/hooks' },
  { text: 'Agents', link: '/concepts/agents' },
  { text: 'MCP', link: '/concepts/mcp' },
  { text: 'Plugins', link: '/concepts/plugins' },
  { text: 'Commands (ancien format)', link: '/concepts/commands' }
]

// Menu de gauche, le même pour /introduction/ et /concepts/ (planche validée « 7 · Concepts ») :
// deux liens mis en avant, puis les pages rangées par famille
const conceptsSidebarFr = [
  { text: 'Cheatsheet', link: '/reference/cheatsheet' },
  { text: 'Règles d\'or', link: '/guide/best-practices' },
  {
    text: 'Démarrer',
    items: [
      { text: 'Philosophie & Vision', link: '/introduction/' },
      { text: 'Architecture .claude/', link: '/introduction/architecture' },
      conceptsFr[0]
    ]
  },
  { text: 'Contexte', items: conceptsFr.slice(1, 4) },
  { text: 'Contrôle', items: conceptsFr.slice(4, 6) },
  { text: 'Extension', items: conceptsFr.slice(6, 9) },
  { text: 'Ancien format', items: [{ text: 'Commands', link: '/concepts/commands' }] },
  { text: 'Voir aussi', items: [{ text: 'Glossaire', link: '/reference/glossary' }] }
]

const guideFr = [
  { text: 'Démarrage rapide', link: '/guide/getting-started' },
  { text: 'Règles d\'or', link: '/guide/best-practices' },
  { text: 'Catalogue des pièges', link: '/guide/warns' }
]

// Menu de gauche de la rubrique (planche validée « 8 · Bonnes pratiques ») : même modèle que celui des Concepts
const guideSidebarFr = [
  { text: 'Cheatsheet', link: '/reference/cheatsheet' },
  { text: 'Glossaire', link: '/reference/glossary' },
  { text: 'Bonnes pratiques', items: guideFr },
  {
    text: 'Voir aussi',
    items: [
      { text: 'Philosophie & Vision', link: '/introduction/' },
      { text: 'L\'essentiel : quelle brique ?', link: '/concepts/which-mechanism' }
    ]
  }
]

const referenceFr = [
  { text: 'Glossaire', link: '/reference/glossary' },
  { text: 'Cheatsheet', link: '/reference/cheatsheet' }
]

// Menu de gauche de la rubrique (planches validées « 9 · Référence ») : même modèle que celui des Bonnes pratiques
const referenceSidebarFr = [
  { text: 'Règles d\'or', link: '/guide/best-practices' },
  { text: 'Catalogue des pièges', link: '/guide/warns' },
  { text: 'Référence', items: referenceFr },
  {
    text: 'Voir aussi',
    items: [
      { text: 'Philosophie & Vision', link: '/introduction/' },
      { text: 'L\'essentiel : quelle brique ?', link: '/concepts/which-mechanism' }
    ]
  }
]

const conceptsEn = [
  { text: 'Essentials: which building block?', link: '/en/concepts/which-mechanism' },
  { text: 'CLAUDE.md', link: '/en/concepts/claude-md' },
  { text: 'Rules', link: '/en/concepts/rules' },
  { text: 'Skills', link: '/en/concepts/skills' },
  { text: 'Settings', link: '/en/concepts/settings' },
  { text: 'Hooks', link: '/en/concepts/hooks' },
  { text: 'Agents', link: '/en/concepts/agents' },
  { text: 'MCP', link: '/en/concepts/mcp' },
  { text: 'Plugins', link: '/en/concepts/plugins' },
  { text: 'Commands (former format)', link: '/en/concepts/commands' }
]

const conceptsSidebarEn = [
  { text: 'Cheatsheet', link: '/en/reference/cheatsheet' },
  { text: 'Golden Rules', link: '/en/guide/best-practices' },
  {
    text: 'Get started',
    items: [
      { text: 'Philosophy & Vision', link: '/en/introduction/' },
      { text: 'Architecture .claude/', link: '/en/introduction/architecture' },
      conceptsEn[0]
    ]
  },
  { text: 'Context', items: conceptsEn.slice(1, 4) },
  { text: 'Control', items: conceptsEn.slice(4, 6) },
  { text: 'Extension', items: conceptsEn.slice(6, 9) },
  { text: 'Former format', items: [{ text: 'Commands', link: '/en/concepts/commands' }] },
  { text: 'See also', items: [{ text: 'Glossary', link: '/en/reference/glossary' }] }
]

const guideEn = [
  { text: 'Getting Started', link: '/en/guide/getting-started' },
  { text: 'Golden Rules', link: '/en/guide/best-practices' },
  { text: 'Pitfall Catalog', link: '/en/guide/warns' }
]

const guideSidebarEn = [
  { text: 'Cheatsheet', link: '/en/reference/cheatsheet' },
  { text: 'Glossary', link: '/en/reference/glossary' },
  { text: 'Best Practices', items: guideEn },
  {
    text: 'See also',
    items: [
      { text: 'Philosophy & Vision', link: '/en/introduction/' },
      { text: 'Essentials: which building block?', link: '/en/concepts/which-mechanism' }
    ]
  }
]

const referenceEn = [
  { text: 'Glossary', link: '/en/reference/glossary' },
  { text: 'Cheatsheet', link: '/en/reference/cheatsheet' }
]

export default withMermaid(defineConfig({
  base: SITE_BASE,
  // Thème clair uniquement : pas de mode sombre ni de bascule dans la barre
  appearance: false,

  // public/ ne contient que des fichiers statiques (dont les démos et leurs artefacts .md bruts) : jamais des pages
  srcExclude: ['public/**'],

  // En dev, résout les URLs propres du wiki d'exemple (/page → page.html, /dossier/ → index.html),
  // comme le fait un hébergeur statique en production
  vite: {
    plugins: [{
      name: 'example-wiki-clean-urls',
      configureServer(server) {
        server.middlewares.use((req, _res, next) => {
          const [path, query = ''] = (req.url ?? '').split('?')
          if (EXAMPLE_WIKIS.some((w) => path.startsWith(w)) && !/\.[a-z0-9]+$/i.test(path)) {
            const file = path.endsWith('/') ? `${path}index.html` : `${path}.html`
            if (existsSync(join(publicDir, file.slice(SITE_BASE.length)))) req.url = file + (query ? `?${query}` : '')
          }
          next()
        })
      }
    }]
  },

  // Nom du wiki, comme l'ancienne version ; le logo Fondative complet le précède dans la barre (icône seule sous 900 px, voir custom.css)
  title: 'AI Coding Workflows',
  // Pas de « Dernière mise à jour » en bas des pages (le tampon de version suffit)
  lastUpdated: false,

  // VitePress ne préfixe pas les liens de `head` par `base` : le chemin de base est ajouté ici
  head: [
    ['link', { rel: 'icon', type: 'image/png', sizes: '32x32', href: `${SITE_BASE}favicon-32x32.png` }],
    ['link', { rel: 'icon', type: 'image/png', sizes: '192x192', href: `${SITE_BASE}favicon-192x192.png` }],
    ['link', { rel: 'apple-touch-icon', href: `${SITE_BASE}favicon-192x192.png` }],
  ],

  locales: {
    // Sélecteur de langue masqué le temps de traduire toutes les pages en anglais : sans `label`, VitePress ne l'affiche nulle part
    // (barre, menu « … », menu mobile). Les pages /en/ restent construites. Pour le rétablir : label: 'Français' et label: 'English'.
    root: {
      lang: 'fr-FR',
      description: 'Référentiel complet pour maîtriser Agents, Skills, Rules, Hooks et MCP',
      themeConfig: {
        // Barre du haut (planche validée « 1 bis · Navigation globale ») : Plugin en premier, un méga-menu par rubrique.
        // Contenu des menus : theme/components/fonda/nav-menus.ts
        nav: [
          { component: 'FondaNavMenu', props: { menu: 'plugin', lang: 'fr' } },
          { component: 'FondaNavMenu', props: { menu: 'concepts', lang: 'fr' } },
          { component: 'FondaNavMenu', props: { menu: 'guide', lang: 'fr' } },
          { component: 'FondaNavMenu', props: { menu: 'reference', lang: 'fr' } }
        ],
        sidebar: {
          '/introduction/': conceptsSidebarFr,
          '/concepts/': conceptsSidebarFr,
          '/guide/': guideSidebarFr,
          '/reference/': referenceSidebarFr
        },
        outline: {
          level: [2, 3],
          label: 'Sur cette page'
        },
        editLink: {
          pattern: '#',
          text: 'Suggérer une modification'
        },
        docFooter: {
          prev: 'Page précédente',
          next: 'Page suivante'
        }
      }
    },
    en: {
      lang: 'en-US',
      link: '/en/',
      description: 'Complete reference for mastering Agents, Skills, Rules, Hooks and MCP',
      themeConfig: {
        nav: [
          { component: 'FondaNavMenu', props: { menu: 'plugin', lang: 'en' } },
          { component: 'FondaNavMenu', props: { menu: 'concepts', lang: 'en' } },
          { component: 'FondaNavMenu', props: { menu: 'guide', lang: 'en' } },
          { component: 'FondaNavMenu', props: { menu: 'reference', lang: 'en' } }
        ],
        sidebar: {
          '/en/introduction/': conceptsSidebarEn,
          '/en/concepts/': conceptsSidebarEn,
          '/en/guide/': guideSidebarEn,
          '/en/reference/': [{ text: 'Reference', items: referenceEn }]
        },
        outline: {
          level: [2, 3],
          label: 'On this page'
        },
        editLink: {
          pattern: '#',
          text: 'Suggest a change'
        },
        docFooter: {
          prev: 'Previous page',
          next: 'Next page'
        }
      }
    }
  },

  themeConfig: {
    logo: { src: '/logo.svg', alt: 'Fondative' },

    search: {
      provider: 'local',
      options: {
        locales: {
          root: {
            translations: {
              button: {
                buttonText: 'Rechercher',
                buttonAriaLabel: 'Rechercher dans la documentation'
              },
              modal: {
                displayDetails: 'Afficher les détails',
                resetButtonTitle: 'Réinitialiser',
                backButtonTitle: 'Retour',
                noResultsText: 'Aucun résultat pour',
                footer: {
                  selectText: 'Sélectionner',
                  selectKeyAriaLabel: 'Entrée',
                  navigateText: 'Naviguer',
                  navigateUpKeyAriaLabel: 'Flèche haut',
                  navigateDownKeyAriaLabel: 'Flèche bas',
                  closeText: 'Fermer',
                  closeKeyAriaLabel: 'Échap'
                }
              }
            }
          }
        },
        miniSearch: {
          options: {
            tokenize: (text: string) => text.toLowerCase().split(/[\s\-_/]+/),
            processTerm: (term: string) =>
              term
                .normalize('NFD')
                .replace(/[\u0300-\u036f]/g, '')
                .toLowerCase()
          },
          searchOptions: {
            fuzzy: 0.2,
            prefix: true,
            boost: { title: 4, titles: 2, text: 1 },
            combineWith: 'OR'
          }
        },
        _render(src: string, env: any, md: any) {
          const html = md.render(src, env)
          if (env.frontmatter?.title) {
            return md.render(`# ${env.frontmatter.title}`) + html
          }
          return html
        }
      }
    }
  },

  // Images du contenu : enveloppées dans le conteneur plein écran des diagrammes (voir theme/index.ts)
  markdown: {
    config: (md) => {
      const defaultImage = md.renderer.rules.image!
      md.renderer.rules.image = (tokens, idx, options, env, self) =>
        `<span class="mermaid-zoom img-zoom">${defaultImage(tokens, idx, options, env, self)}</span>`

      // Encadrés propres au projet (« ::: info Chez nous », « ::: info Convention de ce projet »…) :
      // même syntaxe que les encadrés VitePress, mais un style dédié (classe project-block, voir custom.css)
      const PROJECT_TITLE = /^info\s+(Chez nous|Convention de ce projet|Heuristique de ce projet|In our project|This project's (convention|heuristic))/
      const defaultInfoOpen = md.renderer.rules.container_info_open!
      md.renderer.rules.container_info_open = (tokens, idx, options, env, self) => {
        const html = defaultInfoOpen(tokens, idx, options, env, self)
        return PROJECT_TITLE.test(tokens[idx].info.trim())
          ? html.replace('class="info custom-block"', 'class="info custom-block project-block"')
          : html
      }
    }
  },

  // Mermaid : palette claire Fondative (marine, bleu, ardoise), lisible sur fond blanc dans les deux modes
  mermaid: {
    theme: 'base',
    themeVariables: {
      primaryColor: '#EEF3FE',
      primaryTextColor: '#0F172A',
      primaryBorderColor: '#003CBE',
      secondaryColor: '#F1F5F9',
      secondaryTextColor: '#0F172A',
      secondaryBorderColor: '#94A3B8',
      tertiaryColor: '#FCEFF4',
      tertiaryTextColor: '#0F172A',
      tertiaryBorderColor: '#C81E5B',
      lineColor: '#475569',
      textColor: '#0F172A',
      fontFamily: 'Inter, system-ui, sans-serif',
      fontSize: '15px',
      clusterBkg: '#F8FAFC',
      clusterBorder: '#CBD5E1',
      nodeBorder: '#003CBE',
      mainBkg: '#EEF3FE',
      nodeTextColor: '#0F172A',
      edgeLabelBackground: '#FFFFFF',
    },
    flowchart: {
      padding: 24,
      nodeSpacing: 40,
      rankSpacing: 60,
      htmlLabels: true,
      useMaxWidth: true,
      wrappingWidth: 200,
    },
    block: {
      padding: 20,
    },
  },
  mermaidPlugin: {
    class: 'mermaid-zoom',
  },
}))
