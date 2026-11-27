// Rendu statique fidèle d'une planche .dc.html : exécute renderVals() avec un état donné, déroule <sc-for>/<sc-if>, remplit les trous.
// Usage : node dcrender.mjs <planche.dc.html> <sortie.html> '<état JSON>'
import fs from 'fs';
const [src, out, stateJson] = process.argv.slice(2);
const s = fs.readFileSync(src, 'utf8');
const helmet = s.match(/<helmet>([\s\S]*?)<\/helmet>/)[1];
let body = s.slice(s.indexOf('</helmet>') + 9, s.indexOf('</x-dc>'));
const code = s.match(/<script type="text\/x-dc" data-dc-script[^>]*>([\s\S]*?)<\/script>/)[1];
class DCLogic { constructor(p) { this.props = p || {}; this.state = {}; } setState(o) { Object.assign(this.state, o); } }
const Component = new Function('DCLogic', code + '\nreturn Component;')(DCLogic);
const c = new Component({}); Object.assign(c.state, JSON.parse(stateJson || '{}'));
const vals = c.renderVals();
const get = (scope, path) => {
  path = path.trim();
  if (path === 'true') return true; if (path === 'false') return false;
  let v = scope; for (const k of path.split('.')) { if (v == null) return undefined; v = v[k]; }
  return v;
};
const esc = (x) => String(x).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
let missing = new Set();
function fill(t, scope) {
  return t.replace(/\{\{([^}]*)\}\}/g, (_, p) => { const v = get(scope, p); if (v === undefined) { missing.add(p.trim()); return ''; } return typeof v === 'function' ? '' : esc(v); });
}
function render(t, scope) {
  let outS = '', i = 0;
  const re = /<(sc-for|sc-if)\b([^>]*)>/g;
  while (true) {
    re.lastIndex = i; const m = re.exec(t);
    if (!m) { outS += fill(t.slice(i), scope); break; }
    outS += fill(t.slice(i, m.index), scope);
    const tag = m[1]; let depth = 1, j = m.index + m[0].length; const open = new RegExp(`<${tag}\\b|</${tag}>`, 'g');
    let end;
    while (depth) { open.lastIndex = j; const n = open.exec(t); if (!n) throw new Error('fermeture manquante ' + tag); depth += n[0].startsWith('</') ? -1 : 1; j = n.index + n[0].length; if (!depth) end = n.index; }
    const inner = t.slice(m.index + m[0].length, end);
    const attr = (a) => (m[2].match(new RegExp(a + '="\\{\\{([^}]*)\\}\\}"')) || m[2].match(new RegExp(a + '="([^"]*)"')) || [])[1];
    if (tag === 'sc-if') { if (get(scope, attr('value'))) outS += render(inner, scope); }
    else { const list = get(scope, attr('list')) || []; const as = attr('as'); if (!Array.isArray(list)) missing.add('list:' + attr('list')); (Array.isArray(list) ? list : []).forEach((x, k) => { outS += render(inner, { ...scope, [as]: x, $index: k }); }); }
    i = j;
  }
  return outS;
}
body = render(body, vals);
if (missing.size) console.error('TROUS NON RÉSOLUS :', [...missing].join(', '));
fs.writeFileSync(out, '<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">' + helmet + '</head><body>' + body + '</body></html>');
