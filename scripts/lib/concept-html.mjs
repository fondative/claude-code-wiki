// Pages Concepts générées depuis les planches validées : le contenu est du HTML dans le .md
// (voir le commentaire en tête de ces pages). Ce module en extrait les WARN et la check-list,
// pour generate-warn-catalog.mjs et generate-checklist.mjs, qui lisent aussi les pages encore en Markdown.

// HTML d'une page → Markdown d'une ligne (liens, code, gras, italique, badge « Chez nous »)
export function htmlToMd(s) {
  return s
    .replace(/<a class="header-anchor"[^>]*>.*?<\/a>/g, '')
    .replace(/<span class="hm-t">Chez nous<\/span>\s*/g, '\u0000CHEZNOUS\u0000')
    .replace(/<code[^>]*>(.*?)<\/code>/g, (_, c) => '`' + c + '`')
    .replace(/<a [^>]*?(?::href="withBase\('([^']+)'\)"|href="([^"]+)")[^>]*>(.*?)<\/a>/g, (_, w, h, t) => `[${t}](${w || h})`)
    .replace(/<\/?(?:b|strong)>/g, '**')
    .replace(/<\/?(?:i|em)>/g, '*')
    .replace(/<[^>]+>/g, '')
    .replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&amp;/g, '&')
    .replace(/\u0000CHEZNOUS\u0000/g, '<span class="chez-nous">Chez nous</span> ')
    .replace(/\s+/g, ' ')
    .trim()
}

// Les WARN d'une page : <h3 id="warn-NNN"><span class="wrn-id">WARN-NNN</span>Titre</h3> suivi de <p class="wrn-o">Origine : …</p>
export function htmlWarns(text) {
  const re = /<h3 id="(warn-(\d{3}))"><span class="wrn-id">WARN-\d{3}<\/span>(.*?)<\/h3>\s*<p class="wrn-o">(.*?)<\/p>/gs
  return [...text.matchAll(re)].map((m) => ({
    anchor: m[1],
    id: m[2],
    title: htmlToMd(m[3]),
    titleHtml: m[3].replace(/<a class="header-anchor"[^>]*>.*?<\/a>/g, '').trim(),
    origin: htmlToMd(m[4]).replace(/^(?:Origine|Origin)\s*:\s*/, '')
  }))
}

// La check-list d'une page : la section <h2 id="…">, puis des groupes <p class="chk-h">Libellé</p><ul><li>…</li></ul>
export function htmlChecklist(text, sectionId) {
  const a = text.indexOf(`<h2 id="${sectionId}"`)
  if (a < 0) return null
  const b = text.indexOf('<h2', a + 1)
  const sec = text.slice(a, b < 0 ? undefined : b)
  return [...sec.matchAll(/<p class="chk-h">(.*?)<\/p>\s*<ul>(.*?)<\/ul>/gs)].map((m) => ({
    label: htmlToMd(m[1]),
    items: [...m[2].matchAll(/<li>(.*?)<\/li>/gs)].map((x) => '- [ ] ' + htmlToMd(x[1]))
  }))
}
