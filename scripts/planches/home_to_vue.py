"""Planche « 0 · Accueil » → composant Vue du wiki (FondaHome.vue).

Entrée : la planche Accueil.dc.html produite par home_board.py.
Conversion du gabarit de planche en gabarit Vue :
  <sc-for list="{{ xs }}" as="x">   → <template v-for="(x, x_i) in v.xs" :key="x_i">
  <sc-if value="{{ c }}">           → <template v-if="v.c">
  attr="{{ x }}"                     → :attr="v.x"   (onClick → @click, href → lien du site, src → capture du wiki)
  {{ x }} dans le texte              → {{ v.x }}
Liens : planches → routes du wiki, /… → withBase, #… inchangés ; captures → /fonda-code/captures/.
La logique (classe Component, renderVals) est reprise telle quelle et appelée avec un état réactif.
Usage : python3 -I scripts/planches/home_to_vue.py <Accueil.dc.html> docs/.vitepress/theme/components/fonda/FondaHome.vue
"""
import re
import sys
from pathlib import Path

src = Path(sys.argv[1]).read_text()
body = src[src.index('<main>'):src.index('<footer class="ft">')]  # sans la barre de la planche ni son pied de page (le wiki a les siens)
css = src[src.index('<style>') + 7:src.index('/* Barre globale retenue')].replace('body{margin:0;background:#fff}\n', '')
script = re.search(r'<script type="text/x-dc" data-dc-script[^>]*>(.*?)</script>', src, re.S).group(1)

ROUTES = {
    'Concepts-01-Intro': '/introduction/', 'Concepts-03-Essentiel': '/concepts/which-mechanism',
    'Guide-1-Demarrage': '/guide/getting-started', 'Guide-2-Regles': '/guide/best-practices', 'Guide-3-Pieges': '/guide/warns',
    'Reference-1-Glossaire': '/reference/glossary', 'Reference-2-Cheatsheet': '/reference/cheatsheet',
    'Manuel-1-Vue': '/fonda-code/manuel/', 'Manuel-3-Pipeline': '/fonda-code/manuel/pipeline',
}
ROOTS = {'tabs', 'cur', 'steps', 'st', 'nav', 'flow', 'pcls', 'psel', 'ppick', 'pcur'}
loop_vars = set(re.findall(r'<sc-for [^>]*as="(\w+)"', body))
assert not (loop_vars & ROOTS), loop_vars & ROOTS


def expr(x):
    x = x.strip()
    if x in ('true', 'false'):
        return x
    root = re.match(r'\w+', x).group(0)
    if root in ROOTS:
        return 'v.' + x
    assert root in loop_vars, f'trou inconnu : {x}'
    return x


t = body
# boucles et conditions
t = re.sub(r'<sc-for list="\{\{([^}]*)\}\}" as="(\w+)"[^>]*>',
           lambda m: f'<template v-for="({m.group(2)}, {m.group(2)}_i) in {expr(m.group(1))}" :key="{m.group(2)}_i">', t)
t = re.sub(r'<sc-if value="\{\{([^}]*)\}\}"[^>]*>', lambda m: f'<template v-if="{expr(m.group(1))}">', t)
t = t.replace('</sc-for>', '</template>').replace('</sc-if>', '</template>')


# attributs liés
def attr(m):
    name, x = m.group(1), expr(m.group(2))
    if name == 'onClick':
        return f'@click="{x}"'
    if name == 'href':
        return f':href="link({x})"'
    if name == 'src':
        return f':src="cap({x})"'
    return f':{name}="{x}"'


t = re.sub(r'([\w-]+|onClick)="\{\{([^}]*)\}\}"', attr, t)
# texte
t = re.sub(r'\{\{([^}]*)\}\}', lambda m: '{{ ' + expr(m.group(1)) + ' }}', t)


# liens statiques
def board(m):
    name, frag = m.group(1), m.group(2) or ''
    if name not in ROUTES:
        raise SystemExit(f'planche sans route : {name}')
    return f''':href="withBase('{ROUTES[name]}{frag}')\"'''


t = re.sub(r'(?<![:\w])href="([A-Za-z0-9-]+)\.dc\.html(#[^"]*)?"', board, t)
t = re.sub(r'(?<![:\w])href="(/(?!/)[^"]*)"', lambda m: f''':href="withBase('{m.group(1)}')\"''', t)
t = re.sub(r'(?<![:\w])src="captures/([\w-]+\.jpg)"', lambda m: f''':src="withBase('/fonda-code/captures/{m.group(1)}')\"''', t)
assert '.dc.html' not in t and 'sc-for' not in t and 'sc-if' not in t
assert not re.search(r'(?<![:\w])(href|src)="(?!#|https?:)[^"]', t), re.search(r'(?<![:\w])(href|src)="(?!#|https?:)[^"]{0,60}', t)

# une ligne par balise ouvrante de section, pour un fichier lisible
t = re.sub(r'\n\s*\n', '\n', t).strip()

# compatibilité VitePress : les titres héritent sinon d'une hauteur de ligne fixe (24 px) du thème
css = ".fh{line-height:normal}\n.fh :is(h1,h2,h3,h4){line-height:normal}\n.fh [id]{scroll-margin-top:calc(var(--vp-nav-height, 64px) + 16px)}\n" + css

vue = f'''<script setup>
// Page d'accueil du wiki : la Méthodologie Fonda-Code (planche validée « 0 · Accueil », artifact « Planches menu Fonda-Code »).
// Généré par scripts/planches/home_to_vue.py depuis la planche : ne pas modifier à la main, regénérer.
// La logique d'origine (classe Component, renderVals) est reprise telle quelle, appelée avec un état réactif.
import {{ reactive, computed, nextTick }} from 'vue'
import {{ withBase }} from 'vitepress'

class DCLogic {{ constructor(p) {{ this.props = p || {{}} }} }}
{script.strip()}

const comp = new Component({{}})
const S = reactive(comp.state)
comp.state = S
comp.setState = (o) => {{
  const prev = {{ ...S }}
  Object.assign(S, o)
  if (comp.componentDidUpdate) nextTick(() => comp.componentDidUpdate(comp.props, prev))
}}
const v = computed(() => comp.renderVals())
// liens des données : chemins du site (démos), passés par le chemin de base
const link = (u) => (u && u.startsWith('/') ? withBase(u) : u)
// captures d'Insight Hub : public/fonda-code/captures/
const cap = (u) => withBase('/fonda-code/' + u)
</script>

<template>
<div class="fh">
{t}
</div>
</template>

<style>
/* Styles de la planche, tous rattachés à .fh : sans effet sur le reste du wiki */
{css.strip()}
</style>
'''
Path(sys.argv[2]).write_text(vue)
print('ok', len(vue))
