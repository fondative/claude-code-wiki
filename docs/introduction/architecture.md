---
layout: page
title: "Architecture du dossier .claude/"
description: "Où Claude Code va chercher sa configuration : fichiers reconnus, rôle de chacun, ce qui se versionne, et comment vérifier ce que Claude a chargé."
---

<script setup>
import { withBase } from 'vitepress'
</script>

<!-- Page générée depuis la planche validée (artifact « Planches menu Fonda-Code ») ; le texte reste ici, donc cherchable. -->
<div class="fcx">
<div class="fc th-light">
<div class="body doc cx3">
<main class="ct">
<div class="crow"><p class="crumb"><a :href="withBase('/introduction/')">Concepts</a><span aria-hidden="true">›</span><span>Démarrer</span><span aria-hidden="true">›</span><span>Architecture .claude/</span></p><span class="pg"><a class="pg-a" :href="withBase('/introduction/')" aria-label="Page précédente : Philosophie &amp; Vision">‹</a><b>2 / 12</b><a class="pg-a" :href="withBase('/concepts/which-mechanism')" aria-label="Page suivante : L&#x27;essentiel : quelle brique ?">›</a></span></div>
<header class="dh">
<span class="chip"><i aria-hidden="true"></i>Introduction · 8 minutes · pour tout projet</span>
<h1 id="top">Architecture du dossier <code>.claude/</code><a class="header-anchor" href="#top" aria-hidden="true">#</a></h1>
<p class="lead">Où Claude Code va chercher sa configuration, dans <b>n'importe quel projet</b> : les fichiers et dossiers reconnus, ce qu'ils contiennent, ce qui se versionne ou non, et comment vérifier ce que Claude a chargé. Si les briques ne vous parlent pas encore, lisez d'abord <a :href="withBase('/introduction/')">Philosophie &amp; Vision</a>.</p>
<div class="retain">
<p class="retain-h">À retenir</p>
<ol>
<li><b>Deux emplacements, même organisation</b> : le projet (<code>.claude/</code>) et vous (<code>~/.claude/</code>).</li>
<li><b>Rien n'est obligatoire</b> : on ajoute une brique quand on en a besoin ; <code>/init</code> génère un premier <code>CLAUDE.md</code>.</li>
<li><b>Le partagé se versionne, le personnel non</b> : tout ce qui contient <code>.local.</code> reste sur votre poste.</li>
</ol>
</div>
</header>
<h2 id="emplacements">Deux emplacements : le projet et votre dossier personnel<a class="header-anchor" href="#emplacements" aria-hidden="true">#</a></h2>
<div class="blk">
<p>Claude Code lit sa configuration à deux endroits principaux. Les dossiers ont la <b>même organisation</b> ; seule la portée change.</p>
<div class="locs">
<div class="loc" style="--fc:#003CBE">
<div class="loc-h"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"></path><circle cx="9" cy="7" r="4"></circle><path d="M22 21v-2a4 4 0 0 0-3-3.87"></path><path d="M16 3.13a4 4 0 0 1 0 7.75"></path></svg></span><div><code>.claude/</code><b>à la racine du dépôt</b></div><span class="bdg bdg-v">versionné</span></div>
<dl><dt>Portée</dt><dd>Toute l'équipe, dans ce projet</dd><dt>Usage</dt><dd>Conventions du projet, agents et skills métier, permissions partagées</dd><dt>Exception</dt><dd>Les fichiers <code>*.local.*</code> ne se versionnent pas</dd></dl>
</div>
<div class="loc" style="--fc:#64748B">
<div class="loc-h"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8" r="4"></circle><path d="M4 21a8 8 0 0 1 16 0"></path></svg></span><div><code>~/.claude/</code><b>dans votre dossier personnel</b></div><span class="bdg bdg-o">non versionné</span></div>
<dl><dt>Portée</dt><dd>Vous, dans tous vos projets</dd><dt>Usage</dt><dd>Préférences personnelles, skills et agents que vous réutilisez partout</dd></dl>
</div>
</div>
<p class="src-note">Une organisation peut en plus imposer une configuration <i>managed</i>, déployée par l'administrateur. Quand une même chose est définie à plusieurs endroits, la règle de priorité dépend de la brique : voir <a :href="withBase('/introduction/')">Philosophie &amp; Vision</a>.</p>
</div>
<h2 id="structure">Structure type, et notre projet<a class="header-anchor" href="#structure" aria-hidden="true">#</a></h2>
<div class="blk">
<p>À gauche, tout ce que Claude Code reconnaît. À droite, le dossier réel de notre projet de modernisation : il n'utilise que ce dont il a besoin.</p>
<div class="trees">
<div class="tr-c">
<p class="tr-h">Structure type</p><pre>&lt;racine du dépôt&gt;/
├── CLAUDE.md               <span class="c"># instructions permanentes</span>
├── CLAUDE.local.md         <span class="c"># vos instructions, non versionné</span>
├── .mcp.json               <span class="c"># serveurs MCP partagés (optionnel)</span>
└── .claude/
    ├── settings.json       <span class="c"># permissions et réglages partagés</span>
    ├── settings.local.json <span class="c"># vos réglages, non versionné</span>
    ├── rules/              <span class="c"># un fichier .md par thème</span>
    │   └── testing.md
    ├── skills/             <span class="c"># un dossier par skill</span>
    │   └── deploy/
    │       ├── SKILL.md    <span class="c">#   frontmatter + instructions</span>
    │       └── references/ <span class="c">#   lus à la demande</span>
    ├── agents/             <span class="c"># un fichier .md par sous-agent</span>
    │   └── code-reviewer.md
    ├── commands/           <span class="c"># ancien format (toujours lu)</span>
    ├── output-styles/      <span class="c"># styles de réponse (optionnel)</span>
    └── agent-memory/       <span class="c"># mémoire des sous-agents (optionnel)</span></pre></div>
<div class="tr-c">
<p class="tr-h">Notre projet</p><pre>projet/
├── CLAUDE.md               <span class="c"># stack, commandes, table PATHS</span>
└── .claude/
    ├── settings.json       <span class="c"># 43 allow · 8 ask · 4 deny + hook</span>
    ├── settings.local.json <span class="c"># ignoré par git</span>
    ├── rules/              <span class="c"># 7 rules</span>
    │   ├── git.md          <span class="c">#   globale (sans paths)</span>
    │   ├── legacy-readonly.md
    │   ├── symfony-api.md  frontend.md
    │   └── design.md  docs.md  output-format.md
    ├── skills/             <span class="c"># 12 skills</span>
    │   └── sym-api-conventions/
    │       ├── SKILL.md
    │       └── references/ <span class="c">#   create-entity.md…</span>
    ├── agents/             <span class="c"># 11 sous-agents</span>
    │   └── legacy-technical-analyzer.md…
    ├── commands/           <span class="c"># dev/ (6), review/ (2)</span>
    ├── hooks/              <span class="c"># block-rm.sh + son test</span>
    └── scripts/            <span class="c"># install-stack.sh</span></pre></div>
</div>
<p class="src-note">Aucun de ces éléments n'est obligatoire : Claude Code fonctionne sans configuration. La commande <code>/init</code> génère un premier <code>CLAUDE.md</code> à partir du code du projet.</p>
</div>
<h2 id="role">Rôle de chaque élément<a class="header-anchor" href="#role" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="els">
<a class="el" :href="withBase('/concepts/claude-md')" style="--fc:#003CBE"><b class="el-t"><code>CLAUDE.md</code></b><span>Stack, commandes utiles, conventions, chemins importants</span><em>Au début de chaque session</em></a>
<a class="el" :href="withBase('/concepts/claude-md')" style="--fc:#003CBE"><b class="el-t"><code>CLAUDE.local.md</code></b><span>Vos préférences pour ce projet (URL de test, raccourcis…)</span><em>Au début de chaque session, après <code>CLAUDE.md</code></em></a>
<a class="el" :href="withBase('/concepts/settings')" style="--fc:#C81E5B"><b class="el-t"><code>settings.json</code> · <code>.local.json</code></b><span>Permissions <code>allow</code> / <code>ask</code> / <code>deny</code>, modèle, hooks, variables d'environnement</span><em>En permanence</em></a>
<a class="el" :href="withBase('/concepts/rules')" style="--fc:#003CBE"><b class="el-t"><code>rules/*.md</code></b><span>Consigne courte sur un thème ; le champ <code>paths</code> la limite à certains fichiers</span><em>Sans <code>paths</code> : au démarrage. Avec : quand Claude touche un fichier qui correspond</em></a>
<a class="el" :href="withBase('/concepts/skills')" style="--fc:#003CBE"><b class="el-t"><code>skills/&lt;nom&gt;/SKILL.md</code></b><span>Procédure ou savoir-faire, avec ses fichiers annexes</span><em>Nom et description au démarrage ; contenu à l'invocation (<code>/nom</code> ou par Claude)</em></a>
<a class="el" :href="withBase('/concepts/agents')" style="--fc:#00287F"><b class="el-t"><code>agents/&lt;nom&gt;.md</code></b><span>Sous-agent spécialisé : description, outils, modèle, instructions</span><em>Quand Claude ou une skill lui délègue une tâche</em></a>
<a class="el" :href="withBase('/concepts/mcp')" style="--fc:#00287F"><b class="el-t"><code>.mcp.json</code></b><span>Liste des serveurs MCP du projet ; Claude demande votre accord au premier usage</span><em>Au démarrage</em></a>
<a class="el el-old" :href="withBase('/concepts/commands')" style="--fc:#94A3B8"><b class="el-t"><code>commands/&lt;nom&gt;.md</code></b><span>Ancien format de skill déclenchée par <code>/nom</code>. Un sous-dossier devient un préfixe : <code>commands/dev/commit.md</code> s'invoque avec <code>/dev:commit</code></span><em>Comme une skill</em></a>
</div>
<div class="msg info"><span class="mi"><svg class="ic sm" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10"></circle><path d="M12 16v-4"></path><path d="M12 8h.01"></path></svg></span><div><b class="mt">Hooks et plugins n'ont pas de dossier dédié</b>Les <b>hooks</b> se déclarent dans la section <code>hooks</code> de <code>settings.json</code> ; les scripts qu'ils appellent se rangent où vous voulez (chez nous : <code>.claude/hooks/</code>). Les <b>plugins</b> s'installent avec <code>/plugin</code> et apportent leurs propres skills, agents, hooks et serveurs MCP. <a :href="withBase('/concepts/hooks')">Hooks</a> · <a :href="withBase('/concepts/plugins')">Plugins</a> · <a :href="withBase('/concepts/commands')">Migrer commands → skills</a></div></div>
</div>
<h2 id="enchainement">Comment les briques s'enchaînent<a class="header-anchor" href="#enchainement" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="lanes">
<div class="lane">
<p class="lane-h"><span class="n">1</span>Au démarrage de la session</p>
<div class="ev"><b><code>CLAUDE.md</code>, <code>CLAUDE.local.md</code>, rules sans <code>paths</code></b><span>chargés dans le contexte</span></div>
<div class="ev"><b>Noms et descriptions des skills et des agents</b><span>chargés ; le contenu attend</span></div>
<div class="ev ev-k"><b><code>settings.json</code></b><span>appliqué à chaque action</span></div>
</div>
<div class="lane">
<p class="lane-h"><span class="n">2</span>Pendant le travail</p>
<div class="ev"><b>Claude touche <code>src/api/user.ts</code></b><span>les rules dont <code>paths</code> correspond s'ajoutent</span></div>
<div class="ev"><b>Vous tapez <code>/deploy</code></b><span>le contenu de la skill <code>deploy</code> est chargé</span></div>
<div class="ev"><b>Claude délègue une revue</b><span>le sous-agent <code>code-reviewer</code> démarre dans son propre contexte, avec les skills listées dans son champ <code>skills:</code></span></div>
<div class="ev ev-k"><b>Chaque action : lecture, édition, commande</b><span>vérifiée par les permissions et les hooks</span></div>
</div>
</div>
</div>
<h2 id="versionner">À versionner, ou à garder pour soi<a class="header-anchor" href="#versionner" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="vers">
<div class="vr vr-y"><b>Versionné, partagé par l'équipe</b><span><code>CLAUDE.md</code><code>.mcp.json</code><code>.claude/settings.json</code><code>.claude/rules/</code><code>.claude/skills/</code><code>.claude/agents/</code><code>.claude/commands/</code></span></div>
<div class="vr vr-n"><b>Non versionné, personnel</b><span><code>CLAUDE.local.md</code><code>.claude/settings.local.json</code><code>~/.claude/</code></span><small>Chez nous, le <code>.gitignore</code> exclut <code>CLAUDE.local.md</code> et <code>.claude/settings.local.json</code>.</small></div>
</div>
</div>
<h2 id="nommage">Conventions de nommage recommandées<a class="header-anchor" href="#nommage" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="names">
<div class="nm"><b>Agents</b><span>kebab-case (minuscules et tirets), nom qui décrit le rôle</span><code>code-reviewer.md</code></div>
<div class="nm"><b>Skills (dossier)</b><span>kebab-case ; un préfixe par domaine aide quand il y en a beaucoup</span><code>deploy/</code><code>api-conventions/</code></div>
<div class="nm"><b>Rules</b><span>kebab-case, un thème par fichier</span><code>testing.md</code></div>
<div class="nm"><b>Références de skill</b><span>kebab-case, dans <code>references/</code></span><code>create-entity.md</code></div>
</div>
<div class="msg warn"><span class="mi"><svg class="ic sm" viewBox="0 0 24 24" aria-hidden="true"><path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3"></path><path d="M12 9v4"></path><path d="M12 17h.01"></path></svg></span><div><b class="mt">Pas de nom de commande intégrée</b>Évitez de donner à une skill le nom d'une commande intégrée (<code>/code-review</code>, <code>/init</code>…) : la vôtre la remplacerait.</div></div>
</div>
<h2 id="verifier">Vérifier ce que Claude a chargé<a class="header-anchor" href="#verifier" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="pal">
<div class="pl"><span>Quels CLAUDE.md, rules et fichiers mémoire sont dans le contexte ?</span><code>/context</code><code>/memory</code></div>
<div class="pl"><span>Quelles skills sont disponibles ?</span><code>/skills</code><small>ou tapez <code>/</code> pour voir le menu</small></div>
<div class="pl"><span>Quels sous-agents tournent ?</span><code>/tasks</code></div>
<div class="pl"><span>Quelles permissions s'appliquent ?</span><code>/permissions</code></div>
<div class="pl"><span>Quels serveurs MCP sont connectés ?</span><code>/mcp</code></div>
<div class="pl"><span>La configuration a-t-elle un problème ?</span><code>/doctor</code></div>
</div>
<p class="src-note">Documentation officielle : <a href="https://code.claude.com/docs/en/memory" target="_blank" rel="noopener">Mémoire et CLAUDE.md ↗</a> · <a href="https://code.claude.com/docs/en/settings" target="_blank" rel="noopener">Settings ↗</a> · <a href="https://code.claude.com/docs/en/skills" target="_blank" rel="noopener">Skills ↗</a> · <a href="https://code.claude.com/docs/en/sub-agents" target="_blank" rel="noopener">Sous-agents ↗</a></p>
</div>
<p class="src-note">Page vérifiée avec <b>Claude Code v2.1.295</b> contre la documentation officielle le 10 octobre 2026 ; une fonctionnalité plus récente peut manquer : voir le <a href="https://code.claude.com/docs/en/changelog">journal des modifications</a>.</p>
<nav class="pn" aria-label="Pages Concepts">
<a :href="withBase('/introduction/')"><span>← Précédent</span><b>Philosophie &amp; Vision</b></a>
<a class="nx" :href="withBase('/concepts/which-mechanism')"><span>Suivant →</span><b>L&#x27;essentiel : quelle brique ?</b></a>
</nav>
</main>
<aside class="otl" aria-label="Sur cette page">
<p class="otl-t">Sur cette page</p>
<nav class="otl-l">
<a class="cur" href="#emplacements">Deux emplacements : le projet et votre dossier personnel</a>
<a href="#structure">Structure type, et notre projet</a>
<a href="#role">Rôle de chaque élément</a>
<a href="#enchainement">Comment les briques s'enchaînent</a>
<a href="#versionner">À versionner, ou à garder pour soi</a>
<a href="#nommage">Conventions de nommage recommandées</a>
<a href="#verifier">Vérifier ce que Claude a chargé</a>
</nav>
</aside>
</div>
</div>
<FondaSpy />
</div>
