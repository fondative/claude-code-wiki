"""Ancienne page Markdown → points à retrouver dans la planche (liens, ancres, code, blocs, phrases)."""
import re, sys, html, unicodedata
sys.path.insert(0, __import__("os").path.dirname(__file__))
from board_to_page import ROUTES, body
old = open(sys.argv[1]).read(); src = open(sys.argv[2]).read()
b = body(src)
# liens de la planche, normalisés en routes
b_links = set()
for m in re.finditer(r'href="([^"]+)"', b):
    h = m.group(1); mm = re.match(r'([A-Za-z0-9-]+)\.dc\.html(#.*)?$', h)
    b_links.add(ROUTES[mm.group(1)] + (mm.group(2) or '') if mm else h)
text = html.unescape(re.sub(r'<[^>]+>', ' ', b)); flat = re.sub(r'\s+', ' ', text)
def norm(s): return re.sub(r'\s+', ' ', unicodedata.normalize('NFC', s)).strip()
miss = []
for m in re.finditer(r'\]\(([^)]+)\)', old):
    l = m.group(1)
    if l not in b_links: miss.append(('lien', l))
for c in set(re.findall(r'`([^`\n]+)`', old)):
    if c not in flat and html.escape(c) not in b: miss.append(('code', c))
for blk in re.findall(r'```[a-z]*\n(.*?)```', old, re.S):
    for line in blk.splitlines():
        if line.strip() and norm(line) not in norm(text): miss.append(('bloc', line))
# phrases : chaque segment de texte de plus de 25 caractères, sans syntaxe Markdown
prose = re.sub(r'```.*?```', '', old, flags=re.S)
prose = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', prose); prose = re.sub(r'[`*>#|]|^:::.*$|^- ', ' ', prose, flags=re.M)
for seg in re.split(r'[.;:\n()→—]', prose):
    seg = norm(seg)
    if len(seg) > 25 and seg not in norm(flat): miss.append(('phrase', seg))
for k, v in miss: print(f'{k:7} {v}')
print('manquants :', len(miss))
