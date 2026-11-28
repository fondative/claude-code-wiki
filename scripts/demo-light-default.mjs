// Ouvre une démo Insight Hub en thème clair par défaut, dans le site VitePress construit.
// La démo garde son bouton de bascule ; seul le défaut change : « suivre le système » (auto) devient « clair »,
// et le choix d'un visiteur qui bascule reste mémorisé. La configuration de la démo (générée par le plugin)
// n'est pas modifiée : le réglage est appliqué ici, à chaque synchronisation (sync-example-wiki.sh).
//
// Deux endroits, écrits par VitePress dans tout site construit :
//   - le script de chaque page, qui pose le thème avant l'affichage : localStorage.getItem('vitepress-theme-appearance') || 'auto'
//   - le code de bascule (useDark), qui reprend la main ensuite : initialValue: () => (… === 'dark' ? 'dark' : 'auto')
// S'ils sont introuvables (version de VitePress différente), le script s'arrête en erreur plutôt que de publier en silence.
//
// Usage : node demo-light-default.mjs <dossier du site construit>

import { readdirSync, readFileSync, statSync, writeFileSync } from 'node:fs'
import { join } from 'node:path'

const siteDir = process.argv[2]
if (!siteDir) {
  console.error('Usage : node demo-light-default.mjs <site>')
  process.exit(1)
}

const PAGE = /(localStorage\.getItem\((["'])vitepress-theme-appearance\2\)\s*\|\|\s*)(["'])auto\3/g
const PAGE_DONE = /localStorage\.getItem\((["'])vitepress-theme-appearance\1\)\s*\|\|\s*(["'])light\2/
const TOGGLE = /(storageKey:\s*[\w$]+,\s*initialValue:\s*\(\)\s*=>\s*\(?\s*[\w$]+\s*===\s*(["'])dark\2\s*\?\s*\2dark\2\s*:\s*)(["'])auto\3/g
const TOGGLE_DONE = /storageKey:\s*[\w$]+,\s*initialValue:\s*\(\)\s*=>\s*\(?\s*[\w$]+\s*===\s*(["'])dark\1\s*\?\s*\1dark\1\s*:\s*(["'])light\2/

const walk = (dir) =>
  readdirSync(dir).flatMap((name) => {
    const p = join(dir, name)
    return statSync(p).isDirectory() ? walk(p) : [p]
  })

let pages = 0
let pagesDone = 0
let toggles = 0
let togglesDone = 0
for (const file of walk(siteDir).filter((f) => /\.(html|js)$/.test(f))) {
  const src = readFileSync(file, 'utf8')
  const isHtml = file.endsWith('.html')
  const re = isHtml ? PAGE : TOGGLE
  let n = 0
  const out = src.replace(re, (_, head, _q, q) => {
    n++
    return `${head}${q}light${q}`
  })
  if (n) writeFileSync(file, out)
  if (isHtml) {
    pages += n
    if (!n && PAGE_DONE.test(src)) pagesDone++
  } else {
    toggles += n
    if (!n && TOGGLE_DONE.test(src)) togglesDone++
  }
}

if (!(pages + pagesDone) || !(toggles + togglesDone)) {
  console.error(`Thème clair par défaut : réglage introuvable (pages : ${pages + pagesDone}, bascule : ${toggles + togglesDone}). Version de VitePress différente ?`)
  process.exit(1)
}
console.log(`Thème clair par défaut : ${pages} page(s) et ${toggles} fichier(s) de bascule modifiés` +
  (pagesDone + togglesDone ? ` (${pagesDone + togglesDone} déjà réglé(s))` : ''))
