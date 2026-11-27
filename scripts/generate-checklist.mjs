#!/usr/bin/env node
// Génère la checklist complète de la page Règles d'or
// (docs/guide/best-practices.md et docs/en/guide/best-practices.md)
// à partir des sections « Avant de mettre en service » / « Before going live » des pages Concepts.
// Seul le contenu entre <!-- checklist:start --> et <!-- checklist:end --> est remplacé.
//
// Usage : node scripts/generate-checklist.mjs   (lancé par npm run docs:generate, donc aussi par docs:dev et docs:build)

import { readFileSync, writeFileSync } from 'node:fs'
import { join, dirname } from 'node:path'
import { fileURLToPath } from 'node:url'
import { htmlChecklist } from './lib/concept-html.mjs'

const DOCS = join(dirname(fileURLToPath(import.meta.url)), '..', 'docs')
const START = '<!-- checklist:start -->'
const END = '<!-- checklist:end -->'

const PAGE_ORDER = ['claude-md', 'settings', 'rules', 'skills', 'agents', 'hooks', 'mcp', 'plugins', 'commands']
const PAGE_NAME = {
  'claude-md': 'CLAUDE.md', settings: 'Settings', rules: 'Rules', skills: 'Skills', agents: 'Agents',
  hooks: 'Hooks', mcp: 'MCP', plugins: 'Plugins', commands: 'Commands'
}

// Couleur de chaque brique, par famille (Contexte bleu, Contrôle rose, Extension marine, ancien format ardoise)
const FAMILY_COLOR = {
  'claude-md': '#003CBE', rules: '#003CBE', skills: '#003CBE', settings: '#C81E5B', hooks: '#C81E5B',
  agents: '#00287F', mcp: '#00287F', plugins: '#00287F', commands: '#64748B'
}

const LANG = {
  fr: { dir: 'concepts', page: 'guide/best-practices.md', prefix: '', section: 'Avant de mettre en service', sectionId: 'avant-de-mettre-en-service', count: (n) => `${n} points` },
  en: { dir: 'en/concepts', page: 'en/guide/best-practices.md', prefix: '/en', section: 'Before going live', sectionId: 'before-going-live', count: (n) => `${n} items` }
}

// Points « - [ ] » de la section « ## Avant de mettre en service » d'une page, liens d'ancre locale réécrits.
// Les sous-titres « ### » de la section sont conservés comme libellés en gras pour garder le contexte de chaque point.
function parsePage(lang, slug) {
  const L = LANG[lang]
  const lines = readFileSync(join(DOCS, L.dir, `${slug}.md`), 'utf8').split('\n')
  const start = lines.findIndex((l) => l.trim() === `## ${L.section}`)
  const localLinks = (text) => text.replace(/\]\(#/g, `](${L.prefix}/concepts/${slug}#`)
  if (start < 0) {
    // page générée depuis une planche : la check-list est en HTML (scripts/lib/concept-html.mjs)
    const html = htmlChecklist(lines.join('\n'), L.sectionId)
    if (!html) throw new Error(`Section « ${L.section} » introuvable dans ${L.dir}/${slug}.md`)
    const hgroups = html.filter((g) => g.items.length).map((g) => ({ label: localLinks(g.label), items: g.items.map(localLinks) }))
    const hcount = hgroups.reduce((n, g) => n + g.items.length, 0)
    if (!hcount) throw new Error(`Aucun point de checklist dans ${L.dir}/${slug}.md`)
    return { count: hcount, text: hgroups.map((g) => `**${g.label}**\n\n` + g.items.join('\n')).join('\n\n') }
  }
  const groups = [] // { label, items }
  let current = { label: null, items: [] }
  let inFence = false
  for (const line of lines.slice(start + 1)) {
    if (/^\s*```/.test(line)) inFence = !inFence
    if (inFence) continue
    if (/^## /.test(line)) break
    const sub = line.match(/^###\s+(.+?)\s*(\{#[^}]*\})?\s*$/)
    if (sub) {
      if (current.items.length) groups.push(current)
      current = { label: localLinks(sub[1]), items: [] }
      continue
    }
    if (/^- \[ \] /.test(line)) current.items.push(localLinks(line))
  }
  if (current.items.length) groups.push(current)
  const count = groups.reduce((n, g) => n + g.items.length, 0)
  if (!count) throw new Error(`Aucun point de checklist dans ${L.dir}/${slug}.md`)
  const text = groups.map((g) => (g.label ? `**${g.label}**\n\n` : '') + g.items.join('\n')).join('\n\n')
  return { count, text }
}

// Dans les cartes de la checklist, un code trop long doit pouvoir passer à la ligne (classe « p » de la planche) :
// les chemins de dossier (« …/ », « ~/… ») et les commandes longues ci-dessous.
const WRAP_CODES = new Set(['claude --plugin-dir ./mon-plugin', 'cd &lt;BACKEND_TARGET&gt; &amp;&amp; docker compose exec -T app &lt;binaire&gt; 2&gt;&amp;1', 'php bin/phpunit'])
const wrapCodes = (s) => s.replace(/<code(?: class="(\w)")?>(.*?)<\/code>/g, (m, cls, c) =>
  cls !== 'p' && (/\/$|^~\//.test(c) || WRAP_CODES.has(c)) ? `<code class="p">${c}</code>` : m)

// Page générée depuis la planche (HTML dans .fcx) : groupes de points repris tels quels des pages Concepts,
// au format de la planche validée « 8.2 · Règles d'or » (sommaire des briques, une carte par brique, ancres chk-<brique>).
function htmlGroups(lang, slug) {
  const L = LANG[lang]
  const text = readFileSync(join(DOCS, L.dir, `${slug}.md`), 'utf8')
  const a = text.indexOf(`<h2 id="${L.sectionId}"`)
  if (a < 0) throw new Error(`Section « ${L.section} » introuvable dans ${L.dir}/${slug}.md`)
  const b = text.indexOf('<h2', a + 1)
  const sec = text.slice(a, b < 0 ? undefined : b)
  // lien d'ancre locale → lien vers la page de la brique
  const local = (s) => s.replace(/(?<![:\w])href="#([^"]+)"/g, (_, id) => `:href="withBase('${L.prefix}/concepts/${slug}#${id}')"`)
  const groups = [...sec.matchAll(/<div class="chk-g"><p class="chk-h">(.*?)<\/p><ul>(.*?)<\/ul><\/div>/gs)].map((m) => ({
    label: m[1],
    items: [...m[2].matchAll(/<li>(.*?)<\/li>/gs)].map((x) => wrapCodes(local(x[1].trim())))
  })).filter((g) => g.items.length)
  if (!groups.length) throw new Error(`Aucun point de checklist dans ${L.dir}/${slug}.md`)
  return groups
}

function renderHtml(lang, src, a, b) {
  const L = LANG[lang]
  const all = PAGE_ORDER.map((slug) => ({ slug, groups: htmlGroups(lang, slug) }))
  all.forEach((x) => { x.count = x.groups.reduce((n, g) => n + g.items.length, 0) })
  const total = all.reduce((n, x) => n + x.count, 0)
  const page = (slug, frag = '') => `:href="withBase('${L.prefix}/concepts/${slug}${frag}')"`
  const out = [
    `<nav class="go-ckn" aria-label="Briques de la checklist"><span class="go-ckt"><b>${total}</b> points · ${all.length} briques</span>`,
    ...all.map((x) => `<a href="#chk-${x.slug}" style="--fc:${FAMILY_COLOR[x.slug]}">${PAGE_NAME[x.slug]}<i>${x.count}</i></a>`),
    '</nav>',
    '<div class="go-cks">',
    ...all.flatMap((x) => [
      `<div class="go-ck" style="--fc:${FAMILY_COLOR[x.slug]}">`,
      `<div class="go-ck-h"><h3 id="chk-${x.slug}"><a ${page(x.slug)}>${PAGE_NAME[x.slug]}</a><a class="header-anchor" href="#chk-${x.slug}" aria-hidden="true">#</a></h3>` +
        `<span class="go-ck-n">${L.count(x.count)}</span><a class="go-ck-s" ${page(x.slug, '#' + L.sectionId)}>${L.section}</a></div>`,
      '<div class="chk">',
      ...x.groups.flatMap((g) => [`<div class="chk-g"><p class="chk-h">${g.label}</p><ul>`, ...g.items.map((i) => `<li>${i}</li>`), '</ul></div>']),
      '</div>',
      '</div>'
    ]),
    '</div>'
  ]
  // pas de ligne vide : la page est un seul bloc HTML
  writeFileSync(join(DOCS, L.page), `${src.slice(0, a + START.length)}\n${out.join('\n')}\n${src.slice(b)}`)
  return total
}

function render(lang) {
  const L = LANG[lang]
  const file = join(DOCS, L.page)
  const src = readFileSync(file, 'utf8')
  const a = src.indexOf(START)
  const b = src.indexOf(END)
  if (a < 0 || b < a) throw new Error(`Marqueurs ${START} / ${END} absents de ${L.page}`)
  if (src.includes('<div class="fcx">')) return renderHtml(lang, src, a, b)

  let total = 0
  const blocks = PAGE_ORDER.map((slug) => {
    const { count, text } = parsePage(lang, slug)
    total += count
    const url = `${L.prefix}/concepts/${slug}`
    return `### [${PAGE_NAME[slug]}](${url}) · ${L.count(count)}\n\n${text}`
  })

  const out = `${src.slice(0, a + START.length)}\n\n${blocks.join('\n\n')}\n\n${src.slice(b)}`
  writeFileSync(file, out)
  return total
}

for (const lang of Object.keys(LANG)) console.log(`${LANG[lang].page} : ${render(lang)} points de checklist`)
