import DefaultTheme from 'vitepress/theme'
import { h, onMounted } from 'vue'
import { decorateZoomables, installZoomListener } from './zoom-viewer'
import SiteFooter from './components/SiteFooter.vue'
import Icone from './components/Icone.vue'
import FondaNavMenu from './components/fonda/FondaNavMenu.vue'
import FondaSpy from './components/fonda/FondaSpy.vue'
import './custom.css'
// Pages Concepts (nouvelle charte) : styles rattachés à .fcx, sans effet ailleurs
import './components/fonda/fonda-concepts.css'

export default {
  extends: DefaultTheme,
  // <Icone nom="…" /> utilisable dans toutes les pages Markdown
  enhanceApp({ app }) {
    app.component('Icone', Icone)
    // Entrée « Plugin Fonda-Code » de la barre de navigation (méga-menu)
    app.component('FondaNavMenu', FondaNavMenu)
    // Suivi de la section en cours dans les pages Concepts
    app.component('FondaSpy', FondaSpy)
  },
  // Pied de page du site (copyright), sur toutes les pages : le pied natif de VitePress est masqué dès qu'il y a une barre latérale
  Layout: () => h(DefaultTheme.Layout, null, {
    'layout-bottom': () => h(SiteFooter)
  }),
  setup() {
    // Plan de page (colonne de droite) : retire les pastilles emoji colorées des titres (🟢🔵🟠🟣), sans toucher aux titres du corps
    const stripOutlineEmojis = () => {
      document.querySelectorAll('.VPDocAsideOutline .outline-link').forEach((link) => {
        const node = link.firstChild
        if (node?.nodeType === Node.TEXT_NODE && /[\u{1F534}\u{1F535}\u{1F7E0}-\u{1F7EB}]/u.test(node.nodeValue ?? '')) {
          node.nodeValue = node.nodeValue!.replace(/[\u{1F534}\u{1F535}\u{1F7E0}-\u{1F7EB}]️?\s*/gu, '')
        }
      })
    }

    onMounted(() => {
      installZoomListener()

      // Les diagrammes Mermaid sont rendus après le chargement et à chaque navigation :
      // on décore au fil des mutations du DOM plutôt qu'après un délai fixe
      let pending = false
      new MutationObserver(() => {
        if (pending) return
        pending = true
        requestAnimationFrame(() => {
          pending = false
          stripOutlineEmojis()
          decorateZoomables()
        })
      }).observe(document.body, { childList: true, subtree: true })
      stripOutlineEmojis()
      decorateZoomables()
    })
  }
}
