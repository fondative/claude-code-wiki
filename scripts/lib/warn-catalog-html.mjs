// Catalogue des pièges, page française : HTML de la planche validée « 8.3 · Catalogue des pièges »
// (cartes de gravité et d'origine, une liste par gravité, les pièges constatés, la matrice par brique).
// Les parties fixes (fil d'Ariane, chapeau, bas de page) sont reprises telles quelles de la planche ;
// les nombres et les listes sont calculés depuis les WARN des pages Concepts (generate-warn-catalog.mjs).

const SVG = {"S": "<svg class=\"wc-i\" viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path d=\"M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z\"></path><path d=\"M12 8v4\"></path><path d=\"M12 16h.01\"></path></svg>", "F": "<svg class=\"wc-i\" viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path d=\"M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z\"></path></svg>", "C": "<svg class=\"wc-i\" viewBox=\"0 0 24 24\" aria-hidden=\"true\"><circle cx=\"8\" cy=\"8\" r=\"6\"></circle><path d=\"M18.09 10.37A6 6 0 1 1 10.34 18\"></path><path d=\"M7 6h1v4\"></path><path d=\"m16.71 13.88.7.71-2.82 2.82\"></path></svg>", "M": "<svg class=\"wc-i\" viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path d=\"M15.39 4.39a1 1 0 0 0 1.68-.47 2.5 2.5 0 1 1 3.01 3.01 1 1 0 0 0-.47 1.68l1.68 1.68a2.4 2.4 0 0 1 0 3.42l-1.68 1.68a1 1 0 0 1-1.68-.47 2.5 2.5 0 1 0-3.01 3.01 1 1 0 0 1 .47 1.68l-1.68 1.68a2.4 2.4 0 0 1-3.42 0l-1.68-1.68a1 1 0 0 0-1.68.47 2.5 2.5 0 1 1-3.01-3.01 1 1 0 0 0 .47-1.68l-1.68-1.68a2.4 2.4 0 0 1 0-3.42l1.68-1.68a1 1 0 0 1 1.68.47 2.5 2.5 0 1 0 3.01-3.01 1 1 0 0 1-.47-1.68l1.68-1.68a2.4 2.4 0 0 1 3.42 0z\"></path></svg>", "lab": "<svg class=\"wc-i\" viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path d=\"M10 2v7.527a2 2 0 0 1-.211.896L4.72 20.55a1 1 0 0 0 .9 1.45h12.76a1 1 0 0 0 .9-1.45l-5.069-10.127A2 2 0 0 1 14 9.527V2\"></path><path d=\"M8.5 2h7\"></path><path d=\"M7 16h10\"></path></svg>", "reg": "<svg class=\"wc-i\" viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path d=\"M21.3 15.3a2.4 2.4 0 0 1 0 3.4l-2.6 2.6a2.4 2.4 0 0 1-3.4 0L2.7 8.7a2.41 2.41 0 0 1 0-3.4l2.6-2.6a2.41 2.41 0 0 1 3.4 0Z\"></path><path d=\"m14.5 12.5 2-2\"></path><path d=\"m11.5 9.5 2-2\"></path><path d=\"m8.5 6.5 2-2\"></path><path d=\"m17.5 15.5 2-2\"></path></svg>", "doc": "<svg class=\"wc-i\" viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path d=\"M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z\"></path><path d=\"M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z\"></path></svg>", "bp": "<svg class=\"wc-i\" viewBox=\"0 0 24 24\" aria-hidden=\"true\"><circle cx=\"12\" cy=\"12\" r=\"10\"></circle><path d=\"m16.24 7.76-1.8 5.4a2 2 0 0 1-1.28 1.28l-5.4 1.8 1.8-5.4a2 2 0 0 1 1.28-1.28z\"></path></svg>"}

const SEV = {
  S: { id: 'securite', cls: 's', name: 'Sécurité', help: 'une protection qui ne protège pas, un secret exposé, une action destructrice possible' },
  F: { id: 'fiabilite', cls: 'f', name: 'Fiabilité', help: 'un comportement différent de celui attendu, souvent sans message d\'erreur' },
  C: { id: 'cout-contexte', cls: 'c', name: 'Coût &amp; contexte', help: 'des tokens, du contexte ou du temps dépensés pour rien' },
  M: { id: 'maintenabilite', cls: 'm', name: 'Maintenabilité', help: 'une configuration qui diverge ou devient difficile à faire évoluer' }
}
const ORIGIN = {
  lab: { name: 'Constaté sur le projet', help: 'constaté sur le projet de modernisation (audit, historique git, méthodologie)' },
  reg: { name: 'Règle du projet', help: 'règle du projet' },
  doc: { name: 'Doc officielle', help: 'documentation officielle' },
  bp: { name: 'Bonne pratique', help: 'bonne pratique générale' }
}
// Famille de chaque brique (pastille) : Contexte, Contrôle, Extension, ancien format
const FAMILY = { 'claude-md': 'ctx', rules: 'ctx', skills: 'ctx', settings: 'ctl', hooks: 'ctl', agents: 'ext', mcp: 'ext', plugins: 'ext', commands: 'old' }

const CROW = "<div class=\"crow\"><p class=\"crumb\"><a :href=\"withBase('/guide/getting-started')\">Bonnes pratiques</a><span aria-hidden=\"true\">›</span><span>Catalogue des pièges</span></p><span class=\"pg\"><a class=\"pg-a\" :href=\"withBase('/guide/best-practices')\" aria-label=\"Page précédente : Règles d&#x27;or\">‹</a><b>3 / 3</b><span class=\"pg-a off\" aria-hidden=\"true\">›</span></span></div>"
const SRC_ORIGIN = "<p class=\"src-note\">Un piège qui s'est produit sur le projet est classé « constaté » même si la documentation le décrit aussi ; sinon, c'est la première source citée dans sa ligne « Origine » qui compte. La pastille devant chaque brique indique sa famille : <span class=\"wc-b wc-ctx\">Contexte</span>, <span class=\"wc-b wc-ctl\">Contrôle</span>, <span class=\"wc-b wc-ext\">Extension</span>, <span class=\"wc-b wc-old\">Ancien format</span>.</p>"
const READ_INTRO = "<p>Quatre gravités, de la plus urgente à la plus diffuse : chaque carte mène à sa liste.</p>"
const LIVED_INTRO = "<p>Les pièges qui se sont réellement produits sur le projet de modernisation ou dans ce wiki : ce sont ceux qui ont le plus de chances de vous arriver.</p>"
const PAR_INTRO = "<p>Le nombre de pièges de chaque brique, par gravité ; le nom de la brique mène à sa page.</p>"
const anchor = (id) => `<a class="header-anchor" href="#${id}" aria-hidden="true">#</a>`
const plural = (n) => `${n} piège${n > 1 ? 's' : ''}`

// all : [{ slug, id, anchor, titleHtml, origin: 'lab' | 'reg' | 'doc' | 'bp', sev: 'S' | 'F' | 'C' | 'M' }]
export function renderWarnsHtml(all, PAGE_ORDER, PAGE_NAME) {
  const n = all.length
  const bySev = (k) => all.filter((w) => w.sev === k)
  const lived = all.filter((w) => w.origin === 'lab')
  const row = (w, end) => `<a class="wc-r" :href="withBase('/concepts/${w.slug}#${w.anchor}')"><span class="wc-b wc-${FAMILY[w.slug]}">${PAGE_NAME[w.slug]}</span>` +
    `<span class="wc-id">WARN-${w.id}</span><span class="wc-t">${w.titleHtml}</span>${end}</a>`
  const originTag = (o) => `<span class="wc-o wc-o-${o}">${SVG[o]}${ORIGIN[o].name}</span>`
  const sevTag = (k) => `<span class="wc-g wc-${SEV[k].cls}">${SVG[k]}${SEV[k].name}</span>`
  // la brique qui concentre le plus de pièges de sécurité (la première dans l'ordre des pages en cas d'égalité)
  const secBy = PAGE_ORDER.map((p) => [p, bySev('S').filter((w) => w.slug === p).length]).sort((a, b) => b[1] - a[1])[0]
  const out = [
    '---', 'layout: page', 'title: "Catalogue des pièges"',
    `description: "Les ${n} erreurs fréquentes (WARN) des pages Concepts, classées par gravité, avec leur origine et la page qui les détaille."`,
    '---', '', '<script setup>', "import { withBase } from 'vitepress'", '</script>', '',
    '<!-- Page générée par scripts/generate-warn-catalog.mjs, au format de la planche validée « 8.3 · Catalogue des pièges » : pour la modifier, modifier le WARN dans sa page Concepts. -->',
    '<div class="fcx">', '<div class="fc th-light">', '<div class="body doc cx3">', '<main class="ct">',
    CROW, '<header class="dh">',
    `<span class="chip"><i aria-hidden="true"></i>Bonnes pratiques · 5 minutes · ${n} pièges classés par gravité</span>`,
    `<h1 id="top">Catalogue des pièges${anchor('top')}</h1>`,
    `<p class="lead">Les <b>${n} erreurs fréquentes</b> (WARN) décrites dans les pages <a :href="withBase('/concepts/claude-md')">Concepts</a>, classées par gravité. Chaque ligne renvoie au WARN complet, avec le problème, la solution et la source. <b>Page générée</b> par <code>scripts/generate-warn-catalog.mjs</code> : pour la modifier, modifier le WARN dans sa page.</p>`,
    '<div class="retain">', '<p class="retain-h">À retenir</p>', '<ol>',
    `<li><b>Commencez par la sécurité</b> : ${plural(bySev('S').length)} où une protection ne protège pas ; ${PAGE_NAME[secBy[0]]} en concentre ${secBy[1]}.</li>`,
    `<li><b>Lisez d'abord les ${lived.length} pièges constatés</b> : ils se sont réellement produits sur le projet de modernisation ou dans ce wiki.</li>`,
    '<li><b>Corrigez à la source</b> : chaque ligne mène au WARN complet ; ce catalogue se régénère depuis les pages Concepts.</li>',
    '</ol>', '</div>', '</header>',
    `<h2 id="comment-lire-ce-catalogue">Comment lire ce catalogue${anchor('comment-lire-ce-catalogue')}</h2>`,
    '<div class="blk">', READ_INTRO, '<div class="wc-sv">',
    ...Object.entries(SEV).map(([k, s]) => `<a class="wc-sc wc-${s.cls}" href="#${s.id}"><span class="wc-sc-h"><span class="wc-sc-i">${SVG[k]}</span><span class="wc-sc-n">${bySev(k).length}</span></span><b>${s.name}</b><span>${s.help}</span></a>`),
    '</div>',
    `<h3 id="origine">Origine de chaque piège${anchor('origine')}</h3>`,
    '<div class="wc-og">',
    ...Object.entries(ORIGIN).map(([o, x]) => {
      const head = `<span class="wc-oc-h"><span class="wc-o wc-o-${o}">${SVG[o]}${x.name}</span><span class="wc-oc-n">${all.filter((w) => w.origin === o).length}</span></span><span>${x.help}</span>`
      return o === 'lab' ? `<a class="wc-oc" href="#les-pieges-constates-sur-le-projet">${head}</a>` : `<div class="wc-oc">${head}</div>`
    }),
    '</div>', SRC_ORIGIN, '</div>',
    ...Object.entries(SEV).flatMap(([k, s]) => bySev(k).length ? [
      `<h2 id="${s.id}" class="wc-h wc-${s.cls}">${SVG[k]}${s.name}${anchor(s.id)}</h2>`,
      '<div class="blk">', `<p class="wc-sub"><b>${plural(bySev(k).length)}</b> · ${s.help}.</p>`,
      `<div class="wc-ls wc-${s.cls}">`, ...bySev(k).map((w) => row(w, originTag(w.origin))), '</div>', '</div>'
    ] : []),
    `<h2 id="les-pieges-constates-sur-le-projet" class="wc-h wc-lab">${SVG.lab}Les pièges constatés sur le projet${anchor('les-pieges-constates-sur-le-projet')}</h2>`,
    '<div class="blk">', LIVED_INTRO,
    `<p class="wc-sub"><b>${plural(lived.length)}</b> · ${Object.entries(SEV).map(([k, s]) => [lived.filter((w) => w.sev === k).length, s.name.toLowerCase()]).filter(([c]) => c).map(([c, name]) => `${c} ${name}`).join(', ')}.</p>`,
    '<div class="wc-ls wc-lab">', ...lived.map((w) => row(w, sevTag(w.sev))), '</div>', '</div>',
    `<h2 id="par-brique">Par brique${anchor('par-brique')}</h2>`,
    '<div class="blk">', PAR_INTRO, '<div class="wc-mx">',
    `<div class="wc-mr wc-mh"><span>Brique</span>${Object.entries(SEV).map(([k, s]) => `<span class="wc-${s.cls}" title="${s.name}">${SVG[k]}<b>${s.name}</b></span>`).join('')}<span>Total</span></div>`,
    ...PAGE_ORDER.filter((p) => all.some((w) => w.slug === p)).map((p) => {
      const ws = all.filter((w) => w.slug === p)
      const cells = Object.entries(SEV).map(([k, s]) => { const c = ws.filter((w) => w.sev === k).length; return c ? `<span class="wc-v wc-${s.cls}"><b>${c}</b></span>` : '<span class="wc-v wc-0">·</span>' }).join('')
      return `<div class="wc-mr"><a class="wc-b wc-${FAMILY[p]}" :href="withBase('/concepts/${p}')">${PAGE_NAME[p]}</a>${cells}<span class="wc-v wc-tt">${ws.length}</span></div>`
    }),
    `<div class="wc-mr wc-mt"><span>Total</span>${Object.keys(SEV).map((k) => `<span class="wc-v">${bySev(k).length}</span>`).join('')}<span class="wc-v wc-tt">${n}</span></div>`,
    '</div>', '</div>',
    `<h2 id="pour-aller-plus-loin">Pour aller plus loin<a class="header-anchor" href="#pour-aller-plus-loin" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="rfs">
<a class="rf rf-in" :href="withBase('/guide/best-practices')"><b>Règles d'or</b><span>Les règles d'or en une ligne chacune, puis la checklist de mise en service de chaque brique.</span></a>
<a class="rf rf-in" :href="withBase('/guide/getting-started')"><b>Démarrage rapide</b><span>Sept étapes, du premier <code>CLAUDE.md</code> aux permissions et aux réglages.</span></a>
<a class="rf rf-in" :href="withBase('/concepts/which-mechanism')"><b>L'essentiel</b><span>Quelle brique pour quel besoin : les huit hésitations les plus courantes.</span></a>
</div>
</div>
<p class="src-note">Les ${n} pièges viennent des pages Concepts, vérifiées avec <b>Claude Code v2.1.295</b> contre la documentation officielle le 10 octobre 2026 ; une fonctionnalité plus récente peut manquer : voir le <a href="https://code.claude.com/docs/en/changelog">journal des modifications</a>.</p>
<nav class="pn" aria-label="Pages de la rubrique">
<a :href="withBase('/guide/best-practices')"><span>← Précédent</span><b>Règles d&#x27;or</b></a>
</nav>
</main>
<aside class="otl" aria-label="Sur cette page">
<p class="otl-t">Sur cette page</p>
<nav class="otl-l">
<a class="cur" href="#comment-lire-ce-catalogue">Comment lire ce catalogue</a>
<a href="#securite">Sécurité</a>
<a href="#fiabilite">Fiabilité</a>
<a href="#cout-contexte">Coût &amp; contexte</a>
<a href="#maintenabilite">Maintenabilité</a>
<a href="#les-pieges-constates-sur-le-projet">Les pièges constatés sur le projet</a>
<a href="#par-brique">Par brique</a>
<a href="#pour-aller-plus-loin">Pour aller plus loin</a>
</nav>
</aside>
</div>
</div>
<FondaSpy />
</div>
`
  ]
  return out.join('\n')
}
