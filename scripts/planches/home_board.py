"""Planche « 0 · Accueil » : la page d'accueil du wiki AI Coding Workflows.

Toutes les règles CSS sont rattachées à .fh (intégration future dans le wiki). Faits vérifiés le 27/11/2026 :
plugin fonda-code 1.19.0 (17 skills, 6 sous-agents), Méthodologie v2 validée, démos régénérées le 27/11.
Usage : python3 -I scripts/planches/home_board.py <dossier project de l’artifact>
Écrit Accueil.dc.html, Accueil-Mobile.dc.html et Accueil-Tablette.dc.html ; lit promesses.json (à côté de ce script)
et la barre du haut de Guide-1-Demarrage.dc.html. Voir scripts/planches/README.md.
"""
import json
import re
import sys
from pathlib import Path

P = Path(sys.argv[1])
G1 = (P / 'Guide-1-Demarrage.dc.html').read_text()

# --- Barre du haut validée (planche 1 bis), reprise d'une planche, sans rubrique active ---
bar = re.search(r'<div class="nv-bar">.*?</span></div>', G1, re.S).group(0)
bar = bar.replace(' nv-open', '').replace(' aria-current="true"', '')
bar = bar.replace('<span class="nv-brand">', '<a class="nv-brand" href="Accueil.dc.html" aria-label="Accueil">', 1)
bar = bar.replace('<b>AI Coding Workflows</b></span>', '<b>AI Coding Workflows</b></a>', 1)
st = G1[G1.index('<style>'):G1.index('</style>')]
bar_css = st[st.index('/* Barre globale retenue'):st.index('/* Échelle de gravité')]

I = {
    'arrow': '<path d="M5 12h14"/><path d="m13 6 6 6-6 6"/>',
    'ext': '<path d="M7 17 17 7"/><path d="M8 7h9v9"/>',
    'check': '<path d="m5 12 5 5L20 7"/>',
    'x': '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
    'hand': '<path d="M18 11V6a2 2 0 0 0-4 0v5"/><path d="M14 10V4a2 2 0 0 0-4 0v6"/><path d="M10 10.5V6a2 2 0 0 0-4 0v8"/><path d="M18 8a2 2 0 1 1 4 0v6a8 8 0 0 1-8 8h-2c-2.8 0-4.5-.86-5.99-2.34l-3.6-3.6a2 2 0 0 1 2.83-2.82L7 15"/>',
    'file': '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/><path d="M8 13h8M8 17h6"/>',
    'shield': '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
    'search': '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
    'eye': '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    'gauge': '<path d="M12 14 15 9"/><path d="M3.3 19a10 10 0 1 1 17.4 0"/>',
    'screens': '<rect x="2" y="4" width="9" height="14" rx="1.5"/><rect x="13" y="4" width="9" height="14" rx="1.5"/><path d="M6.5 21h11"/>',
    'lock': '<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
    'chart': '<path d="M3 3v18h18"/><path d="m7 15 4-4 3 3 5-6"/>',
    'compass': '<circle cx="12" cy="12" r="10"/><path d="m16.2 7.8-2.1 6.3-6.3 2.1 2.1-6.3z"/>',
    'users': '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.9"/><path d="M16 3.1a4 4 0 0 1 0 7.8"/>',
    'brief': '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 7V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v2"/>',
    'layers': '<path d="m12 2 10 5-10 5L2 7z"/><path d="m2 17 10 5 10-5"/><path d="m2 12 10 5 10-5"/>',
    'code': '<path d="m16 18 6-6-6-6"/><path d="m8 6-6 6 6 6"/>',
    'term': '<path d="m4 17 6-6-6-6"/><path d="M12 19h8"/>',
    'book': '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/>',
    'star': '<path d="M12 2l3 6.5 7 .8-5.2 4.7 1.5 7L12 17.5 5.7 21l1.5-7L2 9.3l7-.8z"/>',
    'alert': '<path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"/><path d="M12 9v4M12 17h.01"/>',
    'rocket': '<path d="M4.5 16.5c-1.5 1.3-2 5-2 5s3.7-.5 5-2c.7-.8.7-2.1-.1-2.9a2.2 2.2 0 0 0-2.9-.1z"/><path d="M12 15l-3-3a22 22 0 0 1 2-4A12.9 12.9 0 0 1 22 2c0 2.7-.8 7.5-6 11a22 22 0 0 1-4 2z"/>',
    'grid': '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>',
    'refresh': '<path d="M21 12a9 9 0 0 1-15.5 6.2L3 16"/><path d="M3 12a9 9 0 0 1 15.5-6.2L21 8"/><path d="M21 3v5h-5"/><path d="M3 21v-5h5"/>',
    'bulb': '<path d="M9 18h6"/><path d="M10 22h4"/><path d="M12 2a7 7 0 0 0-4 12.7V17h8v-2.3A7 7 0 0 0 12 2z"/>',
}


def ic(name, cls='ic'):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{I[name]}</svg>'


def chips(*cmds):
    return '<span class="cmds">' + ''.join(f'<code>{c}</code>' for c in cmds) + '</span>'


MOD = '/exemple-fonda-code-modernisation/'
EVO = '/exemple-fonda-code-evolution/'

# --- 1. Accroche ---
hero = f'''
<section class="hero" aria-labelledby="h-top">
  <div class="hero-bg" aria-hidden="true"></div>
  <div class="wrap hero-in">
    <div class="hero-txt">
      <span class="pill"><i aria-hidden="true"></i>Plugin Claude Code · Fonda-Code 1.19.0</span>
      <h1 id="h-top">Du besoin ou du legacy au code livré, <span class="grad">prouvé.</span></h1>
      <p class="lead">Fonda-Code est un harnais qui fait travailler l’IA comme une équipe rigoureuse : elle <b>comprend avant d’agir</b>, <b>écrit le test avant le code</b>, <b>se fait relire par un autre</b> et <b>prouve le résultat</b>. Chaque étape est visible dans Fonda Insight Hub, le tableau de bord du projet, et un humain décide dès qu’il y a un doute.</p>
      <div class="ctas">
        <a class="btn btn-p" href="#demarrer">Démarrer en 3 commandes{ic('arrow')}</a>
        <a class="btn btn-s" href="{MOD}" target="_blank" rel="noopener">Voir un projet réel{ic('ext')}</a>
      </div>
      <p class="facts"><span><b>17</b> skills</span><span><b>6</b> sous-agents</span><span><b>2</b> parcours : modernisation et évolution</span></p>
    </div>
    <figure class="hero-vis">
      <div class="win">
        <div class="win-bar" aria-hidden="true"><i></i><i></i><i></i><span>insight-hub · Vue Direction</span></div>
        <img src="captures/direction.jpg" alt="Fonda Insight Hub, Vue Direction d’un projet réel de modernisation : livré, engagé, à cadrer, et l’avancement par chantier">
      </div>
      <div class="flt flt-a"><span class="flt-i ok">{ic('check')}</span><span><b>128 / 128</b><small>tests verts, serveur et interface</small></span></div>
      <div class="flt flt-b"><span class="flt-i nv">{ic('gauge')}</span><span><b>97 à 98 / 100</b><small>de conformité, sur 3 rapports</small></span></div>
      <div class="flt flt-c"><span class="flt-i pk">{ic('eye')}</span><span><b>8 défauts bloquants</b><small>arrêtés avant commit par un relecteur neuf</small></span></div>
      <figcaption>Fonda Insight Hub d’un projet réel de modernisation, tenu à jour seul.</figcaption>
    </figure>
  </div>
</section>'''

# --- 2. Trois principes ---
principles = f'''
<section class="sec sec-tight" aria-label="Les trois principes">
  <div class="wrap">
    <div class="pp">
      <div class="pp-c"><span class="pp-n">01</span><div><h3>Vous décidez.</h3><p>Chaque étape se lance à la main. Rien n’avance sans vous.</p></div></div>
      <div class="pp-c"><span class="pp-n">02</span><div><h3>Tout est écrit.</h3><p>Chaque étape laisse un document. Rien ne se perd, tout se reprend.</p></div></div>
      <div class="pp-c"><span class="pp-n">03</span><div><h3>Tout est prouvé.</h3><p>Le test d’abord (TDD), puis le code, relu et noté sur 100. Jamais simplement déclaré.</p></div></div>
    </div>
    <div class="hh" aria-label="Le harnais Fonda-Code">
      <div class="hh-h"><span class="hh-hi">{ic('shield')}</span><p><b>Le harnais Fonda-Code</b><span>Ce qui encadre l’IA, à chaque pas</span><a class="hh-l" href="{MOD}modernisation/claude-harness" target="_blank" rel="noopener">Voir la page Harness{ic('ext')}</a></p></div>
      <a class="hh-r" href="#comment"><span class="hh-i">{ic('layers')}</span><span><b>Des étapes qui guident</b><em>Une étape à la fois, un document à chaque fois.</em></span></a>
      <a class="hh-r" href="#comment"><span class="hh-i">{ic('eye')}</span><span><b>Des agents qui relisent</b><em>Un regard neuf, jamais celui de l’auteur.</em></span></a>
      <a class="hh-r" href="#garanti"><span class="hh-i">{ic('lock')}</span><span><b>Des garde-fous qui bloquent</b><em>Rien ne passe sans preuve ni décision.</em></span></a>
    </div>
  </div>
</section>'''


# --- 3. Le problème, et la parade ---
def risk(bad, good, *cmds):
    return (f'<li class="rk"><p class="rk-b">{ic("x", "ic rk-x")}<span>{bad}</span></p>'
            f'<p class="rk-g">{ic("check", "ic rk-v")}<span>{good}</span></p>{chips(*cmds)}</li>')


problem = f'''
<section class="sec" id="probleme" aria-labelledby="h-pb">
  <div class="wrap">
    <header class="sh"><p class="eb">Le problème, et la parade</p><h2 id="h-pb">Sans harnais, avec Fonda-Code</h2><p>Neuf risques bien connus d’une IA laissée seule, et ce que le plugin impose à la place, rangés sous les trois principes.</p></header>
    <div class="rks">
      <div class="rkc"><p class="rkh"><b>Vous décidez</b><span>Rien d’important n’est tranché sans vous.</span></p><ul>
        {risk('Une ambiguïté tranchée en silence', 'La question posée, la réponse signée', 'resolve-decisions')}
        {risk('Ce qui marchait se casse', 'L’impact mesuré avant le code, la non-régression testée', 'write-spec', 'plan-tasks')}
      </ul></div>
      <div class="rkc"><p class="rkh"><b>Tout est écrit</b><span>Chaque étape laisse un document : rien ne se perd, rien ne s’invente.</span></p><ul>
        {risk('L’IA code sans comprendre l’existant', 'Chaque module analysé, relu, vérifié sur l’application', 'analyze-module', 'analysis-reviewer')}
        {risk('Une exigence inventée ou oubliée', 'Chaque critère vient de la source, et a son test', 'plan-tasks')}
        {risk('Un travail interrompu, perdu', 'Tout est écrit : on reprend où on s’est arrêté', 'implement-tasks')}
      </ul></div>
      <div class="rkc"><p class="rkh"><b>Tout est prouvé</b><span>Rien n’est simplement déclaré : tout est testé, relu, mesuré.</span></p><ul>
        {risk('L’IA écrit le code, puis des tests qui lui donnent raison', 'Le test d’abord, toujours : TDD, Red → Green → Refactor', 'implement-tasks')}
        {risk('L’IA valide son propre travail', 'Un relecteur neuf à chaque tâche', 'task-reviewer')}
        {risk('Un écran « à peu près pareil »', 'Chaque état d’écran comparé à sa référence', 'ui-references')}
        {risk('Un tableau de bord trop flatteur', 'Chaque chiffre recalculé depuis les fichiers', 'docs:verify')}
      </ul></div>
    </div>
  </div>
</section>'''


# --- 4. Comment ça marche ---
def cell(cmds, note=''):
    return f'<div class="lc">{chips(*cmds)}{f"<small>{note}</small>" if note else ""}</div>'


def gate(txt):
    return f'<div class="gt" role="note"><span class="gt-d" aria-hidden="true"></span><b>Porte</b><span>{txt}</span></div>'


how = f'''
<section class="sec sec-alt" id="comment" aria-labelledby="h-hw">
  <div class="wrap">
    <header class="sh"><p class="eb">Comment ça marche</p><h2 id="h-hw">Deux entrées, un même chemin</h2><p>Chaque phase produit un document qui sert à la suivante, et Fonda Insight Hub le publie aussitôt. Les portes arrêtent tout tant qu’une décision humaine attend.</p></header>
    <div class="lanes">
      <div class="ln-hd"><span></span><b><i>0</i>Préparer</b><b><i>1</i>Connaître l’existant</b><b><i>2</i>Planifier ou spécifier</b><b><i>3</i>Implémentation</b><b><i>4</i>Qualité</b></div>
      <div class="ln ln-m">
        <p class="ln-t"><b>Modernisation legacy</b><span>module par module</span></p>
        <div class="ln-row">
          <div class="st"><p class="st-p">Phase 0 · Préparer</p>{cell(['onboarding'])}</div>
          <div class="st"><p class="st-p">Phase 1 · Connaître l’existant</p>{cell(['analyze-app', 'analyze-module'])}</div>
          <div class="st"><p class="st-p">Phase 2 · Planifier la migration</p>{gate('règles à confirmer')}{cell(['write-migration'])}</div>
          <div class="st"><p class="st-p">Phase 3 · Implémentation</p>{gate('écarts, défauts, questions')}{cell(['plan-tasks', 'implement-tasks'])}</div>
          <div class="st"><p class="st-p">Phase 4 · Qualité</p>{cell(['check-conformity', 'fix-conformity'])}</div>
        </div>
      </div>
      <div class="ln ln-e">
        <p class="ln-t"><b>Évolution d’un projet existant</b><span>une analyse au départ, puis demande par demande</span></p>
        <div class="ln-row">
          <div class="st"><p class="st-p">Phase 0 · Préparer</p>{cell(['onboarding'])}</div>
          <div class="st"><p class="st-p">Phase 1 · Connaître l’existant</p>{cell(['analyze-app', 'analyze-module all'], 'une fois')}</div>
          <div class="st"><p class="st-p">Phase 2 · Cadrer et spécifier</p>{cell(['explore-need', 'write-spec'], 'par demande')}</div>
          <div class="st"><p class="st-p">Phase 3 · Implémentation</p>{gate('questions ouvertes, à préserver')}{cell(['plan-tasks', 'implement-tasks'])}</div>
          <div class="st"><p class="st-p">Phase 4 · Qualité</p>{cell(['check-conformity', 'fix-conformity'])}</div>
        </div>
      </div>
    </div>
    <div class="any" aria-label="À tout moment, quelle que soit l’entrée">
      <span class="any-k">{ic('bulb')}À tout moment</span>
      <span class="any-c"><code>fix-bug</code>un bug</span>
      <span class="any-c"><code>fix-review</code>une revue de code de PR</span>
      <span class="any-c"><code>ui-references</code>des écrans</span>
    </div>
    <div class="xp" id="detail">
      <div class="xp-h">
        <div><p class="xp-k">Le détail, étape par étape</p><h3>Chaque commande, le document qu’elle produit et son garde-fou</h3></div>
        <div class="seg" role="tablist" aria-label="Type de projet">
          <button type="button" role="tab" class="{{{{ flow.clsMod }}}}" aria-selected="{{{{ flow.selMod }}}}" onClick="{{{{ flow.pickMod }}}}"><b>Modernisation legacy</b><span>un code réécrit sur une nouvelle stack</span></button>
          <button type="button" role="tab" class="{{{{ flow.clsEvo }}}}" aria-selected="{{{{ flow.selEvo }}}}" onClick="{{{{ flow.pickEvo }}}}"><b>Évolution d’un projet existant</b><span>un projet qui tourne, sans le migrer</span></button>
        </div>
      </div>
      <ol class="xs" aria-label="Les étapes du parcours">
        <sc-for list="{{{{ steps }}}}" as="s" hint-placeholder-count="7">
          <li class="{{{{ s.li }}}}"><button type="button" class="{{{{ s.cls }}}}" aria-current="{{{{ s.cur }}}}" onClick="{{{{ s.pick }}}}"><span class="xs-n">{{{{ s.k }}}}</span><span class="xs-t"><small>{{{{ s.ph }}}}</small>{{{{ s.short }}}}</span></button></li>
        </sc-for>
      </ol>
      <div class="xd">
        <sc-if value="{{{{ st.isPhase }}}}" hint-placeholder-val="{{{{ true }}}}">
          <div class="xd-g">
            <div class="xd-a">
              <p class="xd-ph">{{{{ st.phase }}}}<sc-if value="{{{{ st.common }}}}" hint-placeholder-val="{{{{ false }}}}"><span class="xd-tag">commun aux deux parcours</span></sc-if></p>
              <h4>{{{{ st.title }}}}</h4>
              <div class="ch"><sc-for list="{{{{ st.chain }}}}" as="c" hint-placeholder-count="2"><span class="ch-i"><sc-if value="{{{{ c.hasSep }}}}" hint-placeholder-val="{{{{ false }}}}"><span class="ch-s" aria-hidden="true">→</span></sc-if><span class="{{{{ c.cls }}}}">{{{{ c.t }}}}<sc-if value="{{{{ c.hasNote }}}}" hint-placeholder-val="{{{{ false }}}}"><small>{{{{ c.note }}}}</small></sc-if></span></span></sc-for></div>
              <p class="xd-from">{ic('layers')}<span>À partir de : <b>{{{{ st.from }}}}</b></span></p>
              <p class="xd-guard">{ic('shield')}<span>{{{{ st.guard }}}}</span></p>
            </div>
            <span class="xd-ar" aria-hidden="true">{ic('arrow')}</span>
            <div class="{{{{ st.docCls }}}}">
              <div class="dc-h"><span class="dc-i">{ic('file')}</span><div><b>{{{{ st.doc }}}}</b><code>{{{{ st.path }}}}</code></div></div>
              <dl><dt>Contient</dt><dd>{{{{ st.contains }}}}</dd><dt>Sert à</dt><dd>{{{{ st.why }}}}</dd></dl>
              <a href="{{{{ st.link }}}}" target="_blank" rel="noopener">Voir un exemple réel{ic('ext')}</a>
            </div>
          </div>
        </sc-if>
        <sc-if value="{{{{ st.isGate }}}}" hint-placeholder-val="{{{{ false }}}}">
          <div class="xg">
            <span class="xg-d" aria-hidden="true">{ic('hand')}</span>
            <div class="xg-b">
              <p class="xd-ph">Porte · vous décidez</p>
              <h4>{{{{ st.title }}}}</h4>
              <p>{{{{ st.note }}}}</p>
              <div class="xg-m">
                <p><b>Bloque</b><span class="cmds"><sc-for list="{{{{ st.blocks }}}}" as="b" hint-placeholder-count="1"><code>{{{{ b }}}}</code></sc-for></span></p>
                <p><b>Pour la lever</b><span><code class="xg-c">resolve-decisions</code>, puis une décision signée : auteur, date et cadre</span></p>
              </div>
            </div>
          </div>
        </sc-if>
        <div class="xd-nav">
          <button type="button" class="{{{{ nav.prevCls }}}}" onClick="{{{{ nav.prev }}}}" aria-label="Étape précédente"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M19 12H5"/><path d="m11 6-6 6 6 6"/></svg>Précédente</button>
          <span>{{{{ nav.pos }}}}</span>
          <button type="button" class="{{{{ nav.nextCls }}}}" onClick="{{{{ nav.next }}}}" aria-label="Étape suivante">Suivante{ic('arrow')}</button>
        </div>
      </div>
      <p class="xl" aria-label="Qui fait quoi"><span><i class="ck ck-cmd">Commande</i>ce que vous lancez</span><span><i class="ck ck-agent">Agent</i>relit ou analyse avec un regard neuf</span><span><i class="ck ck-you">Vous</i>vous décidez</span><span><i class="xl-g" aria-hidden="true"></i>Porte : rien ne passe tant qu’une décision attend</span></p>
    </div>
  </div>
</section>'''


# --- 5. Les humains décident (nouvelle section, reprise de la Méthodologie) ---
def gc(num, title, txt, cmds, key=False):
    return (f'<article class="gc{" gc-k" if key else ""}"><p class="gc-n">{num}</p><h3>{title}</h3><p>{txt}</p>{chips(*cmds)}</article>')


def rcell(ph, txt='', kind=''):
    if not txt:
        return '<span class="rm-c rm-0" aria-hidden="true"></span>'
    return f'<span class="rm-c{" " + kind if kind else ""}" data-ph="{ph}" role="cell">{txt}</span>'


PH5 = ['Phase 0 · Préparer', 'Phase 1 · Connaître l’existant', 'Phase 2 · Planifier ou spécifier', 'Phase 3 · Implémentation', 'Phase 4 · Qualité']
humans = f'''
<section class="sec" id="humain" aria-labelledby="h-hu">
  <div class="wrap">
    <header class="sh"><p class="eb">Les humains décident</p><h2 id="h-hu">Le plugin exécute, les personnes décident</h2><p>Tout ce que le code ne permet pas de trancher revient à quelqu’un, au bon moment, et sa réponse est signée.</p></header>
    <div class="gcs">
      {gc('Porte 1', 'Les règles à confirmer', 'Une règle déduite du legacy mais incertaine bloque l’écriture de son plan de migration.', ['write-migration'])}
      {gc('Porte 2', 'Écarts, défauts, questions', 'Tant qu’un écart attend son arbitrage ou qu’une question est ouverte, rien ne se découpe ni ne se code.', ['plan-tasks', 'implement-tasks'])}
      {gc('Pour lever une porte', 'Une décision signée', 'Chaque réponse est écrite dans le document, avec son auteur, sa date et son cadre.', ['resolve-decisions'], True)}
    </div>
    <div class="rm" role="table" aria-label="Qui décide quoi, phase par phase">
      <div class="rm-r rm-hd" role="row"><span class="rm-w" role="columnheader"></span>{''.join(f'<span class="rm-p" role="columnheader"><i>{i}</i>{p.split(" · ")[1]}</span>' for i, p in enumerate(PH5))}</div>
      <div class="rm-r" role="row"><span class="rm-w rm-wc" role="rowheader"><span class="rm-i">{ic('users')}</span>Client, PO, métier</span>{rcell(PH5[0])}{rcell(PH5[1])}{rcell(PH5[2], 'Répond aux questions, tranche les règles', 'rm-y')}{rcell(PH5[3], 'Valide les écrans, avant / après', 'rm-y')}{rcell(PH5[4])}</div>
      <div class="rm-r" role="row"><span class="rm-w rm-wa" role="rowheader"><span class="rm-i">{ic('compass')}</span>Architecte, lead</span>{rcell(PH5[0], 'Valide la configuration', 'rm-a')}{rcell(PH5[1], 'Confirme les points de l’analyse', 'rm-a')}{rcell(PH5[2], 'Signe les décisions', 'rm-a')}{rcell(PH5[3], 'Tranche après 3 tours', 'rm-a')}{rcell(PH5[4], 'Décide sous 80', 'rm-a')}</div>
      <div class="rm-r rm-fc" role="row"><span class="rm-w" role="rowheader"><span class="rm-i">{ic('code')}</span>Fonda-Code</span>{''.join(rcell(p, p.split(' · ')[1], 'rm-s') for p in PH5)}</div>
    </div>
    <div class="pres" role="note">
      <span class="pres-i">{ic('alert')}</span>
      <p><b>Présence obligatoire.</b> Le plugin ne force jamais un enregistrement, ne s’acharne pas sous 80 et ne répond jamais à une revue de code de PR sans confirmation. Quelqu’un doit être là pour répondre.</p>
      <a href="{MOD}modernisation/claude-harness#stops" target="_blank" rel="noopener">Les 8 situations où il s’arrête{ic('ext')}</a>
    </div>
  </div>
</section>'''

# --- 5. Voir pour croire : Insight Hub (onglets) ---
hub = f'''
<section class="sec sec-alt" id="preuve" aria-labelledby="h-hub">
  <div class="wrap">
    <header class="sh"><p class="eb">La preuve</p><h2 id="h-hub">Voir pour croire : Fonda Insight Hub</h2><p>Le tableau de bord du projet. Personne ne l’écrit : il se tient à jour seul, depuis les documents que chaque étape produit.</p></header>
    <div class="flow" aria-label="La documentation se tient à jour seule">
      <div class="fl-s"><span class="fl-i">{ic('file')}</span><p><b>Chaque document écrit</b><span>analyse, plan, spec, tâches, rapport</span></p></div>
      <span class="fl-a" aria-hidden="true">{ic('arrow')}</span>
      <div class="fl-s"><span class="fl-i">{ic('refresh')}</span><p><b>À la fin de chaque échange</b><span>le sous-agent <code>docs-sync</code> met à jour, en arrière-plan</span></p></div>
      <span class="fl-a" aria-hidden="true">{ic('arrow')}</span>
      <div class="fl-s fl-k"><span class="fl-i">{ic('chart')}</span><p><b>Fonda Insight Hub</b><span>Vue Direction, suivi, décisions, fiches, conformité</span></p></div>
    </div>
    <div class="hub">
      <div class="hub-tabs" role="tablist" aria-label="Écrans de Fonda Insight Hub">
        <sc-for list="{{{{ tabs }}}}" as="t" hint-placeholder-count="8">
          <button type="button" role="tab" class="{{{{ t.cls }}}}" aria-selected="{{{{ t.sel }}}}" onClick="{{{{ t.pick }}}}"><b>{{{{ t.label }}}}<i>{{{{ t.count }}}}</i></b><span>{{{{ t.q }}}}</span></button>
        </sc-for>
      </div>
      <figure class="hub-v">
        <div class="win">
          <div class="win-bar" aria-hidden="true"><i></i><i></i><i></i><span>insight-hub · {{{{ cur.label }}}}</span></div>
          <div class="hub-st">
            <img src="{{{{ cur.img }}}}" alt="{{{{ cur.alt }}}}">
            <sc-if value="{{{{ cur.multi }}}}" hint-placeholder-val="{{{{ true }}}}">
              <button type="button" class="hub-nav hub-prev" onClick="{{{{ cur.prev }}}}" aria-label="Vue précédente"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="m15 18-6-6 6-6"/></svg></button>
              <button type="button" class="hub-nav hub-next" onClick="{{{{ cur.next }}}}" aria-label="Vue suivante"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="m9 18 6-6-6-6"/></svg></button>
            </sc-if>
          </div>
        </div>
        <figcaption>
          <span class="hub-cap"><b>{{{{ cur.pos }}}}</b>{{{{ cur.caption }}}}</span>
          <span class="hub-dots"><sc-for list="{{{{ cur.dots }}}}" as="d" hint-placeholder-count="3"><button type="button" class="{{{{ d.cls }}}}" onClick="{{{{ d.pick }}}}" aria-label="{{{{ d.label }}}}"></button></sc-for></span>
          <a href="{{{{ cur.href }}}}" target="_blank" rel="noopener">Ouvrir cet écran{ic('ext')}</a>
        </figcaption>
      </figure>
    </div>
    <ul class="hub-ok">
      <li>{ic('users')}<span><b>Le même tableau de bord</b> pour la direction, le client et l’équipe</span></li>
      <li>{ic('shield')}<span><b>Chaque chiffre recalculé</b> : un seul faux, et la publication est bloquée</span></li>
      <li>{ic('file')}<span><b>Rien n’est écrit à la main</b> : tout vient des documents du projet</span></li>
    </ul>
  </div>
</section>'''


# --- 6. Deux projets réels ---
def deep(base, items):
    return '<ul class="cc-l">' + ''.join(
        f'<li><a href="{base}{path}" target="_blank" rel="noopener"><b>{t}</b><span>{s}</span>{ic("ext", "ic cc-x")}</a></li>'
        for path, t, s in items) + '</ul>'


def kpi(v, u, t):
    return f'<div class="kpi"><p><b>{v}</b>{f"<i>{u}</i>" if u else ""}</p><span>{t}</span></div>'


cases = f'''
<section class="sec" id="cas" aria-labelledby="h-cas">
  <div class="wrap">
    <header class="sh"><p class="eb">Sur le terrain</p><h2 id="h-cas">Deux projets réels, mesurés</h2><p>Deux démonstrations complètes, de l’analyse à la livraison : chaque chiffre ci-dessous ouvre son détail dans leur Insight Hub.</p></header>
    <div class="cs">
      <article class="cc">
        <div class="cc-h"><span class="tag tag-m">Modernisation legacy</span><h3>Un site de petites annonces</h3><p>PHP 5.6 vers Symfony 7.4 et React 19 · 11 modules</p></div>
        <div class="kpis">
          {kpi('11', '/ 11', 'modules analysés')}
          {kpi('8', '', 'défauts bloquants arrêtés avant commit')}
          {kpi('128', '/ 128', 'tests verts, serveur et interface')}
          {kpi('97 à 98', '/ 100', 'de conformité, sur 3 rapports')}
        </div>
        <div class="sb" role="img" aria-label="81 fonctionnalités : 4 livrées, 3 engagées, 74 à cadrer">
          <p><b>81 fonctionnalités</b><span>4 livrées · 3 engagées · 74 à cadrer</span></p>
          <div class="sb-bar"><i class="sb-d" style="flex:4"></i><i class="sb-e" style="flex:3"></i><i class="sb-r" style="flex:74"></i></div>
        </div>
        <p class="cc-k">Parcourir le cas</p>
        {deep(MOD, [('analyses/', 'Les analyses', 'ce que fait le legacy'), ('mapping/', 'La cartographie', 'dépendances et vagues'), ('modules/02_categories-migration', 'Un plan de migration', 'chaque écart arbitré'), ('modernisation/01_static_content/02_public_page-interface', 'Un écran comparé', 'référence et livré'), ('modernisation/claude-harness', 'Le harnais', 'comment le travail est produit')])}
        <a class="cc-a" href="{MOD}" target="_blank" rel="noopener">Ouvrir le tableau de bord du cas{ic('ext')}</a>
      </article>
      <article class="cc">
        <div class="cc-h"><span class="tag tag-e">Évolution d’un projet existant</span><h3>Une liste de tâches</h3><p>Un besoin neuf : priorités et échéances</p></div>
        <div class="kpis">
          {kpi('1', '/ 1', 'module existant analysé avant la demande')}
          {kpi('3', '', 'défauts bloquants arrêtés avant commit')}
          {kpi('23', '/ 23', 'tests verts sur la cible')}
          {kpi('95', '/ 100', 'de conformité au premier rapport')}
        </div>
        <div class="sb" role="img" aria-label="7 fonctionnalités engagées : 1 livrée, 6 engagées ; 5 fonctionnalités existantes en production">
          <p><b>7 fonctionnalités engagées</b><span>1 livrée · 6 engagées · et 5 existantes, en production</span></p>
          <div class="sb-bar"><i class="sb-d" style="flex:1"></i><i class="sb-e" style="flex:6"></i></div>
        </div>
        <p class="cc-k">Parcourir le cas</p>
        {deep(EVO, [('modules/01_tasks', 'Le module existant', 'analysé avant la demande'), ('modules/01_gestion_priorites_echeances', 'Le besoin', 'priorités et échéances'), ('modules/01_gestion_priorites_echeances-migration', 'La spécification', 'avec son impact'), ('modernisation/01_gestion_priorites_echeances/02_task_priority-todo_list', 'Un plan de tâches', 'prêtes à tester'), ('modernisation/claude-harness', 'Le harnais', 'comment le travail est produit')])}
        <a class="cc-a" href="{EVO}" target="_blank" rel="noopener">Ouvrir le tableau de bord du cas{ic('ext')}</a>
      </article>
    </div>
    <p class="lg"><span><i class="sb-d"></i>Livré : recetté, tests au vert</span><span><i class="sb-e"></i>Engagé : spécifié et découpé en tâches</span><span><i class="sb-r"></i>À cadrer : analysé, pas encore spécifié</span></p>
  </div>
</section>'''


# --- 7. Ce qui est garanti ---
# Les 7 promesses et leurs 50 contrôles : extraits tels quels de la Méthodologie validée (promesses.json)
PROM = json.loads((Path(__file__).parent / 'promesses.json').read_text())
assert [p['key'] for p in PROM] == ['base', 'source', 'relu', 'ecrans', 'humain', 'sensible', 'wiki']
assert sum(len(p['controls']) for p in PROM) == 50
# précision demandée : la revue traitée par fix-review est celle d'une PR
for _p in PROM:
    for _c in _p['controls']:
        _c['plain'] = _c['plain'].replace('Sur une revue de code,', 'Sur une revue de code de PR,')
PICON = {'humain': 'hand', 'sensible': 'lock', 'wiki': 'chart'}


def promise_buttons(items, numbered):
    out = []
    for i, p in enumerate(items):
        mark = f'<span class="pr-n">{i + 1}</span>' if numbered else f'<span class="pr-n pr-ic">{ic(PICON[p["key"]])}</span>'
        out.append(f'<button type="button" role="tab" class="{{{{ pcls.{p["key"]} }}}}" aria-selected="{{{{ psel.{p["key"]} }}}}" onClick="{{{{ ppick.{p["key"]} }}}}">'
                   f'{mark}<span class="pr-t">{p["title"]}</span><span class="pr-c">{len(p["controls"])}</span></button>')
    return '\n          '.join(out)


def dif(icon, title, txt):
    return f'<div class="df"><span class="df-i">{ic(icon)}</span><h3>{title}</h3><p>{txt}</p></div>'


guarantees = f'''
<section class="sec" id="garanti" aria-labelledby="h-gt">
  <div class="wrap">
    <header class="sh"><p class="eb">Ce qui est garanti</p><h2 id="h-gt">Quatre différenciateurs, vérifiables</h2><p>Ce qui distingue Fonda-Code d’un assistant de code : chaque garantie est portée par un mécanisme du plugin, et se voit dans Insight Hub.</p></header>
    <div class="dfs">
      {dif('search', 'Une analyse testée', 'Chaque règle du legacy est relue par un regard neuf, et ses scénarios sont joués sur l’application : prouvé, ou contredit.')}
      {dif('eye', 'Un relecteur neuf', 'Le test d’abord, puis chaque tâche relue par un sous-agent qui n’a pas écrit le code, avant son commit.')}
      {dif('gauge', 'Une note sur 100', 'Guide, cible, source, plan : la conformité est mesurée par des exécutions réelles. Sous 80, on corrige.')}
      {dif('screens', 'Des écrans identiques', 'Chaque état d’écran livré est comparé à sa référence, sur une planche validée avant la fin.')}
    </div>
    <div class="sec-band">
      <div class="sb-l"><span class="sb-i">{ic('lock')}</span><div><h3>Rien de sensible n’est lu, modifié ou détruit</h3><p>Des garde-fous actifs à chaque lecture, chaque écriture et chaque commande.</p></div></div>
      <ul class="sb-c"><li>Le legacy et les guides en lecture seule</li><li>Les secrets illisibles</li><li>Aucune suppression destructive</li><li>Les identifiants jamais écrits</li><li>Jamais la production</li></ul>
      <div class="sb-n"><p><b>7</b>promesses</p><p><b>50</b>contrôles</p><p><b>8</b>arrêts plutôt que deviner</p><a href="#promesses">Les 50 contrôles, un par un{ic('arrow')}</a></div>
    </div>
    <div class="pr" id="promesses">
      <div class="xp-h"><div><p class="xp-k">Contrôle par contrôle</p><h3>7 promesses, tenues par 50 contrôles</h3><p class="pr-hint">Choisissez une promesse : ses contrôles s’affichent. Un contrôle n’existe que si sa règle existe : chacun cite le mécanisme du plugin qui le porte.</p></div></div>
      <div class="pr-g">
        <div class="pr-l" role="tablist" aria-label="Les 7 promesses">
          <p class="pr-gl">Dans l’ordre, de la base à l’écran livré</p>
          {promise_buttons(PROM[:4], True)}
          <p class="pr-gl">À chaque étape</p>
          {promise_buttons(PROM[4:], False)}
        </div>
        <div class="pr-d" role="tabpanel" aria-live="polite">
          <div class="pr-dh"><div><h4>{{{{ pcur.title }}}}</h4><p>{{{{ pcur.sentence }}}}</p></div><span class="pr-cnt"><b>{{{{ pcur.n }}}}</b>contrôles</span></div>
          <ul class="ctl">
            <sc-for list="{{{{ pcur.controls }}}}" as="c" hint-placeholder-count="6">
              <li><p class="ctl-h"><b>{{{{ c.name }}}}</b><sc-if value="{{{{ c.hasSince }}}}" hint-placeholder-val="{{{{ false }}}}"><span class="since">depuis {{{{ c.since }}}}</span></sc-if></p><p>{{{{ c.plain }}}}</p><code>{{{{ c.by }}}}</code></li>
            </sc-for>
          </ul>
        </div>
      </div>
    </div>
  </div>
</section>'''


# --- 8. Pour qui ---
def role(icon, who, title, txt, link_txt, href, ext=False):
    tgt = ' target="_blank" rel="noopener"' if ext else ''
    return (f'<article class="rl"><p class="rl-w"><span class="rl-i">{ic(icon)}</span>{who}</p><h3>{title}</h3><p>{txt}</p>'
            f'<a href="{href}"{tgt}>{link_txt}{ic("ext" if ext else "arrow")}</a></article>')


roles = f'''
<section class="sec sec-alt" id="pour-qui" aria-labelledby="h-rl">
  <div class="wrap">
    <header class="sh"><p class="eb">Pour qui</p><h2 id="h-rl">Ce que chacun y gagne</h2></header>
    <div class="rls">
      {role('brief', 'Direction', 'Un avancement vrai, pas annoncé.', 'Chaque chiffre vient du travail réellement fait.', 'La Vue Direction', MOD, True)}
      {role('users', 'Client, PO, métier', 'Ce qui est demandé est ce qui est livré.', 'Le besoin écrit, l’impact mesuré, l’écran validé.', 'Une spécification', EVO, True)}
      {role('compass', 'Architecte, lead', 'Chaque décision a un nom et une date.', 'Les conventions appliquées, rien tranché en silence.', 'Les décisions signées', MOD + 'modules/03_regions-decisions', True)}
      {role('code', 'Développeur', 'Moins de flou, plus de code.', 'Des tâches prêtes, un relecteur à chaque pas.', 'Le pipeline, phase par phase', 'Manuel-3-Pipeline.dc.html')}
    </div>
  </div>
</section>'''

# --- 9. Démarrer en 3 commandes ---
start = f'''
<section class="sec sec-alt" id="demarrer" aria-labelledby="h-st">
  <div class="wrap">
    <header class="sh"><p class="eb">Par où commencer</p><h2 id="h-st">Démarrer en 3 commandes</h2><p>Une fois le plugin installé dans Claude Code, trois commandes suffisent pour obtenir le premier document utile.</p></header>
    <div class="tms">
      <div class="tm">
        <div class="tm-h"><b>J’ai un legacy à moderniser</b><span>On le comprend, on le réécrit, puis on l’enrichit</span></div>
        <ol class="tm-b">
          <li><p><code>/fonda-code:onboarding</code></p><span>cinq questions, la configuration est prête</span></li>
          <li><p><code>analyze-app</code>, puis <code>analyze-module</code></p><span>la carte, puis les modules</span></li>
          <li><p><code>write-migration &lt;module_id&gt;</code></p><span>le premier plan de migration</span></li>
        </ol>
      </div>
      <div class="tm">
        <div class="tm-h"><b>J’ai un projet qui évolue</b><span>On part d’une demande, sur un code qui tourne ou un dépôt vide</span></div>
        <ol class="tm-b">
          <li><p><code>/fonda-code:onboarding</code>, puis une fois <code>analyze-app</code> et <code>analyze-module all</code></p><span>la configuration, puis l’existant analysé</span></li>
          <li><p><code>explore-need &lt;brouillon.md&gt;</code></p><span>la demande devient un besoin cadré</span></li>
          <li><p><code>write-spec &lt;need_id&gt;</code></p><span>la spécification, avec son impact sur l’existant</span></li>
        </ol>
      </div>
    </div>
    <p class="st-more"><a href="Manuel-1-Vue.dc.html">Ouvrir le Manuel d’utilisation{ic('arrow')}</a></p>
  </div>
</section>'''


# --- 10. Maîtriser Claude Code ---
def kb(icon, title, txt, href):
    return f'<a class="kb" href="{href}"><span class="kb-i">{ic(icon)}</span><span><b>{title}</b><small>{txt}</small></span>{ic("arrow", "ic kb-a")}</a>'


learn = f'''
<section class="sec" id="claude-code" aria-labelledby="h-cc">
  <div class="wrap">
    <header class="sh"><p class="eb">Maîtriser Claude Code</p><h2 id="h-cc">Bien configurer Claude Code, avec ou sans le plugin</h2><p>Les briques de Claude Code, quand choisir chacune, et les pièges relevés sur des projets réels.</p></header>
    <div class="bento">
      <a class="bt bt-c" href="Concepts-01-Intro.dc.html">
        <p class="bt-k">Concepts</p>
        <h3>9 briques, 3 familles</h3>
        <p>Ce que chaque brique apporte, comment l’écrire et ce qui l’emporte quand deux se contredisent.</p>
        <div class="fam">
          <p class="fm fm-ctx"><b>Contexte</b><span>informe</span><em>CLAUDE.md</em><em>Rules</em><em>Skills</em></p>
          <p class="fm fm-ctl"><b>Contrôle</b><span>contraint</span><em>Settings</em><em>Hooks</em></p>
          <p class="fm fm-ext"><b>Extension</b><span>ajoute</span><em>Agents</em><em>MCP</em><em>Plugins</em></p>
        </div>
        <span class="bt-a">Philosophie &amp; Vision{ic('arrow')}</span>
      </a>
      <div class="bt bt-l">
        <p class="bt-k">Bonnes pratiques</p>
        {kb('rocket', 'Démarrage rapide', 'Configurer un projet en 7 étapes', 'Guide-1-Demarrage.dc.html')}
        {kb('star', 'Règles d’or', '24 règles et la check-list de 169 points', 'Guide-2-Regles.dc.html')}
        {kb('alert', 'Catalogue des pièges', '54 erreurs classées par gravité', 'Guide-3-Pieges.dc.html')}
      </div>
      <div class="bt bt-l">
        <p class="bt-k">Référence</p>
        {kb('compass', 'L’essentiel : quelle brique ?', 'Les 8 hésitations et leur réponse', 'Concepts-03-Essentiel.dc.html')}
        {kb('book', 'Glossaire', '83 termes de A à W', 'Reference-1-Glossaire.dc.html')}
        {kb('grid', 'Cheatsheet', 'Raccourcis, commandes et modes en un coup d’œil', 'Reference-2-Cheatsheet.dc.html')}
      </div>
    </div>
  </div>
</section>'''

# --- 11. Appel final ---
final = f'''
<section class="cta" aria-labelledby="h-cta">
  <div class="wrap cta-in">
    <div><h2 id="h-cta">De la première analyse au code livré et noté.</h2><p>Le Manuel d’utilisation détaille chaque commande ; deux projets réels montrent le résultat.</p></div>
    <div class="ctas">
      <a class="btn btn-w" href="Manuel-1-Vue.dc.html">Ouvrir le Manuel d’utilisation{ic('arrow')}</a>
      <a class="btn btn-o" href="{MOD}" target="_blank" rel="noopener">Voir un projet réel{ic('ext')}</a>
    </div>
  </div>
</section>
<footer class="ft"><div class="wrap">Copyright © 2026 Fondative</div></footer>'''

CSS = r'''
body{margin:0;background:#fff}
.fh{--ink:#0F172A;--t2:#334155;--t3:#64748B;--line:#E2E8F0;--soft:#F8FAFC;--navy:#00287F;--blue:#003CBE;--pink:#C81E5B;--grad:linear-gradient(135deg,#00287F,#eb286e);
  font-family:Inter,system-ui,-apple-system,'Segoe UI',sans-serif;color:var(--ink);background:#fff;font-feature-settings:'cv11','ss01';-webkit-font-smoothing:antialiased;overflow-x:clip}
.fh *{box-sizing:border-box}
.fh a{color:inherit;text-decoration:none}
.fh code{font-family:'JetBrains Mono',ui-monospace,monospace;font-variant-ligatures:none}
.fh .ic{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;flex:none}
.fh .wrap{max-width:1240px;margin:0 auto;padding:0 40px}
.fh .nv-brand{color:inherit}
/* Boutons : un seul appel principal, répété en bas de page */
.fh .ctas{display:flex;flex-wrap:wrap;gap:12px}
.fh .btn{display:inline-flex;align-items:center;gap:10px;min-height:48px;padding:0 22px;border-radius:12px;font-size:15.5px;font-weight:700;transition:transform .15s,box-shadow .15s,background-color .15s}
.fh .btn:hover{transform:translateY(-1px)}
.fh .btn-p{background:var(--navy);color:#fff;box-shadow:0 10px 24px -12px rgba(0,40,127,.7)}
.fh .btn-p:hover{background:var(--blue)}
.fh .btn-s{background:#fff;color:var(--navy);border:1px solid #C9D7F8}
.fh .btn-s:hover{border-color:var(--blue)}
.fh .btn-w{background:#fff;color:var(--navy)}
.fh .btn-o{color:#fff;border:1px solid rgba(255,255,255,.45)}
.fh .btn-o:hover{border-color:#fff}
/* 1. Accroche */
.fh .hero{position:relative;padding:72px 0 88px;overflow:hidden;border-bottom:1px solid var(--line)}
.fh .hero-bg{position:absolute;inset:0;background:
  radial-gradient(600px 380px at 82% 18%,rgba(235,40,110,.10),transparent 70%),
  radial-gradient(720px 460px at 70% 80%,rgba(0,60,190,.12),transparent 70%),
  radial-gradient(#CBD5E1 1px,transparent 1.2px) 0 0/22px 22px;
  -webkit-mask-image:linear-gradient(180deg,#000 55%,transparent);mask-image:linear-gradient(180deg,#000 55%,transparent);opacity:.9}
.fh .hero-in{position:relative;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.08fr);gap:56px;align-items:center}
.fh .hero-txt{display:flex;flex-direction:column;gap:22px}
.fh .pill{align-self:flex-start;display:inline-flex;align-items:center;gap:9px;padding:6px 14px 6px 10px;border-radius:999px;background:#fff;border:1px solid #C9D7F8;font-size:13px;font-weight:600;color:var(--navy);box-shadow:0 1px 2px rgba(15,23,42,.05)}
.fh .pill i{width:8px;height:8px;border-radius:50%;background:var(--grad)}
.fh h1{margin:0;font-size:60px;line-height:1.04;letter-spacing:-.035em;font-weight:800;color:var(--ink);text-wrap:balance}
.fh .grad{background:var(--grad);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}
.fh .lead{margin:0;font-size:19px;line-height:1.65;color:var(--t2);max-width:620px;text-wrap:pretty}
.fh .lead b{color:var(--ink);font-weight:650}
.fh .facts{display:flex;flex-wrap:wrap;gap:8px 22px;margin:4px 0 0;font-size:14px;color:var(--t3)}
.fh .facts b{color:var(--ink);font-weight:800;margin-right:4px}
.fh .hero-vis{position:relative;margin:0;padding:34px 0 0 0}
.fh .win{position:relative;border-radius:16px;overflow:hidden;background:#fff;border:1px solid #D5DEEC;box-shadow:0 40px 80px -36px rgba(15,23,42,.45),0 12px 24px -12px rgba(15,23,42,.18)}
.fh .win-bar{display:flex;align-items:center;gap:6px;height:34px;padding:0 14px;background:#F1F5F9;border-bottom:1px solid var(--line)}
.fh .win-bar i{width:10px;height:10px;border-radius:50%;background:#CBD5E1}
.fh .win-bar span{margin-left:10px;font-family:'JetBrains Mono',monospace;font-size:11.5px;color:var(--t3)}
.fh .win img{display:block;width:100%;height:auto}
.fh .flt{position:absolute;z-index:2;display:flex;align-items:center;gap:12px;padding:10px 14px 10px 10px;border-radius:14px;background:rgba(255,255,255,.94);border:1px solid #DCE4F2;box-shadow:0 18px 36px -18px rgba(15,23,42,.4);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px)}
.fh .flt>span:last-child{display:flex;flex-direction:column}
.fh .flt b{font-size:16px;font-weight:800;color:var(--ink);line-height:1.2}
.fh .flt small{font-size:12.5px;color:var(--t3);line-height:1.35}
.fh .flt-i{display:flex;align-items:center;justify-content:center;width:36px;height:36px;border-radius:10px;color:#fff;flex:none}
.fh .flt-i.ok{background:#15803D}.fh .flt-i.nv{background:var(--navy)}.fh .flt-i.pk{background:var(--pink)}
.fh .flt-a{right:28px;top:6px}
.fh .flt-b{right:-44px;top:40%}
.fh .flt-c{left:-40px;bottom:22px;max-width:300px}
.fh .hero-vis figcaption{margin-top:14px;font-size:13px;color:var(--t3);text-align:right}
/* 2 bis. Le harnais */
.fh .hh{display:grid;grid-template-columns:minmax(0,1.1fr) repeat(3,minmax(0,1fr));align-items:center;gap:8px;margin-top:36px;padding:10px;border-radius:18px;background:#fff;border:1px solid var(--line);box-shadow:0 1px 2px rgba(15,23,42,.04)}
.fh .hh-h{display:flex;align-items:flex-start;gap:12px;height:100%;padding:16px;border-radius:13px;background:linear-gradient(135deg,#00287F,#003CBE);color:#fff}
.fh .hh-h p{display:flex;flex-direction:column;gap:2px;margin:0}
.fh .hh-h b{font-size:16px;font-weight:800;white-space:nowrap}
.fh .hh-h span{font-size:13px;color:rgba(255,255,255,.82)}
.fh .hh-hi{display:flex;align-items:center;justify-content:center;width:38px;height:38px;border-radius:10px;background:rgba(255,255,255,.16);flex:none}
.fh .hh-r{display:flex;align-items:flex-start;gap:12px;height:100%;padding:16px 14px;border-radius:13px;transition:background-color .15s}
.fh .hh-r:hover{background:var(--soft)}
.fh .hh-r>span:last-child{display:flex;flex-direction:column;gap:3px}
.fh .hh-r b{font-size:14.5px;font-weight:700}
.fh .hh-r em{font-style:normal;font-size:13.5px;line-height:1.45;color:var(--t2)}
.fh .hh-i{display:flex;align-items:center;justify-content:center;width:34px;height:34px;border-radius:10px;background:#EEF3FE;color:var(--navy);flex:none}
.fh .hh-l{display:inline-flex;align-items:center;gap:6px;margin-top:8px;font-size:13.5px;font-weight:700;color:#fff;white-space:nowrap}
.fh .hh-l .ic{width:15px;height:15px}
.fh .hh-l:hover{text-decoration:underline}
.fh .xd-tag{display:inline-block;margin-left:10px;padding:2px 8px;border-radius:999px;background:#EEF3FE;color:var(--navy);font-size:11px;letter-spacing:.04em;text-transform:none;vertical-align:1px}
/* 2. Principes */
.fh .sec{padding:96px 0}
.fh .sec-tight{padding:56px 0;border-bottom:1px solid var(--line)}
.fh .sec-alt{background:var(--soft);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.fh .pp{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.fh .pp-c{display:flex;gap:18px;align-items:flex-start;padding:4px 8px}
.fh .pp-n{font-size:44px;line-height:1;font-weight:800;letter-spacing:-.04em;color:transparent;-webkit-text-stroke:1.5px #9DB2E0}
.fh .pp-c h3{margin:2px 0 6px;font-size:21px;font-weight:800;letter-spacing:-.015em}
.fh .pp-c p{margin:0;font-size:15px;line-height:1.6;color:var(--t2)}
/* En-têtes de section */
.fh .sh{max-width:760px;margin:0 0 44px}
.fh .eb{margin:0 0 12px;font-size:13px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--blue)}
.fh .sh h2{margin:0 0 14px;font-size:42px;line-height:1.1;letter-spacing:-.03em;font-weight:800;text-wrap:balance}
.fh .sh p:not(.eb){margin:0;font-size:18px;line-height:1.6;color:var(--t2);text-wrap:pretty}
.fh .cmds{display:flex;flex-wrap:wrap;gap:6px}
.fh .cmds code{font-size:12px;padding:3px 8px;border-radius:6px;background:#EEF3FE;color:var(--navy);white-space:nowrap}
/* 3. Risques */
.fh .rks{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;align-items:stretch}
.fh .rkc{background:#fff;border:1px solid var(--line);border-radius:18px;padding:22px 22px 8px;box-shadow:0 1px 2px rgba(15,23,42,.04)}
.fh .rkh{display:flex;flex-direction:column;gap:4px;margin:0 0 8px;padding-bottom:14px;border-bottom:1px solid var(--line)}
.fh .rkh b{font-size:18px;font-weight:800}
.fh .rkh span{font-size:14px;color:var(--t3);line-height:1.5}
.fh .rkc ul{list-style:none;margin:0;padding:0}
.fh .rk{display:flex;flex-direction:column;gap:8px;padding:14px 0;border-bottom:1px dashed var(--line)}
.fh .rk:last-child{border-bottom:0}
.fh .rk p{display:flex;gap:10px;align-items:flex-start;margin:0;font-size:15px;line-height:1.45}
.fh .rk-b{color:var(--t2)}
.fh .rk-g{color:var(--ink);font-weight:650}
.fh .rk-x{color:var(--pink);width:16px;height:16px;margin-top:2px}
.fh .rk-v{color:#15803D;width:16px;height:16px;margin-top:2px}
.fh .rk .cmds{padding-left:26px}
/* 4. Couloirs */
.fh .lanes{display:flex;flex-direction:column;gap:14px}
.fh .ln-hd{display:grid;grid-template-columns:220px repeat(5,minmax(0,1fr));gap:12px;padding:0 0 4px}
.fh .ln-hd b{display:flex;align-items:center;gap:8px;font-size:13.5px;font-weight:700;color:var(--t2)}
.fh .ln-hd i{display:flex;align-items:center;justify-content:center;width:24px;height:24px;border-radius:7px;background:var(--navy);color:#fff;font-style:normal;font-size:12px;font-weight:800}
.fh .ln{display:grid;grid-template-columns:220px minmax(0,1fr);gap:12px;align-items:stretch}
.fh .ln-t{display:flex;flex-direction:column;justify-content:center;gap:4px;margin:0;padding:16px 18px;border-radius:14px;color:#fff}
.fh .ln-m .ln-t{background:var(--navy)}
.fh .ln-e .ln-t{background:var(--blue)}
.fh .ln-t b{font-size:16px;font-weight:800;line-height:1.3}
.fh .ln-t span{font-size:13px;line-height:1.4;color:rgba(255,255,255,.82)}
.fh .ln-row{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:12px}
.fh .st{position:relative;display:flex;flex-direction:column;gap:10px;padding:14px;border-radius:14px;background:#fff;border:1px solid var(--line)}
.fh .st+.st::before{content:'';position:absolute;left:-12px;top:50%;width:12px;height:2px;background:#C9D7F8}
.fh .st-p{display:none;margin:0;font-size:12px;font-weight:700;color:var(--t3)}
.fh .lc{display:flex;flex-direction:column;gap:6px}
.fh .lc small{font-size:12px;color:var(--t3)}
.fh .gt{display:flex;flex-wrap:wrap;align-items:center;gap:4px 8px;padding:7px 10px;border-radius:10px;background:#FCEFF4;border:1px solid #F5C2D4;font-size:12.5px;line-height:1.35;color:#7A1037}
.fh .gt b{font-weight:800;color:var(--pink)}
.fh .gt-d{width:9px;height:9px;transform:rotate(45deg);background:var(--pink);border-radius:2px}
/* 5. Insight Hub */
.fh .hub{display:grid;grid-template-columns:300px minmax(0,1fr);gap:28px;align-items:start}
.fh .hub-tabs{display:flex;flex-direction:column;gap:6px}
.fh .hub-tabs button{display:flex;flex-direction:column;gap:3px;width:100%;min-height:56px;padding:11px 14px;border-radius:12px;border:1px solid transparent;background:none;font:inherit;text-align:left;cursor:pointer;color:var(--ink)}
.fh .hub-tabs button b{font-size:15px;font-weight:700}
.fh .hub-tabs button span{font-size:13px;color:var(--t3);line-height:1.4}
.fh .hub-tabs button:hover{background:var(--soft)}
.fh .hub-tabs button.on{background:#fff;border-color:#C9D7F8;box-shadow:0 8px 20px -14px rgba(0,40,127,.5),inset 3px 0 0 var(--blue)}
.fh .hub-tabs button.on b{color:var(--blue)}
.fh .hub-tabs button:focus-visible{outline:2px solid var(--blue);outline-offset:2px}
.fh .hub-v{margin:0}
.fh .hub-v figcaption{display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px 16px;margin-top:14px;font-size:14.5px;color:var(--t2)}
.fh .hub-v figcaption a{display:inline-flex;align-items:center;gap:6px;font-weight:700;color:var(--blue)}
.fh .hub-ok{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;list-style:none;margin:36px 0 0;padding:0}
.fh .hub-ok li{display:flex;gap:12px;align-items:flex-start;font-size:15px;line-height:1.5;color:var(--t2)}
.fh .hub-ok li .ic{color:var(--blue);margin-top:2px}
.fh .hub-ok b{color:var(--ink)}
/* 6. Cas réels */
.fh .cs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px}
.fh .cc{display:flex;flex-direction:column;gap:22px;padding:28px;border-radius:20px;background:#fff;border:1px solid var(--line);box-shadow:0 1px 2px rgba(15,23,42,.04)}
.fh .cc-h h3{margin:12px 0 4px;font-size:24px;font-weight:800;letter-spacing:-.02em}
.fh .cc-h p{margin:0;font-size:14.5px;color:var(--t3)}
.fh .tag{display:inline-flex;align-items:center;padding:4px 10px;border-radius:999px;font-size:12px;font-weight:700}
.fh .tag-m{background:#E8EEFB;color:var(--navy)}
.fh .tag-e{background:#E6EEFF;color:var(--blue)}
.fh .kpis{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.fh .kpi{padding:16px;border-radius:14px;background:var(--soft);border:1px solid var(--line)}
.fh .kpi p{display:flex;align-items:baseline;gap:6px;margin:0 0 4px}
.fh .kpi b{font-size:34px;line-height:1;font-weight:800;letter-spacing:-.03em;color:var(--navy)}
.fh .kpi i{font-style:normal;font-size:15px;font-weight:700;color:var(--t3)}
.fh .kpi span{font-size:13.5px;line-height:1.4;color:var(--t2)}
.fh .sb p{display:flex;flex-wrap:wrap;justify-content:space-between;gap:4px 12px;margin:0 0 8px;font-size:14px}
.fh .sb p span{color:var(--t3)}
.fh .sb-bar{display:flex;gap:3px;height:12px;border-radius:99px;overflow:hidden;background:var(--soft)}
.fh .sb-bar i{display:block;min-width:6px}
.fh .sb-d{background:#15803D}.fh .sb-e{background:var(--blue)}.fh .sb-r{background:#CBD5E1}
.fh .cc-a{display:inline-flex;align-items:center;gap:8px;margin-top:auto;font-weight:700;color:var(--blue)}
.fh .lg{display:flex;flex-wrap:wrap;gap:8px 22px;margin:18px 0 0;font-size:13px;color:var(--t3)}
.fh .lg span{display:inline-flex;align-items:center;gap:8px}
.fh .lg i{width:10px;height:10px;border-radius:3px}
/* 7. Garanties */
.fh .dfs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px}
.fh .df{display:flex;flex-direction:column;gap:10px;padding:24px;border-radius:18px;background:#fff;border:1px solid var(--line);box-shadow:0 1px 2px rgba(15,23,42,.04)}
.fh .df-i{display:flex;align-items:center;justify-content:center;width:42px;height:42px;border-radius:12px;background:var(--navy);color:#fff}
.fh .df h3{margin:6px 0 0;font-size:18px;font-weight:800}
.fh .df p{margin:0;font-size:14.5px;line-height:1.6;color:var(--t2)}
.fh .sec-band{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr) minmax(0,.9fr);gap:28px;align-items:center;margin-top:22px;padding:28px 30px;border-radius:20px;background:#0B1B45;color:#fff}
.fh .sb-l{display:flex;gap:16px;align-items:flex-start}
.fh .sb-i{display:flex;align-items:center;justify-content:center;width:44px;height:44px;border-radius:12px;background:rgba(255,255,255,.12);flex:none}
.fh .sb-l h3{margin:0 0 6px;font-size:19px;font-weight:800}
.fh .sb-l p{margin:0;font-size:14.5px;line-height:1.55;color:rgba(255,255,255,.78)}
.fh .sb-c{display:flex;flex-direction:column;gap:8px;list-style:none;margin:0;padding:0;font-size:14px;color:rgba(255,255,255,.9)}
.fh .sb-c li{display:flex;gap:10px;align-items:center}
.fh .sb-c li::before{content:'';width:6px;height:6px;border-radius:50%;background:#F5A3C0;flex:none}
.fh .sb-n{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;align-items:start}
.fh .sb-n p{display:flex;flex-direction:column;margin:0;font-size:12.5px;line-height:1.35;color:rgba(255,255,255,.78)}
.fh .sb-n b{font-size:34px;line-height:1.05;font-weight:800;color:#fff;letter-spacing:-.03em}
.fh .sb-n a{grid-column:1/-1;display:inline-flex;align-items:center;gap:8px;margin-top:6px;font-size:14px;font-weight:700;color:#fff}
/* 8. Rôles */
.fh .rls{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px}
.fh .rl{display:flex;flex-direction:column;gap:10px;padding:24px;border-radius:18px;background:#fff;border:1px solid var(--line)}
.fh .rl-w{display:flex;align-items:center;gap:10px;margin:0;font-size:13px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:var(--t3)}
.fh .rl-i{display:flex;align-items:center;justify-content:center;width:34px;height:34px;border-radius:10px;background:#EEF3FE;color:var(--navy)}
.fh .rl h3{margin:4px 0 0;font-size:19px;line-height:1.3;font-weight:800;letter-spacing:-.01em}
.fh .rl p:not(.rl-w){margin:0;font-size:14.5px;line-height:1.55;color:var(--t2)}
.fh .rl a{display:inline-flex;align-items:center;gap:6px;margin-top:auto;padding-top:6px;font-size:14px;font-weight:700;color:var(--blue)}
/* 9. Démarrer */
.fh .tms{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px}
.fh .tm{border-radius:18px;overflow:hidden;background:#0B1220;border:1px solid #1E293B;box-shadow:0 24px 48px -28px rgba(15,23,42,.6)}
.fh .tm-h{display:flex;flex-direction:column;gap:4px;padding:18px 22px;border-bottom:1px solid #1E293B;background:#111A2E}
.fh .tm-h b{font-size:17px;color:#fff}
.fh .tm-h span{font-size:13.5px;color:#94A3B8}
.fh .tm-b{list-style:none;counter-reset:s;margin:0;padding:10px 22px 18px}
.fh .tm-b li{counter-increment:s;display:grid;grid-template-columns:28px minmax(0,1fr);column-gap:10px;padding:12px 0;border-bottom:1px solid #1B2638;font-size:14.5px;line-height:1.55;color:#CBD5E1}
.fh .tm-b li:last-child{border-bottom:0}
.fh .tm-b li::before{content:counter(s);grid-row:1/3;display:flex;align-items:center;justify-content:center;width:24px;height:24px;border-radius:7px;background:#1E3A8A;color:#fff;font-size:12px;font-weight:800}
.fh .tm-b p{grid-column:2;margin:0;color:#E2E8F0}
.fh .tm-b code{font-size:13.5px;color:#93C5FD;white-space:nowrap}
.fh .tm-b span{grid-column:2;font-size:13.5px;color:#94A3B8}
.fh .st-more{margin:22px 0 0}
.fh .st-more a{display:inline-flex;align-items:center;gap:8px;font-weight:700;color:var(--blue)}
/* 10. Maîtriser Claude Code */
.fh .bento{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr) minmax(0,1fr);gap:18px}
.fh .bt{display:flex;flex-direction:column;gap:12px;padding:26px;border-radius:20px;background:#fff;border:1px solid var(--line)}
.fh .bt-k{margin:0;font-size:12.5px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--blue)}
.fh .bt-c h3{margin:0;font-size:26px;font-weight:800;letter-spacing:-.02em}
.fh .bt-c>p:not(.bt-k){margin:0;font-size:15px;line-height:1.6;color:var(--t2)}
.fh .bt-c:hover{border-color:#C9D7F8;box-shadow:0 16px 32px -24px rgba(0,40,127,.45)}
.fh .fam{display:flex;flex-direction:column;gap:8px;margin-top:4px}
.fh .fm{display:flex;flex-wrap:wrap;align-items:center;gap:6px 8px;margin:0;padding:10px 12px;border-radius:12px;background:var(--soft)}
.fh .fm b{font-size:14px;font-weight:800;color:var(--fc)}
.fh .fm span{font-size:12.5px;color:var(--t3);margin-right:auto}
.fh .fm em{font-style:normal;font-size:12.5px;font-weight:600;padding:3px 9px;border-radius:999px;background:#fff;border:1px solid var(--line);color:var(--ink)}
.fh .fm-ctx{--fc:#003CBE}.fh .fm-ctl{--fc:#C81E5B}.fh .fm-ext{--fc:#00287F}
.fh .bt-a{display:inline-flex;align-items:center;gap:8px;margin-top:auto;font-weight:700;color:var(--blue)}
.fh .bt-l{gap:4px}
.fh .kb{display:flex;align-items:center;gap:14px;padding:14px 12px;margin:0 -12px;border-radius:14px}
.fh .kb:hover{background:var(--soft)}
.fh .kb>span:nth-child(2){display:flex;flex-direction:column;gap:2px;min-width:0}
.fh .kb b{font-size:15.5px;font-weight:700}
.fh .kb small{font-size:13.5px;line-height:1.4;color:var(--t3)}
.fh .kb-i{display:flex;align-items:center;justify-content:center;width:40px;height:40px;border-radius:11px;background:var(--navy);color:#fff;flex:none}
.fh .kb-a{margin-left:auto;color:#94A3B8}
/* 11. Appel final */
.fh .cta{padding:72px 0;background:#0B1B45;color:#fff;position:relative;overflow:hidden}
.fh .cta::before{content:'';position:absolute;inset:0;background:radial-gradient(520px 300px at 88% 10%,rgba(235,40,110,.28),transparent 70%),radial-gradient(600px 360px at 10% 110%,rgba(0,60,190,.45),transparent 70%)}
.fh .cta-in{position:relative;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:28px}
.fh .cta h2{margin:0 0 10px;font-size:36px;line-height:1.15;letter-spacing:-.025em;font-weight:800}
.fh .cta p{margin:0;font-size:17px;line-height:1.6;color:rgba(255,255,255,.8)}
.fh .ft{padding:22px 0;font-size:13px;color:var(--t3);border-top:1px solid var(--line)}
/* 4 bis. À tout moment, et le détail étape par étape */
.fh .any{display:flex;flex-wrap:wrap;align-items:center;gap:10px 22px;margin-top:18px;padding:12px 18px;border-radius:14px;background:#fff;border:1px dashed #C9D7F8}
.fh .any-k{display:inline-flex;align-items:center;gap:8px;font-size:12px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--t3)}
.fh .any-k .ic{width:16px;height:16px;color:var(--blue)}
.fh .any-c{display:inline-flex;align-items:center;gap:8px;font-size:14px;color:var(--t2)}
.fh .any-c code,.fh .xg-c,.fh .fl-s code{font-size:12.5px;padding:2px 7px;border-radius:6px;background:#EEF3FE;color:var(--navy)}
.fh .xp,.fh .pr{margin-top:28px;padding:28px;border-radius:22px;background:#fff;border:1px solid var(--line);box-shadow:0 30px 60px -44px rgba(15,23,42,.45)}
.fh .xp-h{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:18px 24px;margin-bottom:24px}
.fh .xp-k{margin:0 0 6px;font-size:12.5px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--blue)}
.fh .xp-h h3{margin:0;font-size:24px;line-height:1.25;font-weight:800;letter-spacing:-.02em;text-wrap:balance}
.fh .seg{display:inline-flex;gap:4px;padding:4px;border-radius:14px;background:var(--soft);border:1px solid var(--line)}
.fh .seg button{display:flex;flex-direction:column;gap:2px;padding:9px 14px;border:0;border-radius:10px;background:none;font:inherit;text-align:left;cursor:pointer;color:var(--ink)}
.fh .seg button b{font-size:14.5px;font-weight:700}
.fh .seg button span{font-size:12.5px;color:var(--t3)}
.fh .seg button.on{background:#fff;box-shadow:0 6px 16px -10px rgba(0,40,127,.5),0 0 0 1px #C9D7F8}
.fh .seg button.on b{color:var(--navy)}
.fh .xs{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:8px;list-style:none;margin:0 0 22px;padding:0}
.fh .xs li{position:relative}
.fh .xs li:not(:last-child)::after{content:'';position:absolute;top:15px;left:38px;right:-6px;height:2px;border-radius:2px;background:var(--line)}
.fh .xs li:has(.done):not(:last-child)::after{background:#9DB2E0}
.fh .xs button{display:flex;flex-direction:column;align-items:flex-start;gap:10px;width:100%;padding:0 6px 6px 0;border:0;background:none;font:inherit;text-align:left;cursor:pointer;color:var(--ink)}
.fh .xs button:focus-visible{outline:2px solid var(--blue);outline-offset:4px;border-radius:8px}
.fh .xs-n{position:relative;z-index:1;display:flex;align-items:center;justify-content:center;width:30px;height:30px;border-radius:50%;border:2px solid #C9D7F8;background:#fff;color:var(--navy);font-size:12px;font-weight:800;transition:all .15s}
.fh .xs .done .xs-n{background:#E8EEFB;border-color:#9DB2E0}
.fh .xs .on .xs-n{background:var(--navy);border-color:var(--navy);color:#fff;box-shadow:0 0 0 5px rgba(0,60,190,.14)}
.fh .xs li.g .xs-n{width:24px;height:24px;margin:3px;border-radius:6px;transform:rotate(45deg);border-color:#F0A6C1;background:#FCEFF4}
.fh .xs li.g .on .xs-n{background:var(--pink);border-color:var(--pink);box-shadow:0 0 0 5px rgba(200,30,91,.14)}
.fh .xs-t{display:flex;flex-direction:column;gap:3px;font-size:13.5px;font-weight:650;line-height:1.3}
.fh .xs-t small{font-size:11px;font-weight:800;letter-spacing:.07em;text-transform:uppercase;color:var(--t3)}
.fh .xs .on .xs-t{color:var(--navy)}
.fh .xs li.g .xs-t small{color:var(--pink)}
.fh .xs button:hover .xs-n{border-color:var(--blue)}
.fh .xd{padding-top:24px;border-top:1px solid var(--line)}
.fh .xd-g{display:grid;grid-template-columns:minmax(0,1fr) 40px minmax(0,1.05fr);gap:14px;align-items:stretch}
.fh .xd-a{display:flex;flex-direction:column;gap:14px;padding:2px 0}
.fh .xd-ph{margin:0;font-size:12px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--blue)}
.fh .xd h4{margin:-6px 0 0;font-size:23px;line-height:1.25;font-weight:800;letter-spacing:-.02em}
.fh .ch{display:flex;flex-wrap:wrap;align-items:center;gap:8px}
.fh .ch-i{display:inline-flex;align-items:center;gap:8px}
.fh .ch-s{color:#94A3B8;font-weight:700}
.fh .ck{display:inline-flex;align-items:center;gap:7px;padding:5px 10px;border-radius:8px;font-family:'JetBrains Mono',ui-monospace,monospace;font-size:12.5px;font-style:normal;font-weight:600;white-space:nowrap}
.fh .ck small{font-family:Inter,system-ui,sans-serif;font-size:11.5px;font-weight:600;opacity:.82}
.fh .ck-cmd{background:var(--navy);color:#fff}
.fh .ck-agent{background:#EEF3FE;color:var(--blue);box-shadow:inset 0 0 0 1px #C9D7F8}
.fh .ck-you{background:#FCEFF4;color:#9D1747;box-shadow:inset 0 0 0 1px #F5C2D4;font-family:Inter,system-ui,sans-serif;font-weight:800}
.fh .xd-from,.fh .xd-guard{display:flex;gap:10px;align-items:flex-start;margin:0;font-size:14.5px;line-height:1.55;color:var(--t2)}
.fh .xd-from .ic,.fh .xd-guard .ic{width:17px;height:17px;margin-top:2px;color:var(--t3)}
.fh .xd-guard .ic{color:#15803D}
.fh .xd-from b{color:var(--ink)}
.fh .xd-ar{display:flex;align-items:center;justify-content:center;color:#9DB2E0}
.fh .xd-ar .ic{width:26px;height:26px}
.fh .dc{display:flex;flex-direction:column;gap:14px;padding:20px 22px;border-radius:18px;border:1px solid #C9D7F8;background:linear-gradient(180deg,#F5F8FF,#fff)}
.fh .dc-h{display:flex;gap:12px;align-items:center}
.fh .dc-h b{display:block;font-size:16.5px;font-weight:800}
.fh .dc-h code{display:block;margin-top:3px;font-size:12.5px;color:var(--t3);overflow-wrap:anywhere}
.fh .dc-i{display:flex;align-items:center;justify-content:center;width:40px;height:40px;border-radius:11px;background:var(--navy);color:#fff;flex:none}
.fh .dc-ok{border-color:#BBE5C8;background:linear-gradient(180deg,#F0FBF4,#fff)}
.fh .dc-ok .dc-i{background:#15803D}
.fh .dc dl{display:grid;grid-template-columns:76px minmax(0,1fr);gap:8px 14px;margin:0}
.fh .dc dt{padding-top:2px;font-size:11.5px;font-weight:800;letter-spacing:.07em;text-transform:uppercase;color:var(--t3)}
.fh .dc dd{margin:0;font-size:14.5px;line-height:1.55;color:var(--t2)}
.fh .dc a{display:inline-flex;align-items:center;gap:6px;margin-top:auto;font-size:14px;font-weight:700;color:var(--blue)}
.fh .xg{display:flex;gap:20px;align-items:flex-start;padding:24px;border-radius:18px;background:#FDF4F7;border:1px solid #F5C2D4}
.fh .xg-d{display:flex;align-items:center;justify-content:center;width:52px;height:52px;border-radius:14px;background:var(--pink);color:#fff;flex:none}
.fh .xg-d .ic{width:24px;height:24px}
.fh .xg-b{display:flex;flex-direction:column;gap:10px;min-width:0}
.fh .xg-b .xd-ph{color:var(--pink)}
.fh .xg-b>p:not(.xd-ph){margin:0;font-size:15.5px;line-height:1.6;color:var(--t2);max-width:760px}
.fh .xg-m{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin-top:4px}
.fh .xg-m p{display:flex;flex-direction:column;gap:6px;margin:0;padding:12px 14px;border-radius:12px;background:#fff;border:1px solid #F5C2D4;font-size:14px;line-height:1.5;color:var(--t2)}
.fh .xg-m b{font-size:11.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--pink)}
.fh .xd-nav{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-top:22px}
.fh .xd-nav span{font-size:13px;color:var(--t3);white-space:nowrap}
.fh .xd-nav button{display:inline-flex;align-items:center;gap:8px;min-height:40px;padding:0 14px;border-radius:10px;border:1px solid var(--line);background:#fff;font:inherit;font-size:14px;font-weight:650;color:var(--ink);cursor:pointer}
.fh .xd-nav button:hover{border-color:var(--blue);color:var(--blue)}
.fh .xd-nav button.off{opacity:.38;pointer-events:none}
.fh .xd-nav .ic{width:16px;height:16px}
.fh .xl{display:flex;flex-wrap:wrap;align-items:center;gap:10px 22px;margin:20px 0 0;padding-top:16px;border-top:1px dashed var(--line);font-size:13px;color:var(--t3)}
.fh .xl span{display:inline-flex;align-items:center;gap:8px}
.fh .xl .ck{padding:2px 8px;font-size:11.5px}
.fh .xl-g{width:10px;height:10px;border-radius:2px;transform:rotate(45deg);background:var(--pink)}
/* 5. Les humains décident */
.fh .gcs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.fh .gc{position:relative;display:flex;flex-direction:column;gap:10px;padding:26px 24px 24px;border-radius:18px;background:#fff;border:1px solid var(--line);overflow:hidden}
.fh .gc::before{content:'';position:absolute;left:0;right:0;top:0;height:4px;background:var(--pink)}
.fh .gc-n{align-self:flex-start;margin:0;padding:4px 10px;border-radius:999px;background:#FCEFF4;color:var(--pink);font-size:12px;font-weight:800;letter-spacing:.04em}
.fh .gc h3{margin:4px 0 0;font-size:19px;font-weight:800;letter-spacing:-.01em}
.fh .gc>p:not(.gc-n){margin:0;font-size:14.5px;line-height:1.6;color:var(--t2)}
.fh .gc .cmds{margin-top:auto;padding-top:4px}
.fh .gc-k{background:#0B1B45;border-color:#0B1B45;color:#fff}
.fh .gc-k::before{background:var(--grad)}
.fh .gc-k .gc-n{background:rgba(255,255,255,.12);color:#fff}
.fh .gc-k>p:not(.gc-n){color:rgba(255,255,255,.8)}
.fh .gc-k .cmds code{background:rgba(255,255,255,.14);color:#fff}
.fh .rm{margin-top:22px;padding:6px 24px 14px;border-radius:20px;background:#fff;border:1px solid var(--line)}
.fh .rm-r{display:grid;grid-template-columns:190px repeat(5,minmax(0,1fr));gap:10px;align-items:stretch;padding:10px 0;border-bottom:1px dashed var(--line)}
.fh .rm-r:last-child{border-bottom:0}
.fh .rm-hd{padding:14px 0 12px;border-bottom:1px solid var(--line)}
.fh .rm-p{display:flex;align-items:center;gap:8px;font-size:13px;font-weight:700;line-height:1.3;color:var(--t2)}
.fh .rm-p i{display:flex;align-items:center;justify-content:center;width:24px;height:24px;border-radius:7px;background:var(--navy);color:#fff;font-style:normal;font-size:12px;font-weight:800;flex:none}
.fh .rm-w{display:flex;align-items:center;gap:10px;font-size:14.5px;font-weight:800}
.fh .rm-i{display:flex;align-items:center;justify-content:center;width:34px;height:34px;border-radius:10px;background:#EEF3FE;color:var(--navy);flex:none}
.fh .rm-wc .rm-i{background:#FCEFF4;color:var(--pink)}
.fh .rm-fc .rm-i{background:var(--navy);color:#fff}
.fh .rm-c{display:flex;align-items:center;padding:10px 12px;border-radius:12px;font-size:13.5px;font-weight:600;line-height:1.35}
.fh .rm-0{border:1px dashed #E5EAF2}
.fh .rm-y{background:#FCEFF4;color:#7A1037;box-shadow:inset 0 0 0 1px #F5C2D4}
.fh .rm-a{background:#EEF3FE;color:var(--navy);box-shadow:inset 0 0 0 1px #C9D7F8}
.fh .rm-s{background:var(--navy);color:#fff}
.fh .pres{display:flex;flex-wrap:wrap;align-items:center;gap:14px 18px;margin-top:18px;padding:18px 22px;border-radius:16px;background:#FFF8EB;border:1px solid #F3D9A8}
.fh .pres-i{display:flex;align-items:center;justify-content:center;width:40px;height:40px;border-radius:11px;background:#B45309;color:#fff;flex:none}
.fh .pres p{flex:1 1 420px;margin:0;font-size:14.5px;line-height:1.6;color:#5B3A0A}
.fh .pres b{color:#7C2D12}
.fh .pres a{display:inline-flex;align-items:center;gap:6px;font-size:14px;font-weight:700;color:#9A3412;white-space:nowrap}
/* 6 bis. Insight Hub : le flux, et plusieurs vues par écran */
.fh .flow{display:grid;grid-template-columns:minmax(0,1fr) 30px minmax(0,1fr) 30px minmax(0,1fr);align-items:center;gap:8px;margin:0 0 32px;padding:12px;border-radius:18px;background:#fff;border:1px solid var(--line)}
.fh .fl-s{display:flex;align-items:center;gap:12px;height:100%;padding:12px 14px;border-radius:13px}
.fh .fl-s p{display:flex;flex-direction:column;gap:2px;margin:0}
.fh .fl-s b{font-size:15px;font-weight:700}
.fh .fl-s p span{font-size:13px;line-height:1.45;color:var(--t3)}
.fh .fl-i{display:flex;align-items:center;justify-content:center;width:38px;height:38px;border-radius:10px;background:#EEF3FE;color:var(--navy);flex:none}
.fh .fl-k{background:linear-gradient(135deg,#00287F,#003CBE);color:#fff}
.fh .fl-k .fl-i{background:rgba(255,255,255,.16);color:#fff}
.fh .fl-k p span{color:rgba(255,255,255,.82)}
.fh .fl-a{display:flex;justify-content:center;color:#9DB2E0}
.fh .hub-tabs button b{display:flex;justify-content:space-between;align-items:center;gap:8px}
.fh .hub-tabs button b i{font-style:normal;font-size:11.5px;font-weight:650;padding:1px 8px;border-radius:999px;background:var(--soft);border:1px solid var(--line);color:var(--t3);white-space:nowrap}
.fh .hub-tabs button.on b i{background:#EEF3FE;border-color:#C9D7F8;color:var(--blue)}
.fh .hub-st{position:relative}
.fh .hub-nav{position:absolute;top:50%;transform:translateY(-50%);display:flex;align-items:center;justify-content:center;width:42px;height:42px;padding:0;border-radius:50%;border:1px solid #D5DEEC;background:rgba(255,255,255,.95);color:var(--ink);cursor:pointer;box-shadow:0 10px 24px -12px rgba(15,23,42,.5)}
.fh .hub-nav:hover{color:var(--blue);border-color:var(--blue)}
.fh .hub-prev{left:14px}.fh .hub-next{right:14px}
.fh .hub-v figcaption{align-items:center}
.fh .hub-cap{display:flex;align-items:baseline;gap:10px;flex:1 1 300px}
.fh .hub-cap b{font-family:'JetBrains Mono',monospace;font-size:12px;font-weight:600;padding:2px 8px;border-radius:6px;background:#fff;border:1px solid var(--line);color:var(--t3);white-space:nowrap}
.fh .hub-dots{display:flex;align-items:center;gap:6px}
.fh .hub-dots button{width:8px;height:8px;padding:0;border:0;border-radius:99px;background:#CBD5E1;cursor:pointer;transition:width .15s,background-color .15s}
.fh .hub-dots button.on{width:22px;background:var(--blue)}
/* 7 bis. Cas réels : les liens vers leurs écrans */
.fh .cc-k{margin:0 0 -10px;font-size:12px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--t3)}
.fh .cc-l{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;list-style:none;margin:0;padding:0}
.fh .cc-l a{display:grid;grid-template-columns:minmax(0,1fr) auto;column-gap:10px;height:100%;padding:10px 12px;border-radius:12px;border:1px solid var(--line);background:#fff;transition:border-color .15s,background-color .15s}
.fh .cc-l a:hover{border-color:#C9D7F8;background:#F8FAFF}
.fh .cc-l b{font-size:14px;font-weight:700}
.fh .cc-l span{grid-column:1;font-size:12.5px;color:var(--t3)}
.fh .cc-x{grid-column:2;grid-row:1/3;align-self:center;width:15px;height:15px;color:#94A3B8}
/* 8 bis. 7 promesses, 50 contrôles */
.fh .pr-hint{margin:8px 0 0;font-size:15px;line-height:1.55;color:var(--t2)}
.fh .pr-g{display:grid;grid-template-columns:350px minmax(0,1fr);gap:24px;align-items:start}
.fh .pr-l{display:flex;flex-direction:column;gap:4px}
.fh .pr-gl{margin:14px 0 4px;font-size:11.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--t3)}
.fh .pr-gl:first-child{margin-top:0}
.fh .pr-l button{display:grid;grid-template-columns:30px minmax(0,1fr) auto;gap:12px;align-items:center;padding:10px 12px;border-radius:12px;border:1px solid transparent;background:none;font:inherit;text-align:left;cursor:pointer;color:var(--ink)}
.fh .pr-l button:hover{background:var(--soft)}
.fh .pr-l button.on{background:#F3F7FF;border-color:#C9D7F8;box-shadow:inset 3px 0 0 var(--blue)}
.fh .pr-l button:focus-visible{outline:2px solid var(--blue);outline-offset:2px}
.fh .pr-n{display:flex;align-items:center;justify-content:center;width:30px;height:30px;border-radius:9px;background:var(--soft);border:1px solid var(--line);font-size:12.5px;font-weight:800;color:var(--navy)}
.fh .pr-n .ic{width:15px;height:15px}
.fh .pr-l button.on .pr-n{background:var(--navy);border-color:var(--navy);color:#fff}
.fh .pr-t{font-size:14px;font-weight:600;line-height:1.35}
.fh .pr-l button.on .pr-t{color:var(--navy);font-weight:700}
.fh .pr-c{font-family:'JetBrains Mono',monospace;font-size:12px;font-weight:600;padding:2px 8px;border-radius:999px;background:var(--soft);color:var(--t3)}
.fh .pr-l button.on .pr-c{background:#fff;color:var(--blue)}
.fh .pr-d{padding:22px;border-radius:18px;background:var(--soft);border:1px solid var(--line)}
.fh .pr-dh{display:flex;justify-content:space-between;align-items:flex-start;gap:16px;margin-bottom:16px;padding-bottom:16px;border-bottom:1px solid var(--line)}
.fh .pr-dh h4{margin:0 0 6px;font-size:20px;line-height:1.3;font-weight:800;letter-spacing:-.015em}
.fh .pr-dh p{margin:0;font-size:15px;line-height:1.55;color:var(--t2)}
.fh .pr-cnt{display:flex;flex-direction:column;align-items:center;font-size:12px;color:var(--t3)}
.fh .pr-cnt b{font-size:32px;line-height:1;font-weight:800;letter-spacing:-.03em;color:var(--navy)}
.fh .ctl{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;list-style:none;margin:0;padding:0}
.fh .ctl li{display:flex;flex-direction:column;gap:6px;padding:14px 16px;border-radius:14px;background:#fff;border:1px solid var(--line)}
.fh .ctl-h{display:flex;flex-wrap:wrap;align-items:center;gap:6px 10px;margin:0}
.fh .ctl-h b{font-size:14.5px;font-weight:700;line-height:1.35}
.fh .since{font-size:11px;font-weight:700;padding:2px 8px;border-radius:999px;background:#EAF7EF;color:#15803D;white-space:nowrap}
.fh .ctl li>p:not(.ctl-h){margin:0;font-size:13.5px;line-height:1.55;color:var(--t2)}
.fh .ctl code{align-self:flex-start;margin-top:auto;font-size:11.5px;padding:2px 7px;border-radius:6px;background:#EEF3FE;color:var(--navy);overflow-wrap:anywhere}
/* Tablette et mobile */
@media (max-width: 1100px){
  .fh .hero-in{grid-template-columns:minmax(0,1fr);gap:48px}
  .fh .hero-vis{padding:0 8px}
  .fh .flt-a{right:16px}.fh .flt-b{right:-8px}.fh .flt-c{left:-8px}
  .fh .dfs,.fh .rls{grid-template-columns:repeat(2,minmax(0,1fr))}
  .fh .sec-band{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
  .fh .sb-n{grid-column:1/-1}
  .fh .bento{grid-template-columns:repeat(2,minmax(0,1fr))}
  .fh .bt-c{grid-column:1/-1}
  .fh .ln-hd{display:none}
  .fh .ln{grid-template-columns:minmax(0,1fr)}
  .fh .st-p{display:block}
  .fh .hub{grid-template-columns:minmax(0,1fr)}
  .fh .hub-tabs{flex-direction:row;overflow-x:auto;padding-bottom:4px;scroll-snap-type:x mandatory}
  .fh .hub-tabs button{flex:0 0 auto;width:auto;min-width:180px;scroll-snap-align:start;border-color:var(--line);background:#fff}
  .fh .xd-g{grid-template-columns:minmax(0,1fr)}
  .fh .hh{grid-template-columns:repeat(3,minmax(0,1fr))}
  .fh .hh-h{grid-column:1/-1}
  .fh .xd-ar{display:none}
  .fh .pr-g{grid-template-columns:minmax(0,1fr)}
  .fh .pr-l{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:8px}
  .fh .pr-gl{grid-column:1/-1}
  .fh .rm-r{grid-template-columns:150px repeat(5,minmax(0,1fr))}
}
@media (max-width: 900px){
  .fh .rks,.fh .pp,.fh .hub-ok,.fh .cs,.fh .tms{grid-template-columns:minmax(0,1fr)}
  .fh .ln-row{grid-template-columns:minmax(0,1fr)}
  .fh .st+.st::before{left:22px;top:-12px;width:2px;height:12px}
  .fh .xs{display:flex;overflow-x:auto;gap:4px;padding-bottom:6px;scroll-snap-type:x mandatory}
  .fh .xs li{flex:0 0 150px;scroll-snap-align:start}
  .fh .flow{grid-template-columns:minmax(0,1fr)}
  .fh .fl-a{transform:rotate(90deg);height:18px}
  .fh .xg-m,.fh .hh{grid-template-columns:minmax(0,1fr)}
  .fh .gcs{grid-template-columns:repeat(2,minmax(0,1fr))}
  .fh .gc-k{grid-column:1/-1}
  .fh .ln-row{gap:8px}
  .fh .st{display:grid;grid-template-columns:200px minmax(0,1fr);align-items:center;gap:8px 14px;padding:12px 14px}
  .fh .st-p{grid-row:1/span 3}
  .fh .st .gt{justify-self:start}
  .fh .st+.st::before{top:-8px;height:8px}
  .fh .rm{padding:8px 16px}
  .fh .rm-hd{display:none}
  .fh .rm-r{grid-template-columns:minmax(0,1fr);gap:8px;padding:16px 0}
  .fh .rm-w{margin-bottom:2px}
  .fh .rm-0{display:none}
  .fh .rm-c{flex-direction:column;align-items:flex-start;gap:3px}
  .fh .rm-c::before{content:attr(data-ph);font-size:11px;font-weight:800;letter-spacing:.05em;text-transform:uppercase;opacity:.72}
  .fh .rm-fc{display:flex;flex-wrap:wrap;gap:6px}
  .fh .rm-fc .rm-w{flex:1 0 100%}
  .fh .rm-fc .rm-c{padding:5px 10px;border-radius:999px;font-size:12.5px}
  .fh .rm-fc .rm-c::before{content:none}
}
@media (max-width: 640px){
  .fh .wrap{padding:0 18px}
  .fh .hero{padding:44px 0 56px}
  .fh h1{font-size:40px}
  .fh .lead{font-size:17px}
  .fh .btn{width:100%;justify-content:center}
  .fh .sec{padding:64px 0}
  .fh .sec-tight{padding:40px 0}
  .fh .sh{margin-bottom:30px}
  .fh .sh h2{font-size:31px}
  .fh .sh p:not(.eb){font-size:16.5px}
  .fh .flt{position:static;margin-top:10px;max-width:none}
  .fh .hero-vis figcaption{text-align:left}
  .fh .dfs,.fh .rls,.fh .bento{grid-template-columns:minmax(0,1fr)}
  .fh .kpi{padding:12px}
  .fh .kpi span{font-size:12.5px}
  .fh .df,.fh .rl{padding:20px}
  .fh .sec-band{grid-template-columns:minmax(0,1fr);padding:24px 20px}
  .fh .cc,.fh .bt,.fh .rkc{padding:20px}
  .fh .cta h2{font-size:28px}
  .fh .kpi b{font-size:30px}
  .fh .xp,.fh .pr{padding:20px 16px}
  .fh .gcs,.fh .ctl{grid-template-columns:minmax(0,1fr)}
  .fh .st{grid-template-columns:minmax(0,1fr)}
  .fh .st-p{grid-row:auto}
  .fh .xp-h h3{font-size:20px}
  .fh .seg{display:flex;flex-direction:column;width:100%}
  .fh .xd h4{font-size:20px}
  .fh .xg{flex-direction:column;padding:18px}
  .fh .dc{padding:18px}
  .fh .dc dl{grid-template-columns:minmax(0,1fr);gap:2px}
  .fh .dc dd{margin-bottom:8px}
  .fh .pr-l{display:flex}
  .fh .pr-d{padding:16px}
  .fh .cc-l{grid-template-columns:minmax(0,1fr)}
  .fh .hub-nav{width:34px;height:34px}
  .fh .hub-prev{left:8px}.fh .hub-next{right:8px}
  .fh .xd-nav{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
  .fh .xd-nav span{grid-column:1/-1;grid-row:1;text-align:center}
  .fh .xd-nav button{justify-content:center;padding:0 12px}
}
'''

# --- Données des parties interactives (reprises de la Méthodologie validée) ---
def C(t, note=''): return {'k': 'cmd', 't': t, 'note': note}
def A(t, note=''): return {'k': 'agent', 't': t, 'note': note}
def V(note=''): return {'k': 'you', 't': 'Vous', 'note': note}


def S(k, phase, short, title, chain, frm, guard, doc, path, contains, why, link, ok=False):
    return dict(isPhase=True, isGate=False, k=k, phase=phase, short=short, title=title, chain=chain, frm=frm, guard=guard,
                doc=doc, path=path, contains=contains, why=why, link=link, ok=ok)


def G(short, title, blocks, note):
    return dict(isPhase=False, isGate=True, k='', phase='Porte', short=short, title=title, blocks=blocks, note=note)


ANALYSE = 'Les règles métier, les écrans et leurs états, les flux pas à pas.'
RELU = 'Relue par un agent qui ne l’a pas écrite, puis vérifiée sur l’application.'


def impl(src, lt, ld):
    return [
        S('3.1', 'Phase 3 · Implémentation', 'Découper en tâches', 'Découper en tâches', [C('plan-tasks')], src,
          'Chaque critère vient de la source : rien n’est inventé.', 'Le plan de tâches', 'tasks/<périmètre>_<fonctionnalité>.md',
          'Les tâches et leurs critères d’acceptation, chacun relié à sa source.', 'Définir « terminé » avant d’écrire le code : chaque critère devient un test.', lt),
        S('3.2', 'Phase 3 · Implémentation', 'Tester, coder, faire relire', 'Tester d’abord, coder, faire relire',
          [C('implement-tasks', 'TDD'), A('task-reviewer', 'à chaque tâche'), V('après 3 tours')], 'le plan de tâches',
          'Un défaut sérieux bloque l’enregistrement.', 'Le code et son suivi', 'commits + tasks/….done.md',
          'Un commit par tâche, et le journal des tests et des relectures.', 'Prouver que chaque tâche a été testée et relue, et reprendre sans rien refaire.', ld)]


def qual(lk):
    return S('4', 'Phase 4 · Qualité', 'Noter sur 100', 'Noter, corriger, renoter',
             [A('conformity-analyst', 'V1, d’office'), C('fix-conformity'), C('check-conformity', 'V2'), V('sous 80')], 'le code et son suivi',
             'Les tests sont réellement exécutés.', 'Le rapport de conformité', 'reports/…_CONFORMITY_REPORT.md',
             'La note sur 100, le détail par critère, les points à corriger.', 'Une qualité mesurée, pas déclarée. Sous 80, un humain décide.', lk, True)


M_, E_ = MOD.rstrip('/'), EVO.rstrip('/')
FLOWS = {
    'mod': [
        S('1', 'Phase 1 · Connaître l’existant', 'Comprendre le code', 'Comprendre le code existant',
          [C('analyze-app'), C('analyze-module', '×4 en parallèle'), A('analysis-reviewer')], 'le code legacy', RELU,
          'L’analyse du module', 'analyses/<module>.md', ANALYSE, 'Savoir exactement ce que fait l’existant avant de le réécrire.',
          M_ + '/modules/01_static_content-functional'),
        G('Confirmez les règles', 'Confirmez les règles', ['write-migration'],
          'Tant qu’une règle de l’analyse attend « à confirmer », write-migration n’écrit pas la section de cette fonctionnalité.'),
        S('2', 'Phase 2 · Planifier la migration', 'Écrire le plan', 'Écrire ce qui change et ce qui reste', [C('write-migration')],
          'l’analyse du module', 'Seules les sections prêtes sont écrites : une fonctionnalité qui attend patiente, les autres avancent.',
          'Le plan de migration', 'migrations/<module>.md', 'Ce qui change, ce qui reste, et la décision prise pour chaque écart.',
          'Ne rien laisser au hasard : aucun écart n’est reproduit ou corrigé sans décision.', M_ + '/modules/01_static_content-migration'),
        G('Tranchez les écarts', 'Tranchez écarts, défauts et questions', ['plan-tasks', 'implement-tasks'],
          'Tant qu’un point attend, rien ne se découpe ni ne se code. Une règle jugée non voulue fait reprendre le plan de migration.'),
        *impl('le plan de migration', M_ + '/modernisation/01_static_content/02_public_page-back', M_ + '/modernisation/01_static_content/02_public_page'),
        qual(M_ + '/modernisation/01_static_content/02_public_page-conformity')],
    'evo': [
        S('1', 'Phase 1 · Connaître l’existant, une fois', 'Comprendre le projet', 'Comprendre le projet existant',
          [C('analyze-app'), C('analyze-module all', '×4 en parallèle'), A('analysis-reviewer')], 'le code du projet', RELU,
          'L’analyse du module', 'analyses/<module>.md', ANALYSE, 'Connaître l’existant pour mesurer l’impact de chaque demande.',
          E_ + '/modules/01_tasks-functional'),
        S('2.1', 'Phase 2 · Cadrer et spécifier, par demande', 'Cadrer la demande', 'Cadrer la demande',
          [C('explore-need'), V('choisissez l’approche')], 'le brouillon du client', 'Deux ou trois approches comparées avant d’en retenir une.',
          'Le besoin cadré', 'needs/explored/<besoin>.md', 'Le périmètre, l’approche retenue et celles écartées, les fonctionnalités.',
          'Se mettre d’accord sur ce qu’on fait, avant de le spécifier.', E_ + '/modules/01_gestion_priorites_echeances'),
        S('2.2', 'Phase 2 · Cadrer et spécifier, par demande', 'Spécifier l’impact', 'Spécifier et mesurer l’impact', [C('write-spec')],
          'le besoin cadré', 'Ce que le code ne tranche pas est posé au client ; ce qui doit continuer de marcher devient des tests.',
          'La spécification', 'specs/<besoin>.md', 'Les fonctionnalités, leur impact sur l’existant, les questions au client.',
          'Ne rien casser : l’impact devient des tests de non-régression.', E_ + '/modules/01_gestion_priorites_echeances-migration'),
        G('Répondez aux questions', 'Répondez aux questions', ['plan-tasks', 'implement-tasks'],
          'Tant qu’une question au client ou un point « à préserver » attend, rien ne se découpe ni ne se code.'),
        *impl('la spécification', E_ + '/modernisation/01_gestion_priorites_echeances/02_task_priority-todo_list', E_ + '/modernisation/01_gestion_priorites_echeances/01_test_foundation'),
        qual(E_ + '/modernisation/01_gestion_priorites_echeances/01_test_foundation-conformity')]}

HUB = [
    ['direction', 'Vue Direction', 'Où en est le projet ?', '/', [
        ['direction', 'Où en est la migration : livré, engagé, à cadrer'],
        ['direction-chantiers', 'L’avancement par chantier'],
        ['direction-qualite', 'La qualité mesurée, et ce qui demande une décision']]],
    ['suivi', 'Suivi', 'Où en est chaque fonctionnalité ?', '/modernisation/', [
        ['suivi', 'Vue Delivery : les cinq étapes du pipeline'],
        ['suivi-progression', 'La progression : tâches faites, par chantier'],
        ['suivi-couplage', 'La distribution du couplage'],
        ['suivi-tableau', 'Le tableau des fonctionnalités : étape, tâches, tests, conformité'],
        ['suivi-chantiers', 'Les chantiers et la répartition de leurs fonctionnalités']]],
    ['cartographie', 'Cartographie', 'Ce qui dépend de quoi, et par quoi commencer ?', '/mapping/', [
        ['cartographie', 'Prêts à démarrer, boucles de dépendances, reste à faire'],
        ['carto-arbre', 'L’arbre fonctionnel'],
        ['carto-graphe', 'Le graphe des dépendances et les boucles de couplage'],
        ['carto-vagues', 'Les vagues de migration']]],
    ['fonctionnalite', 'Fiche fonctionnalité', 'Qu’est-ce qui a été fait, testé et relu ?', '/modernisation/01_static_content/02_public_page', [
        ['fiche', 'La fiche : la chaîne de production'],
        ['fiche-migration', 'Le plan de migration du module'],
        ['fiche-taches', 'Le plan de tâches : chaque critère et sa source'],
        ['fiche-relecture', 'Les commits et les tours de relecture'],
        ['fiche-interface', 'L’interface : référence et livré comparés'],
        ['fiche-conformite', 'Le rapport de conformité']]],
    ['decisions', 'Décisions', 'Qu’est-ce qui attend une décision ?', '/modules/03_regions-decisions', [
        ['decisions-regions', 'Régions : les décisions en attente'],
        ['decisions-categories', 'Catégories : les décisions du module']]],
    ['analyses', 'Analyses et spécifications', 'Que fait le système, et comment ?', '/analyses/', [
        ['analyses', 'Le sommaire des analyses'],
        ['analyses-module', 'L’analyse fonctionnelle d’un module'],
        ['analyses-acteurs', 'Les acteurs et leurs droits'],
        ['analyses-sante', 'La santé du code']]],
    ['harness', 'Harness', 'Comment le travail est-il produit ?', '/modernisation/claude-harness', [
        ['harness', 'Le harnais, en tête de page'],
        ['harness-capacites', 'Ce que Fonda-Code sait faire'],
        ['harness-gardefous', 'Les garde-fous'],
        ['harness-workflows', 'Les workflows'],
        ['harness-plugin', 'Le plugin, dossier par dossier']]],
    ['journal', 'Journal', 'Que s’est-il passé, et quand ?', '/modernisation/changelog', [
        ['journal', 'Le journal du projet : plans de migration et plans de tâches']]]]
assert sum(len(h[4]) for h in HUB) == 30
for h in HUB:
    for v in h[4]:
        assert (P / 'captures' / (v[0] + '.jpg')).exists(), v[0]


def typo(o):
    """Mêmes espaces insécables que dans le corps de la page (fr_typo), appliquées aux textes des données."""
    if isinstance(o, str):
        o = re.sub(r' ([?:;!])', ' \\1', o)
        return o.replace('« ', '« ').replace(' »', ' »')
    if isinstance(o, list):
        return [typo(x) for x in o]
    if isinstance(o, dict):
        return {k: (v if k in ('link', 'path', 't', 'by', 'key', 'k') else typo(v)) for k, v in o.items()}
    return o


DATA = json.dumps({'hub': typo(HUB), 'flows': typo(FLOWS), 'prom': typo(PROM), 'mod': M_}, ensure_ascii=False)

SCRIPT = r"""
class Component extends DCLogic {
  constructor(p) { super(p); this.state = { hub: 'direction', slide: 0, flow: 'mod', step: 0, sel: 'humain' }; }
  componentDidUpdate(pp, ps) {
    // sur mobile, la frise des étapes défile jusqu'à l'étape choisie
    if (!ps || (ps.step === this.state.step && ps.flow === this.state.flow)) return;
    const b = document.querySelector('.fh .xs button.on'); const ol = b && b.closest('.xs');
    if (ol && ol.scrollWidth > ol.clientWidth) ol.scrollTo({ left: b.parentElement.offsetLeft - ol.offsetLeft - 8, behavior: 'smooth' });
  }
  renderVals() {
    const D = __DATA__;
    // Insight Hub : 8 écrans, 30 vues
    const hc = D.hub.find((x) => x[0] === this.state.hub) || D.hub[0];
    const hn = hc[4].length, hi = Math.min(this.state.slide, hn - 1), hs = hc[4][hi];
    const tabs = D.hub.map((x) => ({ label: x[1], q: x[2], count: x[4].length > 1 ? x[4].length + ' vues' : '1 vue',
      sel: x[0] === hc[0] ? 'true' : 'false', cls: x[0] === hc[0] ? 'on' : '', pick: () => this.setState({ hub: x[0], slide: 0 }) }));
    const cur = { label: hc[1], href: D.mod + hc[3], img: 'captures/' + hs[0] + '.jpg', alt: 'Fonda Insight Hub, ' + hc[1] + ' : ' + hs[1],
      caption: hs[1], multi: hn > 1, pos: (hi + 1) + ' / ' + hn,
      prev: () => this.setState({ slide: (hi + hn - 1) % hn }), next: () => this.setState({ slide: (hi + 1) % hn }),
      dots: hc[4].map((s, i) => ({ cls: i === hi ? 'on' : '', label: 'Vue ' + (i + 1) + ' : ' + s[1], pick: () => this.setState({ slide: i }) })) };
    // Le détail, étape par étape
    const fl = this.state.flow === 'evo' ? 'evo' : 'mod', items = D.flows[fl], n = items.length;
    const si = Math.min(this.state.step, n - 1), it = items[si];
    const steps = items.map((x, i) => ({ k: x.k, ph: x.isGate ? 'Porte' : x.phase.split(' · ')[0], short: x.short,
      li: x.isGate ? 'g' : '', cls: (i === si ? 'on' : '') + (i < si ? ' done' : ''), cur: i === si ? 'step' : 'false',
      pick: () => this.setState({ step: i }) }));
    const chain = (it.chain || []).map((c, j) => ({ t: c.t, cls: 'ck ck-' + c.k, note: c.note, hasNote: !!c.note, hasSep: j > 0 }));
    const st = { isPhase: it.isPhase, isGate: it.isGate, phase: it.phase, title: it.title, chain, from: it.frm || '', guard: it.guard || '',
      doc: it.doc || '', path: it.path || '', contains: it.contains || '', why: it.why || '', link: it.link || '',
      docCls: it.ok ? 'dc dc-ok' : 'dc', common: /^(3|4)/.test(it.k), note: it.note || '', blocks: it.blocks || [] };
    const nav = { pos: 'Étape ' + (si + 1) + ' sur ' + n, prevCls: si === 0 ? 'off' : '', nextCls: si === n - 1 ? 'off' : '',
      prev: () => this.setState({ step: Math.max(0, si - 1) }), next: () => this.setState({ step: Math.min(n - 1, si + 1) }) };
    const flow = { clsMod: fl === 'mod' ? 'on' : '', clsEvo: fl === 'evo' ? 'on' : '', selMod: fl === 'mod' ? 'true' : 'false', selEvo: fl === 'evo' ? 'true' : 'false',
      pickMod: () => this.setState({ flow: 'mod', step: 0 }), pickEvo: () => this.setState({ flow: 'evo', step: 0 }) };
    // 7 promesses, 50 contrôles
    const pcls = {}, psel = {}, ppick = {};
    D.prom.forEach((x) => { pcls[x.key] = x.key === this.state.sel ? 'on' : ''; psel[x.key] = x.key === this.state.sel ? 'true' : 'false'; ppick[x.key] = () => this.setState({ sel: x.key }); });
    const pp = D.prom.find((x) => x.key === this.state.sel) || D.prom[0];
    const pcur = { title: pp.title, sentence: pp.sentence, n: pp.controls.length,
      controls: pp.controls.map((c) => ({ name: c.name, plain: c.plain, by: c.by, since: c.since, hasSince: !!c.since })) };
    return { tabs, cur, steps, st, nav, flow, pcls, psel, ppick, pcur };
  }
}
""".replace('__DATA__', DATA)

PAGE = f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>Accueil · AI Coding Workflows</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&amp;family=JetBrains+Mono:wght@400;600&amp;display=swap" rel="stylesheet">
<style>
{CSS}
{bar_css}
</style>
</helmet>
<div class="fh">
{bar}
<main>
{hero}
{principles}
{problem}
{how}
{humans}
{hub}
{guarantees}
{roles}
{cases}
{start}
{learn}
</main>
{final}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":12000}}}}'>
{SCRIPT}
</script>
</body>
</html>
'''

def fr_typo(html):
    def fix(m):
        t = m.group(0)
        t = re.sub(r' ([?:;!])', '\u00a0\\1', t)
        t = t.replace('« ', '«\u00a0').replace(' »', '\u00a0»')
        return t
    head, sep, rest = html.partition('<div class="fh">')
    body, sep2, tail = rest.partition('<script type="text/x-dc"')
    body = re.sub(r'>[^<>]+<', fix, body)
    return head + sep + body + sep2 + tail


PAGE = fr_typo(PAGE)
(P / 'Accueil.dc.html').write_text(PAGE)
MOBILE = '''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>Accueil · mobile</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet><style>body{margin:0;background:#fff}</style></helmet>
<dc-import name="Accueil" hint-size="100%,20000px"></dc-import>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":390,"height":20000}}'>
class Component extends DCLogic { renderVals() { return {}; } }
</script>
</body>
</html>
'''
(P / 'Accueil-Mobile.dc.html').write_text(MOBILE)
(P / 'Accueil-Tablette.dc.html').write_text(MOBILE.replace('Accueil · mobile', 'Accueil · tablette').replace('"width":390,"height":20000', '"width":768,"height":17000').replace('hint-size="100%,20000px"', 'hint-size="100%,17000px"'))
print('ok', len(PAGE))
