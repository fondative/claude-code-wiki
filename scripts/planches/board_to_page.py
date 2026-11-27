"""Planche validée (.dc.html) → page du wiki (.md, HTML dans .fcx ; le texte reste cherchable).

Reconstitution du convertisseur perdu (concepts2md.py) : contenu = <main class="ct"> + <aside class="otl">,
le menu de gauche de la planche (aside.sbx) est remplacé par celui de VitePress.
Usage : python3 -I scripts/planches/board_to_page.py <dossier project> <Planche.dc.html> <titre> <description> > docs/<page>.md
"""
import re
import sys
from pathlib import Path

ROUTES = {
    'Concepts-01-Intro': '/introduction/',
    'Concepts-02-Architecture': '/introduction/architecture',
    'Concepts-03-Essentiel': '/concepts/which-mechanism',
    'Concepts-04-ClaudeMd': '/concepts/claude-md',
    'Concepts-05-Settings': '/concepts/settings',
    'Concepts-06-Rules': '/concepts/rules',
    'Concepts-07-Skills': '/concepts/skills',
    'Concepts-08-Agents': '/concepts/agents',
    'Concepts-09-Hooks': '/concepts/hooks',
    'Concepts-10-Mcp': '/concepts/mcp',
    'Concepts-11-Plugins': '/concepts/plugins',
    'Concepts-12-Commands': '/concepts/commands',
    'Guide-1-Demarrage': '/guide/getting-started',
    'Guide-2-Regles': '/guide/best-practices',
    'Guide-3-Pieges': '/guide/warns',
    'Reference-1-Glossaire': '/reference/glossary',
    'Reference-2-Cheatsheet': '/reference/cheatsheet',
    'Methodologie-v2': '/fonda-code/methodology',
    'Manuel-1-Vue': '/fonda-code/manuel/',
    'Manuel-2-Structure': '/fonda-code/manuel/structure',
    'Manuel-3-Pipeline': '/fonda-code/manuel/pipeline',
    'Manuel-4-Qualite': '/fonda-code/manuel/qualite',
    'Manuel-5-Modeles': '/fonda-code/manuel/modeles',
}

ANCHOR = '<a class="header-anchor" href="#{0}" aria-hidden="true">#</a>'


def body(src: str) -> str:
    i = src.index('<main class="ct">')
    a = src.index('<aside class="otl"', i)
    j = src.index('</aside>', a) + len('</aside>')
    return src[i:j]


def links(t: str) -> str:
    def board(m):
        name, frag = m.group(1), m.group(2) or ''
        if name not in ROUTES:
            raise SystemExit(f'planche sans route : {name}')
        return f""":href="withBase('{ROUTES[name]}{frag}')\""""
    t = re.sub(r'href="([A-Za-z0-9-]+)\.dc\.html(#[^"]*)?"', board, t)
    # liens internes absolus (/reference/…) : même traitement, pour le chemin de base du site
    t = re.sub(r'(?<![:\w])href="(/(?!/)[^"]*)"', lambda m: f""":href="withBase('{m.group(1)}')\"""", t)
    return t


def slug(text: str) -> str:
    import unicodedata
    t = re.sub(r'<[^>]+>', '', text)
    t = unicodedata.normalize('NFD', t).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')


def headings(t: str) -> str:
    t = re.sub(r'<h3>(.*?)</h3>', lambda m: f'<h3 id="{slug(m.group(1))}">{m.group(1)}</h3>', t, flags=re.S)
    t = re.sub(r'<h1>(.*?)</h1>', lambda m: f'<h1 id="top">{m.group(1)}{ANCHOR.format("top")}</h1>', t, count=1, flags=re.S)
    t = re.sub(r'<(h[23]) id="([^"]+)"([^>]*)>(.*?)</\1>',
               lambda m: f'<{m.group(1)} id="{m.group(2)}"{m.group(3)}>{m.group(4)}{ANCHOR.format(m.group(2))}</{m.group(1)}>', t, flags=re.S)
    return t


def layout(t: str) -> str:
    """Retire l'indentation et les lignes vides hors <pre> ; dans un <pre>, une ligne vide terminerait le bloc HTML."""
    out, inpre = [], False
    for line in t.split('\n'):
        if inpre:
            out.append(line if line.strip() else '<span></span>')
        else:
            s = line.strip()
            if s:
                out.append(s)
        depth = len(re.findall(r'<pre[\s>]', line)) - line.count('</pre>')
        inpre = (inpre + depth) > 0
    # un <pre> reste collé aux lignes voisines (sinon le bloc HTML du Markdown s'interromprait)
    joined = []
    for line in out:
        if joined and (line.startswith('<pre') or joined[-1].endswith('</pre>')):
            joined[-1] += line
        else:
            joined.append(line)
    return '\n'.join(joined)


def convert(src: str, title: str, desc: str) -> str:
    t = body(src)
    assert '{{' not in t, 'syntaxe {{ interdite dans une page VitePress'
    t = headings(links(t))
    t = layout(t)
    head = (f'---\nlayout: page\ntitle: "{title}"\ndescription: "{desc}"\n---\n\n'
            '<script setup>\nimport { withBase } from \'vitepress\'\n</script>\n\n'
            '<!-- Page générée depuis la planche validée (artifact « Planches menu Fonda-Code ») ; le texte reste ici, donc cherchable. -->\n'
            '<div class="fcx">\n<div class="fc th-light">\n<div class="body doc cx3">\n')
    return head + t + '\n</div>\n</div>\n<FondaSpy />\n</div>\n'


if __name__ == '__main__':
    proj, name, title, desc = sys.argv[1:5]
    sys.stdout.write(convert(Path(proj, name).read_text(), title, desc))
