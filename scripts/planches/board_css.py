"""Ajoute à fonda-concepts.css une section CSS d'une planche (entre deux commentaires « /* xxx.css */ »), préfixée par .fcx."""
import re, sys
board, section, bundle = sys.argv[1:4]
s = open(board).read(); st = s[s.index('<style>') + 7:s.index('</style>')]
a = st.index(f'/* {section} */'); b = st.find('\n/* ', st.find('.css */', a + len(section) + 6) + 1)
nxt = re.search(r'\n/\* [a-z-]+\.css \*/', st[a + 5:])
sec = st[a:a + 5 + nxt.start()] if nxt else st[a:]
sec = re.sub(r'/\*.*?\*/', '', sec, flags=re.S)

def pre(sel):
    return ','.join(('.fcx ' + x.strip()) for x in sel.split(',') if x.strip())

out = []
def walk(t):
    i = 0
    while i < len(t):
        m = re.compile(r'\s*([^{}]+)\{').match(t, i)
        if not m: break
        sel = m.group(1).strip(); j = m.end()
        if sel.startswith('@media'):
            depth, k = 1, j
            while depth:
                depth += {'{': 1, '}': -1}.get(t[k], 0); k += 1
            out.append(sel + '{'); walk(t[j:k - 1]); out.append('}'); i = k
        else:
            k = t.index('}', j); out.append(pre(sel) + '{' + ' '.join(t[j:k].split()) + '}'); i = k + 1
walk(sec)
css = open(bundle).read()
marker = f'/* {section} (planche validée) */'
if marker in css: raise SystemExit('déjà présent')
open(bundle, 'a').write('\n' + marker + '\n' + '\n'.join(out) + '\n')
print(len(out), 'lignes ajoutées')
